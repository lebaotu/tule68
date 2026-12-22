makeLesson('S355', {
  scripts: [
    [0, ['flag'], ['back', 'Ngày'], ['set', 'Điểm', 0], ['say', '4+2=?'], ['set', 'Thẻ', 0]],
    [
      0,
      ['receive', 'Đã chọn'],
      [
        'either',
        ['=', ['var', 'Thẻ'], 6],
        [
          ['add', 'Điểm', 1],
          ['back', 'Đêm'],
          ['wait', 1],
          ['if', ['=', ['sky', 'number'], 2], [['add', 'Điểm', 3]]],
        ],
        [
          ['say', 'Cộng lại 4 và 2 nhé!'],
          ['wait', 1],
        ],
      ],
      ['say', ['var', 'Điểm']],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['set', 'Thẻ', 4], ['send', 'Đã chọn']],
    [2, ['click'], ['set', 'Thẻ', 6], ['send', 'Đã chọn']],
    [1, ['receive', 'Đích'], ['effect', 'COLOR', 45]],
  ],
  vars: ['Điểm', 'Thẻ'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 2, 1], kind: 'condition', wrong: ['>', ['var', 'Thẻ'], 6] },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { Điểm: '4', back: '2', say: '4' },
  hint: 'Đảo khó:Thay phép cộng bằng phép nhân.',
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
    guide: 'Qua màn cộng đúng trước, sang đêm mới cộng phần thưởng.',
    call: 'Tìm tổng bốn và hai',
    alt: 4,
  },
});
