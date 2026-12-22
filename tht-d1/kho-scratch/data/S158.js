makeLesson('S158', {
  scripts: [
    [0, ['flag'], ['clear'], ['go', 0, 0], ['dir', 90]],
    [
      0,
      ['key', 'space'],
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
    [0, 0],
    [100, 60],
  ],
});
