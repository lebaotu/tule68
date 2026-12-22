makeLesson('S055', {
  scripts: [
    [0, ['flag'], ['set', 'Màu', 0], ['dir', 90], ['say', 'Bấm Bướm']],
    [
      0,
      ['click'],
      [
        'repeat',
        3,
        [
          ['add', 'Màu', 30],
          ['effect', 'COLOR', ['var', 'Màu']],
          ['wait', 0.3],
          ['turn', 60],
        ],
      ],
      ['say', 'Ba lần đổi sắc!'],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['tell', 'Bấm Bướm', 1.3]],
    [1, ['receive', 'Đích'], ['effect', 'COLOR', 45]],
  ],
  vars: ['Màu'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2], kind: 'out' }],
  count: 1,
  tests: { effect: '90', dir: '-90' },
  hint: 'Quay tròn:Tính góc xoay cho ba lần.',
  positions: [
    [0, -10],
    [-167, -117],
  ],
  sizes: [27, 25],
  layers: [2, 1],
  round: {
    mode: 'click',
    target: 0,
    guide: 'Mỗi lần xoay, tăng màu thêm 30 và nhìn hướng cánh sau ba lượt.',
    call: 'Xem ba sắc cánh',
    alt: 4,
  },
});
