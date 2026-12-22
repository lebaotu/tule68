makeLesson('S004', {
  scripts: [
    [0, ['flag'], ['go', 0, 0]],
    [0, ['key', 'space'], ['go', ['mx'], ['my']], ['wait', 1], ['dy', ['×', -2, ['height']]]],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 4], kind: 'omit' }],
  count: 1,
  tests: { x: '100', y: '-60' },
  hint: 'Soi dọc:Đảo dấu x.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
