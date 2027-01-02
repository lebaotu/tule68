#!/usr/bin/env node
/*
 * Bộ kiểm thử lõi độc lập — Xưởng Gỡ Lỗi Giai đoạn 1.
 * Kiểm tra:
 * 1. Đủ 20 mã (10 Scratch + 10 Python), mỗi kho đúng 4 Dễ · 4 Trung bình · 2 Nâng cao.
 * 2. Đối chiếu 100% 240 tổ hợp (20 bài × 3 phương án M0.2 × 4 ca) với oracle độc lập.
 * 3. Đối chiếu 120 lần chạy CPython thật (python3) + các biến thể học sinh tự gõ nhiều dòng.
 * 4. Kiểm tra giới hạn an toàn (cấm import/sys/stdin/eval, chống vòng lặp vô hạn, chia cho 0, custom input).
 */
'use strict';

const assert = require('node:assert/strict');
const { execFileSync } = require('node:child_process');
const PythonVM = require('../core/python-vm.js');
const ScratchVM = require('../core/scratch-vm.js');
const Cases = require('../data/cases.js');
const Verifier = require('../core/verifier.js');

let checks = 0;
const ck = (cond, msg) => {
  checks++;
  assert.ok(cond, msg);
};

// 1. Structural & quota checks
ck(Cases.length === 20, 'Phải có đúng 20 hồ sơ');
const ids = new Set(Cases.map((c) => c.id));
ck(ids.size === 20, '20 mã ID phải không trùng');

for (const kind of ['Scratch', 'Python']) {
  const list = Cases.filter((c) => c.kind === kind);
  ck(list.length === 10, `${kind} phải có 10 bài`);
  ck(list.filter((c) => c.level === 'Dễ').length === 4, `${kind} phải có 4 bài Dễ`);
  ck(list.filter((c) => c.level === 'Trung bình').length === 4, `${kind} phải có 4 bài Trung bình`);
  ck(list.filter((c) => c.level === 'Nâng cao').length === 2, `${kind} phải có 2 bài Nâng cao`);
}

// 2. Verify all 20 cases x 3 guided options x 4 fixtures = 240 runs
let totalRuns = 0;
let cpythonRuns = 0;

function runCPython(code, input) {
  const inputStr = Array.isArray(input) ? input.join(' ') + '\n' : String(input) + '\n';
  const out = execFileSync('python3', ['-c', code], {
    input: inputStr,
    encoding: 'utf8',
    timeout: 2000
  }).trim();
  return /^-?\d+$/.test(out) ? parseInt(out, 10) : out;
}

for (const c of Cases) {
  ck(c.tests.length === 4, `${c.id} phải có đủ 4 ca kiểm gốc`);
  ck(c.hints.length === 3, `${c.id} phải có 3 tầng gợi ý`);
  ck(c.reasons.length === 3 && c.reasons.filter((r) => r.correct).length === 1, `${c.id} phải có đúng 1 lý do đúng`);
  ck(c.prediction && c.prediction.choices.length === 3, `${c.id} phải có bước dự đoán`);

  const optPassFlags = [];
  for (let opt = 0; opt < 3; opt++) {
    const prog = Verifier.getGuidedProgram(c, opt);
    const v = Verifier.verifyAll(c, prog);
    optPassFlags.push(v.allPass);

    for (let j = 0; j < c.tests.length; j++) {
      const [inp, exp] = c.tests[j];
      const r = v.results[j];
      ck(r.ok, `${c.id} opt=${opt} test=${j} phải chạy không lỗi: ${r.error}`);
      ck(exp === c.oracle(inp), `${c.id} test=${j} khớp oracle`);
      ck(r.expected === exp, `${c.id} expected`);
      ck(r.pass === (r.out === exp), `${c.id} pass flag`);
      ck(r.trace.length >= 2 && r.trace[0].line === -1, `${c.id} trace khởi đầu hợp lệ`);
      const maxLine = c.kind === 'Python'
        ? prog.split('\n').length
        : ScratchVM.flattenBlocks(prog).length;
      ck(r.trace.every((f) => f.line >= -1 && f.line < maxLine), `${c.id} line bounds`);
      // Deterministic check
      const r2 = Verifier.runFixture(c, prog, j);
      ck(JSON.stringify(r2) === JSON.stringify(r), `${c.id} deterministic`);
      totalRuns++;

      // CPython oracle comparison for all 10 Python cases x 3 opts x 4 tests = 120 runs
      if (c.kind === 'Python') {
        const pyOut = runCPython(prog, inp);
        ck(r.out === pyOut, `${c.id} opt=${opt} test=${j}: PythonVM (${r.out}) !== CPython (${pyOut})`);
        cpythonRuns++;
      }
    }
  }

  ck(optPassFlags.filter(Boolean).length === 1, `${c.id} phải có đúng 1 phương án đúng`);
  ck(!optPassFlags[0], `${c.id} mã lỗi gốc (opt 0) không được đạt đủ 4/4 ca`);
}

