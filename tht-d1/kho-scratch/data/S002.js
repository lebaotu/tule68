sample('S002', {
  positions: [
    [-176, -98],
    [0, -63],
    [158, 64],
  ],
  sizes: [30, 100, 100],
  layers: [3, 1, 2],
  bell: true,
  notes: ['Giúp bạn lên đến lá cờ. Nhớ báo cho cả lớp khi đã tới.'],
  scripts: [
    [0, ['flag'], ['go', -176, -98], ['wear', 'Một'], ['tell', 'Bấm vào mình để leo nhé!', 1]],
    [
      0,
      ['click'],
      ['wear', 'Hai'],
      [
        'repeat',
        4,
        [
          ['glide', 0.45, ['+', ['pos'], 69], ['+', ['height'], 39]],
          ['play', 'Chuông'],
        ],
      ],
      ['wear', 'Một'],
      ['say', 'Mình lên tới cờ rồi!'],
    ],
  ],
  guide: [
    [0, 'Cho bạn đứng trước bậc thấp nhất và mời cả lớp cùng leo.', 'Hai chân ở dưới chân thang.'],
    [1, 'Khi được bấm, đổi sang dáng bước đi.', 'Bạn nhỏ nhấc chân.', 2],
    [
      1,
      'Mỗi bậc đi sang phải 69 và lên 39. Đặt tiếng chuông trong vòng lặp.',
      'Em nghe bốn tiếng, mỗi tiếng sau một lần lướt.',
      3,
    ],
    [1, 'Ra ngoài vòng lặp, cho bạn vẫy tay chào ở đỉnh.', 'Bạn đứng bên cờ khi nói lời vui.'],
  ],
  score: [
    'Bạn mời em leo từ chân thang',
    'Mỗi lần lướt lên đúng một bậc',
    'Có bốn tiếng chuông, mỗi bậc một tiếng',
    'Bạn vẫy tay và nói khi đến cờ',
  ],
  extra: [
    ['Xuống thang thật chậm', 'Lặp lại đường đi với hai số âm và thời gian dài hơn.'],
    ['Chuông ở bậc chẵn', 'Đếm số bậc và chỉ phát tiếng khi chia hết cho 2.'],
  ],
  bugs: [
    {
      path: [1, 3],
      kind: 'replace',
      wrong: [
        'repeat',
        3,
        [
          ['glide', 0.45, ['+', ['pos'], 69], ['+', ['height'], 39]],
          ['play', 'Chuông'],
        ],
      ],
      fix: 'Bạn đứng ở bậc ba. Đổi số lần lặp từ 3 thành 4.',
    },
  ],
});
