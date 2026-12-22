sample('S305', {
  positions: [
    [-165, 39],
    [-165, -48],
    [160, -6],
    [0, -134],
  ],
  sizes: [26, 28, 100, 100],
  layers: [2, 3, 1, 4],
  vars: ['Giây', 'Đang đua'],
  notes: [
    'Đi về đích theo hiệu lệnh. So kết quả với Rùa.',
    'Chạy đều đến vạch và dừng khi cuộc đua kết thúc.',
    '',
    'Giúp Thỏ tiến lên mỗi lần bấm.',
  ],
  scripts: [
    [
      0,
      ['flag'],
      ['set', 'Đang đua', 0],
      ['set', 'Giây', 0],
      ['go', -165, 39],
      ['say', 'Chuẩn bị…'],
      ['wait', 1],
      ['say', 'Chạy!'],
      ['reset'],
      ['set', 'Đang đua', 1],
      ['together', 'Xuất phát'],
    ],
    [1, ['flag'], ['go', -165, -48]],
    [
      1,
      ['receive', 'Xuất phát'],
      [
        'until',
        ['=', ['var', 'Đang đua'], 0],
        [
          ['wait', 0.2],
          [
            'if',
            ['=', ['var', 'Đang đua'], 1],
            [
              ['dx', 15],
              ['if', ['>', ['pos'], 143], [['set', 'Đang đua', 0]]],
            ],
          ],
        ],
      ],
    ],
    [3, ['click'], ['if', ['=', ['var', 'Đang đua'], 1], [['send', 'Bước']]]],
    [0, ['receive', 'Bước'], ['dx', 26]],
    [
      0,
      ['receive', 'Xuất phát'],
      [
        'until',
        ['hoặc', ['>', ['pos'], 143], ['=', ['var', 'Đang đua'], 0]],
        [
          ['set', 'Giây', ['/', ['round', ['×', ['timer'], 10]], 10]],
          ['if', ['held', 'right arrow'], [['dx', 5]]],
        ],
      ],
      ['set', 'Đang đua', 0],
      ['either', ['>', ['pos'], 143], [['say', 'Thỏ thắng!']], [['say', 'Rùa thắng! Thử lại nhé!']]],
    ],
  ],
  guide: [
    [0, 'Đưa Thỏ về làn trên. Xóa thời gian cũ và chờ một giây.', 'Thỏ báo chuẩn bị trước khi đua.', 6],
    [
      0,
      'Bật đồng hồ khi Thỏ hô chạy. Phát tin không chờ để hai bạn chạy cùng lúc.',
      'Đang đua chuyển thành 1.',
    ],
    [1, 'Cho Rùa trở về đầu làn dưới.', 'Hai bạn đứng thẳng hàng.'],
    [
      2,
      'Cứ 0,2 giây cho Rùa đi 15 bước nếu còn đua. Dừng khi tâm Rùa qua mép trái vạch.',
      'Đứng yên để Rùa tới đích trước.',
    ],
    [3, 'Chỉ gửi tin Bước khi đã xuất phát.', 'Bấm sớm không làm Thỏ đi trước.'],
    [4, 'Mỗi tin giúp Thỏ nhích sang phải 26 bước.', 'Bấm nút nhiều lần để chạy nhanh.'],
    [
      5,
      'Trong lúc đua, hiện thời gian đến phần mười giây. Giữ mũi tên phải cũng giúp Thỏ chạy.',
      'Thả phím thì Thỏ dừng.',
      2,
    ],
    [5, 'Khi một bạn tới vạch, khóa nút và báo người thắng.', 'Thử cả lượt thắng và lượt thua.'],
  ],
  score: [
    'Thỏ và Rùa xuất phát cùng vạch',
    'Bấm Chạy hoặc giữ mũi tên phải đều giúp Thỏ tiến',
    'Đồng hồ dừng khi có bạn tới đích',
    'Thỏ báo đúng người thắng ở cả hai lượt',
  ],
  extra: [
    ['Đường đua dài hơn', 'Dời vạch sang phải và đổi cả hai mốc so sánh.'],
    ['Kỷ lục của Thỏ', 'Lưu thời gian thấp nhất trong những lượt Thỏ thắng.'],
  ],
  bugs: [
    {
      path: [4, 2],
      kind: 'replace',
      wrong: ['dx', -26],
      fix: 'Bấm Chạy làm Thỏ lùi. Đổi lượng thay đổi x từ −26 thành 26.',
    },
    {
      path: [5, 4, 2, 0],
      kind: 'replace',
      wrong: ['say', 'Rùa thắng!'],
      fix: 'Khi x của Thỏ lớn hơn 143, sửa lời báo thành Thỏ thắng!',
    },
  ],
});
