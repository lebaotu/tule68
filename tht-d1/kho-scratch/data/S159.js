makeLesson('S159', {
  scripts: [
    [0, ['flag'], ['clear'], ['go', -150, 0], ['dir', 45]],
    [
      0,
      ['key', 'space'],
      ['down'],
      [
        'repeat',
        6,
        [
          ['move', 35],
          ['turn', 90],
          ['move', 35],
          ['turn', -90],
        ],
      ],
      ['up'],
      ['dx', 5],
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
  tests: { lines: '12', dir: '45', x: '151.98' },
  hint: 'Đỉnh nhọn:Thử hướng 30 và quay 120 độ.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
