makeLesson('S008', {
  scripts: [
    [0, ['flag'], ['set', 'Góc', 0], ['go', 100, 0], ['say', 'Bấm Chim sẻ']],
    [
      0,
      ['click'],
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
      ['say', 'Xong nửa vòng!'],
      ['send', 'Đích'],
    ],
    [2, ['click'], ['tell', 'Tính điểm mới từ góc. Mỗi nhịp tăng 10 độ tới nửa vòng.', 3]],
    [1, ['click'], ['tell', 'Bấm Chim sẻ', 1.3]],
    [
      1,
      ['receive', 'Đích'],
      ['effect', 'COLOR', 45],
      [
        'repeat',
        2,
        [
          ['grow', 6],
          ['wait', 0.15],
          ['grow', -6],
          ['wait', 0.15],
        ],
      ],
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
    [0, -10],
    [-167, -117],
    [0, -127],
  ],
  sizes: [27, 25, 20],
  layers: [3, 1, 2],
  round: {
    mode: 'click',
    target: 0,
    guide: 'Tính điểm mới từ góc. Mỗi nhịp tăng 10 độ tới nửa vòng.',
    call: 'Bay qua đỉnh cao',
    alt: 4,
  },
});
