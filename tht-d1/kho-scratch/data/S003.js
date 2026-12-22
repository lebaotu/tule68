makeLesson('S003', {
  scripts: [
    [0, ['flag'], ['dir', 90], ['go', 0, 0]],
    [0, ['key', 'space'], ['move', 130], ['wait', 1], ['turn', 180], ['move', 130]],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 4], kind: 'swap' }],
  count: 1,
  tests: { x: '0', dir: '-90' },
  hint: 'Đi xa hơn:Đổi cả hai quãng đường.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
