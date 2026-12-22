makeLesson('S153', {
  scripts: [
    [0, ['flag'], ['clear'], ['go', -80, 80], ['say', 'Bấm Xe nhỏ'], ['width', 5]],
    [
      0,
      ['click'],
      ['repeat', 5, [['down'], ['dx', 160], ['up'], ['dx', -160], ['dy', -35]]],
      ['say', 'Xong đường vẽ!'],
    ],
    [1, ['click'], ['tell', 'Bấm Xe nhỏ', 1.3]],
  ],
  vars: [],
  lists: {},
  pen: true,
  music: false,
  bugs: [{ path: [1, 2], kind: 'out' }],
  count: 1,
  tests: { lines: '5', y: '-95' },
  hint: 'Vạch dày:Tăng cỡ bút.',
  positions: [
    [0, -10],
    [-167, -117],
  ],
  sizes: [27, 25],
  layers: [2, 1],
  round: {
    mode: 'click',
    target: 0,
    guide: 'Nhấc bút khi chuyển hàng để năm vạch không dính nhau.',
    call: 'Giúp xe kẻ vạch',
    alt: 4,
  },
});
