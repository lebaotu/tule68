makeLesson('S360', {
  scripts: [
    [0, ['flag'], ['set', 'Sáng', 0], ['go', -160, 0], ['back', 'Đêm']],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        5,
        [
          ['clone', '_myself_'],
          ['dx', 70],
          ['wait', 0.2],
        ],
      ],
      ['wait', 1],
      ['if', ['=', ['var', 'Sáng'], 5], [['back', 'Ngày']]],
      ['say', ['var', 'Sáng']],
    ],
    [
      0,
      ['start'],
      ['wait', 0.4],
      [
        'if',
        ['>', ['my'], 0],
        [
          ['wear', 'Hai'],
          ['add', 'Sáng', 1],
        ],
      ],
      ['wait', 1],
      ['remove'],
    ],
  ],
  vars: ['Sáng'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 4, 1], kind: 'condition', wrong: ['>', ['var', 'Sáng'], 5] },
    { path: [1, 5], kind: 'omit' },
  ],
  count: 2,
  tests: { Sáng: '5', back: '1', clones: '0', say: '5' },
  hint: 'Chơi ngược:Chỉ ghi điểm ở nửa dưới.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
