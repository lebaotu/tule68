lessons.S301 = {
  vars: ['Điểm', 'Vị trí giỏ'],
  positions: [
    [0, -120],
    [0, 140],
  ],
  scripts: [
    [
      0,
      ['flag'],
      [
        'loop',
        [
          ['go', ['mx'], -120],
          ['set', 'Vị trí giỏ', ['pos']],
        ],
      ],
    ],
    [
      1,
      ['flag'],
      ['show'],
      ['set', 'Điểm', 0],
      [
        'repeat',
        3,
        [
          ['go', ['random', -170, 170], 140],
          [
            'repeat',
            26,
            [
              ['dy', -10],
              ['wait', 0.05],
            ],
          ],
          [
            'if',
            ['<', ['math', 'abs', ['-', ['pos'], ['var', 'Vị trí giỏ']]], 40],
            [['add', 'Điểm', fault(1, 2)]],
          ],
        ],
      ],
      ['hide'],
      ['send', 'Kết quả'],
    ],
    [0, ['receive', 'Kết quả'], ['say', ['join', 'Bạn hứng được ', ['join', ['var', 'Điểm'], ' sao!']]]],
  ],
  steps: [
    [
      0,
      0,
      2,
      'Cho Giỏ theo chuột ở độ cao cố định. Lưu x vào biến dùng chung để Sao biết vị trí giỏ.',
      'Di chuột ngang, giỏ di chuyển nhưng y luôn bằng −120.',
    ],
    [
      1,
      0,
      3,
      'Chọn Sao, hiện nhân vật và đưa điểm về 0 để bắt đầu lượt mới.',
      'Bấm cờ xanh, sao hiện và điểm bằng 0.',
    ],
    [
      1,
      3,
      4,
      'Thả ba lần từ x ngẫu nhiên. Sau 26 bước rơi, lấy giá trị tuyệt đối của hiệu hai tọa độ x để đo khoảng cách ngang.',
      'Hứng đúng tâm được một điểm, cách từ 40 bước trở lên không có điểm.',
    ],
    [
      1,
      4,
      6,
      'Ẩn Sao và phát tin sau lần rơi cuối để kết thúc lượt.',
      'Sau ba lần rơi không còn sao trên sân.',
    ],
    [
      2,
      0,
      2,
      'Chọn Giỏ và ghép số điểm vào lời báo khi nhận tin để tổng kết.',
      'Hứng cả ba lần thì Giỏ báo được 3 sao.',
    ],
  ],
  fix: 'Trong nhánh nếu của Sao, mỗi lần hứng đang cộng 2 điểm dù chỉ có một sao. Sửa lượng tăng Điểm từ 2 thành 1.',
  extra: [
    ['Cho sao rơi nhanh hơn.', 'Giảm thời gian đợi giữa hai bước rơi.'],
    ['Tăng độ khó sau mỗi lần hứng.', 'Dùng biến Điểm để giảm thời gian đợi nhưng giữ giá trị dương.'],
  ],
  score: [
    'Giỏ theo chuột ở y = −120',
    'Ba sao lần lượt rơi từ trên xuống',
    'Hứng được cộng 1, bỏ lỡ không cộng',
    'Giỏ báo đúng tổng số khi hết lượt',
  ],
};

lessons.S301.count = 2;
lessons.S301.bugs = [{ kind: 'omit', path: [1, 5] }];
lessons.S301.fix += ' Sao vẫn hiện sau lượt cuối. Thêm ẩn trước khi phát tin Kết quả.';
