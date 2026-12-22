makeLesson('S056', {
  scripts: [
    [0, ['flag'], ['back', 'Ngày'], ['show']],
    [0, ['key', 'space'], ['hide'], ['wait', 1], ['back', 'Đêm'], ['send', 'Ra']],
    [1, ['flag'], ['hide']],
    [1, ['receive', 'Ra'], ['show'], ['say', 'Đây rồi']],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 5], kind: 'message', wrong: ['send', 'Nghỉ'] }],
  count: 1,
  tests: { back: '2', say: 'Đây_rồi', visible: '0' },
  hint: 'Đổi vai:Phát tin cho bạn đầu trở lại.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
