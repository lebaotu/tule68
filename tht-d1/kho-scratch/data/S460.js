makeLesson('S460', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy'], ['set', 'Trùng', 0]],
    [
      0,
      ['key', 'space'],
      ['use', 'Nhận', 'B'],
      ['use', 'Nhận', 'A'],
      ['use', 'Nhận', 'B'],
      ['use', 'Nhận', 'C'],
      ['send', 'Tổng'],
    ],
    [
      0,
      ['def', 'Nhận', 'Vé'],
      ['set', 'Có', 0],
      ['set', 'I', 1],
      [
        'repeat',
        ['length', 'Dãy'],
        [
          ['if', ['=', ['item', ['var', 'I'], 'Dãy'], ['param', 'Vé']], [['set', 'Có', 1]]],
          ['add', 'I', 1],
        ],
      ],
      ['either', ['=', ['var', 'Có'], 0], [['push', ['param', 'Vé'], 'Dãy']], [['add', 'Trùng', 1]]],
    ],
    [1, ['receive', 'Tổng'], ['say', ['length', 'Dãy']]],
  ],
  vars: ['Trùng', 'Có', 'I'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 6], kind: 'message', wrong: ['send', 'Nghỉ'] },
    {
      path: [2, 4, 2, 0, 1],
      kind: 'condition',
      wrong: ['>', ['item', ['var', 'I'], 'Dãy'], ['param', 'Vé']],
    },
  ],
  count: 2,
  tests: { list: 'B,A,C', Trùng: '1', say: '3' },
  hint: 'Tìm vé lặp:Ghi mã trùng vào danh sách khác.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
