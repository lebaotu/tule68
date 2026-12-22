makeLesson('S108', {
  scripts: [
    [0, ['flag'], ['set', 'Tốc', 60]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        3,
        [
          ['tempo', ['var', 'Tốc']],
          ['note', 67, 1],
          ['play', 'Ting'],
          ['add', 'Tốc', 30],
        ],
      ],
      ['wear', 'Hai'],
    ],
  ],
  vars: ['Tốc'],
  lists: {},
  pen: false,
  music: true,
  bugs: [
    { path: [1, 2, 2, 2], kind: 'omit' },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { sounds: '3', tempo: '120', wear: '2' },
  hint: 'Giảm tốc:Bắt đầu từ 150 và trừ dần.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
