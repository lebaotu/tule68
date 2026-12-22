makeLesson('S404', {
  scripts: [
    [0, ['flag'], ['say', 'Đo đường']],
    [
      0,
      ['key', 'space'],
      ['ask', 'Bao nhiêu cm?'],
      ['set', 'Cm', ['×', ['answer'], 1000]],
      ['set', 'Mét', ['/', ['var', 'Cm'], 100]],
      ['say', ['join', ['var', 'Mét'], 'm']],
    ],
  ],
  vars: ['Cm', 'Mét'],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 4], kind: 'variable', wrong: ['set', 'Cm', ['/', ['var', 'Cm'], 100]] }],
  count: 1,
  tests: { Cm: '6000', Mét: '60' },
  hint: 'Đổi tỉ lệ:Thay hệ số bằng biến.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
