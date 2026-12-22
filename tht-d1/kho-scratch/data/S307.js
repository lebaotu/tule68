makeLesson('S307', {
  scripts: [
    [0, ['flag'], ['set', 'Điểm', 0]],
    [
      0,
      ['key', 'space'],
      ['go', ['mx'], ['my']],
      [
        'if',
        ['color', '#ff3366'],
        [
          ['add', 'Điểm', 2],
          [
            'if',
            ['held', 'right arrow'],
            [
              ['wear', 'Hai'],
              ['add', 'Điểm', 3],
            ],
          ],
        ],
      ],
      ['say', ['var', 'Điểm']],
    ],
  ],
  vars: ['Điểm'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3, 2, 1, 2, 1], kind: 'omit' },
    { path: [1, 4], kind: 'omit' },
  ],
  count: 2,
  tests: { Điểm: '5', say: '5' },
  hint: 'Nhân đôi:Đổi thưởng thành phép nhân.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
