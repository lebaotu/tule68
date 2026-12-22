makeLesson('S005', {
  scripts: [
    [0, ['flag'], ['set', 'Bước', 0], ['go', -100, 0], ['say', 'Bấm Rùa']],
    [
      0,
      ['click'],
      [
        'repeat',
        5,
        [
          ['add', 'Bước', 10],
          ['dx', ['var', 'Bước']],
        ],
      ],
      ['say', 'Năm bước dài dần!'],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['tell', 'Bấm Rùa', 1.3]],
    [
      1,
      ['receive', 'Đích'],
      ['effect', 'COLOR', 45],
      [
        'repeat',
        2,
        [
          ['grow', 6],
          ['wait', 0.15],
          ['grow', -6],
          ['wait', 0.15],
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
    [0, -10],
    [-167, -117],
  ],
  sizes: [27, 25],
  layers: [2, 1],
  round: {
    mode: 'click',
    target: 0,
    guide: 'Tăng Bước trước khi đi để lần đầu đi 10, lần cuối đi 50.',
    call: 'Đếm bước cùng Rùa',
    alt: 4,
  },
});
