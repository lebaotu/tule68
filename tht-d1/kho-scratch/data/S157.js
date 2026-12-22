makeLesson('S157', {
  scripts: [
    [0, ['flag'], ['clear'], ['go', -110, 60]],
    [0, ['key', 'space'], ['use', 'Khung', 70], ['dx', 120], ['use', 'Khung', 90]],
    [
      0,
      ['def', 'Khung', 'Dài'],
      ['down'],
      [
        'repeat',
        4,
        [
          ['move', ['param', 'Dài']],
          ['turn', 90],
        ],
      ],
      ['up'],
    ],
  ],
  vars: [],
  lists: {},
  pen: true,
  music: false,
  bugs: [{ path: [1, 4], kind: 'omit' }],
  count: 1,
  tests: { lines: '8', x: '10' },
  hint: 'Ô thứ ba:Giảm kích cỡ mỗi ô.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
