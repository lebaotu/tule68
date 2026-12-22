makeLesson('S258', {
  scripts: [
    [0, ['flag'], ['set', 'Màu', 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        4,
        [
          ['either', ['>', ['mx'], 0], [['add', 'Màu', 20]], [['add', 'Màu', -10]]],
          ['wait', 0.2],
        ],
      ],
      ['effect', 'COLOR', ['var', 'Màu']],
    ],
  ],
  vars: ['Màu'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 2, 2, 0, 1], kind: 'condition', wrong: ['<', ['mx'], 0] },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { Màu: '80', effect: '80' },
  hint: 'Giới hạn:Dừng khi Màu đạt 60.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
