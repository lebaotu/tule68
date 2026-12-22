makeLesson('S453', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy']],
    [0, ['key', 'space'], ['use', 'Xếp', 'A'], ['use', 'Xếp', 'B'], ['del', 1, 'Dãy'], ['send', 'Gọi']],
    [0, ['def', 'Xếp', 'Vé'], ['push', ['param', 'Vé'], 'Dãy']],
    [1, ['receive', 'Gọi'], ['say', ['item', 1, 'Dãy']]],
  ],
  vars: [],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 4], kind: 'omit' },
    { path: [1, 5], kind: 'message', wrong: ['send', 'Nghỉ'] },
  ],
  count: 2,
  tests: { list: 'B', say: 'B' },
  hint: 'Thêm lượt:Xóa tiếp sau khi gọi.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
