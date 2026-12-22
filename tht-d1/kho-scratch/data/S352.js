makeLesson('S352', {
  scripts: [
    [0, ['flag'], ['set', 'Điểm', 0], ['back', 'Ngày']],
    [
      0,
      ['key', 'space'],
      [
        'if',
        ['held', 'right arrow'],
        [
          ['add', 'Điểm', 1],
          ['back', 'Đêm'],
          ['wait', 1],
          ['add', 'Điểm', 1],
        ],
      ],
      ['say', ['var', 'Điểm']],
    ],
  ],
  vars: ['Điểm'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 3], kind: 'omit' }],
  count: 1,
  tests: { Điểm: '2', back: '2', say: '2' },
  hint: 'Thêm cửa:Kiểm tra phím trái sau khi trời tối.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
