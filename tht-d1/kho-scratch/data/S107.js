makeLesson('S107', {
  scripts: [
    [0, ['flag'], ['tempo', 100]],
    [0, ['key', 'space'], ['play', 'Gõ'], ['send', 'Đáp']],
    [1, ['receive', 'Đáp'], ['note', 65, 1], ['note', 60, 1], ['dx', -80]],
    [1, ['flag'], ['go', 100, 60]],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: true,
  bugs: [{ path: [1, 3], kind: 'message', wrong: ['send', 'Nghỉ'] }],
  count: 1,
  tests: { sounds: '1', other: '20' },
  hint: 'Đổi câu đáp:Chọn cặp nốt khác.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
