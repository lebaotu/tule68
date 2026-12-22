lessons.S401 = {
  vars: ['Giờ', 'Góc'],
  positions: [[-170, -30]],
  scripts: [
    [0, ['flag'], ['set', 'Giờ', 6], ['set', 'Góc', 0], ['go', -170, -30], ['tell', 'Bấm để đổi giờ!', 1]],
    [
      0,
      ['click'],
      [
        'if',
        ['<', ['var', 'Giờ'], 18],
        [
          ['add', 'Giờ', 1],
          ['add', 'Góc', fault(15, 10)],
          ['send', 'Đổi giờ'],
        ],
      ],
    ],
    [
      0,
      ['receive', 'Đổi giờ'],
      [
        'go',
        ['×', -170, ['math', 'cos', ['var', 'Góc']]],
        ['-', ['×', 150, ['math', 'sin', ['var', 'Góc']]], 30],
      ],
    ],
  ],
  steps: [
    [
      0,
      0,
      3,
      'Tạo Giờ và Góc. Chọn 6 giờ làm lúc bắt đầu để mô phỏng ban ngày dài 12 giờ.',
      'Bấm cờ xanh, Giờ bằng 6 và Góc bằng 0.',
    ],
    [0, 3, 5, 'Đặt Mặt Trời ở chân trời bên trái để biểu diễn bình minh.', 'Kiểm tra vị trí (−170, −30).'],
    [
      1,
      0,
      2,
      'Chia nửa vòng 180 độ thành 12 phần. Mỗi lần bấm Mặt Trời tăng 1 giờ và 15 độ rồi phát tin.',
      'Sau sáu lần nhấn, Giờ bằng 12 và Góc bằng 90.',
    ],
    [
      2,
      0,
      2,
      'Dùng cos để tính vị trí ngang, sin để tính độ cao. Trừ 30 để đường đi bắt đầu và kết thúc ở chân trời.',
      'Lúc 12 giờ Mặt Trời ở (0, 120), lúc 18 giờ ở (170, −30).',
    ],
  ],
  fix: 'Trong nhánh nếu của Mặt Trời, tăng Góc 10 độ chỉ đi được 120 độ sau 12 giờ. Thay 10 bằng 15 để đi hết 180 độ.',
  extra: [
    ['Thêm lời chào lúc trưa.', 'Kiểm tra Giờ bằng 12 sau khi di chuyển.'],
    ['Cho phép quay lại từng giờ.', 'Dùng phím trái, giảm hai biến khi Giờ lớn hơn 6 rồi phát lại tin.'],
  ],
  score: [
    'Bình minh ở bên trái lúc 6 giờ',
    'Mỗi lần nhấn tăng 1 giờ và 15 độ',
    'Đạt đỉnh (0, 120) lúc 12 giờ',
    'Dừng bên phải lúc 18 giờ dù nhấn tiếp',
  ],
};

lessons.S401.count = 2;
lessons.S401.bugs = [{ kind: 'omit', path: [0, 4] }];
lessons.S401.fix +=
  ' Mặt Trời không về chân trời khi chơi lại. Sau phần đặt Góc, thêm lệnh đi tới (−170, −30).';
