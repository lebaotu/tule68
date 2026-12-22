makeLesson('S053', {
  scripts: [
    [0, ['flag'], ['wear', 'Một'], ['show'], ['say', 'Bấm Bạn đồng hành']],
    [0, ['click'], ['hide'], ['wait', 1], ['wear', 'Hai'], ['show'], ['say', 'Áo mới đây!']],
    [1, ['click'], ['tell', 'Bấm Bạn đồng hành', 1.3]],
  ],
  vars: [],
  lists: {},
  pen: false,
  music: false,
  bugs: [{ path: [1, 5], kind: 'omit' }],
  count: 1,
  tests: { visible: '1', wear: '2' },
  hint: 'Đổi chỗ:Di chuyển khi đang ẩn.',
  positions: [
    [0, -10],
    [-167, -117],
  ],
  sizes: [27, 25],
  layers: [2, 1],
  round: {
    mode: 'click',
    target: 0,
    guide: 'Ẩn bạn diễn trước, đổi áo trong lúc khuất rồi bước ra.',
    call: 'Áo nào sẽ hiện?',
    alt: 4,
  },
});
