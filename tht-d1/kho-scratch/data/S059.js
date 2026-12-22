makeLesson('S059', {
  scripts: [
    [0, ['flag'], ['go', -140, 0], ['back', 'Ngày']],
    [0, ['key', 'space'], ['glide', 1, 50, 60], ['send', 'Thư'], ['back', 'Đêm']],
    [1, ['receive', 'Thư'], ['say', 'Đã nhận'], ['wait', 1], ['send', 'Đáp']],
    [0, ['receive', 'Đáp'], ['say', 'Cảm ơn'], ['wear', 'Hai']],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3], kind: 'message', wrong: ['send', 'Nghỉ'] },
    { path: [1, 4], kind: 'omit' },
  ],
  count: 2,
  tests: { back: '2', wear: '2', say: 'Cảm_ơn' },
  hint: 'Trở về:Lướt về vị trí cũ.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
