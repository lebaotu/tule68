/* ===== Nạp và quản lý cấu trúc ngân hàng bài Tin học trẻ Bảng A1 (mở rộng đa ngôn ngữ) ===== */
(function (global) {
  'use strict';

  const THT_CATEGORIES = [
    { id: 'so-hoc', name: 'Số học và chia hết' },
    { id: 'chu-so', name: 'Chữ số và cấu tạo số' },
    { id: 'day-so', name: 'Dãy số và quy luật' },
    { id: 'chu-ky', name: 'Chu kỳ và vòng tròn' },
    { id: 'xau-ky-tu', name: 'Xâu ký tự và mật mã' },
    { id: 'thoi-gian', name: 'Thời gian và lịch' },
    { id: 'danh-sach', name: 'Dãy phần tử và thống kê' },
    { id: 'dem-to-hop', name: 'Đếm và tổ hợp' },
    { id: 'mo-phong', name: 'Mô phỏng và trò chơi' },
    { id: 'luoi-hinh', name: 'Lưới ô và đo lường' },
    { id: 'toi-uu', name: 'Tối ưu và tham lam' },
    { id: 'thuc-te', name: 'Toán thực tế và tiêu dùng' }
  ];

  const THT_DIFF_META = {
    easy: { label: 'Dễ', cls: 'tag-easy' },
    medium: { label: 'Trung bình', cls: 'tag-med' },
    hard: { label: 'Nâng cao', cls: 'tag-hard' }
  };

  const THT_OUT_META = {
    number: 'Một số',
    yes_no: 'YES / NO',
    string: 'Xâu ký tự',
    multi_num: 'Nhiều số trên 1 dòng',
    multi_line: 'Nhiều dòng'
  };

  const THT_LEVELS = {
    phuong: {
      id: 'phuong',
      label: 'Cấp phường',
      duration: 90,
      scaleDesc: '2,5 × 4 = 10 điểm',
      totalPoints: 10,
      defaultMix: ['easy', 'easy', 'medium', 'hard'],
      weights: [2.5, 2.5, 2.5, 2.5]
    },
    thanhpho: {
      id: 'thanhpho',
      label: 'Cấp thành phố',
      duration: 100,
      scaleDesc: '2,5 × 4 = 10 điểm',
      totalPoints: 10,
      defaultMix: ['easy', 'medium', 'medium', 'hard'],
      weights: [2.5, 2.5, 2.5, 2.5]
    },
    tinh: {
      id: 'tinh',
      label: 'Cấp tỉnh',
      duration: 120,
      scaleDesc: '20 + 20 + 30 + 30 = 100 điểm',
      totalPoints: 100,
      defaultMix: ['easy', 'medium', 'hard', 'hard'],
      weights: [20, 20, 30, 30]
    }
  };

  global.THT_BANK_BATCHES = global.THT_BANK_BATCHES || [];
  global.THT_META = {
    categories: THT_CATEGORIES,
    catMap: Object.fromEntries(THT_CATEGORIES.map(function (c) { return [c.id, c.name]; })),
    diff: THT_DIFF_META,
    out: THT_OUT_META,
    levels: THT_LEVELS,
    supportedLanguages: ['python']
  };

  global.THT_GET_DEFAULT_BANK = function () {
    const seen = new Set();
    const all = [];
    for (let i = 0; i < global.THT_BANK_BATCHES.length; i++) {
      const batch = global.THT_BANK_BATCHES[i];
      if (!Array.isArray(batch)) continue;
      for (let j = 0; j < batch.length; j++) {
        const p = batch[j];
        if (!p || !p.id || seen.has(p.id)) continue;
        seen.add(p.id);
        if (!p.language) p.language = 'python';
        all.push(p);
      }
    }
    return all;
  };
})(window);
