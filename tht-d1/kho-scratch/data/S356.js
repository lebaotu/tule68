makeLesson('S356', {
  scripts: [
    [0, ['flag'], ['go', -150, 0], ['back', 'Ngày'], ['set', 'Nhịp', 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        4,
        [
          ['wait', 0.4],
          [
            'if',
            ['>', ['my'], 0],
            [
              ['clone', '_myself_'],
              ['dx', 75],
            ],
          ],
        ],
      ],
      ['back', 'Đêm'],
    ],
    [0, ['start'], ['add', 'Nhịp', 1], ['wear', 'Hai']],
  ],
  vars: ['Nhịp'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 2, 2, 1, 1], kind: 'condition', wrong: ['<', ['my'], 0] },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { clones: '4', Nhịp: '4', back: '2' },
  hint: 'Cầu dốc:Tăng y sau mỗi bản sao.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
