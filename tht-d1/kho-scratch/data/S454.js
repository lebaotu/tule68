makeLesson('S454', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy']],
    [0, ['key', 'space'], ['use', 'Lọc', 2], ['use', 'Lọc', 5], ['use', 'Lọc', 8], ['send', 'Đếm']],
    [0, ['def', 'Lọc', 'N'], ['if', ['=', ['mod', ['param', 'N'], 2], 0], [['push', ['param', 'N'], 'Dãy']]]],
    [1, ['receive', 'Đếm'], ['say', ['length', 'Dãy']]],
  ],
  vars: [],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 5], kind: 'message', wrong: ['send', 'Nghỉ'] },
    { path: [2, 2, 1], kind: 'condition', wrong: ['>', ['mod', ['param', 'N'], 2], 0] },
  ],
  count: 2,
  tests: { list: '2,8', say: '2' },
  hint: 'Lọc bội ba:Đổi số chia.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
