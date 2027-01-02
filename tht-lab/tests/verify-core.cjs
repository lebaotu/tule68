#!/usr/bin/env node
/*
 * Bộ kiểm thử lõi & hồi quy độc lập — Xưởng Gỡ Lỗi Giai đoạn 2 (100 hồ sơ: SC01–SC50, PY01–PY50).
 * Kiểm tra:
 * 1. Đủ 100 mã không trùng (50 Scratch + 50 Python), mỗi kho 20 Dễ · 20 Trung bình · 10 Nâng cao.
 * 2. Đủ 5 lô × 20 bài (01–10, 11–20, 21–30, 31–40, 41–50), mỗi lô 10 Scratch + 10 Python đúng 4-4-2.
 * 3. 100 bài × 3 phương án × 4 ca = 1.200 tổ hợp deterministic, đúng 1 lời giải duy nhất, mã gốc luôn trượt.
 * 4. Đối chiếu 100% CPython thật (python3) trên toàn bộ 600 ca Python + lời giải thay thế + 8 ca ngữ nghĩa.
 * 5. Kiểm dữ liệu tự nhập hợp lệ + ngoài miền trên cả 100 bài và 18 ca chặn cú pháp/an toàn.
 */
'use strict';

const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');
const PythonVM = require('../core/python-vm.js');
const ScratchVM = require('../core/scratch-vm.js');
const Verifier = require('../core/verifier.js');

const Cases = Verifier.getAllCases();

let checks = 0;
const ck = (cond, msg) => {
  checks++;
  assert.ok(cond, msg);
};

// 1. Structural, ID uniqueness & per-batch 4-4-2 checks
ck(Cases.length === 100, `Phải có đúng 100 hồ sơ, hiện có ${Cases.length}`);
const ids = new Set(Cases.map((c) => c.id));
ck(ids.size === 100, '100 mã ID phải không trùng');

for (let i = 1; i <= 50; i++) {
  const num = String(i).padStart(2, '0');
  ck(ids.has('SC' + num), `Thiếu mã SC${num}`);
  ck(ids.has('PY' + num), `Thiếu mã PY${num}`);
}

for (const kind of ['Scratch', 'Python']) {
  const list = Cases.filter((c) => c.kind === kind);
  ck(list.length === 50, `${kind} phải có 50 bài`);
  ck(list.filter((c) => c.level === 'Dễ').length === 20, `${kind} phải có 20 bài Dễ`);
  ck(list.filter((c) => c.level === 'Trung bình').length === 20, `${kind} phải có 20 bài Trung bình`);
  ck(list.filter((c) => c.level === 'Nâng cao').length === 10, `${kind} phải có 10 bài Nâng cao`);

  // Check every 10-case batch (01-10, 11-20, 21-30, 31-40, 41-50) has exact 4-4-2
  for (let b = 0; b < 5; b++) {
    const start = b * 10 + 1;
    const end = (b + 1) * 10;
    const prefix = kind === 'Scratch' ? 'SC' : 'PY';
    const batch = [];
    for (let k = start; k <= end; k++) {
      batch.push(Verifier.getCaseById(prefix + String(k).padStart(2, '0')));
    }
    ck(batch.filter((c) => c.level === 'Dễ').length === 4, `Lô ${b + 1} ${kind} phải có 4 Dễ`);
    ck(batch.filter((c) => c.level === 'Trung bình').length === 4, `Lô ${b + 1} ${kind} phải có 4 Trung bình`);
    ck(batch.filter((c) => c.level === 'Nâng cao').length === 2, `Lô ${b + 1} ${kind} phải có 2 Nâng cao`);
  }
}

