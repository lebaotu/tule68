lessons.S151 = {
  pen: true,
  positions: [[-80, 80]],
  scripts: [
    [0, ['flag'], ['clear'], ['up'], ['go', -80, 80], ['dir', 90], ['tell', 'Bấm xe để vẽ!', 1]],
    [
      0,
      ['click'],
      ['width', 5],
      ['down'],
      [
        'repeat',
        4,
        [
          ['move', 160],
          ['turn', fault(90, 60)],
          ['wait', 0.2],
        ],
      ],
      ['up'],
    ],
  ],
  steps: [
    [
      0,
      0,
      6,
      'Thêm tiện ích Bút vẽ. Xóa nét cũ và nhấc bút trước khi đưa xe tới góc trái trên để tránh nét thừa.',
      'Bấm cờ xanh, sân sạch và xe hướng sang phải.',
    ],
    [
      1,
      0,
      3,
      'Chọn độ dày 5 rồi đặt bút khi bấm vào nhân vật để bắt đầu vẽ.',
      'Thử kéo xe sau khi đặt bút, xem có nét rồi bấm cờ xanh.',
    ],
    [
      1,
      3,
      4,
      'Nối vòng lặp bốn lần. Xe đi một cạnh rồi quay một góc vuông để tạo cạnh tiếp theo.',
      'Bốn cạnh dài 160 bước khép kín, xe trở về (−80, 80).',
    ],
    [1, 4, 5, 'Nhấc bút sau vòng lặp để giữ đường đua sạch.', 'Kéo xe sau khi vẽ xong, không có nét mới.'],
  ],
  fix: 'Trong vòng lặp của Xe, góc quay 60 độ chỉ đủ 240 độ sau bốn lần. Sửa 60 thành 90 để quay đủ một vòng.',
  extra: [
    ['Vẽ đường đua nhỏ hơn ở giữa.', 'Dùng cạnh 100 và bắt đầu tại (−50, 50).'],
    ['Chuyển thành hình lục giác đều.', 'Lặp sáu lần, quay 360 chia 6 độ và rút ngắn cạnh.'],
  ],
  score: [
    'Cờ xanh xóa hình cũ',
    'Có bốn cạnh bằng nhau dài 160 bước',
    'Bốn góc vuông và xe trở về điểm đầu',
    'Di chuyển xe sau khi vẽ không thêm nét',
  ],
};
