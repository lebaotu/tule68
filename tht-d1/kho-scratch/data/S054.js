makeLesson('S054', {
  scripts: [
    [0, ['flag'], ['say', 'Chào bạn']],
    [0, ['key', 'space'], ['say', 'Đi học nhé'], ['wait', 1], ['send', 'Mời']],
    [1, ['receive', 'Mời'], ['say', 'Đi thôi'], ['dx', -40]],
    [1, ['flag'], ['go', 100, 60]],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 4], kind: 'message', wrong: ['send', 'Nghỉ'] }],
  count: 1,
  tests: { say: 'Đi_thôi', other: '60' },
  hint: 'Hẹn giờ:Thêm câu hỏi về giờ đi.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
