makeLesson('S304', {
  scripts: [
    [0, ['flag'], ['set', 'Điểm', 0], ['wear', 'Một'], ['say', 'Mã số?'], ['set', 'Thẻ', 0]],
    [
      0,
      ['receive', 'Đã chọn'],
      [
        'either',
        ['=', ['mod', ['var', 'Thẻ'], 2], 0],
        [
          ['wear', 'Hai'],
          ['add', 'Điểm', 5],
        ],
        [['say', 'Thử lại']],
      ],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['set', 'Thẻ', 5], ['send', 'Đã chọn']],
    [2, ['click'], ['set', 'Thẻ', 6], ['send', 'Đã chọn']],
    [1, ['receive', 'Đích'], ['effect', 'COLOR', 45]],
  ],
  vars: ['Điểm', 'Thẻ'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2, 1], kind: 'condition', wrong: ['>', ['mod', ['var', 'Thẻ'], 2], 0] }],
  count: 1,
  tests: { Điểm: '5', wear: '2' },
  hint: 'Mã mới:Chọn số chia hết cho ba.',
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
    guide: 'Lấy phần dư khi chia đôi. Chỉ mã chẵn mới cho năm điểm.',
    call: 'Chọn mã chẵn',
    alt: 5,
  },
});
