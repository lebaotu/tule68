makeLesson('S055', {
  scripts: [
    [0, ['flag'], ['set', 'Màu', 0], ['dir',90]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        3,
        [
          ['add', 'Màu', 30],
          ['effect', 'COLOR', ['var', 'Màu']],
          ['wait', 0.3],
          ['turn', 60],
        ],
      ],
    ],
  ],
  vars: ['Màu'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2], kind: 'out' }],
  count: 1,
  tests: { effect: '90', dir: '-90' },
  hint: 'Quay tròn:Tính góc xoay cho ba lần.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
