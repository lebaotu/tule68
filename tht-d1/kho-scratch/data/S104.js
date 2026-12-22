makeLesson('S104', {
  scripts: [
    [0, ['flag'], ['tempo', 120]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        2,
        [
          ['play', 'Gõ'],
          ['rest', 1],
          ['play', 'Ting'],
        ],
      ],
      ['wear', 'Hai'],
    ],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: true,
  bugs: [{ path: [1, 2], kind: 'out' }],
  count: 1,
  tests: { sounds: '4', wear: '2' },
  hint: 'Nghỉ dài:Tăng số nhịp nghỉ.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
