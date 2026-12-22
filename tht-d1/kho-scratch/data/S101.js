lessons.S101 = {
  vars: ['Nhịp'],
  bell: true,
  scripts: [
    [0, ['flag'], ['set', 'Nhịp', 0], ['dir', 90], ['tell', 'Bấm chuông để nghe!', 1]],
    [
      0,
      ['click'],
      ['set', 'Nhịp', 0],
      [
        'repeat',
        fault(2, 3),
        [
          ['turn', 15],
          ['add', 'Nhịp', 1],
          ['play', 'Chuông'],
          ['dir', 90],
          ['wait', 0.2],
        ],
      ],
      ['say', 'Hết một ô nhịp!'],
    ],
  ],
  steps: [
    [
      0,
      0,
      4,
      'Tạo biến Nhịp và đặt hướng ban đầu để chuông đứng thẳng.',
      'Bấm cờ xanh, Nhịp bằng 0 và hướng bằng 90.',
    ],
    [
      1,
      0,
      2,
      'Đưa bộ đếm về 0 khi bấm vào nhân vật để mỗi lượt có số riêng.',
      'Thử đổi Nhịp rồi bấm vào nhân vật để kiểm tra việc đặt lại.',
    ],
    [
      1,
      2,
      3,
      'Trong mỗi lượt, nghiêng chuông, đếm, phát âm đến hết rồi dựng thẳng. Khoảng nghỉ tách hai tiếng.',
      'Nghe hai tiếng cách nhau, Nhịp lần lượt là 1 và 2.',
    ],
    [1, 3, 4, 'Thêm lời báo ngoài vòng lặp để đánh dấu hết ô nhịp.', 'Chuông thẳng đứng khi hiện lời báo.'],
  ],
  fix: 'Ở chồng lệnh bấm vào nhân vật của Chuông, lặp 3 lần tạo dư một tiếng. Đổi số lần lặp từ 3 thành 2.',
  extra: [
    ['Tạo khoảng nghỉ dài hơn.', 'Đổi thời gian đợi thành nửa giây.'],
    ['Gõ một tiếng mạnh và một tiếng nhẹ.', 'Đặt âm lượng theo giá trị Nhịp trước khi phát.'],
  ],
  score: [
    'Nhịp bắt đầu ở 0',
    'Nghe đúng hai tiếng chuông',
    'Chuông nghiêng theo từng tiếng và Nhịp kết thúc ở 2',
    'Chuông thẳng lại và báo hết ô nhịp',
  ],
};
