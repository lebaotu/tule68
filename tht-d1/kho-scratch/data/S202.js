makeLesson('S202', {
  scripts: [
    [0, ['flag'], ['set', 'Mỗi', 0]],
    [
      0,
      ['key', 'space'],
      ['ask', 'Bao nhiêu viên?'],
      ['set', 'Mỗi', ['/', ['answer'], 2]],
      ['say', ['var', 'Mỗi']],
    ],
  ],
  vars: ['Mỗi'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 3], kind: 'swap' }],
  count: 1,
  tests: { Mỗi: '3', say: '3' },
  hint: 'Chia ba:Thử số chia mới.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
