makeLesson('S203', {
  scripts: [
    [0, ['flag'], ['set', 'Giây', 0], ['say', 'Số phút?'], ['set', 'Phút', 0]],
    [
      0,
      ['receive', 'Đã chọn'],
      [
        'repeat',
        ['var', 'Phút'],
        [
          ['add', 'Giây', 60],
          ['wait', 0.1],
        ],
      ],
      ['say', ['var', 'Giây']],
    ],
    [1, ['click'], ['set', 'Phút', 2], ['send', 'Đã chọn']],
    [2, ['click'], ['set', 'Phút', 6], ['send', 'Đã chọn']],
  ],
  vars: ['Giây', 'Phút'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2, 2, 0], kind: 'variable', wrong: ['add', 'Phút', 60] }],
  count: 1,
  tests: { Giây: '360', Phút: '6' },
  hint: 'Đổi giờ:Nhân thêm 60.',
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
    guide: 'Mỗi phút thêm 60 vào Giây. Lặp đúng số phút trên thẻ.',
    call: 'Đổi phút ra giây',
    alt: 2,
  },
});