// Helper: execute a batch of Python snippets in real CPython 3 with isolated globals & stdin/stdout
function runCPythonBatch(jobs) {
  const pyRunner = `
import sys, json, io, contextlib
jobs = json.load(sys.stdin)
out = []
for j in jobs:
    buf_in = io.StringIO(j['input'])
    buf_out = io.StringIO()
    old_in = sys.stdin
    sys.stdin = buf_in
    ok = True
    err = ''
    try:
        with contextlib.redirect_stdout(buf_out):
            exec(compile(j['code'], '<case>', 'exec'), {})
    except Exception as e:
        ok = False
        err = type(e).__name__ + ': ' + str(e)
    finally:
        sys.stdin = old_in
    text = buf_out.getvalue().replace('\\r\\n', '\\n')
    if text.endswith('\\n'):
        text = text[:-1]
    out.append({'ok': ok, 'stdout': text, 'err': err})
json.dump(out, sys.stdout)
`;
  const res = spawnSync('python3', ['-c', pyRunner], {
    input: JSON.stringify(jobs),
    encoding: 'utf8',
    timeout: 15000,
    maxBuffer: 16 * 1024 * 1024
  });
  if (res.status !== 0) {
    throw new Error('CPython batch failed: ' + res.stderr);
  }
  return JSON.parse(res.stdout);
}

// 2. Verify all 100 cases x 3 guided options x 4 fixtures = 1,200 runs
let totalRuns = 0;
let customRuns = 0;
const cpythonJobs = [];
const cpythonMeta = [];

for (const c of Cases) {
  ck(c.tests.length === 4, `${c.id} phải có đủ 4 ca kiểm gốc`);
  ck(c.hints.length === 3, `${c.id} phải có 3 tầng gợi ý`);
  ck(c.reasons.length === 3 && c.reasons.filter((r) => r.correct).length === 1, `${c.id} phải có đúng 1 lý do đúng`);
  ck(c.prediction && c.prediction.choices.length === 3, `${c.id} phải có bước dự đoán`);

  if (c.kind === 'Python') {
    ck(!/\b(import|sys|stdin|stdout)\b/.test(c.starterCode), `${c.id} starterCode không được dùng import/sys`);
    ck(!/\b(import|sys|stdin|stdout)\b/.test(c.solutionCode), `${c.id} solutionCode không được dùng import/sys`);
  } else {
    ck(c.palette.every((p) => !/lỗi/i.test(p.tag || '')), `${c.id} khay linh kiện không được lộ nhãn lỗi`);
  }

  const optPassFlags = [];
  let winningProg = null;
  for (let opt = 0; opt < 3; opt++) {
    const prog = Verifier.getGuidedProgram(c, opt);
    const v = Verifier.verifyAll(c, prog);
    optPassFlags.push(v.allPass);
    if (v.allPass) winningProg = prog;

    for (let j = 0; j < c.tests.length; j++) {
      const [inp, exp] = c.tests[j];
      const r = v.results[j];
      ck(r.ok, `${c.id} opt=${opt} test=${j} phải chạy không lỗi: ${r.error}`);
      ck(exp === c.oracle(inp), `${c.id} test=${j} khớp oracle (exp=${exp}, oracle=${c.oracle(inp)})`);
      ck(r.expected === exp, `${c.id} expected`);
      ck(r.pass === (r.out === exp && !r.extraLines), `${c.id} pass flag`);
      ck(r.trace.length >= 2 && r.trace[0].line === -1, `${c.id} trace khởi đầu hợp lệ`);
      const maxLine = c.kind === 'Python'
        ? prog.split('\n').length
        : ScratchVM.flattenBlocks(prog).length;
      ck(r.trace.every((f) => f.line >= -1 && f.line < maxLine), `${c.id} line bounds`);
      const r2 = Verifier.runFixture(c, prog, j);
      ck(JSON.stringify(r2) === JSON.stringify(r), `${c.id} deterministic`);
      totalRuns++;

      if (c.kind === 'Python') {
        const inputStr = Array.isArray(inp) ? inp.join(' ') + '\n' : String(inp) + '\n';
        cpythonJobs.push({ code: prog, input: inputStr });
        cpythonMeta.push({ label: `${c.id} opt=${opt} test=${j}`, vmStdout: r.stdoutText });
      }
    }
  }

  ck(optPassFlags.filter(Boolean).length === 1, `${c.id} phải có đúng 1 phương án đúng (got ${optPassFlags})`);
  ck(!optPassFlags[0], `${c.id} mã lỗi gốc (opt 0) không được đạt đủ 4/4 ca`);

  // Verify custom input parser & oracle on winning program for all 100 cases
  const formattedSample = c.inputSpec.format(c.tests[0][0]);
  const cRes = Verifier.runCustom(c, winningProg, formattedSample);
  ck(cRes.valid && cRes.result.ok && cRes.result.pass, `${c.id} custom input "${formattedSample}" phải đạt oracle`);
  customRuns++;
}

