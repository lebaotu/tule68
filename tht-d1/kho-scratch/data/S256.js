makeLesson('S256', {
  scripts: [
    [
      0,
      ['flag'],
      ['set', 'Cổng', 0],
      ['wear', 'Một'],
      ['say', 'Chạm và giữ mốc vàng'],
      ['wait', 2],
      ['say', ''],
      ['send', 'Bắt đầu'],
    ],
    [
      0,
      ['receive', 'Bắt đầu'],
      [
        'if',
        ['>', ['mx'], 0],
        [
          [
            'if',
            ['>', ['my'], 0],
            [
              ['set', 'Cổng', 1],
              ['wear', 'Hai'],
            ],
          ],
        ],
      ],
      ['say', ['var', 'Cổng']],
      ['send', 'Đích'],
    ],
    [1, ['click'], ['tell', 'Chọn góc phải trên', 1.3]],
    [1, ['receive', 'Đích'], ['effect', 'COLOR', 45]],
  ],
  vars: ['Cổng'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2, 1], kind: 'condition', wrong: ['<', ['mx'], 0] }],
  count: 1,
  tests: { wear: '2', Cổng: '1' },
  hint: 'Bốn góc:Thêm ba trường hợp còn lại.',
  positions: [
    [0, -10],
    [100, 60],
  ],
  sizes: [27, 140],
  layers: [2, 1],
  round: {
    mode: 'sensor',
    target: 1,
    guide: 'Qua được cửa ngang mới kiểm tra tiếp độ cao. Cả hai phải dương.',
    call: 'Chọn góc phải trên',
    alt: 4,
  },
});
