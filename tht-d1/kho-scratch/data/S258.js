makeLesson('S258', {
  scripts: [
    [
      0,
      ['flag'],
      ['set', 'Màu', 0],
      ['say', 'Chạm và giữ mốc vàng'],
      ['wait', 2],
      ['say', ''],
      ['send', 'Bắt đầu'],
    ],
    [
      0,
      ['receive', 'Bắt đầu'],
      [
        'repeat',
        4,
        [
          ['either', ['>', ['mx'], 0], [['add', 'Màu', 20]], [['add', 'Màu', -10]]],
          ['wait', 0.2],
        ],
      ],
      ['effect', 'COLOR', ['var', 'Màu']],
      ['say', 'Pha xong màu!'],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['tell', 'Pha màu theo hướng', 1.3]],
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
  vars: ['Màu'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 2, 2, 0, 1], kind: 'condition', wrong: ['<', ['mx'], 0] },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { Màu: '80', effect: '80' },
  hint: 'Giới hạn:Dừng khi Màu đạt 60.',
  positions: [
    [0, -10],
    [-167, -117],
    [100, 60],
  ],
  sizes: [27, 25, 140],
  layers: [3, 1, 2],
  round: {
    mode: 'sensor',
    target: 2,
    guide: 'Đo bốn lần. Bên phải tăng 20, phía còn lại giảm 10.',
    call: 'Pha màu theo hướng',
    alt: 4,
  },
});
