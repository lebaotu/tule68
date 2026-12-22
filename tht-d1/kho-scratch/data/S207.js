makeLesson('S207', {
  scripts: [
    [0, ['flag'], ['set', 'Lớn', 9]],
    [
      0,
      ['key', 'space'],
      ['ask', 'Số thứ hai?'],
      ['if', ['>', ['answer'], ['var', 'Lớn']], [['set', 'Lớn', ['answer']]]],
      ['say', ['var', 'Lớn']],
    ],
  ],
  vars: ['Lớn'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 3, 1], kind: 'condition', wrong: ['<', ['answer'], ['var', 'Lớn']] }],
  count: 1,
  tests: { Lớn: '9', say: '9' },
  hint: 'Số nhỏ:Đảo chiều so sánh.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
