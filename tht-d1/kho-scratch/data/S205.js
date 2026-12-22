makeLesson('S205', {
  scripts: [
    [0, ['flag'], ['set', 'Tổng', 0], ['set', 'Số', 0]],
    [
      0,
      ['key', 'space'],
      ['ask', 'Đến số nào?'],
      [
        'repeat',
        ['answer'],
        [
          ['add', 'Số', 1],
          ['add', 'Tổng', ['var', 'Số']],
        ],
      ],
    ],
  ],
  vars: ['Tổng', 'Số'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 3, 2, 0], kind: 'swap' }],
  count: 1,
  tests: { Số: '6', Tổng: '21' },
  hint: 'Tổng lẻ:Tăng Số hai đơn vị.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
