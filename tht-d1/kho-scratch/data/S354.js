makeLesson('S354', {
  scripts: [
    [
      0,
      ['flag'],
      ['set', 'Điểm', 0],
      ['back', 'Ngày'],
      ['say', 'Chạm và giữ mốc vàng'],
      ['wait', 2],
      ['say', ''],
      ['send', 'Bắt đầu'],
    ],
    [
      0,
      ['receive', 'Bắt đầu'],
      ['reset'],
      [
        'repeat',
        10,
        [
          ['if', ['pressed'], [['add', 'Điểm', 1]]],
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
      ['send', 'Đích'],
    ],
    [1, ['click'], ['tell', 'Giữ cao và nhanh', 1.3]],
    [1, ['receive', 'Đích'], ['effect', 'COLOR', 45]],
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
    [0, -10],
    [100, 60],
  ],
  sizes: [27, 140],
  layers: [2, 1],
  round: {
    mode: 'sensor',
    target: 1,
    guide: 'Đếm số lần giữ tay rồi cộng độ cao nếu còn trong ba giây.',
    call: 'Giữ cao và nhanh',
    alt: 4,
  },
});
