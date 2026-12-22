makeLesson('S410', {
  scripts: [
    [0, ['flag'], ['set', 'Phút', 0], ['go', -120, -60]],
    [
      0,
      ['key', 'space'],
      ['ask', 'Quãng đường?'],
      ['set', 'Phút', ['×', 60, ['/', ['answer'], 12]]],
      ['glide', 1, 0, 0],
      ['add', 'Phút', 5],
      ['glide', 1, 120, 60],
      ['say', ['var', 'Phút']],
    ],
  ],
  vars: ['Phút'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 5], kind: 'omit' },
    { path: [1, 7], kind: 'omit' },
  ],
  count: 2,
  tests: { Phút: '35', say: '35', x: '120' },
  hint: 'Đi bộ:Thay tốc độ thành 4.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
