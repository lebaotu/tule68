makeLesson('S153', {
  scripts: [
    [0, ['flag'], ['clear'], ['go', -80, 80]],
    [0, ['key', 'space'], ['repeat', 5, [['down'], ['dx', 160], ['up'], ['dx', -160], ['dy', -35]]]],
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
    [0, 0],
    [100, 60],
  ],
});
