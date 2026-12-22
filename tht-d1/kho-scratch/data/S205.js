makeLesson('S205', {
  scripts: [
    [0, ['flag'], ['set', 'Tổng', 0], ['set', 'Số', 0], ['say', 'Đến số nào?'], ['set', 'Thẻ', 0]],
    [
      0,
      ['receive', 'Đã chọn'],
      [
        'repeat',
        ['var', 'Thẻ'],
        [
          ['add', 'Số', 1],
          ['add', 'Tổng', ['var', 'Số']],
        ],
      ],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['set', 'Thẻ', 4], ['send', 'Đã chọn']],
    [2, ['click'], ['set', 'Thẻ', 6], ['send', 'Đã chọn']],
    [1, ['receive', 'Đích'], ['effect', 'COLOR', 45]],
  ],
  vars: ['Tổng', 'Số', 'Thẻ'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2, 2, 0], kind: 'swap' }],
  count: 1,
  tests: { Số: '6', Tổng: '21' },
  hint: 'Tổng lẻ:Tăng Số hai đơn vị.',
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
    guide: 'Tăng Số trước khi cộng vào Tổng để không bỏ số cuối.',
    call: 'Cộng từ một',
    alt: 4,
  },
});
