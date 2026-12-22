makeLesson('S208', {
  scripts: [
    [0, ['flag'], ['set', 'Ước', 0], ['set', 'I', 1]],
    [
      0,
      ['key', 'space'],
      ['ask', 'Số nguyên dương?'],
      [
        'repeat',
        ['answer'],
        [
          ['if', ['=', ['mod', ['answer'], ['var', 'I']], 0], [['add', 'Ước', 1]]],
          ['add', 'I', 1],
        ],
      ],
      ['say', ['var', 'Ước']],
    ],
  ],
  vars: ['Ước', 'I'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3, 2, 0, 1], kind: 'condition', wrong: ['>', ['mod', ['answer'], ['var', 'I']], 0] },
    { path: [1, 4], kind: 'omit' },
  ],
  count: 2,
  tests: { Ước: '4', I: '7', say: '4' },
  hint: 'Số nguyên tố:Kiểm tra đúng hai ước.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
