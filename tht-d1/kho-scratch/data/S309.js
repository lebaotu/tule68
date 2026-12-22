makeLesson('S309', {
  scripts: [
    [0, ['flag'], ['set', 'Điểm', 0]],
    [
      0,
      ['key', 'space'],
      ['go', ['-', 0, ['mx']], ['my']],
      [
        'if',
        ['touch', 'Bạn đồng hành'],
        [
          ['add', 'Điểm', 2],
          ['send', 'Vui'],
        ],
      ],
      ['say', ['var', 'Điểm']],
    ],
    [1, ['flag'], ['go', -100, 60]],
    [1, ['receive', 'Vui'], ['dy', 50]],
  ],
  vars: ['Điểm'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    { path: [1, 4], kind: 'omit' },
    { path: [3, 2], kind: 'omit' },
  ],
  count: 2,
  tests: { x: '-100', Điểm: '2', say: '2', otherY: '110' },
  hint: 'Đối xứng tâm:Đổi dấu cả hai trục.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
