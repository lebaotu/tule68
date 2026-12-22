makeLesson('S154', {
  scripts: [
    [0, ['flag'], ['clear'], ['go', -90, 70], ['say', 'Bấm Bút vẽ'], ['width', 5]],
    [0, ['click'], ['down'], ['dx', 180], ['go', -90, -70], ['dx', 180], ['up'], ['say', 'Đã viết chữ Z!']],
    [1, ['click'], ['tell', 'Bấm Bút vẽ', 1.3]],
  ],
  vars: [],
  lists: {},
  pen: true,
  music: false,
  bugs: [{ path: [1, 4], kind: 'omit' }],
  count: 1,
  tests: { lines: '3', y: '-70' },
  hint: 'Viết N:Đổi đoạn ngang thành dọc.',
  positions: [
    [0, -10],
    [-167, -117],
  ],
  sizes: [27, 25],
  layers: [2, 1],
  round: {
    mode: 'click',
    target: 0,
    guide: 'Kẻ ngang sang phải, chéo xuống trái rồi ngang sang phải lần nữa.',
    call: 'Kẻ đúng chữ Z',
    alt: 4,
  },
});
