makeLesson('S457', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy'], ['set', 'Nhanh', 99]],
    [0, ['key', 'space'], ['use', 'Đo', 12], ['use', 'Đo', 8], ['use', 'Đo', 11], ['send', 'Báo']],
    [
      0,
      ['def', 'Đo', 'T'],
      ['push', ['param', 'T'], 'Dãy'],
      ['if', ['<', ['param', 'T'], ['var', 'Nhanh']], [['set', 'Nhanh', ['param', 'T']]]],
    ],
    [1, ['receive', 'Báo'], ['say', ['var', 'Nhanh']]],
  ],
  vars: ['Nhanh'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 5], kind: 'message', wrong: ['send', 'Nghỉ'] },
    { path: [2, 3, 1], kind: 'condition', wrong: ['>', ['param', 'T'], ['var', 'Nhanh']] },
  ],
  count: 2,
  tests: { Nhanh: '8', say: '8', list: '12,8,11' },
  hint: 'Tìm vị trí:Ghi độ dài danh sách khi lập kỷ lục.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
