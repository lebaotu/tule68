makeLesson('S208', {
  scripts: [
    [0, ['flag'], ['set', 'Ước', 0], ['set', 'I', 1], ['say', 'Số nguyên dương?'], ['set', 'Thẻ', 0]],
    [
      0,
      ['receive', 'Đã chọn'],
      [
        'repeat',
        ['var', 'Thẻ'],
        [
          ['if', ['=', ['mod', ['var', 'Thẻ'], ['var', 'I']], 0], [['add', 'Ước', 1]]],
          ['add', 'I', 1],
        ],
      ],
      ['say', ['var', 'Ước']],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['set', 'Thẻ', 7], ['send', 'Đã chọn']],
    [2, ['click'], ['set', 'Thẻ', 6], ['send', 'Đã chọn']],
    [
      1,
      ['receive', 'Đích'],
      ['effect', 'COLOR', 45],
      [
        'repeat',
        2,
        [
          ['grow', 6],
          ['wait', 0.15],
          ['grow', -6],
          ['wait', 0.15],
        ],
      ],
    ],
  ],
  vars: ['Ước', 'I', 'Thẻ'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 2, 2, 0, 1], kind: 'condition', wrong: ['>', ['mod', ['var', 'Thẻ'], ['var', 'I']], 0] },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { Ước: '4', I: '7', say: '4' },
  hint: 'Số nguyên tố:Kiểm tra đúng hai ước.',
  positions: [
    [0, -10],
    [-82, -122],
    [82, -122],
  ],
  sizes: [27, 100, 100],
  layers: [3, 1, 2],
  round: {
    mode: 'cards',
    target: 2,
    guide: 'Thử từng số từ 1 tới số trên thẻ, chia hết mới đếm.',
    call: 'Đếm cả một và chính nó',
    alt: 7,
  },
});
