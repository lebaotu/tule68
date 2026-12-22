makeLesson('S058', {
  scripts: [
    [0, ['flag'], ['back', 'Đêm'], ['set', 'Số', 3]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        3,
        [
          ['say', ['var', 'Số']],
          ['wait', 0.5],
          ['add', 'Số', -1],
        ],
      ],
      ['back', 'Ngày'],
      ['say', 'Bắt đầu'],
    ],
  ],
  vars: ['Số'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 2], kind: 'out' },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { Số: '0', back: '1', say: 'Bắt_đầu' },
  hint: 'Tạm dừng:Đợi phím mũi tên.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
