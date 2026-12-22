makeLesson('S060', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy'], ['set', 'Mùa', 0]],
    [
      0,
      ['key', 'space'],
      ['push', 'Xuân', 'Dãy'],
      ['push', 'Hạ', 'Dãy'],
      ['push', 'Thu', 'Dãy'],
      ['push', 'Đông', 'Dãy'],
      [
        'repeat',
        4,
        [
          ['add', 'Mùa', 1],
          ['say', ['item', ['var', 'Mùa'], 'Dãy']],
          ['effect', 'COLOR', ['×', 40, ['var', 'Mùa']]],
          ['wait', 0.5],
        ],
      ],
      ['back', 'Đêm'],
      ['send', 'Kết'],
    ],
    [1, ['receive', 'Kết'], ['say', 'Hẹn mùa xuân']],
  ],
  vars: ['Mùa'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 7], kind: 'omit' },
    { path: [1, 8], kind: 'message', wrong: ['send', 'Nghỉ'] },
  ],
  count: 2,
  tests: { effect: '160', back: '2', say: 'Hẹn_mùa_xuân' },
  hint: 'Đổi dáng:Thay trang phục theo mùa.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
