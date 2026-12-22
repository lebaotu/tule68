makeLesson('S310', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy'], ['set', 'Điểm', 0]],
    [
      0,
      ['key', 'space'],
      ['push', 2, 'Dãy'],
      ['push', 4, 'Dãy'],
      ['ask', '2 4 ? 8'],
      ['push', ['answer'], 'Dãy'],
      ['push', 8, 'Dãy'],
      ['set', 'I', 1],
      [
        'repeat',
        3,
        [
          [
            'if',
            ['=', ['-', ['item', ['+', ['var', 'I'], 1], 'Dãy'], ['item', ['var', 'I'], 'Dãy']], 2],
            [['add', 'Điểm', 1]],
          ],
          ['add', 'I', 1],
        ],
      ],
      ['say', ['var', 'Điểm']],
    ],
  ],
  vars: ['Điểm', 'I'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    {
      path: [1, 8, 2, 0, 1],
      kind: 'condition',
      wrong: ['>', ['-', ['item', ['+', ['var', 'I'], 1], 'Dãy'], ['item', ['var', 'I'], 'Dãy']], 2],
    },
    { path: [1, 9], kind: 'omit' },
  ],
  count: 2,
  tests: { Điểm: '3', I: '4', say: '3' },
  hint: 'Cách ba:Đổi dãy và hiệu cần tìm.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
