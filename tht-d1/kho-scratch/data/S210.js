makeLesson('S210', {
  scripts: [
    [0, ['flag'], ['set', 'A', 0], ['set', 'B', 1], ['say', 'Số lượt?'], ['set', 'Thẻ', 0], ['set', 'T', 0]],
    [
      0,
      ['receive', 'Đã chọn'],
      [
        'repeat',
        ['var', 'Thẻ'],
        [
          ['set', 'T', ['+', ['var', 'A'], ['var', 'B']]],
          ['set', 'A', ['var', 'B']],
          ['set', 'B', ['var', 'T']],
        ],
      ],
      ['say', ['var', 'A']],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['set', 'Thẻ', 4], ['send', 'Đã chọn']],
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
  vars: ['A', 'B', 'T', 'Thẻ'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 2, 2, 1], kind: 'swap' },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { A: '8', B: '13', say: '8' },
  hint: 'Ghi dãy:Lưu A ở từng lượt.',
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
    guide: 'Cất tổng tạm trước khi đẩy số thứ hai sang ô đầu.',
    call: 'Theo dõi cặp số',
    alt: 4,
  },
});
