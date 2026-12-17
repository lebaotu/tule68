'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const read = (file) => fs.readFileSync(path.join(__dirname, file), 'utf8');

const memStore = {};
const mockStorage = {
  getItem: (k) => (Object.prototype.hasOwnProperty.call(memStore, k) ? memStore[k] : null),
  setItem: (k, v) => { memStore[k] = String(v); },
  removeItem: (k) => { delete memStore[k]; }
};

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
  localStorage: mockStorage,
  atob: (s) => Buffer.from(s, 'base64').toString('binary')
});
vm.runInContext('var window = globalThis;', context);

for (const file of ['js/zip.js', 'data/scratch-assets.js', 'data/bank.js', 'js/illust-gen.js', 'js/scratch-gen.js', 'js/history.js', 'js/export.js']) {
  vm.runInContext(read(file), context);
}

const sample = context.D1_BANK.find((x) => x.code === 'D1-H21');
assert.ok(sample, 'Phải có đề mẫu mới D1-H21');

// 1. Kiểm tra dàn trang HTML A4 cho đề thi (có đủ 2 hình minh họa) và đáp án riêng
const examHtml = context.D1Export.renderExamPaperHtml(sample);
assert.ok(examHtml.includes('CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM'));
assert.ok(examHtml.includes('TRƯỜNG TIỂU HỌC HUỲNH NGỌC HUỆ'));
assert.ok(examHtml.includes('Họ và tên thí sinh'));
assert.ok(examHtml.includes('Hình 1. Cảnh bắt đầu'), 'Đề thi phải có Hình 1. Cảnh bắt đầu');
assert.ok(examHtml.includes('Hình 2. Kết quả mong đợi'), 'Đề thi phải có Hình 2. Kết quả mong đợi');
assert.ok(examHtml.includes('<svg'), 'Đề thi phải nhúng hình minh họa SVG');
assert.ok(examHtml.includes('PHẦN 1 – KỊCH BẢN CƠ BẢN') || examHtml.includes('Phần 1 – Kịch bản cơ bản'));
assert.ok(examHtml.includes('PHẦN 2 – MỞ RỘNG SÁNG TẠO') || examHtml.includes('Phần 2 – Mở rộng sáng tạo'));

const ansHtml = context.D1Export.renderAnswerPaperHtml(sample);
assert.ok(ansHtml.includes('ĐÁP ÁN VÀ HƯỚNG DẪN CHẤM'));
assert.ok(ansHtml.includes('TỔNG CỘNG'));
assert.ok(ansHtml.includes('10,0'));

// 2. Kiểm tra xuất Word (.docx) và gói trọn bộ (.zip) phân biệt chế độ HS / GV
const examDocx = context.D1Export.buildExamDocxBytes(sample);
const ansDocx = context.D1Export.buildAnswerDocxBytes(sample);
assert.equal(examDocx[0], 0x50); assert.equal(examDocx[1], 0x4b);
assert.equal(ansDocx[0], 0x50); assert.equal(ansDocx[1], 0x4b);

const zipStudent = context.D1Export.buildFullPackageZipBytes(sample, false);
const zipTeacher = context.D1Export.buildFullPackageZipBytes(sample, true);
assert.ok(zipTeacher.length > zipStudent.length + 10000, 'Gói giáo viên phải kèm thêm đáp án Word và .sb3 đáp án');
assert.ok(Buffer.from(zipTeacher).includes(Buffer.from('04_Minh_hoa/')), 'Gói ZIP phải có thư mục 04_Minh_hoa chứa 2 hình minh họa');

// 3. Kiểm tra Lịch sử đề, cảnh báo trùng lặp và xuất/nhập JSON
assert.equal(context.D1History.list().length, 0);
assert.equal(context.D1History.checkSimilarity(sample).similar, false);

context.D1History.save(sample);
assert.equal(context.D1History.list().length, 1);

const simExact = context.D1History.checkSimilarity(sample);
assert.equal(simExact.similar, true, 'Phải cảnh báo khi đề mới trùng đề đã lưu');

const exportedJson = context.D1History.exportJson();
context.D1History.clear();
assert.equal(context.D1History.list().length, 0);

const impRes = context.D1History.importJson(exportedJson);
assert.equal(impRes.added, 1);
assert.equal(context.D1History.list().length, 1);

console.log('ĐẠT: Kiểm tra xuất Word/ZIP, dàn trang A4, lịch sử đề, cảnh báo trùng lặp và xuất/nhập JSON.');
