makeLesson('S105', {
  scripts: [
    [0, ['flag'], ['set', 'Nốt', 60], ['say', 'Bấm Chim sẻ']],
    [
      0,
      ['click'],
      [
        'repeat',
        4,
        [
          ['note', ['var', 'Nốt'], 0.5],
          ['add', 'Nốt', 2],
        ],
      ],
      ['say', ['var', 'Nốt']],
      ['send', 'Đích'],
    ],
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
  vars: ['Nốt'],
  lists: {},
  pen: false,
  music: true,
  bugs: [{ path: [1, 2, 2, 1], kind: 'omit' }],
  count: 1,
  tests: { Nốt: '68', say: '68' },
  hint: 'Đi xuống:Trừ hai sau mỗi nốt.',
  positions: [
    [-30, 30],
    [-167, -117],
  ],
  sizes: [27, 25],
  layers: [2, 1],
  round: {
    mode: 'click',
    target: 0,
    guide: 'Chơi cao độ hiện tại rồi cộng 2 để nốt sau cao hơn.',
    call: 'Nghe bốn nốt lên',
    alt: 4,
  },
});
