makeLesson('S010', {
  scripts: [
    [0, ['flag'], ['dir',90], ['go', 0, 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        3,
        [
          ['wait', 0.2],
          ['dx', ['/', ['-', ['mx'], ['pos']], 2]],
          ['dy', ['/', ['-', ['my'], ['height']], 2]],
        ],
      ],
      ['turn', 45],
    ],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 2, 2, 2], kind: 'omit' },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { x: '87.5', y: '52.5', dir: '135' },
  hint: 'Gần hơn:Lặp đến khi còn dưới một bước.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
