lessons.S001 = {
  positions: [[-160, -80]],
  scripts: [
    [0, ['flag'], ['go', -160, -80], ['tell', 'Bấm tàu để rời đảo!', 1]],
    [0, ['click'], ['glide', 1, 140, -80], ['glide', 1, 140, fault(80, 0)], ['say', 'Đã cập bến!']],
  ],
  steps: [
    [
      0,
      0,
      3,
      'Đặt tàu ở góc dưới bên trái để mỗi chuyến có cùng điểm xuất phát.',
      'Bấm cờ xanh, kiểm tra x = −160 và y = −80.',
    ],
    [
      1,
      0,
      2,
      'Tạo một chồng lệnh mới. Giữ y không đổi để tàu đi ngang khi bấm vào nhân vật.',
      'Sau một giây, tàu ở bên phải và vẫn ngang hàng với điểm đầu.',
    ],
    [
      1,
      2,
      3,
      'Nối thêm đoạn lướt giữ nguyên x để tàu rẽ lên bến.',
      'Tàu dừng tại (140, 80), ngay trước lá cờ.',
    ],
    [
      1,
      3,
      4,
      'Thêm lời báo sau cùng để hành khách biết đã tới nơi.',
      'Tàu chỉ nói khi kết thúc cả hai đoạn.',
    ],
  ],
  fix: 'Ở lệnh lướt thứ hai của Tàu, y bằng 0 nên tàu dừng giữa sân. Đổi y từ 0 thành 80, giữ x bằng 140.',
  extra: [
    ['Cho tàu quay về.', 'Đảo thứ tự hai chặng và kết thúc tại điểm xuất phát.'],
    ['Cho đi vòng quanh đảo theo hình chữ nhật.', 'Thêm hai đỉnh với x bằng −160.'],
  ],
  score: [
    'Xuất phát đúng (−160, −80)',
    'Đi ngang đến (140, −80) trong một giây',
    'Rẽ lên và dừng tại (140, 80)',
    'Báo đã cập bến khi dừng',
  ],
};
