makeLesson('S103', {
  scripts: [
    [0, ['flag'], ['tempo', 90]],
    [0, ['key', 'space'], ['note', 60, 1], ['note', 64, 1], ['note', 67, 1], ['say', 'Son']],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: true,
  bugs: [{ path: [1, 5], kind: 'omit' }],
  count: 1,
  tests: { tempo: '90', say: 'Son' },
  hint: 'Lên quãng tám:Thêm nốt 72.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
