makeLesson('S009', {
  scripts: [
    [0, ['flag'], ['go', -100, -60], ['set', 'Tốc', 18]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        10,
        [
          ['dy', ['var', 'Tốc']],
          ['dx', 20],
          ['add', 'Tốc', -4],
          ['wait', 0.1],
        ],
      ],
      ['wear', 'Hai'],
    ],
  ],
  vars: ['Tốc'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [0, 3], kind: 'omit' },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { x: '100', y: '-60', wear: '2' },
  hint: 'Nhảy cao:Tăng tốc đầu và điều chỉnh trọng lực.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
