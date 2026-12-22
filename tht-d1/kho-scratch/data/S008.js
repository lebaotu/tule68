makeLesson('S008', {
  scripts: [
    [0, ['flag'], ['set', 'Góc', 0], ['go', 100, 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        18,
        [
          ['go', ['×', 100, ['math', 'cos', ['var', 'Góc']]], ['×', 100, ['math', 'sin', ['var', 'Góc']]]],
          ['wait', 0.1],
          ['add', 'Góc', 10],
        ],
      ],
      ['go', -100, 0],
    ],
  ],
  vars: ['Góc'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 2], kind: 'out' },
    { path: [1, 3], kind: 'omit' },
  ],
  count: 2,
  tests: { x: '-100', Góc: '180', y: '0' },
  hint: 'Quay trọn:Tăng số lần và đổi điểm cuối.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
