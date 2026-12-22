makeLesson('S156', {
  scripts: [
    [0, ['flag'], ['clear'], ['go', 0, 0], ['set', 'Cạnh', 10], ['dir', 90]],
    [
      0,
      ['key', 'space'],
      ['down'],
      [
        'repeat',
        12,
        [
          ['move', ['var', 'Cạnh']],
          ['turn', 90],
          ['add', 'Cạnh', 10],
        ],
      ],
      ['up'],
    ],
  ],
  vars: ['Cạnh'],
  lists: {},
  pen: true,
  music: false,
  bugs: [{ path: [1, 3], kind: 'out' }],
  count: 1,
  tests: { Cạnh: '130', lines: '12' },
  hint: 'Xoắn tam giác:Quay 120 độ.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
