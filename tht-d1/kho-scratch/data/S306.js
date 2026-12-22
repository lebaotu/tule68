makeLesson('S306', {
  scripts: [
    [0, ['flag'], ['wear', 'Một']],
    [
      0,
      ['key', 'space'],
      ['set', 'Lệch', ['math', 'abs', ['-', ['mx'], 100]]],
      [
        'either',
        ['<', ['var', 'Lệch'], 20],
        [
          ['wear', 'Hai'],
          ['say', 'Trúng'],
        ],
        [['say', 'Xa']],
      ],
      ['x', ['mx']],
    ],
  ],
  vars: ['Lệch'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 3, 1], kind: 'condition', wrong: ['>', ['var', 'Lệch'], 20] },
    { path: [1, 4], kind: 'omit' },
  ],
  count: 2,
  tests: { Lệch: '0', wear: '2', x: '100' },
  hint: 'Thêm trục y:Cộng độ lệch hai trục.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
