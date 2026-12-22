lessons.S051 = {
  scripts: [
    [0, ['flag'], ['size', 50], ['say', 'Mình đang ngủ…']],
    [
      0,
      ['click'],
      ['say', 'Nắng lên rồi!'],
      [
        'repeat',
        10,
        [
          ['grow', fault(10, -2)],
          ['wait', 0.1],
        ],
      ],
      ['say', 'Mình đã lớn!'],
    ],
  ],
  steps: [
    [
      0,
      0,
      3,
      'Thu nhỏ mầm và thêm lời mở đầu để kể chuyện trước bình minh.',
      'Bấm cờ xanh, mầm có kích thước 50% và nói đang ngủ.',
    ],
    [
      1,
      0,
      2,
      'Gắn câu báo nắng với lần bấm vào mầm để người xem chọn lúc đánh thức mầm.',
      'Bấm vào nhân vật, câu nói đổi ngay.',
    ],
    [
      1,
      2,
      3,
      'Tăng dần kích thước trong vòng lặp. Khoảng đợi giúp mắt thấy từng lần lớn lên.',
      'Sau mười lần, kích thước đạt 150%.',
    ],
    [
      1,
      3,
      4,
      'Đặt câu kết ngoài vòng lặp để mầm chỉ nói khi lớn xong.',
      'Câu cuối giữ nguyên đến khi bấm cờ xanh.',
    ],
  ],
  fix: 'Trong vòng lặp của Mầm, lượng đổi −2 làm cây nhỏ đi. Đổi −2 thành 10 để tăng từ 50% lên 150% sau mười lần.',
  extra: [
    ['Cho cây lớn chậm gấp đôi.', 'Tăng thời gian đợi lên 0,2 giây.'],
    ['Giữ cây không vượt quá 150% khi nhấn nhiều lần.', 'Kiểm tra kích thước trước mỗi lần tăng.'],
  ],
  score: [
    'Mầm bắt đầu ở 50%',
    'Bấm vào nhân vật thấy câu báo nắng',
    'Mầm lớn dần đến 150% trong khoảng một giây',
    'Câu kết xuất hiện sau khi lớn xong',
  ],
};
