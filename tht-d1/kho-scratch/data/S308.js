makeLesson('S308', {
  scripts: [
    [0, ['flag'], ['set', 'Điểm', 0], ['go', -150, 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        5,
        [
          ['dx', 60],
          ['dy', ['-', ['my'], ['height']]],
          ['if', ['<', ['math', 'abs', ['-', ['height'], 60]], 25], [['add', 'Điểm', 1]]],
          ['wait', 0.4],
        ],
      ],
      ['say', ['join', 'Điểm ', ['var', 'Điểm']]],
    ],
  ],
  vars: ['Điểm'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 2, 2, 2, 1], kind: 'condition', wrong: ['>', ['math', 'abs', ['-', ['height'], 60]], 25] },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { x: '150', Điểm: '5', say: 'Điểm_5' },
  hint: 'Đổi độ cao:Tăng tâm cổng sau mỗi lượt.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
