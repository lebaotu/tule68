makeLesson('S357', {
  scripts: [
    [0, ['flag'], ['back', 'Ngày'], ['set', 'Tổng', 0], ['set', 'Nốt', 1]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        3,
        [
          ['if', ['>', ['mx'], 0], [['add', 'Tổng', ['var', 'Nốt']]]],
          ['add', 'Nốt', 1],
          ['wait', 0.3],
        ],
      ],
      ['back', 'Đêm'],
      ['ask', 'Tổng?'],
      ['if', ['=', ['answer'], ['var', 'Tổng']], [['wear', 'Hai']]],
      ['say', ['var', 'Tổng']],
    ],
  ],
  vars: ['Tổng', 'Nốt'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 2, 2, 0, 1], kind: 'condition', wrong: ['<', ['mx'], 0] },
    { path: [1, 6], kind: 'omit' },
  ],
  count: 2,
  tests: { Tổng: '6', wear: '2', say: '6' },
  hint: 'Đổi dãy:Tăng nốt cách hai đơn vị.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