// Run all 600 Python case variants through real CPython 3
const pyBatchResults = runCPythonBatch(cpythonJobs);
for (let i = 0; i < pyBatchResults.length; i++) {
  const py = pyBatchResults[i];
  const meta = cpythonMeta[i];
  ck(py.ok, `${meta.label} CPython failed: ${py.err}`);
  ck(meta.vmStdout === py.stdout, `${meta.label}: PythonVM("${meta.vmStdout}") !== CPython("${py.stdout}")`);
}
const cpythonRuns = pyBatchResults.length;

// 3. Test alternative multi-line student Python edits against real CPython
const altStudentTests = [
  { id: 'PY02', code: 'n = int(input())\ntong = 0\ni = 1\nwhile i <= n:\n    tong += i\n    i += 1\nprint(tong)' },
  { id: 'PY04', code: "s = input()\ndem = 0\nfor c in s:\n    if c == 'A':\n        dem += 1\n    elif c == 'a':\n        dem += 1\nprint(dem)" },
  { id: 'PY06', code: 'a, b = map(int, input().split())\ncv = a + b + a + b\nprint(cv)' },
  { id: 'PY07', code: 'a, b = map(int, input().split())\nif a < b:\n    print(b)\nelse:\n    print(a)' },
  { id: 'PY36', code: 'a, b = map(int, input().split())\nhop = a // b\nif a % b > 0:\n    hop += 1\nprint(hop)' },
  { id: 'PY42', code: 'a, b = map(int, input().split())\nif a >= b:\n    print(a - b)\nelse:\n    print(b - a)' }
];

const altJobs = [];
const altMeta = [];
for (const alt of altStudentTests) {
  const c = Verifier.getCaseById(alt.id);
  const v = Verifier.verifyAll(c, alt.code);
  ck(v.allPass, `Alternative solution for ${alt.id} should pass all 4 tests`);
  for (const [inp] of c.tests) {
    const vmRes = Verifier.runSingle(c, alt.code, inp);
    altJobs.push({ code: alt.code, input: (Array.isArray(inp) ? inp.join(' ') : String(inp)) + '\n' });
    altMeta.push({ label: `Alt ${alt.id}`, vmStdout: vmRes.stdoutText });
  }
}
const altPyRes = runCPythonBatch(altJobs);
altPyRes.forEach((py, i) => {
  ck(py.ok && altMeta[i].vmStdout === py.stdout, `${altMeta[i].label} mismatch: ${altMeta[i].vmStdout} vs ${py.stdout}`);
});

// 4. REGRESSION 1a: Full stdout comparison (extra print lines MUST FAIL)
const py01 = Verifier.getCaseById('PY01');
const vExtra1 = Verifier.verifyAll(py01, 'a, b = map(int, input().split())\nprint(999)\nprint(a + b)');
ck(!vExtra1.allPass && vExtra1.passedCount === 0, 'PY01 + print(999) trước đáp án PHẢI trượt cả 4 ca');
ck(vExtra1.results.every((r) => r.extraLines === true && r.stdout.length === 2), 'Phải gắn cờ extraLines=true');

const vExtra2 = Verifier.verifyAll(py01, 'a, b = map(int, input().split())\nprint(a + b)\nprint(a + b)');
ck(!vExtra2.allPass && vExtra2.results[0].extraLines === true, 'In lặp 2 lần đáp án PHẢI trượt');

