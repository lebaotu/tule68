makeLesson('S403', {
  scripts: [
    [0, ['flag'], ['set', 'Nước', 10]],
    [
      0,
      ['key', 'space'],
      ['set', 'Ngày', 0],
      [
        'repeat',
        3,
        [
          ['add', 'Ngày', 1],
          ['wait', 0.3],
          ['add', 'Nước', -2],
        ],
      ],
      ['say', ['var', 'Nước']],
    ],
  ],
  vars: ['Nước', 'Ngày'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 3], kind: 'out' }],
  count: 1,
  tests: { Ngày: '3', Nước: '4' },
  hint: 'Báo cạn:Dừng khi nước bằng 0.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
