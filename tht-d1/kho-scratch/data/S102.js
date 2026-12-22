makeLesson('S102', {
  scripts: [
    [0, ['flag'], ['say', 'Lắng nghe']],
    [0, ['key', 'space'], ['play', 'Gõ'], ['play', 'Sáo'], ['play', 'Ting'], ['say', 'Xong']],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: true,
  bugs: [{ path: [1, 3], kind: 'omit' }],
  count: 1,
  tests: { sounds: '3', say: 'Xong' },
  hint: 'Hạ dần:Đảo thứ tự âm.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
