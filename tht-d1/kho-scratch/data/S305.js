makeLesson('S305', {
  scripts: [
    [0, ['flag'], ['go', -120, 0], ['set', 'Điểm', 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        15,
        [
          ['if', ['held', 'right arrow'], [['dx', 18]]],
          ['wait', 0.1],
        ],
      ],
      ['if', ['>', ['pos'], 120], [['add', 'Điểm', 10]]],
      ['say', ['var', 'Điểm']],
    ],
  ],
  vars: ['Điểm'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3, 1], kind: 'condition', wrong: ['<', ['pos'], 120] },
    { path: [1, 4], kind: 'omit' },
  ],
  count: 2,
  tests: { x: '150', Điểm: '10', say: '10' },
  hint: 'Tăng tốc:Tăng bước theo thời gian.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
