lessons.S351 = {
  vars: ['Tầng', 'Điểm', 'Còn lại'],
  scripts: [
    [
      0,
      ['flag'],
      ['hide'],
      ['set', 'Điểm', 0],
      ['set', 'Tầng', 1],
      ['set', 'Còn lại', 20],
      ['reset'],
      [
        'until',
        ['hoặc', ['=', ['var', 'Điểm'], 6], ['<', ['var', 'Còn lại'], 1]],
        [
          ['go', -130, ['-', ['×', 140, ['var', 'Tầng']], 210]],
          [
            'repeat',
            3,
            [
              ['clone', '_myself_'],
              ['dx', 130],
            ],
          ],
          [
            'until',
            ['hoặc', ['=', ['var', 'Điểm'], ['×', 3, ['var', 'Tầng']]], ['<', ['var', 'Còn lại'], 1]],
            [['wait', 0.05]],
          ],
          ['if', ['=', ['var', 'Điểm'], 3], [['set', 'Tầng', 2]]],
        ],
      ],
      ['go', 0, 0],
      ['show'],
      ['either', ['=', ['var', 'Điểm'], 6], [['say', 'Đủ sáu viên!']], [['say', 'Hết giờ!']]],
    ],
    [
      0,
      ['start'],
      ['show'],
      [
        'until',
        [
          'hoặc',
          ['<', ['var', 'Còn lại'], 1],
          [
            '<',
            ['+', ['math', 'abs', ['-', ['pos'], ['mx']]], ['math', 'abs', ['-', ['height'], ['my']]]],
            40,
          ],
        ],
        [['wait', 0.03]],
      ],
      ['if', ['>', ['var', 'Còn lại'], 0], [['add', 'Điểm', fault(1, 0)]]],
      ['remove'],
    ],
    [
      0,
      ['flag'],
      ['wait', 0.05],
      [
        'until',
        ['hoặc', ['=', ['var', 'Điểm'], 6], ['<', ['var', 'Còn lại'], 1]],
        [
          ['set', 'Còn lại', ['-', 20, ['math', 'floor', ['timer']]]],
          ['wait', 0.05],
        ],
      ],
    ],
  ],
  steps: [
    [
      0,
      0,
      6,
      'Ẩn Ngọc gốc để dùng làm khuôn. Đặt tầng, điểm và thời gian trước khi tạo bản sao.',
      'Cờ xanh đưa Điểm về 0, Tầng về 1 và Còn lại về 20.',
    ],
    [
      0,
      6,
      7,
      'Lặp hai tầng, mỗi tầng tạo ba bản sao cách nhau 130 bước. Chờ đủ điểm hoặc hết giờ để rời tầng.',
      'Tầng đầu có ba viên ở y = −70. Tầng sau ở y = 70.',
    ],
    [
      1,
      0,
      5,
      'Tạo chồng lệnh riêng cho bản sao. Cộng hai khoảng cách ngang và dọc để nhận biết chuột ở gần. Chỉ ghi điểm khi còn giờ rồi xóa bản sao.',
      'Rê chuột qua một viên, viên đó biến mất và điểm tăng đúng 1.',
    ],
    [
      2,
      0,
      3,
      'Thêm một chồng cờ xanh để cập nhật số giây còn lại song song. Làm tròn xuống số giây đã qua.',
      'Đợi ba giây, ô Còn lại hiện khoảng 17.',
    ],
    [
      0,
      7,
      10,
      'Trở về chồng đầu. Hiện Ngọc gốc ở giữa để báo kết quả dựa trên tổng điểm.',
      'Thu đủ sáu viên thấy lời khen. Chơi lại và chờ 20 giây để thấy lời báo hết giờ.',
    ],
  ],
  fix: 'Trong chồng lệnh của bản sao Ngọc, tăng Điểm một lượng 0 khiến tầng đầu không thể hoàn thành. Thay 0 bằng 1 ở lệnh thay đổi Điểm.',
  extra: [
    ['Rút thời gian còn 15 giây.', 'Đổi cả số ban đầu và số dùng để trừ thời gian đã qua.'],
    ['Thêm tầng thứ ba.', 'Dùng ba độ cao −100, 0, 100 và cập nhật mốc điểm cuối thành 9.'],
  ],
  score: [
    'Ba viên xuất hiện ở tầng 1',
    'Thu một viên được một điểm và viên đó biến mất',
    'Đủ 3 điểm sang tầng 2, đủ 6 điểm báo thắng',
    'Hết 20 giây khi chưa đủ điểm thì báo hết giờ',
  ],
};

lessons.S351.count = 2;
lessons.S351.bugs = [{ kind: 'omit', path: [0, 10] }];
lessons.S351.fix +=
  ' Thiếu thông báo kết quả. Sau khi hiện Ngọc, thêm khối nếu Điểm bằng 6 thì nói Đủ sáu viên, nếu không nói Hết giờ.';
