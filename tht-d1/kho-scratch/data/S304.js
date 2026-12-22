makeLesson('S304', {
  scripts: [
    [0, ['flag'], ['set', 'Điểm', 0], ['wear', 'Một']],
    [
      0,
      ['key', 'space'],
      ['ask', 'Mã số?'],
      [
        'either',
        ['=', ['mod', ['answer'], 2], 0],
        [
          ['wear', 'Hai'],
          ['add', 'Điểm', 5],
        ],
        [['say', 'Thử lại']],
      ],
    ],
  ],
  vars: ['Điểm'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 3, 1], kind: 'condition', wrong: ['>', ['mod', ['answer'], 2], 0] }],
  count: 1,
  tests: { Điểm: '5', wear: '2' },
  hint: 'Mã mới:Chọn số chia hết cho ba.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
