makeLesson('S255', {
  scripts: [
    [0, ['flag'], ['set', 'Nhịp', 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        5,
        [
          ['wait', 0.2],
          ['if', ['held', 'right arrow'], [['add', 'Nhịp', 1]]],
        ],
      ],
      ['say', ['var', 'Nhịp']],
    ],
  ],
  vars: ['Nhịp'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2], kind: 'out' }],
  count: 1,
  tests: { Nhịp: '5', say: '5' },
  hint: 'Tính tỉ lệ:Chia số lần giữ cho 5.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
