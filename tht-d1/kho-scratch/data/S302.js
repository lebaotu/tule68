makeLesson('S302', {
  scripts: [
    [0, ['flag'], ['set', 'Điểm', 0]],
    [
      0,
      ['key', 'space'],
      ['go', ['mx'], ['my']],
      ['if', ['color', '#ff3366'], [['add', 'Điểm', 1]]],
      ['say', ['var', 'Điểm']],
    ],
  ],
  vars: ['Điểm'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 4], kind: 'omit' }],
  count: 1,
  tests: { Điểm: '1', say: '1' },
  hint: 'Phạt trượt:Dùng nhánh nếu không.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
