makeLesson('S354', {
  scripts: [
    [0, ['flag'], ['set', 'Điểm', 0], ['back', 'Ngày']],
    [
      0,
      ['key', 'space'],
      ['reset'],
      [
        'repeat',
        10,
        [
          ['if', ['held', 'right arrow'], [['add', 'Điểm', 1]]],
          ['wait', 0.1],
        ],
      ],
      [
        'if',
        ['>', ['var', 'Điểm'], 5],
        [
          ['back', 'Đêm'],
          ['if', ['<', ['timer'], 3], [['add', 'Điểm', ['my']]]],
        ],
      ],
    ],
  ],
  vars: ['Điểm'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 4, 1], kind: 'condition', wrong: ['<', ['var', 'Điểm'], 5] }],
  count: 1,
  tests: { back: '2', Điểm: '70' },
  hint: 'Giới hạn thưởng:Chỉ cộng khi y dương.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
