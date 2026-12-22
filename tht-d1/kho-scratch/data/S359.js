makeLesson('S359', {
  scripts: [
    [0, ['flag'], ['set', 'Trạm', 0], ['go', -150, 0], ['back', 'Ngày']],
    [
      0,
      ['key', 'space'],
      ['reset'],
      [
        'until',
        ['hoặc', ['>', ['timer'], 4], ['=', ['var', 'Trạm'], 3]],
        [
          ['wait', 0.4],
          [
            'if',
            ['held', 'right arrow'],
            [
              ['dx', 100],
              ['add', 'Trạm', 1],
            ],
          ],
          ['if', ['=', ['var', 'Trạm'], 2], [['back', 'Đêm']]],
        ],
      ],
      ['say', ['var', 'Trạm']],
    ],
  ],
  vars: ['Trạm'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3, 2, 2, 1], kind: 'condition', wrong: ['>', ['var', 'Trạm'], 2] },
    { path: [1, 4], kind: 'omit' },
  ],
  count: 2,
  tests: { Trạm: '3', x: '150', back: '2', say: '3' },
  hint: 'Rút thời gian:Giảm giới hạn còn hai giây.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
