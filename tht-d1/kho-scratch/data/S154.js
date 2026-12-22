makeLesson('S154', {
  scripts: [
    [0, ['flag'], ['clear'], ['go', -90, 70]],
    [0, ['key', 'space'], ['down'], ['dx', 180], ['go', -90, -70], ['dx', 180], ['up']],
  ],
  vars: [],
  lists: {},
  pen: true,
  music: false,
  bugs: [{ path: [1, 4], kind: 'omit' }],
  count: 1,
  tests: { lines: '3', y: '-70' },
  hint: 'Viết N:Đổi đoạn ngang thành dọc.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
