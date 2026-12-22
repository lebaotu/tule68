makeLesson('S408', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy'], ['set', 'Giấy', 0]],
    [
      0,
      ['key', 'space'],
      ['push', 'Giấy', 'Dãy'],
      ['push', 'Nhựa', 'Dãy'],
      ['push', 'Giấy', 'Dãy'],
      [
        'repeat',
        3,
        [
          ['if', ['=', ['item', 1, 'Dãy'], 'Giấy'], [['add', 'Giấy', 1]]],
          ['del', 1, 'Dãy'],
        ],
      ],
      ['say', ['var', 'Giấy']],
    ],
  ],
  vars: ['Giấy'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 5, 2, 0, 1], kind: 'condition', wrong: ['>', ['item', 1, 'Dãy'], 'Giấy'] },
    { path: [1, 6], kind: 'omit' },
  ],
  count: 2,
  tests: { Giấy: '2', say: '2' },
  hint: 'Đếm nhựa:Thêm nhánh còn lại.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
