makeLesson('S406', {
  scripts: [
    [0, ['flag'], ['set', 'Cao', 1], ['go', 120, 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        3,
        [
          ['add', 'Cao', 1],
          ['wait', 0.5],
          ['x', ['/', 120, ['var', 'Cao']]],
        ],
      ],
      ['say', ['pos']],
    ],
  ],
  vars: ['Cao'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 3], kind: 'omit' }],
  count: 1,
  tests: { Cao: '4', x: '30', say: '30' },
  hint: 'Hoàng hôn:Giảm Cao về 1.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
