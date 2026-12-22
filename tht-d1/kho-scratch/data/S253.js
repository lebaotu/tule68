makeLesson('S253', {
  scripts: [
    [0, ['flag'], ['wear', 'Một']],
    [
      0,
      ['key', 'space'],
      [
        'either',
        ['held', 'right arrow'],
        [
          ['wear', 'Hai'],
          ['say', 'Bật'],
        ],
        [['say', 'Tắt']],
      ],
      ['effect', 'COLOR', 45],
    ],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 3], kind: 'omit' }],
  count: 1,
  tests: { wear: '2', effect: '45', say: 'Bật' },
  hint: 'Thêm phím:Dùng mũi tên trái.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
