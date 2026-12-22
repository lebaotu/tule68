makeLesson('S408', {
  scripts: [
    [0, ['flag'], ['wipe', 'Dãy'], ['set', 'Giấy', 0], ['say', 'Bấm Rô-bốt']],
    [
      0,
      ['click'],
      ['push', 'Giấy', 'Dãy'],
      ['push', 'Nhựa', 'Dãy'],
      ['push', 'Giấy', 'Dãy'],
      [
        'repeat',
        3,
        [
          ['if', ['=', ['item', 1, 'Dãy'], 'Giấy'], [['add', 'Giấy', 1]]],
          ['del', 1, 'Dãy'],
        ],
      ],
      ['say', ['var', 'Giấy']],
      ['send', 'Đích'],
    ],
    [2, ['click'], ['tell', 'Xem vật đầu danh sách, chỉ đếm giấy rồi bỏ vật đã xét.', 3]],
    [1, ['click'], ['tell', 'Bấm Rô-bốt', 1.3]],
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
  vars: ['Giấy'],
  lists: { Dãy: [] },
  pen: false,
  music: false,
  bugs: [
    { path: [1, 5, 2, 0, 1], kind: 'condition', wrong: ['>', ['item', 1, 'Dãy'], 'Giấy'] },
    { path: [1, 6], kind: 'omit' },
  ],
  count: 2,
  tests: { Giấy: '2', say: '2' },
  hint: 'Đếm nhựa:Thêm nhánh còn lại.',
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
    guide: 'Xem vật đầu danh sách, chỉ đếm giấy rồi bỏ vật đã xét.',
    call: 'Tìm đúng hộp giấy',
    alt: 4,
  },
});
