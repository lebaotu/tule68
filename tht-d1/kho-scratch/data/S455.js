makeLesson('S455', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy']],
    [
      0,
      ['key', 'space'],
      ['ask', 'Bắt đầu?'],
      ['set', 'Hạt', ['answer']],
      [
        'repeat',
        3,
        [
          ['use', 'Lưu', ['var', 'Hạt']],
          ['set', 'Hạt', ['×', 2, ['var', 'Hạt']]],
        ],
      ],
      ['send', 'Xong'],
    ],
    [0, ['def', 'Lưu', 'N'], ['push', ['param', 'N'], 'Dãy']],
    [1, ['receive', 'Xong'], ['say', ['item', 3, 'Dãy']]],
  ],
  vars: ['Hạt'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 4], kind: 'out' },
    { path: [1, 5], kind: 'message', wrong: ['send', 'Nghỉ'] },
  ],
  count: 2,
  tests: { list: '6,12,24', Hạt: '48', say: '24' },
  hint: 'Thêm thế hệ:Lặp bốn lần.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
