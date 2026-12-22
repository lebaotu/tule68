makeLesson('S402', {
  scripts: [
    [0, ['flag'], ['set', 'Giờ', 16], ['back', 'Ngày']],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        2,
        [
          ['wait', 0.5],
          ['add', 'Giờ', 1],
        ],
      ],
      ['if', ['>', ['var', 'Giờ'], 17], [['back', 'Đêm']]],
    ],
  ],
  vars: ['Giờ'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 3, 1], kind: 'condition', wrong: ['<', ['var', 'Giờ'], 17] }],
  count: 1,
  tests: { Giờ: '18', back: '2' },
  hint: 'Thêm bình minh:Đặt mốc 6 giờ.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