// 5. REGRESSION 1b: CPython semantics parity
const semanticsParityCases = [
  { code: 'print(4 / 2)', input: '' },
  { code: 'print(1.5 + 2.5)', input: '' },
  { code: 'print(int(3.9), int(-3.9))', input: '' },
  { code: 'print(1 == True, 0 == False, 2 == True, 1 == 1.0, True + True, 1 == "1")', input: '' },
  { code: 'print(True < 2, False >= 0, True * 5)', input: '' },
  { code: 'print((-7) // 2, (-7) % 2, 7 // (-2), 7 % (-2))', input: '' },
  { code: 'print(2 ** -1, 3.0 // 2)', input: '' },
  { code: 'a = (1, 2)\nprint(a)', input: '' }
];
const semPyRes = runCPythonBatch(semanticsParityCases);
semanticsParityCases.forEach((sc, idx) => {
  const vmRes = PythonVM.run(sc.code, sc.input);
  ck(vmRes.ok && semPyRes[idx].ok, `Semantic case must succeed: ${sc.code}`);
  ck(vmRes.stdoutText === semPyRes[idx].stdout, `Parity mismatch for "${sc.code}": VM="${vmRes.stdoutText}" vs CPython="${semPyRes[idx].stdout}"`);
});

const vFloat = Verifier.verifyAll(py01, 'a, b = map(int, input().split())\nprint((a + b) / 1)');
ck(!vFloat.allPass && vFloat.results[0].stdoutText === '8.0', 'Float "8.0" không được tính đạt cho kết quả nguyên 8');

const py02 = Verifier.getCaseById('PY02');
const rBool = Verifier.runSingle(py02, 'n = int(input())\nprint(True)', 1, 1);
ck(!rBool.pass && rBool.stdoutText === 'True', 'In "True" không được tính đạt cho kết quả 1');

const vmEof = PythonVM.run('a = input()\nb = input()\nprint(a)', '3');
ck(!vmEof.ok && vmEof.errorType === 'EOFError', 'Gọi input() hết dòng phải báo EOFError');

const vmCmp = PythonVM.run('print("5" < 3)', '');
ck(!vmCmp.ok && vmCmp.errorType === 'TypeError', 'So sánh "5" < 3 phải báo TypeError');

// 6. Syntax errors & explicit rejection of unsupported subset constructs
const blockedOrErrorSamples = [
  'import sys\nprint(1)',
  'from os import path\nprint(1)',
  'x = sys.stdin.readline()',
  'eval("1+1")',
  'while True:\n    x = 1\nprint(1)',
  'for i in range(1, 5000):\n    x = i\nprint(x)',
  'a = 5 // 0\nprint(a)',
  'x = 07\nprint(x)',
  'if 1 = 1:\n    print(1)',
  'if :\n    print(1)',
  'break',
  'a = 1; b = 2; print(a)',
  'a = 3\nprint(f"{a}")',
  'print(1, end="")',
  'x = None\nprint(x)',
  'a = b = 1\nprint(a)',
  'True = 1\nprint(True)',
  'if True:\n    x = 1\n  x = 2\nprint(x)'
];
for (const bad of blockedOrErrorSamples) {
  const res = PythonVM.run(bad, '1');
  ck(!res.ok && typeof res.error === 'string' && res.error.length > 0, `Phải báo lỗi / từ chối an toàn: ${bad}`);
}

// 7. Out-of-range custom input rejections
const sc01 = Verifier.getCaseById('SC01');
ck(!Verifier.runCustom(sc01, Verifier.getGuidedProgram(sc01, 1), '999').valid, 'SC01 chặn 999 ngoài miền');
const py05 = Verifier.getCaseById('PY05');
ck(!Verifier.runCustom(py05, py05.solutionCode, '10 0').valid, 'PY05 chặn b = 0');
const py46 = Verifier.getCaseById('PY46');
ck(!Verifier.runCustom(py46, py46.solutionCode, '10 5').valid, 'PY46 chặn a > b');
const py41 = Verifier.getCaseById('PY41');
ck(!Verifier.runCustom(py41, py41.solutionCode, '3 4').valid, 'PY41 chặn tổng lẻ');

console.log(JSON.stringify({
  status: 'PASS',
  cases: Cases.length,
  totalGuidedRuns: totalRuns,
  cpythonOracleRuns: cpythonRuns,
  altMultiLineCpythonRuns: altPyRes.length,
  semanticCpythonRuns: semanticsParityCases.length,
  customInputSampleRuns: customRuns,
  blockedOrErrorChecks: blockedOrErrorSamples.length,
  totalAssertions: checks
}, null, 2));
