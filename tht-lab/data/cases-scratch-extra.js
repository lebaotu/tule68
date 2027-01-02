/*
 * Xưởng Gỡ Lỗi · Giai đoạn 2 — 40 hồ sơ Scratch mới (SC11–SC50).
 * Chia 4 lô (Lô 2: SC11–20, Lô 3: SC21–30, Lô 4: SC31–40, Lô 5: SC41–50).
 * Mỗi lô đúng 4 Dễ · 4 Trung bình · 2 Nâng cao; tổng cộng 16 Dễ · 16 Trung bình · 8 Nâng cao.
 */
(function (global) {
  'use strict';

  function parseSingleInt(min, max, label) {
    return {
      label: label || `Nhập số nguyên n (${min} ≤ n ≤ ${max})`,
      placeholder: `Ví dụ: ${Math.min(max, Math.max(min, 5))}`,
      hint: `Miền hợp lệ: số nguyên từ ${min} đến ${max}.`,
      format: (v) => String(v),
      parse(raw) {
        const s = String(raw ?? '').trim();
        if (!/^-?\d+$/.test(s)) return { ok: false, error: 'Hãy nhập đúng một số nguyên (không nhập chữ hay ký tự lạ).' };
        const n = parseInt(s, 10);
        if (n < min || n > max) return { ok: false, error: `Số phải nằm trong khoảng từ ${min} đến ${max}.` };
        return { ok: true, value: n };
      }
    };
  }

  const SCRATCH_EXTRA = [
    /* ===================== LÔ 2 SCRATCH (SC11–SC20: 4 Dễ · 4 Trung bình · 2 Nâng cao) ===================== */
    {
      id: 'SC11', kind: 'Scratch', level: 'Dễ', vizType: 'robot_ray',
      title: 'Robot lùi nhầm chiều',
      goal: 'Đưa robot từ ô n lùi về trái 3 ô (n − 3)',
      desc: 'Robot đang đứng tại ô x = n. Khi bấm nút, robot phải lùi về bên trái đúng 3 ô.',
      tests: [[5, 2, 'Ca lộ lỗi'], [3, 0, 'Ca biên (về 0)'], [0, -3, 'Ca âm'], [9, 6, 'Ca mở rộng']],
      inputSpec: parseSingleInt(-1, 12, 'Nhập vị trí ban đầu n (−1 đến 12)'),
      oracle: (n) => n - 3,
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Đi sang trái trên trục x nghĩa là thay đổi x một lượng âm.',
      prediction: {
        testIndex: 0,
        question: 'Đang ở ô 5, chương trình ĐANG LỖI sẽ đưa robot tới ô nào?',
        choices: ['Ô 2 (lùi trái 3)', 'Ô 8 (tiến phải nhầm!)', 'Ô 4 (lùi 1)'],
        correctChoice: 1,
        explain: 'Khối đang thay đổi x một lượng +3 nên robot đi sang phải tới 5 + 3 = 8 thay vì lùi về 2.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm nút' },
        { id: 'b2', type: 'set', var: 'x', expr: { input: 'n' }, note: 'Đặt robot ở vị trí n' },
        { id: 'b3', type: 'change', var: 'x', delta: 3, note: 'Di chuyển robot' },
        { id: 'b4', type: 'say', var: 'x' }
      ],
      palette: [
        { label: 'Thay đổi x một lượng 3', block: { type: 'change', var: 'x', delta: 3 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi x một lượng -3', block: { type: 'change', var: 'x', delta: -3 }, tag: 'Linh kiện' },
        { label: 'Thay đổi x một lượng -1', block: { type: 'change', var: 'x', delta: -1 }, tag: 'Linh kiện' }
      ],
      guidedValues: [3, -3, -1], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (n = 5) và xem robot chạy sang phải tới ô 8.',
        'Tầng 2 (Khoanh vùng): Lùi về bên trái thì tọa độ x phải giảm đi 3.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và đổi thành "Thay đổi x một lượng -3".'
      ],
      reasons: [
        { text: 'Lùi sang trái 3 ô phải cộng lượng âm −3; cộng +3 làm robot đi ngược sang phải.', correct: true },
        { text: 'Phải đặt x ban đầu thành 0 thay vì n.', correct: false },
        { text: 'Chỉ cần lùi −1 ô là đủ.', correct: false }
      ],
      why: 'Trên trục số, lùi sang trái 3 ô tương ứng với thay đổi x một lượng −3.'
    },

    {
      id: 'SC12', kind: 'Scratch', level: 'Dễ', vizType: 'lamp',
      vizConfig: { varName: 'nhiệt', lampVar: 'đèn', threshold: 37, max: 42, label: 'Nhiệt độ (°C)', onText: 'Đèn CẢNH BÁO (1) — Nóng', offText: 'Đèn BÌNH THƯỜNG (0)' },
      title: 'Nhiệt kế báo nóng bỏ mốc',
      goal: 'Nhiệt độ từ 37°C trở lên bật cảnh báo (1), thấp hơn tắt (0)',
      desc: 'Cảm biến đo nhiệt độ n. Đúng 37°C cũng phải bật đèn cảnh báo (1).',
      tests: [[37, 1, 'Ca biên (37)'], [36, 0, 'Dưới ngưỡng'], [39, 1, 'Trên ngưỡng'], [25, 0, 'Mát mẻ']],
      inputSpec: parseSingleInt(0, 45, 'Nhập nhiệt độ n (0–45°C)'),
      oracle: (n) => (n >= 37 ? 1 : 0),
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Kiểm tra phép so sánh với mốc 37 trong khối "Nếu ...".',
      prediction: {
        testIndex: 0,
        question: 'Khi nhiệt độ đúng 37°C, điều kiện `nhiệt > 37` sẽ bật đèn số mấy?',
        choices: ['1 (cảnh báo)', '0 (bỏ sót mốc 37!)', '37'],
        correctChoice: 1,
        explain: '37 không lớn hơn 37 nên điều kiện Sai, đèn bị tắt (0) dù đã chạm mốc 37°C.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'nhiệt', expr: { input: 'n' }, note: 'Đọc nhiệt độ' },
        {
          id: 'b3', type: 'if_else', left: { var: 'nhiệt' }, op: '>', right: 37,
          body: [{ id: 'b4', type: 'set', var: 'đèn', expr: 1, note: 'Bật đèn cảnh báo (1)' }],
          elseBody: [{ id: 'b5', type: 'set', var: 'đèn', expr: 0, note: 'Tắt đèn (0)' }]
        },
        { id: 'b6', type: 'say', var: 'đèn' }
      ],
      palette: [
        { label: 'Nếu nhiệt > 37', block: { type: 'if_else', left: { var: 'nhiệt' }, op: '>', right: 37 }, tag: 'Khối ban đầu' },
        { label: 'Nếu nhiệt < 37', block: { type: 'if_else', left: { var: 'nhiệt' }, op: '<', right: 37 }, tag: 'Linh kiện' },
        { label: 'Nếu nhiệt ≥ 37', block: { type: 'if_else', left: { var: 'nhiệt' }, op: '≥', right: 37 }, tag: 'Linh kiện' }
      ],
      guidedValues: ['>', '<', '≥'], guidedField: 'op',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (n = 37) và xem điều kiện báo Đúng hay Sai.',
        'Tầng 2 (Khoanh vùng): "Từ 37 trở lên" bao gồm cả bằng 37, còn dấu ">" loại mất 37.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Nếu nhiệt ≥ 37".'
      ],
      reasons: [
        { text: 'Phép "≥ 37" nhận cả mốc đúng 37°C; dấu ">" bỏ sót đúng ca biên này.', correct: true },
        { text: 'Cần đổi phép so sánh thành "< 37".', correct: false },
        { text: 'Phải gán đèn bằng 37 thay vì 1.', correct: false }
      ],
      why: 'Mốc "từ 37 trở lên" phải dùng phép so sánh lớn hơn hoặc bằng (≥).'
    },

    {
      id: 'SC13', kind: 'Scratch', level: 'Dễ', vizType: 'stars',
      vizConfig: { varName: 'táo', unit: 'quả táo' },
      title: 'Giỏ táo quên 2 quả sẵn',
      goal: 'Tính tổng số táo: 2 quả có sẵn + n quả nhặt thêm',
      desc: 'Trong giỏ đã có sẵn 2 quả táo. Robot đi n lượt, mỗi lượt nhặt thêm 1 quả vào giỏ.',
      tests: [[3, 5, 'Ca lộ lỗi'], [0, 2, 'Ca biên (0 lượt)'], [1, 3, '1 lượt'], [6, 8, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 10, 'Nhập số lượt nhặt n (0–10)'),
      oracle: (n) => 2 + n,
      suspectBlockId: 'b2', suspectLine: 1,
      lineNote: 'Kiểm tra giá trị ban đầu của biến "táo" khi giỏ đã có sẵn 2 quả.',
      prediction: {
        testIndex: 0,
        question: 'Với n = 3 lượt, khởi tạo `táo = 0` sẽ đếm ra mấy quả?',
        choices: ['5 quả', '3 quả (quên 2 quả có sẵn!)', '6 quả'],
        correctChoice: 1,
        explain: 'Bắt đầu từ 0 rồi cộng 3 lần 1 chỉ ra 3, thiếu 2 quả táo đã có trong giỏ.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'táo', expr: 0, note: 'Số táo ban đầu trong giỏ' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [{ id: 'b4', type: 'change', var: 'táo', delta: 1, note: 'Nhặt thêm 1 quả' }]
        },
        { id: 'b5', type: 'say', var: 'táo' }
      ],
      palette: [
        { label: 'Đặt táo thành 0', block: { type: 'set', var: 'táo', expr: 0 }, tag: 'Khối ban đầu' },
        { label: 'Đặt táo thành 2', block: { type: 'set', var: 'táo', expr: 2 }, tag: 'Linh kiện' },
        { label: 'Đặt táo thành 1', block: { type: 'set', var: 'táo', expr: 1 }, tag: 'Linh kiện' }
      ],
      guidedValues: [0, 2, 1], guidedField: 'expr',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (n = 0) — chưa nhặt thêm quả nào nhưng giỏ phải có sẵn 2 quả.',
        'Tầng 2 (Khoanh vùng): Biến "táo" đang bị đặt khởi đầu bằng 0 thay vì 2.',
        'Tầng 3 (Cách sửa): Chọn khối #2 và thay bằng "Đặt táo thành 2".'
      ],
      reasons: [
        { text: 'Giỏ đã có sẵn 2 quả nên phải khởi tạo táo = 2 trước khi lặp cộng thêm n quả.', correct: true },
        { text: 'Mỗi lượt phải nhặt 2 quả táo.', correct: false },
        { text: 'Vòng lặp bị thiếu 2 lượt.', correct: false }
      ],
      why: 'Giá trị khởi tạo phải phản ánh đúng số lượng ban đầu có sẵn (2 quả) trước khi cộng dồn.'
    },

    {
      id: 'SC14', kind: 'Scratch', level: 'Dễ', vizType: 'clock',
      vizConfig: { varName: 'giây', unit: 'giây' },
      title: 'Đồng hồ đếm ngược bị cộng',
      goal: 'Giảm thời gian đi 5 giây (n − 5)',
      desc: 'Đồng hồ đang hiển thị n giây. Khi bấm nút Tua lùi, thời gian phải giảm đi đúng 5 giây.',
      tests: [[12, 7, 'Ca lộ lỗi'], [5, 0, 'Ca biên (về 0)'], [20, 15, 'Ca mở rộng'], [8, 3, 'Ca nhỏ']],
      inputSpec: parseSingleInt(5, 60, 'Nhập số giây n (5–60)'),
      oracle: (n) => n - 5,
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Giảm thời gian đi 5 giây nghĩa là cộng lượng âm −5.',
      prediction: {
        testIndex: 0,
        question: 'Đang ở 12 giây, khối đang lỗi cộng +5 sẽ làm đồng hồ hiện mấy giây?',
        choices: ['7 giây', '17 giây (tăng ngược!)', '5 giây'],
        correctChoice: 1,
        explain: 'Thay đổi +5 làm thời gian tăng thành 12 + 5 = 17 giây thay vì giảm còn 7 giây.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm nút' },
        { id: 'b2', type: 'set', var: 'giây', expr: { input: 'n' }, note: 'Nạp thời gian ban đầu' },
        { id: 'b3', type: 'change', var: 'giây', delta: 5, note: 'Cập nhật thời gian' },
        { id: 'b4', type: 'say', var: 'giây' }
      ],
      palette: [
        { label: 'Thay đổi giây một lượng 5', block: { type: 'change', var: 'giây', delta: 5 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi giây một lượng -5', block: { type: 'change', var: 'giây', delta: -5 }, tag: 'Linh kiện' },
        { label: 'Thay đổi giây một lượng -1', block: { type: 'change', var: 'giây', delta: -1 }, tag: 'Linh kiện' }
      ],
      guidedValues: [5, -5, -1], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (n = 5) — cần giảm về 0 nhưng đồng hồ nhảy lên 10!',
        'Tầng 2 (Khoanh vùng): Lượng thay đổi đang là số dương (+5) thay vì số âm (−5).',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Thay đổi giây một lượng -5".'
      ],
      reasons: [
        { text: 'Đếm ngược 5 giây cần thay đổi một lượng −5; dùng +5 khiến thời gian tăng thêm.', correct: true },
        { text: 'Cần đặt giây thành 5.', correct: false },
        { text: 'Chỉ cần trừ 1 giây.', correct: false }
      ],
      why: 'Để giảm giá trị biến trong Scratch, ta dùng khối Thay đổi với số âm (−5).'
    },

    {
      id: 'SC15', kind: 'Scratch', level: 'Trung bình', vizType: 'robot_compass',
      title: 'Robot đi lên trục y dương',
      goal: 'Đi n ô lên trên theo trục y dương (Nói y = n)',
      desc: 'Robot ở gốc (0, 0) đang quay mặt sang phải (hướng 90°). Cần xoay để hướng lên trên (0°) rồi đi n ô.',
      tests: [[3, 3, 'Ca lộ lỗi'], [1, 1, 'Ca nhỏ'], [4, 4, 'Ca mở rộng'], [0, 0, 'Ca biên (0)']],
      inputSpec: parseSingleInt(0, 6, 'Nhập số bước n (0–6)'),
      oracle: (n) => n,
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Đang hướng 90° (sang phải): cộng thêm 90° sẽ thành 180° (đi xuống), trừ 90° mới về 0° (đi lên).',
      prediction: {
        testIndex: 0,
        question: 'Đang hướng 90°, nếu quay thêm +90° thì robot đi 3 ô tới tọa độ y nào?',
        choices: ['y = +3 (lên trên)', 'y = -3 (đi xuống dưới!)', 'y = 0'],
        correctChoice: 1,
        explain: '90° + 90° = 180° (hướng xuống dưới), nên đi 3 ô sẽ xuống y = −3.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set_pose', x: 0, y: 0, dir: 90, note: 'Robot ở (0, 0), hướng 90° (phải)' },
        { id: 'b3', type: 'turn', angle: 90 },
        { id: 'b4', type: 'move', steps: { input: 'n' } },
        { id: 'b5', type: 'say', var: 'y' }
      ],
      palette: [
        { label: 'Quay 90 độ', block: { type: 'turn', angle: 90 }, tag: 'Khối ban đầu' },
        { label: 'Quay -90 độ', block: { type: 'turn', angle: -90 }, tag: 'Linh kiện' },
        { label: 'Quay 180 độ', block: { type: 'turn', angle: 180 }, tag: 'Linh kiện' }
      ],
      guidedValues: [90, -90, 180], guidedField: 'angle',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 và nhìn hướng mũi tên trên la bàn từ 90° xoay sang 180° (xuống).',
        'Tầng 2 (Khoanh vùng): Muốn từ 90° về 0° (lên trên), ta phải quay ngược chiều kim đồng hồ −90°.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Quay -90 độ".'
      ],
      reasons: [
        { text: 'Từ 90° quay −90° về đúng 0° (lên trục y dương); quay +90° thành 180° đi xuống y âm.', correct: true },
        { text: 'Quay 180° sẽ giúp robot đi lên trên.', correct: false },
        { text: 'Robot cần đọc tọa độ x thay vì y.', correct: false }
      ],
      why: '90° − 90° = 0° hướng thẳng lên trục y dương nên sau n bước, y tăng đúng n.'
    },

    {
      id: 'SC16', kind: 'Scratch', level: 'Trung bình', vizType: 'candies',
      vizConfig: { varName: 'xu', iterVar: 'đồng', perItem: 5, itemLabel: 'đồng xu (mỗi đồng 5 điểm)', unit: 'điểm' },
      title: 'Hũ điểm xu bị ghi đè',
      goal: 'Tính tổng điểm của n đồng xu, mỗi đồng 5 điểm',
      desc: 'Bỏ lần lượt n đồng xu vào hũ. Mỗi đồng xu cộng thêm 5 điểm, nhưng hũ đang bị xóa điểm cũ!',
      tests: [[4, 20, 'Ca lộ lỗi'], [1, 5, 'Ca trùng hợp (1)'], [0, 0, 'Ca biên (0)'], [6, 30, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 10, 'Nhập số đồng xu n (0–10)'),
      oracle: (n) => n * 5,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'So sánh khối "Đặt xu thành 5" (ghi đè) và "Thay đổi xu một lượng 5" (cộng dồn).',
      prediction: {
        testIndex: 0,
        question: 'Với 4 đồng xu (mỗi đồng 5 điểm), khối "Đặt xu thành 5" cho kết quả cuối là bao nhiêu?',
        choices: ['20 điểm', '5 điểm (bị ghi đè mỗi lượt!)', '4 điểm'],
        correctChoice: 1,
        explain: 'Mỗi lượt đều đặt lại xu = 5 nên dù bỏ 4 đồng xu, hũ vẫn chỉ có 5 điểm.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'xu', expr: 0, note: 'Hũ ban đầu 0 điểm' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'đồng',
          body: [{ id: 'b4', type: 'set', var: 'xu', expr: 5, note: 'Cập nhật hũ xu' }]
        },
        { id: 'b5', type: 'say', var: 'xu' }
      ],
      palette: [
        { label: 'Đặt xu thành 5', block: { type: 'set', var: 'xu', expr: 5 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi xu một lượng 5', block: { type: 'change', var: 'xu', delta: 5 }, tag: 'Linh kiện' },
        { label: 'Thay đổi xu một lượng 1', block: { type: 'change', var: 'xu', delta: 1 }, tag: 'Linh kiện' }
      ],
      guidedBlocks: [
        { type: 'set', var: 'xu', expr: 5 },
        { type: 'change', var: 'xu', delta: 5 },
        { type: 'change', var: 'xu', delta: 1 }
      ],
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (n = 4) từng bước — biến xu ở đồng thứ 2, 3, 4 vẫn kẹt ở 5.',
        'Tầng 2 (Khoanh vùng): Khối "Đặt" thay thế toàn bộ giá trị cũ thay vì cộng thêm.',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Thay đổi xu một lượng 5".'
      ],
      reasons: [
        { text: 'Cần dùng khối "Thay đổi xu một lượng 5" để cộng dồn; khối "Đặt" xóa mất điểm cũ.', correct: true },
        { text: 'Cần khởi tạo xu bằng 5 ngay từ đầu.', correct: false },
        { text: 'Cần thay đổi xu một lượng 1.', correct: false }
      ],
      why: 'Để cộng dồn trong vòng lặp, phải dùng khối Thay đổi (+5) thay vì khối Đặt.'
    },

    {
      id: 'SC17', kind: 'Scratch', level: 'Trung bình', vizType: 'door',
      vizConfig: { varName: 'tuổi', doorVar: 'vé', threshold: 12, label: 'TUỔI KHÁCH', ruleText: 'Dưới 12 tuổi (< 12): vé thiếu nhi (1)' },
      title: 'Vé thiếu nhi bị đảo dấu',
      goal: 'Tuổi nhỏ hơn 12: vé thiếu nhi (1), từ 12 trở lên: vé thường (0)',
      desc: 'Rạp chiếu phim áp dụng vé thiếu nhi (1) cho các bạn dưới 12 tuổi (không gồm 12).',
      tests: [[10, 1, 'Ca lộ lỗi'], [12, 0, 'Ca biên (12 tuổi)'], [15, 0, 'Trên ngưỡng'], [6, 1, 'Khách nhỏ']],
      inputSpec: parseSingleInt(1, 30, 'Nhập tuổi n (1–30)'),
      oracle: (n) => (n < 12 ? 1 : 0),
      initialEnv: (n) => ({ 'tuổi': n }),
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Kiểm tra chiều dấu so sánh tại khối "Nếu tuổi ... 12".',
      prediction: {
        testIndex: 0,
        question: 'Bạn 10 tuổi, điều kiện đang lỗi `tuổi > 12` sẽ cấp vé số mấy?',
        choices: ['1 (vé thiếu nhi)', '0 (vé thường — bị ngược!)', '12'],
        correctChoice: 1,
        explain: '10 > 12 là Sai nên khối đặt vé = 1 bị bỏ qua; ngược lại người 15 tuổi lại nhận vé thiếu nhi!'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'vé', expr: 0, note: 'Mặc định vé thường (0)' },
        {
          id: 'b3', type: 'if', left: { var: 'tuổi' }, op: '>', right: 12,
          body: [{ id: 'b4', type: 'set', var: 'vé', expr: 1, note: 'Cấp vé thiếu nhi (1)' }]
        },
        { id: 'b5', type: 'say', var: 'vé' }
      ],
      palette: [
        { label: 'Nếu tuổi > 12', block: { type: 'if', left: { var: 'tuổi' }, op: '>', right: 12 }, tag: 'Khối ban đầu' },
        { label: 'Nếu tuổi < 12', block: { type: 'if', left: { var: 'tuổi' }, op: '<', right: 12 }, tag: 'Linh kiện' },
        { label: 'Nếu tuổi ≤ 12', block: { type: 'if', left: { var: 'tuổi' }, op: '≤', right: 12 }, tag: 'Linh kiện' }
      ],
      guidedValues: ['>', '<', '≤'], guidedField: 'op',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (10 tuổi) và Ca 2 (12 tuổi) để kiểm tra vé nào được cấp.',
        'Tầng 2 (Khoanh vùng): "Dưới 12 tuổi" là nhỏ hơn hẳn 12 (< 12), không bao gồm 12.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Nếu tuổi < 12".'
      ],
      reasons: [
        { text: 'Điều kiện "dưới 12 tuổi" là `tuổi < 12` (không gồm 12); dấu `>` đang làm ngược hoàn toàn.', correct: true },
        { text: 'Phải dùng `tuổi ≤ 12` mới đúng.', correct: false },
        { text: 'Phải mặc định vé = 1 ngay từ đầu.', correct: false }
      ],
      why: 'Dưới 12 tuổi là nhỏ hơn nghiêm ngặt (< 12), loại mốc 12 và các tuổi lớn hơn.'
    },

    {
      id: 'SC18', kind: 'Scratch', level: 'Trung bình', vizType: 'robot_ray',
      title: 'Robot nhảy tiến 4 lùi 2 bị lệch',
      goal: 'Sau n lượt (tiến 4, lùi 2), robot ở đúng ô 2 × n',
      desc: 'Mỗi lượt robot nhảy tiến sang phải 4 ô rồi lùi lại 2 ô để tiến ròng 2 ô mỗi lượt.',
      tests: [[3, 6, 'Ca lộ lỗi'], [1, 2, '1 lượt'], [0, 0, 'Ca biên (0)'], [4, 8, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 6, 'Nhập số lượt n (0–6)'),
      oracle: (n) => n * 2,
      suspectBlockId: 'b5', suspectLine: 4,
      lineNote: 'Kiểm tra bước lùi thứ hai trong vòng lặp: +4 cộng bao nhiêu thì thành +2?',
      prediction: {
        testIndex: 0,
        question: 'Với n = 3 lượt, bước lùi đang là −1 sẽ đưa robot tới ô nào?',
        choices: ['Ô 6 (mỗi lượt +2)', 'Ô 9 (mỗi lượt +3 — quá đích!)', 'Ô 12'],
        correctChoice: 1,
        explain: 'Mỗi lượt robot đi +4 rồi −1 = +3 ô, nên sau 3 lượt tới ô 9 thay vì ô 6.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'x', expr: 0, note: 'Robot ở gốc 0' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [
            { id: 'b4', type: 'change', var: 'x', delta: 4, note: 'Nhảy tiến 4 ô' },
            { id: 'b5', type: 'change', var: 'x', delta: -1, note: 'Bước lùi lại' }
          ]
        },
        { id: 'b6', type: 'say', var: 'x' }
      ],
      palette: [
        { label: 'Thay đổi x một lượng -1', block: { type: 'change', var: 'x', delta: -1 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi x một lượng -2', block: { type: 'change', var: 'x', delta: -2 }, tag: 'Linh kiện' },
        { label: 'Thay đổi x một lượng -3', block: { type: 'change', var: 'x', delta: -3 }, tag: 'Linh kiện' }
      ],
      guidedValues: [-1, -2, -3], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (n = 1) — sau 1 lượt robot ở ô 3 thay vì ô 2.',
        'Tầng 2 (Khoanh vùng): Tiến 4 ô mà chỉ lùi 1 ô thì còn dư 3 ô; muốn ròng 2 ô phải lùi 2 ô.',
        'Tầng 3 (Cách sửa): Chọn khối #5 và thay bằng "Thay đổi x một lượng -2".'
      ],
      reasons: [
        { text: 'Tiến +4 rồi lùi −2 tạo bước ròng +2 mỗi lượt; lùi −1 khiến mỗi lượt tiến tới +3.', correct: true },
        { text: 'Phải lùi −3 để đi chậm hơn.', correct: false },
        { text: 'Vòng lặp bị thừa một lượt.', correct: false }
      ],
      why: 'Mỗi lượt tiến 4 và lùi 2 cho tổng dịch chuyển +2, nên sau n lượt robot dừng đúng 2n.'
    },

    {
      id: 'SC19', kind: 'Scratch', level: 'Nâng cao', vizType: 'seeds',
      vizConfig: { varName: 'tia', unit: 'tia sáng' },
      title: 'Đèn nhân ba công suất sai',
      goal: 'Ban đầu 1 tia sáng; sau n lượt, mỗi lượt gấp 3 lần (3^n)',
      desc: 'Đèn phòng lab có 1 tia sáng gốc. Qua mỗi lăng kính (lặp n lượt), số tia tăng gấp ba lần.',
      tests: [[3, 27, 'Ca lộ lỗi'], [0, 1, 'Ca biên (0)'], [1, 3, '1 lượt'], [4, 81, 'Tăng nhanh']],
      inputSpec: parseSingleInt(0, 5, 'Nhập số lăng kính n (0–5)'),
      oracle: (n) => 3 ** n,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Gấp 3 lần nghĩa là lấy giá trị hiện tại nhân 3, không phải cộng thêm 3.',
      prediction: {
        testIndex: 0,
        question: 'Sau 3 lượt (n = 3), khối đang cộng thêm 3 sẽ cho ra mấy tia sáng?',
        choices: ['27 tia (1→3→9→27)', '10 tia (1→4→7→10 — sai!)', '9 tia'],
        correctChoice: 1,
        explain: 'Cộng 3 mỗi lượt tạo dãy 1 → 4 → 7 → 10, khác xa phép nhân ba 1 → 3 → 9 → 27.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'tia', expr: 1, note: 'Khởi đầu 1 tia sáng' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [{ id: 'b4', type: 'change', var: 'tia', delta: 3, note: 'Cập nhật số tia' }]
        },
        { id: 'b5', type: 'say', var: 'tia' }
      ],
      palette: [
        { label: 'Thay đổi tia một lượng 3', block: { type: 'change', var: 'tia', delta: 3 }, tag: 'Khối ban đầu' },
        { label: 'Đặt tia thành tia × 3', block: { type: 'set', var: 'tia', expr: { op: '×', left: { var: 'tia' }, right: 3 } }, tag: 'Linh kiện' },
        { label: 'Đặt tia thành 3', block: { type: 'set', var: 'tia', expr: 3 }, tag: 'Linh kiện' }
      ],
      guidedBlocks: [
        { type: 'change', var: 'tia', delta: 3 },
        { type: 'set', var: 'tia', expr: { op: '×', left: { var: 'tia' }, right: 3 } },
        { type: 'set', var: 'tia', expr: 3 }
      ],
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 3 (n = 1) — từ 1 nhân 3 phải ra 3, nhưng máy lại ra 4!',
        'Tầng 2 (Khoanh vùng): Khối "Thay đổi một lượng 3" là phép cộng, không phải nhân 3.',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Đặt tia thành tia × 3".'
      ],
      reasons: [
        { text: 'Gấp 3 lần phải đặt `tia = tia × 3`; cộng thêm 3 chỉ tăng tuyến tính 1, 4, 7, 10.', correct: true },
        { text: 'Đặt tia thành 3 mỗi lượt là đủ.', correct: false },
        { text: 'Cần đặt khởi đầu tia = 3 thay vì 1.', correct: false }
      ],
      why: 'Tăng gấp 3 sau mỗi lượt đòi hỏi phép nhân giá trị hiện tại với 3 (tạo lũy thừa 3^n).'
    },

    {
      id: 'SC20', kind: 'Scratch', level: 'Nâng cao', vizType: 'grid',
      vizConfig: { targetCols: 5, countVar: 'chậu', unit: 'chậu hoa' },
      title: 'Vườn hoa thiếu cột chậu',
      goal: 'Đếm đủ n hàng, mỗi hàng 5 chậu hoa (n × 5)',
      desc: 'Vườn trường có n luống (hàng), mỗi luống trồng đúng 5 chậu hoa. Vòng lặp trong đang đếm thiếu cột thứ 5.',
      tests: [[2, 10, 'Ca lộ lỗi'], [1, 5, '1 luống'], [0, 0, 'Ca biên (0)'], [3, 15, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 5, 'Nhập số luống n (0–5)'),
      oracle: (n) => n * 5,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Kiểm tra số lần lặp của vòng lặp bên trong cho mỗi luống hoa.',
      prediction: {
        testIndex: 0,
        question: 'Với 2 luống hoa (n = 2), vòng lặp trong lặp 4 lần sẽ đếm được mấy chậu?',
        choices: ['10 chậu', '8 chậu (thiếu chậu thứ 5 mỗi hàng!)', '5 chậu'],
        correctChoice: 1,
        explain: '2 hàng × 4 cột = 8 chậu, thiếu mất 2 chậu ở cột thứ 5.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'chậu', expr: 0, note: 'Khởi tạo chậu = 0' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'hàng',
          body: [{
            id: 'b4', type: 'repeat', times: 4, counterVar: 'cột',
            body: [{ id: 'b5', type: 'change', var: 'chậu', delta: 1, note: 'Đếm 1 chậu hoa' }]
          }]
        },
        { id: 'b6', type: 'say', var: 'chậu' }
      ],
      palette: [
        { label: 'Lặp lại 4 lần', block: { type: 'repeat', times: 4, counterVar: 'cột' }, tag: 'Khối ban đầu' },
        { label: 'Lặp lại 5 lần', block: { type: 'repeat', times: 5, counterVar: 'cột' }, tag: 'Linh kiện' },
        { label: 'Lặp lại 6 lần', block: { type: 'repeat', times: 6, counterVar: 'cột' }, tag: 'Linh kiện' }
      ],
      guidedValues: [4, 5, 6], guidedField: 'times',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (n = 1) và đếm số ô sáng trên hàng 1 của sa bàn.',
        'Tầng 2 (Khoanh vùng): Mỗi luống có 5 chậu nhưng vòng lặp cột chỉ chạy 4 lần.',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Lặp lại 5 lần".'
      ],
      reasons: [
        { text: 'Mỗi hàng có 5 chậu nên vòng lặp trong phải chạy 5 lần để tổng bằng n × 5.', correct: true },
        { text: 'Mỗi lần đếm phải cộng thêm 5 vào chậu.', correct: false },
        { text: 'Vòng lặp trong cần lặp 6 lần.', correct: false }
      ],
      why: 'Vòng lặp lồng nhau đếm tổng số ô = số hàng × số cột, nên vòng trong cần đúng 5 lượt.'
    },

    /* ===================== LÔ 3 SCRATCH (SC21–SC30: 4 Dễ · 4 Trung bình · 2 Nâng cao) ===================== */
    {
      id: 'SC21', kind: 'Scratch', level: 'Dễ', vizType: 'candies',
      vizConfig: { varName: 'bánh', iterVar: 'hộp', perItem: 4, itemLabel: 'hộp bánh (4 cái/hộp)', unit: 'cái bánh' },
      title: 'Hộp bánh quy cộng thiếu',
      goal: 'Tính tổng bánh quy trong n hộp, mỗi hộp 4 cái',
      desc: 'Lớp mua n hộp bánh quy, mỗi hộp có đúng 4 cái bánh. Hãy sửa lượng cộng mỗi lượt.',
      tests: [[3, 12, 'Ca lộ lỗi'], [1, 4, '1 hộp'], [0, 0, 'Ca biên (0)'], [5, 20, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 10, 'Nhập số hộp bánh n (0–10)'),
      oracle: (n) => n * 4,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Mỗi hộp có 4 cái bánh, kiểm tra khối cộng bánh trong vòng lặp.',
      prediction: {
        testIndex: 0,
        question: 'Với 3 hộp (mỗi hộp 4 cái), khối đang cộng +2 mỗi hộp sẽ tính ra mấy cái?',
        choices: ['12 cái', '6 cái (thiếu một nửa!)', '4 cái'],
        correctChoice: 1,
        explain: 'Cộng 2 qua 3 hộp chỉ ra 3 × 2 = 6 cái thay vì 12 cái.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'bánh', expr: 0, note: 'Ban đầu 0 cái bánh' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'hộp',
          body: [{ id: 'b4', type: 'change', var: 'bánh', delta: 2, note: 'Cộng bánh từ hộp' }]
        },
        { id: 'b5', type: 'say', var: 'bánh' }
      ],
      palette: [
        { label: 'Thay đổi bánh một lượng 2', block: { type: 'change', var: 'bánh', delta: 2 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi bánh một lượng 4', block: { type: 'change', var: 'bánh', delta: 4 }, tag: 'Linh kiện' },
        { label: 'Thay đổi bánh một lượng 3', block: { type: 'change', var: 'bánh', delta: 3 }, tag: 'Linh kiện' }
      ],
      guidedValues: [2, 4, 3], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (1 hộp) — 1 hộp phải có 4 cái nhưng máy chỉ đếm 2.',
        'Tầng 2 (Khoanh vùng): Lượng cộng mỗi lượt trong vòng lặp đang là 2 thay vì 4.',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Thay đổi bánh một lượng 4".'
      ],
      reasons: [
        { text: 'Mỗi hộp có 4 cái nên mỗi lượt lặp cần cộng thêm 4 vào biến bánh.', correct: true },
        { text: 'Cần đặt bánh ban đầu thành 4.', correct: false },
        { text: 'Cần đổi thành cộng 3 cái.', correct: false }
      ],
      why: 'Lặp n lần, mỗi lần cộng 4 cho tổng đúng n × 4 cái bánh.'
    },

    {
      id: 'SC22', kind: 'Scratch', level: 'Dễ', vizType: 'door',
      vizConfig: { varName: 'cao', doorVar: 'cổng', threshold: 120, label: 'CHIỀU CAO (cm)', ruleText: 'Từ 120 cm trở lên (≥ 120) mở cổng' },
      title: 'Cổng chiều cao bỏ mốc 120',
      goal: 'Cao từ 120 cm trở lên: mở cổng (1), thấp hơn: đóng (0)',
      desc: 'Trò chơi công viên quy định bạn cao từ 120 cm trở lên được vào (cổng = 1).',
      tests: [[120, 1, 'Ca biên (120)'], [119, 0, 'Dưới ngưỡng'], [135, 1, 'Đủ cao'], [95, 0, 'Nhỏ hơn']],
      inputSpec: parseSingleInt(80, 180, 'Nhập chiều cao n (80–180 cm)'),
      oracle: (n) => (n >= 120 ? 1 : 0),
      initialEnv: (n) => ({ 'cao': n }),
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Xem dấu so sánh ở khối điều kiện với mốc 120 cm.',
      prediction: {
        testIndex: 0,
        question: 'Bạn cao đúng 120 cm, điều kiện `cao > 120` có mở cổng không?',
        choices: ['Mở cổng (1)', 'Đóng cổng (0 — bỏ sót đúng 120!)', 'Báo lỗi'],
        correctChoice: 1,
        explain: '120 > 120 là Sai nên cổng vẫn đóng (0) dù đã đủ 120 cm.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'cổng', expr: 0, note: 'Cổng mặc định đóng (0)' },
        {
          id: 'b3', type: 'if', left: { var: 'cao' }, op: '>', right: 120,
          body: [{ id: 'b4', type: 'set', var: 'cổng', expr: 1, note: 'Mở cổng (1)' }]
        },
        { id: 'b5', type: 'say', var: 'cổng' }
      ],
      palette: [
        { label: 'Nếu cao > 120', block: { type: 'if', left: { var: 'cao' }, op: '>', right: 120 }, tag: 'Khối ban đầu' },
        { label: 'Nếu cao ≥ 120', block: { type: 'if', left: { var: 'cao' }, op: '≥', right: 120 }, tag: 'Linh kiện' },
        { label: 'Nếu cao ≤ 120', block: { type: 'if', left: { var: 'cao' }, op: '≤', right: 120 }, tag: 'Linh kiện' }
      ],
      guidedValues: ['>', '≥', '≤'], guidedField: 'op',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (120 cm) và xem cổng trên sa bàn vẫn đóng kín.',
        'Tầng 2 (Khoanh vùng): Dấu ">" đòi hỏi lớn hơn hẳn 120 (từ 121 trở lên).',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Nếu cao ≥ 120".'
      ],
      reasons: [
        { text: 'Phép "≥ 120" bao gồm cả chiều cao bằng đúng 120 cm.', correct: true },
        { text: 'Phải dùng "≤ 120" để mở cổng.', correct: false },
        { text: 'Cần mở cổng sẵn ngay từ đầu.', correct: false }
      ],
      why: 'Cụm từ "từ 120 trở lên" luôn tương ứng phép so sánh ≥ 120.'
    },

    {
      id: 'SC23', kind: 'Scratch', level: 'Dễ', vizType: 'clock',
      vizConfig: { varName: 'nhịp', unit: 'nhịp' },
      title: 'Bộ đếm nhịp cộng thiếu 10',
      goal: 'Tăng bộ đếm nhịp thêm 10 (n + 10)',
      desc: 'Máy gõ nhịp đang ở n. Bấm nút Tăng nhanh phải cộng thêm đúng 10 nhịp.',
      tests: [[15, 25, 'Ca lộ lỗi'], [0, 10, 'Ca biên (0)'], [40, 50, 'Ca mở rộng'], [7, 17, 'Ca nhỏ']],
      inputSpec: parseSingleInt(0, 100, 'Nhập nhịp hiện tại n (0–100)'),
      oracle: (n) => n + 10,
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Kiểm tra lượng cộng thêm ở khối Thay đổi nhịp.',
      prediction: {
        testIndex: 0,
        question: 'Đang ở 15 nhịp, khối đang cộng +1 sẽ cho ra bao nhiêu?',
        choices: ['25 nhịp', '16 nhịp (chỉ tăng 1!)', '5 nhịp'],
        correctChoice: 1,
        explain: 'Thay đổi lượng 1 chỉ cộng 15 + 1 = 16 thay vì 15 + 10 = 25.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm nút' },
        { id: 'b2', type: 'set', var: 'nhịp', expr: { input: 'n' }, note: 'Nạp số nhịp ban đầu' },
        { id: 'b3', type: 'change', var: 'nhịp', delta: 1, note: 'Tăng nhịp' },
        { id: 'b4', type: 'say', var: 'nhịp' }
      ],
      palette: [
        { label: 'Thay đổi nhịp một lượng 1', block: { type: 'change', var: 'nhịp', delta: 1 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi nhịp một lượng 10', block: { type: 'change', var: 'nhịp', delta: 10 }, tag: 'Linh kiện' },
        { label: 'Thay đổi nhịp một lượng -10', block: { type: 'change', var: 'nhịp', delta: -10 }, tag: 'Linh kiện' }
      ],
      guidedValues: [1, 10, -10], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (n = 0) — đáng ra lên 10 nhưng máy chỉ lên 1.',
        'Tầng 2 (Khoanh vùng): Tham số lượng cộng ở khối #3 đang là 1 thay vì 10.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Thay đổi nhịp một lượng 10".'
      ],
      reasons: [
        { text: 'Phải cộng lượng +10 để tăng từ n lên n + 10.', correct: true },
        { text: 'Cần trừ −10 để tăng nhanh hơn.', correct: false },
        { text: 'Cần đặt nhịp thành 10.', correct: false }
      ],
      why: 'Thay đổi một lượng 10 giữ giá trị cũ n và cộng thêm đúng 10.'
    },

    {
      id: 'SC24', kind: 'Scratch', level: 'Dễ', vizType: 'stars',
      vizConfig: { varName: 'đèn', unit: 'đèn lồng' },
      title: 'Đèn lồng khởi tạo dư 2',
      goal: 'Treo n lượt, mỗi lượt 2 đèn lồng (tổng 2 × n)',
      desc: 'Sân trường ban đầu chưa có đèn lồng (0). Lặp n lượt, mỗi lượt treo 2 đèn lồng.',
      tests: [[3, 6, 'Ca lộ lỗi'], [0, 0, 'Ca biên (0)'], [1, 2, '1 lượt'], [5, 10, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 8, 'Nhập số lượt treo n (0–8)'),
      oracle: (n) => n * 2,
      suspectBlockId: 'b2', suspectLine: 1,
      lineNote: 'Kiểm tra giá trị khởi đầu của biến "đèn" khi chưa treo lượt nào.',
      prediction: {
        testIndex: 0,
        question: 'Với n = 3 lượt, khởi tạo `đèn = 2` sẽ ra tổng mấy đèn lồng?',
        choices: ['6 đèn', '8 đèn (dư 2 đèn ban đầu!)', '4 đèn'],
        correctChoice: 1,
        explain: 'Khởi đầu đã có 2 rồi cộng 3 × 2 = 6 nên tổng thành 8 thay vì 6.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'đèn', expr: 2, note: 'Số đèn ban đầu' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [{ id: 'b4', type: 'change', var: 'đèn', delta: 2, note: 'Treo thêm 2 đèn' }]
        },
        { id: 'b5', type: 'say', var: 'đèn' }
      ],
      palette: [
        { label: 'Đặt đèn thành 2', block: { type: 'set', var: 'đèn', expr: 2 }, tag: 'Khối ban đầu' },
        { label: 'Đặt đèn thành 0', block: { type: 'set', var: 'đèn', expr: 0 }, tag: 'Linh kiện' },
        { label: 'Đặt đèn thành 1', block: { type: 'set', var: 'đèn', expr: 1 }, tag: 'Linh kiện' }
      ],
      guidedValues: [2, 0, 1], guidedField: 'expr',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (n = 0) — chưa treo lượt nào nhưng đã có 2 đèn!',
        'Tầng 2 (Khoanh vùng): Biến đếm "đèn" phải bắt đầu từ 0 trước vòng lặp.',
        'Tầng 3 (Cách sửa): Chọn khối #2 và thay bằng "Đặt đèn thành 0".'
      ],
      reasons: [
        { text: 'Chưa treo đèn thì số đèn ban đầu phải là 0; đặt bằng 2 làm kết quả luôn thừa 2.', correct: true },
        { text: 'Mỗi lượt chỉ nên treo 1 đèn.', correct: false },
        { text: 'Cần đặt ban đầu thành 1.', correct: false }
      ],
      why: 'Bộ đếm không có sẵn phần tử luôn phải khởi tạo bằng 0.'
    },

    {
      id: 'SC25', kind: 'Scratch', level: 'Trung bình', vizType: 'robot_ray',
      title: 'Robot tuần tra lệch vạch 1',
      goal: 'Xuất phát tại x = 1; sau n lượt tiến 5 lùi 5 vẫn dừng tại x = 1',
      desc: 'Robot canh cổng tại vạch x = 1. Mỗi lượt đi tuần sang phải 5 ô rồi quay về đúng vạch 1.',
      tests: [[3, 1, 'Ca lộ lỗi'], [1, 1, '1 lượt'], [0, 1, 'Ca biên (0 lượt)'], [4, 1, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 6, 'Nhập số lượt tuần tra n (0–6)'),
      oracle: () => 1,
      suspectBlockId: 'b5', suspectLine: 4,
      lineNote: 'Đi sang phải +5 thì phải lùi bao nhiêu để về lại đúng vạch 1?',
      prediction: {
        testIndex: 0,
        question: 'Sau 3 lượt (tiến +5 rồi lùi −4), robot bị trôi từ x = 1 sang ô nào?',
        choices: ['Ô 1 (về đúng vạch)', 'Ô 4 (mỗi lượt trôi thêm +1!)', 'Ô 0'],
        correctChoice: 1,
        explain: 'Mỗi lượt +5 − 4 = +1 nên sau 3 lượt robot bị trôi tới 1 + 3 = 4.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'x', expr: 1, note: 'Đặt robot ở vạch x = 1' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [
            { id: 'b4', type: 'change', var: 'x', delta: 5, note: 'Tuần tra sang phải 5 ô' },
            { id: 'b5', type: 'change', var: 'x', delta: -4, note: 'Quay về vạch canh' }
          ]
        },
        { id: 'b6', type: 'say', var: 'x' }
      ],
      palette: [
        { label: 'Thay đổi x một lượng -4', block: { type: 'change', var: 'x', delta: -4 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi x một lượng -5', block: { type: 'change', var: 'x', delta: -5 }, tag: 'Linh kiện' },
        { label: 'Thay đổi x một lượng 5', block: { type: 'change', var: 'x', delta: 5 }, tag: 'Linh kiện' }
      ],
      guidedValues: [-4, -5, 5], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (n = 1) — robot từ 1 tiến tới 6 rồi chỉ về tới 2!',
        'Tầng 2 (Khoanh vùng): Tiến 5 ô mà chỉ lùi 4 ô nên thiếu 1 ô mỗi lượt.',
        'Tầng 3 (Cách sửa): Chọn khối #5 và thay bằng "Thay đổi x một lượng -5".'
      ],
      reasons: [
        { text: 'Tiến +5 và lùi −5 triệt tiêu nhau, giữ robot quay đúng về vạch x = 1 sau mỗi lượt.', correct: true },
        { text: 'Cần đặt x ban đầu bằng 0.', correct: false },
        { text: 'Phải đi tiến thêm +5 nữa.', correct: false }
      ],
      why: 'Hai bước đối nhau +5 và −5 có tổng bằng 0 nên bảo toàn vị trí xuất phát x = 1.'
    },

    {
      id: 'SC26', kind: 'Scratch', level: 'Trung bình', vizType: 'lamp',
      vizConfig: { varName: 'pin', lampVar: 'đèn', threshold: 20, max: 100, label: 'Mức pin (%)', onText: 'Đèn SẠC (1) — Pin yếu ≤ 20%', offText: 'Đèn TẮT (0) — Pin ổn' },
      title: 'Đèn báo pin yếu bỏ mốc 20%',
      goal: 'Pin từ 20% trở xuống (pin ≤ 20): bật báo sạc (1), còn lại: 0',
      desc: 'Máy tính bảng còn 20% pin cũng phải bật đèn báo sạc (1) để kịp cắm nguồn.',
      tests: [[20, 1, 'Ca biên (20%)'], [21, 0, 'Trên mốc'], [10, 1, 'Pin thấp'], [85, 0, 'Pin đầy']],
      inputSpec: parseSingleInt(0, 100, 'Nhập phần trăm pin n (0–100)'),
      oracle: (n) => (n <= 20 ? 1 : 0),
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Kiểm tra phép so sánh với mốc 20% khi pin bằng đúng 20.',
      prediction: {
        testIndex: 0,
        question: 'Khi pin = 20%, điều kiện đang lỗi `pin < 20` bật đèn số mấy?',
        choices: ['1 (báo sạc)', '0 (tắt — bỏ sót mốc 20%!)', '20'],
        correctChoice: 1,
        explain: '20 < 20 là Sai nên máy không báo sạc ở đúng mốc 20%.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'pin', expr: { input: 'n' }, note: 'Đọc mức pin' },
        {
          id: 'b3', type: 'if_else', left: { var: 'pin' }, op: '<', right: 20,
          body: [{ id: 'b4', type: 'set', var: 'đèn', expr: 1, note: 'Bật báo sạc (1)' }],
          elseBody: [{ id: 'b5', type: 'set', var: 'đèn', expr: 0, note: 'Tắt báo sạc (0)' }]
        },
        { id: 'b6', type: 'say', var: 'đèn' }
      ],
      palette: [
        { label: 'Nếu pin < 20', block: { type: 'if_else', left: { var: 'pin' }, op: '<', right: 20 }, tag: 'Khối ban đầu' },
        { label: 'Nếu pin ≤ 20', block: { type: 'if_else', left: { var: 'pin' }, op: '≤', right: 20 }, tag: 'Linh kiện' },
        { label: 'Nếu pin ≥ 20', block: { type: 'if_else', left: { var: 'pin' }, op: '≥', right: 20 }, tag: 'Linh kiện' }
      ],
      guidedValues: ['<', '≤', '≥'], guidedField: 'op',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (pin = 20) — máy trả về 0 dù đã chạm mức 20%.',
        'Tầng 2 (Khoanh vùng): "Từ 20% trở xuống" gồm cả bằng 20 (≤ 20).',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Nếu pin ≤ 20".'
      ],
      reasons: [
        { text: 'Phép "≤ 20" mới tính cả mức pin bằng đúng 20%; dấu "<" bỏ sót mốc 20.', correct: true },
        { text: 'Cần dùng "≥ 20" để báo pin yếu.', correct: false },
        { text: 'Cần đổi mốc thành 21.', correct: false }
      ],
      why: 'Mức "từ 20% trở xuống" phải dùng phép so sánh nhỏ hơn hoặc bằng (≤).'
    },

    {
      id: 'SC27', kind: 'Scratch', level: 'Trung bình', vizType: 'robot_compass',
      title: 'Robot quay nhầm sang đông',
      goal: 'Đi n ô sang trái theo trục x âm (Nói x = −n)',
      desc: 'Robot ở gốc (0, 0), hướng lên 0°. Quay sang trái (−90°) để đi về hướng tây (trục x âm).',
      tests: [[3, -3, 'Ca lộ lỗi'], [1, -1, '1 ô'], [4, -4, 'Ca mở rộng'], [0, 0, 'Ca biên (0)']],
      inputSpec: parseSingleInt(0, 6, 'Nhập số bước n (0–6)'),
      oracle: (n) => -n,
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Từ 0° hướng lên: quay +90° là sang phải (+x), quay −90° là sang trái (−x).',
      prediction: {
        testIndex: 0,
        question: 'Với n = 3, góc quay +90° đang đưa robot tới x bằng bao nhiêu?',
        choices: ['x = -3 (sang trái)', 'x = +3 (đi nhầm sang phải!)', 'x = 0'],
        correctChoice: 1,
        explain: 'Quay +90° làm robot hướng sang phải nên đi 3 ô tới x = +3 thay vì −3.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set_pose', x: 0, y: 0, dir: 0, note: 'Về gốc (0, 0), hướng 0°' },
        { id: 'b3', type: 'turn', angle: 90 },
        { id: 'b4', type: 'move', steps: { input: 'n' } },
        { id: 'b5', type: 'say', var: 'x' }
      ],
      palette: [
        { label: 'Quay 90 độ', block: { type: 'turn', angle: 90 }, tag: 'Khối ban đầu' },
        { label: 'Quay -90 độ', block: { type: 'turn', angle: -90 }, tag: 'Linh kiện' },
        { label: 'Quay 180 độ', block: { type: 'turn', angle: 180 }, tag: 'Linh kiện' }
      ],
      guidedValues: [90, -90, 180], guidedField: 'angle',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 và nhìn robot đi về phía +x thay vì −x.',
        'Tầng 2 (Khoanh vùng): Muốn hướng sang trái (hướng tây) từ 0°, phải quay −90°.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Quay -90 độ".'
      ],
      reasons: [
        { text: 'Quay −90° đưa robot hướng sang trái để x giảm n; quay +90° làm x tăng.', correct: true },
        { text: 'Quay 180° làm robot đi sang trái.', correct: false },
        { text: 'Cần nói tọa độ y thay vì x.', correct: false }
      ],
      why: 'Hướng −90° trong Scratch chỉ về bên trái (trục x âm), nên đi n ô cho x = −n.'
    },

    {
      id: 'SC28', kind: 'Scratch', level: 'Trung bình', vizType: 'candies',
      vizConfig: { varName: 'tiền', iterVar: 'ngày', perItem: 10, itemLabel: 'ngày tiết kiệm (10k/ngày)', unit: 'nghìn' },
      title: 'Ống heo tiết kiệm mất tiền cũ',
      goal: 'Tiết kiệm n ngày, mỗi ngày bỏ 10 nghìn (tổng 10 × n)',
      desc: 'Mỗi ngày em bỏ 10 nghìn vào ống heo. Chương trình phải cộng dồn số tiền qua n ngày.',
      tests: [[4, 40, 'Ca lộ lỗi'], [1, 10, 'Ca trùng hợp (1)'], [0, 0, 'Ca biên (0)'], [7, 70, '1 tuần']],
      inputSpec: parseSingleInt(0, 12, 'Nhập số ngày n (0–12)'),
      oracle: (n) => n * 10,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Kiểm tra khối cập nhật biến "tiền" trong vòng lặp có đang ghi đè không.',
      prediction: {
        testIndex: 0,
        question: 'Sau 4 ngày bỏ 10 nghìn, khối "Đặt tiền thành 10" cho kết quả mấy nghìn?',
        choices: ['40 nghìn', '10 nghìn (mất tiền các ngày trước!)', '14 nghìn'],
        correctChoice: 1,
        explain: 'Khối Đặt ghi đè tiền = 10 ở mỗi ngày nên cuối cùng chỉ còn 10 nghìn.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'tiền', expr: 0, note: 'Ống heo rỗng (0)' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'ngày',
          body: [{ id: 'b4', type: 'set', var: 'tiền', expr: 10, note: 'Bỏ tiền vào ống' }]
        },
        { id: 'b5', type: 'say', var: 'tiền' }
      ],
      palette: [
        { label: 'Đặt tiền thành 10', block: { type: 'set', var: 'tiền', expr: 10 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi tiền một lượng 10', block: { type: 'change', var: 'tiền', delta: 10 }, tag: 'Linh kiện' },
        { label: 'Thay đổi tiền một lượng 5', block: { type: 'change', var: 'tiền', delta: 5 }, tag: 'Linh kiện' }
      ],
      guidedBlocks: [
        { type: 'set', var: 'tiền', expr: 10 },
        { type: 'change', var: 'tiền', delta: 10 },
        { type: 'change', var: 'tiền', delta: 5 }
      ],
      hints: [
        'Tầng 1 (Quan sát): Chạy từng bước Ca 1 — sang ngày 2 tiền vẫn đứng yên ở 10.',
        'Tầng 2 (Khoanh vùng): Khối "Đặt" thay thế giá trị cũ thay vì cộng thêm 10.',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Thay đổi tiền một lượng 10".'
      ],
      reasons: [
        { text: 'Khối "Thay đổi tiền một lượng 10" cộng dồn mỗi ngày; khối "Đặt" xóa tiền cũ.', correct: true },
        { text: 'Chỉ cần cộng 5 mỗi ngày.', correct: false },
        { text: 'Cần đặt tiền ban đầu bằng 10.', correct: false }
      ],
      why: 'Tích lũy tiền tiết kiệm qua nhiều ngày phải dùng khối Thay đổi (+10).'
    },

    {
      id: 'SC29', kind: 'Scratch', level: 'Nâng cao', vizType: 'grid',
      vizConfig: { targetCols: 6, countVar: 'trứng', unit: 'quả trứng' },
      title: 'Khay trứng đếm thiếu cột 6',
      goal: 'Đếm trứng trong khay n hàng, mỗi hàng 6 quả (6 × n)',
      desc: 'Khay trứng gồm n hàng, mỗi hàng 6 ô. Hãy sửa vòng lặp trong để đếm đủ toàn bộ khay.',
      tests: [[2, 12, 'Ca lộ lỗi'], [1, 6, '1 hàng'], [0, 0, 'Ca biên (0)'], [3, 18, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 5, 'Nhập số hàng n (0–5)'),
      oracle: (n) => n * 6,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Kiểm tra vòng lặp trong đang duyệt mấy cột cho mỗi hàng trứng.',
      prediction: {
        testIndex: 0,
        question: 'Với 2 hàng (mỗi hàng 6 quả), vòng trong lặp 5 lần sẽ đếm được mấy quả?',
        choices: ['12 quả', '10 quả (thiếu cột thứ 6!)', '6 quả'],
        correctChoice: 1,
        explain: '2 hàng × 5 cột = 10 quả, thiếu mất 2 quả ở cột cuối cùng.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'trứng', expr: 0, note: 'Bộ đếm trứng = 0' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'hàng',
          body: [{
            id: 'b4', type: 'repeat', times: 5, counterVar: 'cột',
            body: [{ id: 'b5', type: 'change', var: 'trứng', delta: 1, note: 'Đếm 1 quả trứng' }]
          }]
        },
        { id: 'b6', type: 'say', var: 'trứng' }
      ],
      palette: [
        { label: 'Lặp lại 5 lần', block: { type: 'repeat', times: 5, counterVar: 'cột' }, tag: 'Khối ban đầu' },
        { label: 'Lặp lại 6 lần', block: { type: 'repeat', times: 6, counterVar: 'cột' }, tag: 'Linh kiện' },
        { label: 'Lặp lại 4 lần', block: { type: 'repeat', times: 4, counterVar: 'cột' }, tag: 'Linh kiện' }
      ],
      guidedValues: [5, 6, 4], guidedField: 'times',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (1 hàng) — kết quả là 5 thay vì 6 quả.',
        'Tầng 2 (Khoanh vùng): Vòng lặp đếm cột đang dừng ở 5 lượt thay vì 6 lượt.',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Lặp lại 6 lần".'
      ],
      reasons: [
        { text: 'Mỗi hàng có 6 quả nên vòng lặp cột cần lặp đúng 6 lần để đạt n × 6.', correct: true },
        { text: 'Mỗi ô phải tăng biến trứng thêm 6.', correct: false },
        { text: 'Vòng lặp ngoài bị thiếu 1 hàng.', correct: false }
      ],
      why: 'Vòng lặp trong điều khiển số cột của mỗi hàng, cần lặp 6 lần.'
    },

    {
      id: 'SC30', kind: 'Scratch', level: 'Nâng cao', vizType: 'seeds',
      vizConfig: { varName: 'khối', unit: 'khối gỗ' },
      title: 'Tháp khối nhân đôi từ 2 sai',
      goal: 'Bắt đầu từ 2 khối; lặp n lượt mỗi lượt gấp đôi (2 × 2^n)',
      desc: 'Tầng đáy có sẵn 2 khối gỗ. Sau mỗi lượt mở rộng, tổng số khối tăng gấp đôi.',
      tests: [[3, 16, 'Ca lộ lỗi'], [0, 2, 'Ca biên (0)'], [1, 4, 'Ca trùng hợp (1)'], [4, 32, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 6, 'Nhập số lượt n (0–6)'),
      oracle: (n) => 2 * (2 ** n),
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Chú ý Ca 3 (n = 1) cả cộng 2 và nhân 2 đều ra 4, nhưng từ n = 2 sẽ lệch ngay!',
      prediction: {
        testIndex: 0,
        question: 'Bắt đầu từ 2 khối, sau 3 lượt khối cộng +2 sẽ tạo mấy khối?',
        choices: ['16 khối (2→4→8→16)', '8 khối (2→4→6→8 — sai!)', '6 khối'],
        correctChoice: 1,
        explain: 'Cộng 2 mỗi lượt tạo 2 → 4 → 6 → 8; nhân đôi phải là 2 → 4 → 8 → 16.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'khối', expr: 2, note: 'Ban đầu có 2 khối' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [{ id: 'b4', type: 'change', var: 'khối', delta: 2, note: 'Cập nhật số khối' }]
        },
        { id: 'b5', type: 'say', var: 'khối' }
      ],
      palette: [
        { label: 'Thay đổi khối một lượng 2', block: { type: 'change', var: 'khối', delta: 2 }, tag: 'Khối ban đầu' },
        { label: 'Đặt khối thành khối × 2', block: { type: 'set', var: 'khối', expr: { op: '×', left: { var: 'khối' }, right: 2 } }, tag: 'Linh kiện' },
        { label: 'Đặt khối thành 4', block: { type: 'set', var: 'khối', expr: 4 }, tag: 'Linh kiện' }
      ],
      guidedBlocks: [
        { type: 'change', var: 'khối', delta: 2 },
        { type: 'set', var: 'khối', expr: { op: '×', left: { var: 'khối' }, right: 2 } },
        { type: 'set', var: 'khối', expr: 4 }
      ],
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (n = 3) — lượt 1 ra 4 đúng, nhưng lượt 2 ra 6 thay vì 8!',
        'Tầng 2 (Khoanh vùng): Cộng thêm 2 chỉ đúng tình cờ ở lượt đầu (2 + 2 = 2 × 2 = 4).',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Đặt khối thành khối × 2".'
      ],
      reasons: [
        { text: 'Gấp đôi phải lấy giá trị hiện tại nhân 2 (`khối × 2`), không phải cộng đều 2.', correct: true },
        { text: 'Đặt khối thành 4 là đủ.', correct: false },
        { text: 'Cần khởi tạo khối bằng 1.', correct: false }
      ],
      why: 'Một ca trùng hợp (n = 1) không đủ chứng minh đúng; nhân đôi thực sự là đặt thành khối × 2.'
    },

    /* ===================== LÔ 4 SCRATCH (SC31–SC40: 4 Dễ · 4 Trung bình · 2 Nâng cao) ===================== */
    {
      id: 'SC31', kind: 'Scratch', level: 'Dễ', vizType: 'robot_ray',
      title: 'Robot bước đôi đi quá ngắn',
      goal: 'Đi n bước đôi, mỗi bước 2 ô (đích tại 2 × n)',
      desc: 'Robot bật chế độ chạy nhanh: lặp n lượt, mỗi lượt nhảy đúng 2 ô về phía trước.',
      tests: [[4, 8, 'Ca lộ lỗi'], [1, 2, '1 bước'], [0, 0, 'Ca biên (0)'], [5, 10, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 6, 'Nhập số bước đôi n (0–6)'),
      oracle: (n) => n * 2,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Kiểm tra độ dài mỗi bước di chuyển bên trong vòng lặp.',
      prediction: {
        testIndex: 0,
        question: 'Với n = 4 bước đôi, khối đang đi 1 ô sẽ đưa robot tới ô nào?',
        choices: ['Ô 8', 'Ô 4 (thiếu một nửa quãng đường!)', 'Ô 12'],
        correctChoice: 1,
        explain: 'Lặp 4 lần mà mỗi lần chỉ đi 1 ô nên robot chỉ tới 4 thay vì 8.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'x', expr: 0, note: 'Robot ở gốc 0' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [{ id: 'b4', type: 'move', axis: 'x', steps: 1 }]
        },
        { id: 'b5', type: 'say', var: 'x' }
      ],
      palette: [
        { label: 'Di chuyển 1 ô', block: { type: 'move', axis: 'x', steps: 1 }, tag: 'Khối ban đầu' },
        { label: 'Di chuyển 2 ô', block: { type: 'move', axis: 'x', steps: 2 }, tag: 'Linh kiện' },
        { label: 'Di chuyển 3 ô', block: { type: 'move', axis: 'x', steps: 3 }, tag: 'Linh kiện' }
      ],
      guidedValues: [1, 2, 3], guidedField: 'steps',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (n = 4) — robot dừng giữa đường tại ô 4 thay vì ô 8.',
        'Tầng 2 (Khoanh vùng): Mỗi bước đôi cần dài 2 ô chứ không phải 1 ô.',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Di chuyển 2 ô".'
      ],
      reasons: [
        { text: 'Mỗi lượt đi 2 ô qua n lượt sẽ đưa robot tới đúng vị trí 2 × n.', correct: true },
        { text: 'Cần đặt vị trí ban đầu x = 2.', correct: false },
        { text: 'Phải di chuyển 3 ô mỗi lượt.', correct: false }
      ],
      why: 'Độ dài mỗi bước quyết định hệ số nhân: 2 ô × n lượt = 2n.'
    },

    {
      id: 'SC32', kind: 'Scratch', level: 'Dễ', vizType: 'lamp',
      vizConfig: { varName: 'giây', lampVar: 'chuông', threshold: 0, max: 10, label: 'Giây còn lại', onText: 'CHUÔNG RUNG (1) — Hết giờ!', offText: 'CHUÔNG TẮT (0) — Còn giờ' },
      title: 'Chuông hết giờ rung nhầm lúc',
      goal: 'Chỉ rung chuông (1) khi số giây còn lại bằng đúng 0',
      desc: 'Đồng hồ thi đấu chỉ rung chuông (1) đúng lúc hết giờ (giây = 0). Khi còn giây (> 0) phải im lặng (0).',
      tests: [[0, 1, 'Ca biên (hết giờ)'], [5, 0, 'Còn 5 giây'], [1, 0, 'Còn 1 giây'], [10, 0, 'Còn nhiều']],
      inputSpec: parseSingleInt(0, 30, 'Nhập số giây còn lại n (0–30)'),
      oracle: (n) => (n === 0 ? 1 : 0),
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Kiểm tra phép so sánh với số 0 trong khối "Nếu giây ... 0".',
      prediction: {
        testIndex: 0,
        question: 'Khi giây = 0 (đã hết giờ), điều kiện đang lỗi `giây > 0` cho kết quả mấy?',
        choices: ['1 (rung chuông)', '0 (im lặng — bị ngược hoàn toàn!)', '10'],
        correctChoice: 1,
        explain: '0 > 0 là Sai nên hết giờ lại không rung, còn khi 5 giây lại rung liên tục!'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'giây', expr: { input: 'n' }, note: 'Nạp số giây còn lại' },
        {
          id: 'b3', type: 'if_else', left: { var: 'giây' }, op: '>', right: 0,
          body: [{ id: 'b4', type: 'set', var: 'chuông', expr: 1, note: 'Rung chuông (1)' }],
          elseBody: [{ id: 'b5', type: 'set', var: 'chuông', expr: 0, note: 'Tắt chuông (0)' }]
        },
        { id: 'b6', type: 'say', var: 'chuông' }
      ],
      palette: [
        { label: 'Nếu giây > 0', block: { type: 'if_else', left: { var: 'giây' }, op: '>', right: 0 }, tag: 'Khối ban đầu' },
        { label: 'Nếu giây = 0', block: { type: 'if_else', left: { var: 'giây' }, op: '=', right: 0 }, tag: 'Linh kiện' },
        { label: 'Nếu giây ≥ 0', block: { type: 'if_else', left: { var: 'giây' }, op: '≥', right: 0 }, tag: 'Linh kiện' }
      ],
      guidedValues: ['>', '=', '≥'], guidedField: 'op',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (0 giây) và Ca 2 (5 giây) — chuông đang hoạt động ngược hẳn!',
        'Tầng 2 (Khoanh vùng): Chỉ khi giây bằng đúng 0 mới rung chuông.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Nếu giây = 0".'
      ],
      reasons: [
        { text: 'Điều kiện `giây = 0` chỉ đúng khi hết giờ; `>` và `≥` làm chuông rung sai lúc.', correct: true },
        { text: 'Phải dùng `giây ≥ 0` mới rung khi hết giờ.', correct: false },
        { text: 'Cần đổi số 0 thành số 1.', correct: false }
      ],
      why: 'Kiểm tra đúng một mốc duy nhất (bằng 0) phải dùng phép bằng (=).'
    },

    {
      id: 'SC33', kind: 'Scratch', level: 'Dễ', vizType: 'stars',
      vizConfig: { varName: 'hạt', unit: 'hạt vòng' },
      title: 'Vòng tay quên 5 hạt đầu',
      goal: 'Tổng số hạt trên vòng tay: 5 hạt sẵn + n hạt xâu thêm',
      desc: 'Dây vòng tay đã xâu sẵn 5 hạt màu. Em xâu thêm n lượt, mỗi lượt 1 hạt nữa.',
      tests: [[4, 9, 'Ca lộ lỗi'], [0, 5, 'Ca biên (0 lượt)'], [1, 6, '1 lượt'], [7, 12, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 10, 'Nhập số hạt xâu thêm n (0–10)'),
      oracle: (n) => 5 + n,
      suspectBlockId: 'b2', suspectLine: 1,
      lineNote: 'Kiểm tra số hạt khởi tạo trước khi xâu thêm n lượt.',
      prediction: {
        testIndex: 0,
        question: 'Với n = 4 hạt xâu thêm, khởi tạo `hạt = 0` sẽ báo vòng có mấy hạt?',
        choices: ['9 hạt', '4 hạt (quên 5 hạt có sẵn!)', '5 hạt'],
        correctChoice: 1,
        explain: 'Bắt đầu từ 0 rồi cộng 4 lượt 1 chỉ ra 4 hạt thay vì 5 + 4 = 9 hạt.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'hạt', expr: 0, note: 'Số hạt có sẵn' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [{ id: 'b4', type: 'change', var: 'hạt', delta: 1, note: 'Xâu thêm 1 hạt' }]
        },
        { id: 'b5', type: 'say', var: 'hạt' }
      ],
      palette: [
        { label: 'Đặt hạt thành 0', block: { type: 'set', var: 'hạt', expr: 0 }, tag: 'Khối ban đầu' },
        { label: 'Đặt hạt thành 5', block: { type: 'set', var: 'hạt', expr: 5 }, tag: 'Linh kiện' },
        { label: 'Đặt hạt thành 3', block: { type: 'set', var: 'hạt', expr: 3 }, tag: 'Linh kiện' }
      ],
      guidedValues: [0, 5, 3], guidedField: 'expr',
      hints: [
        'Tầng 1 (Quan sát): Thử Ca 2 (n = 0) — chưa xâu thêm nhưng trên vòng đã có 5 hạt.',
        'Tầng 2 (Khoanh vùng): Biến "hạt" đang được khởi tạo là 0 thay vì 5.',
        'Tầng 3 (Cách sửa): Chọn khối #2 và thay bằng "Đặt hạt thành 5".'
      ],
      reasons: [
        { text: 'Trên vòng đã có sẵn 5 hạt nên cần đặt khởi tạo `hạt = 5` trước vòng lặp.', correct: true },
        { text: 'Mỗi lượt phải xâu thêm 5 hạt.', correct: false },
        { text: 'Đặt khởi tạo thành 3 là đủ.', correct: false }
      ],
      why: 'Tổng số phần tử sau n lượt = số ban đầu (5) + số thêm vào (n).'
    },

    {
      id: 'SC34', kind: 'Scratch', level: 'Dễ', vizType: 'clock',
      vizConfig: { varName: 'ngày', unit: 'ngày' },
      title: 'Lịch cộng một tuần bị thiếu',
      goal: 'Tính ngày sau đúng 1 tuần kể từ ngày n (n + 7)',
      desc: 'Hôm nay là ngày n trong tháng (giả sử chưa sang tháng mới). Sau đúng 1 tuần (7 ngày) là ngày bao nhiêu?',
      tests: [[10, 17, 'Ca lộ lỗi'], [1, 8, 'Đầu tháng'], [20, 27, 'Cuối tháng'], [5, 12, 'Ca nhỏ']],
      inputSpec: parseSingleInt(1, 24, 'Nhập ngày hiện tại n (1–24)'),
      oracle: (n) => n + 7,
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Một tuần lễ có 7 ngày — kiểm tra số cộng thêm ở khối #3.',
      prediction: {
        testIndex: 0,
        question: 'Hôm nay ngày 10, khối đang cộng +6 sẽ báo sau 1 tuần là ngày mấy?',
        choices: ['Ngày 17', 'Ngày 16 (thiếu 1 ngày!)', 'Ngày 15'],
        correctChoice: 1,
        explain: 'Cộng 6 chỉ ra 10 + 6 = 16, thiếu 1 ngày vì một tuần có 7 ngày.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm nút' },
        { id: 'b2', type: 'set', var: 'ngày', expr: { input: 'n' }, note: 'Ngày hôm nay' },
        { id: 'b3', type: 'change', var: 'ngày', delta: 6, note: 'Cộng thêm 1 tuần' },
        { id: 'b4', type: 'say', var: 'ngày' }
      ],
      palette: [
        { label: 'Thay đổi ngày một lượng 6', block: { type: 'change', var: 'ngày', delta: 6 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi ngày một lượng 7', block: { type: 'change', var: 'ngày', delta: 7 }, tag: 'Linh kiện' },
        { label: 'Thay đổi ngày một lượng 5', block: { type: 'change', var: 'ngày', delta: 5 }, tag: 'Linh kiện' }
      ],
      guidedValues: [6, 7, 5], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (ngày 1) — sau 1 tuần phải là ngày 8 nhưng máy ra ngày 7.',
        'Tầng 2 (Khoanh vùng): Một tuần có 7 ngày chứ không phải 6 ngày.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Thay đổi ngày một lượng 7".'
      ],
      reasons: [
        { text: 'Một tuần có đúng 7 ngày nên cần cộng thêm 7 vào ngày hiện tại.', correct: true },
        { text: 'Chỉ tính 5 ngày đi học.', correct: false },
        { text: 'Cần đặt ngày thành 7.', correct: false }
      ],
      why: 'Cộng đúng 7 ngày cho ngày tương ứng của tuần kế tiếp.'
    },

    {
      id: 'SC35', kind: 'Scratch', level: 'Trung bình', vizType: 'door',
      vizConfig: { varName: 'điểm', doorVar: 'vàng', threshold: 90, label: 'ĐIỂM THI', ruleText: 'Từ 90 điểm trở lên (≥ 90): Huy chương Vàng (1)' },
      title: 'Huy chương Vàng bị trao ngược',
      goal: 'Điểm từ 90 trở lên nhận Huy chương Vàng (1), thấp hơn là 0',
      desc: 'Hội thi Tin học trẻ trao Huy chương Vàng (1) cho thí sinh đạt từ 90 điểm trở lên.',
      tests: [[90, 1, 'Ca biên (90)'], [89, 0, 'Dưới ngưỡng'], [98, 1, 'Điểm cao'], [50, 0, 'Chưa đạt']],
      inputSpec: parseSingleInt(0, 100, 'Nhập điểm thi n (0–100)'),
      oracle: (n) => (n >= 90 ? 1 : 0),
      initialEnv: (n) => ({ 'điểm': n }),
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Xem chiều dấu so sánh tại khối "Nếu điểm ... 90".',
      prediction: {
        testIndex: 0,
        question: 'Bạn đạt 90 điểm, điều kiện đang lỗi `điểm < 90` trả về mấy?',
        choices: ['1 (Huy chương Vàng)', '0 (không có — ngược hoàn toàn!)', '90'],
        correctChoice: 1,
        explain: '90 < 90 là Sai nên bạn 90 điểm trượt, còn bạn 50 điểm lại nhận Vàng!'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'vàng', expr: 0, note: 'Mặc định chưa có (0)' },
        {
          id: 'b3', type: 'if', left: { var: 'điểm' }, op: '<', right: 90,
          body: [{ id: 'b4', type: 'set', var: 'vàng', expr: 1, note: 'Trao Huy chương Vàng (1)' }]
        },
        { id: 'b5', type: 'say', var: 'vàng' }
      ],
      palette: [
        { label: 'Nếu điểm < 90', block: { type: 'if', left: { var: 'điểm' }, op: '<', right: 90 }, tag: 'Khối ban đầu' },
        { label: 'Nếu điểm ≥ 90', block: { type: 'if', left: { var: 'điểm' }, op: '≥', right: 90 }, tag: 'Linh kiện' },
        { label: 'Nếu điểm > 90', block: { type: 'if', left: { var: 'điểm' }, op: '>', right: 90 }, tag: 'Linh kiện' }
      ],
      guidedValues: ['<', '≥', '>'], guidedField: 'op',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 4 (50 điểm) — 50 điểm lại nhận Huy chương Vàng!',
        'Tầng 2 (Khoanh vùng): Dấu "<" bị ngược; còn dấu ">" sẽ bỏ sót đúng mốc 90.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Nếu điểm ≥ 90".'
      ],
      reasons: [
        { text: 'Điều kiện `điểm ≥ 90` vừa đúng chiều lớn hơn vừa giữ được ca biên 90 điểm.', correct: true },
        { text: 'Chỉ cần đổi thành `điểm > 90`.', correct: false },
        { text: 'Phải mặc định vàng = 1.', correct: false }
      ],
      why: 'Từ 90 trở lên đòi hỏi dấu ≥ để nhận cả 90 và mọi điểm cao hơn.'
    },

    {
      id: 'SC36', kind: 'Scratch', level: 'Trung bình', vizType: 'robot_ray',
      title: 'Sâu đo bò tới quên co lại',
      goal: 'Lặp n lượt: duỗi +4 ô rồi co −1 ô (mỗi lượt ròng 3 ô → 3 × n)',
      desc: 'Chú sâu đo duỗi thân tiến 4 ô rồi co đuôi lùi 1 ô. Sau n lượt chú dừng tại ô 3 × n.',
      tests: [[3, 9, 'Ca lộ lỗi'], [1, 3, '1 lượt'], [0, 0, 'Ca biên (0)'], [4, 12, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 4, 'Nhập số lượt bò n (0–4)'),
      oracle: (n) => n * 3,
      suspectBlockId: 'b5', suspectLine: 4,
      lineNote: 'Bước co đuôi phải lùi lại (−1), kiểm tra dấu của khối #5.',
      prediction: {
        testIndex: 0,
        question: 'Với n = 3 lượt, khối co đuôi đang là +1 sẽ đưa sâu đo tới ô nào?',
        choices: ['Ô 9 (mỗi lượt +3)', 'Ô 15 (mỗi lượt +5 — trượt quá xa!)', 'Ô 12'],
        correctChoice: 1,
        explain: 'Cả hai khối đều dương (+4 và +1) nên mỗi lượt tiến tới +5, sau 3 lượt là 15.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'x', expr: 0, note: 'Xuất phát tại 0' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [
            { id: 'b4', type: 'change', var: 'x', delta: 4, note: 'Duỗi tiến 4 ô' },
            { id: 'b5', type: 'change', var: 'x', delta: 1, note: 'Co đuôi lại' }
          ]
        },
        { id: 'b6', type: 'say', var: 'x' }
      ],
      palette: [
        { label: 'Thay đổi x một lượng 1', block: { type: 'change', var: 'x', delta: 1 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi x một lượng -1', block: { type: 'change', var: 'x', delta: -1 }, tag: 'Linh kiện' },
        { label: 'Thay đổi x một lượng -2', block: { type: 'change', var: 'x', delta: -2 }, tag: 'Linh kiện' }
      ],
      guidedValues: [1, -1, -2], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (n = 1) — sau lượt 1, sâu đo nhảy tới 5 thay vì 3.',
        'Tầng 2 (Khoanh vùng): Bước co đuôi cần trừ 1 (−1) chứ không cộng thêm 1.',
        'Tầng 3 (Cách sửa): Chọn khối #5 và thay bằng "Thay đổi x một lượng -1".'
      ],
      reasons: [
        { text: 'Duỗi +4 rồi co −1 cho quãng đường ròng +3 mỗi lượt; cộng +1 biến thành +5.', correct: true },
        { text: 'Cần co −2 mới ra 3 mỗi lượt.', correct: false },
        { text: 'Cần bỏ vòng lặp.', correct: false }
      ],
      why: '4 + (−1) = 3 nên sau n lượt sâu đo dừng đúng 3 × n.'
    },

    {
      id: 'SC37', kind: 'Scratch', level: 'Trung bình', vizType: 'candies',
      vizConfig: { varName: 'bút', iterVar: 'bàn', perItem: 2, itemLabel: 'bàn học (2 bút/bàn)', unit: 'cây bút' },
      title: 'Hộp bút bị xóa mất bút cũ',
      goal: 'Đếm tổng bút trên n bàn học, mỗi bàn 2 cây bút (2 × n)',
      desc: 'Lớp trưởng thu bút từ n bàn học, mỗi bàn có 2 cây bút bỏ chung vào hộp lớn.',
      tests: [[5, 10, 'Ca lộ lỗi'], [1, 2, 'Ca trùng hợp (1)'], [0, 0, 'Ca biên (0)'], [6, 12, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 10, 'Nhập số bàn học n (0–10)'),
      oracle: (n) => n * 2,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Kiểm tra khối cập nhật biến "bút" trong vòng lặp có đang dùng Đặt thay vì Thay đổi không.',
      prediction: {
        testIndex: 0,
        question: 'Với 5 bàn (mỗi bàn 2 bút), khối "Đặt bút thành 2" cho tổng mấy cây?',
        choices: ['10 cây', '2 cây (ghi đè mất bút các bàn trước!)', '5 cây'],
        correctChoice: 1,
        explain: 'Mỗi lượt lại đặt bút = 2 nên sau 5 bàn hộp vẫn chỉ có 2 cây.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'bút', expr: 0, note: 'Hộp bút rỗng (0)' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'bàn',
          body: [{ id: 'b4', type: 'set', var: 'bút', expr: 2, note: 'Cập nhật hộp bút' }]
        },
        { id: 'b5', type: 'say', var: 'bút' }
      ],
      palette: [
        { label: 'Đặt bút thành 2', block: { type: 'set', var: 'bút', expr: 2 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi bút một lượng 2', block: { type: 'change', var: 'bút', delta: 2 }, tag: 'Linh kiện' },
        { label: 'Thay đổi bút một lượng 1', block: { type: 'change', var: 'bút', delta: 1 }, tag: 'Linh kiện' }
      ],
      guidedBlocks: [
        { type: 'set', var: 'bút', expr: 2 },
        { type: 'change', var: 'bút', delta: 2 },
        { type: 'change', var: 'bút', delta: 1 }
      ],
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (5 bàn) — sang bàn 2, 3 biến bút vẫn đứng nguyên ở 2.',
        'Tầng 2 (Khoanh vùng): Khối "Đặt" thay thế toàn bộ giá trị đang có thay vì cộng thêm 2.',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Thay đổi bút một lượng 2".'
      ],
      reasons: [
        { text: 'Khối "Thay đổi bút một lượng 2" cộng dồn qua từng bàn; khối "Đặt" ghi đè thành 2.', correct: true },
        { text: 'Chỉ cần cộng 1 mỗi bàn.', correct: false },
        { text: 'Cần khởi tạo bút bằng 2.', correct: false }
      ],
      why: 'Thu gom tích lũy luôn dùng khối Thay đổi (+2) để giữ lại các phần tử đã thu.'
    },

    {
      id: 'SC38', kind: 'Scratch', level: 'Trung bình', vizType: 'robot_compass',
      title: 'Robot đi xuống nam bị rẽ ngang',
      goal: 'Quay xuống dưới (180°) và đi n ô theo trục y âm (Nói y = −n)',
      desc: 'Robot ở gốc (0, 0), hướng lên 0°. Cần quay ngược 180° để đi xuống phía nam (y giảm n).',
      tests: [[3, -3, 'Ca lộ lỗi'], [1, -1, '1 ô'], [4, -4, 'Ca mở rộng'], [0, 0, 'Ca biên (0)']],
      inputSpec: parseSingleInt(0, 4, 'Nhập số bước n (0–4)'),
      oracle: (n) => -n,
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Từ 0° hướng lên: quay 90° chỉ đi ngang (y = 0); quay 180° mới hướng thẳng xuống dưới.',
      prediction: {
        testIndex: 0,
        question: 'Đang hướng 0°, quay 90° rồi đi 3 ô thì tọa độ y của robot bằng mấy?',
        choices: ['y = -3 (xuống dưới)', 'y = 0 (đi ngang sang phải!)', 'y = +3'],
        correctChoice: 1,
        explain: 'Quay 90° làm robot đi ngang dọc trục x nên y không hề đổi (y = 0).'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set_pose', x: 0, y: 0, dir: 0, note: 'Ở gốc (0, 0), hướng 0°' },
        { id: 'b3', type: 'turn', angle: 90 },
        { id: 'b4', type: 'move', steps: { input: 'n' } },
        { id: 'b5', type: 'say', var: 'y' }
      ],
      palette: [
        { label: 'Quay 90 độ', block: { type: 'turn', angle: 90 }, tag: 'Khối ban đầu' },
        { label: 'Quay 180 độ', block: { type: 'turn', angle: 180 }, tag: 'Linh kiện' },
        { label: 'Quay -90 độ', block: { type: 'turn', angle: -90 }, tag: 'Linh kiện' }
      ],
      guidedValues: [90, 180, -90], guidedField: 'angle',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 — robot đi ngang sang phải làm y vẫn bằng 0!',
        'Tầng 2 (Khoanh vùng): Từ hướng lên (0°), muốn quay hẳn xuống dưới phải xoay 180°.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Quay 180 độ".'
      ],
      reasons: [
        { text: 'Quay 180° đổi từ hướng lên 0° thành hướng xuống 180° để đi theo trục y âm.', correct: true },
        { text: 'Quay −90° giúp robot đi xuống dưới.', correct: false },
        { text: 'Cần đọc tọa độ x thay vì y.', correct: false }
      ],
      why: 'Góc 180° hướng thẳng xuống dưới nên di chuyển n ô làm y = −n.'
    },

    {
      id: 'SC39', kind: 'Scratch', level: 'Nâng cao', vizType: 'grid',
      vizConfig: { targetCols: 2, countVar: 'ô', unit: 'ô đen' },
      title: 'Bàn cờ mini đếm dư cột',
      goal: 'Đếm số ô đen trong bảng n hàng, mỗi hàng 2 ô đen (2 × n)',
      desc: 'Một dải bàn cờ nhỏ có n hàng, mỗi hàng đúng 2 ô đen. Vòng lặp trong đang chạy thừa cột!',
      tests: [[3, 6, 'Ca lộ lỗi'], [1, 2, '1 hàng'], [0, 0, 'Ca biên (0)'], [5, 10, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 6, 'Nhập số hàng n (0–6)'),
      oracle: (n) => n * 2,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Kiểm tra vòng lặp trong đang đếm mấy ô đen cho mỗi hàng.',
      prediction: {
        testIndex: 0,
        question: 'Với 3 hàng (mỗi hàng 2 ô đen), vòng trong lặp 3 lần sẽ đếm ra mấy ô?',
        choices: ['6 ô', '9 ô (dư 1 cột mỗi hàng!)', '3 ô'],
        correctChoice: 1,
        explain: '3 hàng × 3 cột = 9 ô, dư ra 3 ô so với yêu cầu 2 ô đen mỗi hàng.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'ô', expr: 0, note: 'Khởi tạo bộ đếm ô = 0' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'hàng',
          body: [{
            id: 'b4', type: 'repeat', times: 3, counterVar: 'cột',
            body: [{ id: 'b5', type: 'change', var: 'ô', delta: 1, note: 'Đếm 1 ô đen' }]
          }]
        },
        { id: 'b6', type: 'say', var: 'ô' }
      ],
      palette: [
        { label: 'Lặp lại 3 lần', block: { type: 'repeat', times: 3, counterVar: 'cột' }, tag: 'Khối ban đầu' },
        { label: 'Lặp lại 2 lần', block: { type: 'repeat', times: 2, counterVar: 'cột' }, tag: 'Linh kiện' },
        { label: 'Lặp lại 4 lần', block: { type: 'repeat', times: 4, counterVar: 'cột' }, tag: 'Linh kiện' }
      ],
      guidedValues: [3, 2, 4], guidedField: 'times',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (1 hàng) — mỗi hàng chỉ có 2 ô đen nhưng máy đếm tới 3.',
        'Tầng 2 (Khoanh vùng): Vòng lặp cột bên trong đang thừa 1 lượt.',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Lặp lại 2 lần".'
      ],
      reasons: [
        { text: 'Mỗi hàng chỉ có 2 ô đen nên vòng lặp trong phải lặp 2 lần (tổng n × 2).', correct: true },
        { text: 'Cần lặp 4 lần mỗi hàng.', correct: false },
        { text: 'Cần đặt ô ban đầu bằng 2.', correct: false }
      ],
      why: 'Sửa vòng lặp trong về đúng số cột mục tiêu (2) để loại bỏ cột thừa.'
    },

    {
      id: 'SC40', kind: 'Scratch', level: 'Nâng cao', vizType: 'stars',
      vizConfig: { varName: 'điểm', unit: 'điểm thưởng' },
      title: 'Điểm thưởng bậc thang cộng nhầm',
      goal: 'Tính tổng điểm bậc thang 1 + 2 + … + n qua n lượt',
      desc: 'Qua mỗi màn chơi thứ 1, 2, …, n, em được cộng số điểm bằng đúng số thứ tự màn (bước).',
      tests: [[4, 10, 'Ca lộ lỗi'], [1, 1, 'Ca trùng hợp (1)'], [0, 0, 'Ca biên (0)'], [5, 15, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 8, 'Nhập số màn chơi n (0–8)'),
      oracle: (n) => (n * (n + 1)) / 2,
      suspectBlockId: 'b6', suspectLine: 5,
      lineNote: 'Biến "bước" đã tăng 1, 2, 3… nhưng biến "điểm" đang cộng hằng số 1 thay vì cộng biến bước!',
      prediction: {
        testIndex: 0,
        question: 'Với n = 4 màn, khối đang cộng cố định +1 vào điểm sẽ cho tổng mấy điểm?',
        choices: ['10 điểm (1+2+3+4)', '4 điểm (chỉ cộng 1+1+1+1!)', '8 điểm'],
        correctChoice: 1,
        explain: 'Mỗi màn chỉ cộng 1 điểm thay vì cộng theo biến bước nên 4 màn chỉ được 4 điểm.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'điểm', expr: 0, note: 'Tổng điểm = 0' },
        { id: 'b3', type: 'set', var: 'bước', expr: 0, note: 'Số thứ tự màn = 0' },
        {
          id: 'b4', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [
            { id: 'b5', type: 'change', var: 'bước', delta: 1, note: 'Tăng số thứ tự màn' },
            { id: 'b6', type: 'change', var: 'điểm', delta: 1, note: 'Cộng điểm màn này' }
          ]
        },
        { id: 'b7', type: 'say', var: 'điểm' }
      ],
      palette: [
        { label: 'Thay đổi điểm một lượng 1', block: { type: 'change', var: 'điểm', delta: 1 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi điểm một lượng bước', block: { type: 'change', var: 'điểm', delta: { var: 'bước' } }, tag: 'Linh kiện' },
        { label: 'Đặt điểm thành bước', block: { type: 'set', var: 'điểm', expr: { var: 'bước' } }, tag: 'Linh kiện' }
      ],
      guidedBlocks: [
        { type: 'change', var: 'điểm', delta: 1 },
        { type: 'change', var: 'điểm', delta: { var: 'bước' } },
        { type: 'set', var: 'điểm', expr: { var: 'bước' } }
      ],
      hints: [
        'Tầng 1 (Quan sát): Chạy từng bước Ca 1 (n = 4) — biến bước lên 2, 3, 4 nhưng điểm chỉ tăng thêm 1 mỗi lần.',
        'Tầng 2 (Khoanh vùng): Khối #6 phải cộng thêm giá trị biến "bước" vào "điểm" (không phải ghi đè bằng Đặt!).',
        'Tầng 3 (Cách sửa): Chọn khối #6 và thay bằng "Thay đổi điểm một lượng bước".'
      ],
      reasons: [
        { text: 'Cần cộng biến `bước` vào `điểm` ở mỗi lượt để tạo tổng 1 + 2 + … + n.', correct: true },
        { text: 'Đặt điểm thành bước sẽ cho tổng đúng.', correct: false },
        { text: 'Cần khởi tạo điểm bằng 1.', correct: false }
      ],
      why: 'Cộng dồn biến chạy `bước` (1, 2, …, n) tạo tổng bậc thang n × (n + 1) / 2.'
    },

    /* ===================== LÔ 5 SCRATCH (SC41–SC50: 4 Dễ · 4 Trung bình · 2 Nâng cao) ===================== */
    {
      id: 'SC41', kind: 'Scratch', level: 'Dễ', vizType: 'candies',
      vizConfig: { varName: 'cam', iterVar: 'túi', perItem: 5, itemLabel: 'túi cam (5 quả/túi)', unit: 'quả cam' },
      title: 'Giỏ cam đếm thiếu mỗi túi',
      goal: 'Tổng số cam trong n túi, mỗi túi 5 quả (5 × n)',
      desc: 'Bác nông dân đóng n túi cam, mỗi túi có đúng 5 quả. Hãy sửa lượng cộng mỗi túi.',
      tests: [[3, 15, 'Ca lộ lỗi'], [1, 5, '1 túi'], [0, 0, 'Ca biên (0)'], [4, 20, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 10, 'Nhập số túi cam n (0–10)'),
      oracle: (n) => n * 5,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Mỗi túi có 5 quả cam — kiểm tra số cộng thêm trong vòng lặp.',
      prediction: {
        testIndex: 0,
        question: 'Với 3 túi (mỗi túi 5 quả), khối đang cộng +4 sẽ đếm ra mấy quả?',
        choices: ['15 quả', '12 quả (thiếu 1 quả mỗi túi!)', '9 quả'],
        correctChoice: 1,
        explain: '3 túi × 4 quả = 12 quả, thiếu 3 quả so với 15 quả thực tế.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'cam', expr: 0, note: 'Giỏ ban đầu 0 quả' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'túi',
          body: [{ id: 'b4', type: 'change', var: 'cam', delta: 4, note: 'Cộng cam từ túi' }]
        },
        { id: 'b5', type: 'say', var: 'cam' }
      ],
      palette: [
        { label: 'Thay đổi cam một lượng 4', block: { type: 'change', var: 'cam', delta: 4 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi cam một lượng 5', block: { type: 'change', var: 'cam', delta: 5 }, tag: 'Linh kiện' },
        { label: 'Thay đổi cam một lượng 6', block: { type: 'change', var: 'cam', delta: 6 }, tag: 'Linh kiện' }
      ],
      guidedValues: [4, 5, 6], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (1 túi) — đáng ra 5 quả nhưng máy ra 4 quả.',
        'Tầng 2 (Khoanh vùng): Lượng cộng mỗi lượt trong vòng lặp đang bị hụt 1.',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Thay đổi cam một lượng 5".'
      ],
      reasons: [
        { text: 'Mỗi túi có 5 quả cam nên cần cộng đúng 5 vào biến cam ở mỗi lượt.', correct: true },
        { text: 'Cần cộng 6 quả mỗi túi.', correct: false },
        { text: 'Cần đặt cam ban đầu thành 1.', correct: false }
      ],
      why: 'Mỗi túi 5 quả lặp n lần cho tổng đúng 5 × n quả cam.'
    },

    {
      id: 'SC42', kind: 'Scratch', level: 'Dễ', vizType: 'door',
      vizConfig: { varName: 'tải', doorVar: 'qua', threshold: 8, label: 'TẢI TRỌNG (tấn)', ruleText: 'Tối đa 8 tấn (≤ 8) được qua cầu' },
      title: 'Cầu chặn nhầm xe đúng 8 tấn',
      goal: 'Xe nặng từ 8 tấn trở xuống (tải ≤ 8): được qua (1), nặng hơn: cấm (0)',
      desc: 'Biển báo cầu ghi tải trọng tối đa 8 tấn. Xe đúng 8 tấn vẫn được phép qua cầu (1).',
      tests: [[8, 1, 'Ca biên (8 tấn)'], [9, 0, 'Quá tải'], [5, 1, 'Nhẹ an toàn'], [12, 0, 'Rất nặng']],
      inputSpec: parseSingleInt(1, 20, 'Nhập tải trọng xe n (1–20 tấn)'),
      oracle: (n) => (n <= 8 ? 1 : 0),
      initialEnv: (n) => ({ 'tải': n }),
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Kiểm tra phép so sánh với mốc 8 tấn: "tối đa 8" nghĩa là ≤ 8.',
      prediction: {
        testIndex: 0,
        question: 'Xe nặng đúng 8 tấn, điều kiện đang lỗi `tải < 8` có cho qua không?',
        choices: ['Được qua (1)', 'Bị chặn (0 — bỏ sót mốc 8 tấn!)', '8'],
        correctChoice: 1,
        explain: '8 < 8 là Sai nên xe đúng 8 tấn bị chặn oan.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'qua', expr: 0, note: 'Mặc định chưa mở (0)' },
        {
          id: 'b3', type: 'if', left: { var: 'tải' }, op: '<', right: 8,
          body: [{ id: 'b4', type: 'set', var: 'qua', expr: 1, note: 'Cho xe qua (1)' }]
        },
        { id: 'b5', type: 'say', var: 'qua' }
      ],
      palette: [
        { label: 'Nếu tải < 8', block: { type: 'if', left: { var: 'tải' }, op: '<', right: 8 }, tag: 'Khối ban đầu' },
        { label: 'Nếu tải ≤ 8', block: { type: 'if', left: { var: 'tải' }, op: '≤', right: 8 }, tag: 'Linh kiện' },
        { label: 'Nếu tải ≥ 8', block: { type: 'if', left: { var: 'tải' }, op: '≥', right: 8 }, tag: 'Linh kiện' }
      ],
      guidedValues: ['<', '≤', '≥'], guidedField: 'op',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (8 tấn) — cổng cầu vẫn đóng (0).',
        'Tầng 2 (Khoanh vùng): "Tối đa 8 tấn" gồm cả trường hợp bằng 8 (≤ 8).',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Nếu tải ≤ 8".'
      ],
      reasons: [
        { text: 'Phép `≤ 8` cho phép cả xe nặng đúng 8 tấn qua cầu, còn `< 8` bỏ sót mốc 8.', correct: true },
        { text: 'Phải dùng `≥ 8` mới an toàn.', correct: false },
        { text: 'Cần đặt qua = 1 ngay từ đầu.', correct: false }
      ],
      why: 'Giới hạn "tối đa 8" nghĩa là nhỏ hơn hoặc bằng 8 (≤ 8).'
    },

    {
      id: 'SC43', kind: 'Scratch', level: 'Dễ', vizType: 'clock',
      vizConfig: { varName: 'mốc', unit: 'bậc' },
      title: 'Thang đếm lùi 3 bậc sai',
      goal: 'Từ bậc n lùi xuống đúng 3 bậc (n − 3)',
      desc: 'Nhân vật đang ở bậc thang n. Khi bấm nút Xuống nhanh, phải lùi xuống đúng 3 bậc.',
      tests: [[10, 7, 'Ca lộ lỗi'], [3, 0, 'Ca biên (về 0)'], [15, 12, 'Ca mở rộng'], [6, 3, 'Ca nhỏ']],
      inputSpec: parseSingleInt(3, 40, 'Nhập bậc hiện tại n (3–40)'),
      oracle: (n) => n - 3,
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Kiểm tra lượng trừ ở khối Thay đổi mốc.',
      prediction: {
        testIndex: 0,
        question: 'Đang ở bậc 10, khối đang trừ −1 sẽ đưa nhân vật xuống bậc mấy?',
        choices: ['Bậc 7', 'Bậc 9 (mới lùi 1 bậc!)', 'Bậc 13'],
        correctChoice: 1,
        explain: 'Thay đổi −1 chỉ giảm 10 xuống 9 thay vì lùi 3 bậc xuống 7.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm nút' },
        { id: 'b2', type: 'set', var: 'mốc', expr: { input: 'n' }, note: 'Bậc hiện tại' },
        { id: 'b3', type: 'change', var: 'mốc', delta: -1, note: 'Lùi bậc thang' },
        { id: 'b4', type: 'say', var: 'mốc' }
      ],
      palette: [
        { label: 'Thay đổi mốc một lượng -1', block: { type: 'change', var: 'mốc', delta: -1 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi mốc một lượng -3', block: { type: 'change', var: 'mốc', delta: -3 }, tag: 'Linh kiện' },
        { label: 'Thay đổi mốc một lượng 3', block: { type: 'change', var: 'mốc', delta: 3 }, tag: 'Linh kiện' }
      ],
      guidedValues: [-1, -3, 3], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (bậc 3) — đáng ra xuống bậc 0 nhưng mới xuống bậc 2.',
        'Tầng 2 (Khoanh vùng): Lượng giảm phải là −3 chứ không phải −1.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Thay đổi mốc một lượng -3".'
      ],
      reasons: [
        { text: 'Lùi 3 bậc cần thay đổi một lượng −3; −1 chỉ lùi 1 bậc, còn +3 là đi lên.', correct: true },
        { text: 'Phải dùng lượng +3.', correct: false },
        { text: 'Cần đặt mốc thành 3.', correct: false }
      ],
      why: 'Giảm 3 đơn vị từ giá trị n tương ứng thay đổi một lượng −3.'
    },

    {
      id: 'SC44', kind: 'Scratch', level: 'Dễ', vizType: 'stars',
      vizConfig: { varName: 'điểm', unit: 'điểm' },
      title: 'Bảng điểm cộng sẵn nhầm 3',
      goal: 'Ghi n lượt, mỗi lượt 3 điểm (tổng 3 × n)',
      desc: 'Trò chơi ném bóng bắt đầu từ 0 điểm. Mỗi lần ném trúng (lặp n lượt) được cộng 3 điểm.',
      tests: [[3, 9, 'Ca lộ lỗi'], [0, 0, 'Ca biên (0)'], [1, 3, '1 lượt'], [4, 12, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 8, 'Nhập số lần ném trúng n (0–8)'),
      oracle: (n) => n * 3,
      suspectBlockId: 'b2', suspectLine: 1,
      lineNote: 'Kiểm tra điểm khởi đầu trước khi ném bóng.',
      prediction: {
        testIndex: 0,
        question: 'Ném trúng 3 lần, bảng điểm khởi tạo từ 3 sẽ hiện mấy điểm?',
        choices: ['9 điểm', '12 điểm (dư 3 điểm ban đầu!)', '6 điểm'],
        correctChoice: 1,
        explain: 'Chưa ném đã có 3 điểm, cộng thêm 3 × 3 = 9 nên thành 12 điểm.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'điểm', expr: 3, note: 'Điểm ban đầu' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [{ id: 'b4', type: 'change', var: 'điểm', delta: 3, note: 'Cộng 3 điểm' }]
        },
        { id: 'b5', type: 'say', var: 'điểm' }
      ],
      palette: [
        { label: 'Đặt điểm thành 3', block: { type: 'set', var: 'điểm', expr: 3 }, tag: 'Khối ban đầu' },
        { label: 'Đặt điểm thành 0', block: { type: 'set', var: 'điểm', expr: 0 }, tag: 'Linh kiện' },
        { label: 'Đặt điểm thành 1', block: { type: 'set', var: 'điểm', expr: 1 }, tag: 'Linh kiện' }
      ],
      guidedValues: [3, 0, 1], guidedField: 'expr',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (n = 0) — chưa ném lần nào mà đã có 3 điểm!',
        'Tầng 2 (Khoanh vùng): Điểm bắt đầu phải đặt về 0 trước vòng lặp.',
        'Tầng 3 (Cách sửa): Chọn khối #2 và thay bằng "Đặt điểm thành 0".'
      ],
      reasons: [
        { text: 'Bảng điểm khi chưa chơi phải khởi tạo bằng 0; đặt bằng 3 làm tổng luôn dư 3.', correct: true },
        { text: 'Mỗi lượt chỉ nên cộng 1 điểm.', correct: false },
        { text: 'Cần đặt điểm ban đầu thành 1.', correct: false }
      ],
      why: 'Tổng điểm bằng 3 × n đòi hỏi giá trị khởi tạo bằng 0.'
    },

    {
      id: 'SC45', kind: 'Scratch', level: 'Trung bình', vizType: 'robot_ray',
      title: 'Robot qua cầu nhảy thiếu bước',
      goal: 'Lặp n lượt: tiến 5 ô rồi lùi 2 ô (mỗi lượt ròng 3 ô → 3 × n)',
      desc: 'Robot vượt cầu bậc thang: mỗi lượt nhảy tiến 5 ô rồi lùi nhẹ 2 ô giữ thăng bằng.',
      tests: [[3, 9, 'Ca lộ lỗi'], [1, 3, '1 lượt'], [0, 0, 'Ca biên (0)'], [4, 12, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 4, 'Nhập số lượt n (0–4)'),
      oracle: (n) => n * 3,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Kiểm tra bước nhảy tiến đầu tiên trong vòng lặp: bao nhiêu trừ 2 bằng 3?',
      prediction: {
        testIndex: 0,
        question: 'Với n = 3 lượt, bước tiến đang là +4 (rồi lùi −2) sẽ đưa robot tới ô nào?',
        choices: ['Ô 9 (mỗi lượt +3)', 'Ô 6 (mỗi lượt chỉ +2 — thiếu bước!)', 'Ô 12'],
        correctChoice: 1,
        explain: 'Tiến 4 rồi lùi 2 chỉ còn +2 mỗi lượt, nên 3 lượt tới ô 6 thay vì ô 9.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'x', expr: 0, note: 'Robot ở gốc 0' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [
            { id: 'b4', type: 'change', var: 'x', delta: 4, note: 'Nhảy tiến sang phải' },
            { id: 'b5', type: 'change', var: 'x', delta: -2, note: 'Lùi 2 ô giữ thăng bằng' }
          ]
        },
        { id: 'b6', type: 'say', var: 'x' }
      ],
      palette: [
        { label: 'Thay đổi x một lượng 4', block: { type: 'change', var: 'x', delta: 4 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi x một lượng 5', block: { type: 'change', var: 'x', delta: 5 }, tag: 'Linh kiện' },
        { label: 'Thay đổi x một lượng 6', block: { type: 'change', var: 'x', delta: 6 }, tag: 'Linh kiện' }
      ],
      guidedValues: [4, 5, 6], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (n = 1) — sau 1 lượt robot chỉ ở ô 2 thay vì ô 3.',
        'Tầng 2 (Khoanh vùng): Lùi 2 ô đã đúng đề; bước nhảy tiến phải là +5 (5 − 2 = 3).',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Thay đổi x một lượng 5".'
      ],
      reasons: [
        { text: 'Bước nhảy tiến phải là +5 để sau khi lùi −2, mỗi lượt tiến ròng đúng 3 ô.', correct: true },
        { text: 'Bước nhảy tiến phải là +6.', correct: false },
        { text: 'Cần đặt x ban đầu bằng 3.', correct: false }
      ],
      why: '+5 + (−2) = +3 mỗi lượt, nên sau n lượt robot dừng đúng ô 3n.'
    },

    {
      id: 'SC46', kind: 'Scratch', level: 'Trung bình', vizType: 'lamp',
      vizConfig: { varName: 'người', lampVar: 'đèn', threshold: 1, max: 10, label: 'Số người trong phòng', onText: 'Đèn BẬT (1) — Có người', offText: 'Đèn TẮT (0) — Phòng trống' },
      title: 'Đèn tiết kiệm tắt khi có 1 người',
      goal: 'Có từ 1 người trở lên (người ≥ 1): bật đèn (1), trống (0): tắt (0)',
      desc: 'Cảm biến lớp học tự bật đèn (1) ngay khi có ít nhất 1 người vào phòng, tắt (0) khi 0 người.',
      tests: [[1, 1, 'Ca biên (1 người)'], [0, 0, 'Phòng trống'], [5, 1, 'Nhiều người'], [2, 1, '2 người']],
      inputSpec: parseSingleInt(0, 40, 'Nhập số người n (0–40)'),
      oracle: (n) => (n >= 1 ? 1 : 0),
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Kiểm tra điều kiện khi phòng có đúng 1 người.',
      prediction: {
        testIndex: 0,
        question: 'Khi có đúng 1 người vào phòng, điều kiện `người > 1` bật đèn số mấy?',
        choices: ['1 (bật đèn)', '0 (tắt tối om — bỏ sót 1 người!)', '2'],
        correctChoice: 1,
        explain: '1 > 1 là Sai nên một mình bạn vào phòng sẽ bị tắt đèn!'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'người', expr: { input: 'n' }, note: 'Đếm người trong phòng' },
        {
          id: 'b3', type: 'if_else', left: { var: 'người' }, op: '>', right: 1,
          body: [{ id: 'b4', type: 'set', var: 'đèn', expr: 1, note: 'Bật đèn (1)' }],
          elseBody: [{ id: 'b5', type: 'set', var: 'đèn', expr: 0, note: 'Tắt đèn (0)' }]
        },
        { id: 'b6', type: 'say', var: 'đèn' }
      ],
      palette: [
        { label: 'Nếu người > 1', block: { type: 'if_else', left: { var: 'người' }, op: '>', right: 1 }, tag: 'Khối ban đầu' },
        { label: 'Nếu người ≥ 1', block: { type: 'if_else', left: { var: 'người' }, op: '≥', right: 1 }, tag: 'Linh kiện' },
        { label: 'Nếu người = 1', block: { type: 'if_else', left: { var: 'người' }, op: '=', right: 1 }, tag: 'Linh kiện' }
      ],
      guidedValues: ['>', '≥', '='], guidedField: 'op',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (1 người) — đèn báo tắt (0)!',
        'Tầng 2 (Khoanh vùng): Nếu dùng "=" thì 5 người lại bị tắt đèn; cần "≥ 1" để nhận 1 và nhiều hơn.',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Nếu người ≥ 1".'
      ],
      reasons: [
        { text: 'Điều kiện `người ≥ 1` bật đèn cho cả 1 người lẫn nhiều người, và tắt khi 0 người.', correct: true },
        { text: 'Dùng `người = 1` là đủ.', correct: false },
        { text: 'Cần đặt đèn luôn bằng 1.', correct: false }
      ],
      why: 'Phép ≥ 1 tách chính xác giữa phòng có người (≥ 1) và phòng trống (0).'
    },

    {
      id: 'SC47', kind: 'Scratch', level: 'Trung bình', vizType: 'candies',
      vizConfig: { varName: 'sách', iterVar: 'kệ', perItem: 6, itemLabel: 'kệ sách (6 quyển/kệ)', unit: 'quyển sách' },
      title: 'Kho sách thư viện bị ghi đè',
      goal: 'Đếm tổng sách trên n kệ, mỗi kệ 6 quyển (6 × n)',
      desc: 'Thư viện xếp n kệ sách thiếu nhi, mỗi kệ đúng 6 quyển. Hãy sửa lỗi không cộng dồn.',
      tests: [[3, 18, 'Ca lộ lỗi'], [1, 6, 'Ca trùng hợp (1)'], [0, 0, 'Ca biên (0)'], [5, 30, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 10, 'Nhập số kệ sách n (0–10)'),
      oracle: (n) => n * 6,
      suspectBlockId: 'b4', suspectLine: 3,
      lineNote: 'Phân biệt khối Đặt (xóa số cũ) và khối Thay đổi (cộng thêm 6).',
      prediction: {
        testIndex: 0,
        question: 'Với 3 kệ (mỗi kệ 6 quyển), khối "Đặt sách thành 6" đếm ra mấy quyển?',
        choices: ['18 quyển', '6 quyển (chỉ giữ kệ cuối!)', '12 quyển'],
        correctChoice: 1,
        explain: 'Mỗi kệ đều đặt lại sách = 6 nên tổng bị kẹt ở 6 thay vì 18.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'sách', expr: 0, note: 'Ban đầu 0 quyển' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'kệ',
          body: [{ id: 'b4', type: 'set', var: 'sách', expr: 6, note: 'Cập nhật tổng sách' }]
        },
        { id: 'b5', type: 'say', var: 'sách' }
      ],
      palette: [
        { label: 'Đặt sách thành 6', block: { type: 'set', var: 'sách', expr: 6 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi sách một lượng 6', block: { type: 'change', var: 'sách', delta: 6 }, tag: 'Linh kiện' },
        { label: 'Thay đổi sách một lượng 3', block: { type: 'change', var: 'sách', delta: 3 }, tag: 'Linh kiện' }
      ],
      guidedBlocks: [
        { type: 'set', var: 'sách', expr: 6 },
        { type: 'change', var: 'sách', delta: 6 },
        { type: 'change', var: 'sách', delta: 3 }
      ],
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 (3 kệ) từng bước — sau kệ 2 sách vẫn là 6 thay vì 12.',
        'Tầng 2 (Khoanh vùng): Khối "Đặt" ghi đè tổng cũ thay vì cộng thêm 6.',
        'Tầng 3 (Cách sửa): Chọn khối #4 và thay bằng "Thay đổi sách một lượng 6".'
      ],
      reasons: [
        { text: 'Khối "Thay đổi sách một lượng 6" cộng dồn qua n kệ; khối "Đặt" xóa số đã đếm.', correct: true },
        { text: 'Chỉ cần cộng 3 quyển mỗi kệ.', correct: false },
        { text: 'Cần khởi tạo sách bằng 6.', correct: false }
      ],
      why: 'Tổng sách trên nhiều kệ là phép cộng dồn (+6) qua từng lượt lặp.'
    },

    {
      id: 'SC48', kind: 'Scratch', level: 'Trung bình', vizType: 'robot_compass',
      title: 'Robot từ hướng nam rẽ nhầm',
      goal: 'Đang hướng xuống (180°), xoay sang phải (90°) rồi đi n ô trục x dương',
      desc: 'Robot ở gốc (0, 0), ban đầu hướng xuống dưới (180°). Quay −90° để hướng sang phải (90°) rồi đi n ô.',
      tests: [[3, 3, 'Ca lộ lỗi'], [1, 1, '1 ô'], [4, 4, 'Ca mở rộng'], [0, 0, 'Ca biên (0)']],
      inputSpec: parseSingleInt(0, 5, 'Nhập số bước n (0–5)'),
      oracle: (n) => n,
      suspectBlockId: 'b3', suspectLine: 2,
      lineNote: 'Đang ở 180°: cộng +90° thành 270° (sang trái −x); trừ −90° mới thành 90° (sang phải +x).',
      prediction: {
        testIndex: 0,
        question: 'Đang hướng 180°, quay thêm +90° rồi đi 3 ô sẽ đưa robot tới x nào?',
        choices: ['x = +3 (sang phải)', 'x = -3 (đi nhầm sang trái!)', 'x = 0'],
        correctChoice: 1,
        explain: '180° + 90° = 270° (hướng sang trái) nên đi 3 ô tới x = −3 thay vì +3.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set_pose', x: 0, y: 0, dir: 180, note: 'Ở gốc (0, 0), hướng 180° (xuống)' },
        { id: 'b3', type: 'turn', angle: 90 },
        { id: 'b4', type: 'move', steps: { input: 'n' } },
        { id: 'b5', type: 'say', var: 'x' }
      ],
      palette: [
        { label: 'Quay 90 độ', block: { type: 'turn', angle: 90 }, tag: 'Khối ban đầu' },
        { label: 'Quay -90 độ', block: { type: 'turn', angle: -90 }, tag: 'Linh kiện' },
        { label: 'Quay 180 độ', block: { type: 'turn', angle: 180 }, tag: 'Linh kiện' }
      ],
      guidedValues: [90, -90, 180], guidedField: 'angle',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 1 và xem góc xoay trên la bàn thành 270° (hướng trái).',
        'Tầng 2 (Khoanh vùng): 180° − 90° = 90° mới là hướng sang phải (+x).',
        'Tầng 3 (Cách sửa): Chọn khối #3 và thay bằng "Quay -90 độ".'
      ],
      reasons: [
        { text: 'Từ 180° quay −90° cho góc 90° (sang phải +x); quay +90° thành 270° đi sang trái.', correct: true },
        { text: 'Quay 180° sẽ đưa robot đi sang phải.', correct: false },
        { text: 'Cần nói tọa độ y thay vì x.', correct: false }
      ],
      why: 'Tính góc tương đối: 180° + (−90°) = 90° giúp robot tiến đúng chiều x dương.'
    },

    {
      id: 'SC49', kind: 'Scratch', level: 'Nâng cao', vizType: 'stars',
      vizConfig: { varName: 'tổng', unit: 'tổng chẵn' },
      title: 'Tổng n số chẵn đầu tiên sai bước',
      goal: 'Tính tổng n số chẵn đầu: 2 + 4 + … + 2n',
      desc: 'Biến k lần lượt nhận các số chẵn 2, 4, 6… và cộng dồn vào tổng. Hãy sửa bước tăng của k.',
      tests: [[3, 12, 'Ca lộ lỗi (2+4+6)'], [1, 2, '1 số chẵn'], [0, 0, 'Ca biên (0)'], [4, 20, '2+4+6+8']],
      inputSpec: parseSingleInt(0, 8, 'Nhập số lượng số chẵn n (0–8)'),
      oracle: (n) => n * (n + 1),
      suspectBlockId: 'b5', suspectLine: 4,
      lineNote: 'Biến k phải nhảy cách 2 đơn vị (2, 4, 6…) chứ không phải tăng 1 (1, 2, 3…).',
      prediction: {
        testIndex: 0,
        question: 'Với n = 3, biến k chỉ tăng +1 (1, 2, 3) sẽ cho tổng bằng mấy?',
        choices: ['12 (2 + 4 + 6)', '6 (1 + 2 + 3 — thiếu một nửa!)', '9'],
        correctChoice: 1,
        explain: 'Tăng k thêm 1 tạo dãy 1 + 2 + 3 = 6 thay vì dãy số chẵn 2 + 4 + 6 = 12.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'tổng', expr: 0, note: 'Tổng ban đầu = 0' },
        { id: 'b3', type: 'set', var: 'k', expr: 0, note: 'Số chẵn hiện tại k = 0' },
        {
          id: 'b4', type: 'repeat', times: { input: 'n' }, counterVar: 'lượt',
          body: [
            { id: 'b5', type: 'change', var: 'k', delta: 1, note: 'Tăng k tới số tiếp' },
            { id: 'b6', type: 'change', var: 'tổng', delta: { var: 'k' }, note: 'Cộng k vào tổng' }
          ]
        },
        { id: 'b7', type: 'say', var: 'tổng' }
      ],
      palette: [
        { label: 'Thay đổi k một lượng 1', block: { type: 'change', var: 'k', delta: 1 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi k một lượng 2', block: { type: 'change', var: 'k', delta: 2 }, tag: 'Linh kiện' },
        { label: 'Thay đổi k một lượng 3', block: { type: 'change', var: 'k', delta: 3 }, tag: 'Linh kiện' }
      ],
      guidedValues: [1, 2, 3], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy từng bước Ca 1 (n = 3) và xem giá trị k qua các lượt là 1, 2, 3.',
        'Tầng 2 (Khoanh vùng): Hai số chẵn liên tiếp hơn kém nhau 2 đơn vị.',
        'Tầng 3 (Cách sửa): Chọn khối #5 và thay bằng "Thay đổi k một lượng 2".'
      ],
      reasons: [
        { text: 'Tăng `k` thêm 2 mỗi lượt tạo dãy số chẵn 2, 4, 6… rồi cộng dồn vào `tổng`.', correct: true },
        { text: 'Phải tăng `k` thêm 3 mỗi lượt.', correct: false },
        { text: 'Cần đặt `tổng` ban đầu bằng 2.', correct: false }
      ],
      why: 'Khi k bắt đầu từ 0 và mỗi lượt tăng 2, ta cộng chính xác 2 + 4 + … + 2n = n(n + 1).'
    },

    {
      id: 'SC50', kind: 'Scratch', level: 'Nâng cao', vizType: 'grid',
      vizConfig: { targetCols: 3, countVar: 'gạch', unit: 'viên gạch' },
      title: 'Tường gạch 2 lớp cộng thiếu',
      goal: 'Đếm gạch cho tường n tầng, mỗi tầng 3 ô, mỗi ô dày 2 viên (6 × n)',
      desc: 'Mỗi tầng tường gồm 3 ô, nhưng tường xây 2 lớp nên mỗi ô cần 2 viên gạch. Hãy sửa số gạch mỗi ô.',
      tests: [[2, 12, 'Ca lộ lỗi'], [1, 6, '1 tầng'], [0, 0, 'Ca biên (0)'], [3, 18, 'Ca mở rộng']],
      inputSpec: parseSingleInt(0, 5, 'Nhập số tầng n (0–5)'),
      oracle: (n) => n * 6,
      suspectBlockId: 'b5', suspectLine: 4,
      lineNote: 'Vòng lặp n tầng × 3 ô đã đúng; kiểm tra số viên gạch gắn cho MỖI ô bên trong cùng!',
      prediction: {
        testIndex: 0,
        question: 'Tường 2 tầng (mỗi tầng 3 ô × 2 viên), khối đang cộng 1 viên/ô sẽ ra bao nhiêu?',
        choices: ['12 viên', '6 viên (mới xây được 1 lớp!)', '3 viên'],
        correctChoice: 1,
        explain: '2 tầng × 3 ô × 1 viên = 6 viên, mới bằng một nửa số gạch của tường 2 lớp.'
      },
      starterBlocks: [
        { id: 'b1', type: 'hat', label: 'Khi bấm cờ xanh' },
        { id: 'b2', type: 'set', var: 'gạch', expr: 0, note: 'Tổng gạch = 0' },
        {
          id: 'b3', type: 'repeat', times: { input: 'n' }, counterVar: 'hàng',
          body: [{
            id: 'b4', type: 'repeat', times: 3, counterVar: 'cột',
            body: [{ id: 'b5', type: 'change', var: 'gạch', delta: 1, note: 'Gắn gạch vào ô' }]
          }]
        },
        { id: 'b6', type: 'say', var: 'gạch' }
      ],
      palette: [
        { label: 'Thay đổi gạch một lượng 1', block: { type: 'change', var: 'gạch', delta: 1 }, tag: 'Khối ban đầu' },
        { label: 'Thay đổi gạch một lượng 2', block: { type: 'change', var: 'gạch', delta: 2 }, tag: 'Linh kiện' },
        { label: 'Thay đổi gạch một lượng 3', block: { type: 'change', var: 'gạch', delta: 3 }, tag: 'Linh kiện' }
      ],
      guidedValues: [1, 2, 3], guidedField: 'delta',
      hints: [
        'Tầng 1 (Quan sát): Chạy Ca 2 (1 tầng, 3 ô) — mỗi ô cần 2 viên nên phải là 6 viên, nhưng máy đếm 3.',
        'Tầng 2 (Khoanh vùng): Khối bên trong cùng đang cộng 1 thay vì 2 viên gạch mỗi ô.',
        'Tầng 3 (Cách sửa): Chọn khối #5 và thay bằng "Thay đổi gạch một lượng 2".'
      ],
      reasons: [
        { text: 'Mỗi ô của tường 2 lớp cần 2 viên gạch nên khối trong cùng phải cộng 2 (n × 3 × 2 = 6n).', correct: true },
        { text: 'Phải tăng lên 3 viên mỗi ô.', correct: false },
        { text: 'Cần xóa vòng lặp ngoài.', correct: false }
      ],
      why: 'Vòng lặp lồng nhau chạy n × 3 lần; mỗi lần cộng 2 viên cho tổng đúng 6n viên.'
    }
  ];

  global.ThtLab = global.ThtLab || {};
  if (Array.isArray(global.ThtLab.Cases)) {
    global.ThtLab.Cases.push(...SCRATCH_EXTRA);
  }
  global.ThtLab.ScratchExtraCases = SCRATCH_EXTRA;
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = SCRATCH_EXTRA;
  }
})(typeof window !== 'undefined' ? window : globalThis);
