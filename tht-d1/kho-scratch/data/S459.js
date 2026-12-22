makeLesson('S459', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy'], ['set', 'Tổng', 0], ['set', 'Đạt', 0]],
    [0, ['key', 'space'], ['use', 'Chấm', 7], ['use', 'Chấm', 8], ['use', 'Chấm', 9], ['send', 'Kết']],
    [
      0,
      ['def', 'Chấm', 'Đ'],
      ['push', ['param', 'Đ'], 'Dãy'],
      ['add', 'Tổng', ['param', 'Đ']],
      ['if', ['>', ['param', 'Đ'], 7], [['add', 'Đạt', 1]]],
    ],
    [1, ['receive', 'Kết'], ['say', ['/', ['var', 'Tổng'], ['length', 'Dãy']]]],
  ],
  vars: ['Tổng', 'Đạt'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 5], kind: 'message', wrong: ['send', 'Nghỉ'] },
    { path: [2, 4, 1], kind: 'condition', wrong: ['<', ['param', 'Đ'], 7] },
  ],
  count: 2,
  tests: { Tổng: '24', Đạt: '2', say: '8' },
  hint: 'Thêm điểm:Gọi Chấm với điểm 10.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
