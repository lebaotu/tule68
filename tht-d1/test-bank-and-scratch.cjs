'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const read = (file) => fs.readFileSync(path.join(__dirname, file), 'utf8');

// 1. Kiểm tra tính ngoại tuyến & nhẹ cho máy phòng Tin (không CDN, không blur, không backdrop-filter)
const html = read('index.html');
const css = read('css/app.css');
assert.ok(!/https?:\/\//i.test(html), 'index.html không được tải tài nguyên từ mạng');
assert.ok(!/https?:\/\//i.test(css), 'css/app.css không được tải tài nguyên từ mạng');
assert.ok(!/backdrop-filter/i.test(css), 'css/app.css không dùng backdrop-filter');
assert.ok(!/blur\s*\(/i.test(css), 'css/app.css không dùng blur()');
assert.ok(html.includes('assets/thay-giao-d1.svg'), 'Màn hình chào phải dùng linh vật thầy giáo tự vẽ');
assert.ok(!html.includes('scratch-cat.svg'), 'Không dùng mèo Scratch làm linh vật trên màn hình chào');
assert.ok(html.includes('Giấy phép và ghi công'), 'Thiếu mục Giấy phép và ghi công');
assert.ok(html.includes('© 2026 Lê Bảo Tú'), 'Thiếu thông báo bản quyền tác giả');
assert.ok(html.includes('Scratch Foundation'), 'Thiếu tuyên bố độc lập với Scratch Foundation');
assert.ok(html.includes('CC BY-SA 2.0'), 'Thiếu ghi công tài nguyên thư viện Scratch theo CC BY-SA 2.0');
assert.ok(html.includes('SIL Open Font License'), 'Thiếu ghi công giấy phép phông chữ SIL OFL');

// 2. Nạp các mô-đun JS vào ngữ cảnh độc lập
const context = vm.createContext({
  TextEncoder,
  Buffer,
  Uint8Array,
  Uint32Array,
  DataView,
  Date,
  Math,
  JSON,
  Set,
  Array,
  Object,
  String,
  Number,
  Boolean,
  RegExp,
  Error,
  atob: (s) => Buffer.from(s, 'base64').toString('binary')
});
vm.runInContext('var window = globalThis;', context);

for (const file of ['js/pin.js', 'js/zip.js', 'data/scratch-assets.js', 'data/bank.js', 'js/scratch-gen.js']) {
  vm.runInContext(read(file), context);
}

// 3. Kiểm tra thuật toán SHA-256 & MD5 thuần JS (chạy tốt trên file://)
assert.equal(
  context.D1Pin.sha256JsHex('abc'),
  'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
);
assert.equal(context.D1Pin.PIN_SALT, 'tule68-tht-a1:');
assert.equal(context.D1Pin.PIN_HASH, 'c290030edd0d8dfde33140c685543750438afd80d17f350665c0fd6ac9a66c56');
assert.equal(context.D1Zip.md5Str('abc'), '900150983cd24fb0d6963f7d28e17f72');

// 4. Kiểm tra ngân hàng 150 đề (50 mỗi mức), 300 hình minh họa SVG và tổng điểm = 10
const bank = context.D1_BANK;
assert.ok(Array.isArray(bank) && bank.length >= 150, 'Ngân hàng phải có ít nhất 150 đề');
const counts = { easy: 0, medium: 0, hard: 0 };
const titles = new Set();
const forbidden = /\b(game|games|hot|đập|bắn|ném|trộm|lậu)\b/i;

for (const ex of bank) {
  counts[ex.level] = (counts[ex.level] || 0) + 1;
  assert.equal(ex.duration, 60);
  const words = ex.title.trim().split(/\s+/);
  assert.ok(words.length >= 2 && words.length <= 5, 'Tên đề 2-5 từ: ' + ex.title);
  assert.equal(ex.title, ex.title.toUpperCase(), 'Tên đề phải IN HOA: ' + ex.title);
  assert.ok(!titles.has(ex.title), 'Trùng tên đề: ' + ex.title);
  titles.add(ex.title);
  const total = ex.rubric.reduce((s, r) => s + Number(r.maxPoints), 0);
  assert.ok(Math.abs(total - 10) < 1e-6, 'Tổng điểm phải = 10 cho ' + ex.code);
  assert.ok(!forbidden.test(JSON.stringify(ex)), 'Chứa từ cấm trong ' + ex.code);
  assert.ok(ex.illustrations && ex.illustrations.start && ex.illustrations.end, 'Thiếu 2 hình minh họa cho ' + ex.code);
  const sPath = path.join(__dirname, ex.illustrations.start);
  const ePath = path.join(__dirname, ex.illustrations.end);
  assert.ok(fs.existsSync(sPath) && fs.readFileSync(sPath, 'utf8').includes('<svg'), 'Thiếu tệp SVG Hình 1: ' + ex.illustrations.start);
  assert.ok(fs.existsSync(ePath) && fs.readFileSync(ePath, 'utf8').includes('<svg'), 'Thiếu tệp SVG Hình 2: ' + ex.illustrations.end);
}
assert.ok(counts.easy >= 50 && counts.medium >= 50 && counts.hard >= 50, 'Mỗi mức phải >= 50 đề');

// 5. Sinh thử .sb3 khởi đầu, .sprite3 và .sb3 đáp án cho toàn bộ 150 đề
for (const ex of bank) {
  const starter = context.D1ScratchGen.buildStarterSb3Bytes(ex);
  const answer = context.D1ScratchGen.buildAnswerSb3Bytes(ex);
  const sp3 = context.D1ScratchGen.buildSprite3Bytes(ex.sprites[0]);
  assert.equal(starter[0], 0x50); assert.equal(starter[1], 0x4b);
  assert.equal(answer[0], 0x50); assert.equal(answer[1], 0x4b);
  assert.equal(sp3[0], 0x50); assert.equal(sp3[1], 0x4b);
  assert.ok(answer.length > starter.length, 'Đáp án mẫu phải chứa khối lệnh dài hơn tệp khởi đầu: ' + ex.code);
}

console.log('ĐẠT: Kiểm tra offline, PIN, giấy phép, 300 hình minh họa, ngân hàng ' + bank.length + ' đề và sinh ' + (bank.length * 3) + ' tệp Scratch (.sb3/.sprite3) không lỗi.');
