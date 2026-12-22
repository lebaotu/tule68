makeLesson('S259', {
  scripts: [
    [0, ['flag'], ['go', -150, 60], ['set', 'Thấy', 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        28,
        [
          ['dx', 10],
          ['if', ['color', '#ff3366'], [['set', 'Thấy', 1]]],
        ],
      ],
      ['if', ['=', ['var', 'Thấy'], 1], [['wear', 'Hai']]],
      ['say', ['var', 'Thấy']],
    ],
  ],
  vars: ['Thấy'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3, 1], kind: 'condition', wrong: ['>', ['var', 'Thấy'], 1] },
    { path: [1, 4], kind: 'omit' },
  ],
  count: 2,
  tests: { x: '130', wear: '2', say: '1' },
  hint: 'Dừng sớm:Dùng lặp đến khi gặp màu.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
