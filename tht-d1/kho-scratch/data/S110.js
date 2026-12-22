makeLesson('S110', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy'], ['tempo', 110]],
    [
      0,
      ['key', 'space'],
      ['push', 60, 'Dãy'],
      ['push', 64, 'Dãy'],
      ['push', 67, 'Dãy'],
      ['push', 72, 'Dãy'],
      ['set', 'I', 4],
      [
        'repeat',
        4,
        [
          ['note', ['item', ['var', 'I'], 'Dãy'], 0.5],
          ['add', 'I', -1],
        ],
      ],
      ['say', 'Xong'],
    ],
  ],
  vars: ['I'],
  lists: { Dãy: [] },
  pen: false,
  music: true,
  bugs: [
    { path: [1, 7, 2, 1], kind: 'omit' },
    { path: [1, 8], kind: 'omit' },
  ],
  count: 2,
  tests: { I: '0', tempo: '110', say: 'Xong' },
  hint: 'Đọc xuôi:Đếm từ 1 đến 4.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
