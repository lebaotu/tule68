makeLesson('S007', {
  scripts: [
    [0, ['flag'], ['go', -100, 60]],
    [0, ['key', 'space'], ['send', 'Đi'], ['glide', 1, 100, 60]],
    [1, ['receive', 'Đi'], ['glide', 1, -100, 60]],
    [1, ['flag'], ['go', 100, 60]],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2], kind: 'message', wrong: ['send', 'Nghỉ'] }],
  count: 1,
  tests: { other: '-100', x: '100' },
  hint: 'Đi cùng lúc:Thêm sự kiện phím cho bạn thứ hai.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
