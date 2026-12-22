makeLesson('S204', {
  scripts: [
    [0, ['flag'], ['set', 'Dư', 0]],
    [
      0,
      ['key', 'space'],
      ['ask', 'Số bạn?'],
      ['set', 'Dư', ['mod', ['answer'], 4]],
      ['say', ['join', 'Còn ', ['var', 'Dư']]],
    ],
  ],
  vars: ['Dư'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 4], kind: 'omit' }],
  count: 1,
  tests: { Dư: '2', say: 'Còn_2' },
  hint: 'Đủ nhóm:Nếu dư 0 thì báo vừa đủ.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
