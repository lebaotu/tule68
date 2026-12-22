lessons.S251 = {
  scripts: [
    [
      0,
      ['flag'],
      ['say', 'Di chuyển chuột lên hoặc xuống'],
      ['wait', 0.5],
      [
        'loop',
        [
          [
            'either',
            ['>', ['my'], fault(0, 100)],
            [
              ['effect', 'COLOR', 0],
              ['say', 'Nóng!'],
            ],
            [
              ['effect', 'COLOR', 65],
              ['say', 'Mát!'],
            ],
          ],
          ['wait', 0.1],
        ],
      ],
    ],
  ],
  steps: [
    [0, 0, 1, 'Bắt đầu bằng cờ xanh để đèn sẵn sàng mỗi lần thử.', 'Bấm cờ xanh và xem khối được kích hoạt.'],
    [0, 1, 2, 'Cho đèn nhắc cách điều khiển để người xem biết cần làm gì.', 'Đọc lời nhắc trên sân khấu.'],
    [
      0,
      2,
      3,
      'Chờ nửa giây trước khi đo để lời nhắc không biến mất ngay.',
      'Đếm một nhịp ngắn sau khi bấm cờ.',
    ],
    [
      0,
      3,
      4,
      'So sánh y của chuột với 0 liên tục để đổi màu và lời báo theo hai nửa sân khấu. Nghỉ giữa các lần đo.',
      'Di chuột qua lại gần vạch giữa. Phía trên báo nóng, phía dưới báo mát.',
    ],
  ],
  fix: 'Trong điều kiện của Đèn, ngưỡng 100 bỏ sót vùng từ y = 1 đến 100. Thay 100 bằng 0 để chia sân thành hai nửa.',
  extra: [
    ['Thêm vùng ấm ở giữa.', 'Dùng hai mốc −30 và 30.'],
    ['Đếm số lần chuyển từ mát sang nóng.', 'Nhớ trạng thái trước đó bằng một biến.'],
  ],
  score: [
    'Hiện lời nhắc khi bắt đầu',
    'Ở y = 50 đèn báo nóng',
    'Ở y = −50 đèn đổi màu và báo mát',
    'Đưa chuột lên lần nữa thấy đèn báo nóng',
  ],
};
