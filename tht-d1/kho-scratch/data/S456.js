makeLesson('S456', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy'], ['set', 'Chuỗi', 'M']],
    [
      0,
      ['key', 'space'],
      ['push', 1, 'Dãy'],
      ['push', 2, 'Dãy'],
      ['push', 3, 'Dãy'],
      ['repeat', 3, [['use', 'Lấy', ['length', 'Dãy']]]],
      ['send', 'In'],
    ],
    [
      0,
      ['def', 'Lấy', 'Vị'],
      ['set', 'Chuỗi', ['join', ['var', 'Chuỗi'], ['item', ['param', 'Vị'], 'Dãy']]],
      ['del', ['param', 'Vị'], 'Dãy'],
    ],
    [1, ['receive', 'In'], ['say', ['var', 'Chuỗi']]],
  ],
  vars: ['Chuỗi'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 6], kind: 'message', wrong: ['send', 'Nghỉ'] },
    { path: [2, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { Chuỗi: 'M321', say: 'M321' },
  hint: 'Giữ thứ tự:Lấy vé đầu thay vì vé cuối.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
