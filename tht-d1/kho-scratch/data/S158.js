makeLesson('S158', {
  scripts: [
    [0, ['flag'], ['clear'], ['go', 0, 0], ['dir', 90], ['say', 'Bấm Ong'], ['wear', 'Một'], ['width', 5]],
    [
      0,
      ['click'],
      ['down'],
      [
        'repeat',
        6,
        [
          [
            'repeat',
            3,
            [
              ['move', 80],
              ['turn', 120],
            ],
          ],
          ['turn', 60],
        ],
      ],
      ['up'],
      ['wear', 'Hai'],
      ['say', 'Đã vẽ xong!'],
      ['send', 'Đích'],
    ],
    [2, ['click'], ['tell', 'Vẽ ba cạnh khép một cánh. Xoay 60 độ quanh nhụy trước cánh sau.', 3]],
    [1, ['click'], ['tell', 'Bấm Ong', 1.3]],
    [
      1,
      ['receive', 'Đích'],
      ['effect', 'COLOR', 45],
      [
        'repeat',
        2,
        [
          ['grow', 6],
          ['wait', 0.15],
          ['grow', -6],
          ['wait', 0.15],
        ],
      ],
    ],
  ],
  vars: [],
  lists: {},
  pen: true,
  music: false,
  bugs: [
    { path: [1, 3], kind: 'out' },
    { path: [1, 5], kind: 'omit' },
  ],
  count: 2,
  tests: { lines: '18', dir: '90', wear: '2' },
  hint: 'Hoa tám cánh:Chia đều 360 độ.',
  positions: [
    [0, -10],
    [-167, -117],
    [0, -127],
  ],
  sizes: [27, 25, 20],
  layers: [3, 1, 2],
  round: {
    mode: 'click',
    target: 0,
    guide: 'Vẽ ba cạnh khép một cánh. Xoay 60 độ quanh nhụy trước cánh sau.',
    call: 'Xếp sáu tam giác',
    alt: 4,
  },
});
