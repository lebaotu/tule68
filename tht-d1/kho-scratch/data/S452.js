makeLesson('S452', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy'], ['set', 'Tổng', 0]],
    [0, ['key', 'space'], ['use', 'Ghi', 3], ['use', 'Ghi', 7], ['send', 'Đọc']],
    [0, ['def', 'Ghi', 'Số'], ['push', ['param', 'Số'], 'Dãy'], ['add', 'Tổng', ['param', 'Số']]],
    [1, ['receive', 'Đọc'], ['say', ['var', 'Tổng']]],
  ],
  vars: ['Tổng'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3], kind: 'omit' },
    { path: [1, 4], kind: 'message', wrong: ['send', 'Nghỉ'] },
  ],
  count: 2,
  tests: { Tổng: '10', say: '10', list: '3,7' },
  hint: 'Giỏ thứ ba:Gọi Ghi thêm một lần.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
