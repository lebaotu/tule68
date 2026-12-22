makeLesson('S057', {
  scripts: [
    [0, ['flag'], ['wear', 'Một'], ['go',0,0]],
    [
      0,
      ['key', 'space'],
      ['ask', 'Chọn số?'],
      [
        'either',
        ['>', ['answer'], 4],
        [
          ['say', 'Lên núi'],
          ['dy', 90],
          ['wear', 'Hai'],
        ],
        [
          ['dy', -90],
          ['say', 'Xuống biển'],
        ],
      ],
    ],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 3, 1], kind: 'condition', wrong: ['<', ['answer'], 4] }],
  count: 1,
  tests: { y: '90', say: 'Lên_núi' },
  hint: 'Ngã ba:Thêm lựa chọn bằng 5.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
