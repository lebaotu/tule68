makeLesson('S002', {
  scripts: [
    [0, ['flag'], ['go', -120, -80]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        4,
        [
          ['dx', 50],
          ['wait', 0.2],
          ['dy', 35],
        ],
      ],
    ],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2], kind: 'out' }],
  count: 1,
  tests: { x: '80', y: '60' },
  hint: 'Đi xuống:Đổi dấu độ cao.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
