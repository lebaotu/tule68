makeLesson('S052', {
  scripts: [
    [0, ['flag'], ['back', 'Ngày'], ['say', 'Chào ngày mới']],
    [0, ['key', 'space'], ['back', 'Đêm'], ['wait', 0.5], ['say', 'Ngủ ngon']],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 2], kind: 'omit' }],
  count: 1,
  tests: { back: '2', say: 'Ngủ_ngon' },
  hint: 'Đón bình minh:Đợi rồi đổi về Ngày.',
  positions: [
    [0, 0],
    [100, 60],
  ],
});
