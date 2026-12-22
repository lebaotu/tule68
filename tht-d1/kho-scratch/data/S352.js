sample('S352', {
  positions: [
    [-160, -60],
    [0, -45],
    [156, 48],
  ],
  sizes: [31, 100, 100],
  vars: ['Điểm'],
  notes: [
    'Chỉ sang tầng đêm khi đã qua cửa đầu.',
    'Cho An qua khi trời sáng.',
    'Kiểm tra xem An đã qua cửa ngày chưa.',
  ],
  scripts: [
    [
      0,
      ['flag'],
      ['set', 'Điểm', 0],
      ['back', 'Ngày'],
      ['go', -160, -60],
      ['wear', 'Một'],
      ['say', 'Tìm cửa mặt trời nhé!'],
    ],
    [1, ['flag'], ['wear', 'Một']],
    [2, ['flag'], ['wear', 'Một']],
    [
      1,
      ['click'],
      [
        'either',
        ['=', ['var', 'Điểm'], 0],
        [
          ['wear', 'Hai'],
          ['send', 'Qua ngày'],
        ],
        [['tell', 'Cửa này đã mở!', 1]],
      ],
    ],
    [
      0,
      ['receive', 'Qua ngày'],
      ['glide', 0.7, -84, -46],
      ['back', 'Đêm'],
      ['add', 'Điểm', 1],
      ['say', 'Tìm cửa trăng nào!'],
    ],
    [
      2,
      ['click'],
      [
        'either',
        ['=', ['var', 'Điểm'], 1],
        [
          ['add', 'Điểm', 1],
          ['wear', 'Hai'],
          ['send', 'Qua đêm'],
        ],
        [
          [
            'either',
            ['=', ['var', 'Điểm'], 0],
            [['tell', 'Hãy mở cửa mặt trời trước!', 1]],
            [['tell', 'Em đã qua cả hai cửa!', 1]],
          ],
        ],
      ],
    ],
    [0, ['receive', 'Qua đêm'], ['glide', 0.8, 66, 38], ['wear', 'Ba'], ['say', 'Đủ hai điểm rồi!']],
  ],
  guide: [
    [0, 'Đưa An về góc trái dưới trời sáng.', 'Điểm về 0, An nhắc tìm mặt trời.'],
    [1, 'Đóng cửa mặt trời khi bấm cờ.', 'Cửa có hình tròn vàng.'],
    [2, 'Đặt cửa trăng về dáng ban đầu.', 'Không cửa nào có dấu đúng.'],
    [3, 'Chỉ mở cửa đầu khi chưa có điểm. Báo nếu em bấm lại.', 'Bấm hai lần vẫn chỉ có một điểm.'],
    [4, 'Cho An đi đến cửa rồi chuyển sang đêm.', 'An nhắc tìm mặt trăng.'],
    [
      5,
      'Kiểm tra điểm trước khi mở cửa trăng. Nhắc người đến sớm hoặc đã đi qua.',
      'Thử cửa trăng trước, điểm vẫn bằng 0.',
    ],
    [6, 'Đưa An lên cao để mừng chiến thắng.', 'Hai cửa đều hiện dấu đúng.'],
  ],
  score: [
    'Bấm cửa trăng trước có lời nhắc',
    'Cửa ngày mở, trời tối và em có 1 điểm',
    'Mỗi cửa chỉ cho điểm một lần',
    'An đến cửa trăng và báo đủ 2 điểm',
  ],
  extra: [
    ['Cầu thang lên tầng đêm', 'Chia lần lướt thứ hai thành ba bậc đi lên.'],
    ['Thưởng đi đúng thứ tự', 'Đếm số lần chọn nhầm, khen riêng lượt không sai.'],
  ],
  bugs: [
    { path: [4, 3], kind: 'omit', fix: 'Trời còn sáng. Đổi phông sang Đêm sau khi An lướt đến cửa ngày.' },
    {
      path: [5, 2, 2, 0],
      kind: 'omit',
      fix: 'Em chỉ được một điểm. Cộng 1 vào Điểm trước khi đổi dáng cửa trăng.',
    },
  ],
});
