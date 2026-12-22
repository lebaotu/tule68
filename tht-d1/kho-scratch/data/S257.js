makeLesson('S257', {
  scripts: [
    [0, ['flag'], ['set', 'Bán kính', 130]],
    [
      0,
      ['key', 'space'],
      ['set', 'Bình phương', ['+', ['×', ['mx'], ['mx']], ['×', ['my'], ['my']]]],
      [
        'either',
        ['<', ['var', 'Bình phương'], ['×', ['var', 'Bán kính'], ['var', 'Bán kính']]],
        [['say', 'Trong']],
        [['say', 'Ngoài']],
      ],
    ],
  ],
  vars: ['Bán kính', 'Bình phương'],
  lists: {},
  pen: false,
  music: false,
  bugs: [
    {
      path: [1, 3, 1],
      kind: 'condition',
      wrong: ['>', ['var', 'Bình phương'], ['×', ['var', 'Bán kính'], ['var', 'Bán kính']]],
    },
  ],
  count: 1,
  tests: { 'Bình phương': '13600', say: 'Trong' },
  hint: 'Đổi tâm:Trừ tọa độ tâm trước khi bình phương.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
