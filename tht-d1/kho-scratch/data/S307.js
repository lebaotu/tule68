makeLesson('S307', {
  scripts: [
    [
      0,
      ['flag'],
      ['go', 0, -10],
      ['set', 'Điểm', 0],
      ['wear', 'Một'],
      ['say', 'Giữ giữa ô hồng'],
      ['wait', 2],
      ['say', ''],
      ['send', 'Bắt đầu'],
    ],
    [
      0,
      ['receive', 'Bắt đầu'],
      ['go', ['mx'], ['my']],
      [
        'if',
        ['touch', 'Ô hồng'],
        [
          ['add', 'Điểm', 2],
          [
            'if',
            ['pressed'],
            [
              ['wear', 'Hai'],
              ['add', 'Điểm', 3],
            ],
          ],
        ],
      ],
      ['say', ['var', 'Điểm']],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['tell', 'Nhặt và giữ', 1.3]],
    [1, ['receive', 'Đích'], ['effect', 'COLOR', 45]],
  ],
  vars: ['Điểm'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3, 2, 1, 2, 1], kind: 'omit' },
    { path: [1, 4], kind: 'omit' },
  ],
  count: 2,
  tests: { Điểm: '5', say: '5' },
  hint: 'Nhân đôi:Đổi thưởng thành phép nhân.',
  positions: [
    [0, -10],
    [-167, -117],
    [100, 60],
  ],
  sizes: [27, 25, 100],
  layers: [3, 1, 2],
  round: {
    mode: 'sensor',
    target: 2,
    guide: 'Nhặt đúng ô lấy hai điểm, giữ tay thêm để được ba điểm nữa.',
    call: 'Nhặt và giữ',
    alt: 4,
  },
});
