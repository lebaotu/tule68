makeLesson('S260', {
  scripts: [
    [0, ['flag'], ['set', 'Khóa', 0], ['back', 'Ngày']],
    [
      0,
      ['key', 'space'],
      ['if', ['held', 'right arrow'], [['add', 'Khóa', 1]]],
      ['ask', 'Mật số?'],
      ['if', ['=', ['answer'], 6], [['add', 'Khóa', 1]]],
      [
        'if',
        ['=', ['var', 'Khóa'], 2],
        [
          ['back', 'Đêm'],
          ['say', 'Mở'],
        ],
      ],
      ['wear', 'Hai'],
    ],
  ],
  vars: ['Khóa'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 4, 1], kind: 'condition', wrong: ['>', ['answer'], 6] },
    { path: [1, 6], kind: 'omit' },
  ],
  count: 2,
  tests: { Khóa: '2', back: '2', wear: '2' },
  hint: 'Ba khóa:Kiểm tra thêm vị trí chuột.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
