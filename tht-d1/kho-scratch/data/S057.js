makeLesson('S057', {
  scripts: [
    [0, ['flag'], ['wear', 'Một'], ['go', 0, 0], ['say', 'Chọn số?'], ['set', 'Thẻ', 0]],
    [
      0,
      ['receive', 'Đã chọn'],
      [
        'either',
        ['>', ['var', 'Thẻ'], 4],
        [
          ['say', 'Lên núi'],
          ['dy', 90],
          ['wear', 'Hai'],
        ],
        [
          ['dy', -90],
          ['say', 'Xuống biển'],
        ],
      ],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['set', 'Thẻ', 2], ['send', 'Đã chọn']],
    [2, ['click'], ['set', 'Thẻ', 6], ['send', 'Đã chọn']],
    [1, ['receive', 'Đích'], ['effect', 'COLOR', 45]],
  ],
  vars: ['Thẻ'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2, 1], kind: 'condition', wrong: ['<', ['var', 'Thẻ'], 4] }],
  count: 1,
  tests: { y: '90', say: 'Lên_núi' },
  hint: 'Ngã ba:Thêm lựa chọn bằng 5.',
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
    guide: 'So thẻ với 4. Thẻ lớn hơn đưa bạn lên núi, thẻ còn lại xuống biển.',
    call: 'Chọn lối đi',
    alt: 2,
  },
});
