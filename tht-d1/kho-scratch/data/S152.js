makeLesson('S152', {
  scripts: [
    [0, ['flag'], ['clear'], ['go', -60, 60], ['dir', 90]],
    [0, ['key', 'space'], ['down'], ['move', 120], ['turn', 90], ['move', 120], ['up']],
  ],
  vars: [],
  lists: {},
  pen: true,
  music: false,
  bugs: [{ path: [1, 4], kind: 'swap' }],
  count: 1,
  tests: { lines: '2', y: '-60' },
  hint: 'Khép kín:Nối thêm hai cạnh.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
