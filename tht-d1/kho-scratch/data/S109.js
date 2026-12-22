makeLesson('S109', {
  scripts: [
    [0, ['flag'], ['tempo', 80]],
    [
      0,
      ['key', 'space'],
      ['set', 'Nốt', ['+', 60, ['round', ['/', ['my'], 10]]]],
      ['note', ['var', 'Nốt'], 1],
      ['rest', 1],
      ['add', 'Nốt', -12],
      ['note', ['var', 'Nốt'], 1],
      ['play', 'Sáo'],
    ],
  ],
  vars: ['Nốt'],
  lists: {},
  pen: false,
  music: true,
  bugs: [
    { path: [1, 5], kind: 'omit' },
    { path: [1, 7], kind: 'omit' },
  ],
  count: 2,
  tests: { Nốt: '54', sounds: '1', tempo: '80' },
  hint: 'Vọng cao:Cộng 12 thay vì trừ.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
