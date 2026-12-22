sample('S253', {
  positions: [
    [-95, -30],
    [85, -30],
  ],
  notes: ['Bật và tắt ánh sáng theo từng lần bấm.', 'Cho biết khi nào em đọc được sách.'],
  scripts: [
    [0, ['flag'], ['back', 'Đêm'], ['tell', 'Bấm đèn giúp Cú nhé!', 1]],
    [
      0,
      ['click'],
      [
        'either',
        ['=', ['sky', 'number'], 2],
        [
          ['back', 'Ngày'],
          ['send', 'Sáng'],
        ],
        [
          ['back', 'Đêm'],
          ['tell', 'Ngủ ngon, Cú!', 1],
        ],
      ],
    ],
    [1, ['receive', 'Sáng'], ['tell', 'Đọc được rồi!', 1]],
  ],
  guide: [
    [0, 'Để phòng tối khi Cú vào thư viện.', 'Thư viện dùng phông Đêm.', 2],
    [0, 'Mời người chơi bật đèn cho Cú.', 'Lời mời hiện trong một giây.'],
    [
      1,
      'Dùng số phông nền để biết đèn đang tắt hay bật. Khi bật, báo cho Cú.',
      'Bấm lần đầu, phòng sáng lên.',
    ],
    [2, 'Cho Cú trả lời khi nhận tin Sáng.', 'Cú nói đã đọc được sách.'],
  ],
  score: [
    'Lúc đầu thư viện tối',
    'Bấm Đèn thì phòng sáng',
    'Cú báo đọc được sách',
    'Bấm lại thì phòng tối và có lời chúc',
  ],
  extra: [
    ['Đèn tự tắt', 'Đợi năm giây rồi chuyển về cảnh đêm.'],
    ['Đếm số lần đọc', 'Tăng bộ đếm mỗi khi Cú nhận tin Sáng.'],
  ],
  bugs: [
    {
      path: [1, 2, 2, 0],
      kind: 'omit',
      fix: 'Cú nói đã đọc được nhưng phòng tối. Thêm đổi phông Ngày trước tin Sáng.',
    },
  ],
});
