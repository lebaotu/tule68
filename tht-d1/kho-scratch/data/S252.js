makeLesson('S252', {
  scripts: [
    [0, ['flag'], ['go', 0, 0]],
    [0, ['key', 'space'], ['until', ['touch', '_edge_'], [['dx', 10]]], ['say', 'Tới cạnh']],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 3], kind: 'omit' }],
  count: 1,
  tests: { say: 'Tới_cạnh', y: '0' },
  hint: 'Đi lên:Đổi x thành y.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
