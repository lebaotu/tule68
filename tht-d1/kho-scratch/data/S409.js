makeLesson('S409', {
  scripts: [
    [0, ['flag'], ['set', 'Mực', 10], ['wipe', 'Dãy']],
    [
      0,
      ['key', 'space'],
      ['push', 3, 'Dãy'],
      ['push', -2, 'Dãy'],
      ['push', 5, 'Dãy'],
      ['set', 'I', 1],
      [
        'repeat',
        3,
        [
          ['add', 'Mực', ['item', ['var', 'I'], 'Dãy']],
          ['add', 'I', 1],
        ],
      ],
      ['if', ['>', ['var', 'Mực'], 15], [['say', 'Cảnh báo']]],
    ],
  ],
  vars: ['Mực', 'I'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 6], kind: 'out' },
    { path: [1, 7, 1], kind: 'condition', wrong: ['<', ['var', 'Mực'], 15] },
  ],
  count: 2,
  tests: { Mực: '16', I: '4', say: 'Cảnh_báo' },
  hint: 'Theo dõi đỉnh:Lưu mức cao nhất.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
