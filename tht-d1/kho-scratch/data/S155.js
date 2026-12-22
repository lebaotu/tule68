makeLesson('S155', {
  scripts: [
    [0, ['flag'], ['clear'], ['dir', 90], ['go', -80, -30]],
    [
      0,
      ['key', 'space'],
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
    ],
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
    [0, 0],
    [100, 60],
  ],
});
