/*
 * Xưởng Gỡ Lỗi — Bộ kiểm thử & Oracle tách biệt khỏi giao diện.
 * Hỗ trợ chạy cả mã Python nhiều dòng (qua PythonVM) và cây khối Scratch (qua ScratchVM),
 * so sánh toàn bộ đầu ra stdout (phát hiện thừa dòng in), kiểm thử 4 ca gốc,
 * tìm phản ví dụ làm lộ lỗi và kiểm thử dữ liệu tự nhập trong miền hợp lệ.
 */
(function (global) {
  'use strict';

  let cachedNodeCases = null;

  function getDeps() {
    if (typeof module !== 'undefined' && module.exports && (!global.ThtLab || !global.ThtLab.Cases)) {
      if (!cachedNodeCases) {
        require('../data/cases.js');
        require('../data/cases-scratch-extra.js');
        require('../data/cases-python-extra.js');
        cachedNodeCases = global.ThtLab.Cases;
      }
      return {
        PythonVM: (global.ThtLab && global.ThtLab.PythonVM) || require('./python-vm.js'),
        ScratchVM: (global.ThtLab && global.ThtLab.ScratchVM) || require('./scratch-vm.js'),
        Cases: cachedNodeCases
      };
    }
    return {
      PythonVM: global.ThtLab.PythonVM,
      ScratchVM: global.ThtLab.ScratchVM,
      Cases: global.ThtLab.Cases
    };
  }

  function getAllCases() {
    return getDeps().Cases;
  }

  function getCaseById(id) {
    const { Cases } = getDeps();
    return Cases.find((c) => c.id === id) || null;
  }

  function getStarterProgram(caseDef) {
    const { ScratchVM } = getDeps();
    if (caseDef.kind === 'Python') return caseDef.starterCode;
    return ScratchVM.cloneBlocks(caseDef.starterBlocks);
  }

  function getGuidedProgram(caseDef, optIndex) {
    const { ScratchVM } = getDeps();
    if (caseDef.kind === 'Python') {
      const opt = caseDef.guidedOpts[optIndex];
      if (opt === undefined) throw new Error('Lựa chọn Python không hợp lệ');
      return caseDef.guidedTemplate(opt);
    }
    const base = ScratchVM.cloneBlocks(caseDef.starterBlocks);
    if (caseDef.guidedBlocks) {
      const repl = caseDef.guidedBlocks[optIndex];
      if (!repl) throw new Error('Lựa chọn khối Scratch không hợp lệ');
      return ScratchVM.replaceBlockById(base, caseDef.suspectBlockId, repl).blocks;
    }
    const val = caseDef.guidedValues[optIndex];
    if (val === undefined) throw new Error('Giá trị khối Scratch không hợp lệ');
    return ScratchVM.updateBlockField(base, caseDef.suspectBlockId, caseDef.guidedField, val).blocks;
  }

  function runSingle(caseDef, program, input, expectedOverride) {
    const { PythonVM, ScratchVM } = getDeps();
    const expected = expectedOverride !== undefined ? expectedOverride : caseDef.oracle(input);
    const expectedStr = String(expected);

    if (caseDef.kind === 'Python') {
      const inputStr = Array.isArray(input) ? input.join(' ') : String(input);
      const res = PythonVM.run(program, inputStr);
      if (!res.ok) {
        return {
          ok: false,
          error: res.error,
          errorLine: res.errorLine,
          errorType: res.errorType,
          trace: res.trace,
          stdout: res.stdout || [],
          stdoutText: res.stdoutText || '',
          extraLines: false,
          out: null,
          expected,
          pass: false,
          input
        };
      }
      if (!res.stdout || res.stdout.length === 0) {
        return {
          ok: false,
          error: 'Chương trình chưa gọi lệnh print(...) để in kết quả.',
          errorLine: Math.max(0, String(program).split('\n').length - 1),
          errorType: 'OutputError',
          trace: res.trace,
          stdout: [],
          stdoutText: '',
          extraLines: false,
          out: null,
          expected,
          pass: false,
          input
        };
      }

      // So sánh toàn bộ đầu ra stdout (tất cả các dòng in), không chỉ dòng cuối!
      const extraLines = res.stdout.length > 1;
      const fullMatch = res.stdout.length === 1 && res.stdout[0] === expectedStr;
      const mismatchReason = extraLines
        ? `Thừa dòng đầu ra: chương trình in ${res.stdout.length} dòng (${res.stdout.join(' | ')}), nhưng chỉ cần in đúng 1 dòng (${expectedStr}).`
        : !fullMatch
        ? `Đầu ra "${res.stdoutText}" không khớp mong đợi "${expectedStr}".`
        : null;

      return {
        ok: true,
        error: null,
        errorLine: -1,
        errorType: null,
        trace: res.trace,
        stdout: res.stdout,
        stdoutText: res.stdoutText,
        extraLines,
        mismatchReason,
        out: res.out,
        expected,
        pass: fullMatch,
        input
      };
    }

    // Scratch
    const initEnv = typeof caseDef.initialEnv === 'function' ? caseDef.initialEnv(input) : {};
    const res = ScratchVM.run(program, input, initEnv);
    if (!res.ok) {
      return {
        ok: false,
        error: res.error,
        errorLine: res.errorLine,
        errorType: 'ScratchError',
        trace: res.trace,
        stdout: [],
        stdoutText: '',
        extraLines: false,
        out: null,
        expected,
        pass: false,
        input
      };
    }
    return {
      ok: true,
      error: null,
      errorLine: -1,
      errorType: null,
      trace: res.trace,
      stdout: [String(res.out)],
      stdoutText: String(res.out),
      extraLines: false,
      mismatchReason: res.out === expected ? null : `Kết quả ${res.out} không khớp mong đợi ${expected}.`,
      out: res.out,
      expected,
      pass: res.out === expected,
      input
    };
  }

  function runFixture(caseDef, program, fixtureIndex) {
    const t = caseDef.tests[fixtureIndex];
    if (!t) throw new Error('Chỉ số ca kiểm không hợp lệ');
    const [input, expected, tag] = t;
    const result = runSingle(caseDef, program, input, expected);
    result.fixtureIndex = fixtureIndex;
    result.tag = tag || '';
    return result;
  }

  function verifyAll(caseDef, program) {
    const results = caseDef.tests.map((_, idx) => runFixture(caseDef, program, idx));
    const passedCount = results.filter((r) => r.pass).length;
    const firstFail = results.find((r) => !r.pass) || null;
    return {
      allPass: passedCount === results.length,
      passedCount,
      totalCount: results.length,
      results,
      counterexample: firstFail
    };
  }

  function runCustom(caseDef, program, rawInput) {
    const parsed = caseDef.inputSpec.parse(rawInput);
    if (!parsed.ok) {
      return { valid: false, error: parsed.error };
    }
    const expected = caseDef.oracle(parsed.value);
    const result = runSingle(caseDef, program, parsed.value, expected);
    return {
      valid: true,
      input: parsed.value,
      formattedInput: caseDef.inputSpec.format(parsed.value),
      result
    };
  }

  const api = {
    getAllCases,
    getCaseById,
    getStarterProgram,
    getGuidedProgram,
    runSingle,
    runFixture,
    verifyAll,
    runCustom
  };
  global.ThtLab = global.ThtLab || {};
  global.ThtLab.Verifier = api;
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
})(typeof window !== 'undefined' ? window : globalThis);
