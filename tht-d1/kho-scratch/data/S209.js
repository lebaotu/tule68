makeLesson('S209', {
  scripts: [
    [0, ['flag'], ['set', 'Tổng', 0]],
    [
      0,
      ['key', 'space'],
      ['ask', 'Hàng chục?'],
      ['set', 'Số', ['+', ['×', ['answer'], 10], 4]],
      [
        'repeat',
        2,
        [
          ['add', 'Tổng', ['mod', ['var', 'Số'], 10]],
          ['set', 'Số', ['math', 'floor', ['/', ['var', 'Số'], 10]]],
        ],
      ],
      ['say', ['var', 'Tổng']],
    ],
  ],
  vars: ['Tổng', 'Số'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 4, 2, 1], kind: 'omit' },
    { path: [1, 5], kind: 'omit' },
  ],
  count: 2,
  tests: { Tổng: '10', Số: '0', say: '10' },
  hint: 'Ba chữ số:Tăng số lượt tách.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
