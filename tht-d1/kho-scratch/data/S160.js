makeLesson('S160', {
  scripts: [
    [0, ['flag'], ['clear'], ['dir',90], ['up'], ['go', -100, 100], ['set', 'X', -100]],
    [
      0,
      ['key', 'space'],
      ['down'],
      [
        'repeat',
        20,
        [
          ['add', 'X', 10],
          ['go', ['var', 'X'], ['/', ['×', ['var', 'X'], ['var', 'X']], 100]],
        ],
      ],
      ['up'],
      ['dy', -40],
      ['turn', 90],
    ],
  ],
  vars: ['X'],
  lists: {},
  pen: true,
  music: false,
  bugs: [
    { path: [1, 4], kind: 'omit' },
    { path: [1, 6], kind: 'omit' },
  ],
  count: 2,
  tests: { lines: '20', x: '100', y: '60', dir: '180' },
  hint: 'Lật đường cong:Lấy 0 trừ đi số vừa tính cho y.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