// 3. Test alternative multi-line student Python edits against real CPython
const altStudentTests = [
  {
    id: 'PY02',
    code: 'n = int(input())\ntong = 0\ni = 1\nwhile i <= n:\n    tong += i\n    i += 1\nprint(tong)'
  },
  {
    id: 'PY04',
    code: "s = input()\ndem = 0\nfor c in s:\n    if c == 'A':\n        dem += 1\n    elif c == 'a':\n        dem += 1\nprint(dem)"
  },
  {
    id: 'PY06',
    code: 'a, b = map(int, input().split())\ncv = a + b + a + b\nprint(cv)'
  },
  {
    id: 'PY07',
    code: 'a, b = map(int, input().split())\nif a < b:\n    print(b)\nelse:\n    print(a)'
  }
];

let altCpythonRuns = 0;
for (const alt of altStudentTests) {
  const c = Verifier.getCaseById(alt.id);
  const v = Verifier.verifyAll(c, alt.code);
  ck(v.allPass, `Alternative solution for ${alt.id} should pass all 4 tests`);
  for (const [inp] of c.tests) {
    const pyOut = runCPython(alt.code, inp);
    const vmOut = Verifier.runSingle(c, alt.code, inp).out;
    ck(vmOut === pyOut, `Alt ${alt.id} mismatch: ${vmOut} vs ${pyOut}`);
    altCpythonRuns++;
  }
}

// 4. Security, syntax & loop safety limits
const blockedSamples = [
  'import sys\nprint(1)',
  'from os import path\nprint(1)',
  'x = sys.stdin.readline()',
  'eval("1+1")',
  'while True:\n    x = 1\nprint(1)',
  'for i in range(1, 5000):\n    x = i\nprint(x)',
  'a = 5 // 0\nprint(a)'
];
for (const bad of blockedSamples) {
  const res = PythonVM.run(bad, '1');
  ck(!res.ok && typeof res.error === 'string' && res.error.length > 0, `Phải chặn an toàn: ${bad}`);
}

// 5. Custom input validation & oracle
const sc01 = Verifier.getCaseById('SC01');
const sc01Fix = Verifier.getGuidedProgram(sc01, 1);
const customOk = Verifier.runCustom(sc01, sc01Fix, '9');
ck(customOk.valid && customOk.result.pass && customOk.result.out === 9, 'SC01 custom input hợp lệ');
const customBad = Verifier.runCustom(sc01, sc01Fix, '999');
ck(!customBad.valid && customBad.error.length > 0, 'SC01 custom input ngoài miền bị từ chối');

const py05 = Verifier.getCaseById('PY05');
const py05BadDiv = Verifier.runCustom(py05, py05.solutionCode, '10 0');
ck(!py05BadDiv.valid, 'PY05 phải chặn b = 0 ngoài miền hợp lệ');
const py05Good = Verifier.runCustom(py05, py05.solutionCode, '23 6');
ck(py05Good.valid && py05Good.result.pass && py05Good.result.out === 5, 'PY05 custom input 23 6 -> dư 5');

console.log(JSON.stringify({
  status: 'PASS',
  cases: Cases.length,
  totalGuidedRuns: totalRuns,
  cpythonOracleRuns: cpythonRuns,
  altMultiLineCpythonRuns: altCpythonRuns,
  securityChecks: blockedSamples.length,
  totalAssertions: checks
}, null, 2));
