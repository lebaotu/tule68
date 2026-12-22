makeLesson('S407', {
  scripts: [
    [0, ['flag'], ['set', 'Rộng', 4]],
    [
      0,
      ['key', 'space'],
      ['ask', 'Dài?'],
      ['set', 'Chu vi', ['×', 2, ['+', ['answer'], ['var', 'Rộng']]]],
      ['set', 'Diện tích', ['×', ['answer'], ['var', 'Rộng']]],
    ],
  ],
  vars: ['Rộng', 'Chu vi', 'Diện tích'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 4], kind: 'variable', wrong: ['set', 'Rộng', ['×', ['answer'], ['var', 'Rộng']]] }],
  count: 1,
  tests: { 'Chu vi': '20', 'Diện tích': '24' },
  hint: 'Vườn vuông:Dùng cùng số cho hai chiều.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
