makeLesson('S403', {
  scripts: [
    [0, ['flag'], ['set', 'Nước', 10], ['say', 'Bấm Mầm cây'], ['set', 'Ngày', 0]],
    [
      0,
      ['click'],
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
    [1, ['click'], ['tell', 'Bấm Mầm cây', 1.3]],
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
    [0, -10],
    [-167, -117],
  ],
  sizes: [27, 25],
  layers: [2, 1],
  round: {
    mode: 'click',
    target: 0,
    guide: 'Mỗi ngày trừ hai lít rồi tăng bộ đếm ngày một lần.',
    call: 'Tưới cây ba ngày',
    alt: 4,
  },
});
