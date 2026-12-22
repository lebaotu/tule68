makeLesson('S155', {
  scripts: [
    [0, ['flag'], ['clear'], ['dir', 90], ['go', -80, -30], ['say', 'Bấm Giỏ sao'], ['width', 5]],
    [
      0,
      ['click'],
      ['down'],
      [
        'repeat',
        5,
        [
          ['move', 160],
          ['turn', 144],
        ],
      ],
      ['up'],
      ['say', 'Vẽ xong rồi!'],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['tell', 'Bấm Giỏ sao', 1.3]],
    [1, ['receive', 'Đích'], ['effect', 'COLOR', 45]],
  ],
  vars: [],
  lists: {},
  pen: true,
  music: false,
  bugs: [{ path: [1, 3], kind: 'out' }],
  count: 1,
  tests: { lines: '5', x: '-80', dir: '90' },
  hint: 'Xoay sao:Thử hướng đầu khác.',
  positions: [
    [0, -10],
    [-167, -117],
  ],
  sizes: [27, 25],
  layers: [2, 1],
  round: {
    mode: 'click',
    target: 0,
    guide: 'Đặt bút một lần, đi năm cạnh và quay 144 độ sau mỗi cạnh.',
    call: 'Khép ngôi sao',
    alt: 4,
  },
});
