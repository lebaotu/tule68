makeLesson('S458', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy']],
    [
      0,
      ['key', 'space'],
      ['push', 1, 'Dãy'],
      ['push', 2, 'Dãy'],
      ['set', 'I', ['length', 'Dãy']],
      [
        'repeat',
        2,
        [
          ['use', 'Sao', ['var', 'I']],
          ['add', 'I', -1],
        ],
      ],
      ['send', 'Xem'],
    ],
    [0, ['def', 'Sao', 'K'], ['push', ['item', ['param', 'K'], 'Dãy'], 'Dãy']],
    [1, ['receive', 'Xem'], ['say', ['length', 'Dãy']]],
  ],
  vars: ['I'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 5], kind: 'out' },
    { path: [1, 6], kind: 'message', wrong: ['send', 'Nghỉ'] },
  ],
  count: 2,
  tests: { I: '0', list: '1,2,2,1', say: '4' },
  hint: 'Thêm số 3:Lặp theo độ dài ban đầu.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
