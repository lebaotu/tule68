lessons.S201 = {
  vars: ['Số quả', 'Tiền'],
  scripts: [
    [0, ['flag'], ['set', 'Số quả', 0], ['set', 'Tiền', 0], ['tell', 'Bấm cam để mua!', 1]],
    [
      0,
      ['click'],
      ['ask', 'Bạn mua mấy quả cam?'],
      ['set', 'Số quả', ['answer']],
      ['set', 'Tiền', ['×', ['var', 'Số quả'], fault(3, 2)]],
      ['say', ['join', ['var', 'Tiền'], ' nghìn đồng']],
    ],
  ],
  steps: [
    [
      0,
      0,
      4,
      'Tạo hai biến để ghi số quả và tiền tính theo nghìn đồng. Xóa số cũ đầu lượt.',
      'Bấm cờ xanh, cả hai ô đều hiện 0.',
    ],
    [
      1,
      0,
      3,
      'Hỏi số quả khi bấm vào nhân vật và lưu câu trả lời để dùng cho phép tính.',
      'Nhập 4 rồi nhấn Enter, Số quả hiện 4.',
    ],
    [1, 3, 4, 'Nhân số quả với đơn giá 3 để tính số nghìn đồng phải trả.', 'Mua 4 quả thì Tiền bằng 12.'],
    [1, 4, 5, 'Ghép đơn vị sau số tiền để khách không nhầm.', 'Thử 5 quả, Cam nói “15 nghìn đồng”.'],
  ],
  fix: 'Ở lệnh đặt Tiền của Cam, nhân với 2 làm mỗi quả rẻ hơn 1 nghìn đồng. Thay 2 bằng 3 trong phép nhân.',
  extra: [
    ['Bán thêm túi giá 1 nghìn đồng.', 'Cộng 1 sau phép nhân.'],
    ['Hỏi lại khi nhập số âm hoặc số lẻ.', 'Lặp câu hỏi đến khi câu trả lời là số nguyên không âm.'],
  ],
  score: [
    'Hai biến về 0 khi bắt đầu',
    'Ô hỏi nhận và lưu đúng số quả',
    'Nhập 4 được 12, nhập 5 được 15',
    'Lời nói có đơn vị nghìn đồng',
  ],
};
