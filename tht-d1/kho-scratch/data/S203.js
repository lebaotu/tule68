makeLesson('S203', {
  scripts: [
    [0, ['flag'], ['set', 'Giây', 0]],
    [
      0,
      ['key', 'space'],
      ['ask', 'Số phút?'],
      ['set', 'Phút', ['answer']],
      [
        'repeat',
        ['var', 'Phút'],
        [
          ['add', 'Giây', 60],
          ['wait', 0.1],
        ],
      ],
      ['say', ['var', 'Giây']],
    ],
  ],
  vars: ['Giây', 'Phút'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 4, 2, 0], kind: 'variable', wrong: ['add', 'Phút', 60] }],
  count: 1,
  tests: { Giây: '360', Phút: '6' },
  hint: 'Đổi giờ:Nhân thêm 60.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
