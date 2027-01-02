/*
 * Xưởng Gỡ Lỗi · Giai đoạn 2 — 80 bìa minh họa SVG ngữ nghĩa riêng cho SC11–SC50 và PY11–PY50.
 * Dùng chung bảng màu & hình học kỹ thuật Visual+ Signal từ Covers, không lặp lại bìa mặc định.
 */
(function (global) {
  'use strict';

  const Covers = global.ThtLab && global.ThtLab.Covers;
  if (!Covers) return;
  const { C, rect, box, circ, txt, p, robot } = Covers;

  const rayCover = (fromX, toX, arrowTxt, subTxt, dirLeft) =>
    p('M26 98H294', '#79b5b2', 3) +
    [48, 104, 160, 216, 272].map((x) => p(`M${x} 91v14`, '#8ec4c2', 1.8)).join('') +
    robot(fromX, 58, 0.88) +
    (dirLeft
      ? p(`M${fromX - 24} 54Q${(fromX + toX) / 2} 24 ${toX + 12} 54`, C.gold, 3, 'stroke-dasharray="6 5"') +
        p(`M${toX + 18} 44l-10 10 12 6`, C.gold, 3)
      : p(`M${fromX + 24} 54Q${(fromX + toX) / 2} 24 ${toX - 12} 54`, C.gold, 3, 'stroke-dasharray="6 5"') +
        p(`M${toX - 18} 44l10 10-12 6`, C.gold, 3)) +
    circ(toX, 98, 8, C.gold) +
    txt((fromX + toX) / 2, 24, arrowTxt, 13, C.gold, 800) +
    txt(160, 134, subTxt, 13, C.cream, 800);

  const compassCover = (startDeg, turnLabel, arrowPath, subTxt) =>
    p('M52 84H268M160 18v120', '#86b9be', 2) +
    txt(160, 15, startDeg, 12, C.cream, 800) +
    p(arrowPath, C.gold, 3.5) +
    robot(160, 84, 0.82) +
    txt(234, 42, turnLabel, 15, C.gold, 800) +
    txt(160, 146, subTxt, 12, C.cream, 800);

  const bagCover = (perTxt, caption, colors) =>
    [48, 124, 200].map((x, i) =>
      `<g>
        <rect x="${x}" y="38" width="58" height="64" rx="12" fill="${colors[i]}" stroke="${C.ink}" stroke-width="1.5"/>
        <text x="${x + 29}" y="77" text-anchor="middle" fill="${C.ink}" font-size="18" font-weight="800">${perTxt}</text>
      </g>`
    ).join('') +
    txt(160, 130, caption, 13, C.cream, 800);

  const gateCover = (badgeTxt, subTxt, barFill = C.teal) =>
    rect(46, 20, 96, 112, barFill, 12) +
    rect(56, 30, 36, 92, C.slate, 6) +
    rect(96, 30, 36, 92, C.slate, 6) +
    circ(86, 76, 4, C.gold) +
    circ(102, 76, 4, C.gold) +
    box(168, 42, 104, 52, C.gold, badgeTxt, C.ink, 21) +
    txt(220, 120, subTxt, 13, C.cream, 800);

  const meterCover = (badgeTxt, subTxt, topFill = C.coral, botFill = C.teal) =>
    rect(50, 20, 68, 108, C.slate, 16, 'stroke="#79b4b3" stroke-width="2"') +
    circ(84, 52, 18, topFill) +
    circ(84, 96, 18, botFill) +
    p('M124 74h34', C.cream, 3, 'stroke-dasharray="5 5"') +
    box(164, 44, 104, 56, C.gold, badgeTxt, C.ink, 22) +
    txt(216, 126, subTxt, 13, C.cream, 800);

  const gridCover = (rows, cols, missingCol, subTxt) => {
    const cw = cols > 5 ? 28 : cols > 4 ? 32 : 38;
    const gap = 6;
    const totalW = cols * cw + (cols - 1) * gap;
    const startX = Math.round(170 - totalW / 2);
    const cells = [];
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        cells.push(rect(startX + c * (cw + gap), 24 + r * 30, cw, 22, c === missingCol ? C.gold : C.teal, 6));
      }
    }
    return cells.join('') + txt(44, 68, 'n', 22, C.cream, 800) + txt(44, 86, 'hàng', 11, '#b8e0d8') + txt(160, 136, subTxt, 13, C.gold, 800);
  };

  const clockCover = (deltaTxt, subTxt, boxFill = C.gold) =>
    circ(104, 72, 44, C.cream) +
    circ(104, 72, 36, C.slate) +
    p('M104 44v28l20 12', C.teal, 4) +
    circ(104, 72, 4, C.gold) +
    p('M158 72h26', C.cream, 3) +
    box(190, 46, 92, 52, boxFill, deltaTxt, C.ink, 22) +
    txt(236, 124, subTxt, 13, C.cream, 800);

  const formulaCover = (aTxt, opTxt, bTxt, resTxt, subTxt) =>
    box(24, 42, 62, 54, C.teal, aTxt, C.ink, 20) +
    txt(110, 77, opTxt, 26, C.gold, 800) +
    box(134, 42, 62, 54, C.blue, bTxt, C.ink, 20) +
    txt(216, 77, '=', 26, C.cream, 800) +
    box(236, 42, 60, 54, C.gold, resTxt, C.ink, 20) +
    txt(160, 128, subTxt, 13, C.cream, 800);

  const stripCover = (nums, hlFn, subTxt) =>
    nums.map((n, i) => {
      const w = nums.length > 5 ? 42 : 50;
      const gap = nums.length > 5 ? 8 : 12;
      const sx = Math.round(160 - (nums.length * w + (nums.length - 1) * gap) / 2);
      const hit = hlFn(n, i);
      return box(sx + i * (w + gap), 40, w, 50, hit ? C.teal : C.slate, String(n), hit ? C.ink : C.cream, 19);
    }).join('') +
    p('M34 104H286', C.gold, 2.5) +
    txt(160, 132, subTxt, 13, C.cream, 800);

  const tapeCover = (chars, hlFn, subTxt) =>
    chars.map((ch, i) => {
      const hit = hlFn(ch);
      return box(24 + i * 56, 36, 48, 56, hit ? C.violet : C.slate, ch === ' ' ? '␣' : ch, hit ? C.ink : C.cream, 22);
    }).join('') +
    txt(160, 130, subTxt, 13, C.gold, 800);

  const EXTRA_SCENES = {
    /* ============ SCRATCH SC11–SC50 ============ */
    SC11: () => rayCover(228, 100, '−3 ô', 'Lùi sang trái n − 3', true),
    SC12: () => meterCover('≥ 37°', 'Cảnh báo nhiệt độ', C.coral, C.teal),
    SC13: () => [0, 1, 2, 3, 4].map((i) => circ(54 + i * 52, 58, 17, i < 2 ? C.gold : C.coral)).join('') + box(82, 98, 156, 34, C.teal, '2 sẵn + n quả', C.ink, 15),
    SC14: () => clockCover('−5s', 'Đếm ngược 5 giây', C.coral),
    SC15: () => compassCover('90° → 0°', '−90°', 'M210 84A50 50 0 0 0 160 34l-9 10m9-10 10 9', 'Lên trục y dương'),
    SC16: () => bagCover('+5', 'Cộng dồn 5 điểm / xu', [C.gold, C.teal, C.blue]),
    SC17: () => gateCover('< 12', 'Vé thiếu nhi dưới 12', C.blue),
    SC18: () => p('M30 88H290', '#8ec4c2', 3) + robot(64, 54, 0.85) + p('M90 42H242l-12-8m12 8-12 8', C.teal, 3.5) + txt(166, 32, '+4 ô', 13, C.teal, 800) + p('M242 112H166l12-8m-12 8 12 8', C.gold, 3.5) + txt(204, 138, '−2 ô (ròng +2)', 12, C.gold, 800),
    SC19: () => circ(48, 72, 15, C.gold) + p('M70 72h54l-10-8m10 8-10 8', C.cream, 3) + txt(96, 54, '× 3', 16, C.gold, 800) + [0, 1, 2, 3, 4, 5, 6, 7, 8].map((i) => circ(164 + (i % 3) * 34, 42 + Math.floor(i / 3) * 28, 8, C.teal)).join('') + txt(206, 134, '1 → 3 → 9 → 27', 13, C.cream, 800),
    SC20: () => gridCover(3, 5, 4, 'Đủ 5 chậu mỗi luống'),

    SC21: () => bagCover('+4', '4 cái bánh mỗi hộp', [C.teal, C.gold, C.blue]),
    SC22: () => gateCover('≥ 120', 'Cao từ 120 cm', C.teal),
    SC23: () => clockCover('+10', 'Tăng nhanh 10 nhịp', C.teal),
    SC24: () => [0, 1, 2, 3].map((i) => rect(46 + i * 62, 34, 42, 46, i % 2 ? C.gold : C.coral, 14)).join('') + box(88, 98, 144, 34, C.teal, 'đèn = 0 → 2n', C.ink, 15),
    SC25: () => p('M30 88H290', '#8ec4c2', 3) + circ(86, 88, 7, C.gold) + robot(86, 52, 0.86) + p('M112 42H248l-12-8m12 8-12 8', C.teal, 3) + p('M248 112H112l12-8m-12 8 12 8', C.gold, 3) + txt(176, 138, 'Vạch 1 · +5 rồi −5', 12, C.cream, 800),
    SC26: () => meterCover('≤ 20%', 'Báo sạc pin yếu', C.coral, C.gold),
    SC27: () => compassCover('0° → −90°', '−90°', 'M160 34A50 50 0 0 0 110 84l10-10m-10 10-9-10', 'Sang trái trục −x'),
    SC28: () => bagCover('+10k', 'Cộng dồn 10k mỗi ngày', [C.gold, C.violet, C.teal]),
    SC29: () => gridCover(3, 6, 5, 'Khay đủ 6 quả mỗi hàng'),
    SC30: () => box(32, 54, 42, 38, C.gold, '2', C.ink, 20) + p('M84 72h54l-10-8m10 8-10 8', C.cream, 3) + txt(110, 54, '× 2', 16, C.gold, 800) + [0, 1, 2, 3, 4, 5, 6, 7].map((i) => rect(160 + (i % 4) * 32, 42 + Math.floor(i / 4) * 30, 24, 22, C.violet, 6)).join('') + txt(218, 128, '2 → 4 → 8 → 16', 13, C.cream, 800),

    SC31: () => rayCover(76, 244, '+2 ô / bước', 'Bước đôi: đích 2 × n', false),
    SC32: () => meterCover('= 0s', 'Chuông báo hết giờ', C.gold, C.slate),
    SC33: () => [0, 1, 2, 3, 4].map((i) => circ(54 + i * 52, 54, 15, C.violet)).join('') + box(82, 96, 156, 36, C.teal, '5 sẵn + n hạt', C.ink, 15),
    SC34: () => clockCover('+7 ngày', 'Cộng đúng 1 tuần', C.blue),
    SC35: () => gateCover('≥ 90', 'Huy chương Vàng', C.gold),
    SC36: () => p('M30 88H290', '#8ec4c2', 3) + robot(68, 54, 0.85) + p('M94 42H244l-12-8m12 8-12 8', C.teal, 3) + txt(168, 32, 'Duỗi +4', 12, C.teal, 800) + p('M244 112H196l12-8m-12 8 12 8', C.gold, 3) + txt(206, 138, 'Co −1 (ròng +3)', 12, C.gold, 800),
    SC37: () => bagCover('+2', '2 cây bút mỗi bàn', [C.blue, C.teal, C.gold]),
    SC38: () => compassCover('0° → 180°', '180°', 'M160 34A50 50 0 1 1 160 134l-10-10m10 10 10-10', 'Đi xuống trục −y'),
    SC39: () => gridCover(3, 2, 1, 'Đúng 2 ô đen mỗi hàng'),
    SC40: () => [1, 2, 3, 4].map((v, i) => rect(46 + i * 60, 100 - v * 18, 42, v * 18, i === 3 ? C.gold : C.teal, 7) + txt(67 + i * 60, 92 - v * 18, '+' + v, 13, C.cream, 800)).join('') + txt(160, 134, 'Bậc thang 1 + 2 + … + n', 13, C.gold, 800),

    SC41: () => bagCover('+5', '5 quả cam mỗi túi', [C.gold, C.coral, C.teal]),
    SC42: () => gateCover('≤ 8t', 'Tải trọng tối đa 8 tấn', C.blue),
    SC43: () => clockCover('−3 bậc', 'Lùi nhanh 3 bậc', C.coral),
    SC44: () => [0, 1, 2].map((i) => box(44 + i * 82, 34, 68, 48, C.teal, '+3', C.ink, 21)).join('') + box(84, 98, 152, 34, C.gold, 'điểm = 0 → 3n', C.ink, 15),
    SC45: () => p('M30 88H290', '#8ec4c2', 3) + robot(64, 54, 0.85) + p('M90 42H252l-12-8m12 8-12 8', C.teal, 3) + txt(172, 32, 'Tiến +5', 12, C.teal, 800) + p('M252 112H184l12-8m-12 8 12 8', C.gold, 3) + txt(212, 138, 'Lùi −2 (ròng +3)', 12, C.gold, 800),
    SC46: () => meterCover('≥ 1', 'Có người bật đèn', C.slate, C.teal),
    SC47: () => bagCover('+6', '6 quyển sách mỗi kệ', [C.violet, C.blue, C.teal]),
    SC48: () => compassCover('180° → 90°', '−90°', 'M160 132A48 48 0 0 0 208 84l-10 9m10-9 10 9', 'Rẽ sang phải +x'),
    SC49: () => [2, 4, 6, 8].map((v, i) => box(34 + i * 66, 40, 52, 50, i === 3 ? C.gold : C.teal, String(v), C.ink, 20)).join('') + txt(160, 128, 'Tổng chẵn 2 + 4 + … + 2n', 13, C.cream, 800),
    SC50: () => gridCover(2, 3, -1, 'Mỗi ô tường gắn 2 viên'),

    /* ============ PYTHON PY11–PY50 ============ */
    PY11: () => rect(82, 32, 156, 76, C.teal, 10, `stroke="${C.cream}" stroke-width="2"`) + txt(160, 76, 'a × b', 22, C.ink, 800) + txt(160, 22, 'a', 14, C.gold, 800) + txt(64, 74, 'b', 14, C.gold, 800) + txt(160, 134, 'Diện tích HCN', 13, C.cream, 800),
    PY12: () => clockCover('× 60', 'Đổi giờ → phút', C.teal),
    PY13: () => formulaCover('a', '−', 'b', 'a−b', 'Đúng thứ tự hiệu a − b'),
    PY14: () => box(50, 76, 74, 42, C.teal, '3', C.ink, 22) + box(196, 36, 74, 82, C.blue, '7', C.ink, 22) + txt(160, 78, '&lt;', 28, C.gold, 800) + p('M50 66h74', C.gold, 3.5) + txt(87, 138, 'Số nhỏ hơn', 13, C.cream, 800),
    PY15: () => [0, 1, 2, 3, 4].map((i) => box(30 + i * 54, 44, 44, 48, C.teal, '3', C.ink, 20)).join('') + txt(160, 126, 'Thương nguyên a // b', 14, C.gold, 800),
    PY16: () => stripCover([1, 2, 3, 4, 5], (n) => n % 2 === 1, 'i % 2 == 1 · Số lẻ'),
    PY17: () => stripCover([2, 4, 6], () => true, 'range(2, n + 1, 2)'),
    PY18: () => box(60, 34, 76, 58, C.blue, '4', C.ink, 26) + box(184, 34, 76, 58, C.teal, '7', C.ink, 26) + p('M140 52h40m-8-8 8 8-8 8M180 76h-40m8-8-8 8 8 8', C.gold, 2.6) + txt(160, 126, '47 → 74 · Đảo chữ số', 13, C.cream, 800),
    PY19: () => stripCover([1, 2, 3, 4], () => true, 'gt = 1 · Giai thừa n!'),
    PY20: () => tapeCover(['h', 'o', 'c', ' ', 'i'], (c) => 'aeiou'.includes(c), 'Đủ 5 nguyên âm a,e,i,o,u'),

    PY21: () => rect(116, 26, 88, 88, C.blue, 10, `stroke="${C.gold}" stroke-width="3"`) + txt(160, 76, '4 × a', 20, C.ink, 800) + txt(160, 138, 'Chu vi hình vuông', 13, C.cream, 800),
    PY22: () => box(24, 44, 56, 50, C.teal, 'a', C.ink, 22) + txt(96, 76, '+', 24, C.gold, 800) + box(112, 44, 56, 50, C.blue, 'b', C.ink, 22) + txt(184, 76, '+', 24, C.gold, 800) + box(200, 44, 56, 50, C.gold, 'c', C.ink, 22) + txt(160, 128, 'Đủ cả ba số hạng', 13, C.cream, 800),
    PY23: () => box(44, 42, 86, 54, C.coral, '−7', C.ink, 24) + p('M138 69h44l-10-8m10 8-10 8', C.cream, 3) + box(192, 42, 86, 54, C.teal, '|7|', C.ink, 24) + txt(160, 128, 'Giá trị tuyệt đối |x|', 13, C.cream, 800),
    PY24: () => clockCover('× 24', 'Đổi ngày → giờ', C.gold),
    PY25: () => stripCover([3, 4, 6, 7, 9], (n) => n % 3 === 0, 'i % 3 == 0 · Bội của 3'),
    PY26: () => box(40, 74, 64, 42, C.blue, '3', C.ink, 20) + box(128, 54, 64, 62, C.blue, '7', C.ink, 20) + box(216, 30, 64, 86, C.teal, '9', C.ink, 22) + p('M216 22h64', C.gold, 3.5) + txt(160, 138, 'Lớn nhất trong 3 số', 13, C.cream, 800),
    PY27: () => formulaCover('4', '×', '7', '28', 'Tích chuc * donvi'),
    PY28: () => tapeCover(['a', ' ', 'b', ' ', 'c'], (c) => c === ' ', 'Đếm khoảng trắng == \' \''),
    PY29: () => stripCover([1, 2, 3, 4], () => true, 'n // 10 · Đếm từng chữ số'),
    PY30: () => formulaCover('2', '+', '4+5', '11', 'Cộng từng chữ số n % 10'),

    PY31: () => `<polygon points="160,24 72,106 248,106" fill="${C.blue}" stroke="${C.gold}" stroke-width="3"/>` + p('M160 24v82', C.cream, 2, 'stroke-dasharray="4 4"') + txt(176, 74, 'h', 14, C.cream, 800) + txt(160, 126, '(a × h) // 2', 15, C.gold, 800),
    PY32: () => box(32, 40, 108, 52, C.teal, '5 × a', C.ink, 20) + txt(160, 74, '+', 26, C.gold, 800) + box(180, 40, 108, 52, C.gold, '3 × b', C.ink, 20) + txt(160, 128, 'Vở 5k · Bút 3k', 13, C.cream, 800),
    PY33: () => box(44, 40, 96, 54, C.teal, 'Chẵn → 1', C.ink, 17) + box(180, 40, 96, 54, C.slate, 'Lẻ → 0', C.cream, 17) + txt(160, 128, 'n % 2 == 0', 14, C.gold, 800),
    PY34: () => formulaCover('n', '×', 'n', 'n²', 'Bình phương n * n'),
    PY35: () => stripCover([1, 2, 3, 4, 5], (n) => n % 2 === 1, 'tong = tong + i (lẻ)'),
    PY36: () => [0, 1, 2].map((i) => box(34 + i * 64, 44, 52, 46, C.teal, '5', C.ink, 20)).join('') + box(226, 44, 52, 46, C.gold, '+2', C.ink, 19) + txt(160, 126, 'Làm tròn lên (a+b-1)//b', 13, C.cream, 800),
    PY37: () => tapeCover(['a', ' ', 'b', ' ', 'c'], (c) => c !== ' ', 'Khác dấu cách != \' \''),
    PY38: () => box(46, 36, 68, 58, C.gold, '4', C.ink, 28) + box(126, 36, 68, 58, C.slate, '7', C.cream, 24) + box(206, 36, 68, 58, C.slate, '2', C.cream, 24) + txt(160, 128, 'Hàng trăm: n // 100', 14, C.cream, 800),
    PY39: () => stripCover([2, 3, 6, 9, 12], (n) => n % 6 === 0, 'Chia hết 2 AND 3'),
    PY40: () => stripCover([1, 1, 2, 3, 5, 8], (n, i) => i >= 4, 'Fibonacci: a = b; b = c'),

    PY41: () => box(46, 40, 122, 52, C.teal, '(a + b)', C.ink, 21) + txt(190, 74, '//', 24, C.gold, 800) + box(214, 40, 60, 52, C.gold, '2', C.ink, 22) + txt(160, 128, 'Ngoặc ưu tiên cộng trước', 13, C.cream, 800),
    PY42: () => p('M34 78H286', '#8ec4c2', 3) + circ(84, 78, 8, C.blue) + circ(236, 78, 8, C.teal) + p('M92 60H228', C.gold, 3) + txt(160, 48, '|a − b| ≥ 0', 16, C.gold, 800) + txt(84, 108, 'a', 14, C.cream) + txt(236, 108, 'b', 14, C.cream) + txt(160, 136, 'Khoảng cách không âm', 12, C.cream, 800),
    PY43: () => box(36, 42, 104, 52, C.teal, 't × 7', C.ink, 21) + txt(162, 75, '+', 26, C.gold, 800) + box(184, 42, 96, 52, C.blue, 'd ngày', C.ink, 19) + txt(160, 128, 'Đổi tuần & ngày', 13, C.cream, 800),
    PY44: () => formulaCover('a', '−', '2×b', 'Còn', 'Mỗi bạn 2 viên kẹo'),
    PY45: () => stripCover([1, 2, 3, 4, 5, 6], (n) => 6 % n === 0, 'Đủ mọi ước 1..n (gồm n)'),
    PY46: () => stripCover([3, 4, 5, 6], () => true, 'Đoạn đóng range(a, b + 1)'),
    PY47: () => formulaCover('2×2', '×', '2', '2³=8', 'Lũy thừa nhân dồn kq * a'),
    PY48: () => tapeCover(['a', '0', '5', '9', 'b'], (c) => c >= '0' && c <= '9', '\'0\' <= c <= \'9\''),
    PY49: () => stripCover([1, 2, 3, 6], () => true, 'Tổng ước: tong + i'),
    PY50: () => stripCover([2, 4, 5, 8, 10], (n) => n !== 10, '(2 hoặc 5) AND không chia 10')
  };

  Covers.register(EXTRA_SCENES);
})(typeof window !== 'undefined' ? window : globalThis);
