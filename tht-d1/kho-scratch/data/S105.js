makeLesson('S105', {
  scripts: [
    [0, ['flag'], ['set', 'Nốt', 60]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        4,
        [
          ['note', ['var', 'Nốt'], 0.5],
          ['add', 'Nốt', 2],
        ],
      ],
      ['say', ['var', 'Nốt']],
    ],
  ],
  vars: ['Nốt'],
  lists: {},
  pen: false,
  music: true,
  bugs: [{ path: [1, 2, 2, 1], kind: 'omit' }],
  count: 1,
  tests: { Nốt: '68', say: '68' },
  hint: 'Đi xuống:Trừ hai sau mỗi nốt.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
