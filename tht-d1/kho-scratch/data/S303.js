makeLesson('S303', {
  scripts: [
    [0, ['flag'], ['dir',90], ['go', -150, 0]],
    [
      0,
      ['key', 'space'],
      ['glide', 1, ['mx'], ['my']],
      [
        'either',
        ['touch', 'Bạn đồng hành'],
        [
          ['say', 'Thắng'],
          ['wear', 'Hai'],
        ],
        [['say', 'Thử lại']],
      ],
      ['turn', 30],
    ],
    [1, ['flag'], ['dir',90], ['go', 100, 60]],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 4], kind: 'omit' }],
  count: 1,
  tests: { say: 'Thắng', dir: '120', wear: '2' },
  hint: 'Bạn di chuyển:Thay điểm hẹn.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
