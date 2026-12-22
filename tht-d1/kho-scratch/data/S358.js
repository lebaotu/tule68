makeLesson('S358', {
  scripts: [
    [0, ['flag'], ['back', 'Ngày'], ['go', -160, 0], ['set', 'Đội', 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        4,
        [
          ['clone', '_myself_'],
          ['dx', 70],
        ],
      ],
      ['back', 'Đêm'],
      ['wait', 1],
      ['send', 'Chạy'],
    ],
    [0, ['start'], ['add', 'Đội', 1]],
    [0, ['receive', 'Chạy'], ['if', ['held', 'right arrow'], [['dy', 80]]]],
  ],
  vars: ['Đội'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3], kind: 'omit' },
    { path: [1, 5], kind: 'message', wrong: ['send', 'Nghỉ'] },
  ],
  count: 2,
  tests: { clones: '4', Đội: '4', y: '80', back: '2' },
  hint: 'Đội hình dọc:Đổi hai trục.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
