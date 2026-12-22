makeLesson('S209', {
  scripts: [
    [0, ['flag'], ['set', 'Tổng', 0], ['say', 'Hàng chục?'], ['set', 'Thẻ', 0], ['set', 'Số', 0]],
    [
      0,
      ['receive', 'Đã chọn'],
      ['set', 'Số', ['+', ['×', ['var', 'Thẻ'], 10], 4]],
      [
        'repeat',
        2,
        [
          ['add', 'Tổng', ['mod', ['var', 'Số'], 10]],
          ['set', 'Số', ['math', 'floor', ['/', ['var', 'Số'], 10]]],
        ],
      ],
      ['say', ['var', 'Tổng']],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['set', 'Thẻ', 2], ['send', 'Đã chọn']],
    [2, ['click'], ['set', 'Thẻ', 6], ['send', 'Đã chọn']],
    [1, ['receive', 'Đích'], ['effect', 'COLOR', 45]],
  ],
  vars: ['Tổng', 'Số', 'Thẻ'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3, 2, 1], kind: 'omit' },
    { path: [1, 4], kind: 'omit' },
  ],
  count: 2,
  tests: { Tổng: '10', Số: '0', say: '10' },
  hint: 'Ba chữ số:Tăng số lượt tách.',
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
    guide: 'Ghép thêm 4 bên phải. Lấy hàng đơn vị rồi bỏ chữ số đã cộng.',
    call: 'Tách hai chữ số',
    alt: 2,
  },
});
