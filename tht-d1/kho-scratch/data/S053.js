makeLesson('S053', {
  scripts: [
    [0, ['flag'], ['wear', 'Một'], ['show']],
    [0, ['key', 'space'], ['hide'], ['wait', 1], ['wear', 'Hai'], ['show']],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 5], kind: 'omit' }],
  count: 1,
  tests: { visible: '1', wear: '2' },
  hint: 'Đổi chỗ:Di chuyển khi đang ẩn.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
