makeLesson('S254', {
  scripts: [
    [0, ['flag'], ['go',0,0], ['dir', 0]],
    [
      0,
      ['key', 'space'],
      [
        'either',
        ['>', ['mx'], 0],
        [
          ['dir', 90],
          ['say', 'Đông'],
        ],
        [
          ['dir', -90],
          ['say', 'Tây'],
        ],
      ],
      ['move', 70],
    ],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2, 1], kind: 'condition', wrong: ['<', ['mx'], 0] }],
  count: 1,
  tests: { x: '70', say: 'Đông' },
  hint: 'Thêm hướng Bắc:Kiểm tra y.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
