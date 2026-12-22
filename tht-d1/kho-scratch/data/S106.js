makeLesson('S106', {
  scripts: [
    [0, ['flag'], ['tempo', 75]],
    [
      0,
      ['key', 'space'],
      [
        'either',
        ['held', 'right arrow'],
        [
          ['play', 'Sáo'],
          ['say', 'Sáo'],
        ],
        [
          ['play', 'Gõ'],
          ['say', 'Gõ'],
        ],
      ],
      ['note', 72, 1],
    ],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: true,
  bugs: [{ path: [1, 2, 2, 1], kind: 'omit' }],
  count: 1,
  tests: { sounds: '1', say: 'Sáo', tempo: '75' },
  hint: 'Hợp tấu:Phát thêm âm kết.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
