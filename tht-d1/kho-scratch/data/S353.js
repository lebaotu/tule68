makeLesson('S353', {
  scripts: [
    [0, ['flag'], ['back', 'Ngày'], ['hide'], ['go', -175, 0]],
    [
      0,
      ['key', 'space'],
      [
        'repeat',
        6,
        [
          ['clone', '_myself_'],
          ['dx', 70],
        ],
      ],
      ['wait', 1],
      ['back', 'Đêm'],
      ['ask', 'Mấy bạn?'],
      ['if', ['=', ['answer'], 6], [['go', 0, 0], ['show'], ['say', 'Đúng']]],
    ],
    [0, ['start'], ['show'], ['wait', 1], ['remove']],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 6, 1], kind: 'condition', wrong: ['>', ['answer'], 6] }],
  count: 1,
  tests: { say: 'Đúng', clones: '0', back: '2' },
  hint: 'Tạo hai hàng:Đổi y sau ba bản sao.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
