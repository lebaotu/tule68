lessons.S451 = {
  vars: ['Thứ tự', 'Số kiện nặng'],
  lists: { 'Khối lượng': [2, 5, 8, 3, 6] },
  positions: [
    [-100, 0],
    [100, 0],
  ],
  scripts: [
    [0, ['flag'], ['set', 'Thứ tự', 1], ['set', 'Số kiện nặng', 0]],
    [
      0,
      ['key', 'space'],
      ['set', 'Thứ tự', 1],
      ['set', 'Số kiện nặng', 0],
      [
        'repeat',
        ['length', 'Khối lượng'],
        [
          ['call', 'Kiểm tra kiện'],
          ['add', 'Thứ tự', 1],
        ],
      ],
      ['say', 'Đã kiểm tra xong!'],
    ],
    [
      0,
      ['define', 'Kiểm tra kiện'],
      ['say', ['join', ['item', ['var', 'Thứ tự'], 'Khối lượng'], ' kg']],
      ['if', ['>', ['item', ['var', 'Thứ tự'], 'Khối lượng'], fault(4, 5)], [['send', 'Kiện nặng']]],
      ['wait', 0.4],
    ],
    [
      1,
      ['receive', 'Kiện nặng'],
      ['add', 'Số kiện nặng', 1],
      ['say', ['join', 'Đã nhận: ', ['var', 'Số kiện nặng']]],
    ],
    [1, ['flag'], ['say', 'Sẵn sàng!']],
  ],
  steps: [
    [
      0,
      0,
      3,
      'Tạo danh sách Khối lượng dùng chung, nhập 2, 5, 8, 3, 6 theo thứ tự. Tạo hai biến và đặt chỉ số đầu bằng 1 vì Scratch đếm từ 1.',
      'Bấm cờ xanh, Thứ tự bằng 1 và Số kiện nặng bằng 0.',
    ],
    [
      2,
      0,
      4,
      'Ở Máy đọc, tạo khối Kiểm tra kiện không có đầu vào. Đọc khối lượng nguyên, phát tin nếu lớn hơn 4 rồi nghỉ để thấy từng số.',
      'Nháy vào khối vừa tạo khi Thứ tự bằng 1, máy nói 2 kg.',
    ],
    [
      3,
      0,
      3,
      'Ở Rô-bốt, nhận tin rồi tăng bộ đếm dùng chung để mỗi kiện nặng chỉ được tính một lần.',
      'Thử phát tin Kiện nặng một lần, bộ đếm tăng 1.',
    ],
    [
      4,
      0,
      2,
      'Gắn lời chào của Rô-bốt với cờ xanh để xóa kết quả cũ trên màn hình.',
      'Bấm cờ xanh, rô-bốt báo sẵn sàng.',
    ],
    [
      1,
      0,
      5,
      'Trở lại Máy đọc. Đặt lại biến rồi lặp theo độ dài danh sách. Gọi khối trước khi tăng chỉ số để không bỏ kiện đầu.',
      'Nhấn phím cách, máy đọc đủ năm số và rô-bốt đếm được 3 kiện nặng.',
    ],
  ],
  fix: 'Trong định nghĩa Kiểm tra kiện của Máy đọc, so sánh lớn hơn 5 bỏ qua kiện đúng 5 kg. Vì số đo là số nguyên, sửa 5 thành 4 trong phép so sánh.',
  extra: [
    ['Kiểm tra thêm hai kiện.', 'Nối 4 và 9 vào cuối danh sách, dự đoán bộ đếm.'],
    [
      'Tính tổng khối lượng các kiện nặng.',
      'Khi nhận tin, cộng phần tử ở Thứ tự hiện tại vào biến tổng trước khi máy đọc tiếp.',
    ],
  ],
  score: [
    'Cờ xanh đưa bộ đếm về 0',
    'Máy đọc lần lượt 2, 5, 8, 3, 6 kg',
    'Rô-bốt chỉ đếm 5, 8 và 6 kg',
    'Kết thúc có 3 kiện nặng và chạy lại không cộng dồn',
  ],
};

lessons.S451.count = 2;
lessons.S451.bugs = [{ kind: 'omit', path: [1, 5] }];
lessons.S451.fix += ' Máy đọc không báo đã xong. Thêm câu nói Đã kiểm tra xong sau vòng lặp.';
