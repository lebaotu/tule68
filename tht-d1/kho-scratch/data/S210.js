makeLesson('S210', {
  scripts: [
    [0, ['flag'], ['set', 'A', 0], ['set', 'B', 1]],
    [
      0,
      ['key', 'space'],
      ['ask', 'Số lượt?'],
      [
        'repeat',
        ['answer'],
        [
          ['set', 'T', ['+', ['var', 'A'], ['var', 'B']]],
          ['set', 'A', ['var', 'B']],
          ['set', 'B', ['var', 'T']],
        ],
      ],
      ['say', ['var', 'A']],
    ],
  ],
  vars: ['A', 'B', 'T'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3, 2, 1], kind: 'swap' },
    { path: [1, 4], kind: 'omit' },
  ],
  count: 2,
  tests: { A: '8', B: '13', say: '8' },
  hint: 'Ghi dãy:Lưu A ở từng lượt.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
