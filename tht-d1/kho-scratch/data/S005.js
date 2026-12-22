makeLesson('S005', {
  scripts: [
    [0, ['flag'], ['set', 'Bước', 0], ['go', -100, 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        5,
        [
          ['add', 'Bước', 10],
          ['dx', ['var', 'Bước']],
        ],
      ],
    ],
  ],
  vars: ['Bước'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2], kind: 'out' }],
  count: 1,
  tests: { Bước: '50', x: '50' },
  hint: 'Giảm tốc:Bắt đầu từ 50 rồi trừ dần.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
