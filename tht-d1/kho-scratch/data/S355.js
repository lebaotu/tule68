makeLesson('S355', {
  scripts: [
    [0, ['flag'], ['back', 'Ngày'], ['set', 'Điểm', 0]],
    [
      0,
      ['key', 'space'],
      ['ask', '4+2=?'],
      [
        'if',
        ['=', ['answer'], 6],
        [
          ['add', 'Điểm', 1],
          ['back', 'Đêm'],
          ['wait', 1],
          ['if', ['held', 'right arrow'], [['add', 'Điểm', 3]]],
        ],
      ],
      ['say', ['var', 'Điểm']],
    ],
  ],
  vars: ['Điểm'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3, 1], kind: 'condition', wrong: ['>', ['answer'], 6] },
    { path: [1, 4], kind: 'omit' },
  ],
  count: 2,
  tests: { Điểm: '4', back: '2', say: '4' },
  hint: 'Đảo khó:Thay phép cộng bằng phép nhân.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
