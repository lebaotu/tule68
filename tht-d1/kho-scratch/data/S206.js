makeLesson('S206', {
  scripts: [
    [0, ['flag'], ['say', 'Làm tròn']],
    [
      0,
      ['key', 'space'],
      ['ask', 'Số nào?'],
      ['set', 'Nhóm', ['round', ['/', ['answer'], 5]]],
      ['set', 'Bội', ['×', 5, ['var', 'Nhóm']]],
      ['say', ['var', 'Bội']],
    ],
  ],
  vars: ['Nhóm', 'Bội'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 4], kind: 'variable', wrong: ['set', 'Nhóm', ['×', 5, ['var', 'Nhóm']]] }],
  count: 1,
  tests: { Nhóm: '1', Bội: '5' },
  hint: 'Bội của mười:Đổi cả hai hệ số.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
