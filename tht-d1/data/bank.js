/* ===== Ngân hàng 150 kịch bản Tin học trẻ Bảng D1 (50 Dễ · 50 Trung bình · 50 Nâng cao) =====
 * Tác giả: Lê Bảo Tú – Giáo viên Tin học – Trường Tiểu học Huỳnh Ngọc Huệ
 * Nhân vật, phông nền và âm thanh theo giấy phép CC BY-SA 2.0 (Scratch Foundation) kết hợp hình tự vẽ.
 */
(function (global) {
  'use strict';
  const D1_BANK = [
  {
    "code": "D1-E01",
    "title": "MÈO HÁI HOA XUÂN",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Mùa xuân về trên khu vườn trường ngập tràn sắc hoa. Em hãy lập trình để chú mèo Scratch dạo chơi quanh vườn và thu hoạch những bông hoa tươi thắm tặng thầy cô nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Nhân vật người chơi điều khiển",
        "x": -150,
        "y": -90,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Mục tiêu xuất hiện ngẫu nhiên",
        "x": 110,
        "y": 40,
        "size": 80,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      },
      {
        "name": "Bầu trời xanh",
        "assetKey": "bluesky"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Mèo Scratch ở vị trí (-150, -90), đặt biến Điểm = 0 và biến Thời gian = 45 giây.",
      "Dùng 4 phím mũi tên (Lên, Xuống, Trái, Phải) để điều khiển Mèo Scratch di chuyển khắp khu vườn, đổi trang phục bước đi tự nhiên.",
      "Mỗi khi Mèo Scratch chạm Bông hoa, phát âm thanh vui, tăng Điểm thêm 1 và Bông hoa chuyển đến vị trí ngẫu nhiên mới trên sân khấu.",
      "Đồng hồ Thời gian đếm ngược từng giây từ 45 về 0; khi hết giờ, Mèo Scratch nói lời chúc mừng kèm số hoa hái được và dừng chương trình."
    ],
    "part2": [
      "Thêm hiệu ứng đổi màu sắc hoặc kích thước cho Bông hoa mỗi lần xuất hiện mới.",
      "Thêm nhân vật Cánh bướm bay lượn trang trí trên sân khấu để khung cảnh thêm sinh động.",
      "Thêm nút Chơi lại xuất hiện khi hết giờ để người chơi bắt đầu lượt mới nhanh chóng."
    ],
    "rubric": [
      {
        "criteria": "Thiết lập sân khấu, Mèo Scratch, Bông hoa và khởi tạo biến Điểm, Thời gian đúng chuẩn",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch di chuyển 4 hướng mượt mà, có đổi trang phục",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm Bông hoa tăng Điểm, phát âm thanh và đổi vị trí ngẫu nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược Thời gian và thông báo kết quả khi kết thúc",
        "maxPoints": 1.5
      },
      {
        "criteria": "Phần mở rộng sáng tạo (hiệu ứng, trang trí hoặc nút chơi lại)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục hài hòa, chương trình chạy ổn định không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Tự thiết kế hoặc phối màu Bông hoa và khu vườn hài hòa, tươi sáng.",
      "Có thêm hiệu ứng chuyển động trang trí (bướm bay, mây trôi) nhẹ nhàng.",
      "Thông báo kết thúc khích lệ, thân thiện với lứa tuổi tiểu học."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Mèo Scratch dùng vòng lặp liên tục kiểm tra 4 phím mũi tên và đổi trang phục. Bông hoa kiểm tra 'đang chạm Mèo Scratch' để cộng điểm, phát âm thanh pop và đi tới vị trí ngẫu nhiên. Sân khấu đếm ngược 45 lần đợi 1 giây rồi phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E01-1.svg",
      "end": "assets/minh-hoa/D1-E01-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E02",
    "title": "CHÚ ONG TÌM MẬT",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Buổi sáng nắng đẹp, chú ong chăm chỉ rời tổ đi tìm những bông hoa thơm ngát để góp mật ngọt cho đàn. Em hãy giúp chú ong hoàn thành chuyến bay thu mật thật vui tươi.",
    "sprites": [
      {
        "name": "Chú ong",
        "assetKey": "bee",
        "role": "Nhân vật người chơi điều khiển",
        "x": -160,
        "y": 0,
        "size": 80,
        "needSprite3": false
      },
      {
        "name": "Bông hoa mật",
        "assetKey": "flower",
        "role": "Bông hoa chứa mật xuất hiện ngẫu nhiên",
        "x": 120,
        "y": 60,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Đám mây",
        "assetKey": "cloud",
        "role": "Trang trí bay nhẹ phía trên",
        "x": 0,
        "y": 125,
        "size": 70,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Đồng cỏ xanh mát",
        "assetKey": "meadow"
      }
    ],
    "part1": [
      "Khi bắt đầu, Chú ong đứng ở góc trái sân khấu, biến Số giọt mật = 0 và đặt mục tiêu thu đủ 10 giọt mật.",
      "Điều khiển Chú ong bay theo 4 hướng bằng các phím mũi tên, tự xoay hướng nhìn trái – phải hợp lý.",
      "Khi Chú ong chạm Bông hoa mật, cộng 1 vào Số giọt mật, phát âm thanh và đưa Bông hoa mật tới vị trí ngẫu nhiên mới.",
      "Khi Số giọt mật đạt 10, Chú ong nói lời vui mừng báo tin đã đủ mật về tổ rồi dừng chương trình."
    ],
    "part2": [
      "Thêm đồng hồ đo thời gian hoàn thành 10 giọt mật để thử thách tốc độ.",
      "Thêm hiệu ứng cánh hoa xoay nhẹ hoặc phóng to nhỏ khi Chú ong đến gần.",
      "Chuyển sang phông nền mới chúc mừng khi hoàn thành nhiệm vụ."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Chú ong, Bông hoa mật và biến Số giọt mật",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chú ong bay 4 hướng theo phím mũi tên đúng hướng nhìn",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm hoa tăng giọt mật và di chuyển hoa đến vị trí ngẫu nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra điều kiện đạt 10 giọt mật và thông báo chiến thắng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Thực hiện mở rộng sáng tạo (đồng hồ, hiệu ứng hoặc phông nền thắng)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Chuyển động ong bay kết hợp đám mây trôi tạo cảm giác không gian mở.",
      "Hiển thị thời gian hoàn thành hoặc xếp hạng huy hiệu ong chăm chỉ.",
      "Kịch bản gọn gàng, đặt tên biến rõ ràng bằng tiếng Việt."
    ],
    "answerGuide": "Biến: Điểm (Số giọt mật), Thời gian. Chú ong đặt kiểu xoay trái-phải, kiểm tra 4 phím mũi tên. Bông hoa mật chờ chạm Chú ong thì cộng 1 điểm, phát âm thanh, chuyển vị trí ngẫu nhiên; khi Điểm >= 10 thì phát tin Chiến thắng.",
    "params": {
      "targetScore": 10,
      "timeLimit": 50,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E02-1.svg",
      "end": "assets/minh-hoa/D1-E02-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E03",
    "title": "GIỎ ĐÓN SAO ĐÊM",
    "topic": "Khoa học & Vũ trụ",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Đêm trung thu bầu trời trong vắt, những ngôi sao lấp lánh khẽ rơi xuống khu vườn nhỏ. Em hãy lập trình điều khiển chiếc giỏ hứng thật nhiều ngôi sao ước nguyện nhé.",
    "sprites": [
      {
        "name": "Chiếc giỏ",
        "assetKey": "bowl",
        "role": "Hứng ngôi sao ở cạnh dưới sân khấu",
        "x": 0,
        "y": -135,
        "size": 95,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Rơi từ cạnh trên xuống",
        "x": 0,
        "y": 155,
        "size": 75,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Chiếc giỏ ở vị trí (0, -135), biến Điểm = 0 và Thời gian = 40 giây.",
      "Dùng phím mũi tên Trái và Phải để di chuyển Chiếc giỏ ngang theo cạnh dưới màn hình, không vượt ra ngoài biên.",
      "Ngôi sao xuất hiện ở vị trí X ngẫu nhiên trên cạnh trên (Y = 160) và rơi thẳng xuống đều đặn.",
      "Nếu Ngôi sao chạm Chiếc giỏ thì tăng Điểm thêm 1, phát âm thanh vui rồi quay lại rơi từ trên xuống; nếu chạm cạnh dưới thì quay lại trên đỉnh mà không cộng điểm."
    ],
    "part2": [
      "Thêm đồng hồ đếm ngược 40 giây và thông báo tổng số sao hứng được khi hết giờ.",
      "Tăng nhẹ tốc độ rơi của Ngôi sao sau mỗi 5 điểm để tăng phần hấp dẫn.",
      "Thêm hiệu ứng đổi màu lung linh cho Ngôi sao khi rơi."
    ],
    "rubric": [
      {
        "criteria": "Bố trí sân khấu sao đêm, Chiếc giỏ, Ngôi sao và khởi tạo biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chiếc giỏ di chuyển trái – phải mượt, giữ đúng cạnh dưới",
        "maxPoints": 2.0
      },
      {
        "criteria": "Lập trình Ngôi sao rơi từ vị trí X ngẫu nhiên và xử lý chạm giỏ/cạnh dưới",
        "maxPoints": 2.5
      },
      {
        "criteria": "Đếm ngược thời gian và thông báo kết quả rõ ràng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành tính năng mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Thẩm mỹ đẹp mắt, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Màu sắc ngôi sao nổi bật trên nền trời đêm, có hiệu ứng lấp lánh.",
      "Tốc độ rơi thay đổi hợp lý giúp học sinh tiểu học dễ làm quen rồi hào hứng hơn.",
      "Có lời chúc ý nghĩa khi kết thúc lượt chơi."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Chiếc giỏ di chuyển theo phím mũi tên trái/phải. Ngôi sao đi tới (ngẫu nhiên -200 đến 200, 160), lặp giảm y một lượng -5; nếu chạm Chiếc giỏ thì tăng Điểm, phát âm thanh, quay lên đỉnh; nếu y < -165 cũng quay lên đỉnh.",
    "params": {
      "targetScore": 15,
      "timeLimit": 40,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E03-1.svg",
      "end": "assets/minh-hoa/D1-E03-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E04",
    "title": "MÈO ĐÓN GIỌT NƯỚC",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Nước sạch là nguồn tài nguyên quý giá giúp cây cối xanh tươi. Em hãy viết chương trình để chú mèo Scratch cầm chiếc chậu đón những giọt nước mưa trong lành tưới cho vườn hoa.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Nhân vật di chuyển đón nước",
        "x": 0,
        "y": -120,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Giọt nước",
        "assetKey": "water",
        "role": "Rơi từ đám mây trên cao",
        "x": 40,
        "y": 150,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Đám mây",
        "assetKey": "cloud",
        "role": "Trôi qua lại phía trên",
        "x": 0,
        "y": 145,
        "size": 85,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời xanh",
        "assetKey": "bluesky"
      },
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      }
    ],
    "part1": [
      "Khi bắt đầu, đặt Mèo Scratch ở (0, -120), Điểm = 0 và đặt mục tiêu hứng được 12 giọt nước.",
      "Dùng hai phím mũi tên Trái, Phải để điều khiển Mèo Scratch chạy qua lại phía dưới sân khấu.",
      "Giọt nước xuất hiện từ phía trên ở tọa độ X ngẫu nhiên và rơi đều xuống mặt đất.",
      "Khi Mèo Scratch hứng được Giọt nước thì tăng Điểm thêm 1, phát âm thanh và giọt nước mới tiếp tục rơi; đủ 12 điểm thì chuyển sang phông nền Khu vườn hoa lá nở rộ."
    ],
    "part2": [
      "Cho Đám mây tự động trôi qua lại và Giọt nước xuất phát đúng từ vị trí của Đám mây.",
      "Thêm thông điệp tiết kiệm nước sạch khi kết thúc chương trình.",
      "Bổ sung nút Bắt đầu trên màn hình mở đầu."
    ],
    "rubric": [
      {
        "criteria": "Thiết lập sân khấu, nhân vật và khởi tạo biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch di chuyển trái – phải linh hoạt",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý Giọt nước rơi, chạm Mèo Scratch cộng điểm và lặp lại",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển phông nền Khu vườn hoa lá và thông báo khi đủ 12 điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Thực hiện các gợi ý mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Trình bày sạch đẹp, giàu ý nghĩa giáo dục",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Giọt nước rơi từ đúng vị trí đám mây tạo cảm giác tự nhiên.",
      "Thông điệp bảo vệ nguồn nước sạch rõ ràng, gần gũi với học sinh.",
      "Mèo Scratch đổi trang phục sinh động khi di chuyển."
    ],
    "answerGuide": "Biến: Điểm. Mèo Scratch di chuyển trái/phải theo phím mũi tên. Giọt nước rơi từ trên xuống, chạm Mèo Scratch cộng 1 điểm và phát âm thanh pop; khi Điểm = 12 đổi phông nền sang Khu vườn hoa lá và nói lời chúc mừng.",
    "params": {
      "targetScore": 12,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E04-1.svg",
      "end": "assets/minh-hoa/D1-E04-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E05",
    "title": "ĐỐ VUI BẢNG CỬU CHƯƠNG",
    "topic": "Học tập & Đố vui",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Để giúp các bạn lớp 3 ôn tập phép nhân thật nhanh và vui, em hãy tạo phần mềm đố vui cùng chú mèo Scratch đóng vai người dẫn chương trình thân thiện.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Người dẫn chương trình đặt câu hỏi",
        "x": -120,
        "y": -60,
        "size": 90,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Vật trang trí bên cạnh bảng",
        "x": 130,
        "y": -70,
        "size": 85,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, Mèo Scratch chào người chơi, đặt Điểm = 0 và giới thiệu bài ôn tập gồm 5 câu hỏi phép nhân.",
      "Ở mỗi câu hỏi, chương trình chọn ngẫu nhiên hai số a từ 2 đến 9 và b từ 2 đến 9, rồi hỏi: 'a × b bằng bao nhiêu?'.",
      "Kiểm tra câu trả lời của học sinh: nếu đúng thì tăng Điểm thêm 2, Mèo Scratch khen ngợi và phát âm thanh vui; nếu sai thì báo kết quả đúng để bạn ghi nhớ.",
      "Sau đủ 5 câu hỏi, Mèo Scratch tổng kết số điểm đạt được trên thang 10 và nói lời động viên."
    ],
    "part2": [
      "Cho người học nhập tên ở đầu chương trình để Mèo Scratch gọi tên thân mật khi khen ngợi.",
      "Thêm nút Chơi lại để luyện thêm lượt mới với các phép tính ngẫu nhiên khác.",
      "Đổi trang phục hoặc bật hiệu ứng vỗ tay khi đạt trọn 10/10 điểm."
    ],
    "rubric": [
      {
        "criteria": "Thiết kế giao diện phòng học, Mèo Scratch giới thiệu rõ ràng và khởi tạo biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Sinh ngẫu nhiên 5 phép nhân trong bảng cửu chương và đặt câu hỏi đúng cú pháp",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đúng/sai, cộng điểm chính xác và phản hồi kết quả đúng khi sai",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tổng kết điểm sau 5 câu hỏi và dừng chương trình gọn gàng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Thực hiện mở rộng sáng tạo (gọi tên, chơi lại, hiệu ứng)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục rõ chữ, dễ đọc với học sinh tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Cá nhân hóa lời chào theo tên học sinh.",
      "Biểu cảm Mèo Scratch đổi mới theo kết quả đúng hay sai.",
      "Có thêm lựa chọn phép cộng hoặc phép nhân."
    ],
    "answerGuide": "Biến: Điểm, a, b, Kết quả. Lặp 5 lần: đặt a = ngẫu nhiên 2..9, b = ngẫu nhiên 2..9, Kết quả = a*b; Hỏi ghép chuỗi (a, ' × ', b, ' = ?') và đợi; Nếu Trả lời = Kết quả thì cộng 2 điểm và khen, không thì báo đáp án đúng.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 5,
      "quizMode": "mul"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E05-1.svg",
      "end": "assets/minh-hoa/D1-E05-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E06",
    "title": "CHẠM BONG BÓNG VUI",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trong ngày hội thiếu nhi ở sân trường, những quả bóng bay đầy màu sắc nổi lên khắp bầu trời. Em hãy lập trình trò chơi nháy chuột chạm vào bóng để lắng nghe âm thanh vui nhộn và ghi điểm.",
    "sprites": [
      {
        "name": "Quả bóng màu",
        "assetKey": "ball",
        "role": "Bóng đổi màu xuất hiện ngẫu nhiên",
        "x": 0,
        "y": 0,
        "size": 95,
        "needSprite3": true
      },
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Cổ vũ góc dưới sân khấu",
        "x": -175,
        "y": -110,
        "size": 65,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Điểm = 0 và Thời gian = 30 giây, Mèo Scratch cổ vũ người chơi bắt đầu.",
      "Quả bóng màu liên tục di chuyển đến vị trí ngẫu nhiên mới sau mỗi 1,2 giây và đổi hiệu ứng màu sắc rực rỡ.",
      "Khi người chơi nháy chuột vào Quả bóng màu, phát âm thanh pop, tăng Điểm thêm 1 và Quả bóng màu nhảy ngay sang vị trí mới.",
      "Khi đồng hồ về 0, ẩn Quả bóng màu, Mèo Scratch công bố tổng điểm đạt được và dừng chương trình."
    ],
    "part2": [
      "Thêm hiệu ứng phóng to nhẹ khi nháy trúng Quả bóng màu.",
      "Thêm quả bóng màu vàng đặc biệt nhỏ hơn giúp cộng 2 điểm khi nháy trúng.",
      "Thêm nút Bắt đầu và Chơi lại để điều khiển lượt chơi thuận tiện."
    ],
    "rubric": [
      {
        "criteria": "Thiết lập sân khấu sân trường, nhân vật và khởi tạo biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quả bóng tự động đổi vị trí ngẫu nhiên và đổi màu sắc",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý sự kiện khi bấm vào nhân vật để cộng điểm, phát âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược 30 giây và thông báo kết quả khi kết thúc",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện tươi sáng, hoạt động mượt mà",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Màu sắc bóng đa dạng kết hợp âm thanh vui tai.",
      "Có thêm bóng thưởng hoặc hiệu ứng pháo giấy nhỏ khi đạt điểm cao.",
      "Thao tác nháy chuột nhạy, không bị kẹt biến."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Quả bóng dùng sự kiện 'Khi bấm vào nhân vật này' để cộng 1 điểm, phát âm thanh pop, đổi hiệu ứng màu và đi tới vị trí ngẫu nhiên. Một vòng lặp khác tự đổi vị trí mỗi 1.2 giây cho đến khi Thời gian = 0.",
    "params": {
      "targetScore": 15,
      "timeLimit": 30,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E06-1.svg",
      "end": "assets/minh-hoa/D1-E06-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E07",
    "title": "CÁ NHỎ TÌM NGỌC TRAI",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Dưới dòng suối trong xanh có những viên pha lê sáng lấp lánh nằm rải rác trên nền cát. Em hãy điều khiển chú cá nhỏ bơi lội khéo léo để nhặt đủ 10 viên pha lê mang về trang trí hồ nước.",
    "sprites": [
      {
        "name": "Chú cá nhỏ",
        "assetKey": "fish",
        "role": "Bơi theo 4 phím mũi tên",
        "x": -140,
        "y": 0,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Xuất hiện ngẫu nhiên trong hồ",
        "x": 100,
        "y": -40,
        "size": 75,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      }
    ],
    "part1": [
      "Khi bắt đầu, Chú cá nhỏ ở vị trí (-140, 0), đặt biến Điểm = 0 và kiểu xoay trái – phải.",
      "Dùng 4 phím mũi tên điều khiển Chú cá nhỏ bơi tự do trên sân khấu, khi chạm cạnh thì không đi ra ngoài.",
      "Mỗi khi Chú cá nhỏ chạm Viên pha lê, tăng Điểm thêm 1, phát âm thanh và Viên pha lê xuất hiện ở vị trí ngẫu nhiên mới.",
      "Khi đạt 10 điểm, Chú cá nhỏ nói lời chúc mừng hoàn thành nhiệm vụ và dừng trò chơi."
    ],
    "part2": [
      "Thêm thời gian đếm tăng để người chơi biết mình hoàn thành trong bao nhiêu giây.",
      "Thêm Chú cua nhỏ đi ngang phía dưới đáy hồ để tăng phần sinh động.",
      "Tạo hiệu ứng đổi màu sáng cho Viên pha lê."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Chú cá nhỏ, Viên pha lê và biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chú cá nhỏ bơi 4 hướng, xoay trái – phải tự nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm Viên pha lê tăng Điểm, phát âm thanh và đổi vị trí",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đủ 10 điểm và hiển thị thông báo hoàn thành",
        "maxPoints": 1.5
      },
      {
        "criteria": "Thực hiện các tính năng mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hình ảnh hài hòa, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Chuyển động bơi mượt, kết hợp trang trí sinh vật nước tự nhiên.",
      "Ghi nhận kỷ lục thời gian hoàn thành nhanh nhất.",
      "Kịch bản rõ ràng, sạch sẽ."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Chú cá nhỏ dùng phím mũi tên thay đổi x/y và đặt hướng 90/-90. Viên pha lê kiểm tra chạm Chú cá nhỏ để cộng điểm và nhảy sang tọa độ ngẫu nhiên. Đạt 10 điểm phát tin Thắng.",
    "params": {
      "targetScore": 10,
      "timeLimit": 50,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E07-1.svg",
      "end": "assets/minh-hoa/D1-E07-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E08",
    "title": "BÚT MÀU CẦU VỒNG",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Giờ Mỹ thuật hôm nay thật thú vị khi em có thể tự tạo một bảng vẽ điện tử trên máy tính. Em hãy lập trình chiếc bút chì màu vẽ theo con trỏ chuột với nhiều màu sắc tươi tắn.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Di chuyển theo con trỏ chuột để vẽ",
        "x": 0,
        "y": 0,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Xóa toàn bộ nét vẽ khi bấm",
        "x": 175,
        "y": 145,
        "size": 70,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Thêm phần mở rộng Bút vẽ (Pen); khi bấm lá cờ xanh thì xóa sạch bảng vẽ, đặt kích thước nét = 4 và đặt màu bút mặc định.",
      "Lập trình để Bút chì màu luôn đi theo vị trí con trỏ chuột trên sân khấu.",
      "Khi người dùng nhấn giữ chuột trái thì hạ bút xuống để vẽ nét liên tục; khi thả chuột ra thì nhấc bút lên.",
      "Khi bấm phím 1, 2, 3, 4 sẽ đổi lần lượt 4 màu bút khác nhau (Đỏ, Xanh dương, Xanh lá, Vàng cam); bấm vào Nút Xóa bảng sẽ xóa toàn bộ nét vẽ."
    ],
    "part2": [
      "Thêm phím mũi tên Lên / Xuống để tăng hoặc giảm độ dày nét vẽ và hiển thị biến Cỡ nét.",
      "Thêm phím C để bật chế độ màu cầu vồng tự đổi màu liên tục khi đang vẽ.",
      "Thiết kế thêm các nút màu trực quan ở góc trái màn hình để chọn bằng chuột."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo mở rộng Bút vẽ, xóa bảng ban đầu và đặt Bút chì đi theo chuột",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý nhấn giữ chuột để đặt bút và thả chuột để nhấc bút chính xác",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đổi ít nhất 4 màu bằng phím 1–4 và nút Xóa bảng hoạt động đúng",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hiển thị hướng dẫn ngắn gọn cho người dùng trên sân khấu",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng (đổi cỡ nét, màu cầu vồng hoặc bảng nút màu)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện gọn gàng, vẽ mượt không bị vẽ nhầm khi bấm nút",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Nút màu trực quan, dễ thao tác cho học sinh lớp nhỏ.",
      "Có thêm tính năng đóng dấu hình ngôi sao hoặc nét cầu vồng.",
      "Không vẽ vệt thừa khi di chuyển chuột qua nút Xóa."
    ],
    "answerGuide": "Mở rộng Pen. Biến: Cỡ nét. Bút chì màu lặp liên tục: đi tới con trỏ chuột; nếu chuột đang nhấn thì đặt bút, không thì nhấc bút. Sự kiện phím 1..4 đặt màu bút; phím lên/xuống đổi Cỡ nét. Nút Xóa bảng khi bấm sẽ phát tin Xóa tất cả.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E08-1.svg",
      "end": "assets/minh-hoa/D1-E08-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E09",
    "title": "CÁNH CỤT HỨNG TÁO",
    "topic": "Thể thao & Khám phá",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Chú chim cánh cụt dễ thương đang chuẩn bị bữa tiệc trái cây cho các bạn nhỏ trong lớp. Em hãy lập trình để chú cánh cụt di chuyển thật nhanh đón những quả táo chín đỏ từ trên cây rơi xuống.",
    "sprites": [
      {
        "name": "Chim cánh cụt",
        "assetKey": "penguin",
        "role": "Di chuyển đón táo phía dưới",
        "x": 0,
        "y": -115,
        "size": 80,
        "needSprite3": false
      },
      {
        "name": "Quả táo",
        "assetKey": "apple",
        "role": "Rơi từ trên cao xuống",
        "x": -60,
        "y": 155,
        "size": 70,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      }
    ],
    "part1": [
      "Khi bắt đầu, đặt Chim cánh cụt ở (0, -115), biến Điểm = 0 và Thời gian = 45 giây.",
      "Điều khiển Chim cánh cụt đi sang trái, sang phải bằng hai phím mũi tên Trái và Phải.",
      "Quả táo xuất hiện ở tọa độ X ngẫu nhiên trên đỉnh sân khấu (Y = 160) và rơi đều xuống dưới.",
      "Khi Chim cánh cụt chạm Quả táo thì tăng Điểm thêm 1, phát âm thanh vui và Quả táo rơi lượt mới; hết 45 giây thì thông báo kết quả."
    ],
    "part2": [
      "Thêm biến Kỷ lục lưu điểm cao nhất trong phiên chơi.",
      "Khi Quả táo chạm đất mà chưa kịp đón thì trừ 1 điểm (nhưng không nhỏ hơn 0).",
      "Thêm âm thanh chúc mừng và chuyển trang phục vui mừng cho Chim cánh cụt khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu công viên, nhân vật và các biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chim cánh cụt di chuyển trái – phải mượt mà",
        "maxPoints": 2.0
      },
      {
        "criteria": "Lập trình Quả táo rơi ngẫu nhiên, xử lý chạm cánh cụt tăng điểm",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian và thông báo kết quả rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành tính năng mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục cân đối, ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Chim cánh cụt đổi hướng hoặc lắc nhẹ vui nhộn khi đón được táo.",
      "Có bảng điểm và thông báo khích lệ thân thiện.",
      "Tốc độ rơi vừa phải, hợp lứa tuổi tiểu học."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Chim cánh cụt lắng nghe phím trái/phải đổi X. Quả táo đi tới (ngẫu nhiên -200..200, 160), giảm Y liên tục; chạm Chim cánh cụt tăng Điểm và phát pop rồi quay lại đỉnh.",
    "params": {
      "targetScore": 15,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E09-1.svg",
      "end": "assets/minh-hoa/D1-E09-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E10",
    "title": "ĐÈN LỒNG TRUNG THU",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Đêm rằm tháng Tám, sân trường rực rỡ ánh sáng đèn lồng giấy nhiều sắc màu. Em hãy tạo trò chơi thắp sáng đèn lồng bằng cách nháy chuột nhanh tay trước khi hết thời gian nhé.",
    "sprites": [
      {
        "name": "Đèn lồng giấy",
        "assetKey": "lantern",
        "role": "Xuất hiện ở vị trí ngẫu nhiên để nháy sáng",
        "x": 0,
        "y": 20,
        "size": 90,
        "needSprite3": true
      },
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Giới thiệu và thông báo điểm",
        "x": -175,
        "y": -110,
        "size": 65,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Điểm = 0, Thời gian = 35 giây và Mèo Scratch chào mừng đêm hội Trăng rằm.",
      "Đèn lồng giấy di chuyển đến vị trí ngẫu nhiên trên sân khấu mỗi 1,3 giây và đổi hiệu ứng màu tươi sáng.",
      "Mỗi lần người chơi nháy chuột trúng Đèn lồng giấy, tăng Điểm thêm 1, phát âm thanh và đổi sang vị trí mới ngay lập tức.",
      "Khi Thời gian về 0, ẩn Đèn lồng giấy và Mèo Scratch công bố số đèn lồng đã thắp sáng."
    ],
    "part2": [
      "Thêm hiệu ứng tăng độ sáng trong 0,2 giây mỗi khi nháy trúng Đèn lồng giấy.",
      "Cho phép chọn 2 mức tốc độ: Chậm (1,5 giây) và Nhanh (0,9 giây).",
      "Trang trí thêm các ngôi sao nhấp nháy trên bầu trời đêm."
    ],
    "rubric": [
      {
        "criteria": "Bố trí sân khấu đêm hội, nhân vật và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Đèn lồng tự di chuyển ngẫu nhiên theo chu kỳ thời gian",
        "maxPoints": 2.0
      },
      {
        "criteria": "Sự kiện nháy chuột trúng Đèn lồng cộng điểm và phát âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược 35 giây và công bố kết quả khi hết giờ",
        "maxPoints": 1.5
      },
      {
        "criteria": "Mở rộng sáng tạo (hiệu ứng sáng, chọn tốc độ hoặc trang trí)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Thẩm mỹ đẹp, ấm áp không khí Trung thu",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Màu sắc đèn lồng rực rỡ, đậm nét lễ hội thiếu nhi Việt Nam.",
      "Hiệu ứng phát sáng khi nháy trúng mang lại phản hồi rõ ràng.",
      "Có thêm nhạc nền hoặc hiệu ứng sao lấp lánh."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Đèn lồng giấy đổi vị trí ngẫu nhiên định kỳ và khi được bấm thì tăng Điểm 1, phát pop, đổi hiệu ứng màu rồi nhảy vị trí mới. Sân khấu đếm ngược 35 giây.",
    "params": {
      "targetScore": 15,
      "timeLimit": 35,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E10-1.svg",
      "end": "assets/minh-hoa/D1-E10-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E11",
    "title": "HỎI ĐÁP CỘNG TRỪ NHANH",
    "topic": "Học tập & Đố vui",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Chú rô-bốt trợ lý học tập rất thích cùng các bạn nhỏ rèn luyện tính nhẩm mỗi ngày. Em hãy lập trình để rô-bốt đưa ra các phép tính cộng trong phạm vi 50 và chấm điểm tự động.",
    "sprites": [
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Người ra đề toán và chấm điểm",
        "x": -125,
        "y": -50,
        "size": 90,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Tỏa sáng mỗi khi trả lời đúng",
        "x": 130,
        "y": 40,
        "size": 75,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, Rô-bốt trợ lý chào học sinh, đặt Điểm = 0 và thông báo bài luyện gồm 5 câu hỏi tính nhẩm.",
      "Ở mỗi lượt, sinh ngẫu nhiên hai số a và b từ 5 đến 25, hiển thị câu hỏi 'a + b = ?' và chờ người chơi nhập đáp án.",
      "Nếu nhập đúng, tăng Điểm thêm 2, Ngôi sao phát sáng (đổi hiệu ứng màu) và Rô-bốt khen ngợi; nếu sai, Rô-bốt nhắc lại đáp án đúng.",
      "Hoàn thành 5 câu, Rô-bốt tổng kết điểm và tuyên dương người chơi."
    ],
    "part2": [
      "Mở rộng thêm phép trừ (a lớn hơn b để kết quả không âm) xen kẽ ngẫu nhiên với phép cộng.",
      "Thêm biến Số câu đúng và Số câu sai để báo cáo chi tiết cuối buổi luyện.",
      "Thêm nút Luyện tập lại sau khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Rô-bốt, Ngôi sao và biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Sinh ngẫu nhiên 5 phép cộng đúng phạm vi và đặt câu hỏi",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án, cộng điểm và kích hoạt phản hồi đúng/sai",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tổng kết điểm cuối bài học rõ ràng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Thực hiện mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sáng sủa, dễ sử dụng",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp hoạt ảnh Ngôi sao tỏa sáng mỗi khi trả lời đúng.",
      "Bổ sung cả phép cộng lẫn phép trừ không âm hợp lý.",
      "Lời động viên tích cực kể cả khi học sinh trả lời nhầm."
    ],
    "answerGuide": "Biến: Điểm, a, b, Kết quả. Rô-bốt lặp 5 lần tạo a, b ngẫu nhiên 5..25, tính Kết quả = a+b, dùng lệnh Hỏi và đợi. So sánh Trả lời với Kết quả để cộng 2 điểm, phát tin Đúng để Ngôi sao xoay/đổi màu.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 5,
      "quizMode": "add"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E11-1.svg",
      "end": "assets/minh-hoa/D1-E11-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E12",
    "title": "THU GOM LÁ VÀNG",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Mùa thu sang, sân trường trải đầy những chiếc lá vàng rơi nhẹ. Em hãy lập trình giúp chú mèo Scratch quét dọn, thu gom sạch lá rụng để giữ gìn ngôi trường luôn xanh – sạch – đẹp.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Di chuyển dọn lá trên sân trường",
        "x": -140,
        "y": -90,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Chiếc lá",
        "assetKey": "leaf",
        "role": "Lá rụng xuất hiện ngẫu nhiên",
        "x": 90,
        "y": -20,
        "size": 80,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      }
    ],
    "part1": [
      "Khi bắt đầu, Mèo Scratch ở vị trí (-140, -90), đặt biến Số lá đã gom = 0 và Thời gian = 40 giây.",
      "Dùng 4 phím mũi tên điều khiển Mèo Scratch đi khắp sân trường để nhặt lá.",
      "Khi Mèo Scratch chạm Chiếc lá, phát âm thanh, cộng 1 vào Số lá đã gom và Chiếc lá chuyển đến vị trí ngẫu nhiên mới ở nửa dưới sân khấu.",
      "Khi hết 40 giây, Mèo Scratch thông báo thành tích giữ vệ sinh sân trường và dừng chương trình."
    ],
    "part2": [
      "Thêm Thùng phân loại xanh ở góc sân khấu; mỗi khi gom đủ 5 lá sẽ hiện lời khen 'Sân trường sạch quá!'.",
      "Thêm hiệu ứng Chiếc lá xoay nhẹ trước khi biến mất lúc được gom.",
      "Thêm màn hình mở đầu với nút Bắt đầu."
    ],
    "rubric": [
      {
        "criteria": "Bố trí sân trường, Mèo Scratch, Chiếc lá và khởi tạo biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch di chuyển 4 hướng mượt mà",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm Chiếc lá cộng điểm, phát âm thanh và đổi vị trí ngẫu nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược 40 giây và thông báo kết quả",
        "maxPoints": 1.5
      },
      {
        "criteria": "Thực hiện mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục đẹp, giáo dục ý thức giữ gìn trường lớp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Tạo cảm giác lá rơi nhẹ nhàng trên sân trường mùa thu.",
      "Thông điệp giữ trường lớp xanh – sạch – đẹp gần gũi.",
      "Có thêm mốc khen thưởng sau mỗi 5 chiếc lá."
    ],
    "answerGuide": "Biến: Điểm (Số lá đã gom), Thời gian. Mèo Scratch điều khiển bằng 4 phím mũi tên. Chiếc lá chờ chạm Mèo Scratch để tăng Điểm 1, phát pop và đi tới x ngẫu nhiên -200..200, y ngẫu nhiên -140..40.",
    "params": {
      "targetScore": 12,
      "timeLimit": 40,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E12-1.svg",
      "end": "assets/minh-hoa/D1-E12-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E13",
    "title": "SÂN KHẤU NỐT NHẠC",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trong giờ Âm nhạc vui nhộn, những nốt nhạc sắc màu nhảy múa khắp sân khấu. Em hãy lập trình trò chơi nháy chuột vào các nốt nhạc để tạo nên giai điệu rộn ràng và ghi điểm.",
    "sprites": [
      {
        "name": "Nốt nhạc vui",
        "assetKey": "music",
        "role": "Xuất hiện ngẫu nhiên trên sân khấu",
        "x": 0,
        "y": 20,
        "size": 90,
        "needSprite3": true
      },
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Nhạc trưởng đứng góc trái",
        "x": -175,
        "y": -105,
        "size": 70,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Điểm = 0, Thời gian = 35 giây và Mèo Scratch giới thiệu buổi hòa nhạc.",
      "Nốt nhạc vui tự động nhảy sang vị trí ngẫu nhiên mới sau mỗi 1,2 giây và xoay góc nghiêng nhẹ sinh động.",
      "Khi người chơi nháy vào Nốt nhạc vui, phát âm thanh vui, tăng Điểm thêm 1 và Nốt nhạc đổi màu sắc ngay.",
      "Khi Thời gian đếm ngược về 0, Mèo Scratch chúc mừng nhạc sĩ nhí kèm tổng điểm đạt được."
    ],
    "part2": [
      "Thêm phần mở rộng Âm nhạc (Music) để mỗi lần nháy trúng sẽ phát một nốt nhạc ngẫu nhiên trong thang âm Đô – Rê – Mi – Pha – Son.",
      "Mèo Scratch nhún nhảy (đổi trang phục) mỗi khi người chơi ghi thêm điểm.",
      "Thêm nút Chơi lại trên sân khấu."
    ],
    "rubric": [
      {
        "criteria": "Thiết kế sân khấu hội diễn, nhân vật và khởi tạo biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Nốt nhạc tự đổi vị trí ngẫu nhiên theo thời gian",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bắt sự kiện nháy chuột trúng nốt nhạc, cộng điểm và phát âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược 35 giây và công bố kết quả",
        "maxPoints": 1.5
      },
      {
        "criteria": "Mở rộng sáng tạo (âm thanh nốt nhạc, hoạt ảnh Mèo, chơi lại)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Kết hợp màu sắc và âm thanh tạo cảm giác buổi biểu diễn vui tươi.",
      "Mèo Scratch tương tác theo từng điểm số người chơi đạt được.",
      "Bố cục gọn gàng, nút bấm dễ nhận biết."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Nốt nhạc dùng sự kiện Khi bấm vào nhân vật này để cộng 1 điểm, phát âm thanh, đổi hiệu ứng màu và nhảy sang vị trí ngẫu nhiên. Sân khấu đếm ngược 35 giây rồi phát tin Hết giờ.",
    "params": {
      "targetScore": 15,
      "timeLimit": 35,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E13-1.svg",
      "end": "assets/minh-hoa/D1-E13-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E14",
    "title": "MÈO ĐẾN THƯ VIỆN",
    "topic": "Học tập & Đố vui",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Đầu giờ ra chơi, chú mèo Scratch muốn đi tới kệ sách thư viện để mượn quyển truyện tranh yêu thích. Trên sân có một quả bóng đang lăn qua lại, em hãy giúp mèo đi khéo léo đến đích an toàn nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Xuất phát bên trái, đi tới Quyển sách",
        "x": -190,
        "y": 0,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Mục tiêu ở phía bên phải sân khấu",
        "x": 190,
        "y": 0,
        "size": 80,
        "needSprite3": false
      },
      {
        "name": "Quả bóng",
        "assetKey": "ball",
        "role": "Lăn lên xuống ở giữa sân",
        "x": 0,
        "y": 120,
        "size": 75,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      }
    ],
    "part1": [
      "Khi bắt đầu, đặt Mèo Scratch ở (-190, 0), Quyển sách ở (190, 0), biến Số vòng = 0.",
      "Dùng 4 phím mũi tên để điều khiển Mèo Scratch di chuyển về phía Quyển sách.",
      "Quả bóng tự động lăn lên xuống liên tục ở khu vực giữa sân khấu (X = 0), chạm cạnh trên/dưới thì bật lại.",
      "Nếu Mèo Scratch chạm Quả bóng thì quay lại vị trí xuất phát (-190, 0); nếu chạm tới Quyển sách thì tăng Số vòng thêm 1, phát âm thanh vui và quay lại xuất phát cho lượt tiếp theo (đủ 3 vòng thì chiến thắng)."
    ],
    "part2": [
      "Thêm Quả bóng thứ hai di chuyển ở cột X = 80 với tốc độ khác để tăng thử thách.",
      "Thêm đồng hồ tính thời gian hoàn thành 3 vòng.",
      "Hiển thị lời khen khi Mèo Scratch chạm tới thư viện."
    ],
    "rubric": [
      {
        "criteria": "Bố trí đúng vị trí Mèo Scratch, Quyển sách, Quả bóng và biến Số vòng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch đi 4 hướng ổn định",
        "maxPoints": 2.0
      },
      {
        "criteria": "Quả bóng tự di chuyển lên xuống và bật lại khi chạm cạnh",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý chạm Quả bóng quay về xuất phát; chạm Quyển sách cộng vòng và thắng khi đủ 3 vòng",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hoàn thành tính năng mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Sân khấu rõ ràng, chương trình chạy không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Tốc độ bóng hợp lý, không gây khó chịu cho học sinh tiểu học.",
      "Có thêm hiệu ứng âm thanh khác nhau khi chạm đích và khi quay lại.",
      "Bố cục không gian rộng thoáng, dễ quan sát."
    ],
    "answerGuide": "Biến: Điểm (Số vòng), Thời gian. Quả bóng di chuyển theo trục Y từ -140 đến 140 liên tục. Mèo Scratch điều khiển 4 phím mũi tên; nếu chạm Quả bóng thì về (-190, 0); nếu chạm Quyển sách thì cộng 1 Điểm, phát pop, về (-190, 0) và kiểm tra Điểm >= 3 để thắng.",
    "params": {
      "targetScore": 3,
      "timeLimit": 60,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E14-1.svg",
      "end": "assets/minh-hoa/D1-E14-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E15",
    "title": "BƯỚM XINH DẠO VƯỜN",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Trong công viên đầy nắng, chú bướm nhỏ bay từ bông hoa này sang bông hoa khác để thưởng thức hương thơm mùa hè. Em hãy lập trình cuộc dạo chơi đầy màu sắc của cánh bướm nhé.",
    "sprites": [
      {
        "name": "Cánh bướm",
        "assetKey": "butterfly",
        "role": "Bay theo 4 phím mũi tên",
        "x": -140,
        "y": 40,
        "size": 80,
        "needSprite3": false
      },
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Mục tiêu đổi vị trí ngẫu nhiên",
        "x": 110,
        "y": -50,
        "size": 75,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      }
    ],
    "part1": [
      "Khi bắt đầu, đặt Cánh bướm ở (-140, 40), đặt Điểm = 0 và Thời gian = 45 giây.",
      "Điều khiển Cánh bướm bay theo 4 hướng bằng các phím mũi tên trên bàn phím.",
      "Mỗi khi Cánh bướm đậu vào Bông hoa, phát âm thanh vui, cộng 1 điểm và Bông hoa xuất hiện ở một tọa độ ngẫu nhiên khác.",
      "Khi hết 45 giây, Cánh bướm nói số bông hoa đã ghé thăm và dừng trò chơi."
    ],
    "part2": [
      "Cho Cánh bướm đổi màu cánh nhẹ nhàng mỗi khi đạt thêm 3 điểm.",
      "Thêm chế độ điều khiển thứ hai: Cánh bướm hướng về và bay theo con trỏ chuột.",
      "Trang trí thêm Đám mây trôi chậm trên bầu trời."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu công viên, Cánh bướm, Bông hoa và các biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Cánh bướm di chuyển 4 hướng mượt mà",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm Bông hoa tăng Điểm, phát âm thanh và nhảy vị trí ngẫu nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược 45 giây và thông báo thành tích",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Màu sắc tươi tắn, hoạt động trơn tru",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Chuyển động bướm mềm mại, tự nhiên.",
      "Hỗ trợ thêm điều khiển bằng chuột giúp học sinh nhỏ dễ thao tác.",
      "Phối màu khu vườn và bướm bắt mắt."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Cánh bướm dùng 4 phím mũi tên thay đổi tọa độ X, Y. Bông hoa kiểm tra chạm Cánh bướm thì tăng Điểm 1, phát pop, đi tới tọa độ ngẫu nhiên. Sân khấu đếm ngược 45 giây.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E15-1.svg",
      "end": "assets/minh-hoa/D1-E15-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E16",
    "title": "CUA CON NHẶT VỎ SÒ",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Trên bãi biển ngập nắng sáng sớm, chú cua đỏ chăm chỉ chạy dọc bờ cát nhặt những ngôi sao biển và viên đá sắc màu sóng đưa vào bờ. Em hãy lập trình hỗ trợ chú cua nhỏ nhé.",
    "sprites": [
      {
        "name": "Chú cua đỏ",
        "assetKey": "crab",
        "role": "Chạy dọc bờ cát phía dưới",
        "x": 0,
        "y": -130,
        "size": 80,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao biển",
        "assetKey": "star",
        "role": "Trôi từ trên xuống bờ cát",
        "x": 80,
        "y": 155,
        "size": 70,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Chú cua đỏ ở (0, -130), biến Điểm = 0 và Thời gian = 40 giây.",
      "Điều khiển Chú cua đỏ di chuyển sang trái hoặc sang phải bằng phím mũi tên Trái, Phải.",
      "Ngôi sao biển rơi từ cạnh trên sân khấu ở tọa độ X ngẫu nhiên xuống phía bờ cát.",
      "Khi Chú cua đỏ chạm Ngôi sao biển, tăng Điểm thêm 1, phát âm thanh vui và Ngôi sao biển quay lại cạnh trên; hết 40 giây thì thông báo kết quả."
    ],
    "part2": [
      "Cho Ngôi sao biển tự xoay nhẹ trong lúc trôi xuống.",
      "Thêm biến Điểm cao nhất để khuyến khích người chơi lập kỷ lục mới.",
      "Thêm lời nhắn giữ gìn bãi biển sạch đẹp khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Thiết lập sân khấu bờ cát, nhân vật và khởi tạo biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chú cua đỏ chạy trái – phải mượt, không trượt khỏi màn hình",
        "maxPoints": 2.0
      },
      {
        "criteria": "Lập trình Ngôi sao biển rơi ngẫu nhiên và xử lý chạm cua/cạnh dưới",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược 40 giây và thông báo kết quả",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành tính năng mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Chuyển động xoay của ngôi sao biển tự nhiên, vui mắt.",
      "Thông điệp bảo vệ môi trường biển ý nghĩa.",
      "Phản hồi âm thanh kịp thời khi nhặt được mục tiêu."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Chú cua đỏ nhận phím mũi tên trái/phải đổi X. Ngôi sao biển rơi từ Y=160 xuống; chạm Chú cua đỏ cộng 1 Điểm, phát pop và quay lên đỉnh.",
    "params": {
      "targetScore": 14,
      "timeLimit": 40,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E16-1.svg",
      "end": "assets/minh-hoa/D1-E16-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E17",
    "title": "TÊN LỬA HÁI SAO",
    "topic": "Khoa học & Vũ trụ",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Phi hành gia nhí điều khiển chiếc tên lửa nhỏ chu du qua dải ngân hà để thu thập các ngôi sao năng lượng cho trạm vũ trụ. Em hãy lập trình chuyến thám hiểm không gian thật hào hứng nhé.",
    "sprites": [
      {
        "name": "Tên lửa nhỏ",
        "assetKey": "rocket",
        "role": "Phi thuyền điều khiển 4 hướng",
        "x": -150,
        "y": -80,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao năng lượng",
        "assetKey": "star",
        "role": "Xuất hiện ngẫu nhiên ngoài không gian",
        "x": 120,
        "y": 70,
        "size": 75,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Khi bắt đầu, đặt Tên lửa nhỏ ở (-150, -80), Điểm = 0 và đặt mục tiêu thu đủ 12 ngôi sao năng lượng.",
      "Điều khiển Tên lửa nhỏ bay theo 4 phím mũi tên, xoay mũi tên lửa theo hướng đang bay.",
      "Khi Tên lửa nhỏ chạm Ngôi sao năng lượng, phát âm thanh, cộng 1 điểm và Ngôi sao xuất hiện ở vị trí ngẫu nhiên mới.",
      "Khi Điểm đạt 12, hiển thị lời chúc mừng phi hành gia hoàn thành sứ mệnh và dừng chương trình."
    ],
    "part2": [
      "Thêm đồng hồ đo thời gian hoàn thành nhiệm vụ thu 12 ngôi sao.",
      "Thêm hiệu ứng đổi kích thước nhấp nháy nhẹ cho Ngôi sao năng lượng.",
      "Thêm nút Chơi lại để bắt đầu chuyến bay mới."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu vũ trụ, Tên lửa nhỏ, Ngôi sao và biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Tên lửa bay 4 hướng, xoay mũi hợp lý",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm Ngôi sao cộng điểm, phát âm thanh và đổi vị trí ngẫu nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đủ 12 điểm và thông báo hoàn thành sứ mệnh",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Thiết kế sáng tạo, chạy mượt không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Hướng mũi tên lửa xoay đúng theo phím điều khiển.",
      "Bầu trời sao đêm hài hòa, tạo hứng thú khám phá khoa học.",
      "Có thêm bảng xếp hạng theo thời gian hoàn thành."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Tên lửa nhỏ kiểm tra 4 phím mũi tên, đặt hướng (0, 90, 180, -90) và di chuyển. Ngôi sao kiểm tra chạm Tên lửa để tăng Điểm 1, phát pop, đi tới tọa độ ngẫu nhiên; đạt 12 điểm phát tin Chiến thắng.",
    "params": {
      "targetScore": 12,
      "timeLimit": 50,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E17-1.svg",
      "end": "assets/minh-hoa/D1-E17-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E18",
    "title": "ĐỐ VUI HÌNH HỌC",
    "topic": "Học tập & Đố vui",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Các hình vuông, hình chữ nhật và hình tam giác xuất hiện khắp nơi quanh em. Hãy lập trình cùng chú mèo Scratch tổ chức buổi đố vui tính chu vi thật dễ hiểu cho các bạn tiểu học.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Thầy/cô giáo nhí đặt câu hỏi chu vi",
        "x": -130,
        "y": -55,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Minh họa góc phải sân khấu",
        "x": 145,
        "y": -45,
        "size": 75,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, Mèo Scratch giới thiệu bài đố vui tính chu vi hình vuông gồm 5 câu hỏi và đặt Điểm = 0.",
      "Ở mỗi câu hỏi, chọn ngẫu nhiên độ dài cạnh a từ 2 đến 15 cm và hỏi: 'Hình vuông cạnh a cm có chu vi là bao nhiêu cm?'.",
      "Nếu học sinh nhập đúng (bằng a × 4), cộng 2 điểm, phát âm thanh và Mèo Scratch khen ngợi; nếu sai, giải thích công thức cạnh × 4.",
      "Sau 5 câu hỏi, Mèo Scratch công bố tổng điểm trên thang 10 và khen thưởng học sinh."
    ],
    "part2": [
      "Bổ sung thêm câu hỏi tính diện tích hình vuông hoặc chu vi hình chữ nhật.",
      "Sử dụng mở rộng Bút vẽ (Pen) để vẽ minh họa một hình vuông nhỏ trên sân khấu khi đặt câu hỏi.",
      "Cho phép nhập tên học sinh để hiển thị giấy khen cuối bài."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu phòng học, nhân vật và biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Sinh ngẫu nhiên 5 câu hỏi chu vi hình vuông rõ ràng",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án đúng/sai, cộng điểm và giải thích khi trả lời nhầm",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tổng kết điểm sau 5 câu và kết thúc gọn gàng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chữ hiển thị rõ ràng, chính xác kiến thức Toán tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Kết hợp vẽ hình minh họa bằng bút vẽ giúp bài toán trực quan.",
      "Giải thích công thức ngắn gọn khi học sinh nhập nhầm.",
      "Có thể chọn chế độ luyện Chu vi hoặc Diện tích."
    ],
    "answerGuide": "Biến: Điểm, a, Kết quả. Mèo Scratch lặp 5 lần: đặt a = ngẫu nhiên 2..15, Kết quả = a * 4, Hỏi ghép chuỗi câu hỏi chu vi hình vuông cạnh a cm; kiểm tra Trả lời = Kết quả để cộng 2 điểm.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 5,
      "quizMode": "perimeter"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E18-1.svg",
      "end": "assets/minh-hoa/D1-E18-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E19",
    "title": "PHÂN LOẠI CHAI NHỰA",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Bảo vệ môi trường bắt đầu từ thói quen phân loại rác tái chế mỗi ngày. Em hãy lập trình điều khiển thùng tái chế màu xanh đón đúng những vỏ chai nhựa sạch để mang đi tái chế nhé.",
    "sprites": [
      {
        "name": "Thùng tái chế",
        "assetKey": "bin",
        "role": "Di chuyển ngang đón vỏ chai nhựa",
        "x": 0,
        "y": -125,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Vỏ chai nhựa",
        "assetKey": "trash",
        "role": "Rơi từ trên cao xuống",
        "x": -40,
        "y": 155,
        "size": 75,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      }
    ],
    "part1": [
      "Khi bắt đầu, đặt Thùng tái chế ở (0, -125), Điểm = 0 và Thời gian = 45 giây.",
      "Dùng phím mũi tên Trái và Phải để di chuyển Thùng tái chế dọc theo lối đi phía dưới sân khấu.",
      "Vỏ chai nhựa xuất hiện ở tọa độ X ngẫu nhiên trên đỉnh màn hình và rơi thẳng xuống đều đặn.",
      "Khi Thùng tái chế hứng trúng Vỏ chai nhựa, cộng 1 điểm, phát âm thanh vui và tạo lượt rơi mới; hết 45 giây thông báo số chai đã tái chế."
    ],
    "part2": [
      "Thêm đồng hồ đếm số vỏ chai bị rơi ra ngoài để nhắc nhở người chơi cẩn thận hơn.",
      "Tăng dần tốc độ rơi sau khi thu gom được 8 vỏ chai.",
      "Hiển thị khẩu hiệu 'Chung tay phân loại rác tái chế!' khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu công viên, Thùng tái chế, Vỏ chai nhựa và biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Thùng tái chế di chuyển trái – phải mượt mà",
        "maxPoints": 2.0
      },
      {
        "criteria": "Lập trình Vỏ chai nhựa rơi và xử lý chạm thùng tăng điểm",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược 45 giây và thông báo thành tích tái chế",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành tính năng mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giàu tính giáo dục môi trường, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Khẩu hiệu bảo vệ môi trường rõ ràng, tích cực.",
      "Thùng tái chế có phản ứng nhún nhẹ khi đón được chai nhựa.",
      "Tốc độ tăng dần hợp lý theo số điểm."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Thùng tái chế đổi X theo phím mũi tên trái/phải. Vỏ chai nhựa rơi từ Y=160 xuống; chạm Thùng tái chế tăng Điểm 1, phát pop rồi quay lại đỉnh.",
    "params": {
      "targetScore": 15,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E19-1.svg",
      "end": "assets/minh-hoa/D1-E19-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E20",
    "title": "CHÚ MÈO BĂNG QUA CẦU",
    "topic": "Thể thao & Khám phá",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chú mèo Scratch muốn sang bờ bên kia công viên để dự buổi sinh hoạt câu lạc bộ Tin học. Giữa đường có chiếc xe buýt chạy ngang qua lại, em hãy giúp chú mèo qua đường thật an toàn nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Đi từ dưới lên trên tới Ngôi sao đích",
        "x": 0,
        "y": -140,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao đích",
        "assetKey": "star",
        "role": "Điểm đến an toàn phía trên",
        "x": 0,
        "y": 145,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Xe buýt",
        "assetKey": "bus",
        "role": "Chạy ngang qua lại giữa sân khấu",
        "x": -200,
        "y": 0,
        "size": 70,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      }
    ],
    "part1": [
      "Khi bắt đầu, đặt Mèo Scratch ở (0, -140), Ngôi sao đích ở (0, 145) và biến Điểm = 0.",
      "Dùng 4 phím mũi tên điều khiển Mèo Scratch đi về phía Ngôi sao đích.",
      "Xe buýt tự động chạy ngang sân khấu từ trái sang phải, chạm cạnh thì bật lại và xoay hướng trái – phải đúng chiều.",
      "Nếu Mèo Scratch chạm Xe buýt thì quay lại vị trí (0, -140); nếu chạm Ngôi sao đích thì cộng 1 điểm, phát âm thanh vui, quay về vị trí xuất phát và chiến thắng khi đạt 4 điểm."
    ],
    "part2": [
      "Thêm chiếc xe thứ hai chạy ở làn khác với tốc độ khác để rèn kỹ năng quan sát.",
      "Thêm hiệu ứng Mèo Scratch nói 'Nhớ quan sát hai bên trước khi qua đường!' khi bắt đầu.",
      "Thêm đồng hồ đo tổng thời gian hoàn thành 4 lượt."
    ],
    "rubric": [
      {
        "criteria": "Bố trí Mèo Scratch, Ngôi sao đích, Xe buýt và biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch đi 4 hướng chính xác",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xe buýt chạy ngang ổn định, đổi hướng đúng khi chạm cạnh",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý va chạm quay về vạch xuất phát và cộng điểm khi tới đích (thắng tại 4 điểm)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hoàn thành tính năng mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục rõ ràng, giáo dục an toàn giao thông",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Lời nhắc an toàn giao thông gần gũi, dễ nhớ cho học sinh tiểu học.",
      "Xe buýt đặt kiểu xoay trái – phải không bị lộn ngược.",
      "Có thêm làn đường kẻ rõ ràng trên phông nền."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Xe buýt đặt kiểu xoay trái-phải, lặp di chuyển 5 bước và bật lại khi chạm cạnh. Mèo Scratch điều khiển 4 hướng; chạm Xe buýt về (0, -140); chạm Ngôi sao đích tăng Điểm 1, về (0, -140), đủ 4 điểm thắng.",
    "params": {
      "targetScore": 4,
      "timeLimit": 60,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E20-1.svg",
      "end": "assets/minh-hoa/D1-E20-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E21",
    "title": "THUYỀN DẠO SÔNG HÀN",
    "topic": "Thể thao & Khám phá",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Buổi sáng dịu nắng bên dòng sông Hàn Đà Nẵng, chiếc thuyền buồm nhỏ lướt nhẹ qua cầu Rồng để nhặt những ngôi sao sáng trên mặt nước. Em hãy lập trình điều khiển chiếc thuyền di chuyển thật khéo léo nhé.",
    "sprites": [
      {
        "name": "Thuyền sông Hàn",
        "assetKey": "boat",
        "role": "Thuyền người chơi điều khiển",
        "x": -155,
        "y": -85,
        "size": 78,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao vàng",
        "assetKey": "star",
        "role": "Xuất hiện ngẫu nhiên trên sông",
        "x": 120,
        "y": -40,
        "size": 72,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Bầu trời xanh",
        "assetKey": "bluesky"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Thuyền sông Hàn ở vị trí xuất phát, đặt biến Điểm = 0 và Thời gian = 45 giây.",
      "Dùng 4 phím mũi tên để điều khiển Thuyền sông Hàn di chuyển mượt mà khắp sân khấu, tự xoay hướng trái – phải hợp lý.",
      "Mỗi khi Thuyền sông Hàn chạm Ngôi sao vàng, phát âm thanh vui, tăng Điểm thêm 1 và đưa Ngôi sao vàng tới vị trí ngẫu nhiên mới.",
      "Đồng hồ Thời gian đếm ngược về 0 (hoặc khi đạt 12 điểm) thì Thuyền sông Hàn thông báo kết quả và dừng chương trình."
    ],
    "part2": [
      "Thêm hiệu ứng đổi màu sắc hoặc phóng to nhẹ cho Ngôi sao vàng mỗi khi xuất hiện mới.",
      "Thêm phông nền chúc mừng xuất hiện khi đạt mục tiêu điểm số.",
      "Bổ sung nút Chơi lại để học sinh bắt đầu lượt mới thuận tiện."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Thuyền sông Hàn, Ngôi sao vàng và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Thuyền sông Hàn di chuyển 4 hướng mượt mà, đặt kiểu xoay phù hợp",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm Ngôi sao vàng cộng điểm, phát âm thanh và đổi vị trí ngẫu nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian, xử lý kết thúc và thông báo thành tích",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục hài hòa, chạy ổn định không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Thuyền sông Hàn dùng vòng lặp liên tục kiểm tra 4 phím mũi tên. Ngôi sao vàng kiểm tra đang chạm Thuyền sông Hàn để phát âm thanh pop, tăng Điểm 1 và đi tới vị trí ngẫu nhiên. Sân khấu đếm ngược 45 giây rồi phát tin Kết thúc.",
    "params": {
      "targetScore": 12,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E21-1.svg",
      "end": "assets/minh-hoa/D1-E21-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E22",
    "title": "RÙA CON TÌM SAN HÔ",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Dưới làn nước trong xanh của biển Mỹ Khê, chú rùa biển con bơi lội đi tìm những viên ngọc sáng để bảo vệ rạn san hô quê hương. Em hãy giúp chú rùa hoàn thành nhiệm vụ thật vui nhé.",
    "sprites": [
      {
        "name": "Rùa biển xanh",
        "assetKey": "turtle",
        "role": "Bơi theo 4 phím mũi tên",
        "x": -150,
        "y": -70,
        "size": 78,
        "needSprite3": false
      },
      {
        "name": "Viên ngọc biển",
        "assetKey": "gem",
        "role": "Mục tiêu đổi vị trí ngẫu nhiên",
        "x": 115,
        "y": 50,
        "size": 72,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      },
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Rùa biển xanh ở vị trí xuất phát, đặt biến Điểm = 0 và Thời gian = 45 giây.",
      "Dùng 4 phím mũi tên để điều khiển Rùa biển xanh di chuyển mượt mà khắp sân khấu, tự xoay hướng trái – phải hợp lý.",
      "Mỗi khi Rùa biển xanh chạm Viên ngọc biển, phát âm thanh vui, tăng Điểm thêm 1 và đưa Viên ngọc biển tới vị trí ngẫu nhiên mới.",
      "Đồng hồ Thời gian đếm ngược về 0 (hoặc khi đạt 10 điểm) thì Rùa biển xanh thông báo kết quả và dừng chương trình."
    ],
    "part2": [
      "Thêm hiệu ứng đổi màu sắc hoặc phóng to nhẹ cho Viên ngọc biển mỗi khi xuất hiện mới.",
      "Thêm phông nền chúc mừng xuất hiện khi đạt mục tiêu điểm số.",
      "Bổ sung nút Chơi lại để học sinh bắt đầu lượt mới thuận tiện."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Rùa biển xanh, Viên ngọc biển và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Rùa biển xanh di chuyển 4 hướng mượt mà, đặt kiểu xoay phù hợp",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm Viên ngọc biển cộng điểm, phát âm thanh và đổi vị trí ngẫu nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian, xử lý kết thúc và thông báo thành tích",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục hài hòa, chạy ổn định không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Rùa biển xanh dùng vòng lặp liên tục kiểm tra 4 phím mũi tên. Viên ngọc biển kiểm tra đang chạm Rùa biển xanh để phát âm thanh pop, tăng Điểm 1 và đi tới vị trí ngẫu nhiên. Sân khấu đếm ngược 45 giây rồi phát tin Kết thúc.",
    "params": {
      "targetScore": 10,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E22-1.svg",
      "end": "assets/minh-hoa/D1-E22-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E23",
    "title": "THẢ DIỀU BÃI BIỂN",
    "topic": "Thể thao & Khám phá",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Chiều gió mát trên bãi biển Đà Nẵng, cánh diều giấy sặc sỡ bay lượn trên bầu trời để chạm vào những đám mây trắng bồng bềnh. Em hãy viết chương trình điều khiển cánh diều bay thật êm nhé.",
    "sprites": [
      {
        "name": "Cánh diều gió",
        "assetKey": "kite",
        "role": "Bay 4 hướng theo phím mũi tên",
        "x": -150,
        "y": 20,
        "size": 76,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao gió",
        "assetKey": "star",
        "role": "Mục tiêu cộng điểm",
        "x": 110,
        "y": 80,
        "size": 70,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Bầu trời xanh",
        "assetKey": "bluesky"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Cánh diều gió ở vị trí xuất phát, đặt biến Điểm = 0 và Thời gian = 45 giây.",
      "Dùng 4 phím mũi tên để điều khiển Cánh diều gió di chuyển mượt mà khắp sân khấu, tự xoay hướng trái – phải hợp lý.",
      "Mỗi khi Cánh diều gió chạm Ngôi sao gió, phát âm thanh vui, tăng Điểm thêm 1 và đưa Ngôi sao gió tới vị trí ngẫu nhiên mới.",
      "Đồng hồ Thời gian đếm ngược về 0 (hoặc khi đạt 12 điểm) thì Cánh diều gió thông báo kết quả và dừng chương trình."
    ],
    "part2": [
      "Thêm hiệu ứng đổi màu sắc hoặc phóng to nhẹ cho Ngôi sao gió mỗi khi xuất hiện mới.",
      "Thêm phông nền chúc mừng xuất hiện khi đạt mục tiêu điểm số.",
      "Bổ sung nút Chơi lại để học sinh bắt đầu lượt mới thuận tiện."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Cánh diều gió, Ngôi sao gió và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Cánh diều gió di chuyển 4 hướng mượt mà, đặt kiểu xoay phù hợp",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm Ngôi sao gió cộng điểm, phát âm thanh và đổi vị trí ngẫu nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian, xử lý kết thúc và thông báo thành tích",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục hài hòa, chạy ổn định không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Cánh diều gió dùng vòng lặp liên tục kiểm tra 4 phím mũi tên. Ngôi sao gió kiểm tra đang chạm Cánh diều gió để phát âm thanh pop, tăng Điểm 1 và đi tới vị trí ngẫu nhiên. Sân khấu đếm ngược 45 giây rồi phát tin Kết thúc.",
    "params": {
      "targetScore": 12,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E23-1.svg",
      "end": "assets/minh-hoa/D1-E23-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E24",
    "title": "DẠO RỪNG SƠN TRÀ",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "story_scene",
    "story": "Cuối tuần này chú mèo Scratch cùng chú bướm xinh đi tham quan bán đảo Sơn Trà xanh mát và nghe kể về thiên nhiên tươi đẹp của Đà Nẵng. Em hãy tạo câu chuyện hoạt hình có hội thoại và đổi phông nền nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Nhân vật dẫn chuyện chính",
        "x": -140,
        "y": -90,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Cánh bướm",
        "assetKey": "butterfly",
        "role": "Người bạn hướng dẫn trên rừng",
        "x": 110,
        "y": -20,
        "size": 75,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      },
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, chuyển về phông nền cảnh 1, đặt biến Cảnh = 1, Điểm = 0 và đưa Mèo Scratch, Cánh bướm về vị trí xuất phát.",
      "Mèo Scratch và Cánh bướm thực hiện đoạn hội thoại ngắn giới thiệu bối cảnh câu chuyện bằng khối lệnh Nói trong ... giây kết hợp đổi trang phục nhẹ.",
      "Tự động chuyển sang phông nền cảnh tiếp theo, cập nhật biến Cảnh và tăng Điểm tương tác kèm âm thanh vui.",
      "Khi người xem nháy chuột vào Cánh bướm sẽ nhận lời cảm ơn và cộng thêm 1 điểm; kết thúc câu chuyện nói thông điệp giáo dục."
    ],
    "part2": [
      "Thêm nút Chuyển cảnh thủ công cho phép người xem tự bấm sang cảnh tiếp theo.",
      "Thêm hiệu ứng âm thanh hoặc chuyển động mượt (lướt trong 1 giây) khi nhân vật di chuyển.",
      "Bổ sung câu hỏi trắc nghiệm nhỏ ở cuối câu chuyện để kiểm tra độ hiểu bài."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Mèo Scratch, Cánh bướm và biến Cảnh, Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hội thoại rõ ràng, nhịp độ hợp lý không bị nói đè lên nhau",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển đổi phông nền mượt mà, cập nhật biến Cảnh và âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tương tác nháy chuột vào Cánh bướm cộng điểm và kết thúc có thông điệp ý nghĩa",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Câu chuyện hồn nhiên, giàu giá trị giáo dục tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Cảnh, Điểm. Mèo Scratch và Cánh bướm phối hợp bằng lệnh Đợi và Nói trong 2–2.5 giây; dùng chuyển phông nền, phát pop và tăng Điểm. Sự kiện nháy chuột vào Cánh bướm cộng 1 Điểm.",
    "params": {
      "targetScore": 10,
      "timeLimit": 45,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E24-1.svg",
      "end": "assets/minh-hoa/D1-E24-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E25",
    "title": "CHUYỆN THƯ VIỆN XANH",
    "topic": "Học tập & Đố vui",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "story_scene",
    "story": "Giờ ra chơi ở Trường Tiểu học Huỳnh Ngọc Huệ, chú mèo Scratch rủ bạn rô-bốt trợ lý vào thư viện sắc màu để chọn sách hay và chia sẻ niềm vui đọc sách với các bạn trong lớp.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Bạn nhỏ mê đọc sách",
        "x": -135,
        "y": -85,
        "size": 76,
        "needSprite3": false
      },
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Thủ thư thân thiện",
        "x": 120,
        "y": -80,
        "size": 76,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, chuyển về phông nền cảnh 1, đặt biến Cảnh = 1, Điểm = 0 và đưa Mèo Scratch, Rô-bốt trợ lý về vị trí xuất phát.",
      "Mèo Scratch và Rô-bốt trợ lý thực hiện đoạn hội thoại ngắn giới thiệu bối cảnh câu chuyện bằng khối lệnh Nói trong ... giây kết hợp đổi trang phục nhẹ.",
      "Tự động chuyển sang phông nền cảnh tiếp theo, cập nhật biến Cảnh và tăng Điểm tương tác kèm âm thanh vui.",
      "Khi người xem nháy chuột vào Rô-bốt trợ lý sẽ nhận lời cảm ơn và cộng thêm 1 điểm; kết thúc câu chuyện nói thông điệp giáo dục."
    ],
    "part2": [
      "Thêm nút Chuyển cảnh thủ công cho phép người xem tự bấm sang cảnh tiếp theo.",
      "Thêm hiệu ứng âm thanh hoặc chuyển động mượt (lướt trong 1 giây) khi nhân vật di chuyển.",
      "Bổ sung câu hỏi trắc nghiệm nhỏ ở cuối câu chuyện để kiểm tra độ hiểu bài."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Mèo Scratch, Rô-bốt trợ lý và biến Cảnh, Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hội thoại rõ ràng, nhịp độ hợp lý không bị nói đè lên nhau",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển đổi phông nền mượt mà, cập nhật biến Cảnh và âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tương tác nháy chuột vào Rô-bốt trợ lý cộng điểm và kết thúc có thông điệp ý nghĩa",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Câu chuyện hồn nhiên, giàu giá trị giáo dục tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Cảnh, Điểm. Mèo Scratch và Rô-bốt trợ lý phối hợp bằng lệnh Đợi và Nói trong 2–2.5 giây; dùng chuyển phông nền, phát pop và tăng Điểm. Sự kiện nháy chuột vào Rô-bốt trợ lý cộng 1 Điểm.",
    "params": {
      "targetScore": 10,
      "timeLimit": 45,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E25-1.svg",
      "end": "assets/minh-hoa/D1-E25-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E26",
    "title": "ĐÓN LÁ XANH SƠN TRÀ",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Trên sườn đồi xanh mát của bán đảo Sơn Trà, những chiếc lá non nhẹ nhàng rơi trong làn gió sớm. Em hãy điều khiển chiếc giỏ hứng thật nhiều chiếc lá xanh làm bộ sưu tập sinh học nhé.",
    "sprites": [
      {
        "name": "Chiếc giỏ",
        "assetKey": "bowl",
        "role": "Di chuyển ngang phía dưới",
        "x": 0,
        "y": -135,
        "size": 92,
        "needSprite3": false
      },
      {
        "name": "Chiếc lá non",
        "assetKey": "leaf",
        "role": "Rơi từ cạnh trên xuống",
        "x": -40,
        "y": 155,
        "size": 72,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Chiếc giỏ ở cạnh dưới sân khấu, đặt Điểm = 0 và Thời gian = 45 giây.",
      "Dùng phím mũi tên Trái và Phải điều khiển Chiếc giỏ chạy ngang phía dưới, không vượt khỏi cạnh màn hình.",
      "Chiếc lá non xuất hiện ở tọa độ X ngẫu nhiên trên đỉnh (Y = 160) và rơi đều xuống dưới.",
      "Nếu Chiếc lá non chạm Chiếc giỏ thì tăng Điểm thêm 1, phát âm thanh và quay lại rơi từ trên xuống; hết 45 giây thì thông báo kết quả."
    ],
    "part2": [
      "Tăng nhẹ tốc độ rơi của Chiếc lá non sau mỗi 5 điểm ghi được.",
      "Thêm biến Điểm cao nhất lưu kỷ lục trong phiên chơi.",
      "Thêm hiệu ứng chúc mừng và nút Chơi lại khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, Chiếc giỏ, Chiếc lá non và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chiếc giỏ sang trái – phải mượt mà ở cạnh dưới",
        "maxPoints": 2.0
      },
      {
        "criteria": "Lập trình Chiếc lá non rơi ngẫu nhiên, xử lý chạm hứng tăng điểm và quay lên đỉnh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian và thông báo kết quả rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện tươi sáng, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Chiếc giỏ nhận phím mũi tên trái/phải đổi X. Chiếc lá non đi tới (ngẫu nhiên -200..200, 160), giảm Y liên tục; chạm Chiếc giỏ tăng Điểm 1, phát pop và quay lên đỉnh.",
    "params": {
      "targetScore": 12,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E26-1.svg",
      "end": "assets/minh-hoa/D1-E26-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E27",
    "title": "THUYỀN ĐÓN QUÀ SÔNG HÀN",
    "topic": "Thể thao & Khám phá",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Trong ngày hội giao lưu thiếu nhi bên bờ sông Hàn, những chiếc đèn lồng nhỏ thả nhẹ từ trên xuống mặt sông lấp lánh. Em hãy điều khiển chiếc thuyền đón thật nhiều đèn lồng đẹp mắt nhé.",
    "sprites": [
      {
        "name": "Thuyền sông Hàn",
        "assetKey": "boat",
        "role": "Lướt ngang phía dưới đón đèn",
        "x": 0,
        "y": -125,
        "size": 82,
        "needSprite3": false
      },
      {
        "name": "Đèn lồng giấy",
        "assetKey": "lantern",
        "role": "Rơi nhẹ từ trên cao",
        "x": 50,
        "y": 155,
        "size": 70,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Thuyền sông Hàn ở cạnh dưới sân khấu, đặt Điểm = 0 và Thời gian = 45 giây.",
      "Dùng phím mũi tên Trái và Phải điều khiển Thuyền sông Hàn chạy ngang phía dưới, không vượt khỏi cạnh màn hình.",
      "Đèn lồng giấy xuất hiện ở tọa độ X ngẫu nhiên trên đỉnh (Y = 160) và rơi đều xuống dưới.",
      "Nếu Đèn lồng giấy chạm Thuyền sông Hàn thì tăng Điểm thêm 1, phát âm thanh và quay lại rơi từ trên xuống; hết 45 giây thì thông báo kết quả."
    ],
    "part2": [
      "Tăng nhẹ tốc độ rơi của Đèn lồng giấy sau mỗi 5 điểm ghi được.",
      "Thêm biến Điểm cao nhất lưu kỷ lục trong phiên chơi.",
      "Thêm hiệu ứng chúc mừng và nút Chơi lại khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, Thuyền sông Hàn, Đèn lồng giấy và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Thuyền sông Hàn sang trái – phải mượt mà ở cạnh dưới",
        "maxPoints": 2.0
      },
      {
        "criteria": "Lập trình Đèn lồng giấy rơi ngẫu nhiên, xử lý chạm hứng tăng điểm và quay lên đỉnh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian và thông báo kết quả rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện tươi sáng, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Thuyền sông Hàn nhận phím mũi tên trái/phải đổi X. Đèn lồng giấy đi tới (ngẫu nhiên -200..200, 160), giảm Y liên tục; chạm Thuyền sông Hàn tăng Điểm 1, phát pop và quay lên đỉnh.",
    "params": {
      "targetScore": 12,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E27-1.svg",
      "end": "assets/minh-hoa/D1-E27-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E28",
    "title": "ĐỐ VUI PHÉP CỘNG NHANH",
    "topic": "Học tập & Đố vui",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Chú mèo Scratch mở lớp ôn tập phép cộng hai số trong phạm vi 50 để giúp các bạn lớp 2 và lớp 3 tính nhẩm thật tự tin. Em hãy lập trình phần mềm hỏi đáp thân thiện này nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Thầy giáo nhí đặt câu hỏi",
        "x": -125,
        "y": -60,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Sách Toán minh họa",
        "x": 135,
        "y": -65,
        "size": 80,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, Mèo Scratch chào người chơi, đặt Điểm = 0 và giới thiệu bài đố vui gồm 10 câu hỏi.",
      "Lần lượt đặt từng câu hỏi rõ ràng bằng lệnh Hỏi và đợi học sinh nhập đáp án từ bàn phím.",
      "Kiểm tra câu trả lời: nếu đúng thì tăng Điểm, phát âm thanh vui và khen ngợi; nếu sai thì báo đáp án đúng để học sinh ghi nhớ.",
      "Sau đủ 10 câu hỏi, Mèo Scratch công bố tổng điểm và nói lời khích lệ."
    ],
    "part2": [
      "Cho người học nhập tên ở đầu chương trình để gọi tên thân mật khi khen thưởng.",
      "Thêm nút Chơi lại để luyện tập thêm lượt mới.",
      "Thêm hiệu ứng đổi trang phục hoặc âm thanh vỗ tay khi đạt điểm tối đa."
    ],
    "rubric": [
      {
        "criteria": "Thiết kế sân khấu, Mèo Scratch giới thiệu thân thiện và khởi tạo biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hiển thị chính xác chuỗi 10 câu hỏi theo đúng chủ đề",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án đúng/sai, cộng điểm và báo đáp án đúng khi trả lời nhầm",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tổng kết điểm sau lượt thi gọn gàng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Nội dung chuẩn xác, trình bày rõ đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Chỉ số (hoặc a, b, Kết quả). Mèo Scratch lặp 10 lần đặt câu hỏi bằng sensing_askandwait, so sánh Trả lời với đáp án đúng, cộng điểm và phát pop rồi tổng kết.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 10,
      "quizMode": "add"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E28-1.svg",
      "end": "assets/minh-hoa/D1-E28-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E29",
    "title": "CHẠM SAO BIỂN MỸ KHÊ",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trên bãi cát vàng mịn của biển Mỹ Khê, những ngôi sao biển sắc màu lúc ẩn lúc hiện theo từng con sóng nhỏ. Em hãy lập trình trò chơi nháy chuột vào ngôi sao biển để ghi điểm trong 35 giây nhé.",
    "sprites": [
      {
        "name": "Ngôi sao biển",
        "assetKey": "star",
        "role": "Xuất hiện ngẫu nhiên để nháy",
        "x": 0,
        "y": 10,
        "size": 88,
        "needSprite3": true
      },
      {
        "name": "Chú cua đỏ",
        "assetKey": "crab",
        "role": "Cổ vũ góc trái dưới",
        "x": -175,
        "y": -110,
        "size": 68,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Điểm = 0 và Thời gian = 35 giây; Chú cua đỏ cổ vũ người chơi bắt đầu.",
      "Ngôi sao biển liên tục chuyển sang tọa độ ngẫu nhiên mới sau mỗi 1,2 giây và đổi hiệu ứng màu sắc rực rỡ.",
      "Mỗi lần người chơi nháy chuột trúng Ngôi sao biển, phát âm thanh vui, tăng Điểm thêm 1 và nhảy ngay sang vị trí mới.",
      "Khi hết 35 giây, ẩn Ngôi sao biển và Chú cua đỏ thông báo tổng điểm đạt được."
    ],
    "part2": [
      "Thêm hiệu ứng phóng to nhẹ khi nháy trúng Ngôi sao biển.",
      "Thêm nút chọn 2 mức tốc độ Chậm và Nhanh.",
      "Thêm nút Chơi lại xuất hiện khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Ngôi sao biển, Chú cua đỏ và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Ngôi sao biển tự đổi vị trí ngẫu nhiên và đổi màu sắc theo chu kỳ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý sự kiện nháy chuột trúng Ngôi sao biển cộng điểm và phát âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian và công bố kết quả khi hết giờ",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, chạy mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Ngôi sao biển dùng sự kiện Khi bấm vào nhân vật này để cộng 1 Điểm, phát pop, đổi hiệu ứng màu và nhảy sang vị trí ngẫu nhiên. Sân khấu đếm ngược 35 giây rồi phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 35,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E29-1.svg",
      "end": "assets/minh-hoa/D1-E29-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E30",
    "title": "VẼ NGÔI NHÀ TRƯỜNG EM",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Nhân dịp kỷ niệm ngày thành lập trường, em hãy tạo bảng vẽ bằng bút màu trong Scratch để các bạn tự do vẽ mái trường yêu thương và bấm phím đổi màu thật nhanh chóng.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Vẽ theo chuột trên bảng kẻ ô",
        "x": 0,
        "y": 0,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Xóa toàn bộ nét vẽ",
        "x": 175,
        "y": 145,
        "size": 68,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Thêm phần mở rộng Bút vẽ (Pen); khi bấm lá cờ xanh thì xóa bảng, đặt Cỡ nét = 4 và cho Bút chì màu luôn đi theo con trỏ chuột.",
      "Khi nhấn giữ chuột trong vùng bảng vẽ (Y < 110) thì đặt bút vẽ nét liên tục; khi thả chuột ra thì nhấc bút lên.",
      "Bấm phím 1, 2, 3, 4 để đổi 4 màu bút khác nhau; bấm vào Nút Xóa bảng sẽ xóa sạch bảng vẽ.",
      "Bấm phím H tự vẽ hình vuông cạnh 80 bước; bấm phím T tự vẽ hình tam giác đều cạnh 80 bước."
    ],
    "part2": [
      "Thêm phím Lên/Xuống để tăng hoặc giảm biến Cỡ nét.",
      "Thêm phím C bật chế độ đổi màu cầu vồng khi vẽ.",
      "Thiết kế thêm các nút chọn màu trực quan bằng chuột."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo mở rộng Pen, xóa bảng và đặt bút đi theo chuột",
        "maxPoints": 1.5
      },
      {
        "criteria": "Vẽ tự do mượt mà khi nhấn giữ chuột (Y < 110)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đổi 4 màu bằng phím 1–4, vẽ hình vuông/tam giác và nút Xóa hoạt động chuẩn",
        "maxPoints": 2.5
      },
      {
        "criteria": "Hiển thị hướng dẫn phím gọn gàng trên sân khấu",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bảng vẽ sạch đẹp, không vẽ vệt thừa lên nút",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Mở rộng Pen. Biến: Cỡ nét. Bút chì màu đi tới con trỏ chuột; nếu chuột nhấn và Y chuột < 110 thì đặt bút, ngược lại nhấc bút. Phím 1–4 đổi màu; phím H/T dùng lặp vẽ hình vuông/tam giác; Nút Xóa bảng phát tin Xóa bảng.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E30-1.svg",
      "end": "assets/minh-hoa/D1-E30-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E31",
    "title": "RÙA BƠI VỀ TỔ ẤM",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chú rùa biển nhỏ muốn bơi từ góc trái hồ san hô sang ngôi sao đích bên phải để gặp đàn. Ở giữa có quả bóng nước trôi lên xuống, em hãy dẫn đường cho chú rùa đi thật an toàn nhé.",
    "sprites": [
      {
        "name": "Rùa biển xanh",
        "assetKey": "turtle",
        "role": "Bơi từ trái sang phải",
        "x": -190,
        "y": 0,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao đích",
        "assetKey": "star",
        "role": "Đích đến bên phải",
        "x": 190,
        "y": 0,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Bóng nước",
        "assetKey": "ball",
        "role": "Trôi lên xuống ở giữa",
        "x": 0,
        "y": 110,
        "size": 70,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Rùa biển xanh ở góc xuất phát bên trái, Ngôi sao đích ở bên phải và biến Điểm = 0.",
      "Dùng 4 phím mũi tên điều khiển Rùa biển xanh di chuyển về phía Ngôi sao đích.",
      "Chướng ngại vật tự động di chuyển lên xuống liên tục ở giữa sân khấu, chạm cạnh thì bật lại.",
      "Nếu Rùa biển xanh chạm chướng ngại vật thì quay về vị trí xuất phát; nếu chạm Ngôi sao đích thì cộng 1 điểm, phát âm thanh, quay về xuất phát và thắng khi đạt 3 điểm."
    ],
    "part2": [
      "Thêm chướng ngại vật thứ hai di chuyển với tốc độ khác để tăng thử thách.",
      "Thêm đồng hồ đo tổng thời gian hoàn thành 3 lượt.",
      "Hiển thị thông điệp chúc mừng khi về đích."
    ],
    "rubric": [
      {
        "criteria": "Bố trí Rùa biển xanh, Ngôi sao đích, chướng ngại vật và khởi tạo biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Rùa biển xanh di chuyển 4 hướng ổn định",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chướng ngại vật chuyển động tuần hoàn và bật cạnh đúng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý chạm cản về xuất phát; chạm Ngôi sao đích cộng điểm và thắng tại 3 điểm",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Sân khấu thoáng đẹp, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Chướng ngại vật di chuyển dọc giữa sân và bật lại khi chạm cạnh. Rùa biển xanh đi 4 hướng; chạm cản về xuất phát; chạm Ngôi sao đích +1 Điểm, phát pop, về xuất phát và thắng khi Điểm >= 3.",
    "params": {
      "targetScore": 3,
      "timeLimit": 55,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E31-1.svg",
      "end": "assets/minh-hoa/D1-E31-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E32",
    "title": "MÈO ĐỌC SÁCH HAY",
    "topic": "Học tập & Đố vui",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Trong ngày hội đọc sách ở thư viện trường, chú mèo Scratch đi quanh các giá sách để sưu tầm thật nhiều quyển truyện hay mang về góc đọc của lớp. Em hãy lập trình hỗ trợ chú mèo nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Đi 4 hướng thu thập sách",
        "x": -155,
        "y": -90,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Xuất hiện ngẫu nhiên trong thư viện",
        "x": 115,
        "y": 45,
        "size": 76,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Mèo Scratch ở vị trí xuất phát, đặt biến Điểm = 0 và Thời gian = 45 giây.",
      "Dùng 4 phím mũi tên để điều khiển Mèo Scratch di chuyển mượt mà khắp sân khấu, tự xoay hướng trái – phải hợp lý.",
      "Mỗi khi Mèo Scratch chạm Quyển sách, phát âm thanh vui, tăng Điểm thêm 1 và đưa Quyển sách tới vị trí ngẫu nhiên mới.",
      "Đồng hồ Thời gian đếm ngược về 0 (hoặc khi đạt 12 điểm) thì Mèo Scratch thông báo kết quả và dừng chương trình."
    ],
    "part2": [
      "Thêm hiệu ứng đổi màu sắc hoặc phóng to nhẹ cho Quyển sách mỗi khi xuất hiện mới.",
      "Thêm phông nền chúc mừng xuất hiện khi đạt mục tiêu điểm số.",
      "Bổ sung nút Chơi lại để học sinh bắt đầu lượt mới thuận tiện."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Mèo Scratch, Quyển sách và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch di chuyển 4 hướng mượt mà, đặt kiểu xoay phù hợp",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm Quyển sách cộng điểm, phát âm thanh và đổi vị trí ngẫu nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian, xử lý kết thúc và thông báo thành tích",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục hài hòa, chạy ổn định không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Mèo Scratch dùng vòng lặp liên tục kiểm tra 4 phím mũi tên. Quyển sách kiểm tra đang chạm Mèo Scratch để phát âm thanh pop, tăng Điểm 1 và đi tới vị trí ngẫu nhiên. Sân khấu đếm ngược 45 giây rồi phát tin Kết thúc.",
    "params": {
      "targetScore": 12,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E32-1.svg",
      "end": "assets/minh-hoa/D1-E32-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E33",
    "title": "CÁNH DIỀU KỂ CHUYỆN",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "story_scene",
    "story": "Một buổi chiều lộng gió, cánh diều nhỏ trò chuyện cùng đám mây trắng và bay qua công viên cây xanh đến bờ sông Hàn thơ mộng. Em hãy lập trình câu chuyện chuyển cảnh đầy màu sắc nhé.",
    "sprites": [
      {
        "name": "Cánh diều gió",
        "assetKey": "kite",
        "role": "Nhân vật chính bay lượn",
        "x": -130,
        "y": 30,
        "size": 76,
        "needSprite3": false
      },
      {
        "name": "Đám mây trắng",
        "assetKey": "cloud",
        "role": "Bạn đồng hành trên bầu trời",
        "x": 120,
        "y": 75,
        "size": 78,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      },
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, chuyển về phông nền cảnh 1, đặt biến Cảnh = 1, Điểm = 0 và đưa Cánh diều gió, Đám mây trắng về vị trí xuất phát.",
      "Cánh diều gió và Đám mây trắng thực hiện đoạn hội thoại ngắn giới thiệu bối cảnh câu chuyện bằng khối lệnh Nói trong ... giây kết hợp đổi trang phục nhẹ.",
      "Tự động chuyển sang phông nền cảnh tiếp theo, cập nhật biến Cảnh và tăng Điểm tương tác kèm âm thanh vui.",
      "Khi người xem nháy chuột vào Đám mây trắng sẽ nhận lời cảm ơn và cộng thêm 1 điểm; kết thúc câu chuyện nói thông điệp giáo dục."
    ],
    "part2": [
      "Thêm nút Chuyển cảnh thủ công cho phép người xem tự bấm sang cảnh tiếp theo.",
      "Thêm hiệu ứng âm thanh hoặc chuyển động mượt (lướt trong 1 giây) khi nhân vật di chuyển.",
      "Bổ sung câu hỏi trắc nghiệm nhỏ ở cuối câu chuyện để kiểm tra độ hiểu bài."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Cánh diều gió, Đám mây trắng và biến Cảnh, Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hội thoại rõ ràng, nhịp độ hợp lý không bị nói đè lên nhau",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển đổi phông nền mượt mà, cập nhật biến Cảnh và âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tương tác nháy chuột vào Đám mây trắng cộng điểm và kết thúc có thông điệp ý nghĩa",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Câu chuyện hồn nhiên, giàu giá trị giáo dục tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Cảnh, Điểm. Cánh diều gió và Đám mây trắng phối hợp bằng lệnh Đợi và Nói trong 2–2.5 giây; dùng chuyển phông nền, phát pop và tăng Điểm. Sự kiện nháy chuột vào Đám mây trắng cộng 1 Điểm.",
    "params": {
      "targetScore": 10,
      "timeLimit": 45,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E33-1.svg",
      "end": "assets/minh-hoa/D1-E33-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E34",
    "title": "HỨNG HOA PHƯỢNG ĐỎ",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Mùa hè đến, những bông hoa tươi thắm rơi nhẹ trên sân trường thân quen. Em hãy lập trình điều khiển chú mèo Scratch cầm giỏ đón thật nhiều bông hoa đẹp làm sổ lưu niệm cuối năm nhé.",
    "sprites": [
      {
        "name": "Chiếc giỏ",
        "assetKey": "bowl",
        "role": "Di chuyển ngang phía dưới",
        "x": 0,
        "y": -135,
        "size": 92,
        "needSprite3": false
      },
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Rơi từ trên cao xuống",
        "x": -50,
        "y": 155,
        "size": 72,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Chiếc giỏ ở cạnh dưới sân khấu, đặt Điểm = 0 và Thời gian = 45 giây.",
      "Dùng phím mũi tên Trái và Phải điều khiển Chiếc giỏ chạy ngang phía dưới, không vượt khỏi cạnh màn hình.",
      "Bông hoa xuất hiện ở tọa độ X ngẫu nhiên trên đỉnh (Y = 160) và rơi đều xuống dưới.",
      "Nếu Bông hoa chạm Chiếc giỏ thì tăng Điểm thêm 1, phát âm thanh và quay lại rơi từ trên xuống; hết 45 giây thì thông báo kết quả."
    ],
    "part2": [
      "Tăng nhẹ tốc độ rơi của Bông hoa sau mỗi 5 điểm ghi được.",
      "Thêm biến Điểm cao nhất lưu kỷ lục trong phiên chơi.",
      "Thêm hiệu ứng chúc mừng và nút Chơi lại khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, Chiếc giỏ, Bông hoa và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chiếc giỏ sang trái – phải mượt mà ở cạnh dưới",
        "maxPoints": 2.0
      },
      {
        "criteria": "Lập trình Bông hoa rơi ngẫu nhiên, xử lý chạm hứng tăng điểm và quay lên đỉnh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian và thông báo kết quả rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện tươi sáng, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Chiếc giỏ nhận phím mũi tên trái/phải đổi X. Bông hoa đi tới (ngẫu nhiên -200..200, 160), giảm Y liên tục; chạm Chiếc giỏ tăng Điểm 1, phát pop và quay lên đỉnh.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E34-1.svg",
      "end": "assets/minh-hoa/D1-E34-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E35",
    "title": "ĐỐ VUI ĐỘNG VẬT BIỂN",
    "topic": "Khoa học & Vũ trụ",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Hôm nay chú cá nhỏ tổ chức buổi đố vui khoa học về thiên nhiên quanh em để các bạn học sinh lớp 4 khám phá nhiều điều kỳ thú. Em hãy viết chương trình trắc nghiệm 6 câu hỏi ngắn nhé.",
    "sprites": [
      {
        "name": "Chú cá nhỏ",
        "assetKey": "fish",
        "role": "Người dẫn chương trình đố vui",
        "x": -130,
        "y": -50,
        "size": 86,
        "needSprite3": false
      },
      {
        "name": "Rùa biển xanh",
        "assetKey": "turtle",
        "role": "Bạn cổ vũ bên phải",
        "x": 135,
        "y": -60,
        "size": 80,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, Chú cá nhỏ chào người chơi, đặt Điểm = 0 và giới thiệu bài đố vui gồm 6 câu hỏi.",
      "Lần lượt đặt từng câu hỏi rõ ràng bằng lệnh Hỏi và đợi học sinh nhập đáp án từ bàn phím.",
      "Kiểm tra câu trả lời: nếu đúng thì tăng Điểm, phát âm thanh vui và khen ngợi; nếu sai thì báo đáp án đúng để học sinh ghi nhớ.",
      "Sau đủ 6 câu hỏi, Chú cá nhỏ công bố tổng điểm và nói lời khích lệ."
    ],
    "part2": [
      "Cho người học nhập tên ở đầu chương trình để gọi tên thân mật khi khen thưởng.",
      "Thêm nút Chơi lại để luyện tập thêm lượt mới.",
      "Thêm hiệu ứng đổi trang phục hoặc âm thanh vỗ tay khi đạt điểm tối đa."
    ],
    "rubric": [
      {
        "criteria": "Thiết kế sân khấu, Chú cá nhỏ giới thiệu thân thiện và khởi tạo biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hiển thị chính xác chuỗi 6 câu hỏi theo đúng chủ đề",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án đúng/sai, cộng điểm và báo đáp án đúng khi trả lời nhầm",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tổng kết điểm sau lượt thi gọn gàng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Nội dung chuẩn xác, trình bày rõ đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Chỉ số (hoặc a, b, Kết quả). Chú cá nhỏ lặp 6 lần đặt câu hỏi bằng sensing_askandwait, so sánh Trả lời với đáp án đúng, cộng điểm và phát pop rồi tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "science"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E35-1.svg",
      "end": "assets/minh-hoa/D1-E35-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E36",
    "title": "NHÁY CHUỘT CHỌN HOA",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trong vườn trường ngập nắng, những bông hoa rực rỡ liên tục nở ở nhiều vị trí khác nhau. Em hãy lập trình trò chơi nháy chuột nhanh vào bông hoa để thu thập hương sắc trong 35 giây nhé.",
    "sprites": [
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Đổi vị trí ngẫu nhiên trên vườn",
        "x": 0,
        "y": 10,
        "size": 88,
        "needSprite3": true
      },
      {
        "name": "Cánh bướm",
        "assetKey": "butterfly",
        "role": "Cổ vũ góc dưới",
        "x": -170,
        "y": -105,
        "size": 70,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Điểm = 0 và Thời gian = 35 giây; Cánh bướm cổ vũ người chơi bắt đầu.",
      "Bông hoa liên tục chuyển sang tọa độ ngẫu nhiên mới sau mỗi 1,2 giây và đổi hiệu ứng màu sắc rực rỡ.",
      "Mỗi lần người chơi nháy chuột trúng Bông hoa, phát âm thanh vui, tăng Điểm thêm 1 và nhảy ngay sang vị trí mới.",
      "Khi hết 35 giây, ẩn Bông hoa và Cánh bướm thông báo tổng điểm đạt được."
    ],
    "part2": [
      "Thêm hiệu ứng phóng to nhẹ khi nháy trúng Bông hoa.",
      "Thêm nút chọn 2 mức tốc độ Chậm và Nhanh.",
      "Thêm nút Chơi lại xuất hiện khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Bông hoa, Cánh bướm và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Bông hoa tự đổi vị trí ngẫu nhiên và đổi màu sắc theo chu kỳ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý sự kiện nháy chuột trúng Bông hoa cộng điểm và phát âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian và công bố kết quả khi hết giờ",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, chạy mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Bông hoa dùng sự kiện Khi bấm vào nhân vật này để cộng 1 Điểm, phát pop, đổi hiệu ứng màu và nhảy sang vị trí ngẫu nhiên. Sân khấu đếm ngược 35 giây rồi phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 35,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E36-1.svg",
      "end": "assets/minh-hoa/D1-E36-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E37",
    "title": "CÚP VÀNG SÂN TRƯỜNG",
    "topic": "Thể thao & Khám phá",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Trong giờ thể dục vui khỏe, chú mèo Scratch chạy từ vạch xuất phát sang phía bên kia sân để chạm vào chiếc cúp vàng trong khi tránh quả bóng lăn ngang giữa sân.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Chạy 4 hướng tới cúp vàng",
        "x": -190,
        "y": 0,
        "size": 66,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Mục tiêu bên phải sân",
        "x": 190,
        "y": 0,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Quả bóng",
        "assetKey": "ball",
        "role": "Lăn lên xuống ở giữa sân",
        "x": 0,
        "y": 115,
        "size": 70,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Mèo Scratch ở góc xuất phát bên trái, Cúp vàng ở bên phải và biến Điểm = 0.",
      "Dùng 4 phím mũi tên điều khiển Mèo Scratch di chuyển về phía Cúp vàng.",
      "Chướng ngại vật tự động di chuyển lên xuống liên tục ở giữa sân khấu, chạm cạnh thì bật lại.",
      "Nếu Mèo Scratch chạm chướng ngại vật thì quay về vị trí xuất phát; nếu chạm Cúp vàng thì cộng 1 điểm, phát âm thanh, quay về xuất phát và thắng khi đạt 3 điểm."
    ],
    "part2": [
      "Thêm chướng ngại vật thứ hai di chuyển với tốc độ khác để tăng thử thách.",
      "Thêm đồng hồ đo tổng thời gian hoàn thành 3 lượt.",
      "Hiển thị thông điệp chúc mừng khi về đích."
    ],
    "rubric": [
      {
        "criteria": "Bố trí Mèo Scratch, Cúp vàng, chướng ngại vật và khởi tạo biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch di chuyển 4 hướng ổn định",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chướng ngại vật chuyển động tuần hoàn và bật cạnh đúng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý chạm cản về xuất phát; chạm Cúp vàng cộng điểm và thắng tại 3 điểm",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Sân khấu thoáng đẹp, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Chướng ngại vật di chuyển dọc giữa sân và bật lại khi chạm cạnh. Mèo Scratch đi 4 hướng; chạm cản về xuất phát; chạm Cúp vàng +1 Điểm, phát pop, về xuất phát và thắng khi Điểm >= 3.",
    "params": {
      "targetScore": 3,
      "timeLimit": 55,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E37-1.svg",
      "end": "assets/minh-hoa/D1-E37-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E38",
    "title": "TÌM QUẢ NGỌT RỪNG XANH",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Buổi sáng trong lành trên núi Sơn Trà, chú chim cánh cụt du khách đi dạo quanh khu rừng xanh tìm những quả táo ngọt mang về chia cho các bạn nhỏ. Em hãy lập trình hành trình dễ thương này nhé.",
    "sprites": [
      {
        "name": "Chim cánh cụt",
        "assetKey": "penguin",
        "role": "Di chuyển 4 hướng tìm táo",
        "x": -155,
        "y": -90,
        "size": 76,
        "needSprite3": false
      },
      {
        "name": "Quả táo",
        "assetKey": "apple",
        "role": "Xuất hiện ngẫu nhiên trên đồi",
        "x": 115,
        "y": 45,
        "size": 72,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Chim cánh cụt ở vị trí xuất phát, đặt biến Điểm = 0 và Thời gian = 45 giây.",
      "Dùng 4 phím mũi tên để điều khiển Chim cánh cụt di chuyển mượt mà khắp sân khấu, tự xoay hướng trái – phải hợp lý.",
      "Mỗi khi Chim cánh cụt chạm Quả táo, phát âm thanh vui, tăng Điểm thêm 1 và đưa Quả táo tới vị trí ngẫu nhiên mới.",
      "Đồng hồ Thời gian đếm ngược về 0 (hoặc khi đạt 12 điểm) thì Chim cánh cụt thông báo kết quả và dừng chương trình."
    ],
    "part2": [
      "Thêm hiệu ứng đổi màu sắc hoặc phóng to nhẹ cho Quả táo mỗi khi xuất hiện mới.",
      "Thêm phông nền chúc mừng xuất hiện khi đạt mục tiêu điểm số.",
      "Bổ sung nút Chơi lại để học sinh bắt đầu lượt mới thuận tiện."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Chim cánh cụt, Quả táo và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chim cánh cụt di chuyển 4 hướng mượt mà, đặt kiểu xoay phù hợp",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm Quả táo cộng điểm, phát âm thanh và đổi vị trí ngẫu nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian, xử lý kết thúc và thông báo thành tích",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục hài hòa, chạy ổn định không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Chim cánh cụt dùng vòng lặp liên tục kiểm tra 4 phím mũi tên. Quả táo kiểm tra đang chạm Chim cánh cụt để phát âm thanh pop, tăng Điểm 1 và đi tới vị trí ngẫu nhiên. Sân khấu đếm ngược 45 giây rồi phát tin Kết thúc.",
    "params": {
      "targetScore": 12,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E38-1.svg",
      "end": "assets/minh-hoa/D1-E38-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E39",
    "title": "TIẾNG ANH CÙNG MÈO NHỎ",
    "topic": "Học tập & Đố vui",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Để giúp các bạn tiểu học nhớ nhanh từ vựng tiếng Anh quen thuộc hàng ngày, chú mèo Scratch mở góc hỏi đáp 6 từ vựng đơn giản với phần thưởng là những tràng pháo tay vui nhộn.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Bạn nhỏ đố từ vựng",
        "x": -130,
        "y": -55,
        "size": 86,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Từ điển tiếng Anh",
        "x": 140,
        "y": -60,
        "size": 78,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, Mèo Scratch chào người chơi, đặt Điểm = 0 và giới thiệu bài đố vui gồm 6 câu hỏi.",
      "Lần lượt đặt từng câu hỏi rõ ràng bằng lệnh Hỏi và đợi học sinh nhập đáp án từ bàn phím.",
      "Kiểm tra câu trả lời: nếu đúng thì tăng Điểm, phát âm thanh vui và khen ngợi; nếu sai thì báo đáp án đúng để học sinh ghi nhớ.",
      "Sau đủ 6 câu hỏi, Mèo Scratch công bố tổng điểm và nói lời khích lệ."
    ],
    "part2": [
      "Cho người học nhập tên ở đầu chương trình để gọi tên thân mật khi khen thưởng.",
      "Thêm nút Chơi lại để luyện tập thêm lượt mới.",
      "Thêm hiệu ứng đổi trang phục hoặc âm thanh vỗ tay khi đạt điểm tối đa."
    ],
    "rubric": [
      {
        "criteria": "Thiết kế sân khấu, Mèo Scratch giới thiệu thân thiện và khởi tạo biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hiển thị chính xác chuỗi 6 câu hỏi theo đúng chủ đề",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án đúng/sai, cộng điểm và báo đáp án đúng khi trả lời nhầm",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tổng kết điểm sau lượt thi gọn gàng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Nội dung chuẩn xác, trình bày rõ đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Chỉ số (hoặc a, b, Kết quả). Mèo Scratch lặp 6 lần đặt câu hỏi bằng sensing_askandwait, so sánh Trả lời với đáp án đúng, cộng điểm và phát pop rồi tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "vocab"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E39-1.svg",
      "end": "assets/minh-hoa/D1-E39-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E40",
    "title": "BÚT VẼ HÌNH VUÔNG XINH",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Em hãy tạo phần mềm vẽ sáng tạo cho phép học sinh vừa vẽ tự do bằng chuột vừa bấm phím H để vẽ hình vuông, phím T để vẽ hình tam giác đều nhiều màu sắc trên bảng kẻ ô.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Bút vẽ đa năng",
        "x": 0,
        "y": 0,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Làm sạch bảng vẽ",
        "x": 175,
        "y": 145,
        "size": 68,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Thêm phần mở rộng Bút vẽ (Pen); khi bấm lá cờ xanh thì xóa bảng, đặt Cỡ nét = 4 và cho Bút chì màu luôn đi theo con trỏ chuột.",
      "Khi nhấn giữ chuột trong vùng bảng vẽ (Y < 110) thì đặt bút vẽ nét liên tục; khi thả chuột ra thì nhấc bút lên.",
      "Bấm phím 1, 2, 3, 4 để đổi 4 màu bút khác nhau; bấm vào Nút Xóa bảng sẽ xóa sạch bảng vẽ.",
      "Bấm phím H tự vẽ hình vuông cạnh 80 bước; bấm phím T tự vẽ hình tam giác đều cạnh 80 bước."
    ],
    "part2": [
      "Thêm phím Lên/Xuống để tăng hoặc giảm biến Cỡ nét.",
      "Thêm phím C bật chế độ đổi màu cầu vồng khi vẽ.",
      "Thiết kế thêm các nút chọn màu trực quan bằng chuột."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo mở rộng Pen, xóa bảng và đặt bút đi theo chuột",
        "maxPoints": 1.5
      },
      {
        "criteria": "Vẽ tự do mượt mà khi nhấn giữ chuột (Y < 110)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đổi 4 màu bằng phím 1–4, vẽ hình vuông/tam giác và nút Xóa hoạt động chuẩn",
        "maxPoints": 2.5
      },
      {
        "criteria": "Hiển thị hướng dẫn phím gọn gàng trên sân khấu",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bảng vẽ sạch đẹp, không vẽ vệt thừa lên nút",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Mở rộng Pen. Biến: Cỡ nét. Bút chì màu đi tới con trỏ chuột; nếu chuột nhấn và Y chuột < 110 thì đặt bút, ngược lại nhấc bút. Phím 1–4 đổi màu; phím H/T dùng lặp vẽ hình vuông/tam giác; Nút Xóa bảng phát tin Xóa bảng.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E40-1.svg",
      "end": "assets/minh-hoa/D1-E40-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E41",
    "title": "CHUYẾN THĂM BÃI BIỂN ĐẸP",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "story_scene",
    "story": "Ngày nghỉ lễ, chú cua đỏ dẫn chú cá nhỏ đi thăm bãi biển sạch đẹp và nhắc nhở mọi người cùng chung tay giữ gìn đại dương xanh. Em hãy dựng hoạt cảnh hội thoại 2 cảnh thật sinh động nhé.",
    "sprites": [
      {
        "name": "Chú cua đỏ",
        "assetKey": "crab",
        "role": "Chủ nhà giới thiệu bãi biển",
        "x": -130,
        "y": -90,
        "size": 76,
        "needSprite3": false
      },
      {
        "name": "Chú cá nhỏ",
        "assetKey": "fish",
        "role": "Người bạn cùng trò chuyện",
        "x": 120,
        "y": -45,
        "size": 78,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, chuyển về phông nền cảnh 1, đặt biến Cảnh = 1, Điểm = 0 và đưa Chú cua đỏ, Chú cá nhỏ về vị trí xuất phát.",
      "Chú cua đỏ và Chú cá nhỏ thực hiện đoạn hội thoại ngắn giới thiệu bối cảnh câu chuyện bằng khối lệnh Nói trong ... giây kết hợp đổi trang phục nhẹ.",
      "Tự động chuyển sang phông nền cảnh tiếp theo, cập nhật biến Cảnh và tăng Điểm tương tác kèm âm thanh vui.",
      "Khi người xem nháy chuột vào Chú cá nhỏ sẽ nhận lời cảm ơn và cộng thêm 1 điểm; kết thúc câu chuyện nói thông điệp giáo dục."
    ],
    "part2": [
      "Thêm nút Chuyển cảnh thủ công cho phép người xem tự bấm sang cảnh tiếp theo.",
      "Thêm hiệu ứng âm thanh hoặc chuyển động mượt (lướt trong 1 giây) khi nhân vật di chuyển.",
      "Bổ sung câu hỏi trắc nghiệm nhỏ ở cuối câu chuyện để kiểm tra độ hiểu bài."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Chú cua đỏ, Chú cá nhỏ và biến Cảnh, Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hội thoại rõ ràng, nhịp độ hợp lý không bị nói đè lên nhau",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển đổi phông nền mượt mà, cập nhật biến Cảnh và âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tương tác nháy chuột vào Chú cá nhỏ cộng điểm và kết thúc có thông điệp ý nghĩa",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Câu chuyện hồn nhiên, giàu giá trị giáo dục tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Cảnh, Điểm. Chú cua đỏ và Chú cá nhỏ phối hợp bằng lệnh Đợi và Nói trong 2–2.5 giây; dùng chuyển phông nền, phát pop và tăng Điểm. Sự kiện nháy chuột vào Chú cá nhỏ cộng 1 Điểm.",
    "params": {
      "targetScore": 10,
      "timeLimit": 45,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E41-1.svg",
      "end": "assets/minh-hoa/D1-E41-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E42",
    "title": "ĐÓN NỐT NHẠC LỚP EM",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Trong tiết sinh hoạt văn nghệ, những nốt nhạc sắc màu nhẹ nhàng bay từ trên bảng xuống. Em hãy điều khiển chú rô-bốt trợ lý di chuyển sang trái – phải đón thật nhiều nốt nhạc vui nhé.",
    "sprites": [
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Di chuyển ngang đón nốt nhạc",
        "x": 0,
        "y": -125,
        "size": 78,
        "needSprite3": false
      },
      {
        "name": "Nốt nhạc vui",
        "assetKey": "music",
        "role": "Rơi đều từ cạnh trên",
        "x": -30,
        "y": 155,
        "size": 72,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Rô-bốt trợ lý ở cạnh dưới sân khấu, đặt Điểm = 0 và Thời gian = 45 giây.",
      "Dùng phím mũi tên Trái và Phải điều khiển Rô-bốt trợ lý chạy ngang phía dưới, không vượt khỏi cạnh màn hình.",
      "Nốt nhạc vui xuất hiện ở tọa độ X ngẫu nhiên trên đỉnh (Y = 160) và rơi đều xuống dưới.",
      "Nếu Nốt nhạc vui chạm Rô-bốt trợ lý thì tăng Điểm thêm 1, phát âm thanh và quay lại rơi từ trên xuống; hết 45 giây thì thông báo kết quả."
    ],
    "part2": [
      "Tăng nhẹ tốc độ rơi của Nốt nhạc vui sau mỗi 5 điểm ghi được.",
      "Thêm biến Điểm cao nhất lưu kỷ lục trong phiên chơi.",
      "Thêm hiệu ứng chúc mừng và nút Chơi lại khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, Rô-bốt trợ lý, Nốt nhạc vui và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Rô-bốt trợ lý sang trái – phải mượt mà ở cạnh dưới",
        "maxPoints": 2.0
      },
      {
        "criteria": "Lập trình Nốt nhạc vui rơi ngẫu nhiên, xử lý chạm hứng tăng điểm và quay lên đỉnh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian và thông báo kết quả rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện tươi sáng, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Rô-bốt trợ lý nhận phím mũi tên trái/phải đổi X. Nốt nhạc vui đi tới (ngẫu nhiên -200..200, 160), giảm Y liên tục; chạm Rô-bốt trợ lý tăng Điểm 1, phát pop và quay lên đỉnh.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E42-1.svg",
      "end": "assets/minh-hoa/D1-E42-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E43",
    "title": "NHÁY CHUỘT BẮT PHA LÊ",
    "topic": "Khoa học & Vũ trụ",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trong phòng thí nghiệm ánh sáng, những viên pha lê lấp lánh xuất hiện ngẫu nhiên khắp màn hình. Em hãy viết trò chơi nháy chuột nhanh vào viên pha lê để thu thập ánh sáng trong 35 giây nhé.",
    "sprites": [
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Đổi vị trí ngẫu nhiên và đổi màu",
        "x": 0,
        "y": 15,
        "size": 86,
        "needSprite3": true
      },
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Đứng góc trái cổ vũ",
        "x": -175,
        "y": -105,
        "size": 68,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Điểm = 0 và Thời gian = 35 giây; Rô-bốt trợ lý cổ vũ người chơi bắt đầu.",
      "Viên pha lê liên tục chuyển sang tọa độ ngẫu nhiên mới sau mỗi 1,2 giây và đổi hiệu ứng màu sắc rực rỡ.",
      "Mỗi lần người chơi nháy chuột trúng Viên pha lê, phát âm thanh vui, tăng Điểm thêm 1 và nhảy ngay sang vị trí mới.",
      "Khi hết 35 giây, ẩn Viên pha lê và Rô-bốt trợ lý thông báo tổng điểm đạt được."
    ],
    "part2": [
      "Thêm hiệu ứng phóng to nhẹ khi nháy trúng Viên pha lê.",
      "Thêm nút chọn 2 mức tốc độ Chậm và Nhanh.",
      "Thêm nút Chơi lại xuất hiện khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Viên pha lê, Rô-bốt trợ lý và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Viên pha lê tự đổi vị trí ngẫu nhiên và đổi màu sắc theo chu kỳ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý sự kiện nháy chuột trúng Viên pha lê cộng điểm và phát âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian và công bố kết quả khi hết giờ",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, chạy mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Viên pha lê dùng sự kiện Khi bấm vào nhân vật này để cộng 1 Điểm, phát pop, đổi hiệu ứng màu và nhảy sang vị trí ngẫu nhiên. Sân khấu đếm ngược 35 giây rồi phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 35,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E43-1.svg",
      "end": "assets/minh-hoa/D1-E43-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E44",
    "title": "AN TOÀN ĐƯỜNG PHỐ VUI",
    "topic": "An toàn & Kỹ năng sống",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Chú mèo Scratch và chiếc xe buýt trường học cùng tổ chức buổi đố vui 6 tình huống ứng xử văn minh, an toàn cho học sinh tiểu học. Em hãy lập trình phần mềm trắc nghiệm hữu ích này nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Người dẫn chương trình",
        "x": -135,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Xe buýt trường",
        "assetKey": "bus",
        "role": "Minh họa an toàn giao thông",
        "x": 135,
        "y": -60,
        "size": 62,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, Mèo Scratch chào người chơi, đặt Điểm = 0 và giới thiệu bài đố vui gồm 6 câu hỏi.",
      "Lần lượt đặt từng câu hỏi rõ ràng bằng lệnh Hỏi và đợi học sinh nhập đáp án từ bàn phím.",
      "Kiểm tra câu trả lời: nếu đúng thì tăng Điểm, phát âm thanh vui và khen ngợi; nếu sai thì báo đáp án đúng để học sinh ghi nhớ.",
      "Sau đủ 6 câu hỏi, Mèo Scratch công bố tổng điểm và nói lời khích lệ."
    ],
    "part2": [
      "Cho người học nhập tên ở đầu chương trình để gọi tên thân mật khi khen thưởng.",
      "Thêm nút Chơi lại để luyện tập thêm lượt mới.",
      "Thêm hiệu ứng đổi trang phục hoặc âm thanh vỗ tay khi đạt điểm tối đa."
    ],
    "rubric": [
      {
        "criteria": "Thiết kế sân khấu, Mèo Scratch giới thiệu thân thiện và khởi tạo biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hiển thị chính xác chuỗi 6 câu hỏi theo đúng chủ đề",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án đúng/sai, cộng điểm và báo đáp án đúng khi trả lời nhầm",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tổng kết điểm sau lượt thi gọn gàng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Nội dung chuẩn xác, trình bày rõ đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Chỉ số (hoặc a, b, Kết quả). Mèo Scratch lặp 6 lần đặt câu hỏi bằng sensing_askandwait, so sánh Trả lời với đáp án đúng, cộng điểm và phát pop rồi tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "safety"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E44-1.svg",
      "end": "assets/minh-hoa/D1-E44-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E45",
    "title": "ONG NHỎ QUA ĐỒNG CỎ",
    "topic": "Thể thao & Khám phá",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chú ong chăm chỉ cần mang mật từ góc trái đồng cỏ đến chiếc cúp hoa ở bờ bên phải, tránh chạm phải đám mây gió đang bay lên xuống ở giữa sân khấu.",
    "sprites": [
      {
        "name": "Chú ong",
        "assetKey": "bee",
        "role": "Bay 4 hướng đến mục tiêu",
        "x": -190,
        "y": 0,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Đích đến phía phải",
        "x": 190,
        "y": 0,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Đám mây gió",
        "assetKey": "cloud",
        "role": "Bay lên xuống ở giữa",
        "x": 0,
        "y": 110,
        "size": 72,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Đồng cỏ xanh mát",
        "assetKey": "meadow"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Chú ong ở góc xuất phát bên trái, Cúp vàng ở bên phải và biến Điểm = 0.",
      "Dùng 4 phím mũi tên điều khiển Chú ong di chuyển về phía Cúp vàng.",
      "Chướng ngại vật tự động di chuyển lên xuống liên tục ở giữa sân khấu, chạm cạnh thì bật lại.",
      "Nếu Chú ong chạm chướng ngại vật thì quay về vị trí xuất phát; nếu chạm Cúp vàng thì cộng 1 điểm, phát âm thanh, quay về xuất phát và thắng khi đạt 3 điểm."
    ],
    "part2": [
      "Thêm chướng ngại vật thứ hai di chuyển với tốc độ khác để tăng thử thách.",
      "Thêm đồng hồ đo tổng thời gian hoàn thành 3 lượt.",
      "Hiển thị thông điệp chúc mừng khi về đích."
    ],
    "rubric": [
      {
        "criteria": "Bố trí Chú ong, Cúp vàng, chướng ngại vật và khởi tạo biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chú ong di chuyển 4 hướng ổn định",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chướng ngại vật chuyển động tuần hoàn và bật cạnh đúng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý chạm cản về xuất phát; chạm Cúp vàng cộng điểm và thắng tại 3 điểm",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Sân khấu thoáng đẹp, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Chướng ngại vật di chuyển dọc giữa sân và bật lại khi chạm cạnh. Chú ong đi 4 hướng; chạm cản về xuất phát; chạm Cúp vàng +1 Điểm, phát pop, về xuất phát và thắng khi Điểm >= 3.",
    "params": {
      "targetScore": 3,
      "timeLimit": 55,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E45-1.svg",
      "end": "assets/minh-hoa/D1-E45-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E46",
    "title": "ĐỊA DANH VIỆT NAM ĐẸP",
    "topic": "Học tập & Đố vui",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Qua 6 câu hỏi ngắn gần gũi về Hà Nội, Đà Nẵng, Vịnh Hạ Long và đất nước Việt Nam tươi đẹp, em hãy lập trình để chú mèo Scratch giúp các bạn nhỏ thêm yêu quê hương mình nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Hướng dẫn viên nhí",
        "x": -130,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Thuyền sông Hàn",
        "assetKey": "boat",
        "role": "Hình ảnh quê hương",
        "x": 140,
        "y": -60,
        "size": 76,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, Mèo Scratch chào người chơi, đặt Điểm = 0 và giới thiệu bài đố vui gồm 6 câu hỏi.",
      "Lần lượt đặt từng câu hỏi rõ ràng bằng lệnh Hỏi và đợi học sinh nhập đáp án từ bàn phím.",
      "Kiểm tra câu trả lời: nếu đúng thì tăng Điểm, phát âm thanh vui và khen ngợi; nếu sai thì báo đáp án đúng để học sinh ghi nhớ.",
      "Sau đủ 6 câu hỏi, Mèo Scratch công bố tổng điểm và nói lời khích lệ."
    ],
    "part2": [
      "Cho người học nhập tên ở đầu chương trình để gọi tên thân mật khi khen thưởng.",
      "Thêm nút Chơi lại để luyện tập thêm lượt mới.",
      "Thêm hiệu ứng đổi trang phục hoặc âm thanh vỗ tay khi đạt điểm tối đa."
    ],
    "rubric": [
      {
        "criteria": "Thiết kế sân khấu, Mèo Scratch giới thiệu thân thiện và khởi tạo biến Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hiển thị chính xác chuỗi 6 câu hỏi theo đúng chủ đề",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án đúng/sai, cộng điểm và báo đáp án đúng khi trả lời nhầm",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tổng kết điểm sau lượt thi gọn gàng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Nội dung chuẩn xác, trình bày rõ đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Chỉ số (hoặc a, b, Kết quả). Mèo Scratch lặp 6 lần đặt câu hỏi bằng sensing_askandwait, so sánh Trả lời với đáp án đúng, cộng điểm và phát pop rồi tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "geography"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E46-1.svg",
      "end": "assets/minh-hoa/D1-E46-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E47",
    "title": "GẶP GỠ BẠN RÔ-BỐT",
    "topic": "Khoa học & Vũ trụ",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "story_scene",
    "story": "Trong giờ Tin học vui vẻ, chú mèo Scratch lần đầu trò chuyện cùng bạn rô-bốt thông minh về cách học lập trình khối lệnh và cùng bước lên sân khấu trình diễn sản phẩm sáng tạo.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Học sinh tò mò",
        "x": -135,
        "y": -85,
        "size": 76,
        "needSprite3": false
      },
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Bạn hướng dẫn lập trình",
        "x": 125,
        "y": -80,
        "size": 76,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, chuyển về phông nền cảnh 1, đặt biến Cảnh = 1, Điểm = 0 và đưa Mèo Scratch, Rô-bốt trợ lý về vị trí xuất phát.",
      "Mèo Scratch và Rô-bốt trợ lý thực hiện đoạn hội thoại ngắn giới thiệu bối cảnh câu chuyện bằng khối lệnh Nói trong ... giây kết hợp đổi trang phục nhẹ.",
      "Tự động chuyển sang phông nền cảnh tiếp theo, cập nhật biến Cảnh và tăng Điểm tương tác kèm âm thanh vui.",
      "Khi người xem nháy chuột vào Rô-bốt trợ lý sẽ nhận lời cảm ơn và cộng thêm 1 điểm; kết thúc câu chuyện nói thông điệp giáo dục."
    ],
    "part2": [
      "Thêm nút Chuyển cảnh thủ công cho phép người xem tự bấm sang cảnh tiếp theo.",
      "Thêm hiệu ứng âm thanh hoặc chuyển động mượt (lướt trong 1 giây) khi nhân vật di chuyển.",
      "Bổ sung câu hỏi trắc nghiệm nhỏ ở cuối câu chuyện để kiểm tra độ hiểu bài."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Mèo Scratch, Rô-bốt trợ lý và biến Cảnh, Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hội thoại rõ ràng, nhịp độ hợp lý không bị nói đè lên nhau",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển đổi phông nền mượt mà, cập nhật biến Cảnh và âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tương tác nháy chuột vào Rô-bốt trợ lý cộng điểm và kết thúc có thông điệp ý nghĩa",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Câu chuyện hồn nhiên, giàu giá trị giáo dục tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Cảnh, Điểm. Mèo Scratch và Rô-bốt trợ lý phối hợp bằng lệnh Đợi và Nói trong 2–2.5 giây; dùng chuyển phông nền, phát pop và tăng Điểm. Sự kiện nháy chuột vào Rô-bốt trợ lý cộng 1 Điểm.",
    "params": {
      "targetScore": 10,
      "timeLimit": 45,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E47-1.svg",
      "end": "assets/minh-hoa/D1-E47-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E48",
    "title": "NHẶT VỎ CHAI BỜ SÔNG",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Dọc bờ sông Hàn sau buổi dã ngoại có vài vỏ chai nhựa bị bỏ quên. Em hãy lập trình điều khiển chú mèo Scratch đi thu gom sạch vỏ chai để dòng sông quê hương luôn trong xanh nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Đi 4 hướng thu gom chai",
        "x": -155,
        "y": -85,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Vỏ chai nhựa",
        "assetKey": "trash",
        "role": "Xuất hiện ngẫu nhiên ven sông",
        "x": 110,
        "y": -35,
        "size": 72,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Mèo Scratch ở vị trí xuất phát, đặt biến Điểm = 0 và Thời gian = 45 giây.",
      "Dùng 4 phím mũi tên để điều khiển Mèo Scratch di chuyển mượt mà khắp sân khấu, tự xoay hướng trái – phải hợp lý.",
      "Mỗi khi Mèo Scratch chạm Vỏ chai nhựa, phát âm thanh vui, tăng Điểm thêm 1 và đưa Vỏ chai nhựa tới vị trí ngẫu nhiên mới.",
      "Đồng hồ Thời gian đếm ngược về 0 (hoặc khi đạt 12 điểm) thì Mèo Scratch thông báo kết quả và dừng chương trình."
    ],
    "part2": [
      "Thêm hiệu ứng đổi màu sắc hoặc phóng to nhẹ cho Vỏ chai nhựa mỗi khi xuất hiện mới.",
      "Thêm phông nền chúc mừng xuất hiện khi đạt mục tiêu điểm số.",
      "Bổ sung nút Chơi lại để học sinh bắt đầu lượt mới thuận tiện."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Mèo Scratch, Vỏ chai nhựa và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch di chuyển 4 hướng mượt mà, đặt kiểu xoay phù hợp",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý chạm Vỏ chai nhựa cộng điểm, phát âm thanh và đổi vị trí ngẫu nhiên",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian, xử lý kết thúc và thông báo thành tích",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục hài hòa, chạy ổn định không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Mèo Scratch dùng vòng lặp liên tục kiểm tra 4 phím mũi tên. Vỏ chai nhựa kiểm tra đang chạm Mèo Scratch để phát âm thanh pop, tăng Điểm 1 và đi tới vị trí ngẫu nhiên. Sân khấu đếm ngược 45 giây rồi phát tin Kết thúc.",
    "params": {
      "targetScore": 12,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E48-1.svg",
      "end": "assets/minh-hoa/D1-E48-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E49",
    "title": "HỨNG GIỌT MƯA RỪNG XANH",
    "topic": "Môi trường & Thiên nhiên",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Khu rừng xanh Sơn Trà đón cơn mưa mát lành sau ngày nắng ấm. Em hãy điều khiển thùng nước xanh hứng thật nhiều giọt mưa trong lành để chăm sóc vườn ươm cây giống của trường nhé.",
    "sprites": [
      {
        "name": "Thùng tái chế",
        "assetKey": "bin",
        "role": "Hứng giọt nước ở cạnh dưới",
        "x": 0,
        "y": -130,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Giọt nước",
        "assetKey": "water",
        "role": "Rơi từ trên cao xuống",
        "x": 40,
        "y": 155,
        "size": 70,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Thùng tái chế ở cạnh dưới sân khấu, đặt Điểm = 0 và Thời gian = 45 giây.",
      "Dùng phím mũi tên Trái và Phải điều khiển Thùng tái chế chạy ngang phía dưới, không vượt khỏi cạnh màn hình.",
      "Giọt nước xuất hiện ở tọa độ X ngẫu nhiên trên đỉnh (Y = 160) và rơi đều xuống dưới.",
      "Nếu Giọt nước chạm Thùng tái chế thì tăng Điểm thêm 1, phát âm thanh và quay lại rơi từ trên xuống; hết 45 giây thì thông báo kết quả."
    ],
    "part2": [
      "Tăng nhẹ tốc độ rơi của Giọt nước sau mỗi 5 điểm ghi được.",
      "Thêm biến Điểm cao nhất lưu kỷ lục trong phiên chơi.",
      "Thêm hiệu ứng chúc mừng và nút Chơi lại khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, Thùng tái chế, Giọt nước và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Thùng tái chế sang trái – phải mượt mà ở cạnh dưới",
        "maxPoints": 2.0
      },
      {
        "criteria": "Lập trình Giọt nước rơi ngẫu nhiên, xử lý chạm hứng tăng điểm và quay lên đỉnh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian và thông báo kết quả rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện tươi sáng, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Thùng tái chế nhận phím mũi tên trái/phải đổi X. Giọt nước đi tới (ngẫu nhiên -200..200, 160), giảm Y liên tục; chạm Thùng tái chế tăng Điểm 1, phát pop và quay lên đỉnh.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E49-1.svg",
      "end": "assets/minh-hoa/D1-E49-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-E50",
    "title": "NHÁY CHẠM ĐÈN SÔNG HÀN",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "easy",
    "levelLabel": "Dễ",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Buổi tối bên bờ sông Hàn lung linh ánh đèn lồng đầy màu sắc. Em hãy lập trình trò chơi nháy chuột vào đèn lồng đang tỏa sáng để ghi thật nhiều điểm trong 35 giây nhé.",
    "sprites": [
      {
        "name": "Đèn lồng giấy",
        "assetKey": "lantern",
        "role": "Xuất hiện ngẫu nhiên trên nền trời",
        "x": 0,
        "y": 20,
        "size": 86,
        "needSprite3": true
      },
      {
        "name": "Thuyền sông Hàn",
        "assetKey": "boat",
        "role": "Neo nhẹ góc dưới",
        "x": -165,
        "y": -110,
        "size": 68,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Điểm = 0 và Thời gian = 35 giây; Thuyền sông Hàn cổ vũ người chơi bắt đầu.",
      "Đèn lồng giấy liên tục chuyển sang tọa độ ngẫu nhiên mới sau mỗi 1,2 giây và đổi hiệu ứng màu sắc rực rỡ.",
      "Mỗi lần người chơi nháy chuột trúng Đèn lồng giấy, phát âm thanh vui, tăng Điểm thêm 1 và nhảy ngay sang vị trí mới.",
      "Khi hết 35 giây, ẩn Đèn lồng giấy và Thuyền sông Hàn thông báo tổng điểm đạt được."
    ],
    "part2": [
      "Thêm hiệu ứng phóng to nhẹ khi nháy trúng Đèn lồng giấy.",
      "Thêm nút chọn 2 mức tốc độ Chậm và Nhanh.",
      "Thêm nút Chơi lại xuất hiện khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, nhân vật Đèn lồng giấy, Thuyền sông Hàn và biến Điểm, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Đèn lồng giấy tự đổi vị trí ngẫu nhiên và đổi màu sắc theo chu kỳ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý sự kiện nháy chuột trúng Đèn lồng giấy cộng điểm và phát âm thanh",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đếm ngược thời gian và công bố kết quả khi hết giờ",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, chạy mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố cục sân khấu hài hòa, màu sắc tươi sáng gần gũi học sinh tiểu học Đà Nẵng.",
      "Hiệu ứng chuyển động, âm thanh phản hồi sinh động và hợp lý.",
      "Kịch bản gọn gàng, đặt tên biến tiếng Việt rõ nghĩa."
    ],
    "answerGuide": "Biến: Điểm, Thời gian. Đèn lồng giấy dùng sự kiện Khi bấm vào nhân vật này để cộng 1 Điểm, phát pop, đổi hiệu ứng màu và nhảy sang vị trí ngẫu nhiên. Sân khấu đếm ngược 35 giây rồi phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 35,
      "speed": 6,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-E50-1.svg",
      "end": "assets/minh-hoa/D1-E50-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M01",
    "title": "VƯỜN TÁO SẠCH ĐẸP",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Vườn cây ăn quả sau trường vào mùa thu hoạch. Em hãy lập trình điều khiển chiếc giỏ hứng thật nhiều quả táo chín, đồng thời khéo léo tránh những chiếc lá khô rơi lẫn để giỏ trái cây luôn sạch đẹp.",
    "sprites": [
      {
        "name": "Chiếc giỏ",
        "assetKey": "bowl",
        "role": "Hứng quả táo ở cạnh dưới",
        "x": 0,
        "y": -135,
        "size": 90,
        "needSprite3": false
      },
      {
        "name": "Quả táo",
        "assetKey": "apple",
        "role": "Rơi từ trên xuống, hứng được +1 điểm",
        "x": -80,
        "y": 155,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Lá khô",
        "assetKey": "leaf",
        "role": "Vật cần tránh, chạm vào mất 1 năng lượng",
        "x": 90,
        "y": 155,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi động màn chơi",
        "x": 0,
        "y": -20,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      },
      {
        "name": "Bầu trời xanh",
        "assetKey": "bluesky"
      }
    ],
    "part1": [
      "Thiết kế màn hình mở đầu với tiêu đề và Nút Bắt đầu; bấm Nút Bắt đầu sẽ phát tin Bắt đầu, ẩn nút và vào màn chơi.",
      "Khởi tạo Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây; điều khiển Chiếc giỏ sang trái/phải bằng phím mũi tên.",
      "Quả táo và Lá khô cùng rơi từ các vị trí X ngẫu nhiên trên đỉnh sân khấu với tốc độ khác nhau.",
      "Hứng trúng Quả táo cộng 1 điểm và phát âm thanh vui; chạm nhầm Lá khô trừ 1 Năng lượng; khi Năng lượng = 0 hoặc hết giờ thì phát tin Kết thúc và công bố điểm."
    ],
    "part2": [
      "Khi Điểm đạt từ 10 trở lên, tự động tăng cấp độ (Cấp độ = 2) làm tốc độ rơi nhanh hơn một chút.",
      "Thêm nút Chơi lại xuất hiện khi kết thúc để bắt đầu lượt mới mà không cần bấm lại lá cờ xanh.",
      "Thêm hiệu ứng chuyển phông nền chúc mừng khi hoàn thành lượt chơi với từ 15 điểm trở lên."
    ],
    "rubric": [
      {
        "criteria": "Màn hình khởi đầu với Nút Bắt đầu phát tin nhắn điều phối đúng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chiếc giỏ và khởi tạo đầy đủ 3 biến Điểm, Năng lượng, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý Quả táo rơi cộng điểm và Lá khô rơi trừ năng lượng chính xác",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện kết thúc khi hết giờ hoặc Năng lượng = 0, dừng gọn các nhân vật",
        "maxPoints": 1.5
      },
      {
        "criteria": "Phần mở rộng sáng tạo (tăng cấp độ, chơi lại, hiệu ứng)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Thẩm mỹ tốt, tổ chức khối lệnh khoa học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phân biệt trực quan giữa quả chín cần hứng và lá khô cần tránh.",
      "Hệ thống phát tin nhắn Bắt đầu / Kết thúc mạch lạc, không bị chạy chồng lặp.",
      "Có cấp độ tăng dần và nút Chơi lại tiện lợi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian, Cấp độ. Nút Bắt đầu phát tin Bắt đầu rồi ẩn đi. Quả táo rơi tăng Điểm; Lá khô rơi giảm Năng lượng; khi Năng lượng <= 0 hoặc Thời gian = 0 phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M01-1.svg",
      "end": "assets/minh-hoa/D1-M01-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M02",
    "title": "CHÚ MÈO BẢO VỆ VƯỜN",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Khu vườn sinh học của lớp đang trồng nhiều khóm hoa mới. Em hãy giúp chú mèo Scratch di chuyển khắp vườn thu thập các giọt nước tưới cây, đồng thời tránh hòn đá lăn ngang lối đi.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Nhân vật di chuyển 4 hướng",
        "x": -160,
        "y": -90,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Giọt nước",
        "assetKey": "water",
        "role": "Mục tiêu cộng điểm",
        "x": 110,
        "y": 50,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Hòn đá",
        "assetKey": "obstacle",
        "role": "Chướng ngại vật di chuyển tuần hoàn",
        "x": 0,
        "y": 20,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Nút vào màn chơi",
        "x": 0,
        "y": -25,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      },
      {
        "name": "Đồng cỏ xanh mát",
        "assetKey": "meadow"
      }
    ],
    "part1": [
      "Có màn hình chào với Nút Bắt đầu; khi bấm nút sẽ phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3, Thời gian = 50 giây.",
      "Điều khiển Mèo Scratch di chuyển 4 hướng bằng các phím mũi tên và đổi trang phục khi bước đi.",
      "Mỗi khi chạm Giọt nước, cộng 1 điểm, phát âm thanh và đưa Giọt nước đến tọa độ ngẫu nhiên mới.",
      "Hòn đá tự động trượt qua lại giữa sân khấu; nếu Mèo Scratch chạm Hòn đá thì trừ 1 Năng lượng, đưa Mèo về góc xuất phát (-160, -90); hết Năng lượng hoặc hết giờ thì kết thúc."
    ],
    "part2": [
      "Khi Điểm đạt 8, chuyển sang phông nền Đồng cỏ xanh mát và tăng nhẹ tốc độ Hòn đá.",
      "Thêm hiệu ứng nhấp nháy trong 0,5 giây khi Mèo Scratch bị trừ năng lượng để người chơi dễ nhận biết.",
      "Thêm nút Chơi lại khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn chào, Nút Bắt đầu và khởi tạo biến Điểm, Năng lượng, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch 4 hướng mượt, có hoạt ảnh bước đi",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý thu thập Giọt nước và chướng ngại vật Hòn đá trừ năng lượng",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện kết thúc và thông báo tổng kết rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Tính năng mở rộng sáng tạo (chuyển cảnh, hiệu ứng, chơi lại)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục rõ ràng, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Chuyển cảnh mượt khi đạt mốc điểm tạo cảm giác tiến bộ.",
      "Hiệu ứng cảnh báo khi va chạm giúp học sinh phản xạ tốt hơn.",
      "Cân đối kích thước nhân vật hợp lý trên sân khấu 480×360."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Mèo Scratch điều khiển 4 hướng; chạm Giọt nước +1 Điểm; chạm Hòn đá -1 Năng lượng và về (-160,-90). Hòn đá lặp di chuyển và bật lại khi chạm cạnh.",
    "params": {
      "targetScore": 15,
      "timeLimit": 50,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M02-1.svg",
      "end": "assets/minh-hoa/D1-M02-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M03",
    "title": "TRẠM HỌC PHÉP TÍNH",
    "topic": "Học tập & Đố vui",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Rô-bốt học tập mở trạm rèn luyện Toán nhanh với hai chế độ Cộng và Nhân. Em hãy thiết kế phần mềm có màn hình chọn chế độ, chấm điểm 10 câu và trao huy hiệu sao cho các bạn học giỏi.",
    "sprites": [
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Đặt câu hỏi và chấm điểm",
        "x": -135,
        "y": -55,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Huy hiệu hiển thị khi trả lời đúng",
        "x": 140,
        "y": 50,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào bài luyện tập",
        "x": 0,
        "y": -10,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình khởi đầu giới thiệu Trạm học phép tính với Nút Bắt đầu; khi bấm sẽ phát tin Bắt đầu và hỏi tên học sinh.",
      "Khởi tạo Điểm = 0, Năng lượng = 3 và chạy chuỗi 8 câu hỏi ngẫu nhiên xen kẽ giữa phép cộng (số 10–30) và phép nhân (2–9).",
      "Trả lời đúng tăng Điểm thêm 1, phát âm thanh vui và Ngôi sao xoay một vòng chúc mừng; trả lời sai trừ 1 Năng lượng và hiển thị kết quả đúng.",
      "Khi hoàn thành 8 câu hoặc Năng lượng = 0, chuyển sang phông nền Sân khấu hội diễn, gọi tên học sinh cùng lời khen và tổng điểm."
    ],
    "part2": [
      "Cho phép chọn mức Dễ (phạm vi nhỏ) hoặc Khó (số lớn hơn) ngay từ màn hình đầu.",
      "Thêm đồng hồ tính tổng thời gian hoàn thành 8 câu hỏi.",
      "Thêm nút Luyện lại để quay về màn hình mở đầu."
    ],
    "rubric": [
      {
        "criteria": "Màn hình mở đầu, nhập tên người học và phát tin Bắt đầu",
        "maxPoints": 1.5
      },
      {
        "criteria": "Sinh ngẫu nhiên 8 câu hỏi xen kẽ phép cộng và phép nhân chính xác",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đúng/sai, quản lý Điểm và Năng lượng cùng phản hồi Ngôi sao",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển sang Sân khấu hội diễn tổng kết có gọi tên người chơi",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Trình bày khoa học, font chữ và bố cục dễ đọc",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Lời chúc cá nhân hóa theo tên học sinh tạo động lực học tập.",
      "Phối hợp hiệu ứng xoay Ngôi sao khi trả lời đúng rất sinh động.",
      "Có nút quay về màn hình chính không cần khởi động lại dự án."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Trả lời đúng, Kết thúc. Biến: Điểm, Năng lượng, Tên, Loại phép tính, a, b, Kết quả. Lặp 8 lần chọn ngẫu nhiên phép cộng hoặc nhân, kiểm tra Trả lời, cập nhật Điểm và Năng lượng.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 8,
      "quizMode": "mixed"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M03-1.svg",
      "end": "assets/minh-hoa/D1-M03-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M04",
    "title": "KHÁM PHÁ HÀNH TINH XANH",
    "topic": "Khoa học & Vũ trụ",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chiếc tên lửa khám phá đang đưa các nhà khoa học nhí từ trạm xuất phát tới hành tinh xanh. Trên hành trình có hai thiên thạch nhỏ di chuyển ngang, em hãy dẫn đường cho tên lửa an toàn vượt qua.",
    "sprites": [
      {
        "name": "Tên lửa nhỏ",
        "assetKey": "rocket",
        "role": "Di chuyển từ dưới lên chạm mục tiêu",
        "x": 0,
        "y": -140,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao đích",
        "assetKey": "star",
        "role": "Trạm hành tinh xanh ở phía trên",
        "x": 0,
        "y": 145,
        "size": 80,
        "needSprite3": false
      },
      {
        "name": "Thiên thạch 1",
        "assetKey": "obstacle",
        "role": "Trượt ngang tầng thấp",
        "x": -160,
        "y": -35,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Thiên thạch 2",
        "assetKey": "obstacle",
        "role": "Trượt ngang tầng cao",
        "x": 160,
        "y": 55,
        "size": 65,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Khi bấm lá cờ xanh, đặt Tên lửa nhỏ ở (0, -140), Điểm = 0, Năng lượng = 3 và Thời gian = 50 giây.",
      "Điều khiển Tên lửa nhỏ bay 4 hướng bằng các phím mũi tên; mũi tên lửa hướng theo chiều di chuyển.",
      "Thiên thạch 1 và Thiên thạch 2 tự động di chuyển ngang ngược chiều nhau ở hai độ cao khác nhau, chạm cạnh thì bật lại.",
      "Nếu chạm Thiên thạch thì trừ 1 Năng lượng và đưa Tên lửa về (0, -140); nếu chạm Ngôi sao đích thì tăng Điểm thêm 1, phát âm thanh, quay lại vạch xuất phát; đạt 5 điểm sẽ chiến thắng."
    ],
    "part2": [
      "Sau mỗi điểm ghi được, tăng nhẹ tốc độ của cả hai Thiên thạch để tạo cảm giác chinh phục.",
      "Thêm màn hình mở đầu với nút Bắt đầu và nút Chơi lại khi kết thúc.",
      "Hiển thị thông báo chúc mừng kèm số năng lượng còn lại khi chiến thắng."
    ],
    "rubric": [
      {
        "criteria": "Bố trí sân khấu vũ trụ, 4 nhân vật và khởi tạo biến chuẩn xác",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Tên lửa 4 hướng mượt và xoay mũi theo hướng bay",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hai Thiên thạch chuyển động ngược chiều ổn định, xử lý va chạm trừ năng lượng",
        "maxPoints": 2.5
      },
      {
        "criteria": "Xử lý chạm đích cộng điểm, điều kiện thắng 5 điểm hoặc thua khi hết năng lượng/giờ",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành tính năng mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hài hòa thẩm mỹ, chạy mượt không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Hai thiên thạch chạy lệch pha và khác tốc độ tạo nhịp điệu hấp dẫn.",
      "Hiển thị rõ điểm, năng lượng và thời gian ở góc trên sân khấu.",
      "Có màn hình thắng/thua riêng biệt rõ ràng."
    ],
    "answerGuide": "Biến: Điểm, Năng lượng, Thời gian. Thiên thạch 1 (Y=-35) và Thiên thạch 2 (Y=55) di chuyển ngang tốc độ khác nhau, bật lại khi chạm cạnh. Tên lửa chạm thiên thạch -> -1 Năng lượng, về (0,-140); chạm Ngôi sao -> +1 Điểm, về (0,-140), đủ 5 điểm thắng.",
    "params": {
      "targetScore": 5,
      "timeLimit": 50,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M04-1.svg",
      "end": "assets/minh-hoa/D1-M04-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M05",
    "title": "NHỊP ĐIỆU SÂN KHẤU",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Đội văn nghệ trường đang tập luyện chương trình chào mừng ngày Nhà giáo Việt Nam. Em hãy lập trình trò chơi nháy đúng nốt nhạc sáng màu và tránh nháy nhầm đám mây xám để giữ trọn nhịp điệu nhé.",
    "sprites": [
      {
        "name": "Nốt nhạc vui",
        "assetKey": "music",
        "role": "Nháy trúng cộng 1 điểm",
        "x": -80,
        "y": 40,
        "size": 85,
        "needSprite3": true
      },
      {
        "name": "Đám mây xám",
        "assetKey": "cloud",
        "role": "Nháy nhầm trừ 1 năng lượng",
        "x": 100,
        "y": -30,
        "size": 80,
        "needSprite3": true
      },
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Nhạc trưởng cổ vũ",
        "x": -175,
        "y": -110,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Mở màn biểu diễn",
        "x": 0,
        "y": -10,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút sẽ phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 40 giây.",
      "Nốt nhạc vui và Đám mây xám cùng tự động chuyển tới vị trí ngẫu nhiên mới sau mỗi 1,1 giây.",
      "Nháy chuột trúng Nốt nhạc vui tăng Điểm thêm 1, phát âm thanh vui và đổi màu nốt nhạc; nháy nhầm Đám mây xám trừ 1 Năng lượng và Mèo Scratch nhắc nhẹ.",
      "Khi hết 40 giây hoặc Năng lượng = 0, ẩn các vật thể, Mèo Scratch tổng kết điểm biểu diễn."
    ],
    "part2": [
      "Khi đạt từ 10 điểm trở lên, rút ngắn thời gian chuyển vị trí còn 0,8 giây để tăng độ nhanh tay.",
      "Thêm nút Chơi lại và hiển thị danh hiệu (Nhạc công nhí / Nghệ sĩ tài năng) theo mức điểm.",
      "Cho Mèo Scratch nhảy múa đổi trang phục theo nhịp."
    ],
    "rubric": [
      {
        "criteria": "Màn chào có Nút Bắt đầu và khởi tạo biến Điểm, Năng lượng, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Nốt nhạc và Đám mây tự chuyển vị trí ngẫu nhiên ổn định",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bắt sự kiện nháy chuột đúng/nhầm cập nhật Điểm và Năng lượng chính xác",
        "maxPoints": 2.0
      },
      {
        "criteria": "Điều kiện kết thúc theo thời gian hoặc năng lượng và thông báo kết quả",
        "maxPoints": 1.5
      },
      {
        "criteria": "Thực hiện mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Sân khấu đẹp mắt, điều khiển nhạy",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phân biệt rõ đối tượng cộng điểm và đối tượng cần tránh bằng màu sắc và hình dáng.",
      "Có hệ thống danh hiệu khen thưởng theo điểm số.",
      "Hoạt ảnh Mèo Scratch sinh động."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Nốt nhạc được bấm -> +1 Điểm, pop, đổi vị trí. Đám mây được bấm -> -1 Năng lượng, đổi vị trí. Hết 40 giây hoặc Năng lượng = 0 phát tin Kết thúc.",
    "params": {
      "targetScore": 16,
      "timeLimit": 40,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M05-1.svg",
      "end": "assets/minh-hoa/D1-M05-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M06",
    "title": "XƯỞNG VẼ THÔNG MINH",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Em hãy thiết kế một phần mềm vẽ tranh đơn giản có bảng chọn màu sắc, nút đổi độ dày nét vẽ và chức năng vẽ hình mẫu tự động để các bạn nhỏ thỏa sức sáng tạo.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Vẽ theo chuột hoặc vẽ hình mẫu",
        "x": 0,
        "y": 0,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Nút Màu đỏ",
        "assetKey": "ball",
        "role": "Đổi bút sang màu đỏ",
        "x": -195,
        "y": 140,
        "size": 55,
        "needSprite3": true
      },
      {
        "name": "Nút Màu xanh",
        "assetKey": "ball",
        "role": "Đổi bút sang màu xanh dương",
        "x": -145,
        "y": 140,
        "size": 55,
        "needSprite3": true
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Xóa toàn bộ nét vẽ",
        "x": 175,
        "y": 140,
        "size": 68,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Thêm phần mở rộng Bút vẽ (Pen); khi bấm lá cờ xanh, xóa bảng, đặt Cỡ nét = 4 và bố trí các nút màu, nút Xóa gọn gàng phía trên.",
      "Bút chì màu đi theo con trỏ chuột; nhấn giữ chuột ở vùng bảng vẽ (Y < 110) thì đặt bút vẽ, thả chuột thì nhấc bút.",
      "Nháy vào Nút Màu đỏ hoặc Nút Màu xanh sẽ phát tin nhắn đổi màu bút tương ứng; bấm Nút Xóa bảng sẽ xóa toàn bộ tranh.",
      "Bấm phím H sẽ tự động vẽ một hình vuông cạnh 80 bước tại vị trí hiện tại; bấm phím T sẽ tự động vẽ một hình tam giác đều cạnh 80 bước."
    ],
    "part2": [
      "Bổ sung thêm 2 nút màu (Xanh lá, Vàng cam) và 2 phím (+/-) tăng giảm Cỡ nét.",
      "Thêm phím S để tự động vẽ hình ngôi sao 5 cánh hoặc bông hoa nhiều cánh bằng vòng lặp.",
      "Hiển thị thanh trạng thái nhỏ báo màu bút và cỡ nét đang chọn."
    ],
    "rubric": [
      {
        "criteria": "Bố trí bảng vẽ, thanh công cụ nút màu và nút Xóa không vẽ đè lên nút",
        "maxPoints": 2.0
      },
      {
        "criteria": "Vẽ tự do theo chuột mượt mà bằng mở rộng Pen",
        "maxPoints": 1.5
      },
      {
        "criteria": "Chức năng phát tin đổi màu và nút Xóa bảng hoạt động chính xác",
        "maxPoints": 1.5
      },
      {
        "criteria": "Vẽ tự động đúng hình vuông (phím H) và tam giác đều (phím T)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hoàn thành mở rộng (thêm màu, đổi cỡ nét, vẽ bông hoa/ngôi sao)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện trực quan, dễ thao tác cho học sinh tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Giới hạn vùng vẽ Y < 110 giúp bấm nút công cụ không để lại vệt mực thừa.",
      "Tích hợp vẽ hình hình học tự động bằng vòng lặp rất sáng tạo.",
      "Bảng màu đẹp mắt, cân đối."
    ],
    "answerGuide": "Mở rộng Pen. Tin nhắn: Màu đỏ, Màu xanh, Xóa bảng. Biến: Cỡ nét. Bút chì kiểm tra chuột nhấn VÀ tọa độ Y chuột < 110 mới đặt bút. Sự kiện phím H lặp 4 lần (di chuyển 80, xoay phải 90); phím T lặp 3 lần (di chuyển 80, xoay phải 120).",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M06-1.svg",
      "end": "assets/minh-hoa/D1-M06-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M07",
    "title": "ONG CHĂM VƯỢT GIÓ",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Trên cánh đồng hoa mùa hạ đôi khi xuất hiện những đám mây gió thổi ngang. Em hãy điều khiển chú ong khéo léo thu thập mật hoa đạt mục tiêu mà không chạm vào đám mây gió.",
    "sprites": [
      {
        "name": "Chú ong",
        "assetKey": "bee",
        "role": "Bay 4 hướng thu mật hoa",
        "x": -170,
        "y": -80,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Mục tiêu +1 điểm",
        "x": 110,
        "y": 60,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Đám mây gió",
        "assetKey": "cloud",
        "role": "Trôi ngang sân khấu cần tránh",
        "x": 0,
        "y": 10,
        "size": 80,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu hành trình",
        "x": 0,
        "y": -25,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Đồng cỏ xanh mát",
        "assetKey": "meadow"
      },
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; khi bấm sẽ phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Chú ong bay 4 hướng bằng phím mũi tên, xoay hướng trái – phải tự nhiên.",
      "Chạm Bông hoa cộng 1 điểm, phát âm thanh và đổi vị trí Bông hoa ngẫu nhiên; Đám mây gió tự bay ngang sân khấu và bật lại khi chạm cạnh.",
      "Nếu Chú ong chạm Đám mây gió thì trừ 1 Năng lượng và đưa về vị trí (-170, -80); kết thúc khi Năng lượng = 0 hoặc hết 45 giây."
    ],
    "part2": [
      "Khi Điểm đạt 8, chuyển sang phông nền Khu vườn hoa lá và tăng tốc độ Đám mây gió.",
      "Thêm ngôi sao thưởng xuất hiện ngẫu nhiên giúp hồi thêm 1 Năng lượng (tối đa 3).",
      "Thêm nút Chơi lại ở màn hình kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn chào, Nút Bắt đầu và khởi tạo biến Điểm, Năng lượng, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chú ong bay 4 hướng tự nhiên",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý chạm Bông hoa cộng điểm và Đám mây gió trừ năng lượng",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện kết thúc theo thời gian/năng lượng và thông báo tổng kết",
        "maxPoints": 1.5
      },
      {
        "criteria": "Thực hiện mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, chạy mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Cơ chế chuyển cảnh khi đạt 8 điểm tạo hứng thú khám phá.",
      "Vật phẩm hồi năng lượng giúp cân bằng độ khó thông minh.",
      "Hình ảnh tươi sáng, hợp lứa tuổi tiểu học."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Chú ong đi 4 hướng; Bông hoa chạm ong +1 Điểm; Đám mây gió di chuyển ngang, chạm ong -1 Năng lượng và đưa ong về góc trái dưới.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M07-1.svg",
      "end": "assets/minh-hoa/D1-M07-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M08",
    "title": "BẢO VỆ NGUỒN NƯỚC",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Dòng sông quê hương cần được giữ sạch sẽ khỏi rác thải nhựa. Em hãy lập trình điều khiển chiếc thùng xanh đón giọt nước sạch tưới cây hay phân loại chai nhựa đúng mục tiêu theo yêu cầu màn chơi.",
    "sprites": [
      {
        "name": "Chiếc giỏ",
        "assetKey": "bowl",
        "role": "Hứng giọt nước sạch phía dưới",
        "x": 0,
        "y": -130,
        "size": 90,
        "needSprite3": false
      },
      {
        "name": "Giọt nước",
        "assetKey": "water",
        "role": "Hứng trúng +1 điểm",
        "x": -70,
        "y": 155,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Vỏ chai nhựa",
        "assetKey": "trash",
        "role": "Chạm vào trừ 1 năng lượng",
        "x": 80,
        "y": 155,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi động trò chơi",
        "x": 0,
        "y": -15,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời xanh",
        "assetKey": "bluesky"
      },
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      }
    ],
    "part1": [
      "Màn hình mở đầu có tiêu đề và Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3, Thời gian = 45 giây.",
      "Điều khiển Chiếc giỏ chạy ngang phía dưới bằng phím mũi tên Trái, Phải.",
      "Giọt nước và Vỏ chai nhựa cùng rơi ngẫu nhiên từ cạnh trên sân khấu.",
      "Hứng trúng Giọt nước cộng 1 điểm và phát âm thanh; chạm phải Vỏ chai nhựa trừ 1 Năng lượng; hết giờ hoặc Năng lượng = 0 thì thông báo kết quả."
    ],
    "part2": [
      "Khi đạt 10 điểm, đổi phông nền sang Công viên cây xanh tươi tốt và tăng tốc độ rơi.",
      "Thêm hiệu ứng báo nháy màu khi hứng nhầm Vỏ chai nhựa.",
      "Hiển thị thông điệp bảo vệ nguồn nước và nút Chơi lại."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu với Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chiếc giỏ trái – phải nhạy, không tràn lề",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý đồng thời Giọt nước (+1 điểm) và Vỏ chai nhựa (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Xử lý kết thúc sạch sẽ và thông báo thành tích",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Thông điệp giáo dục tốt, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ý nghĩa bảo vệ nguồn nước sạch lồng ghép tự nhiên qua luật chơi.",
      "Chuyển phông nền công viên xanh khi đạt 10 điểm rất thưởng mắt.",
      "Quản lý vòng lặp bằng tin nhắn gọn gàng."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Chiếc giỏ đi trái/phải. Giọt nước rơi cộng điểm; Vỏ chai nhựa rơi trừ năng lượng. Hết 45s hoặc Năng lượng <= 0 phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M08-1.svg",
      "end": "assets/minh-hoa/D1-M08-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M09",
    "title": "ĐỐ VUI KHOA HỌC VUI",
    "topic": "Khoa học & Vũ trụ",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Câu lạc bộ Khoa học nhí tổ chức buổi hỏi đáp thú vị về tự nhiên và hành tinh quanh em. Em hãy lập trình phần mềm trắc nghiệm 6 câu hỏi ngắn cùng chú mèo Scratch dẫn chương trình nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "MC đọc câu hỏi khoa học",
        "x": -135,
        "y": -55,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Sách bách khoa minh họa",
        "x": 140,
        "y": -60,
        "size": 80,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào vòng đố vui",
        "x": 0,
        "y": -10,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm vào sẽ phát tin Bắt đầu, đặt Điểm = 0 và tạo danh sách gồm 6 câu hỏi Khoa học tự nhiên tiểu học cùng danh sách 6 đáp án tương ứng.",
      "Lần lượt hiển thị từng câu hỏi (ví dụ: 'Hành tinh nào gần Mặt Trời nhất?', 'Cây xanh quang hợp cần ánh sáng gì?', 'Nước sôi ở bao nhiêu độ C?'...) dưới dạng chọn A/B/C và chờ học sinh nhập chữ cái đáp án.",
      "Nếu trả lời đúng tăng Điểm thêm 1, phát âm thanh vui và Mèo Scratch khen; nếu sai thì hiện đáp án đúng để học sinh ghi nhớ.",
      "Sau đủ 6 câu hỏi, Mèo Scratch thông báo số câu đúng và khen tặng danh hiệu Nhà khoa học nhí nếu đúng từ 5 câu trở lên."
    ],
    "part2": [
      "Bổ sung nút Gợi ý cho phép xem gợi ý ngắn tối đa 2 lần trong suốt bài thi.",
      "Lưu tên người chơi và hiển thị bảng tổng kết trên phông nền Bầu trời sao đêm.",
      "Thêm nút Chơi lại để học sinh ôn tập lại từ đầu."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu và tổ chức đúng 2 danh sách Câu hỏi – Đáp án (đủ 6 câu)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Duyệt tuần tự 6 câu hỏi và nhận câu trả lời từ bàn phím",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án đúng/sai, cộng điểm và giải thích đáp án đúng",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tổng kết điểm và trao danh hiệu khi hoàn thành",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (gợi ý, cá nhân hóa, chơi lại)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Nội dung câu hỏi chính xác kiến thức tiểu học, giao diện gọn",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Sử dụng Danh sách (List) gọn gàng thay vì lặp code dài dòng.",
      "Chức năng Gợi ý giới hạn số lần dùng rất hay và thực tế.",
      "Câu hỏi khoa học chuẩn xác, gần gũi chương trình lớp 4–5."
    ],
    "answerGuide": "Danh sách: Câu hỏi, Đáp án. Biến: Điểm, Chỉ số câu. Mèo Scratch lặp 6 lần lấy phần tử thứ (Chỉ số câu) trong danh sách Câu hỏi để hỏi và so sánh với phần tử tương ứng trong danh sách Đáp án.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "science"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M09-1.svg",
      "end": "assets/minh-hoa/D1-M09-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M10",
    "title": "CÁNH CỤT VƯỢT BĂNG",
    "topic": "Thể thao & Khám phá",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chú chim cánh cụt cần mang giỏ quà sang bên kia bãi băng để kịp buổi liên hoan mùa đông. Giữa đường có hai khối băng trượt ngang qua lại, em hãy điều khiển chú cánh cụt di chuyển thật khéo léo.",
    "sprites": [
      {
        "name": "Chim cánh cụt",
        "assetKey": "penguin",
        "role": "Di chuyển từ trái sang phải tới đích",
        "x": -190,
        "y": 0,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Điểm đích phía bên phải",
        "x": 190,
        "y": 0,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Khối băng 1",
        "assetKey": "obstacle",
        "role": "Trượt lên xuống ở cột X = -40",
        "x": -40,
        "y": 110,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Khối băng 2",
        "assetKey": "obstacle",
        "role": "Trượt lên xuống ở cột X = 70",
        "x": 70,
        "y": -110,
        "size": 65,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời xanh",
        "assetKey": "bluesky"
      }
    ],
    "part1": [
      "Khi bắt đầu, đặt Chim cánh cụt ở (-190, 0), Viên pha lê ở (190, 0), biến Điểm = 0, Năng lượng = 3 và Thời gian = 50 giây.",
      "Điều khiển Chim cánh cụt đi 4 hướng bằng các phím mũi tên.",
      "Khối băng 1 và Khối băng 2 tự động di chuyển lên xuống ngược chiều nhau ở hai cột giữa sân khấu.",
      "Chạm Khối băng sẽ trừ 1 Năng lượng và đưa Chim cánh cụt về (-190, 0); chạm Viên pha lê tăng Điểm thêm 1, phát âm thanh, quay lại xuất phát và thắng khi đạt 5 điểm."
    ],
    "part2": [
      "Thêm màn hình mở đầu có nút Bắt đầu và hướng dẫn phím điều khiển.",
      "Tăng dần tốc độ trượt của Khối băng sau mỗi điểm ghi được.",
      "Thêm nút Chơi lại khi kết thúc lượt chơi."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo sân khấu, 4 nhân vật và biến Điểm, Năng lượng, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chim cánh cụt 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hai Khối băng chuyển động ngược chiều ổn định, xử lý va chạm trừ năng lượng",
        "maxPoints": 2.5
      },
      {
        "criteria": "Xử lý chạm đích cộng điểm, thắng tại 5 điểm hoặc thua khi hết năng lượng/giờ",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sạch đẹp, vận hành ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bố trí khoảng cách giữa 2 cột băng vừa đủ tạo thử thách hợp lý.",
      "Tăng tốc độ theo điểm số tạo nhịp chơi cuốn hút.",
      "Phản hồi âm thanh và lời thoại rõ ràng."
    ],
    "answerGuide": "Biến: Điểm, Năng lượng, Thời gian. Khối băng 1 (X=-40) và Khối băng 2 (X=70) chạy dọc trục Y, bật lại ở cạnh. Chim cánh cụt chạm băng -> -1 Năng lượng về (-190,0); chạm Viên pha lê -> +1 Điểm về (-190,0), đủ 5 điểm thắng.",
    "params": {
      "targetScore": 5,
      "timeLimit": 50,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M10-1.svg",
      "end": "assets/minh-hoa/D1-M10-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M11",
    "title": "SĂN SAO CHỮ CÁI",
    "topic": "Học tập & Đố vui",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Để rèn phản xạ quan sát nhanh các ngôi sao mục tiêu, em hãy tạo trò chơi nháy đúng Ngôi sao vàng đang bay lơ lửng trên bầu trời và tránh nháy vào Quả bóng đen nhỏ để ghi thật nhiều điểm.",
    "sprites": [
      {
        "name": "Ngôi sao vàng",
        "assetKey": "star",
        "role": "Mục tiêu cần nháy (+1 điểm)",
        "x": -60,
        "y": 40,
        "size": 85,
        "needSprite3": true
      },
      {
        "name": "Quả bóng cản",
        "assetKey": "ball",
        "role": "Tránh nháy nhầm (-1 năng lượng)",
        "x": 90,
        "y": -40,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào màn chơi",
        "x": 0,
        "y": -15,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3, Thời gian = 40 giây.",
      "Ngôi sao vàng và Quả bóng cản tự động xuất hiện ở vị trí ngẫu nhiên mới sau mỗi 1,1 giây.",
      "Nháy chuột trúng Ngôi sao vàng tăng Điểm thêm 1 và phát âm thanh vui; nháy nhầm Quả bóng cản trừ 1 Năng lượng.",
      "Khi Thời gian = 0 hoặc Năng lượng = 0 thì phát tin Kết thúc, ẩn các đối tượng và thông báo tổng điểm."
    ],
    "part2": [
      "Thêm biến Chuỗi đúng: mỗi khi nháy trúng liên tiếp 5 lần không nhầm sẽ thưởng thêm 2 điểm.",
      "Thu nhỏ nhẹ Ngôi sao vàng khi đạt trên 12 điểm để tăng thử thách.",
      "Thêm nút Chơi lại ở cuối lượt."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu với Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hai đối tượng tự đổi vị trí ngẫu nhiên theo nhịp ổn định",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bắt sự kiện nháy chuột cộng điểm / trừ năng lượng chính xác",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý điều kiện kết thúc và hiển thị điểm tổng kết",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (chuỗi thưởng, đổi cỡ, chơi lại)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện bắt mắt, thao tác mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Cơ chế thưởng chuỗi liên tiếp kích thích sự tập trung.",
      "Kích thước đối tượng cân đối, dễ nhìn trên màn hình phòng Tin.",
      "Không bị sót bản sao hay vòng lặp sau khi kết thúc."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Ngôi sao được bấm -> +1 Điểm, pop, đổi vị trí. Quả bóng cản được bấm -> -1 Năng lượng, đổi vị trí. Hết giờ hoặc hết Năng lượng phát tin Kết thúc.",
    "params": {
      "targetScore": 16,
      "timeLimit": 40,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M11-1.svg",
      "end": "assets/minh-hoa/D1-M11-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M12",
    "title": "XE BUÝT ĐÓN HỌC SINH",
    "topic": "An toàn & Kỹ năng sống",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Sáng thứ Hai, chiếc xe buýt trường học đi qua các điểm dừng quanh khu phố để đón các bạn nhỏ đến lớp đúng giờ. Em hãy lập trình điều khiển xe buýt đón đủ học sinh và tránh hòn đá chắn đường nhé.",
    "sprites": [
      {
        "name": "Xe buýt trường",
        "assetKey": "bus",
        "role": "Điều khiển 4 hướng đón bạn nhỏ",
        "x": -160,
        "y": -90,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Bạn nhỏ Mèo",
        "assetKey": "cat",
        "role": "Đứng chờ ở điểm dừng ngẫu nhiên",
        "x": 120,
        "y": 60,
        "size": 60,
        "needSprite3": true
      },
      {
        "name": "Vật cản đường",
        "assetKey": "obstacle",
        "role": "Chướng ngại vật di chuyển chậm",
        "x": 0,
        "y": 10,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi hành chuyến xe",
        "x": 0,
        "y": -25,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Số bạn đã đón = 0, Năng lượng = 3 và Thời gian = 50 giây.",
      "Điều khiển Xe buýt trường di chuyển 4 hướng bằng các phím mũi tên, xoay đầu xe trái – phải đúng chiều.",
      "Mỗi khi Xe buýt chạm Bạn nhỏ Mèo, phát âm thanh, cộng 1 vào Số bạn đã đón và Bạn nhỏ xuất hiện ở điểm dừng ngẫu nhiên mới.",
      "Nếu Xe buýt chạm Vật cản đường thì trừ 1 Năng lượng và quay về (-160, -90); đạt 10 bạn thì chuyển phông nền Sân trường nắng sớm chúc mừng."
    ],
    "part2": [
      "Thêm còi xe (phát âm thanh khi bấm phím Space) báo hiệu khi sắp tới điểm dừng.",
      "Hiển thị thông điệp 'Đội mũ, thắt dây an toàn khi đi xe buýt!' ở màn hình mở đầu.",
      "Thêm nút Chơi lại khi hoàn thành hoặc hết năng lượng."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo đầy đủ các biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Xe buýt 4 hướng, xoay trái – phải đúng chiều",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý đón Bạn nhỏ tăng điểm và tránh Vật cản trừ năng lượng",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển phông nền chúc mừng khi đón đủ 10 bạn hoặc kết thúc khi hết giờ/năng lượng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành tính năng mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giàu tính giáo dục an toàn giao thông, chạy mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phím Space bấm còi xe tạo trải nghiệm mô phỏng thú vị.",
      "Thông điệp đi xe an toàn rất phù hợp với học sinh tiểu học.",
      "Tỷ lệ kích thước xe buýt và nhân vật cân đối."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm (Số bạn đã đón), Năng lượng, Thời gian. Xe buýt điều khiển 4 hướng, kiểu xoay trái-phải. Chạm Bạn nhỏ +1 Điểm; chạm Vật cản -1 Năng lượng về xuất phát; đạt 10 điểm chuyển cảnh thắng.",
    "params": {
      "targetScore": 10,
      "timeLimit": 50,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M12-1.svg",
      "end": "assets/minh-hoa/D1-M12-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M13",
    "title": "BIỂN XANH KHÔNG RÁC",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Chú cua nhỏ quyết tâm làm sạch bãi biển bằng cách đón các vỏ chai nhựa trôi dạt vào thùng tái chế, đồng thời tránh làm phiền những chú cá nhỏ đang bơi lội gần bờ.",
    "sprites": [
      {
        "name": "Thùng tái chế",
        "assetKey": "bin",
        "role": "Di chuyển ngang đón vỏ chai nhựa",
        "x": 0,
        "y": -130,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Vỏ chai nhựa",
        "assetKey": "trash",
        "role": "Hứng trúng +1 điểm làm sạch",
        "x": -80,
        "y": 155,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Chú cá nhỏ",
        "assetKey": "fish",
        "role": "Không được hứng nhầm (-1 năng lượng)",
        "x": 90,
        "y": 155,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu chiến dịch",
        "x": 0,
        "y": -20,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; khi bấm phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Thùng tái chế chạy trái – phải phía dưới bằng hai phím mũi tên.",
      "Vỏ chai nhựa và Chú cá nhỏ cùng di chuyển từ phía trên xuống theo tọa độ X ngẫu nhiên.",
      "Đón đúng Vỏ chai nhựa cộng 1 điểm và phát âm thanh; hứng nhầm Chú cá nhỏ trừ 1 Năng lượng và nhắc 'Hãy thả cá về biển!'; kết thúc khi hết giờ hoặc Năng lượng = 0."
    ],
    "part2": [
      "Tăng tốc độ rơi khi đạt từ 10 điểm trở lên.",
      "Thêm Chú cua đỏ đứng góc sân khấu cổ vũ và công bố tổng kết cuối lượt.",
      "Thêm nút Chơi lại tiện lợi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Thùng tái chế trái – phải linh hoạt",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý hứng đúng Vỏ chai nhựa (+1 điểm) và tránh Chú cá nhỏ (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện kết thúc và thông báo rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Ý nghĩa bảo vệ môi trường rõ nét, bố cục đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Lời nhắc thả cá về biển dễ thương, giàu tính nhân văn.",
      "Kết hợp nhân vật cổ vũ làm sân khấu thêm sinh động.",
      "Vận hành mượt, không lỗi chạm lặp."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Thùng tái chế đi trái/phải. Vỏ chai rơi chạm thùng +1 Điểm; Chú cá rơi chạm thùng -1 Năng lượng và nói nhắc nhở.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M13-1.svg",
      "end": "assets/minh-hoa/D1-M13-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M14",
    "title": "ĐỐ VUI AN TOÀN MẠNG",
    "topic": "An toàn & Kỹ năng sống",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Sử dụng máy tính và Internet an toàn là kỹ năng quan trọng với học sinh tiểu học. Em hãy tạo phần mềm hỏi đáp tình huống cùng chú mèo Scratch để giúp các bạn nắm vững quy tắc an toàn trực tuyến.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Người dẫn chương trình hỏi tình huống",
        "x": -135,
        "y": -55,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Bạn đồng hành bảo vệ an toàn",
        "x": 145,
        "y": -55,
        "size": 80,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào bài trắc nghiệm",
        "x": 0,
        "y": -10,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu giới thiệu chủ đề An toàn trực tuyến và Nút Bắt đầu; bấm vào phát tin Bắt đầu và khởi tạo Điểm = 0.",
      "Tạo danh sách 6 tình huống thực tế (mật khẩu mạnh, không chia sẻ địa chỉ nhà với người lạ, hỏi ý kiến bố mẹ/thầy cô khi gặp đường link lạ...) và danh sách đáp án Đúng/Sai (D/S).",
      "Mèo Scratch lần lượt đọc từng tình huống và chờ học sinh nhập 'D' (Nên làm) hoặc 'S' (Không nên làm).",
      "Trả lời đúng tăng Điểm thêm 1, Rô-bốt trợ lý khen ngợi; trả lời sai thì giải thích ngắn gọn quy tắc an toàn; kết thúc tổng kết điểm trên Sân khấu hội diễn."
    ],
    "part2": [
      "Cho học sinh nhập tên để nhận chứng nhận 'Công dân số nhí an toàn' khi đạt từ 5/6 điểm.",
      "Thêm hai nút bấm chuột NÊN LÀM và KHÔNG NÊN để học sinh chọn trực tiếp không cần gõ phím.",
      "Thêm nút Ôn tập lại sau khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu và tổ chức đầy đủ 6 tình huống + đáp án trong Danh sách",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hiển thị lần lượt 6 tình huống rõ ràng, dễ đọc",
        "maxPoints": 1.5
      },
      {
        "criteria": "Kiểm tra đáp án, cộng điểm và đưa lời khuyên an toàn phù hợp",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển phông nền tổng kết và đánh giá kết quả",
        "maxPoints": 1.0
      },
      {
        "criteria": "Thực hiện mở rộng sáng tạo (nút chọn chuột, giấy khen, ôn lại)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Nội dung thiết thực, chính xác, trình bày đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Thiết kế hai nút chọn Nên làm / Không nên giúp học sinh lớp 3 dễ thao tác.",
      "Lời giải thích ngắn gọn, dễ nhớ cho từng tình huống an toàn mạng.",
      "Giấy khen có tên người chơi tạo sự hào hứng."
    ],
    "answerGuide": "Danh sách: Tình huống, Đáp án. Biến: Điểm, Chỉ số. Mèo Scratch lặp 6 lần đặt câu hỏi từ danh sách, so sánh câu trả lời với Đáp án, cộng điểm và phát tin để Rô-bốt phản hồi.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "safety"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M14-1.svg",
      "end": "assets/minh-hoa/D1-M14-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M15",
    "title": "NHÀ THIẾT KẾ HOA VĂN",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Bằng những vòng lặp đơn giản trong Scratch, em có thể vẽ nên những bông hoa hình học tuyệt đẹp như chiếc kính vạn hoa. Em hãy xây dựng phần mềm trình diễn hoa văn tự động có bảng điều khiển trực quan.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Bút vẽ tự động tạo hoa văn",
        "x": 0,
        "y": 0,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Hoa vuông",
        "assetKey": "button",
        "role": "Vẽ bông hoa từ hình vuông xoay",
        "x": -145,
        "y": 145,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Hoa tròn",
        "assetKey": "button",
        "role": "Vẽ bông hoa nhiều cánh lục giác",
        "x": 0,
        "y": 145,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Xóa trắng sân khấu",
        "x": 155,
        "y": 145,
        "size": 70,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Thêm phần mở rộng Bút vẽ (Pen); khi bấm lá cờ xanh, xóa bảng vẽ, đặt Bút chì màu ở tâm (0, -20) và bố trí 3 nút điều khiển gọn ở phía trên.",
      "Khi bấm Nút Hoa vuông, phát tin nhắn để Bút chì màu xóa bảng rồi lặp 12 lần: vẽ hình vuông cạnh 60 bước, đổi màu bút thêm 15 và xoay phải 30 độ.",
      "Khi bấm Nút Hoa tròn, phát tin nhắn để Bút chì màu xóa bảng rồi lặp 18 lần: vẽ lục giác đều cạnh 35 bước, đổi màu bút thêm 10 và xoay phải 20 độ.",
      "Khi bấm Nút Xóa bảng, xóa sạch toàn bộ nét vẽ và đưa Bút chì màu về vị trí trung tâm."
    ],
    "part2": [
      "Thêm thanh trượt (Slider) biến Cỡ nét từ 1 đến 8 để người dùng tự chỉnh độ dày hoa văn.",
      "Thêm Nút Ngẫu nhiên tự chọn số cánh (6 đến 24) và độ dài cạnh để tạo hoa văn độc đáo mỗi lần bấm.",
      "Tạo khối lệnh riêng (My Blocks) cho hình vuông và lục giác để mã nguồn thật ngắn gọn."
    ],
    "rubric": [
      {
        "criteria": "Bố trí bảng vẽ và 3 nút chức năng cân đối, khởi tạo mở rộng Pen",
        "maxPoints": 1.5
      },
      {
        "criteria": "Vẽ chính xác Hoa vuông (12 hình vuông xoay 30 độ, đổi màu)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Vẽ chính xác Hoa tròn (18 lục giác xoay 20 độ, đổi màu)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chức năng Nút Xóa bảng hoạt động dứt khoát",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (thanh trượt cỡ nét, hoa ngẫu nhiên, khối lệnh riêng)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hoa văn đẹp mắt, cân giữa sân khấu không bị lệch ra ngoài",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Sử dụng Khối của tôi (My Blocks) làm kịch bản cực kỳ khoa học.",
      "Thanh trượt Cỡ nét và chế độ Ngẫu nhiên tăng tính tương tác cao.",
      "Phối màu cầu vồng hài hòa trên nền kẻ ô."
    ],
    "answerGuide": "Mở rộng Pen. Tin nhắn: Vẽ hoa vuông, Vẽ hoa lục giác, Xóa bảng. Biến: Cỡ nét. Bút chì màu đặt tại (0,-20), nhận tin nhắn tương ứng, xóa tất cả, hạ bút và chạy vòng lặp lồng nhau kết hợp thay đổi màu bút.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M15-1.svg",
      "end": "assets/minh-hoa/D1-M15-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M16",
    "title": "CHUYẾN BAY ĐÈN LỒNG",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Đêm hội hoa đăng, chiếc đèn lồng giấy nhỏ muốn bay vượt qua hai đám mây gió để lên tới vầng sao sáng giữa bầu trời đêm. Em hãy lập trình điều khiển chiếc đèn lồng bay thật khéo léo nhé.",
    "sprites": [
      {
        "name": "Đèn lồng giấy",
        "assetKey": "lantern",
        "role": "Bay từ dưới lên chạm Ngôi sao",
        "x": 0,
        "y": -140,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao sáng",
        "assetKey": "star",
        "role": "Mục tiêu trên đỉnh bầu trời",
        "x": 0,
        "y": 145,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Đám mây 1",
        "assetKey": "cloud",
        "role": "Trôi ngang tầng dưới",
        "x": -150,
        "y": -35,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Đám mây 2",
        "assetKey": "cloud",
        "role": "Trôi ngang tầng trên",
        "x": 150,
        "y": 55,
        "size": 75,
        "needSprite3": true
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Khi bắt đầu, đặt Đèn lồng giấy ở (0, -140), Ngôi sao sáng ở (0, 145), khởi tạo Điểm = 0, Năng lượng = 3 và Thời gian = 50 giây.",
      "Điều khiển Đèn lồng giấy bay theo 4 hướng bằng các phím mũi tên.",
      "Hai Đám mây tự động trôi ngang qua lại ở hai tầng khác nhau với tốc độ khác nhau.",
      "Chạm Đám mây trừ 1 Năng lượng và đưa Đèn lồng về (0, -140); chạm Ngôi sao sáng cộng 1 điểm, phát âm thanh, quay lại vạch xuất phát và thắng khi đạt 5 điểm."
    ],
    "part2": [
      "Thêm màn hình khởi đầu với Nút Bắt đầu và nút Chơi lại.",
      "Mỗi lần chạm Ngôi sao sáng, Đèn lồng giấy đổi hiệu ứng màu sắc lung linh hơn.",
      "Tăng nhẹ tốc độ mây trôi từ lượt thứ 3 trở đi."
    ],
    "rubric": [
      {
        "criteria": "Bố trí sân khấu đêm hội, 4 nhân vật và biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Đèn lồng giấy 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hai Đám mây chuyển động ổn định, xử lý va chạm trừ năng lượng",
        "maxPoints": 2.5
      },
      {
        "criteria": "Xử lý chạm đích tăng điểm và điều kiện thắng/thua",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hình ảnh ấm áp, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ánh sáng đèn lồng đổi màu sau mỗi lượt chạm sao rất đẹp mắt.",
      "Nhịp chuyển động mây hợp lý, vừa sức học sinh tiểu học.",
      "Thông báo kết thúc ấm áp, tích cực."
    ],
    "answerGuide": "Biến: Điểm, Năng lượng, Thời gian. Đám mây 1 và 2 di chuyển ngang bật lại khi chạm cạnh. Đèn lồng chạm mây -> -1 Năng lượng về (0,-140); chạm Ngôi sao -> +1 Điểm, đổi màu, về (0,-140), đủ 5 điểm thắng.",
    "params": {
      "targetScore": 5,
      "timeLimit": 50,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M16-1.svg",
      "end": "assets/minh-hoa/D1-M16-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M17",
    "title": "THỦ THƯ SẮP XẾP SÁCH",
    "topic": "Học tập & Đố vui",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Thư viện trường vừa nhập thêm nhiều đầu sách hay cho góc đọc lớp em. Em hãy giúp chú mèo Scratch làm thủ thư nhí đi thu thập các quyển sách đặt rải rác, đồng thời tránh chạm vào chiếc quả bóng đang lăn trên sàn.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Thủ thư nhí thu thập sách",
        "x": -165,
        "y": -90,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Mục tiêu cộng điểm",
        "x": 110,
        "y": 50,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Quả bóng",
        "assetKey": "ball",
        "role": "Lăn qua lại giữa phòng cần tránh",
        "x": 0,
        "y": 0,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Mở cửa thư viện",
        "x": 0,
        "y": -25,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Số sách = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Mèo Scratch đi 4 hướng bằng phím mũi tên, đổi trang phục bước đi.",
      "Khi Mèo Scratch chạm Quyển sách, cộng 1 vào Số sách, phát âm thanh và đưa Quyển sách tới vị trí ngẫu nhiên mới.",
      "Quả bóng di chuyển chéo trên sân khấu và bật lại khi chạm cạnh; nếu Mèo Scratch chạm Quả bóng thì trừ 1 Năng lượng và quay về (-165, -90); hết giờ hoặc hết Năng lượng thì kết thúc."
    ],
    "part2": [
      "Khi thu đủ 12 quyển sách trước khi hết giờ, tuyên dương 'Thủ thư nhí xuất sắc!' và dừng thắng sớm.",
      "Thêm hiệu ứng Mèo Scratch nói lời khích lệ khi đạt mốc 5 và 10 quyển sách.",
      "Thêm nút Chơi lại trên màn hình tổng kết."
    ],
    "rubric": [
      {
        "criteria": "Màn chào, Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch 4 hướng tự nhiên",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý nhặt Quyển sách (+1) và tránh Quả bóng lăn (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện kết thúc khi hết giờ, hết năng lượng hoặc đủ mục tiêu",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục gọn gàng, ý nghĩa khuyến khích đọc sách",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Chuyển động chéo của quả bóng kết hợp bật cạnh tạo đường đi thú vị.",
      "Khuyến khích văn hóa đọc sách trong trường tiểu học.",
      "Xử lý va chạm sạch, không bị trừ nhiều năng lượng trong 1 lần chạm."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm (Số sách), Năng lượng, Thời gian. Quả bóng đặt hướng 45 độ, lặp di chuyển 5 bước và bật lại khi chạm cạnh. Mèo chạm sách +1 Điểm; chạm bóng -1 Năng lượng và về (-165,-90).",
    "params": {
      "targetScore": 12,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M17-1.svg",
      "end": "assets/minh-hoa/D1-M17-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M18",
    "title": "BẮT NỐT NHẠC ĐÚNG NHỊP",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Trong buổi tập hát của lớp, các nốt nhạc vui tươi rơi xuống khuông nhạc. Em hãy điều khiển chú mèo Scratch hứng đúng những nốt nhạc vàng rực rỡ và tránh những quả bóng cản để hoàn thành bản nhạc nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Di chuyển ngang đón nốt nhạc",
        "x": 0,
        "y": -120,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Nốt nhạc vui",
        "assetKey": "music",
        "role": "Hứng trúng +1 điểm",
        "x": -80,
        "y": 155,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Hòn đá nhỏ",
        "assetKey": "obstacle",
        "role": "Tránh hứng nhầm (-1 năng lượng)",
        "x": 85,
        "y": 155,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào màn tập nhịp",
        "x": 0,
        "y": -15,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Mèo Scratch chạy trái – phải phía dưới bằng hai phím mũi tên.",
      "Nốt nhạc vui và Hòn đá nhỏ cùng rơi từ cạnh trên sân khấu ở vị trí X ngẫu nhiên.",
      "Đón đúng Nốt nhạc vui cộng 1 điểm và phát âm thanh; chạm Hòn đá nhỏ trừ 1 Năng lượng; hết giờ hoặc Năng lượng = 0 phát tin Kết thúc."
    ],
    "part2": [
      "Tăng tốc độ rơi khi đạt 8 điểm (Cấp độ 2) và 15 điểm (Cấp độ 3).",
      "Thêm hiệu ứng đổi màu ánh đèn sân khấu nhẹ mỗi khi ghi thêm 5 điểm.",
      "Thêm nút Chơi lại ở cuối màn."
    ],
    "rubric": [
      {
        "criteria": "Màn chào, Nút Bắt đầu và khởi tạo biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch trái – phải nhạy",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý Nốt nhạc (+1 điểm) và Hòn đá (-1 năng lượng) rơi ngẫu nhiên",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc đúng điều kiện và tổng kết điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (cấp độ, ánh đèn, chơi lại)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Sân khấu sinh động, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Hệ thống 3 cấp độ tăng tốc hợp lý theo điểm số.",
      "Hiệu ứng màu sân khấu tạo không khí biểu diễn sôi nổi.",
      "Quản lý biến rõ ràng, dễ theo dõi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian, Cấp độ. Mèo Scratch đi trái/phải. Nốt nhạc rơi cộng 1 điểm; Hòn đá rơi trừ 1 năng lượng.",
    "params": {
      "targetScore": 15,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M18-1.svg",
      "end": "assets/minh-hoa/D1-M18-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M19",
    "title": "ĐỊA LÝ QUÊ HƯƠNG EM",
    "topic": "Học tập & Đố vui",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Đất nước Việt Nam có rất nhiều danh lam thắng cảnh và địa danh tươi đẹp. Em hãy lập trình phần mềm đố vui Địa lý cùng chú mèo Scratch để các bạn cùng tìm hiểu về quê hương Việt Nam nhé.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Hướng dẫn viên du lịch nhí",
        "x": -135,
        "y": -55,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Đèn lồng giấy",
        "assetKey": "lantern",
        "role": "Biểu tượng văn hóa trang trí",
        "x": 145,
        "y": 30,
        "size": 80,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi hành chuyến đố vui",
        "x": 0,
        "y": -10,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0 và tạo danh sách 6 câu hỏi Địa lý Việt Nam (thủ đô Hà Nội, thành phố Đà Nẵng, vịnh Hạ Long, sông Hồng, đảo Phú Quốc, dãy Hoàng Liên Sơn...) cùng danh sách đáp án A/B/C.",
      "Mèo Scratch lần lượt đưa ra từng câu hỏi kèm 3 lựa chọn A, B, C và chờ học sinh nhập đáp án.",
      "Trả lời đúng tăng Điểm thêm 1, phát âm thanh vui và khen ngợi; trả lời sai thông báo đáp án đúng để học sinh mở rộng kiến thức.",
      "Sau 6 câu hỏi, chuyển sang Sân khấu hội diễn và hiển thị tổng điểm cùng lời chúc mừng."
    ],
    "part2": [
      "Thêm biến Số lần gợi ý = 2 để học sinh có thể bấm phím G xem gợi ý ngắn.",
      "Cho người chơi nhập tên trước khi thi để hiển thị lời chúc mang tên mình.",
      "Thêm nút Chơi lại để thực hiện lượt đố mới."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu và tổ chức đầy đủ 6 câu hỏi + đáp án trong Danh sách",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hiển thị câu hỏi và 3 phương án A/B/C rõ ràng, dễ đọc",
        "maxPoints": 1.5
      },
      {
        "criteria": "Kiểm tra đáp án, cộng điểm và cung cấp đáp án đúng khi trả lời sai",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển phông nền tổng kết điểm cuối bài",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiến thức Địa lý chính xác, giáo dục tình yêu quê hương",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Chủ đề quê hương đất nước Việt Nam giàu cảm xúc và tính giáo dục.",
      "Có nút hoặc phím Gợi ý hỗ trợ học sinh suy luận.",
      "Bố cục màn hình tổng kết trang trọng, tươi sáng."
    ],
    "answerGuide": "Danh sách: Câu hỏi, Đáp án. Biến: Điểm, Chỉ số. Mèo Scratch duyệt lần lượt 6 câu trong danh sách, hỏi và so sánh Trả lời với Đáp án, cộng điểm rồi chuyển phông nền tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "geography"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M19-1.svg",
      "end": "assets/minh-hoa/D1-M19-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M20",
    "title": "HỘI KHỎE NHẶT HUY HIỆU",
    "topic": "Thể thao & Khám phá",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Trong hội khỏe Phù Đổng của trường, chú mèo Scratch tham gia phần thi chạy nhặt huy hiệu sao quanh sân thể thao. Em hãy lập trình màn thi có đồng hồ đếm ngược, vật cản di chuyển và bảng xếp hạng huy chương.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Vận động viên chạy 4 hướng",
        "x": -165,
        "y": -90,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Huy hiệu sao",
        "assetKey": "gem",
        "role": "Mục tiêu cần thu thập (+1 điểm)",
        "x": 120,
        "y": 60,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Quả bóng tập",
        "assetKey": "ball",
        "role": "Lăn ngang sân cần né tránh",
        "x": 0,
        "y": 20,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Hiệu lệnh xuất phát",
        "x": 0,
        "y": -25,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Mèo Scratch chạy 4 hướng bằng các phím mũi tên, đổi trang phục chạy nhịp nhàng.",
      "Chạm Huy hiệu sao cộng 1 điểm, phát âm thanh và đổi vị trí Huy hiệu ngẫu nhiên; Quả bóng tập tự di chuyển bật cạnh khắp sân.",
      "Chạm Quả bóng tập trừ 1 Năng lượng và đưa Mèo về góc xuất phát; khi hết giờ hoặc Năng lượng = 0, chuyển sang Sân khấu hội diễn trao huy chương (Vàng >= 12đ, Bạc >= 8đ, Đồng < 8đ)."
    ],
    "part2": [
      "Tăng nhẹ tốc độ của Quả bóng tập khi Điểm đạt từ 8 trở lên.",
      "Thêm biến Điểm cao nhất lưu thành tích tốt nhất trong buổi tập.",
      "Thêm nút Thi lại ở màn hình trao giải."
    ],
    "rubric": [
      {
        "criteria": "Màn chào, Nút Bắt đầu và khởi tạo biến Điểm, Năng lượng, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch 4 hướng mượt mà, có đổi trang phục",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý thu thập Huy hiệu (+1) và tránh Quả bóng (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Phân hạng huy chương Vàng/Bạc/Đồng chính xác trên Sân khấu hội diễn",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Khí thế thể thao vui tươi, chương trình ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phân hạng huy chương rõ ràng tạo mục tiêu phấn đấu thú vị.",
      "Mèo Scratch có hoạt ảnh chạy tự nhiên, vui mắt.",
      "Chuyển cảnh trao giải trang trọng, không còn vật cản chạy nền."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Mèo Scratch chạy 4 hướng; chạm Huy hiệu +1 Điểm; chạm Quả bóng -1 Năng lượng và về xuất phát. Hết giờ/năng lượng chuyển Sân khấu hội diễn và xét mức huy chương.",
    "params": {
      "targetScore": 12,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M20-1.svg",
      "end": "assets/minh-hoa/D1-M20-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M21",
    "title": "CHINH PHỤC CẦU RỒNG",
    "topic": "Thể thao & Khám phá",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Bên dòng sông Hàn lấp lánh, chiếc thuyền nhỏ vượt sóng đi thu thập các ngôi sao ánh sáng nhưng cần tránh những hòn đá ngầm trôi ngang. Em hãy xây dựng trò chơi có màn hình chào, điểm và năng lượng nhé.",
    "sprites": [
      {
        "name": "Thuyền sông Hàn",
        "assetKey": "boat",
        "role": "Điều khiển 4 hướng",
        "x": -160,
        "y": -90,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao sáng",
        "assetKey": "star",
        "role": "Thu thập +1 điểm",
        "x": 115,
        "y": 50,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Đá ngầm",
        "assetKey": "obstacle",
        "role": "Trôi ngang -1 năng lượng",
        "x": 0,
        "y": 10,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Mở màn chơi",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Thiết kế màn hình mở đầu với Nút Bắt đầu; bấm nút sẽ phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Thuyền sông Hàn di chuyển 4 hướng bằng các phím mũi tên, xoay hướng trái – phải tự nhiên.",
      "Chạm Ngôi sao sáng tăng Điểm thêm 1, phát âm thanh vui và đưa Ngôi sao sáng đến vị trí ngẫu nhiên mới.",
      "Đá ngầm di chuyển liên tục trên sân khấu (chạm cạnh bật lại); nếu Thuyền sông Hàn chạm Đá ngầm thì trừ 1 Năng lượng và đưa về góc xuất phát; hết giờ hoặc Năng lượng = 0 thì phát tin Kết thúc."
    ],
    "part2": [
      "Khi đạt 8 điểm, đổi sang phông nền thứ hai và tăng nhẹ tốc độ của Đá ngầm.",
      "Thêm hiệu ứng nhấp nháy ngắn khi bị trừ năng lượng để người chơi dễ quan sát.",
      "Hiện lại nút Chơi lại ở màn hình kết thúc để bắt đầu lượt mới sạch sẽ."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu có Nút Bắt đầu phát tin điều phối và khởi tạo 3 biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Thuyền sông Hàn 4 hướng mượt mà, xoay hướng phù hợp",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý thu thập Ngôi sao sáng (+1 điểm) và va chạm Đá ngầm (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc đúng điều kiện (hết giờ/hết năng lượng) và thông báo điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tổ chức khối lệnh khoa học, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Nút Bắt đầu ẩn đi và phát tin Bắt đầu. Thuyền sông Hàn đi 4 hướng; Ngôi sao sáng chạm +1 Điểm; Đá ngầm di chuyển bật cạnh, chạm -1 Năng lượng.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M21-1.svg",
      "end": "assets/minh-hoa/D1-M21-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M22",
    "title": "RÙA XANH BẢO VỆ BIỂN",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Dưới lòng biển san hô Đà Nẵng, chú rùa xanh chăm chỉ đi nhặt những vỏ chai nhựa trôi nổi để làm sạch đại dương, đồng thời khéo léo tránh chạm vào hòn đá lăn theo dòng nước.",
    "sprites": [
      {
        "name": "Rùa biển xanh",
        "assetKey": "turtle",
        "role": "Bơi 4 hướng nhặt chai",
        "x": -160,
        "y": -85,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Vỏ chai nhựa",
        "assetKey": "trash",
        "role": "Thu gom +1 điểm",
        "x": 120,
        "y": 55,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Hòn đá biển",
        "assetKey": "obstacle",
        "role": "Chướng ngại -1 năng lượng",
        "x": 0,
        "y": 15,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào chiến dịch",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      },
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      }
    ],
    "part1": [
      "Thiết kế màn hình mở đầu với Nút Bắt đầu; bấm nút sẽ phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Rùa biển xanh di chuyển 4 hướng bằng các phím mũi tên, xoay hướng trái – phải tự nhiên.",
      "Chạm Vỏ chai nhựa tăng Điểm thêm 1, phát âm thanh vui và đưa Vỏ chai nhựa đến vị trí ngẫu nhiên mới.",
      "Hòn đá biển di chuyển liên tục trên sân khấu (chạm cạnh bật lại); nếu Rùa biển xanh chạm Hòn đá biển thì trừ 1 Năng lượng và đưa về góc xuất phát; hết giờ hoặc Năng lượng = 0 thì phát tin Kết thúc."
    ],
    "part2": [
      "Khi đạt 8 điểm, đổi sang phông nền thứ hai và tăng nhẹ tốc độ của Hòn đá biển.",
      "Thêm hiệu ứng nhấp nháy ngắn khi bị trừ năng lượng để người chơi dễ quan sát.",
      "Hiện lại nút Chơi lại ở màn hình kết thúc để bắt đầu lượt mới sạch sẽ."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu có Nút Bắt đầu phát tin điều phối và khởi tạo 3 biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Rùa biển xanh 4 hướng mượt mà, xoay hướng phù hợp",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý thu thập Vỏ chai nhựa (+1 điểm) và va chạm Hòn đá biển (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc đúng điều kiện (hết giờ/hết năng lượng) và thông báo điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tổ chức khối lệnh khoa học, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Nút Bắt đầu ẩn đi và phát tin Bắt đầu. Rùa biển xanh đi 4 hướng; Vỏ chai nhựa chạm +1 Điểm; Hòn đá biển di chuyển bật cạnh, chạm -1 Năng lượng.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M22-1.svg",
      "end": "assets/minh-hoa/D1-M22-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M23",
    "title": "HỨNG TÁO RỪNG SƠN TRÀ",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Vườn cây trên bán đảo Sơn Trà vào mùa quả chín. Em hãy lập trình điều khiển chú chim cánh cụt hứng những quả táo đỏ mọng và tránh những hòn đá nhỏ lăn từ trên sườn dốc xuống.",
    "sprites": [
      {
        "name": "Chim cánh cụt",
        "assetKey": "penguin",
        "role": "Chạy trái phải đón táo",
        "x": 0,
        "y": -125,
        "size": 76,
        "needSprite3": false
      },
      {
        "name": "Quả táo",
        "assetKey": "apple",
        "role": "Rơi xuống +1 điểm",
        "x": -80,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Hòn đá nhỏ",
        "assetKey": "obstacle",
        "role": "Chạm phải -1 năng lượng",
        "x": 85,
        "y": 155,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu thu hoạch",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      },
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Chim cánh cụt di chuyển trái – phải mượt mà ở cạnh dưới bằng phím mũi tên.",
      "Quả táo và Hòn đá nhỏ cùng rơi từ tọa độ X ngẫu nhiên trên cạnh trên với tốc độ khác nhau.",
      "Đón trúng Quả táo cộng 1 điểm và phát âm thanh; chạm nhầm Hòn đá nhỏ trừ 1 Năng lượng; hết giờ hoặc Năng lượng = 0 thì phát tin Kết thúc và tổng kết điểm."
    ],
    "part2": [
      "Khi đạt 10 điểm, tự động tăng tốc độ rơi để tăng độ hấp dẫn.",
      "Thêm biến Điểm cao nhất lưu kỷ lục giữa các lượt chơi.",
      "Bổ sung nút Chơi lại xuất hiện khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chim cánh cụt trái – phải nhạy, không trượt khỏi màn hình",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý đồng thời Quả táo (+1 điểm) và Hòn đá nhỏ (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện kết thúc gọn gàng và công bố kết quả",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục rõ đẹp, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Chim cánh cụt đi trái/phải. Quả táo rơi +1 Điểm; Hòn đá nhỏ rơi -1 Năng lượng. Hết giờ hoặc Năng lượng = 0 phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M23-1.svg",
      "end": "assets/minh-hoa/D1-M23-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M24",
    "title": "CÁNH DIỀU VƯỢT MÂY GIÓ",
    "topic": "Thể thao & Khám phá",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Cánh diều giấy đầy màu sắc muốn bay từ bãi biển lên chạm tới chiếc cúp gió trên cao. Trên đường bay có hai đám mây gió thổi ngược chiều nhau, em hãy điều khiển diều thật khéo léo nhé.",
    "sprites": [
      {
        "name": "Cánh diều gió",
        "assetKey": "kite",
        "role": "Bay từ dưới lên đích",
        "x": 0,
        "y": -140,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Mục tiêu trên đỉnh",
        "x": 0,
        "y": 145,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Đám mây 1",
        "assetKey": "cloud",
        "role": "Trôi ngang tầng thấp",
        "x": -150,
        "y": -35,
        "size": 72,
        "needSprite3": true
      },
      {
        "name": "Đám mây 2",
        "assetKey": "cloud",
        "role": "Trôi ngang tầng cao",
        "x": 150,
        "y": 55,
        "size": 72,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Thả diều ngay",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Bầu trời xanh",
        "assetKey": "bluesky"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 50 giây.",
      "Điều khiển Cánh diều gió đi 4 hướng bằng phím mũi tên hướng về Cúp vàng.",
      "Hai nhân vật Đám mây tự động di chuyển ngược chiều nhau ở hai làn khác nhau, chạm cạnh thì bật lại.",
      "Chạm Đám mây trừ 1 Năng lượng và đưa Cánh diều gió về vạch xuất phát; chạm Cúp vàng tăng Điểm thêm 1, phát âm thanh, quay về xuất phát và thắng khi đạt 5 điểm."
    ],
    "part2": [
      "Tăng nhẹ tốc độ của cả hai Đám mây sau mỗi điểm ghi được.",
      "Đổi phông nền chúc mừng khi giành chiến thắng.",
      "Thêm nút Chơi lại trên màn hình kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Cánh diều gió 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hai Đám mây di chuyển lệch pha ổn định, xử lý va chạm trừ năng lượng",
        "maxPoints": 2.5
      },
      {
        "criteria": "Xử lý chạm Cúp vàng cộng điểm và điều kiện thắng/thua",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cân đối khoảng cách tốt, chạy mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Hai Đám mây tuần tra ngược chiều. Cánh diều gió chạm cản -> -1 Năng lượng về xuất phát; chạm Cúp vàng -> +1 Điểm về xuất phát, đủ 5 điểm thắng.",
    "params": {
      "targetScore": 5,
      "timeLimit": 50,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M24-1.svg",
      "end": "assets/minh-hoa/D1-M24-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M25",
    "title": "HÀNH TRÌNH SÁCH QUÝ",
    "topic": "Học tập & Đố vui",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "story_scene",
    "story": "Em hãy xây dựng câu chuyện tương tác 3 cảnh về hành trình của một quyển sách từ Thư viện sắc màu, đến Phòng học vui vẻ và lên Sân khấu hội diễn ngày hội đọc sách, có nút Bắt đầu và tương tác nháy chuột cộng điểm.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Người kể chuyện chính",
        "x": -140,
        "y": -85,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Nhân vật đồng hành có thể nháy cổ vũ",
        "x": 120,
        "y": -40,
        "size": 76,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Mở câu chuyện",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      },
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt biến Cảnh = 1, Điểm = 0 và chuyển về phông nền đầu tiên.",
      "Mèo Scratch và Quyển sách đối thoại sinh động qua lần lượt 3 phông nền khác nhau, tự động cập nhật biến Cảnh và phát âm thanh chuyển cảnh.",
      "Mỗi lần nháy chuột vào Quyển sách trong lúc câu chuyện diễn ra sẽ nhận lời phản hồi thân thiện và cộng 1 điểm tương tác.",
      "Kết thúc cảnh 3, nhân vật tổng kết thông điệp giáo dục, thông báo Điểm và phát tin Kết thúc để hiện lại nút xem lại."
    ],
    "part2": [
      "Thêm nút Chuyển cảnh nhanh cho phép người xem chủ động bước sang cảnh kế tiếp.",
      "Bổ sung 1 câu hỏi ôn tập nhỏ ở cuối cảnh 3 (trả lời đúng cộng thêm 3 điểm).",
      "Thêm hiệu ứng đổi kích thước hoặc lướt mượt khi nhân vật bước vào cảnh mới."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu có Nút Bắt đầu và khởi tạo biến Cảnh, Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Dẫn dắt câu chuyện qua đủ 3 phông nền rõ mạch, hội thoại tự nhiên",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tương tác nháy chuột vào Quyển sách cộng điểm và phản hồi mượt",
        "maxPoints": 1.5
      },
      {
        "criteria": "Kết thúc gọn gàng có thông điệp ý nghĩa và nút xem lại",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giàu giá trị giáo dục và thẩm mỹ",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Cảnh, Điểm. Nút Bắt đầu phát tin Bắt đầu rồi ẩn. Mèo Scratch và Quyển sách hội thoại tuần tự, chuyển qua 3 phông nền, cập nhật Cảnh và Điểm.",
    "params": {
      "targetScore": 10,
      "timeLimit": 45,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M25-1.svg",
      "end": "assets/minh-hoa/D1-M25-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M26",
    "title": "BẢNG NHÂN CẤP TỐC VUI",
    "topic": "Học tập & Đố vui",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Chú rô-bốt trợ lý mở vòng thi tính nhẩm bảng nhân 2–9 gồm 8 câu hỏi có theo dõi Năng lượng (3 lượt sai tối đa) và màn hình trao giải trên sân khấu hội diễn.",
    "sprites": [
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Giám khảo ra đề nhân",
        "x": -135,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Phần thưởng vinh danh",
        "x": 140,
        "y": -50,
        "size": 76,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào thi ngay",
        "x": 0,
        "y": -10,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0 và Năng lượng = 3.",
      "Rô-bốt trợ lý thực hiện chuỗi 8 câu hỏi theo đúng chủ đề, hiển thị rõ ràng và chờ người chơi nhập câu trả lời.",
      "Trả lời đúng tăng Điểm thêm 1, phát âm thanh vui và khen ngợi; trả lời sai trừ 1 Năng lượng và hiển thị đáp án đúng.",
      "Hoàn thành hết câu hỏi hoặc Năng lượng = 0 thì chuyển sang Sân khấu hội diễn thông báo điểm và hiện nút Chơi lại."
    ],
    "part2": [
      "Cho người học nhập tên ở đầu lượt để hiển thị lời khen cá nhân hóa.",
      "Thêm nút Gợi ý dùng tối đa 2 lần trong bài.",
      "Thêm đồng hồ đo tổng thời gian hoàn thành."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo biến Điểm, Năng lượng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Tổ chức chuẩn xác 8 câu hỏi bằng phép toán hoặc Danh sách",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án, cập nhật Điểm và Năng lượng cùng phản hồi đúng/sai",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển cảnh tổng kết và hỗ trợ chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiến thức chuẩn xác, bố cục gọn đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng. Rô-bốt trợ lý lặp 8 lần đặt câu hỏi, chấm đúng/sai, trừ Năng lượng khi sai và chuyển phông nền Sân khấu tổng kết.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 8,
      "quizMode": "mul"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M26-1.svg",
      "end": "assets/minh-hoa/D1-M26-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M27",
    "title": "CHỌN ĐÚNG HẠT GIỐNG",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trong vườn ươm của trường, những chiếc lá xanh tươi và vỏ chai nhựa xuất hiện luân phiên ở vị trí ngẫu nhiên. Em hãy lập trình trò chơi nháy đúng Chiếc lá xanh (+1 điểm) và tránh nháy nhầm Vỏ chai (-1 năng lượng).",
    "sprites": [
      {
        "name": "Chiếc lá xanh",
        "assetKey": "leaf",
        "role": "Nháy trúng +1 điểm",
        "x": -85,
        "y": 35,
        "size": 82,
        "needSprite3": true
      },
      {
        "name": "Vỏ chai nhựa",
        "assetKey": "trash",
        "role": "Nháy nhầm -1 năng lượng",
        "x": 95,
        "y": -35,
        "size": 78,
        "needSprite3": true
      },
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Cổ vũ góc trái",
        "x": -175,
        "y": -110,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào vườn ươm",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 40 giây.",
      "Chiếc lá xanh và Vỏ chai nhựa cùng tự động nhảy sang vị trí ngẫu nhiên mới sau mỗi 1,1 giây.",
      "Nháy chuột trúng Chiếc lá xanh tăng Điểm thêm 1 và phát âm thanh; nháy nhầm Vỏ chai nhựa trừ 1 Năng lượng.",
      "Khi Thời gian = 0 hoặc Năng lượng = 0 thì phát tin Kết thúc, ẩn các đối tượng và công bố tổng điểm."
    ],
    "part2": [
      "Đạt từ 10 điểm trở lên rút ngắn chu kỳ nhảy còn 0,8 giây.",
      "Thêm thưởng +2 điểm khi nháy đúng liên tiếp 5 lần không nhầm.",
      "Thêm nút Chơi lại tiện lợi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Chiếc lá xanh và Vỏ chai nhựa tự chuyển vị trí ngẫu nhiên ổn định",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý nháy chuột đúng/nhầm cập nhật Điểm và Năng lượng chuẩn",
        "maxPoints": 2.0
      },
      {
        "criteria": "Điều kiện kết thúc và công bố kết quả rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, thao tác nhạy",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Chiếc lá xanh được bấm +1 Điểm, pop; Vỏ chai nhựa được bấm -1 Năng lượng. Hết giờ hoặc hết Năng lượng phát tin Kết thúc.",
    "params": {
      "targetScore": 16,
      "timeLimit": 40,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M27-1.svg",
      "end": "assets/minh-hoa/D1-M27-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M28",
    "title": "VẼ VƯỜN HOA ĐA SẮC",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Em hãy lập trình công cụ vẽ vườn hoa bằng mở rộng Bút vẽ (Pen): vừa vẽ tự do bằng chuột trong vùng bảng vẽ, vừa có 2 nút tự động vẽ bông hoa hình vuông và bông hoa lục giác rực rỡ cùng nút Xóa bảng.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Vẽ tự do và vẽ hoa tự động",
        "x": 0,
        "y": 0,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Nút Hoa vuông",
        "assetKey": "button",
        "role": "Vẽ hoa từ hình vuông",
        "x": -150,
        "y": 145,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Nút Hoa tròn",
        "assetKey": "button",
        "role": "Vẽ hoa từ hình lục giác",
        "x": 0,
        "y": 145,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Xóa trắng bảng",
        "x": 155,
        "y": 145,
        "size": 68,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Thêm mở rộng Bút vẽ (Pen); bố trí gọn 3 nút chức năng (Hoa vuông, Hoa tròn, Xóa bảng) ở hàng trên (Y = 145) và đặt Cỡ nét = 4.",
      "Bút chì màu đi theo chuột; chỉ đặt bút vẽ khi giữ chuột trong vùng bảng vẽ (Y < 110); phím 1–4 đổi 4 màu bút.",
      "Bấm nút Hoa vuông phát tin nhắn để tự động vẽ 12 hình vuông xoay đều 30 độ đổi màu rực rỡ; bấm nút Hoa tròn tự vẽ 18 lục giác xoay 20 độ.",
      "Bấm nút Xóa bảng xóa sạch toàn bộ nét vẽ trên sân khấu."
    ],
    "part2": [
      "Thêm thanh trượt chỉnh biến Cỡ nét từ 1 đến 10.",
      "Dùng Khối của tôi (My Blocks) cho các hình cơ bản để kịch bản ngắn gọn.",
      "Thêm chế độ vẽ hoa văn ngẫu nhiên số cánh."
    ],
    "rubric": [
      {
        "criteria": "Bố trí 3 nút công cụ hợp lý và khởi tạo mở rộng Pen",
        "maxPoints": 1.5
      },
      {
        "criteria": "Vẽ tự do giới hạn vùng Y < 110 và đổi 4 màu bằng phím 1–4",
        "maxPoints": 1.5
      },
      {
        "criteria": "Vẽ tự động chuẩn xác Hoa vuông và Hoa tròn bằng vòng lặp lồng nhau",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chức năng Xóa bảng hoạt động dứt khoát",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Họa tiết cân đẹp giữa sân khấu",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Mở rộng Pen. Tin nhắn: Hoa vuông, Hoa tròn, Xóa bảng. Biến: Cỡ nét. Bút chì màu kiểm tra chuột nhấn & Y < 110 để vẽ tự do; nhận tin nhắn để vẽ hoa vuông (12×4) và hoa lục giác (18×6).",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M28-1.svg",
      "end": "assets/minh-hoa/D1-M28-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M29",
    "title": "NHẶT BÓNG TẬP SÂN TRƯỜNG",
    "topic": "Thể thao & Khám phá",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Sau giờ thể dục, chú mèo Scratch chạy quanh sân trường thu dọn các quả bóng tập về đúng chỗ, đồng thời tránh chạm vào chiếc xe buýt trường học đang chạy ngang ngoài cổng.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Chạy 4 hướng nhặt bóng",
        "x": -165,
        "y": -90,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Quả bóng",
        "assetKey": "ball",
        "role": "Mục tiêu +1 điểm",
        "x": 115,
        "y": 55,
        "size": 72,
        "needSprite3": true
      },
      {
        "name": "Xe buýt trường",
        "assetKey": "bus",
        "role": "Chạy ngang cần tránh",
        "x": 0,
        "y": 10,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu dọn sân",
        "x": 0,
        "y": -25,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      }
    ],
    "part1": [
      "Thiết kế màn hình mở đầu với Nút Bắt đầu; bấm nút sẽ phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Mèo Scratch di chuyển 4 hướng bằng các phím mũi tên, xoay hướng trái – phải tự nhiên.",
      "Chạm Quả bóng tăng Điểm thêm 1, phát âm thanh vui và đưa Quả bóng đến vị trí ngẫu nhiên mới.",
      "Xe buýt trường di chuyển liên tục trên sân khấu (chạm cạnh bật lại); nếu Mèo Scratch chạm Xe buýt trường thì trừ 1 Năng lượng và đưa về góc xuất phát; hết giờ hoặc Năng lượng = 0 thì phát tin Kết thúc."
    ],
    "part2": [
      "Khi đạt 8 điểm, đổi sang phông nền thứ hai và tăng nhẹ tốc độ của Xe buýt trường.",
      "Thêm hiệu ứng nhấp nháy ngắn khi bị trừ năng lượng để người chơi dễ quan sát.",
      "Hiện lại nút Chơi lại ở màn hình kết thúc để bắt đầu lượt mới sạch sẽ."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu có Nút Bắt đầu phát tin điều phối và khởi tạo 3 biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch 4 hướng mượt mà, xoay hướng phù hợp",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý thu thập Quả bóng (+1 điểm) và va chạm Xe buýt trường (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc đúng điều kiện (hết giờ/hết năng lượng) và thông báo điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tổ chức khối lệnh khoa học, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Nút Bắt đầu ẩn đi và phát tin Bắt đầu. Mèo Scratch đi 4 hướng; Quả bóng chạm +1 Điểm; Xe buýt trường di chuyển bật cạnh, chạm -1 Năng lượng.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M29-1.svg",
      "end": "assets/minh-hoa/D1-M29-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M30",
    "title": "ĐÓN SÁCH RƠI THƯ VIỆN",
    "topic": "Học tập & Đố vui",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Rô-bốt trợ lý đang sắp xếp lại giá sách trong thư viện sắc màu. Em hãy điều khiển chiếc giỏ đón đúng những quyển sách rơi xuống và tránh những quả bóng lăn lạc vào khu vực đọc sách.",
    "sprites": [
      {
        "name": "Chiếc giỏ",
        "assetKey": "bowl",
        "role": "Đón sách ở cạnh dưới",
        "x": 0,
        "y": -135,
        "size": 90,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Đón trúng +1 điểm",
        "x": -80,
        "y": 155,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Quả bóng",
        "assetKey": "ball",
        "role": "Chạm phải -1 năng lượng",
        "x": 85,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào thư viện",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Chiếc giỏ di chuyển trái – phải mượt mà ở cạnh dưới bằng phím mũi tên.",
      "Quyển sách và Quả bóng cùng rơi từ tọa độ X ngẫu nhiên trên cạnh trên với tốc độ khác nhau.",
      "Đón trúng Quyển sách cộng 1 điểm và phát âm thanh; chạm nhầm Quả bóng trừ 1 Năng lượng; hết giờ hoặc Năng lượng = 0 thì phát tin Kết thúc và tổng kết điểm."
    ],
    "part2": [
      "Khi đạt 10 điểm, tự động tăng tốc độ rơi để tăng độ hấp dẫn.",
      "Thêm biến Điểm cao nhất lưu kỷ lục giữa các lượt chơi.",
      "Bổ sung nút Chơi lại xuất hiện khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chiếc giỏ trái – phải nhạy, không trượt khỏi màn hình",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý đồng thời Quyển sách (+1 điểm) và Quả bóng (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện kết thúc gọn gàng và công bố kết quả",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục rõ đẹp, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Chiếc giỏ đi trái/phải. Quyển sách rơi +1 Điểm; Quả bóng rơi -1 Năng lượng. Hết giờ hoặc Năng lượng = 0 phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M30-1.svg",
      "end": "assets/minh-hoa/D1-M30-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M31",
    "title": "CÁ NHỎ QUA ĐÁ NGẦM",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chú cá nhỏ muốn bơi từ góc trái lòng biển sang viên ngọc sáng bên phải để báo tin cho cả đàn. Giữa dòng có hai hòn đá trôi lên xuống ngược chiều nhau, em hãy dẫn đường cho cá nhỏ nhé.",
    "sprites": [
      {
        "name": "Chú cá nhỏ",
        "assetKey": "fish",
        "role": "Bơi 4 hướng tới đích",
        "x": -190,
        "y": 0,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Đích đến bên phải",
        "x": 190,
        "y": 0,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Đá ngầm 1",
        "assetKey": "obstacle",
        "role": "Trôi dọc cột trái",
        "x": -45,
        "y": 110,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Đá ngầm 2",
        "assetKey": "obstacle",
        "role": "Trôi dọc cột phải",
        "x": 65,
        "y": -110,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu bơi",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 50 giây.",
      "Điều khiển Chú cá nhỏ đi 4 hướng bằng phím mũi tên hướng về Viên pha lê.",
      "Hai nhân vật Đá ngầm tự động di chuyển ngược chiều nhau ở hai làn khác nhau, chạm cạnh thì bật lại.",
      "Chạm Đá ngầm trừ 1 Năng lượng và đưa Chú cá nhỏ về vạch xuất phát; chạm Viên pha lê tăng Điểm thêm 1, phát âm thanh, quay về xuất phát và thắng khi đạt 5 điểm."
    ],
    "part2": [
      "Tăng nhẹ tốc độ của cả hai Đá ngầm sau mỗi điểm ghi được.",
      "Đổi phông nền chúc mừng khi giành chiến thắng.",
      "Thêm nút Chơi lại trên màn hình kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chú cá nhỏ 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hai Đá ngầm di chuyển lệch pha ổn định, xử lý va chạm trừ năng lượng",
        "maxPoints": 2.5
      },
      {
        "criteria": "Xử lý chạm Viên pha lê cộng điểm và điều kiện thắng/thua",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cân đối khoảng cách tốt, chạy mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Hai Đá ngầm tuần tra ngược chiều. Chú cá nhỏ chạm cản -> -1 Năng lượng về xuất phát; chạm Viên pha lê -> +1 Điểm về xuất phát, đủ 5 điểm thắng.",
    "params": {
      "targetScore": 5,
      "timeLimit": 50,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M31-1.svg",
      "end": "assets/minh-hoa/D1-M31-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M32",
    "title": "TÍNH CHU VI HÌNH VUÔNG",
    "topic": "Học tập & Đố vui",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Trong lớp học toán vui, chú mèo Scratch đặt liên tiếp 8 câu hỏi tính chu vi hình vuông có độ dài cạnh ngẫu nhiên từ 2 đến 15 cm, có kiểm soát 3 Năng lượng và bảng tổng kết rõ ràng.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Giáo viên Toán nhí",
        "x": -135,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Minh họa hình học",
        "x": 145,
        "y": -45,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu ôn tập",
        "x": 0,
        "y": -10,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0 và Năng lượng = 3.",
      "Mèo Scratch thực hiện chuỗi 8 câu hỏi theo đúng chủ đề, hiển thị rõ ràng và chờ người chơi nhập câu trả lời.",
      "Trả lời đúng tăng Điểm thêm 1, phát âm thanh vui và khen ngợi; trả lời sai trừ 1 Năng lượng và hiển thị đáp án đúng.",
      "Hoàn thành hết câu hỏi hoặc Năng lượng = 0 thì chuyển sang Sân khấu hội diễn thông báo điểm và hiện nút Chơi lại."
    ],
    "part2": [
      "Cho người học nhập tên ở đầu lượt để hiển thị lời khen cá nhân hóa.",
      "Thêm nút Gợi ý dùng tối đa 2 lần trong bài.",
      "Thêm đồng hồ đo tổng thời gian hoàn thành."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo biến Điểm, Năng lượng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Tổ chức chuẩn xác 8 câu hỏi bằng phép toán hoặc Danh sách",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án, cập nhật Điểm và Năng lượng cùng phản hồi đúng/sai",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển cảnh tổng kết và hỗ trợ chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiến thức chuẩn xác, bố cục gọn đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng. Mèo Scratch lặp 8 lần đặt câu hỏi, chấm đúng/sai, trừ Năng lượng khi sai và chuyển phông nền Sân khấu tổng kết.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 8,
      "quizMode": "perimeter"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M32-1.svg",
      "end": "assets/minh-hoa/D1-M32-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M33",
    "title": "THẮP SÁNG ĐÈN CẦU RỒNG",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Đêm cuối tuần ở Đà Nẵng rực rỡ ánh đèn bên bờ sông Hàn. Em hãy tạo trò chơi nháy đúng Đèn lồng sáng màu (+1 điểm) và tránh nháy nhầm Đám mây tối (-1 năng lượng) trong 40 giây nhé.",
    "sprites": [
      {
        "name": "Đèn lồng giấy",
        "assetKey": "lantern",
        "role": "Nháy trúng +1 điểm",
        "x": -85,
        "y": 35,
        "size": 82,
        "needSprite3": true
      },
      {
        "name": "Đám mây xám",
        "assetKey": "cloud",
        "role": "Nháy nhầm -1 năng lượng",
        "x": 95,
        "y": -35,
        "size": 78,
        "needSprite3": true
      },
      {
        "name": "Thuyền sông Hàn",
        "assetKey": "boat",
        "role": "Cổ vũ bên bờ sông",
        "x": -170,
        "y": -110,
        "size": 66,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khai mạc đêm hội",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 40 giây.",
      "Đèn lồng giấy và Đám mây xám cùng tự động nhảy sang vị trí ngẫu nhiên mới sau mỗi 1,1 giây.",
      "Nháy chuột trúng Đèn lồng giấy tăng Điểm thêm 1 và phát âm thanh; nháy nhầm Đám mây xám trừ 1 Năng lượng.",
      "Khi Thời gian = 0 hoặc Năng lượng = 0 thì phát tin Kết thúc, ẩn các đối tượng và công bố tổng điểm."
    ],
    "part2": [
      "Đạt từ 10 điểm trở lên rút ngắn chu kỳ nhảy còn 0,8 giây.",
      "Thêm thưởng +2 điểm khi nháy đúng liên tiếp 5 lần không nhầm.",
      "Thêm nút Chơi lại tiện lợi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Đèn lồng giấy và Đám mây xám tự chuyển vị trí ngẫu nhiên ổn định",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý nháy chuột đúng/nhầm cập nhật Điểm và Năng lượng chuẩn",
        "maxPoints": 2.0
      },
      {
        "criteria": "Điều kiện kết thúc và công bố kết quả rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, thao tác nhạy",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Đèn lồng giấy được bấm +1 Điểm, pop; Đám mây xám được bấm -1 Năng lượng. Hết giờ hoặc hết Năng lượng phát tin Kết thúc.",
    "params": {
      "targetScore": 16,
      "timeLimit": 40,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M33-1.svg",
      "end": "assets/minh-hoa/D1-M33-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M34",
    "title": "CHUYẾN XE ĐẾN LỚP VUI",
    "topic": "An toàn & Kỹ năng sống",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "story_scene",
    "story": "Buổi sáng đi học, chú mèo Scratch và chiếc xe buýt trường học cùng kể câu chuyện 3 cảnh về quy tắc đội mũ bảo hiểm, đi đúng phần đường và giữ trật tự khi lên xuống xe.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Bạn nhỏ gương mẫu",
        "x": -140,
        "y": -90,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Xe buýt trường",
        "assetKey": "bus",
        "role": "Người bạn đồng hành",
        "x": 125,
        "y": -80,
        "size": 64,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Xem câu chuyện",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      },
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt biến Cảnh = 1, Điểm = 0 và chuyển về phông nền đầu tiên.",
      "Mèo Scratch và Xe buýt trường đối thoại sinh động qua lần lượt 3 phông nền khác nhau, tự động cập nhật biến Cảnh và phát âm thanh chuyển cảnh.",
      "Mỗi lần nháy chuột vào Xe buýt trường trong lúc câu chuyện diễn ra sẽ nhận lời phản hồi thân thiện và cộng 1 điểm tương tác.",
      "Kết thúc cảnh 3, nhân vật tổng kết thông điệp giáo dục, thông báo Điểm và phát tin Kết thúc để hiện lại nút xem lại."
    ],
    "part2": [
      "Thêm nút Chuyển cảnh nhanh cho phép người xem chủ động bước sang cảnh kế tiếp.",
      "Bổ sung 1 câu hỏi ôn tập nhỏ ở cuối cảnh 3 (trả lời đúng cộng thêm 3 điểm).",
      "Thêm hiệu ứng đổi kích thước hoặc lướt mượt khi nhân vật bước vào cảnh mới."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu có Nút Bắt đầu và khởi tạo biến Cảnh, Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Dẫn dắt câu chuyện qua đủ 3 phông nền rõ mạch, hội thoại tự nhiên",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tương tác nháy chuột vào Xe buýt trường cộng điểm và phản hồi mượt",
        "maxPoints": 1.5
      },
      {
        "criteria": "Kết thúc gọn gàng có thông điệp ý nghĩa và nút xem lại",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giàu giá trị giáo dục và thẩm mỹ",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Cảnh, Điểm. Nút Bắt đầu phát tin Bắt đầu rồi ẩn. Mèo Scratch và Xe buýt trường hội thoại tuần tự, chuyển qua 3 phông nền, cập nhật Cảnh và Điểm.",
    "params": {
      "targetScore": 10,
      "timeLimit": 45,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M34-1.svg",
      "end": "assets/minh-hoa/D1-M34-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M35",
    "title": "TÊN LỬA HỨNG PHA LÊ",
    "topic": "Khoa học & Vũ trụ",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Trên quỹ đạo quanh Trái Đất, chiếc tên lửa nhỏ di chuyển sang trái – phải để hứng các viên pha lê năng lượng rơi xuống và né tránh những mảnh đá thiên thạch tối màu.",
    "sprites": [
      {
        "name": "Tên lửa nhỏ",
        "assetKey": "rocket",
        "role": "Di chuyển ngang phía dưới",
        "x": 0,
        "y": -130,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Hứng trúng +1 điểm",
        "x": -80,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Thiên thạch",
        "assetKey": "obstacle",
        "role": "Chạm phải -1 năng lượng",
        "x": 85,
        "y": 155,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi động tàu",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Tên lửa nhỏ di chuyển trái – phải mượt mà ở cạnh dưới bằng phím mũi tên.",
      "Viên pha lê và Thiên thạch cùng rơi từ tọa độ X ngẫu nhiên trên cạnh trên với tốc độ khác nhau.",
      "Đón trúng Viên pha lê cộng 1 điểm và phát âm thanh; chạm nhầm Thiên thạch trừ 1 Năng lượng; hết giờ hoặc Năng lượng = 0 thì phát tin Kết thúc và tổng kết điểm."
    ],
    "part2": [
      "Khi đạt 10 điểm, tự động tăng tốc độ rơi để tăng độ hấp dẫn.",
      "Thêm biến Điểm cao nhất lưu kỷ lục giữa các lượt chơi.",
      "Bổ sung nút Chơi lại xuất hiện khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Tên lửa nhỏ trái – phải nhạy, không trượt khỏi màn hình",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý đồng thời Viên pha lê (+1 điểm) và Thiên thạch (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện kết thúc gọn gàng và công bố kết quả",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục rõ đẹp, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Tên lửa nhỏ đi trái/phải. Viên pha lê rơi +1 Điểm; Thiên thạch rơi -1 Năng lượng. Hết giờ hoặc Năng lượng = 0 phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M35-1.svg",
      "end": "assets/minh-hoa/D1-M35-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M36",
    "title": "ONG CHĂM VỀ TỔ MẬT",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chú ong nhỏ cần mang giỏ mật hoa từ bìa rừng Sơn Trà về chiếc cúp mật ở phía trên sân khấu, tránh chạm vào hai đám mây gió đang thổi ngang ở hai độ cao khác nhau.",
    "sprites": [
      {
        "name": "Chú ong",
        "assetKey": "bee",
        "role": "Bay 4 hướng lên đích",
        "x": 0,
        "y": -140,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Tổ mật phía trên",
        "x": 0,
        "y": 145,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Gió mây 1",
        "assetKey": "cloud",
        "role": "Bay ngang tầng thấp",
        "x": -155,
        "y": -35,
        "size": 72,
        "needSprite3": true
      },
      {
        "name": "Gió mây 2",
        "assetKey": "cloud",
        "role": "Bay ngang tầng cao",
        "x": 155,
        "y": 55,
        "size": 72,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu bay",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 50 giây.",
      "Điều khiển Chú ong đi 4 hướng bằng phím mũi tên hướng về Cúp vàng.",
      "Hai nhân vật Gió mây tự động di chuyển ngược chiều nhau ở hai làn khác nhau, chạm cạnh thì bật lại.",
      "Chạm Gió mây trừ 1 Năng lượng và đưa Chú ong về vạch xuất phát; chạm Cúp vàng tăng Điểm thêm 1, phát âm thanh, quay về xuất phát và thắng khi đạt 5 điểm."
    ],
    "part2": [
      "Tăng nhẹ tốc độ của cả hai Gió mây sau mỗi điểm ghi được.",
      "Đổi phông nền chúc mừng khi giành chiến thắng.",
      "Thêm nút Chơi lại trên màn hình kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chú ong 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hai Gió mây di chuyển lệch pha ổn định, xử lý va chạm trừ năng lượng",
        "maxPoints": 2.5
      },
      {
        "criteria": "Xử lý chạm Cúp vàng cộng điểm và điều kiện thắng/thua",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cân đối khoảng cách tốt, chạy mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Hai Gió mây tuần tra ngược chiều. Chú ong chạm cản -> -1 Năng lượng về xuất phát; chạm Cúp vàng -> +1 Điểm về xuất phát, đủ 5 điểm thắng.",
    "params": {
      "targetScore": 5,
      "timeLimit": 50,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M36-1.svg",
      "end": "assets/minh-hoa/D1-M36-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M37",
    "title": "TỪ VỰNG SẮC MÀU VUI",
    "topic": "Học tập & Đố vui",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Chú mèo Scratch mở góc học tiếng Anh vui nhộn trong Thư viện sắc màu với 6 câu hỏi từ vựng kèm kiểm tra Năng lượng (tối đa 3 lần sai) và trao thưởng trên sân khấu.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Người đọc từ vựng",
        "x": -135,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Từ điển minh họa",
        "x": 140,
        "y": -60,
        "size": 78,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào luyện từ",
        "x": 0,
        "y": -10,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0 và Năng lượng = 3.",
      "Mèo Scratch thực hiện chuỗi 6 câu hỏi theo đúng chủ đề, hiển thị rõ ràng và chờ người chơi nhập câu trả lời.",
      "Trả lời đúng tăng Điểm thêm 1, phát âm thanh vui và khen ngợi; trả lời sai trừ 1 Năng lượng và hiển thị đáp án đúng.",
      "Hoàn thành hết câu hỏi hoặc Năng lượng = 0 thì chuyển sang Sân khấu hội diễn thông báo điểm và hiện nút Chơi lại."
    ],
    "part2": [
      "Cho người học nhập tên ở đầu lượt để hiển thị lời khen cá nhân hóa.",
      "Thêm nút Gợi ý dùng tối đa 2 lần trong bài.",
      "Thêm đồng hồ đo tổng thời gian hoàn thành."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo biến Điểm, Năng lượng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Tổ chức chuẩn xác 6 câu hỏi bằng phép toán hoặc Danh sách",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án, cập nhật Điểm và Năng lượng cùng phản hồi đúng/sai",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển cảnh tổng kết và hỗ trợ chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiến thức chuẩn xác, bố cục gọn đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng. Mèo Scratch lặp 6 lần đặt câu hỏi, chấm đúng/sai, trừ Năng lượng khi sai và chuyển phông nền Sân khấu tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "vocab"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M37-1.svg",
      "end": "assets/minh-hoa/D1-M37-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M38",
    "title": "VẼ HỌA TIẾT ĐA GIÁC",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Em hãy tạo xưởng vẽ họa tiết hình học bằng mở rộng Bút vẽ (Pen): hỗ trợ vẽ tự do theo chuột (khi Y < 110), 4 phím đổi màu 1–4, nút vẽ Hoa vuông, Hoa tròn lục giác và nút Xóa bảng.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Bút vẽ họa tiết",
        "x": 0,
        "y": 0,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Nút Hoa vuông",
        "assetKey": "button",
        "role": "Vẽ 12 hình vuông xoay",
        "x": -150,
        "y": 145,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Nút Hoa tròn",
        "assetKey": "button",
        "role": "Vẽ 18 lục giác xoay",
        "x": 0,
        "y": 145,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Xóa toàn bộ tranh",
        "x": 155,
        "y": 145,
        "size": 68,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Thêm mở rộng Bút vẽ (Pen); bố trí gọn 3 nút chức năng (Hoa vuông, Hoa tròn, Xóa bảng) ở hàng trên (Y = 145) và đặt Cỡ nét = 4.",
      "Bút chì màu đi theo chuột; chỉ đặt bút vẽ khi giữ chuột trong vùng bảng vẽ (Y < 110); phím 1–4 đổi 4 màu bút.",
      "Bấm nút Hoa vuông phát tin nhắn để tự động vẽ 12 hình vuông xoay đều 30 độ đổi màu rực rỡ; bấm nút Hoa tròn tự vẽ 18 lục giác xoay 20 độ.",
      "Bấm nút Xóa bảng xóa sạch toàn bộ nét vẽ trên sân khấu."
    ],
    "part2": [
      "Thêm thanh trượt chỉnh biến Cỡ nét từ 1 đến 10.",
      "Dùng Khối của tôi (My Blocks) cho các hình cơ bản để kịch bản ngắn gọn.",
      "Thêm chế độ vẽ hoa văn ngẫu nhiên số cánh."
    ],
    "rubric": [
      {
        "criteria": "Bố trí 3 nút công cụ hợp lý và khởi tạo mở rộng Pen",
        "maxPoints": 1.5
      },
      {
        "criteria": "Vẽ tự do giới hạn vùng Y < 110 và đổi 4 màu bằng phím 1–4",
        "maxPoints": 1.5
      },
      {
        "criteria": "Vẽ tự động chuẩn xác Hoa vuông và Hoa tròn bằng vòng lặp lồng nhau",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chức năng Xóa bảng hoạt động dứt khoát",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Họa tiết cân đẹp giữa sân khấu",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Mở rộng Pen. Tin nhắn: Hoa vuông, Hoa tròn, Xóa bảng. Biến: Cỡ nét. Bút chì màu kiểm tra chuột nhấn & Y < 110 để vẽ tự do; nhận tin nhắn để vẽ hoa vuông (12×4) và hoa lục giác (18×6).",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M38-1.svg",
      "end": "assets/minh-hoa/D1-M38-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M39",
    "title": "CUA CON TÌM SAO BIỂN",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Trên bãi cát nắng vàng, chú cua đỏ chăm chỉ di chuyển khắp bãi biển tìm các ngôi sao biển bị sóng đánh dạt để đưa trở lại nước, đồng thời tránh quả bóng biển lăn ngang.",
    "sprites": [
      {
        "name": "Chú cua đỏ",
        "assetKey": "crab",
        "role": "Di chuyển 4 hướng",
        "x": -160,
        "y": -90,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao biển",
        "assetKey": "star",
        "role": "Thu thập +1 điểm",
        "x": 115,
        "y": 50,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Quả bóng biển",
        "assetKey": "ball",
        "role": "Lăn chéo -1 năng lượng",
        "x": 0,
        "y": 15,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu tìm kiếm",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      }
    ],
    "part1": [
      "Thiết kế màn hình mở đầu với Nút Bắt đầu; bấm nút sẽ phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Chú cua đỏ di chuyển 4 hướng bằng các phím mũi tên, xoay hướng trái – phải tự nhiên.",
      "Chạm Ngôi sao biển tăng Điểm thêm 1, phát âm thanh vui và đưa Ngôi sao biển đến vị trí ngẫu nhiên mới.",
      "Quả bóng biển di chuyển liên tục trên sân khấu (chạm cạnh bật lại); nếu Chú cua đỏ chạm Quả bóng biển thì trừ 1 Năng lượng và đưa về góc xuất phát; hết giờ hoặc Năng lượng = 0 thì phát tin Kết thúc."
    ],
    "part2": [
      "Khi đạt 8 điểm, đổi sang phông nền thứ hai và tăng nhẹ tốc độ của Quả bóng biển.",
      "Thêm hiệu ứng nhấp nháy ngắn khi bị trừ năng lượng để người chơi dễ quan sát.",
      "Hiện lại nút Chơi lại ở màn hình kết thúc để bắt đầu lượt mới sạch sẽ."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu có Nút Bắt đầu phát tin điều phối và khởi tạo 3 biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chú cua đỏ 4 hướng mượt mà, xoay hướng phù hợp",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý thu thập Ngôi sao biển (+1 điểm) và va chạm Quả bóng biển (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc đúng điều kiện (hết giờ/hết năng lượng) và thông báo điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tổ chức khối lệnh khoa học, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Nút Bắt đầu ẩn đi và phát tin Bắt đầu. Chú cua đỏ đi 4 hướng; Ngôi sao biển chạm +1 Điểm; Quả bóng biển di chuyển bật cạnh, chạm -1 Năng lượng.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M39-1.svg",
      "end": "assets/minh-hoa/D1-M39-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M40",
    "title": "ĐÓN NƯỚC MƯA TƯỚI VƯỜN",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Vườn trường cần nước tưới cây sau ngày nắng. Em hãy lập trình điều khiển thùng xanh hứng những giọt nước sạch từ trên trời và tránh những chiếc lá khô rơi lẫn vào thùng nước.",
    "sprites": [
      {
        "name": "Thùng tái chế",
        "assetKey": "bin",
        "role": "Di chuyển trái phải hứng nước",
        "x": 0,
        "y": -130,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Giọt nước",
        "assetKey": "water",
        "role": "Hứng trúng +1 điểm",
        "x": -80,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Lá khô",
        "assetKey": "leaf",
        "role": "Tránh hứng nhầm -1 năng lượng",
        "x": 85,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu tưới vườn",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      },
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Thùng tái chế di chuyển trái – phải mượt mà ở cạnh dưới bằng phím mũi tên.",
      "Giọt nước và Lá khô cùng rơi từ tọa độ X ngẫu nhiên trên cạnh trên với tốc độ khác nhau.",
      "Đón trúng Giọt nước cộng 1 điểm và phát âm thanh; chạm nhầm Lá khô trừ 1 Năng lượng; hết giờ hoặc Năng lượng = 0 thì phát tin Kết thúc và tổng kết điểm."
    ],
    "part2": [
      "Khi đạt 10 điểm, tự động tăng tốc độ rơi để tăng độ hấp dẫn.",
      "Thêm biến Điểm cao nhất lưu kỷ lục giữa các lượt chơi.",
      "Bổ sung nút Chơi lại xuất hiện khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Thùng tái chế trái – phải nhạy, không trượt khỏi màn hình",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý đồng thời Giọt nước (+1 điểm) và Lá khô (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện kết thúc gọn gàng và công bố kết quả",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục rõ đẹp, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Thùng tái chế đi trái/phải. Giọt nước rơi +1 Điểm; Lá khô rơi -1 Năng lượng. Hết giờ hoặc Năng lượng = 0 phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M40-1.svg",
      "end": "assets/minh-hoa/D1-M40-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M41",
    "title": "CHẠM BONG BÓNG ÂM THANH",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trong buổi liên hoan lớp, các quả bóng sắc màu và hòn đá xám xuất hiện ngẫu nhiên. Em hãy lập trình trò chơi nháy đúng Quả bóng màu (+1 điểm) và không nháy vào Hòn đá (-1 năng lượng).",
    "sprites": [
      {
        "name": "Quả bóng màu",
        "assetKey": "ball",
        "role": "Nháy trúng +1 điểm",
        "x": -85,
        "y": 35,
        "size": 84,
        "needSprite3": true
      },
      {
        "name": "Hòn đá xám",
        "assetKey": "obstacle",
        "role": "Nháy nhầm -1 năng lượng",
        "x": 95,
        "y": -35,
        "size": 76,
        "needSprite3": true
      },
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Cổ vũ góc trái",
        "x": -175,
        "y": -110,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào trò chơi",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 40 giây.",
      "Quả bóng màu và Hòn đá xám cùng tự động nhảy sang vị trí ngẫu nhiên mới sau mỗi 1,1 giây.",
      "Nháy chuột trúng Quả bóng màu tăng Điểm thêm 1 và phát âm thanh; nháy nhầm Hòn đá xám trừ 1 Năng lượng.",
      "Khi Thời gian = 0 hoặc Năng lượng = 0 thì phát tin Kết thúc, ẩn các đối tượng và công bố tổng điểm."
    ],
    "part2": [
      "Đạt từ 10 điểm trở lên rút ngắn chu kỳ nhảy còn 0,8 giây.",
      "Thêm thưởng +2 điểm khi nháy đúng liên tiếp 5 lần không nhầm.",
      "Thêm nút Chơi lại tiện lợi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quả bóng màu và Hòn đá xám tự chuyển vị trí ngẫu nhiên ổn định",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý nháy chuột đúng/nhầm cập nhật Điểm và Năng lượng chuẩn",
        "maxPoints": 2.0
      },
      {
        "criteria": "Điều kiện kết thúc và công bố kết quả rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, thao tác nhạy",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Quả bóng màu được bấm +1 Điểm, pop; Hòn đá xám được bấm -1 Năng lượng. Hết giờ hoặc hết Năng lượng phát tin Kết thúc.",
    "params": {
      "targetScore": 16,
      "timeLimit": 40,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M41-1.svg",
      "end": "assets/minh-hoa/D1-M41-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M42",
    "title": "CHUYỆN MÙA HÈ ĐÀ NẴNG",
    "topic": "Thể thao & Khám phá",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "story_scene",
    "story": "Mùa hè đến, chú chim cánh cụt đến thăm bạn cua đỏ ở Đà Nẵng và cùng nhau đi từ Bờ sông Hàn nắng sớm qua Bờ cát nắng vàng rồi lên Rừng xanh Sơn Trà. Em hãy dựng câu chuyện 3 cảnh đầy thú vị này nhé.",
    "sprites": [
      {
        "name": "Chim cánh cụt",
        "assetKey": "penguin",
        "role": "Bạn nhỏ du lịch",
        "x": -135,
        "y": -85,
        "size": 76,
        "needSprite3": false
      },
      {
        "name": "Chú cua đỏ",
        "assetKey": "crab",
        "role": "Hướng dẫn viên địa phương",
        "x": 125,
        "y": -85,
        "size": 76,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi hành ngay",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt biến Cảnh = 1, Điểm = 0 và chuyển về phông nền đầu tiên.",
      "Chim cánh cụt và Chú cua đỏ đối thoại sinh động qua lần lượt 3 phông nền khác nhau, tự động cập nhật biến Cảnh và phát âm thanh chuyển cảnh.",
      "Mỗi lần nháy chuột vào Chú cua đỏ trong lúc câu chuyện diễn ra sẽ nhận lời phản hồi thân thiện và cộng 1 điểm tương tác.",
      "Kết thúc cảnh 3, nhân vật tổng kết thông điệp giáo dục, thông báo Điểm và phát tin Kết thúc để hiện lại nút xem lại."
    ],
    "part2": [
      "Thêm nút Chuyển cảnh nhanh cho phép người xem chủ động bước sang cảnh kế tiếp.",
      "Bổ sung 1 câu hỏi ôn tập nhỏ ở cuối cảnh 3 (trả lời đúng cộng thêm 3 điểm).",
      "Thêm hiệu ứng đổi kích thước hoặc lướt mượt khi nhân vật bước vào cảnh mới."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu có Nút Bắt đầu và khởi tạo biến Cảnh, Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Dẫn dắt câu chuyện qua đủ 3 phông nền rõ mạch, hội thoại tự nhiên",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tương tác nháy chuột vào Chú cua đỏ cộng điểm và phản hồi mượt",
        "maxPoints": 1.5
      },
      {
        "criteria": "Kết thúc gọn gàng có thông điệp ý nghĩa và nút xem lại",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giàu giá trị giáo dục và thẩm mỹ",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Cảnh, Điểm. Nút Bắt đầu phát tin Bắt đầu rồi ẩn. Chim cánh cụt và Chú cua đỏ hội thoại tuần tự, chuyển qua 3 phông nền, cập nhật Cảnh và Điểm.",
    "params": {
      "targetScore": 10,
      "timeLimit": 45,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M42-1.svg",
      "end": "assets/minh-hoa/D1-M42-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M43",
    "title": "RÔ-BỐT NHẶT LINH KIỆN",
    "topic": "Khoa học & Vũ trụ",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Trong xưởng chế tạo khoa học nhí, chú rô-bốt trợ lý di chuyển 4 hướng đi nhặt các viên pha lê năng lượng để lắp ráp mô hình, đồng thời tránh quả bóng thử nghiệm đang lăn bật cạnh.",
    "sprites": [
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Điều khiển 4 hướng",
        "x": -165,
        "y": -90,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Thu thập +1 điểm",
        "x": 115,
        "y": 55,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Quả bóng thử",
        "assetKey": "ball",
        "role": "Lăn bật cạnh -1 năng lượng",
        "x": 0,
        "y": 15,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu lắp ráp",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Thiết kế màn hình mở đầu với Nút Bắt đầu; bấm nút sẽ phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Rô-bốt trợ lý di chuyển 4 hướng bằng các phím mũi tên, xoay hướng trái – phải tự nhiên.",
      "Chạm Viên pha lê tăng Điểm thêm 1, phát âm thanh vui và đưa Viên pha lê đến vị trí ngẫu nhiên mới.",
      "Quả bóng thử di chuyển liên tục trên sân khấu (chạm cạnh bật lại); nếu Rô-bốt trợ lý chạm Quả bóng thử thì trừ 1 Năng lượng và đưa về góc xuất phát; hết giờ hoặc Năng lượng = 0 thì phát tin Kết thúc."
    ],
    "part2": [
      "Khi đạt 8 điểm, đổi sang phông nền thứ hai và tăng nhẹ tốc độ của Quả bóng thử.",
      "Thêm hiệu ứng nhấp nháy ngắn khi bị trừ năng lượng để người chơi dễ quan sát.",
      "Hiện lại nút Chơi lại ở màn hình kết thúc để bắt đầu lượt mới sạch sẽ."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu có Nút Bắt đầu phát tin điều phối và khởi tạo 3 biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Rô-bốt trợ lý 4 hướng mượt mà, xoay hướng phù hợp",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý thu thập Viên pha lê (+1 điểm) và va chạm Quả bóng thử (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc đúng điều kiện (hết giờ/hết năng lượng) và thông báo điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tổ chức khối lệnh khoa học, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Nút Bắt đầu ẩn đi và phát tin Bắt đầu. Rô-bốt trợ lý đi 4 hướng; Viên pha lê chạm +1 Điểm; Quả bóng thử di chuyển bật cạnh, chạm -1 Năng lượng.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M43-1.svg",
      "end": "assets/minh-hoa/D1-M43-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M44",
    "title": "THUYỀN VƯỢT SÓNG SÔNG HÀN",
    "topic": "Thể thao & Khám phá",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chiếc thuyền buồm nhỏ cần băng qua hai dòng sóng đá ngầm di chuyển ngang để đến chiếc cúp vàng bên bờ kia sông Hàn. Em hãy lập trình màn điều khiển 4 hướng có điểm và năng lượng nhé.",
    "sprites": [
      {
        "name": "Thuyền sông Hàn",
        "assetKey": "boat",
        "role": "Lái từ dưới lên đích",
        "x": 0,
        "y": -140,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Mục tiêu bên kia sông",
        "x": 0,
        "y": 145,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Đá ngầm 1",
        "assetKey": "obstacle",
        "role": "Trôi ngang tầng thấp",
        "x": -155,
        "y": -35,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Đá ngầm 2",
        "assetKey": "obstacle",
        "role": "Trôi ngang tầng cao",
        "x": 155,
        "y": 55,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Xuất phát",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 50 giây.",
      "Điều khiển Thuyền sông Hàn đi 4 hướng bằng phím mũi tên hướng về Cúp vàng.",
      "Hai nhân vật Đá ngầm tự động di chuyển ngược chiều nhau ở hai làn khác nhau, chạm cạnh thì bật lại.",
      "Chạm Đá ngầm trừ 1 Năng lượng và đưa Thuyền sông Hàn về vạch xuất phát; chạm Cúp vàng tăng Điểm thêm 1, phát âm thanh, quay về xuất phát và thắng khi đạt 5 điểm."
    ],
    "part2": [
      "Tăng nhẹ tốc độ của cả hai Đá ngầm sau mỗi điểm ghi được.",
      "Đổi phông nền chúc mừng khi giành chiến thắng.",
      "Thêm nút Chơi lại trên màn hình kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Thuyền sông Hàn 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hai Đá ngầm di chuyển lệch pha ổn định, xử lý va chạm trừ năng lượng",
        "maxPoints": 2.5
      },
      {
        "criteria": "Xử lý chạm Cúp vàng cộng điểm và điều kiện thắng/thua",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cân đối khoảng cách tốt, chạy mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Hai Đá ngầm tuần tra ngược chiều. Thuyền sông Hàn chạm cản -> -1 Năng lượng về xuất phát; chạm Cúp vàng -> +1 Điểm về xuất phát, đủ 5 điểm thắng.",
    "params": {
      "targetScore": 5,
      "timeLimit": 50,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M44-1.svg",
      "end": "assets/minh-hoa/D1-M44-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M45",
    "title": "KHOA HỌC TỰ NHIÊN VUI",
    "topic": "Khoa học & Vũ trụ",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Chú rùa biển xanh và chú cá nhỏ tổ chức vòng đố vui 6 câu hỏi Khoa học tự nhiên (về Trái Đất, nước, cây xanh, động vật) có kiểm soát Năng lượng và chuyển cảnh chúc mừng cuối bài.",
    "sprites": [
      {
        "name": "Rùa biển xanh",
        "assetKey": "turtle",
        "role": "MC đố vui khoa học",
        "x": -135,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Chú cá nhỏ",
        "assetKey": "fish",
        "role": "Bạn đồng hành cổ vũ",
        "x": 140,
        "y": -55,
        "size": 80,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu đố vui",
        "x": 0,
        "y": -10,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0 và Năng lượng = 3.",
      "Rùa biển xanh thực hiện chuỗi 6 câu hỏi theo đúng chủ đề, hiển thị rõ ràng và chờ người chơi nhập câu trả lời.",
      "Trả lời đúng tăng Điểm thêm 1, phát âm thanh vui và khen ngợi; trả lời sai trừ 1 Năng lượng và hiển thị đáp án đúng.",
      "Hoàn thành hết câu hỏi hoặc Năng lượng = 0 thì chuyển sang Sân khấu hội diễn thông báo điểm và hiện nút Chơi lại."
    ],
    "part2": [
      "Cho người học nhập tên ở đầu lượt để hiển thị lời khen cá nhân hóa.",
      "Thêm nút Gợi ý dùng tối đa 2 lần trong bài.",
      "Thêm đồng hồ đo tổng thời gian hoàn thành."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo biến Điểm, Năng lượng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Tổ chức chuẩn xác 6 câu hỏi bằng phép toán hoặc Danh sách",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án, cập nhật Điểm và Năng lượng cùng phản hồi đúng/sai",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển cảnh tổng kết và hỗ trợ chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiến thức chuẩn xác, bố cục gọn đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng. Rùa biển xanh lặp 6 lần đặt câu hỏi, chấm đúng/sai, trừ Năng lượng khi sai và chuyển phông nền Sân khấu tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "science"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M45-1.svg",
      "end": "assets/minh-hoa/D1-M45-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M46",
    "title": "HỨNG NGÔI SAO TRI THỨC",
    "topic": "Học tập & Đố vui",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Trong giờ ôn luyện cuối tuần, những ngôi sao tri thức và chiếc lá khô rơi từ trên cao xuống. Em hãy điều khiển chú mèo Scratch hứng thật nhiều ngôi sao (+1 điểm) và né lá khô (-1 năng lượng).",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Chạy trái phải hứng sao",
        "x": 0,
        "y": -120,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Hứng trúng +1 điểm",
        "x": -80,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Lá khô",
        "assetKey": "leaf",
        "role": "Chạm vào -1 năng lượng",
        "x": 85,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu ngay",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      },
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Mèo Scratch di chuyển trái – phải mượt mà ở cạnh dưới bằng phím mũi tên.",
      "Ngôi sao và Lá khô cùng rơi từ tọa độ X ngẫu nhiên trên cạnh trên với tốc độ khác nhau.",
      "Đón trúng Ngôi sao cộng 1 điểm và phát âm thanh; chạm nhầm Lá khô trừ 1 Năng lượng; hết giờ hoặc Năng lượng = 0 thì phát tin Kết thúc và tổng kết điểm."
    ],
    "part2": [
      "Khi đạt 10 điểm, tự động tăng tốc độ rơi để tăng độ hấp dẫn.",
      "Thêm biến Điểm cao nhất lưu kỷ lục giữa các lượt chơi.",
      "Bổ sung nút Chơi lại xuất hiện khi kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch trái – phải nhạy, không trượt khỏi màn hình",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý đồng thời Ngôi sao (+1 điểm) và Lá khô (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện kết thúc gọn gàng và công bố kết quả",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bố cục rõ đẹp, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Mèo Scratch đi trái/phải. Ngôi sao rơi +1 Điểm; Lá khô rơi -1 Năng lượng. Hết giờ hoặc Năng lượng = 0 phát tin Kết thúc.",
    "params": {
      "targetScore": 15,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M46-1.svg",
      "end": "assets/minh-hoa/D1-M46-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M47",
    "title": "CHỌN ĐÚNG QUẢ TÁO CHÍN",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trên vườn cây ăn quả, Quả táo chín đỏ và Hòn đá xám liên tục đổi vị trí ngẫu nhiên. Em hãy lập trình trò chơi nháy đúng Quả táo (+1 điểm) và tránh nháy nhầm Hòn đá (-1 năng lượng).",
    "sprites": [
      {
        "name": "Quả táo",
        "assetKey": "apple",
        "role": "Nháy trúng +1 điểm",
        "x": -85,
        "y": 35,
        "size": 82,
        "needSprite3": true
      },
      {
        "name": "Hòn đá",
        "assetKey": "obstacle",
        "role": "Nháy nhầm -1 năng lượng",
        "x": 95,
        "y": -35,
        "size": 76,
        "needSprite3": true
      },
      {
        "name": "Chim cánh cụt",
        "assetKey": "penguin",
        "role": "Cổ vũ góc dưới",
        "x": -175,
        "y": -110,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu hái táo",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 40 giây.",
      "Quả táo và Hòn đá cùng tự động nhảy sang vị trí ngẫu nhiên mới sau mỗi 1,1 giây.",
      "Nháy chuột trúng Quả táo tăng Điểm thêm 1 và phát âm thanh; nháy nhầm Hòn đá trừ 1 Năng lượng.",
      "Khi Thời gian = 0 hoặc Năng lượng = 0 thì phát tin Kết thúc, ẩn các đối tượng và công bố tổng điểm."
    ],
    "part2": [
      "Đạt từ 10 điểm trở lên rút ngắn chu kỳ nhảy còn 0,8 giây.",
      "Thêm thưởng +2 điểm khi nháy đúng liên tiếp 5 lần không nhầm.",
      "Thêm nút Chơi lại tiện lợi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quả táo và Hòn đá tự chuyển vị trí ngẫu nhiên ổn định",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý nháy chuột đúng/nhầm cập nhật Điểm và Năng lượng chuẩn",
        "maxPoints": 2.0
      },
      {
        "criteria": "Điều kiện kết thúc và công bố kết quả rõ ràng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giao diện sinh động, thao tác nhạy",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Quả táo được bấm +1 Điểm, pop; Hòn đá được bấm -1 Năng lượng. Hết giờ hoặc hết Năng lượng phát tin Kết thúc.",
    "params": {
      "targetScore": 16,
      "timeLimit": 40,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M47-1.svg",
      "end": "assets/minh-hoa/D1-M47-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M48",
    "title": "BƯỚM BAY QUA KHU VƯỜN",
    "topic": "Môi trường & Thiên nhiên",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chú bướm xinh muốn bay từ đầu vườn bên trái sang bông hoa lớn bên phải, vượt qua hai đám mây gió đang bay lên xuống lệch pha nhau ở giữa sân khấu.",
    "sprites": [
      {
        "name": "Cánh bướm",
        "assetKey": "butterfly",
        "role": "Bay 4 hướng sang phải",
        "x": -190,
        "y": 0,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Đích đến bên phải",
        "x": 190,
        "y": 0,
        "size": 76,
        "needSprite3": false
      },
      {
        "name": "Đám mây 1",
        "assetKey": "cloud",
        "role": "Bay dọc cột trái",
        "x": -45,
        "y": 110,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Đám mây 2",
        "assetKey": "cloud",
        "role": "Bay dọc cột phải",
        "x": 65,
        "y": -110,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào vườn hoa",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 50 giây.",
      "Điều khiển Cánh bướm đi 4 hướng bằng phím mũi tên hướng về Bông hoa.",
      "Hai nhân vật Đám mây tự động di chuyển ngược chiều nhau ở hai làn khác nhau, chạm cạnh thì bật lại.",
      "Chạm Đám mây trừ 1 Năng lượng và đưa Cánh bướm về vạch xuất phát; chạm Bông hoa tăng Điểm thêm 1, phát âm thanh, quay về xuất phát và thắng khi đạt 5 điểm."
    ],
    "part2": [
      "Tăng nhẹ tốc độ của cả hai Đám mây sau mỗi điểm ghi được.",
      "Đổi phông nền chúc mừng khi giành chiến thắng.",
      "Thêm nút Chơi lại trên màn hình kết thúc."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 3 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Cánh bướm 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hai Đám mây di chuyển lệch pha ổn định, xử lý va chạm trừ năng lượng",
        "maxPoints": 2.5
      },
      {
        "criteria": "Xử lý chạm Bông hoa cộng điểm và điều kiện thắng/thua",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cân đối khoảng cách tốt, chạy mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Hai Đám mây tuần tra ngược chiều. Cánh bướm chạm cản -> -1 Năng lượng về xuất phát; chạm Bông hoa -> +1 Điểm về xuất phát, đủ 5 điểm thắng.",
    "params": {
      "targetScore": 5,
      "timeLimit": 50,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M48-1.svg",
      "end": "assets/minh-hoa/D1-M48-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M49",
    "title": "AN TOÀN TRƯỜNG HỌC XANH",
    "topic": "An toàn & Kỹ năng sống",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Rô-bốt trợ lý cùng chú mèo Scratch tổ chức buổi thi tìm hiểu 6 quy tắc an toàn học đường và trực tuyến (chọn D/S), có theo dõi Năng lượng và bảng tổng kết trao thưởng.",
    "sprites": [
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Người đọc tình huống",
        "x": -135,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Bạn cổ vũ",
        "x": 140,
        "y": -60,
        "size": 78,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu thi",
        "x": 0,
        "y": -10,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0 và Năng lượng = 3.",
      "Rô-bốt trợ lý thực hiện chuỗi 6 câu hỏi theo đúng chủ đề, hiển thị rõ ràng và chờ người chơi nhập câu trả lời.",
      "Trả lời đúng tăng Điểm thêm 1, phát âm thanh vui và khen ngợi; trả lời sai trừ 1 Năng lượng và hiển thị đáp án đúng.",
      "Hoàn thành hết câu hỏi hoặc Năng lượng = 0 thì chuyển sang Sân khấu hội diễn thông báo điểm và hiện nút Chơi lại."
    ],
    "part2": [
      "Cho người học nhập tên ở đầu lượt để hiển thị lời khen cá nhân hóa.",
      "Thêm nút Gợi ý dùng tối đa 2 lần trong bài.",
      "Thêm đồng hồ đo tổng thời gian hoàn thành."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo biến Điểm, Năng lượng",
        "maxPoints": 1.5
      },
      {
        "criteria": "Tổ chức chuẩn xác 6 câu hỏi bằng phép toán hoặc Danh sách",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra đáp án, cập nhật Điểm và Năng lượng cùng phản hồi đúng/sai",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển cảnh tổng kết và hỗ trợ chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiến thức chuẩn xác, bố cục gọn đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng. Rô-bốt trợ lý lặp 6 lần đặt câu hỏi, chấm đúng/sai, trừ Năng lượng khi sai và chuyển phông nền Sân khấu tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "safety"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M49-1.svg",
      "end": "assets/minh-hoa/D1-M49-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-M50",
    "title": "MÈO SƯU TẦM NỐT NHẠC",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "medium",
    "levelLabel": "Trung bình",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Để chuẩn bị cho tiết mục văn nghệ lớp 5, chú mèo Scratch chạy khắp sân khấu thu thập các nốt nhạc sáng màu và khéo léo tránh chạm vào đám mây xám đang trôi chéo.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Nhạc sĩ nhí đi 4 hướng",
        "x": -165,
        "y": -90,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nốt nhạc vui",
        "assetKey": "music",
        "role": "Thu thập +1 điểm",
        "x": 115,
        "y": 55,
        "size": 72,
        "needSprite3": true
      },
      {
        "name": "Đám mây xám",
        "assetKey": "cloud",
        "role": "Trôi chéo -1 năng lượng",
        "x": 0,
        "y": 15,
        "size": 72,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào buổi tập",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      },
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      }
    ],
    "part1": [
      "Thiết kế màn hình mở đầu với Nút Bắt đầu; bấm nút sẽ phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3 và Thời gian = 45 giây.",
      "Điều khiển Mèo Scratch di chuyển 4 hướng bằng các phím mũi tên, xoay hướng trái – phải tự nhiên.",
      "Chạm Nốt nhạc vui tăng Điểm thêm 1, phát âm thanh vui và đưa Nốt nhạc vui đến vị trí ngẫu nhiên mới.",
      "Đám mây xám di chuyển liên tục trên sân khấu (chạm cạnh bật lại); nếu Mèo Scratch chạm Đám mây xám thì trừ 1 Năng lượng và đưa về góc xuất phát; hết giờ hoặc Năng lượng = 0 thì phát tin Kết thúc."
    ],
    "part2": [
      "Khi đạt 8 điểm, đổi sang phông nền thứ hai và tăng nhẹ tốc độ của Đám mây xám.",
      "Thêm hiệu ứng nhấp nháy ngắn khi bị trừ năng lượng để người chơi dễ quan sát.",
      "Hiện lại nút Chơi lại ở màn hình kết thúc để bắt đầu lượt mới sạch sẽ."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu có Nút Bắt đầu phát tin điều phối và khởi tạo 3 biến",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch 4 hướng mượt mà, xoay hướng phù hợp",
        "maxPoints": 1.5
      },
      {
        "criteria": "Xử lý thu thập Nốt nhạc vui (+1 điểm) và va chạm Đám mây xám (-1 năng lượng)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc đúng điều kiện (hết giờ/hết năng lượng) và thông báo điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tổ chức khối lệnh khoa học, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp phát tin nhắn Bắt đầu / Kết thúc mạch lạc giữa các nhân vật.",
      "Hiệu ứng hình ảnh, chuyển cảnh và âm thanh tạo hứng thú cho học sinh.",
      "Chơi lại nhiều lượt vẫn đặt lại đúng trạng thái ban đầu không lỗi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Thời gian. Nút Bắt đầu ẩn đi và phát tin Bắt đầu. Mèo Scratch đi 4 hướng; Nốt nhạc vui chạm +1 Điểm; Đám mây xám di chuyển bật cạnh, chạm -1 Năng lượng.",
    "params": {
      "targetScore": 14,
      "timeLimit": 45,
      "speed": 7,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-M50-1.svg",
      "end": "assets/minh-hoa/D1-M50-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H01",
    "title": "HÀNH TRÌNH XANH SẠCH",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Đội tình nguyện nhí tổ chức ngày hội phân loại và bảo vệ công viên với nhiều cấp độ tốc độ tăng dần. Em hãy xây dựng phần mềm hoàn chỉnh có màn hình khởi động, bản sao vật phẩm rơi đa dạng, hệ thống cấp độ và bảng tổng kết.",
    "sprites": [
      {
        "name": "Thùng tái chế",
        "assetKey": "bin",
        "role": "Di chuyển ngang đón vật phẩm tái chế",
        "x": 0,
        "y": -135,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Vỏ chai nhựa",
        "assetKey": "trash",
        "role": "Tạo bản sao rơi cộng 1 điểm",
        "x": -90,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Ngôi sao xanh",
        "assetKey": "star",
        "role": "Vật thưởng hiếm cộng 3 điểm",
        "x": 0,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Hòn đá",
        "assetKey": "obstacle",
        "role": "Vật cản trừ 1 năng lượng",
        "x": 95,
        "y": 155,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào màn chơi chính",
        "x": 0,
        "y": -20,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      },
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Thiết kế màn hình mở đầu có tiêu đề, hướng dẫn ngắn và Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Sử dụng kỹ thuật Bản sao (Clone) để sinh Vỏ chai nhựa rơi đều từ trên xuống theo tọa độ X ngẫu nhiên; hứng trúng cộng 1 điểm rồi xóa bản sao, chạm đáy cũng xóa bản sao.",
      "Kết hợp Ngôi sao xanh (xuất hiện thưa hơn, hứng trúng +3 điểm) và Hòn đá (chạm vào -1 Năng lượng); tự động tăng Cấp độ mỗi khi đạt 10 và 20 điểm kèm chuyển phông nền và tăng tốc độ rơi.",
      "Khi hết 60 giây hoặc Năng lượng = 0, xóa toàn bộ bản sao đang rơi, chuyển sang Sân khấu hội diễn công bố Điểm, Cấp độ đạt được và hiện nút Chơi lại."
    ],
    "part2": [
      "Bổ sung chế độ Chuỗi hoàn hảo: hứng liên tiếp 5 vỏ chai không để rơi sẽ được hồi 1 Năng lượng (tối đa 3).",
      "Cho người chơi nhập tên ở màn hình đầu và lưu biến Kỷ lục điểm cao nhất.",
      "Thêm nút Tạm dừng / Tiếp tục bằng phím P."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin nhắn điều phối và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Dùng Bản sao (Clone) sinh Vỏ chai nhựa chuẩn, xóa bản sao sạch không rò rỉ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kết hợp đủ 3 loại vật rơi (+1 điểm, +3 điểm thưởng, -1 năng lượng) và tăng Cấp độ tự động",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc sạch sẽ trên Sân khấu hội diễn kèm nút Chơi lại hoạt động đúng nhiều lượt",
        "maxPoints": 1.0
      },
      {
        "criteria": "Phần mở rộng sáng tạo (chuỗi hồi năng lượng, kỷ lục, tạm dừng)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiến trúc kịch bản khoa học, thẩm mỹ cao",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Quản lý vòng đời Bản sao chuẩn xác, không bị kẹt vật thể khi chơi lại.",
      "Chuyển cảnh theo cấp độ kết hợp tốc độ tăng mượt mà.",
      "Cơ chế thưởng chuỗi và tạm dừng thể hiện tư duy thiết kế phần mềm tốt."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Vỏ chai nhựa dùng tạo bản sao của bản thân mỗi (1.2 - Cấp độ*0.2) giây; bản sao rơi tốc độ theo Cấp độ, chạm thùng +1 Điểm rồi xóa bản sao. Ngôi sao +3đ, Hòn đá -1 Năng lượng.",
    "params": {
      "targetScore": 25,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H01-1.svg",
      "end": "assets/minh-hoa/D1-H01-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H02",
    "title": "VƯỜN TOÁN ĐA CẤP ĐỘ",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Chú mèo Scratch xây dựng khu vườn ôn luyện Toán tiểu học gồm 3 bậc thử thách từ dễ đến nâng cao, sử dụng danh sách lưu kết quả từng câu để cuối buổi thống kê chính xác cho học sinh.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Thầy giáo nhí điều phối 3 bậc thi",
        "x": -140,
        "y": -55,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Tỏa sáng theo bậc thử thách",
        "x": 145,
        "y": 55,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu chinh phục",
        "x": 0,
        "y": -15,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút hỏi tên học sinh, đặt Điểm = 0, Cấp độ = 1, Năng lượng = 3 và xóa sạch Danh sách nhật ký trả lời.",
      "Thiết kế 9 câu hỏi chia 3 cấp độ: Cấp 1 (3 câu cộng/trừ phạm vi 50), Cấp 2 (3 câu bảng nhân 2–9), Cấp 3 (3 câu biểu thức hai bước dạng a × b + c).",
      "Mỗi câu hỏi ghi nhận kết quả ('Câu k: Đúng' hoặc 'Câu k: Sai') vào Danh sách nhật ký; trả lời đúng cộng điểm theo cấp độ (+1 / +2 / +3), trả lời sai trừ 1 Năng lượng và hiện hướng dẫn tính đúng.",
      "Hoàn thành 9 câu hoặc hết Năng lượng thì chuyển sang Sân khấu hội diễn, hiện Danh sách nhật ký, tổng điểm, gọi tên học sinh và có nút Chơi lại."
    ],
    "part2": [
      "Thêm đồng hồ giới hạn 15 giây cho mỗi câu hỏi ở Cấp độ 3.",
      "Thêm nút Trợ giúp 50/50 hoặc bỏ qua 1 câu khó (dùng tối đa 1 lần).",
      "Trao danh hiệu theo tổng điểm (Xuất sắc, Giỏi, Khá) kèm hiệu ứng Ngôi sao."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, nhập tên và khởi tạo biến + Danh sách nhật ký",
        "maxPoints": 1.5
      },
      {
        "criteria": "Sinh chính xác 3 cấp độ phép tính (cộng/trừ, nhân, biểu thức hai bước)",
        "maxPoints": 2.5
      },
      {
        "criteria": "Ghi Danh sách nhật ký, tính điểm phân bậc và xử lý Năng lượng chính xác",
        "maxPoints": 2.0
      },
      {
        "criteria": "Màn tổng kết hiển thị nhật ký, tên học sinh và nút Chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Phần mở rộng sáng tạo (đồng hồ câu hỏi, trợ giúp, danh hiệu)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tổ chức khối lệnh gọn gàng, chính xác toán học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Sử dụng Danh sách lưu nhật ký từng câu giúp giáo viên và học sinh xem lại lỗi sai.",
      "Độ khó 3 bậc tăng tiến chuẩn chương trình Toán tiểu học.",
      "Có thêm quyền trợ giúp 1 lần tăng chiều sâu tương tác."
    ],
    "answerGuide": "Danh sách: Nhật ký. Biến: Điểm, Cấp độ, Năng lượng, Tên, a, b, c, Kết quả. Lặp 9 lần: câu 1..3 cộng/trừ, 4..6 nhân, 7..9 biểu thức a*b+c. Ghi nhận đúng/sai vào Danh sách Nhật ký và cập nhật điểm theo Cấp độ.",
    "params": {
      "targetScore": 18,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 9,
      "quizMode": "multi_level"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H02-1.svg",
      "end": "assets/minh-hoa/D1-H02-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H03",
    "title": "SỨ MỆNH TRẠM VŨ TRỤ",
    "topic": "Khoa học & Vũ trụ",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chiếc tên lửa tiếp tế phải vượt qua 3 vành đai thiên thạch có tốc độ tăng dần để vận chuyển năng lượng lên trạm vũ trụ. Em hãy lập trình mô phỏng hành trình này với hệ thống nhiên liệu và nhiều màn chơi.",
    "sprites": [
      {
        "name": "Tên lửa nhỏ",
        "assetKey": "rocket",
        "role": "Phi thuyền điều khiển 4 hướng",
        "x": 0,
        "y": -145,
        "size": 62,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao đích",
        "assetKey": "star",
        "role": "Trạm vũ trụ phía trên",
        "x": 0,
        "y": 148,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Thiên thạch 1",
        "assetKey": "obstacle",
        "role": "Trượt ngang tầng thấp",
        "x": -160,
        "y": -55,
        "size": 60,
        "needSprite3": true
      },
      {
        "name": "Thiên thạch 2",
        "assetKey": "obstacle",
        "role": "Trượt ngang tầng giữa",
        "x": 160,
        "y": 10,
        "size": 60,
        "needSprite3": true
      },
      {
        "name": "Thiên thạch 3",
        "assetKey": "obstacle",
        "role": "Trượt ngang tầng cao",
        "x": -120,
        "y": 75,
        "size": 60,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Phóng tên lửa",
        "x": 0,
        "y": -10,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; khi bấm phát tin Bắt đầu, đặt Cấp độ = 1, Điểm = 0, Năng lượng = 3 và Thời gian = 60 giây.",
      "Điều khiển Tên lửa nhỏ bay 4 hướng mượt mà bằng phím mũi tên, xoay đúng mũi tên lửa theo hướng di chuyển.",
      "Ba Thiên thạch hoạt động đồng thời ở 3 tầng độ cao (-55, 10, 75) với tốc độ tỷ lệ thuận theo biến Cấp độ; chạm bất kỳ thiên thạch nào sẽ trừ 1 Năng lượng và đưa tên lửa về (-0, -145).",
      "Mỗi lần chạm Ngôi sao đích tăng Điểm thêm 2, tăng Cấp độ thêm 1, phát âm thanh và đưa tên lửa về vị trí xuất phát cho màn kế tiếp; hoàn thành 4 cấp độ sẽ chuyển sang Sân khấu hội diễn ăn mừng."
    ],
    "part2": [
      "Thêm Viên pha lê nhiên liệu xuất hiện ngẫu nhiên giữa đường; nhặt được sẽ cộng thêm 5 giây thời gian.",
      "Thêm thanh cảnh báo hoặc hiệu ứng chớp sáng khi Năng lượng chỉ còn 1.",
      "Thêm nút Chơi lại và bảng ghi nhớ Kỷ lục thời gian hoàn thành."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Tên lửa 4 hướng chính xác, xoay hướng tự nhiên",
        "maxPoints": 1.5
      },
      {
        "criteria": "Ba Thiên thạch chạy đồng thời tốc độ thay đổi theo Cấp độ, xử lý va chạm chuẩn",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển cấp độ liên hoàn, thắng khi qua 4 cấp hoặc thua khi hết năng lượng/giờ",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (nhiên liệu thưởng, cảnh báo, kỷ lục)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cân bằng độ khó tốt, giao diện ấn tượng",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Tốc độ 3 tầng thiên thạch điều khiển chung qua biến Cấp độ rất khoa học.",
      "Vật phẩm cộng thời gian thưởng thêm lựa chọn chiến thuật cho người chơi.",
      "Sân khấu gọn đẹp, hoạt động mượt trên máy cũ."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Cấp độ, Năng lượng, Thời gian. Ba thiên thạch di chuyển ngang với tốc độ (3 + Cấp độ), bật cạnh. Tên lửa chạm thiên thạch -> -1 Năng lượng về (0,-145); chạm đích -> +2 Điểm, +1 Cấp độ, về (0,-145); Cấp độ > 4 thì thắng.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H03-1.svg",
      "end": "assets/minh-hoa/D1-H03-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H04",
    "title": "NHÀ SƯU TẦM BẢN SAO",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Trong khu bảo tồn thiên nhiên, chú ong nhỏ cần thu thập mật từ nhiều bông hoa nở đồng thời nhờ bản sao, trong khi hai đám mây gió di chuyển ngang dọc trên bầu trời.",
    "sprites": [
      {
        "name": "Chú ong",
        "assetKey": "bee",
        "role": "Bay 4 hướng thu thập mật hoa",
        "x": -170,
        "y": -100,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Tạo 4 bản sao hoa nở khắp vườn",
        "x": 100,
        "y": 50,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Đám mây gió",
        "assetKey": "cloud",
        "role": "Di chuyển chéo cản đường",
        "x": 0,
        "y": 40,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào khu bảo tồn",
        "x": 0,
        "y": -20,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Đồng cỏ xanh mát",
        "assetKey": "meadow"
      },
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      }
    ],
    "part1": [
      "Màn hình khởi động có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 55 giây.",
      "Dùng lệnh Tạo bản sao để trên sân khấu luôn duy trì nhiều Bông hoa ở các tọa độ ngẫu nhiên khác nhau (tránh sát mép).",
      "Khi Chú ong chạm một bản sao Bông hoa, cộng 1 điểm, phát âm thanh, xóa bản sao đó và tự sinh bản sao hoa mới; mỗi 8 điểm tăng Cấp độ và đổi phông nền.",
      "Đám mây gió bay chéo bật lại khi chạm cạnh với tốc độ tăng theo Cấp độ; chạm Chú ong sẽ trừ 1 Năng lượng và đưa ong về góc xuất phát; kết thúc sạch mọi bản sao khi hết giờ hoặc hết năng lượng."
    ],
    "part2": [
      "Thêm Bông hoa vàng đặc biệt (đổi hiệu ứng màu) cộng 2 điểm khi thu thập.",
      "Hiển thị lời nhắc khi lên cấp độ mới và nút Chơi lại khi kết thúc.",
      "Thêm thanh đếm số hoa đã thu gom trong mỗi cấp độ."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin nhắn và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Tạo và quản lý nhiều bản sao Bông hoa đồng thời, xóa sạch khi kết thúc",
        "maxPoints": 2.5
      },
      {
        "criteria": "Đám mây gió di chuyển chéo theo Cấp độ và xử lý va chạm trừ năng lượng",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển cấp độ, đổi phông nền và tổng kết điểm rõ ràng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Phần mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kịch bản gọn gàng, chạy ổn định không lag",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Dùng bản sao hoa đồng thời tạo trải nghiệm tự nhiên như vườn hoa thật.",
      "Xóa sạch bản sao bằng tin nhắn Kết thúc đảm bảo chơi lại không bị lỗi.",
      "Cân bằng tốt giữa tốc độ ong và tốc độ đám mây gió."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Sinh hoa, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Khi Bắt đầu tạo 4 bản sao Bông hoa; mỗi bản sao chờ chạm Chú ong thì cộng Điểm, phát pop, tạo 1 bản sao mới rồi xóa bản thân.",
    "params": {
      "targetScore": 20,
      "timeLimit": 55,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H04-1.svg",
      "end": "assets/minh-hoa/D1-H04-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H05",
    "title": "PHÒNG VẼ HÌNH HỌC SỐ",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Em hãy xây dựng phòng vẽ hình học thông minh cho phép người dùng vừa vẽ tự do bằng chuột, vừa nhập số cạnh N (từ 3 đến 12) để chương trình tự tính góc xoay 360/N và vẽ đa giác đều hoặc hoa đa giác lồng nhau.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Thực hiện vẽ tự do và vẽ đa giác tự động",
        "x": 0,
        "y": 0,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Đa giác",
        "assetKey": "button",
        "role": "Hỏi số cạnh N và vẽ đa giác đều",
        "x": -155,
        "y": 145,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Hoa văn",
        "assetKey": "button",
        "role": "Vẽ vòng hoa xoay từ đa giác N cạnh",
        "x": 0,
        "y": 145,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Xóa toàn bộ nét vẽ",
        "x": 155,
        "y": 145,
        "size": 70,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Khởi tạo mở rộng Bút vẽ (Pen), đặt biến Số cạnh = 6, Độ dài cạnh = 50, Cỡ nét = 3 và bố trí 3 nút chức năng ở hàng trên cùng (Y = 145).",
      "Hỗ trợ chế độ vẽ tự do khi nhấn giữ chuột ở vùng bảng vẽ (Y < 110); bấm phím 1–4 đổi 4 màu bút khác nhau.",
      "Khi bấm Nút Đa giác, hỏi người dùng nhập Số cạnh (3 đến 12), kiểm tra hợp lệ rồi tự động vẽ đa giác đều bằng công thức góc xoay = 360 / Số cạnh.",
      "Khi bấm Nút Hoa văn, sử dụng khối lệnh riêng (My Blocks) để vẽ 12 đa giác đều N cạnh xoay quanh tâm (mỗi lần xoay 30 độ và đổi màu bút); bấm Nút Xóa bảng xóa sạch sân khấu."
    ],
    "part2": [
      "Cho phép người dùng điều chỉnh Độ dài cạnh và Cỡ nét bằng thanh trượt (Slider) ngay trên sân khấu.",
      "Thêm chế độ Vẽ xoắn ốc đa giác (mỗi bước tăng độ dài cạnh thêm 3).",
      "Hiển thị thông báo lỗi thân thiện nếu người dùng nhập số cạnh ngoài khoảng 3 đến 12."
    ],
    "rubric": [
      {
        "criteria": "Bố trí giao diện nút bấm và khởi tạo mở rộng Pen, biến tham số",
        "maxPoints": 1.5
      },
      {
        "criteria": "Chế độ vẽ tự do giới hạn vùng bảng vẽ + đổi màu bằng phím 1–4",
        "maxPoints": 1.5
      },
      {
        "criteria": "Nhập Số cạnh, kiểm tra hợp lệ và vẽ chính xác đa giác đều theo công thức 360/N",
        "maxPoints": 2.0
      },
      {
        "criteria": "Vẽ vòng hoa đa giác dùng Khối của tôi (My Blocks) + nút Xóa bảng",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (thanh trượt, xoắn ốc, bắt lỗi nhập liệu)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Toán học chuẩn xác, sản phẩm đẹp và trực quan",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Áp dụng chính xác công thức hình học 360/N bằng lập trình Scratch.",
      "Kết hợp Khối của tôi (My Blocks) giúp cấu trúc chương trình chuyên nghiệp.",
      "Kiểm tra dữ liệu nhập vào giúp phần mềm an toàn, không lỗi."
    ],
    "answerGuide": "Mở rộng Pen. Biến: Số cạnh, Độ dài cạnh, Cỡ nét. Tin nhắn: Vẽ đa giác, Vẽ hoa văn, Xóa bảng. Kiểm tra Số cạnh >= 3 và <= 12; vẽ đa giác bằng lặp (Số cạnh) lần: di chuyển (Độ dài cạnh), xoay phải (360 / Số cạnh).",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H05-1.svg",
      "end": "assets/minh-hoa/D1-H05-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H06",
    "title": "NHANH TAY CHỌN ĐÚNG",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trong sân chơi tư duy nhanh, các thẻ mục tiêu xuất hiện ngẫu nhiên kèm yêu cầu thay đổi theo từng vòng. Em hãy lập trình trò chơi kiểm tra phản xạ chọn đúng đối tượng được yêu cầu theo từng lượt nhé.",
    "sprites": [
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Đối tượng nhóm 1",
        "x": -110,
        "y": 30,
        "size": 80,
        "needSprite3": true
      },
      {
        "name": "Quả táo",
        "assetKey": "apple",
        "role": "Đối tượng nhóm 2",
        "x": 0,
        "y": 30,
        "size": 80,
        "needSprite3": true
      },
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Đối tượng nhóm 3",
        "x": 110,
        "y": 30,
        "size": 80,
        "needSprite3": true
      },
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "MC đọc tên mục tiêu cần nháy",
        "x": -175,
        "y": -110,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào trò chơi",
        "x": 0,
        "y": -30,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3, Thời gian = 45 giây và Danh sách mục tiêu gồm 3 tên ('Ngôi sao', 'Quả táo', 'Bông hoa').",
      "Ở mỗi lượt, chương trình chọn ngẫu nhiên 1 mục tiêu từ Danh sách, Mèo Scratch hô to tên mục tiêu đó và cả 3 nhân vật đổi sang các vị trí ngẫu nhiên mới không đè lên Mèo Scratch.",
      "Nếu người chơi nháy trúng đúng nhân vật Mèo yêu cầu thì cộng 1 điểm, phát âm thanh vui và chuyển lượt mới ngay; nếu nháy nhầm nhân vật khác thì trừ 1 Năng lượng.",
      "Khi Thời gian = 0 hoặc Năng lượng = 0, phát tin Kết thúc, ẩn 3 đối tượng và Mèo Scratch công bố điểm cùng nút Chơi lại."
    ],
    "part2": [
      "Thêm biến Cấp độ: đạt 10 điểm sẽ thu nhỏ nhẹ 3 đối tượng và tự đổi vị trí nhanh hơn nếu người chơi chưa kịp nháy sau 2 giây.",
      "Thêm biến Chuỗi đúng liên tiếp để thưởng thêm 2 điểm mỗi 5 lượt đúng liền.",
      "Bổ sung đối tượng thứ 4 (Chiếc lá) để tăng độ đa dạng."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Danh sách mục tiêu và khởi tạo biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Sinh ngẫu nhiên mục tiêu mỗi lượt, Mèo thông báo rõ và xáo trộn vị trí 3 đối tượng",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra nháy đúng (+1 điểm) / nháy nhầm (-1 năng lượng) chính xác",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc đúng điều kiện và hỗ trợ chơi lại mượt",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Ý tưởng tương tác thông minh, giao diện đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Kết hợp Danh sách + phát tin nhắn đồng bộ 4 nhân vật rất mượt mà.",
      "Tránh đặt vật phẩm che khuất Mèo Scratch và bảng điểm.",
      "Thử thách tăng dần theo điểm số rất cuốn hút."
    ],
    "answerGuide": "Danh sách: Mục tiêu. Biến: Điểm, Năng lượng, Thời gian, Cần chọn. Tin nhắn: Bắt đầu, Lượt mới, Kết thúc. Khi Lượt mới, chọn ngẫu nhiên biến Cần chọn từ Danh sách, 3 đối tượng nhảy vị trí mới; khi bấm mỗi đối tượng so sánh tên mình với Cần chọn.",
    "params": {
      "targetScore": 18,
      "timeLimit": 45,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H06-1.svg",
      "end": "assets/minh-hoa/D1-H06-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H07",
    "title": "RÔ-BỐT DỌN SÂN THÔNG MINH",
    "topic": "An toàn & Kỹ năng sống",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Chiếc rô-bốt trợ lý được giao nhiệm vụ thu gom vỏ chai nhựa trên sân trường và tự quản lý năng lượng pin. Em hãy lập trình mô phỏng hoạt động của rô-bốt với hai chế độ điều khiển và sạc pin.",
    "sprites": [
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Di chuyển thu gom chai và sạc pin",
        "x": -165,
        "y": -90,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Vỏ chai nhựa",
        "assetKey": "trash",
        "role": "Tạo bản sao rải rác trên sân",
        "x": 80,
        "y": 40,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Trạm sạc sao",
        "assetKey": "star",
        "role": "Góc sạc hồi năng lượng cho rô-bốt",
        "x": -185,
        "y": 115,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Hòn đá",
        "assetKey": "obstacle",
        "role": "Chướng ngại vật di chuyển ngang",
        "x": 20,
        "y": -10,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi động rô-bốt",
        "x": 0,
        "y": -25,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Pin = 100, Thời gian = 60 giây và sinh 3 bản sao Vỏ chai nhựa ngẫu nhiên.",
      "Điều khiển Rô-bốt trợ lý đi 4 hướng bằng phím mũi tên; cứ mỗi giây hoạt động, Pin giảm 3 đơn vị (nếu Pin = 0 thì dừng kết thúc).",
      "Khi Rô-bốt chạm bản sao Vỏ chai nhựa, cộng 1 điểm, phát âm thanh, xóa bản sao và sinh bản sao chai mới; khi chạm Trạm sạc sao ở góc trên trái thì nạp lại Pin lên 100.",
      "Nếu chạm Hòn đá di chuyển ngang thì mất ngay 20 Pin và bật nhẹ lùi lại; hết 60 giây hoặc Pin <= 0 thì phát tin Kết thúc và tổng kết số chai thu gom."
    ],
    "part2": [
      "Thêm phím A để bật/tắt Chế độ tự động lái: rô-bốt tự xoay hướng về phía Vỏ chai nhựa để tiến tới.",
      "Khi Pin xuống dưới 25, Rô-bốt hiện lời cảnh báo 'Sắp hết pin, hãy tới Trạm sạc!'.",
      "Thêm nút Chơi lại và bảng thành tích cao nhất."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, bố trí 5 nhân vật và khởi tạo biến Điểm, Pin, Thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quản lý hao hụt Pin theo thời gian và nạp đầy Pin tại Trạm sạc sao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Bản sao Vỏ chai nhựa hoạt động ổn định + xử lý va chạm Hòn đá trừ 20 Pin",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc gọn khi hết giờ hoặc hết Pin, xóa sạch bản sao",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (chế độ tự động, cảnh báo pin yếu, chơi lại)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Mô phỏng thực tế giàu tư duy kỹ thuật",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Cơ chế quản lý Pin kết hợp Trạm sạc mang lại chiều sâu chiến thuật thú vị.",
      "Cảnh báo khi pin dưới 25% rất trực quan và thân thiện.",
      "Chế độ tự động lái thể hiện năng lực lập trình nâng cao xuất sắc."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Pin, Thời gian. Rô-bốt điều khiển 4 hướng, mỗi giây giảm Pin 3; chạm Trạm sạc đặt Pin = 100; chạm bản sao Vỏ chai +1 Điểm; chạm Hòn đá -20 Pin.",
    "params": {
      "targetScore": 18,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H07-1.svg",
      "end": "assets/minh-hoa/D1-H07-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H08",
    "title": "BẢNG TỪ VỰNG KHÔNG TRÙNG",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Để tránh học sinh gặp lại cùng một câu hỏi trong một lượt ôn tập, em hãy thiết kế phần mềm đố vui tiếng Việt – tiếng Anh sử dụng danh sách phụ để bốc ngẫu nhiên 6 từ hoàn toàn không trùng lặp.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Giáo viên nhí hướng dẫn ôn từ",
        "x": -135,
        "y": -55,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Từ điển minh họa",
        "x": 140,
        "y": -55,
        "size": 80,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào bài ôn tập",
        "x": 0,
        "y": -10,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; khi bấm sẽ nạp đầy đủ 8 cặp từ tiếng Việt – tiếng Anh (ví dụ: Mèo–cat, Táo–apple, Sách–book, Sao–star, Hoa–flower, Cá–fish, Cây–tree, Bóng–ball) vào 2 danh sách gốc.",
      "Sao chép dữ liệu sang 2 danh sách làm việc; ở mỗi lượt chọn 1 vị trí ngẫu nhiên từ 1 đến độ dài danh sách làm việc, hỏi nghĩa tiếng Anh rồi xóa phần tử vừa hỏi khỏi danh sách làm việc để không bao giờ bị trùng.",
      "Thực hiện 6 câu hỏi: trả lời đúng tăng Điểm thêm 1 và phát âm thanh vui; trả lời sai hiển thị từ tiếng Anh đúng để ghi nhớ.",
      "Hoàn thành 6 câu, chuyển sang Sân khấu hội diễn thông báo điểm và nút Ôn lượt mới (khởi tạo lại đầy đủ danh sách)."
    ],
    "part2": [
      "Thêm chế độ Đảo chiều cho phép chọn dịch Anh -> Việt hoặc Việt -> Anh.",
      "Thêm biến Gợi ý hiện chữ cái đầu tiên của từ cần nhập (ví dụ: 'Bắt đầu bằng chữ a').",
      "Lưu danh sách các từ trả lời sai để cuối bài hiển thị mục 'Từ em cần ôn thêm'."
    ],
    "rubric": [
      {
        "criteria": "Tổ chức đầy đủ 8 cặp từ gốc trong Danh sách và màn hình khởi đầu",
        "maxPoints": 1.5
      },
      {
        "criteria": "Thuật toán chọn ngẫu nhiên không trùng lặp bằng cách xóa khỏi danh sách tạm",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kiểm tra đáp án, cộng điểm và phản hồi chính xác cho cả 6 lượt",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển cảnh tổng kết và nút Ôn lượt mới nạp lại danh sách đúng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (đảo chiều, gợi ý chữ đầu, từ cần ôn)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giải thuật sắc bén, trình bày rõ ràng",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Thuật toán rút ngẫu nhiên không hoàn lại bằng List là kỹ thuật cốt lõi của Bảng D1 nâng cao.",
      "Gợi ý chữ cái đầu và danh sách từ cần ôn thêm rất hữu ích cho việc học.",
      "Chơi lại nhiều lần vẫn nạp lại đủ 8 từ gốc không bị rỗng."
    ],
    "answerGuide": "Danh sách: Từ Việt gốc, Từ Anh gốc, Từ Việt tạm, Từ Anh tạm. Biến: Điểm, Vị trí. Lặp 6 lần: đặt Vị trí = ngẫu nhiên 1..(độ dài Từ Việt tạm), hỏi, kiểm tra đáp án rồi xóa phần tử thứ (Vị trí) khỏi cả 2 danh sách tạm.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "vocab"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H08-1.svg",
      "end": "assets/minh-hoa/D1-H08-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H09",
    "title": "CÁNH BƯỚM ĐỔI MÙA",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Khu vườn kỳ diệu chuyển mình qua 3 mùa Xuân – Hạ – Thu theo số bông hoa chú bướm thụ phấn được. Em hãy lập trình hành trình đa cảnh với bản sao hoa, mây gió tăng tốc và huy hiệu hoàn thành.",
    "sprites": [
      {
        "name": "Cánh bướm",
        "assetKey": "butterfly",
        "role": "Bay 4 hướng thụ phấn cho hoa",
        "x": -160,
        "y": -90,
        "size": 75,
        "needSprite3": false
      },
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Sinh bản sao ngẫu nhiên khắp vườn",
        "x": 100,
        "y": 50,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Đám mây gió",
        "assetKey": "cloud",
        "role": "Gió mùa di chuyển chéo cản đường",
        "x": 0,
        "y": 20,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Mở khu vườn 4 mùa",
        "x": 0,
        "y": -25,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      },
      {
        "name": "Đồng cỏ xanh mát",
        "assetKey": "meadow"
      },
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      }
    ],
    "part1": [
      "Màn chào có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3, Mùa = 1 (Xuân), Thời gian = 60 giây.",
      "Sinh đồng thời 3 bản sao Bông hoa trên sân khấu; chạm mỗi bản sao hoa tăng Điểm thêm 1, phát âm thanh, xóa bản sao và sinh hoa mới.",
      "Khi Điểm đạt 7 thì chuyển sang Mùa 2 (Hạ – Đồng cỏ xanh mát), đạt 14 chuyển sang Mùa 3 (Thu – Công viên cây xanh); mỗi lần chuyển mùa tăng tốc độ Đám mây gió và đổi hiệu ứng màu hoa.",
      "Chạm Đám mây gió trừ 1 Năng lượng và đưa bướm về góc xuất phát; đạt 21 điểm sẽ thắng lớn, hoặc dừng khi hết giờ/năng lượng (xóa sạch bản sao)."
    ],
    "part2": [
      "Thêm vật phẩm Giọt sương (Giọt nước) xuất hiện mỗi 15 giây giúp hồi 1 Năng lượng.",
      "Hiển thị thông báo tên mùa mới xuất hiện nổi bật trong 1,5 giây mỗi lần chuyển mùa.",
      "Thêm nút Chơi lại và kỷ lục điểm cao nhất."
    ],
    "rubric": [
      {
        "criteria": "Màn chào, khởi tạo 4 biến và 3 phông nền tương ứng 3 mùa",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quản lý 3 bản sao Bông hoa đồng thời ổn định, xóa sạch khi kết thúc",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển mùa tự động tại mốc 7 và 14 điểm kèm tăng tốc Đám mây gió",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện thắng 21 điểm / kết thúc và tổng kết rõ ràng",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Thẩm mỹ tươi đẹp, hiệu ứng chuyển mùa mượt",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Cấu trúc 3 mùa gắn với 3 phông nền tạo câu chuyện thiên nhiên giàu chất thơ.",
      "Hồi năng lượng bằng giọt sương hợp logic câu chuyện.",
      "Quản lý bản sao sạch sẽ giữa các lượt chơi."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ (Mùa), Thời gian. Sinh 3 bản sao hoa; xét Điểm để đổi phông nền và tăng Cấp độ. Đám mây gió chạy chéo tốc độ (3 + Cấp độ).",
    "params": {
      "targetScore": 21,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H09-1.svg",
      "end": "assets/minh-hoa/D1-H09-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H10",
    "title": "HỘP NHẠC THÔNG MINH",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Em hãy thiết kế trò chơi thử tài trí nhớ và phản xạ âm nhạc trên sân khấu: các nốt nhạc sáng màu sẽ xuất hiện theo từng đợt nhanh dần, kèm nốt sao thưởng và đám mây nhiễu.",
    "sprites": [
      {
        "name": "Nốt nhạc vui",
        "assetKey": "music",
        "role": "Bản sao nốt nhạc cộng 1 điểm",
        "x": -90,
        "y": 40,
        "size": 80,
        "needSprite3": true
      },
      {
        "name": "Ngôi sao nhạc",
        "assetKey": "star",
        "role": "Nốt đặc biệt cộng 3 điểm",
        "x": 90,
        "y": 40,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Đám mây nhiễu",
        "assetKey": "cloud",
        "role": "Nháy nhầm trừ 1 năng lượng",
        "x": 0,
        "y": -40,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Nhạc trưởng công bố điểm",
        "x": -175,
        "y": -110,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Mở màn hòa tấu",
        "x": 0,
        "y": -15,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3, Cấp độ = 1 và Thời gian = 50 giây.",
      "Dùng Bản sao để sinh liên tục Nốt nhạc vui ở vị trí ngẫu nhiên, tự ẩn/xóa sau 2 giây nếu không kịp nháy; nháy trúng cộng 1 điểm, phát âm thanh rồi xóa bản sao.",
      "Ngôi sao nhạc xuất hiện theo chu kỳ 5 giây (nháy trúng +3 điểm); Đám mây nhiễu đổi vị trí liên tục (nháy nhầm -1 Năng lượng).",
      "Cứ mỗi 12 điểm tăng Cấp độ, rút ngắn thời gian tồn tại của bản sao nốt nhạc; khi hết giờ hoặc Năng lượng = 0 xóa toàn bộ bản sao, Mèo Scratch công bố kết quả và hiện nút Chơi lại."
    ],
    "part2": [
      "Thêm biến Độ chính xác hoặc Chuỗi trúng liên tiếp để thưởng thêm điểm.",
      "Cho Nốt nhạc phóng to nhẹ rồi mờ dần trước khi biến mất.",
      "Thêm lựa chọn tốc độ Khởi động (Nhẹ nhàng / Sôi động) ở màn hình đầu."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Sinh và tự hủy bản sao Nốt nhạc vui sau thời gian tồn tại hợp lý",
        "maxPoints": 2.5
      },
      {
        "criteria": "Xử lý đúng cả 3 đối tượng (+1, +3, -1 năng lượng) và tăng Cấp độ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Dọn sạch bản sao khi kết thúc và nút Chơi lại chạy chuẩn",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Sân khấu sống động, phản hồi nhanh nhạy",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Hiệu ứng nốt nhạc xuất hiện rồi biến mất sau thời gian quy định tạo kịch tính cao.",
      "Kết hợp nốt thưởng +3 điểm tạo điểm nhấn thú vị.",
      "Tổ chức bản sao gọn nhẹ, không gây chậm máy."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Nốt nhạc tạo bản sao tại vị trí ngẫu nhiên, đợi (2.2 - Cấp độ*0.3) giây rồi tự xóa; nếu được bấm trước khi hết giờ thì cộng 1 Điểm, phát pop rồi xóa bản thân.",
    "params": {
      "targetScore": 24,
      "timeLimit": 50,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H10-1.svg",
      "end": "assets/minh-hoa/D1-H10-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H11",
    "title": "VƯỢT BÃI ĐÁ SAN HÔ",
    "topic": "Thể thao & Khám phá",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chú cá nhỏ muốn bơi qua 3 dòng chảy có các hòn đá lăn ngang để đưa viên pha lê sáng về tổ ở đầu bên kia. Em hãy lập trình trò chơi vượt chướng ngại 3 làn kèm hệ thống cấp độ tăng dần.",
    "sprites": [
      {
        "name": "Chú cá nhỏ",
        "assetKey": "fish",
        "role": "Bơi từ trái sang phải chạm đích",
        "x": -195,
        "y": 0,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Mục tiêu phía bên phải",
        "x": 195,
        "y": 0,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Hòn đá 1",
        "assetKey": "obstacle",
        "role": "Chuyển động dọc cột X = -85",
        "x": -85,
        "y": 115,
        "size": 58,
        "needSprite3": true
      },
      {
        "name": "Hòn đá 2",
        "assetKey": "obstacle",
        "role": "Chuyển động dọc cột X = 0",
        "x": 0,
        "y": -115,
        "size": 58,
        "needSprite3": true
      },
      {
        "name": "Hòn đá 3",
        "assetKey": "obstacle",
        "role": "Chuyển động dọc cột X = 85",
        "x": 85,
        "y": 115,
        "size": 58,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào màn bơi vượt cản",
        "x": 0,
        "y": -20,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình chào có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Cấp độ = 1, Năng lượng = 3 và Thời gian = 60 giây.",
      "Điều khiển Chú cá nhỏ bơi 4 hướng bằng phím mũi tên, xoay hướng trái – phải tự nhiên.",
      "Ba Hòn đá chuyển động lên xuống dọc 3 cột (-85, 0, 85) lệch pha nhau với tốc độ tăng theo biến Cấp độ.",
      "Chạm Hòn đá trừ 1 Năng lượng và đưa Chú cá nhỏ về (-195, 0); chạm Viên pha lê cộng 2 điểm, tăng Cấp độ thêm 1, quay lại vạch xuất phát và chiến thắng khi hoàn thành 4 cấp độ."
    ],
    "part2": [
      "Thêm vật phẩm Ngôi sao biển xuất hiện ngẫu nhiên giữa hồ giúp cộng thêm 1 điểm thưởng.",
      "Thêm hiệu ứng bóng nước nhỏ (bản sao) trôi lên phía sau để khung cảnh tự nhiên hơn.",
      "Thêm nút Chơi lại và lưu Kỷ lục thời gian vượt qua 4 cấp độ."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, bố trí 6 nhân vật và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chú cá nhỏ 4 hướng mượt, đặt kiểu xoay trái – phải",
        "maxPoints": 1.5
      },
      {
        "criteria": "Ba Hòn đá chạy lệch pha với tốc độ theo Cấp độ và xử lý va chạm chính xác",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tăng cấp độ, điều kiện thắng 4 cấp / thua và kết thúc sạch sẽ",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cân đối khoảng cách hợp lý, giao diện tươi sáng",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ba làn cản lệch pha tạo nhịp di chuyển khoa học, không bị bít đường.",
      "Hiệu ứng bóng nước nhỏ bằng bản sao rất đẹp mắt và nhẹ máy.",
      "Có bảng kỷ lục thời gian khích lệ học sinh rèn luyện."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Cấp độ, Năng lượng, Thời gian. Ba hòn đá chạy dọc ở X=-85, 0, 85 với tốc độ (3 + Cấp độ). Chú cá chạm đá -> -1 Năng lượng về (-195,0); chạm Viên pha lê -> +2 Điểm, +1 Cấp độ, đủ 4 cấp thắng.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H11-1.svg",
      "end": "assets/minh-hoa/D1-H11-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H12",
    "title": "THÁM HIỂM SAO BĂNG",
    "topic": "Khoa học & Vũ trụ",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Đêm mưa sao băng kỳ thú, chiếc tên lửa nghiên cứu cần hứng các ngôi sao năng lượng và viên pha lê vũ trụ bằng hệ thống bản sao, đồng thời né tránh mảnh thiên thạch tối màu.",
    "sprites": [
      {
        "name": "Tên lửa nhỏ",
        "assetKey": "rocket",
        "role": "Di chuyển ngang phía dưới hứng sao",
        "x": 0,
        "y": -130,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Tạo bản sao rơi cộng 1 điểm",
        "x": -80,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Vật thưởng hiếm cộng 3 điểm",
        "x": 0,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Thiên thạch",
        "assetKey": "obstacle",
        "role": "Tránh va chạm (-1 năng lượng)",
        "x": 90,
        "y": 155,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi động tàu nghiên cứu",
        "x": 0,
        "y": -20,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình khởi động có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3, Cấp độ = 1 và Thời gian = 60 giây.",
      "Điều khiển Tên lửa nhỏ sang trái/phải mượt mà bằng phím mũi tên ở cạnh dưới sân khấu.",
      "Dùng Bản sao sinh Ngôi sao rơi đều (+1 điểm); kết hợp Viên pha lê rơi nhanh hơn (+3 điểm) và Thiên thạch (-1 Năng lượng).",
      "Tự động nâng Cấp độ tại mốc 10 và 20 điểm làm tăng tốc độ rơi; khi hết 60 giây hoặc Năng lượng = 0 thì xóa toàn bộ bản sao, tổng kết trên Sân khấu hội diễn cùng nút Chơi lại."
    ],
    "part2": [
      "Thêm phím Space kích hoạt 'Tăng tốc ngắn' trong 2 giây giúp tên lửa lướt nhanh hơn (hồi sau 6 giây).",
      "Lưu biến Kỷ lục điểm cao nhất giữa các lượt chơi lại.",
      "Thêm lời bình luận khoa học vui về mưa sao băng ở màn hình tổng kết."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Bản sao Ngôi sao rơi chuẩn xác, xóa sạch bản sao khi chạm tên lửa/đáy/kết thúc",
        "maxPoints": 2.0
      },
      {
        "criteria": "Phối hợp đủ 3 vật rơi (+1, +3, -1 năng lượng) và tăng Cấp độ tại mốc 10, 20",
        "maxPoints": 2.5
      },
      {
        "criteria": "Màn tổng kết rõ ràng cùng nút Chơi lại hoạt động ổn định",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (tăng tốc Space, kỷ lục, lời bình)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hình ảnh vũ trụ đẹp, mã nguồn khoa học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Kỹ năng Tăng tốc bằng phím Space có thời gian hồi tạo nét sáng tạo nổi bật.",
      "Vật phẩm hiếm +3 điểm rơi nhanh hơn tạo sự thú vị rõ rệt.",
      "Xóa sạch bản sao khi kết thúc bảo đảm chạy mượt nhiều lượt."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Ngôi sao tạo bản sao rơi tốc độ (4 + Cấp độ); Viên pha lê +3đ; Thiên thạch -1 Năng lượng. Đạt 10, 20 điểm tăng Cấp độ.",
    "params": {
      "targetScore": 25,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H12-1.svg",
      "end": "assets/minh-hoa/D1-H12-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H13",
    "title": "TÌM QUY LUẬT DÃY SỐ",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Tìm quy luật dãy số giúp học sinh tiểu học phát triển tư duy logic tuyệt vời. Em hãy lập trình phần mềm tự động sinh 8 dãy số theo nhiều quy luật (cộng đều, nhân đôi, tăng dần) và chấm điểm chi tiết.",
    "sprites": [
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Sinh dãy số quy luật và chấm bài",
        "x": -135,
        "y": -55,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Hiệu ứng chúc mừng khi trả lời đúng",
        "x": 140,
        "y": 50,
        "size": 75,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào thử thách dãy số",
        "x": 0,
        "y": -10,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình khởi đầu có Nút Bắt đầu; bấm nút hỏi tên học sinh, đặt Điểm = 0, Năng lượng = 3 và làm trống Danh sách kết quả.",
      "Tự động sinh 8 câu hỏi tìm số thứ 5 của dãy số theo 3 dạng quy luật: cộng đều (a, a+d, a+2d, a+3d, ?), nhân đôi (a, 2a, 4a, 8a, ?) và khoảng cách tăng dần (+1, +2, +3, +4).",
      "Kiểm tra đáp án người học nhập vào: đúng cộng 1 điểm (riêng dạng tăng dần cộng 2 điểm), Ngôi sao xoay chúc mừng; sai trừ 1 Năng lượng và giải thích quy luật của dãy số đó.",
      "Ghi lại lịch sử từng câu vào Danh sách kết quả; kết thúc chuyển sang Sân khấu hội diễn công bố tổng điểm, tên học sinh và nút Thử thách lại."
    ],
    "part2": [
      "Thêm nút Gợi ý (dùng tối đa 2 lần) nói ra quy luật gợi mở mà không lộ đáp số (ví dụ: 'Mỗi số hơn số trước cùng một lượng').",
      "Thêm chế độ chọn 1 trong 3 dạng quy luật để học sinh luyện chuyên sâu.",
      "Hiển thị thời gian hoàn thành 8 câu hỏi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, nhập tên học sinh và khởi tạo biến + Danh sách kết quả",
        "maxPoints": 1.5
      },
      {
        "criteria": "Sinh ngẫu nhiên chuẩn xác 3 dạng dãy số quy luật khác nhau",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chấm điểm, giải thích quy luật khi sai và lưu kết quả vào Danh sách",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tổng kết rõ ràng trên Sân khấu hội diễn kèm nút Thử thách lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (nút gợi ý, chọn dạng, đồng hồ)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tư duy thuật toán tốt, trình bày rõ đẹp",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Tự động sinh dãy số bằng công thức giúp mỗi lần chơi là một bộ đề hoàn toàn mới.",
      "Giải thích quy luật cụ thể khi trả lời sai giúp học sinh tiến bộ thực sự.",
      "Nút Gợi ý thông minh, vừa sức học sinh lớp 4–5."
    ],
    "answerGuide": "Danh sách: Kết quả từng câu. Biến: Điểm, Năng lượng, Tên, Loại, a, d, Số1..Số4, Đáp án. Lặp 8 lần chọn ngẫu nhiên Loại 1..3, tính 4 số đầu và Đáp án, ghép chuỗi hiển thị dãy số rồi kiểm tra Trả lời.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 8,
      "quizMode": "sequence"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H13-1.svg",
      "end": "assets/minh-hoa/D1-H13-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H14",
    "title": "KÍNH VẠN HOA TƯƠNG TÁC",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Chiếc kính vạn hoa phản chiếu một nét vẽ thành 4 nét đối xứng rực rỡ quanh tâm sân khấu. Em hãy sử dụng mở rộng Bút vẽ (Pen) để lập trình công cụ vẽ đối xứng 4 góc đầy kỳ diệu này nhé.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Bút chính vẽ nét đối xứng 4 góc",
        "x": 0,
        "y": 0,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Đối xứng",
        "assetKey": "button",
        "role": "Bật/tắt chế độ vẽ đối xứng 4 góc",
        "x": -155,
        "y": 145,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Cầu vồng",
        "assetKey": "button",
        "role": "Bật/tắt tự đổi màu cầu vồng",
        "x": 0,
        "y": 145,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Xóa trắng bảng vẽ",
        "x": 155,
        "y": 145,
        "size": 70,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Khởi tạo mở rộng Bút vẽ (Pen), biến Đối xứng = 1 (Bật), Cầu vồng = 1 (Bật), Cỡ nét = 4 và bố trí 3 nút công cụ phía trên (Y = 145).",
      "Khi người dùng nhấn giữ chuột trong vùng bảng vẽ (Y < 110), lưu tọa độ (x, y) của chuột và vẽ dấu chấm/nét đồng thời tại 4 điểm đối xứng: (x, y), (-x, y), (x, -y) và (-x, -y).",
      "Bấm Nút Đối xứng để chuyển đổi giữa chế độ 1 nét thường và 4 nét đối xứng; bấm Nút Cầu vồng để bật/tắt tự động tăng màu bút mỗi bước vẽ.",
      "Bấm phím Lên/Xuống để chỉnh Cỡ nét (1–12); bấm Nút Xóa bảng để xóa toàn bộ tranh vẽ."
    ],
    "part2": [
      "Nâng cấp thành đối xứng 8 góc bằng cách bổ sung thêm 4 tọa độ hoán vị (y, x), (-y, x), (y, -x), (-y, -x).",
      "Thêm nút Vẽ mẫu tự động tạo một họa tiết đối xứng hoàn chỉnh chỉ với một lần bấm.",
      "Cho phép đổi phông nền sáng/tối (Bảng vẽ kẻ ô / Bầu trời sao đêm) để nét màu nổi bật hơn."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo mở rộng Pen, thanh công cụ 3 nút và biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Lập trình chính xác vẽ đối xứng 4 góc (±x, ±y) trong vùng Y < 110",
        "maxPoints": 2.5
      },
      {
        "criteria": "Nút bật/tắt Đối xứng, bật/tắt Cầu vồng, đổi Cỡ nét và Xóa bảng hoạt động chuẩn",
        "maxPoints": 2.0
      },
      {
        "criteria": "Dùng Khối của tôi (chạy không làm mới màn hình) giúp nét đối xứng mượt",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (8 góc, vẽ mẫu, đổi nền sáng/tối)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hiệu ứng nghệ thuật đẹp mắt, sáng tạo cao",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Áp dụng tọa độ đối xứng (x, y) -> (-x, y), (x, -y), (-x, -y) kết hợp nghệ thuật cực ấn tượng.",
      "Đổi nền tối Bầu trời sao đêm làm nét vẽ cầu vồng lung linh như ánh sáng.",
      "Tối ưu tốc độ vẽ mượt mà trên máy phòng Tin."
    ],
    "answerGuide": "Mở rộng Pen. Biến: Đối xứng, Cầu vồng, Cỡ nét, mx, my. Tạo khối Vẽ 4 điểm (chạy không làm mới màn hình) đi lần lượt tới (mx,my), (-mx,my), (mx,-my), (-mx,-my) rồi đặt bút – nhấc bút.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H14-1.svg",
      "end": "assets/minh-hoa/D1-H14-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H15",
    "title": "NGÀY HỘI GIAO THÔNG XANH",
    "topic": "An toàn & Kỹ năng sống",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Xe buýt điện thân thiện môi trường cần đưa đón học sinh qua 3 tuyến đường cắt ngang an toàn, tuân thủ đúng tín hiệu đèn và hoàn thành 4 chuyến xe trước khi hết giờ.",
    "sprites": [
      {
        "name": "Xe buýt điện",
        "assetKey": "bus",
        "role": "Di chuyển từ dưới lên tới trường",
        "x": 0,
        "y": -142,
        "size": 58,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao trường",
        "assetKey": "star",
        "role": "Cổng trường ở cạnh trên",
        "x": 0,
        "y": 148,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Chướng ngại 1",
        "assetKey": "obstacle",
        "role": "Làn đường 1 (Y = -55)",
        "x": -170,
        "y": -55,
        "size": 58,
        "needSprite3": true
      },
      {
        "name": "Chướng ngại 2",
        "assetKey": "obstacle",
        "role": "Làn đường 2 (Y = 10)",
        "x": 170,
        "y": 10,
        "size": 58,
        "needSprite3": true
      },
      {
        "name": "Chướng ngại 3",
        "assetKey": "obstacle",
        "role": "Làn đường 3 (Y = 75)",
        "x": -130,
        "y": 75,
        "size": 58,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Xuất phát chuyến xe",
        "x": 0,
        "y": -15,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Số chuyến = 0, Cấp độ = 1, Năng lượng = 3 và Thời gian = 60 giây.",
      "Điều khiển Xe buýt điện đi 4 hướng bằng phím mũi tên, kiểu xoay trái – phải phù hợp.",
      "Ba chướng ngại vật di chuyển ngang ngược chiều ở 3 làn đường với tốc độ tăng theo biến Cấp độ.",
      "Nếu va chạm thì trừ 1 Năng lượng và đưa Xe buýt về (0, -142); đến được Ngôi sao trường cộng 1 chuyến, tăng Cấp độ thêm 1, quay lại xuất phát và thắng khi hoàn thành đủ 4 chuyến."
    ],
    "part2": [
      "Thêm tín hiệu Đèn giao thông tự đổi Xanh (4s) – Đỏ (3s): khi đèn Đỏ, xe buýt dừng chờ an toàn sẽ không bị trừ điểm.",
      "Thêm vật phẩm Chiếc lá xanh xuất hiện ngẫu nhiên dọc đường để nhận điểm thưởng sống xanh.",
      "Thêm nút Chơi lại và tổng kết tỷ lệ an toàn."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, bố trí 6 nhân vật và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Xe buýt điện 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Ba làn chướng ngại vật chạy ổn định, tăng tốc theo Cấp độ, xử lý va chạm chuẩn",
        "maxPoints": 2.5
      },
      {
        "criteria": "Đếm đủ 4 chuyến để thắng hoặc dừng khi hết năng lượng/thời gian",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (đèn giao thông, lá xanh thưởng, chơi lại)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Giàu tính giáo dục giao thông xanh, bố cục rõ ràng",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ý tưởng xe buýt điện thân thiện môi trường gắn với an toàn giao thông rất hiện đại.",
      "Bổ sung đèn tín hiệu luân phiên Xanh – Đỏ nâng cao tính mô phỏng.",
      "Kích thước các làn đường rộng rãi, dễ điều khiển."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm (Số chuyến), Cấp độ, Năng lượng, Thời gian. Ba chướng ngại vật chạy ngang tại Y=-55, 10, 75 tốc độ (3 + Cấp độ). Xe buýt chạm chướng ngại -> -1 Năng lượng về (0,-142); chạm đích -> +1 chuyến, +1 Cấp độ, đủ 4 chuyến thắng.",
    "params": {
      "targetScore": 4,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H15-1.svg",
      "end": "assets/minh-hoa/D1-H15-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H16",
    "title": "CUA ĐỎ SĂN NGỌC BIỂN",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Dưới làn nước ven bờ có rất nhiều viên pha lê sáng do bản sao tạo ra, nhưng chú cua đỏ phải né tránh hai quả bóng sóng đang di chuyển chéo để thu thập đủ 20 viên ngọc trước khi thủy triều lên.",
    "sprites": [
      {
        "name": "Chú cua đỏ",
        "assetKey": "crab",
        "role": "Di chuyển 4 hướng nhặt pha lê",
        "x": -165,
        "y": -95,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Sinh 3 bản sao ngẫu nhiên trên bãi cát",
        "x": 100,
        "y": 40,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Bóng sóng 1",
        "assetKey": "ball",
        "role": "Di chuyển chéo khắp sân",
        "x": 0,
        "y": 80,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Bóng sóng 2",
        "assetKey": "ball",
        "role": "Di chuyển chéo ngược hướng",
        "x": 60,
        "y": -60,
        "size": 65,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào bãi biển",
        "x": 0,
        "y": -20,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3, Cấp độ = 1 và Thời gian = 55 giây.",
      "Sinh đồng thời 3 bản sao Viên pha lê tại các vị trí ngẫu nhiên; khi Chú cua đỏ chạm bản sao nào thì cộng 1 điểm, phát âm thanh, xóa bản sao đó và tạo bản sao mới.",
      "Hai Bóng sóng di chuyển chéo (45 độ và 135 độ) bật lại khi chạm cạnh với tốc độ tăng theo Cấp độ (tăng Cấp độ khi Điểm đạt 8 và 15).",
      "Chạm Bóng sóng trừ 1 Năng lượng và đưa Chú cua về (-165, -95); đạt 20 điểm thì thắng sớm, hoặc kết thúc khi hết giờ/hết năng lượng (xóa sạch bản sao) kèm nút Chơi lại."
    ],
    "part2": [
      "Thêm thời gian miễn chạm 1 giây (nhấp nháy) ngay sau khi Chú cua quay về góc xuất phát.",
      "Thêm Viên pha lê vàng hiếm (hiệu ứng màu khác) cộng 3 điểm.",
      "Lưu biến Kỷ lục điểm cao nhất."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quản lý 3 bản sao Viên pha lê đồng thời, dọn sạch bản sao khi kết thúc",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hai Bóng sóng di chuyển chéo tăng tốc theo Cấp độ, xử lý va chạm chuẩn",
        "maxPoints": 2.5
      },
      {
        "criteria": "Điều kiện thắng 20 điểm / hết giờ / hết năng lượng và nút Chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (miễn chạm 1s, pha lê hiếm, kỷ lục)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hoạt động mượt mà, không lỗi kẹt bản sao",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Cơ chế miễn chạm 1 giây sau khi quay về góc xuất phát rất tinh tế và công bằng.",
      "Hai bóng sóng chạy chéo lệch hướng tạo thử thách cao cho học sinh giỏi.",
      "Màu sắc bãi biển tươi sáng, dễ quan sát."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Sinh 3 bản sao Viên pha lê; mỗi bản sao bị chạm thì +1 Điểm, sinh 1 bản sao mới, xóa bản thân. Hai bóng sóng hướng 45 và 135 độ chạy tốc độ (3 + Cấp độ).",
    "params": {
      "targetScore": 20,
      "timeLimit": 55,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H16-1.svg",
      "end": "assets/minh-hoa/D1-H16-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H17",
    "title": "ĐẤU TRƯỜNG TÍNH NHẨM",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Mèo Scratch và Rô-bốt trợ lý cùng tổ chức cuộc thi tính nhẩm chạy đua với đồng hồ 60 giây. Trả lời đúng càng nhanh điểm càng cao và độ khó phép tính tự động nâng cấp theo chuỗi đúng!",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "MC ra đề và tính chuỗi thưởng",
        "x": -135,
        "y": -55,
        "size": 85,
        "needSprite3": false
      },
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Đồng hành hiển thị cấp độ",
        "x": 145,
        "y": -55,
        "size": 78,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào đấu trường 60 giây",
        "x": 0,
        "y": -10,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Chuỗi đúng = 0, Cấp độ = 1, Thời gian = 60 giây và Danh sách thống kê.",
      "Trong suốt 60 giây đếm ngược, chương trình liên tục sinh câu hỏi theo Cấp độ: Cấp 1 (cộng hai số 1–20), Cấp 2 (trừ không âm 10–50), Cấp 3 (nhân hai số 2–9).",
      "Trả lời đúng tăng Điểm thêm (Cấp độ), tăng Chuỗi đúng thêm 1 và ghi vào Danh sách; cứ 3 câu đúng liên tiếp tự nâng Cấp độ (tối đa 3); trả lời sai đặt Chuỗi đúng = 0 và hạ 1 cấp (tối thiểu 1).",
      "Khi Thời gian về 0, chuyển sang Sân khấu hội diễn thông báo tổng điểm, số câu đã giải trong Danh sách và hiện nút Chơi lại."
    ],
    "part2": [
      "Lưu thêm biến Chuỗi dài nhất và biến Kỷ lục điểm cao nhất.",
      "Thêm hiệu ứng Rô-bốt trợ lý reo vui mỗi khi người chơi đạt cấp độ 3.",
      "Cho phép nhập tên thí sinh để vinh danh trên bảng thành tích."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu và khởi tạo đầy đủ 5 biến/danh sách",
        "maxPoints": 1.5
      },
      {
        "criteria": "Cơ chế sinh phép tính thích ứng tự động theo Cấp độ 1–2–3",
        "maxPoints": 2.5
      },
      {
        "criteria": "Quản lý Chuỗi đúng, tự tăng/giảm Cấp độ và cộng điểm theo cấp chính xác",
        "maxPoints": 2.0
      },
      {
        "criteria": "Đồng hồ 60 giây và tổng kết đầy đủ kèm nút Chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (chuỗi dài nhất, kỷ lục, vinh danh)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tư duy thiết kế thích ứng thông minh, chạy ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Độ khó thích ứng theo chuỗi đúng/sai là tính năng giáo dục hiện đại, phân hóa học sinh rất tốt.",
      "Kết hợp đồng hồ 60 giây tạo không khí thi đấu sôi nổi nhưng lành mạnh.",
      "Thống kê đầy đủ số câu giải được qua Danh sách."
    ],
    "answerGuide": "Danh sách: Thống kê. Biến: Điểm, Chuỗi đúng, Cấp độ, Thời gian, a, b, Kết quả. Lặp đến khi Thời gian <= 0: sinh phép toán theo Cấp độ, hỏi, chấm đúng/sai, cập nhật Chuỗi đúng và Cấp độ.",
    "params": {
      "targetScore": 20,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 10,
      "quizMode": "adaptive"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H17-1.svg",
      "end": "assets/minh-hoa/D1-H17-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H18",
    "title": "THU HOẠCH ĐÈN SAO",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Lễ hội đèn hoa buổi tối có hàng loạt đèn lồng và ngôi sao thả nhẹ từ bầu trời xuống. Em hãy điều khiển chiếc giỏ đón đúng các bản sao Đèn lồng và Ngôi sao thưởng, tránh Đám mây xám để lập kỷ lục.",
    "sprites": [
      {
        "name": "Chiếc giỏ",
        "assetKey": "bowl",
        "role": "Di chuyển ngang phía dưới",
        "x": 0,
        "y": -135,
        "size": 90,
        "needSprite3": false
      },
      {
        "name": "Đèn lồng giấy",
        "assetKey": "lantern",
        "role": "Tạo bản sao rơi cộng 1 điểm",
        "x": -85,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Vật thưởng sáng cộng 3 điểm",
        "x": 0,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Đám mây xám",
        "assetKey": "cloud",
        "role": "Vật cản trừ 1 năng lượng",
        "x": 90,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khai mạc lễ hội",
        "x": 0,
        "y": -20,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3, Cấp độ = 1 và Thời gian = 55 giây.",
      "Điều khiển Chiếc giỏ sang trái/phải mượt mà bằng phím mũi tên (hoặc theo tọa độ X của chuột nếu muốn).",
      "Dùng Bản sao sinh liên tục Đèn lồng giấy rơi với màu sắc ngẫu nhiên (+1 điểm); kết hợp Ngôi sao (+3 điểm) và Đám mây xám (-1 Năng lượng).",
      "Cứ mỗi 10 điểm tăng Cấp độ và tăng tốc độ rơi; khi hết 55 giây hoặc Năng lượng = 0 thì xóa sạch bản sao, chuyển sang Sân khấu hội diễn công bố kết quả và nút Chơi lại."
    ],
    "part2": [
      "Thêm chế độ chọn điều khiển bằng Phím mũi tên hoặc Chuột ngay ở màn hình mở đầu.",
      "Thêm hiệu ứng Chiếc giỏ phát sáng nhẹ khi đón được Ngôi sao +3 điểm.",
      "Lưu Kỷ lục điểm cao nhất."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quản lý bản sao Đèn lồng nhiều màu sắc, xóa sạch bản sao đúng lúc",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kết hợp 3 loại vật rơi (+1, +3, -1 năng lượng) và nâng Cấp độ tự động",
        "maxPoints": 2.5
      },
      {
        "criteria": "Màn tổng kết đẹp mắt kèm nút Chơi lại hoạt động tốt",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (chọn chuột/phím, hiệu ứng, kỷ lục)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Màu sắc lễ hội đẹp, chạy mượt trên máy cũ",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Cho chọn 2 kiểu điều khiển Chuột hoặc Bàn phím rất thân thiện người dùng.",
      "Màu sắc đèn lồng đa dạng nhờ hiệu ứng màu của bản sao.",
      "Không để lại bản sao thừa khi bấm Chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Đèn lồng tạo bản sao có hiệu ứng màu ngẫu nhiên, rơi tốc độ (4 + Cấp độ). Ngôi sao +3đ, Đám mây -1 Năng lượng.",
    "params": {
      "targetScore": 24,
      "timeLimit": 55,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H18-1.svg",
      "end": "assets/minh-hoa/D1-H18-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H19",
    "title": "THỬ THÁCH PHẢN XẠ MÀU",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Đôi mắt tinh anh và đôi tay nhanh nhẹn sẽ giúp em vượt qua thử thách chọn đúng biểu tượng xuất hiện trên sân khấu theo yêu cầu thay đổi liên tục qua 3 cấp độ tốc độ.",
    "sprites": [
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Biểu tượng 1",
        "x": -120,
        "y": 35,
        "size": 78,
        "needSprite3": true
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Biểu tượng 2",
        "x": 0,
        "y": 35,
        "size": 78,
        "needSprite3": true
      },
      {
        "name": "Chiếc lá",
        "assetKey": "leaf",
        "role": "Biểu tượng 3",
        "x": 120,
        "y": 35,
        "size": 78,
        "needSprite3": true
      },
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Biểu tượng 4",
        "x": 0,
        "y": -55,
        "size": 78,
        "needSprite3": true
      },
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Người đọc yêu cầu mỗi lượt",
        "x": -175,
        "y": -110,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào thử thách",
        "x": 0,
        "y": -15,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 50 giây và Danh sách 4 biểu tượng.",
      "Mỗi lượt, chọn ngẫu nhiên 1 biểu tượng mục tiêu từ Danh sách, Rô-bốt trợ lý thông báo rõ và cả 4 biểu tượng nhảy tới 4 vị trí ngẫu nhiên mới không chồng lên nhau quá sát.",
      "Nháy trúng đúng biểu tượng mục tiêu cộng 1 điểm, phát âm thanh và sang lượt mới ngay; nháy nhầm biểu tượng khác trừ 1 Năng lượng.",
      "Đạt 10 và 18 điểm sẽ tăng Cấp độ (giảm thời gian chờ tự đổi lượt từ 3 giây xuống 2 giây rồi 1,5 giây); hết giờ hoặc Năng lượng = 0 thì ẩn 4 biểu tượng, công bố điểm và hiện nút Chơi lại."
    ],
    "part2": [
      "Thêm biến Điểm thưởng chuỗi: đúng 4 lần liền thưởng +2 điểm và hiệu ứng chúc mừng.",
      "Thêm thống kê số lượt đúng và số lượt nhầm khi kết thúc.",
      "Cho Rô-bốt đổi màu biểu cảm theo kết quả đúng/nhầm."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Danh sách 4 biểu tượng và khởi tạo biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Đồng bộ 4 biểu tượng xáo trộn vị trí mỗi lượt theo yêu cầu của Rô-bốt",
        "maxPoints": 2.0
      },
      {
        "criteria": "Kiểm tra chọn đúng (+1) / chọn nhầm (-1 năng lượng) và tăng Cấp độ tốc độ",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc sạch sẽ, tổng kết rõ ràng và có nút Chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cơ chế phối hợp nhiều nhân vật chặt chẽ, thẩm mỹ cao",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Phối hợp 4 nhân vật mục tiêu + 1 MC bằng hệ thống tin nhắn chuẩn mực.",
      "Cấp độ rút ngắn thời gian mỗi lượt tạo thử thách phản xạ thật sự.",
      "Thống kê tỷ lệ đúng giúp học sinh tự đánh giá tiến bộ."
    ],
    "answerGuide": "Danh sách: Biểu tượng (Viên pha lê, Ngôi sao, Chiếc lá, Bông hoa). Biến: Điểm, Năng lượng, Cấp độ, Thời gian, Cần chọn. Tin nhắn: Bắt đầu, Lượt mới, Kết thúc. Mỗi lượt chọn Cần chọn ngẫu nhiên, 4 nhân vật đổi tọa độ và kiểm tra khi được nháy.",
    "params": {
      "targetScore": 20,
      "timeLimit": 50,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H19-1.svg",
      "end": "assets/minh-hoa/D1-H19-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H20",
    "title": "CHUYẾN PHIÊU LƯU BỐN CẢNH",
    "topic": "Thể thao & Khám phá",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chú mèo Scratch bắt đầu hành trình kỳ thú đi qua 4 vùng đất (Sân trường, Công viên, Bờ biển, Vũ trụ) để thu thập đủ 4 ngôi sao tri thức. Mỗi vùng đất có nhịp chướng ngại vật tăng dần đầy hấp dẫn.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Nhà thám hiểm đi qua 4 vùng đất",
        "x": -190,
        "y": 0,
        "size": 62,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao tri thức",
        "assetKey": "star",
        "role": "Cổng chuyển cảnh bên phải",
        "x": 190,
        "y": 0,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Vật cản 1",
        "assetKey": "obstacle",
        "role": "Tuần tra cột X = -75",
        "x": -75,
        "y": 115,
        "size": 58,
        "needSprite3": true
      },
      {
        "name": "Vật cản 2",
        "assetKey": "ball",
        "role": "Tuần tra cột X = 0",
        "x": 0,
        "y": -115,
        "size": 58,
        "needSprite3": true
      },
      {
        "name": "Vật cản 3",
        "assetKey": "obstacle",
        "role": "Tuần tra cột X = 75",
        "x": 75,
        "y": 115,
        "size": 58,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi hành thám hiểm",
        "x": 0,
        "y": -20,
        "size": 90,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      },
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt Cảnh = 1, Điểm = 0, Năng lượng = 3, Thời gian = 60 giây và chuyển về phông nền Sân trường nắng sớm.",
      "Điều khiển Mèo Scratch đi 4 hướng bằng phím mũi tên, đổi trang phục bước đi tự nhiên.",
      "Ba vật cản chuyển động dọc lên xuống ở 3 cột (-75, 0, 75) với tốc độ tăng theo biến Cảnh; chạm vật cản trừ 1 Năng lượng và đưa Mèo về (-190, 0).",
      "Mỗi lần chạm Ngôi sao tri thức, cộng 2 điểm, phát âm thanh, tăng Cảnh thêm 1, đổi sang phông nền vùng đất tiếp theo và đưa Mèo về (-190, 0); vượt qua đủ 4 vùng đất sẽ thắng trọn vẹn!"
    ],
    "part2": [
      "Thêm vật phẩm Quyển sách thưởng xuất hiện ngẫu nhiên giữa cảnh giúp cộng thêm 1 điểm hoặc hồi 1 Năng lượng.",
      "Mèo Scratch nói tên từng vùng đất mới khi vừa bước sang cảnh tiếp theo.",
      "Thêm nút Chơi lại và kỷ lục thời gian hoàn thành hành trình 4 cảnh."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, 4 phông nền vùng đất và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Mèo Scratch 4 hướng mượt mà, đổi trang phục sinh động",
        "maxPoints": 1.5
      },
      {
        "criteria": "Ba vật cản chạy lệch pha tăng tốc theo biến Cảnh, xử lý va chạm chuẩn",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển liên tiếp qua 4 phông nền và thông báo chiến thắng khi hoàn thành",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo (vật phẩm thưởng, lời giới thiệu cảnh, kỷ lục)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cốt truyện liền mạch, giao diện đa dạng và ổn định",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Bốn phông nền liên kết thành câu chuyện phiêu lưu xuyên suốt rất cuốn hút.",
      "Lời thoại Mèo Scratch giới thiệu từng cảnh tạo nét kể chuyện sinh động.",
      "Kết thúc thắng/thua rõ ràng, chơi lại khôi phục chuẩn về Cảnh 1."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Cấp độ (Cảnh), Năng lượng, Thời gian. Ba vật cản chạy dọc tại X=-75, 0, 75 tốc độ (3 + Cấp độ). Mèo chạm đích -> +2 Điểm, +1 Cấp độ, đổi phông nền tiếp theo, về (-190,0); Cấp độ > 4 thì thắng.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H20-1.svg",
      "end": "assets/minh-hoa/D1-H20-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H21",
    "title": "ĐẠI DƯƠNG XANH SẠCH ĐẸP",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Chiến dịch làm sạch lòng biển Đà Nẵng bước vào chặng nâng cao: chú rùa biển điều khiển thùng thu gom đón các bản sao vỏ chai nhựa (+1 điểm), viên pha lê hiếm (+3 điểm) và tránh hòn đá (-1 năng lượng) qua 3 cấp độ tốc độ tăng dần.",
    "sprites": [
      {
        "name": "Thùng tái chế",
        "assetKey": "bin",
        "role": "Di chuyển ngang thu gom",
        "x": 0,
        "y": -135,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Vỏ chai nhựa",
        "assetKey": "trash",
        "role": "Tạo bản sao rơi +1 điểm",
        "x": -90,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Vật thưởng hiếm +3 điểm",
        "x": 0,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Hòn đá biển",
        "assetKey": "obstacle",
        "role": "Tránh va chạm -1 năng lượng",
        "x": 95,
        "y": 155,
        "size": 64,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi động chiến dịch",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      },
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Sử dụng kỹ thuật Bản sao (Clone) để sinh liên tục Vỏ chai nhựa rơi từ tọa độ X ngẫu nhiên (+1 điểm khi Thùng tái chế hứng trúng, xóa bản sao khi chạm Thùng tái chế hoặc đáy).",
      "Kết hợp đồng thời vật thưởng hiếm Viên pha lê (+3 điểm) và vật cản Hòn đá biển (-1 Năng lượng); tự động tăng Cấp độ tại mốc 10 và 20 điểm kèm tăng tốc độ rơi và đổi phông nền.",
      "Khi hết thời gian hoặc Năng lượng = 0, xóa toàn bộ bản sao đang chạy, chuyển sang Sân khấu tổng kết Điểm, Cấp độ và hiện lại nút Chơi lại."
    ],
    "part2": [
      "Thêm cơ chế Chuỗi hoàn hảo: hứng đúng liên tiếp 5 vật phẩm sẽ hồi thêm 1 Năng lượng (tối đa 3).",
      "Cho người chơi chọn chế độ điều khiển bằng Phím mũi tên hoặc Con trỏ chuột ở màn hình đầu.",
      "Lưu biến Kỷ lục điểm cao nhất giữa các lượt chơi và thêm phím P tạm dừng."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin nhắn và khởi tạo 4 biến trạng thái chuẩn xác",
        "maxPoints": 1.5
      },
      {
        "criteria": "Dùng Bản sao (Clone) sinh Vỏ chai nhựa đúng chuẩn, xóa bản sao sạch không rò rỉ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Phối hợp đủ 3 loại vật rơi (Vỏ chai nhựa +1, Viên pha lê +3, Hòn đá biển -1 NL) và tăng Cấp độ tự động",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc sạch sẽ trên sân khấu tổng kết, nút Chơi lại chạy chuẩn nhiều lượt",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc khối lệnh khoa học, hiệu năng mượt trên máy phòng Tin",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Vỏ chai nhựa tạo bản sao rơi tốc độ (4 + Cấp độ), chạm Thùng tái chế +1 Điểm rồi xóa bản sao; Viên pha lê +3 Điểm; Hòn đá biển -1 Năng lượng. Khi Kết thúc xóa mọi bản sao.",
    "params": {
      "targetScore": 25,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H21-1.svg",
      "end": "assets/minh-hoa/D1-H21-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H22",
    "title": "BẢO VỆ RỪNG SƠN TRÀ",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Đội kiểm lâm nhí điều khiển chú mèo Scratch đi khắp bán đảo Sơn Trà thu thập nhiều bản sao mầm lá xanh đồng thời, trong khi hai quả bóng gió di chuyển chéo tăng tốc theo từng cấp độ.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Kiểm lâm nhí đi 4 hướng",
        "x": -165,
        "y": -95,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Chiếc lá xanh",
        "assetKey": "leaf",
        "role": "Tạo 3 bản sao khắp rừng",
        "x": 100,
        "y": 45,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Gió lốc 1",
        "assetKey": "cloud",
        "role": "Bay chéo cản đường",
        "x": 0,
        "y": 75,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Gió lốc 2",
        "assetKey": "obstacle",
        "role": "Di chuyển chéo ngược chiều",
        "x": 70,
        "y": -60,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào rừng bảo tồn",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      },
      {
        "name": "Đồng cỏ xanh mát",
        "assetKey": "meadow"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Dùng kỹ thuật Bản sao (Clone) để luôn duy trì đồng thời 3 bản sao Chiếc lá xanh ở vị trí ngẫu nhiên; khi Mèo Scratch chạm bản sao nào thì cộng 1 điểm, phát âm thanh, xóa bản sao đó và tạo bản sao mới.",
      "Hai chướng ngại vật Gió lốc 1 và Gió lốc 2 di chuyển chéo ngược hướng (bật cạnh) với tốc độ tăng theo biến Cấp độ (tăng Cấp độ khi Điểm đạt 8 và 15 kèm đổi phông nền).",
      "Chạm Gió lốc 1 hoặc Gió lốc 2 trừ 1 Năng lượng và đưa Mèo Scratch về góc xuất phát; đạt 22 điểm thắng sớm, hoặc kết thúc khi hết giờ/năng lượng (xóa sạch bản sao) kèm nút Chơi lại."
    ],
    "part2": [
      "Thêm 1 giây miễn chạm (hiệu ứng nhấp nháy) sau khi Mèo Scratch quay về góc xuất phát.",
      "Thêm vật phẩm thưởng hiếm đổi màu cộng 3 điểm hoặc hồi 1 Năng lượng.",
      "Lưu biến Kỷ lục điểm cao nhất và xếp hạng huy chương."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin điều phối và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quản lý đồng thời 3 bản sao Chiếc lá xanh, xóa sạch bản sao khi kết thúc",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hai vật cản Gió lốc 1, Gió lốc 2 di chuyển chéo tăng tốc theo Cấp độ và xử lý va chạm chuẩn",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển phông nền theo cấp độ, điều kiện thắng/thua và nút Chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tư duy điều khiển đa đối tượng tốt, chạy mượt không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Sinh 3 bản sao Chiếc lá xanh; mỗi bản sao bị chạm thì +1 Điểm, tạo 1 bản sao mới rồi xóa bản thân. Gió lốc 1 và Gió lốc 2 chạy chéo 45/135 độ tốc độ (3 + Cấp độ).",
    "params": {
      "targetScore": 22,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H22-1.svg",
      "end": "assets/minh-hoa/D1-H22-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H23",
    "title": "HÀNH TRÌNH QUA BỐN CẦU",
    "topic": "Thể thao & Khám phá",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chiếc thuyền sông Hàn thực hiện chuyến hải trình vượt qua 3 làn đá ngầm có tốc độ tăng dần để chinh phục 4 chặng cảnh đẹp của Đà Nẵng (Sông Hàn, Mỹ Khê, Sơn Trà, Đêm sao).",
    "sprites": [
      {
        "name": "Thuyền sông Hàn",
        "assetKey": "boat",
        "role": "Lái 4 hướng qua 4 chặng",
        "x": -190,
        "y": 0,
        "size": 64,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Cổng chuyển chặng bên phải",
        "x": 190,
        "y": 0,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Đá ngầm 1",
        "assetKey": "obstacle",
        "role": "Tuần tra cột trái",
        "x": -75,
        "y": 115,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Đá ngầm 2",
        "assetKey": "ball",
        "role": "Tuần tra cột giữa",
        "x": 0,
        "y": -115,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Đá ngầm 3",
        "assetKey": "obstacle",
        "role": "Tuần tra cột phải",
        "x": 75,
        "y": 115,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Nhổ neo xuất phát",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      },
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt 4 biến: Điểm = 0, Cấp độ = 1, Năng lượng = 3, Thời gian = 60 giây và chuyển về phông nền chặng 1.",
      "Điều khiển Thuyền sông Hàn di chuyển 4 hướng mượt mà bằng phím mũi tên, xoay hướng hợp lý.",
      "Ba chướng ngại vật tuần tra đồng thời trên 3 làn lệch pha nhau với tốc độ tỷ lệ thuận theo biến Cấp độ; chạm bất kỳ vật cản nào sẽ trừ 1 Năng lượng và quay lại vạch xuất phát.",
      "Chạm tới Cúp vàng cộng 2 điểm, tăng Cấp độ thêm 1, chuyển sang phông nền vùng kế tiếp và đưa Thuyền sông Hàn về vạch xuất phát; vượt qua đủ 4 chặng sẽ chiến thắng trọn vẹn."
    ],
    "part2": [
      "Thêm vật phẩm thưởng xuất hiện ngẫu nhiên giữa làn đường giúp cộng thêm 5 giây thời gian.",
      "Hiển thị tên chặng mới trong 1,5 giây mỗi lần chuyển cảnh.",
      "Lưu biến Kỷ lục thời gian hoàn thành nhanh nhất và hiện nút Chơi lại."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, 4 phông nền chặng và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Thuyền sông Hàn 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Ba làn vật cản chạy lệch pha tăng tốc theo Cấp độ, xử lý va chạm chính xác",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển liên tiếp qua 4 phông nền, thắng/thua rõ ràng và nút Chơi lại",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cốt truyện đa chặng liền mạch, cân bằng độ khó xuất sắc",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Cấp độ, Năng lượng, Thời gian. Ba vật cản chạy 3 làn tốc độ (3 + Cấp độ). Thuyền sông Hàn chạm cản -> -1 Năng lượng về xuất phát; chạm Cúp vàng -> +2 Điểm, +1 Cấp độ, đổi phông nền tiếp theo; đủ 4 chặng thắng.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H23-1.svg",
      "end": "assets/minh-hoa/D1-H23-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H24",
    "title": "KHO BÁU SÁCH ĐA CẤP",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Trong thư viện điện tử nhiều tầng, rô-bốt trợ lý dùng kỹ thuật bản sao để thu gom nhiều quyển sách quý đồng thời, tránh hai quả bóng lăn chéo tốc độ tăng theo cấp độ.",
    "sprites": [
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Thu gom sách 4 hướng",
        "x": -165,
        "y": -95,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Sinh 3 bản sao khắp phòng",
        "x": 105,
        "y": 45,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Quả bóng 1",
        "assetKey": "ball",
        "role": "Lăn chéo cản đường",
        "x": 0,
        "y": 80,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Quả bóng 2",
        "assetKey": "obstacle",
        "role": "Lăn chéo ngược hướng",
        "x": 65,
        "y": -60,
        "size": 60,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào kho sách",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      },
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Dùng kỹ thuật Bản sao (Clone) để luôn duy trì đồng thời 3 bản sao Quyển sách ở vị trí ngẫu nhiên; khi Rô-bốt trợ lý chạm bản sao nào thì cộng 1 điểm, phát âm thanh, xóa bản sao đó và tạo bản sao mới.",
      "Hai chướng ngại vật Quả bóng 1 và Quả bóng 2 di chuyển chéo ngược hướng (bật cạnh) với tốc độ tăng theo biến Cấp độ (tăng Cấp độ khi Điểm đạt 8 và 15 kèm đổi phông nền).",
      "Chạm Quả bóng 1 hoặc Quả bóng 2 trừ 1 Năng lượng và đưa Rô-bốt trợ lý về góc xuất phát; đạt 22 điểm thắng sớm, hoặc kết thúc khi hết giờ/năng lượng (xóa sạch bản sao) kèm nút Chơi lại."
    ],
    "part2": [
      "Thêm 1 giây miễn chạm (hiệu ứng nhấp nháy) sau khi Rô-bốt trợ lý quay về góc xuất phát.",
      "Thêm vật phẩm thưởng hiếm đổi màu cộng 3 điểm hoặc hồi 1 Năng lượng.",
      "Lưu biến Kỷ lục điểm cao nhất và xếp hạng huy chương."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin điều phối và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quản lý đồng thời 3 bản sao Quyển sách, xóa sạch bản sao khi kết thúc",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hai vật cản Quả bóng 1, Quả bóng 2 di chuyển chéo tăng tốc theo Cấp độ và xử lý va chạm chuẩn",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển phông nền theo cấp độ, điều kiện thắng/thua và nút Chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tư duy điều khiển đa đối tượng tốt, chạy mượt không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Sinh 3 bản sao Quyển sách; mỗi bản sao bị chạm thì +1 Điểm, tạo 1 bản sao mới rồi xóa bản thân. Quả bóng 1 và Quả bóng 2 chạy chéo 45/135 độ tốc độ (3 + Cấp độ).",
    "params": {
      "targetScore": 22,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H24-1.svg",
      "end": "assets/minh-hoa/D1-H24-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H25",
    "title": "XƯỞNG VẼ ĐA GIÁC XOẮN",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Em hãy lập trình xưởng vẽ toán học nâng cao bằng mở rộng Bút vẽ (Pen): cho phép vẽ tự do trong vùng quy định, bấm phím 1–4 đổi màu, bấm nút tự vẽ hoa vuông xoay 12 cánh, hoa lục giác xoay 18 cánh và dùng khối lệnh riêng điều chỉnh cỡ nét.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Bút vẽ hình học tự động",
        "x": 0,
        "y": 0,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Đa giác",
        "assetKey": "button",
        "role": "Vẽ hoa vuông xoay 12 cánh",
        "x": -155,
        "y": 145,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Nút Hoa văn",
        "assetKey": "button",
        "role": "Vẽ hoa lục giác xoay 18 cánh",
        "x": 0,
        "y": 145,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Xóa toàn bộ bảng vẽ",
        "x": 155,
        "y": 145,
        "size": 68,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Khởi tạo mở rộng Bút vẽ (Pen), biến Cỡ nét = 4 và bố trí gọn 3 nút chức năng (Đa giác, Hoa văn, Xóa bảng) ở hàng trên cùng (Y = 145).",
      "Bút chì màu hỗ trợ vẽ tự do mượt mà khi giữ chuột trong vùng bảng vẽ (Y < 110); phím 1–4 đổi 4 màu bút; phím H và T vẽ hình vuông/tam giác đều.",
      "Bấm nút Đa giác phát tin nhắn vẽ họa tiết 12 hình vuông xoay 30 độ đổi màu; bấm nút Hoa văn vẽ họa tiết 18 lục giác xoay 20 độ bằng vòng lặp lồng nhau.",
      "Bấm nút Xóa bảng xóa sạch toàn bộ nét vẽ và đưa bút về tâm bảng vẽ."
    ],
    "part2": [
      "Tích hợp chế độ vẽ đối xứng 4 góc quanh tâm (±x, ±y) hoặc hỏi người dùng nhập số cạnh N (3–12) để tính góc xoay 360/N.",
      "Dùng Khối của tôi (My Blocks) và thanh trượt chỉnh biến Cỡ nét từ 1 đến 12.",
      "Cho phép đổi nền sáng/tối để họa tiết nổi bật hơn."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo mở rộng Pen, biến Cỡ nét và bố trí 3 nút công cụ gọn đẹp",
        "maxPoints": 1.5
      },
      {
        "criteria": "Vẽ tự do giới hạn vùng Y < 110 + phím 1–4 đổi màu + phím H/T vẽ hình cơ bản",
        "maxPoints": 2.0
      },
      {
        "criteria": "Vẽ chính xác họa tiết Đa giác và Hoa văn bằng vòng lặp lồng nhau & đổi màu",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chức năng Xóa bảng hoạt động dứt khoát, không để vệt thừa",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao (My Blocks, đối xứng/đa giác N cạnh)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tính thẩm mỹ và tư duy hình học cao",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Mở rộng Pen. Tin nhắn: Hoa vuông, Hoa tròn, Xóa bảng. Biến: Cỡ nét. Bút chì màu vẽ tự do khi chuột nhấn & Y < 110; phím 1–4 đổi màu; phím H/T vẽ hình cơ bản; nút bấm vẽ họa tiết xoay nhiều cánh.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H25-1.svg",
      "end": "assets/minh-hoa/D1-H25-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H26",
    "title": "ĐẤU TRÍ KHOA HỌC SỐ",
    "topic": "Khoa học & Vũ trụ",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Mèo Scratch tổ chức cuộc thi Khoa học tự nhiên nâng cao dùng Danh sách câu hỏi – đáp án, ghi nhận nhật ký từng câu, tính điểm kèm giới hạn 3 Năng lượng và vinh danh thí sinh xuất sắc trên sân khấu.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Chủ khảo khoa học",
        "x": -140,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Cúp vinh danh",
        "x": 145,
        "y": 45,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào vòng chung kết",
        "x": 0,
        "y": -10,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3, Chỉ số = 1 và tổ chức dữ liệu câu hỏi – đáp án khoa học.",
      "Mèo Scratch điều phối vòng thi gồm 6 câu hỏi, kết hợp điều kiện lồng nhau để chấm đúng/sai, cộng điểm và trừ Năng lượng khi trả lời nhầm.",
      "Khi trả lời sai, giải thích hoặc nhắc đáp án đúng ngắn gọn; tự động chuyển cảnh khi hoàn thành hoặc khi Năng lượng về 0.",
      "Trên Sân khấu hội diễn cuối bài, công bố tổng điểm, xếp loại thành tích và hiện nút Chơi lại khôi phục đầy đủ dữ liệu ban đầu."
    ],
    "part2": [
      "Dùng thêm Danh sách Nhật ký lưu lại trạng thái Đúng/Sai của từng câu để hiển thị cuối bài.",
      "Thêm quyền Trợ giúp gợi ý (dùng tối đa 2 lần) và nhập tên học sinh nhận giấy khen.",
      "Thêm đồng hồ giới hạn thời gian cho từng câu hỏi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, tổ chức dữ liệu câu hỏi và khởi tạo đầy đủ biến/danh sách",
        "maxPoints": 1.5
      },
      {
        "criteria": "Chạy chính xác vòng thi 6 câu với kiểm tra điều kiện lồng nhau",
        "maxPoints": 2.5
      },
      {
        "criteria": "Quản lý Điểm, Năng lượng, phản hồi chi tiết khi đúng/sai",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển cảnh tổng kết và chơi lại nạp đủ dữ liệu gốc",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc dữ liệu sạch sẽ, chuẩn kiến thức tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Chỉ số (+ Danh sách Câu hỏi/Đáp án). Mèo Scratch lặp 6 lần hỏi, so sánh đáp án, cộng điểm hoặc trừ Năng lượng rồi chuyển Sân khấu hội diễn tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "science"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H26-1.svg",
      "end": "assets/minh-hoa/D1-H26-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H27",
    "title": "MƯA QUẢ NGỌT ĐA TẦNG",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Vườn trái cây trường em vào ngày hội thu hoạch lớn: chiếc giỏ cần hứng các bản sao Quả táo (+1 điểm), Bông hoa thưởng (+3 điểm) và tránh Lá khô (-1 năng lượng) qua 3 cấp độ tăng tốc và đổi cảnh.",
    "sprites": [
      {
        "name": "Chiếc giỏ",
        "assetKey": "bowl",
        "role": "Hứng quả ở cạnh dưới",
        "x": 0,
        "y": -135,
        "size": 88,
        "needSprite3": false
      },
      {
        "name": "Quả táo",
        "assetKey": "apple",
        "role": "Bản sao rơi +1 điểm",
        "x": -90,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Vật thưởng hiếm +3 điểm",
        "x": 0,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Lá khô",
        "assetKey": "leaf",
        "role": "Vật tránh -1 năng lượng",
        "x": 95,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khai hội thu hoạch",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      },
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Sử dụng kỹ thuật Bản sao (Clone) để sinh liên tục Quả táo rơi từ tọa độ X ngẫu nhiên (+1 điểm khi Chiếc giỏ hứng trúng, xóa bản sao khi chạm Chiếc giỏ hoặc đáy).",
      "Kết hợp đồng thời vật thưởng hiếm Bông hoa (+3 điểm) và vật cản Lá khô (-1 Năng lượng); tự động tăng Cấp độ tại mốc 10 và 20 điểm kèm tăng tốc độ rơi và đổi phông nền.",
      "Khi hết thời gian hoặc Năng lượng = 0, xóa toàn bộ bản sao đang chạy, chuyển sang Sân khấu tổng kết Điểm, Cấp độ và hiện lại nút Chơi lại."
    ],
    "part2": [
      "Thêm cơ chế Chuỗi hoàn hảo: hứng đúng liên tiếp 5 vật phẩm sẽ hồi thêm 1 Năng lượng (tối đa 3).",
      "Cho người chơi chọn chế độ điều khiển bằng Phím mũi tên hoặc Con trỏ chuột ở màn hình đầu.",
      "Lưu biến Kỷ lục điểm cao nhất giữa các lượt chơi và thêm phím P tạm dừng."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin nhắn và khởi tạo 4 biến trạng thái chuẩn xác",
        "maxPoints": 1.5
      },
      {
        "criteria": "Dùng Bản sao (Clone) sinh Quả táo đúng chuẩn, xóa bản sao sạch không rò rỉ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Phối hợp đủ 3 loại vật rơi (Quả táo +1, Bông hoa +3, Lá khô -1 NL) và tăng Cấp độ tự động",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc sạch sẽ trên sân khấu tổng kết, nút Chơi lại chạy chuẩn nhiều lượt",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc khối lệnh khoa học, hiệu năng mượt trên máy phòng Tin",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Quả táo tạo bản sao rơi tốc độ (4 + Cấp độ), chạm Chiếc giỏ +1 Điểm rồi xóa bản sao; Bông hoa +3 Điểm; Lá khô -1 Năng lượng. Khi Kết thúc xóa mọi bản sao.",
    "params": {
      "targetScore": 25,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H27-1.svg",
      "end": "assets/minh-hoa/D1-H27-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H28",
    "title": "PHẢN XẠ BIỂU TƯỢNG BIỂN",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trên sân khấu lễ hội biển Đà Nẵng, các bản sao Ngôi sao biển (+1 điểm), Viên pha lê (+3 điểm) và Hòn đá (-1 năng lượng) xuất hiện nhanh dần theo cấp độ. Em hãy lập trình thử thách phản xạ nhiều tầng này nhé.",
    "sprites": [
      {
        "name": "Ngôi sao biển",
        "assetKey": "star",
        "role": "Mục tiêu chính +1 điểm",
        "x": -90,
        "y": 40,
        "size": 80,
        "needSprite3": true
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Mục tiêu thưởng +3 điểm",
        "x": 90,
        "y": 40,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Hòn đá biển",
        "assetKey": "obstacle",
        "role": "Nháy nhầm -1 năng lượng",
        "x": 0,
        "y": -40,
        "size": 72,
        "needSprite3": true
      },
      {
        "name": "Chú cua đỏ",
        "assetKey": "crab",
        "role": "MC tổng kết điểm",
        "x": -175,
        "y": -110,
        "size": 64,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào lễ hội biển",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1 và Thời gian = 50 giây.",
      "Phối hợp 3 đối tượng: Ngôi sao biển (+1 điểm), Viên pha lê (+3 điểm thưởng) và Hòn đá biển (-1 Năng lượng) cùng tự động đổi vị trí ngẫu nhiên trên sân khấu.",
      "Khi đạt mốc 10 và 18 điểm tự động tăng Cấp độ, rút ngắn thời gian chuyển vị trí để tăng tốc độ thử thách phản xạ.",
      "Khi Thời gian = 0 hoặc Năng lượng = 0 thì phát tin Kết thúc, ẩn các đối tượng, MC công bố kết quả và hiện nút Chơi lại."
    ],
    "part2": [
      "Thêm biến Chuỗi đúng: nháy đúng 5 lần liên tiếp thưởng thêm 2 điểm.",
      "Thu nhỏ nhẹ kích thước mục tiêu ở Cấp độ 3 và đổi hiệu ứng màu rực rỡ.",
      "Thống kê thêm tỷ lệ nháy chính xác ở cuối lượt."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều phối đồng thời 3 nhân vật (Ngôi sao biển, Viên pha lê, Hòn đá biển) nhảy vị trí mượt",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý đúng điểm thưởng (+1/+3), trừ năng lượng (-1) và tăng Cấp độ",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc gọn gàng, công bố tổng điểm và hỗ trợ chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Nhịp độ tăng tiến tốt, phản hồi nhạy",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Ngôi sao biển được bấm +1đ, Viên pha lê +3đ, Hòn đá biển -1 Năng lượng; tự tăng Cấp độ theo mốc điểm.",
    "params": {
      "targetScore": 24,
      "timeLimit": 50,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H28-1.svg",
      "end": "assets/minh-hoa/D1-H28-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H29",
    "title": "PHI HÀNH GIA VƯỢT BÃO",
    "topic": "Khoa học & Vũ trụ",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chiếc tên lửa nhỏ phải băng qua 3 vành đai thiên thạch tốc độ tăng dần để mang viên pha lê về 4 trạm không gian liên tiếp. Em hãy lập trình hệ thống nhiều cấp độ, năng lượng và đồng hồ đếm ngược nhé.",
    "sprites": [
      {
        "name": "Tên lửa nhỏ",
        "assetKey": "rocket",
        "role": "Phi thuyền điều khiển 4 hướng",
        "x": -190,
        "y": 0,
        "size": 62,
        "needSprite3": false
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Trạm năng lượng bên phải",
        "x": 190,
        "y": 0,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Thiên thạch 1",
        "assetKey": "obstacle",
        "role": "Tuần tra cột X = -75",
        "x": -75,
        "y": 115,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Thiên thạch 2",
        "assetKey": "obstacle",
        "role": "Tuần tra cột X = 0",
        "x": 0,
        "y": -115,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Thiên thạch 3",
        "assetKey": "obstacle",
        "role": "Tuần tra cột X = 75",
        "x": 75,
        "y": 115,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Phóng tàu ngay",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      },
      {
        "name": "Bầu trời xanh",
        "assetKey": "bluesky"
      },
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt 4 biến: Điểm = 0, Cấp độ = 1, Năng lượng = 3, Thời gian = 60 giây và chuyển về phông nền chặng 1.",
      "Điều khiển Tên lửa nhỏ di chuyển 4 hướng mượt mà bằng phím mũi tên, xoay hướng hợp lý.",
      "Ba chướng ngại vật tuần tra đồng thời trên 3 làn lệch pha nhau với tốc độ tỷ lệ thuận theo biến Cấp độ; chạm bất kỳ vật cản nào sẽ trừ 1 Năng lượng và quay lại vạch xuất phát.",
      "Chạm tới Viên pha lê cộng 2 điểm, tăng Cấp độ thêm 1, chuyển sang phông nền vùng kế tiếp và đưa Tên lửa nhỏ về vạch xuất phát; vượt qua đủ 4 chặng sẽ chiến thắng trọn vẹn."
    ],
    "part2": [
      "Thêm vật phẩm thưởng xuất hiện ngẫu nhiên giữa làn đường giúp cộng thêm 5 giây thời gian.",
      "Hiển thị tên chặng mới trong 1,5 giây mỗi lần chuyển cảnh.",
      "Lưu biến Kỷ lục thời gian hoàn thành nhanh nhất và hiện nút Chơi lại."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, 4 phông nền chặng và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Tên lửa nhỏ 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Ba làn vật cản chạy lệch pha tăng tốc theo Cấp độ, xử lý va chạm chính xác",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển liên tiếp qua 4 phông nền, thắng/thua rõ ràng và nút Chơi lại",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cốt truyện đa chặng liền mạch, cân bằng độ khó xuất sắc",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Cấp độ, Năng lượng, Thời gian. Ba vật cản chạy 3 làn tốc độ (3 + Cấp độ). Tên lửa nhỏ chạm cản -> -1 Năng lượng về xuất phát; chạm Viên pha lê -> +2 Điểm, +1 Cấp độ, đổi phông nền tiếp theo; đủ 4 chặng thắng.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H29-1.svg",
      "end": "assets/minh-hoa/D1-H29-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H30",
    "title": "NHÀ THÁM HIỂM ĐỊA LÝ",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Em hãy xây dựng phần mềm đố vui Địa lý Việt Nam nâng cao gồm danh sách câu hỏi – đáp án, kiểm soát 3 Năng lượng, tự động chuyển cảnh qua các vùng miền và trao cúp cho thí sinh xuất sắc.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Hướng dẫn viên địa lý",
        "x": -140,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Cúp nhà thám hiểm",
        "x": 145,
        "y": 45,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi hành ngay",
        "x": 0,
        "y": -10,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3, Chỉ số = 1 và tổ chức dữ liệu câu hỏi – đáp án khoa học.",
      "Mèo Scratch điều phối vòng thi gồm 6 câu hỏi, kết hợp điều kiện lồng nhau để chấm đúng/sai, cộng điểm và trừ Năng lượng khi trả lời nhầm.",
      "Khi trả lời sai, giải thích hoặc nhắc đáp án đúng ngắn gọn; tự động chuyển cảnh khi hoàn thành hoặc khi Năng lượng về 0.",
      "Trên Sân khấu hội diễn cuối bài, công bố tổng điểm, xếp loại thành tích và hiện nút Chơi lại khôi phục đầy đủ dữ liệu ban đầu."
    ],
    "part2": [
      "Dùng thêm Danh sách Nhật ký lưu lại trạng thái Đúng/Sai của từng câu để hiển thị cuối bài.",
      "Thêm quyền Trợ giúp gợi ý (dùng tối đa 2 lần) và nhập tên học sinh nhận giấy khen.",
      "Thêm đồng hồ giới hạn thời gian cho từng câu hỏi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, tổ chức dữ liệu câu hỏi và khởi tạo đầy đủ biến/danh sách",
        "maxPoints": 1.5
      },
      {
        "criteria": "Chạy chính xác vòng thi 6 câu với kiểm tra điều kiện lồng nhau",
        "maxPoints": 2.5
      },
      {
        "criteria": "Quản lý Điểm, Năng lượng, phản hồi chi tiết khi đúng/sai",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển cảnh tổng kết và chơi lại nạp đủ dữ liệu gốc",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc dữ liệu sạch sẽ, chuẩn kiến thức tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Chỉ số (+ Danh sách Câu hỏi/Đáp án). Mèo Scratch lặp 6 lần hỏi, so sánh đáp án, cộng điểm hoặc trừ Năng lượng rồi chuyển Sân khấu hội diễn tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "geography"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H30-1.svg",
      "end": "assets/minh-hoa/D1-H30-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H31",
    "title": "CÁNH DIỀU CHINH PHỤC TRỜI",
    "topic": "Thể thao & Khám phá",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Trên bầu trời rộng lớn, cánh diều gió bay thu thập đồng thời 3 bản sao ngôi sao năng lượng trong khi né hai đám mây gió chuyển động chéo tăng dần tốc độ theo cấp độ.",
    "sprites": [
      {
        "name": "Cánh diều gió",
        "assetKey": "kite",
        "role": "Bay 4 hướng thu sao",
        "x": -165,
        "y": -95,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Sinh 3 bản sao khắp trời",
        "x": 100,
        "y": 50,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Đám mây 1",
        "assetKey": "cloud",
        "role": "Trôi chéo cản đường",
        "x": 0,
        "y": 80,
        "size": 70,
        "needSprite3": true
      },
      {
        "name": "Đám mây 2",
        "assetKey": "ball",
        "role": "Trôi chéo ngược hướng",
        "x": 65,
        "y": -60,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Cất cánh ngay",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời xanh",
        "assetKey": "bluesky"
      },
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Dùng kỹ thuật Bản sao (Clone) để luôn duy trì đồng thời 3 bản sao Ngôi sao ở vị trí ngẫu nhiên; khi Cánh diều gió chạm bản sao nào thì cộng 1 điểm, phát âm thanh, xóa bản sao đó và tạo bản sao mới.",
      "Hai chướng ngại vật Đám mây 1 và Đám mây 2 di chuyển chéo ngược hướng (bật cạnh) với tốc độ tăng theo biến Cấp độ (tăng Cấp độ khi Điểm đạt 8 và 15 kèm đổi phông nền).",
      "Chạm Đám mây 1 hoặc Đám mây 2 trừ 1 Năng lượng và đưa Cánh diều gió về góc xuất phát; đạt 22 điểm thắng sớm, hoặc kết thúc khi hết giờ/năng lượng (xóa sạch bản sao) kèm nút Chơi lại."
    ],
    "part2": [
      "Thêm 1 giây miễn chạm (hiệu ứng nhấp nháy) sau khi Cánh diều gió quay về góc xuất phát.",
      "Thêm vật phẩm thưởng hiếm đổi màu cộng 3 điểm hoặc hồi 1 Năng lượng.",
      "Lưu biến Kỷ lục điểm cao nhất và xếp hạng huy chương."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin điều phối và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quản lý đồng thời 3 bản sao Ngôi sao, xóa sạch bản sao khi kết thúc",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hai vật cản Đám mây 1, Đám mây 2 di chuyển chéo tăng tốc theo Cấp độ và xử lý va chạm chuẩn",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển phông nền theo cấp độ, điều kiện thắng/thua và nút Chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tư duy điều khiển đa đối tượng tốt, chạy mượt không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Sinh 3 bản sao Ngôi sao; mỗi bản sao bị chạm thì +1 Điểm, tạo 1 bản sao mới rồi xóa bản thân. Đám mây 1 và Đám mây 2 chạy chéo 45/135 độ tốc độ (3 + Cấp độ).",
    "params": {
      "targetScore": 22,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H31-1.svg",
      "end": "assets/minh-hoa/D1-H31-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H32",
    "title": "RÙA XANH VƯỢT DÒNG CHẢY",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chú rùa biển xanh cần vượt qua 3 dòng đá ngầm di chuyển ngang ngược chiều để đưa ngọc quý về bãi cát an toàn qua 4 cấp độ tốc độ tăng dần.",
    "sprites": [
      {
        "name": "Rùa biển xanh",
        "assetKey": "turtle",
        "role": "Bơi 4 hướng từ dưới lên",
        "x": 0,
        "y": -142,
        "size": 62,
        "needSprite3": false
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Bến đỗ an toàn phía trên",
        "x": 0,
        "y": 148,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Đá ngầm 1",
        "assetKey": "obstacle",
        "role": "Làn 1 (Y = -55)",
        "x": -165,
        "y": -55,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Đá ngầm 2",
        "assetKey": "obstacle",
        "role": "Làn 2 (Y = 10)",
        "x": 165,
        "y": 10,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Đá ngầm 3",
        "assetKey": "obstacle",
        "role": "Làn 3 (Y = 75)",
        "x": -125,
        "y": 75,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu hành trình",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      },
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt 4 biến: Điểm = 0, Cấp độ = 1, Năng lượng = 3, Thời gian = 60 giây và chuyển về phông nền chặng 1.",
      "Điều khiển Rùa biển xanh di chuyển 4 hướng mượt mà bằng phím mũi tên, xoay hướng hợp lý.",
      "Ba chướng ngại vật tuần tra đồng thời trên 3 làn lệch pha nhau với tốc độ tỷ lệ thuận theo biến Cấp độ; chạm bất kỳ vật cản nào sẽ trừ 1 Năng lượng và quay lại vạch xuất phát.",
      "Chạm tới Viên pha lê cộng 2 điểm, tăng Cấp độ thêm 1, chuyển sang phông nền vùng kế tiếp và đưa Rùa biển xanh về vạch xuất phát; vượt qua đủ 4 chặng sẽ chiến thắng trọn vẹn."
    ],
    "part2": [
      "Thêm vật phẩm thưởng xuất hiện ngẫu nhiên giữa làn đường giúp cộng thêm 5 giây thời gian.",
      "Hiển thị tên chặng mới trong 1,5 giây mỗi lần chuyển cảnh.",
      "Lưu biến Kỷ lục thời gian hoàn thành nhanh nhất và hiện nút Chơi lại."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, 4 phông nền chặng và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Rùa biển xanh 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Ba làn vật cản chạy lệch pha tăng tốc theo Cấp độ, xử lý va chạm chính xác",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển liên tiếp qua 4 phông nền, thắng/thua rõ ràng và nút Chơi lại",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cốt truyện đa chặng liền mạch, cân bằng độ khó xuất sắc",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Cấp độ, Năng lượng, Thời gian. Ba vật cản chạy 3 làn tốc độ (3 + Cấp độ). Rùa biển xanh chạm cản -> -1 Năng lượng về xuất phát; chạm Viên pha lê -> +2 Điểm, +1 Cấp độ, đổi phông nền tiếp theo; đủ 4 chặng thắng.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H32-1.svg",
      "end": "assets/minh-hoa/D1-H32-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H33",
    "title": "MƯA ĐÈN LỒNG SÔNG HÀN",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Đêm hội hoa đăng bên sông Hàn, chiếc thuyền di chuyển ngang đón bản sao Đèn lồng (+1 điểm), Ngôi sao sáng (+3 điểm) và né Hòn đá trôi (-1 năng lượng) qua nhiều cấp độ hấp dẫn.",
    "sprites": [
      {
        "name": "Thuyền sông Hàn",
        "assetKey": "boat",
        "role": "Lướt ngang đón đèn",
        "x": 0,
        "y": -130,
        "size": 78,
        "needSprite3": false
      },
      {
        "name": "Đèn lồng giấy",
        "assetKey": "lantern",
        "role": "Tạo bản sao rơi +1 điểm",
        "x": -90,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Vật thưởng sáng +3 điểm",
        "x": 0,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Đá ngầm",
        "assetKey": "obstacle",
        "role": "Vật tránh -1 năng lượng",
        "x": 95,
        "y": 155,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khai mạc hoa đăng",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Sử dụng kỹ thuật Bản sao (Clone) để sinh liên tục Đèn lồng giấy rơi từ tọa độ X ngẫu nhiên (+1 điểm khi Thuyền sông Hàn hứng trúng, xóa bản sao khi chạm Thuyền sông Hàn hoặc đáy).",
      "Kết hợp đồng thời vật thưởng hiếm Ngôi sao (+3 điểm) và vật cản Đá ngầm (-1 Năng lượng); tự động tăng Cấp độ tại mốc 10 và 20 điểm kèm tăng tốc độ rơi và đổi phông nền.",
      "Khi hết thời gian hoặc Năng lượng = 0, xóa toàn bộ bản sao đang chạy, chuyển sang Sân khấu tổng kết Điểm, Cấp độ và hiện lại nút Chơi lại."
    ],
    "part2": [
      "Thêm cơ chế Chuỗi hoàn hảo: hứng đúng liên tiếp 5 vật phẩm sẽ hồi thêm 1 Năng lượng (tối đa 3).",
      "Cho người chơi chọn chế độ điều khiển bằng Phím mũi tên hoặc Con trỏ chuột ở màn hình đầu.",
      "Lưu biến Kỷ lục điểm cao nhất giữa các lượt chơi và thêm phím P tạm dừng."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin nhắn và khởi tạo 4 biến trạng thái chuẩn xác",
        "maxPoints": 1.5
      },
      {
        "criteria": "Dùng Bản sao (Clone) sinh Đèn lồng giấy đúng chuẩn, xóa bản sao sạch không rò rỉ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Phối hợp đủ 3 loại vật rơi (Đèn lồng giấy +1, Ngôi sao +3, Đá ngầm -1 NL) và tăng Cấp độ tự động",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc sạch sẽ trên sân khấu tổng kết, nút Chơi lại chạy chuẩn nhiều lượt",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc khối lệnh khoa học, hiệu năng mượt trên máy phòng Tin",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Đèn lồng giấy tạo bản sao rơi tốc độ (4 + Cấp độ), chạm Thuyền sông Hàn +1 Điểm rồi xóa bản sao; Ngôi sao +3 Điểm; Đá ngầm -1 Năng lượng. Khi Kết thúc xóa mọi bản sao.",
    "params": {
      "targetScore": 25,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H33-1.svg",
      "end": "assets/minh-hoa/D1-H33-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H34",
    "title": "CHUYỆN XANH QUÊ EM",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "story_scene",
    "story": "Em hãy sáng tạo câu chuyện tương tác đa cảnh (3 phông nền: Sông Hàn, Rừng Sơn Trà, Lòng biển san hô) với Mèo Scratch và Rùa biển trò chuyện về hành động bảo vệ thiên nhiên, có nút Bắt đầu, biến Cảnh, điểm tương tác và hiệu ứng nháy cổ vũ.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Người kể chuyện chính",
        "x": -140,
        "y": -85,
        "size": 74,
        "needSprite3": false
      },
      {
        "name": "Rùa biển xanh",
        "assetKey": "turtle",
        "role": "Bạn đồng hành đại dương",
        "x": 125,
        "y": -80,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Mở câu chuyện xanh",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      },
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt biến Cảnh = 1, Điểm = 0 và chuyển về phông nền chặng 1.",
      "Mèo Scratch và Rùa biển xanh thực hiện kịch bản hoạt hình tương tác xuyên suốt 3 phông nền khác nhau, kết hợp di chuyển, đổi trang phục, âm thanh và cập nhật biến Cảnh.",
      "Tích hợp tương tác nháy chuột vào Rùa biển xanh để cộng điểm cổ vũ và phản hồi hội thoại tức thời mà không làm gián đoạn mạch chuyện chính.",
      "Cuối cảnh 3, tổng kết thông điệp giáo dục, công bố Điểm tương tác và phát tin Kết thúc để hiện nút Xem lại từ đầu."
    ],
    "part2": [
      "Thêm nút Chuyển cảnh thủ công và nút Tạm dừng cho người xem tự điều khiển nhịp kể chuyện.",
      "Bổ sung 2 câu hỏi tương tác ngắn ở cuối cảnh 3 để học sinh ôn lại bài học vừa xem.",
      "Tạo hiệu ứng chuyển động trang trí (bản sao bong bóng/lá rơi) nhẹ nhàng ở từng cảnh."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu có Nút Bắt đầu và khởi tạo biến Cảnh, Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều phối kịch bản đa nhân vật xuyên suốt 3 phông nền không lệch nhịp",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tương tác nháy chuột vào Rùa biển xanh cộng điểm hoạt động song song mượt mà",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tổng kết thông điệp giàu ý nghĩa và nút Xem lại khôi phục chuẩn Cảnh 1",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Câu chuyện sáng tạo, hình ảnh đẹp và giàu tính nhân văn",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Cảnh, Điểm. Nút Bắt đầu phát tin Bắt đầu. Mèo Scratch và Rùa biển xanh phối hợp chuyển qua 3 phông nền, cập nhật Cảnh và Điểm, kết hợp sự kiện nháy chuột cộng điểm tương tác.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H34-1.svg",
      "end": "assets/minh-hoa/D1-H34-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H35",
    "title": "ĐẤU TRƯỜNG TỪ VỰNG ANH",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Rô-bốt trợ lý mở vòng chung kết Từ vựng tiếng Anh sử dụng Danh sách từ gốc, theo dõi Điểm và Năng lượng, tự chuyển cảnh thư viện sang sân khấu trao cúp khi hoàn thành.",
    "sprites": [
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Chủ khảo tiếng Anh",
        "x": -140,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Cúp quán quân",
        "x": 145,
        "y": 45,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào vòng thi",
        "x": 0,
        "y": -10,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      },
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3, Chỉ số = 1 và tổ chức dữ liệu câu hỏi – đáp án khoa học.",
      "Rô-bốt trợ lý điều phối vòng thi gồm 6 câu hỏi, kết hợp điều kiện lồng nhau để chấm đúng/sai, cộng điểm và trừ Năng lượng khi trả lời nhầm.",
      "Khi trả lời sai, giải thích hoặc nhắc đáp án đúng ngắn gọn; tự động chuyển cảnh khi hoàn thành hoặc khi Năng lượng về 0.",
      "Trên Sân khấu hội diễn cuối bài, công bố tổng điểm, xếp loại thành tích và hiện nút Chơi lại khôi phục đầy đủ dữ liệu ban đầu."
    ],
    "part2": [
      "Dùng thêm Danh sách Nhật ký lưu lại trạng thái Đúng/Sai của từng câu để hiển thị cuối bài.",
      "Thêm quyền Trợ giúp gợi ý (dùng tối đa 2 lần) và nhập tên học sinh nhận giấy khen.",
      "Thêm đồng hồ giới hạn thời gian cho từng câu hỏi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, tổ chức dữ liệu câu hỏi và khởi tạo đầy đủ biến/danh sách",
        "maxPoints": 1.5
      },
      {
        "criteria": "Chạy chính xác vòng thi 6 câu với kiểm tra điều kiện lồng nhau",
        "maxPoints": 2.5
      },
      {
        "criteria": "Quản lý Điểm, Năng lượng, phản hồi chi tiết khi đúng/sai",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển cảnh tổng kết và chơi lại nạp đủ dữ liệu gốc",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc dữ liệu sạch sẽ, chuẩn kiến thức tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Chỉ số (+ Danh sách Câu hỏi/Đáp án). Rô-bốt trợ lý lặp 6 lần hỏi, so sánh đáp án, cộng điểm hoặc trừ Năng lượng rồi chuyển Sân khấu hội diễn tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "vocab"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H35-1.svg",
      "end": "assets/minh-hoa/D1-H35-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H36",
    "title": "NHỊP ĐIỆU SÂN KHẤU LỚN",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Trong đêm hội diễn văn nghệ cấp trường, chú mèo Scratch đón các bản sao Nốt nhạc (+1 điểm), Cúp vàng thưởng (+3 điểm) và né Hòn đá (-1 năng lượng) với tốc độ tăng dần theo 3 cấp độ.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Di chuyển ngang đón nhịp",
        "x": 0,
        "y": -125,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Nốt nhạc vui",
        "assetKey": "music",
        "role": "Bản sao rơi +1 điểm",
        "x": -90,
        "y": 155,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Phần thưởng hiếm +3 điểm",
        "x": 0,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Hòn đá",
        "assetKey": "obstacle",
        "role": "Vật cản -1 năng lượng",
        "x": 95,
        "y": 155,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Mở màn đêm diễn",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      },
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Sử dụng kỹ thuật Bản sao (Clone) để sinh liên tục Nốt nhạc vui rơi từ tọa độ X ngẫu nhiên (+1 điểm khi Mèo Scratch hứng trúng, xóa bản sao khi chạm Mèo Scratch hoặc đáy).",
      "Kết hợp đồng thời vật thưởng hiếm Cúp vàng (+3 điểm) và vật cản Hòn đá (-1 Năng lượng); tự động tăng Cấp độ tại mốc 10 và 20 điểm kèm tăng tốc độ rơi và đổi phông nền.",
      "Khi hết thời gian hoặc Năng lượng = 0, xóa toàn bộ bản sao đang chạy, chuyển sang Sân khấu tổng kết Điểm, Cấp độ và hiện lại nút Chơi lại."
    ],
    "part2": [
      "Thêm cơ chế Chuỗi hoàn hảo: hứng đúng liên tiếp 5 vật phẩm sẽ hồi thêm 1 Năng lượng (tối đa 3).",
      "Cho người chơi chọn chế độ điều khiển bằng Phím mũi tên hoặc Con trỏ chuột ở màn hình đầu.",
      "Lưu biến Kỷ lục điểm cao nhất giữa các lượt chơi và thêm phím P tạm dừng."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin nhắn và khởi tạo 4 biến trạng thái chuẩn xác",
        "maxPoints": 1.5
      },
      {
        "criteria": "Dùng Bản sao (Clone) sinh Nốt nhạc vui đúng chuẩn, xóa bản sao sạch không rò rỉ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Phối hợp đủ 3 loại vật rơi (Nốt nhạc vui +1, Cúp vàng +3, Hòn đá -1 NL) và tăng Cấp độ tự động",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc sạch sẽ trên sân khấu tổng kết, nút Chơi lại chạy chuẩn nhiều lượt",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc khối lệnh khoa học, hiệu năng mượt trên máy phòng Tin",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Nốt nhạc vui tạo bản sao rơi tốc độ (4 + Cấp độ), chạm Mèo Scratch +1 Điểm rồi xóa bản sao; Cúp vàng +3 Điểm; Hòn đá -1 Năng lượng. Khi Kết thúc xóa mọi bản sao.",
    "params": {
      "targetScore": 25,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H36-1.svg",
      "end": "assets/minh-hoa/D1-H36-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H37",
    "title": "PHÒNG VẼ ĐỐI XỨNG HOA",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Em hãy lập trình phòng vẽ hoa văn đối xứng dùng mở rộng Bút vẽ (Pen): vừa vẽ tự do bằng chuột giới hạn trong vùng bảng vẽ, vừa cung cấp 2 nút tự động vẽ vòng hoa vuông 12 cánh và hoa lục giác 18 cánh đổi màu liên tục.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Bút vẽ đối xứng đa năng",
        "x": 0,
        "y": 0,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Đối xứng",
        "assetKey": "button",
        "role": "Vẽ vòng hoa vuông 12 cánh",
        "x": -155,
        "y": 145,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Nút Cầu vồng",
        "assetKey": "button",
        "role": "Vẽ vòng hoa lục giác 18 cánh",
        "x": 0,
        "y": 145,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Xóa trắng bảng vẽ",
        "x": 155,
        "y": 145,
        "size": 68,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Khởi tạo mở rộng Bút vẽ (Pen), biến Cỡ nét = 4 và bố trí gọn 3 nút chức năng (Đối xứng, Cầu vồng, Xóa bảng) ở hàng trên cùng (Y = 145).",
      "Bút chì màu hỗ trợ vẽ tự do mượt mà khi giữ chuột trong vùng bảng vẽ (Y < 110); phím 1–4 đổi 4 màu bút; phím H và T vẽ hình vuông/tam giác đều.",
      "Bấm nút Đối xứng phát tin nhắn vẽ họa tiết 12 hình vuông xoay 30 độ đổi màu; bấm nút Cầu vồng vẽ họa tiết 18 lục giác xoay 20 độ bằng vòng lặp lồng nhau.",
      "Bấm nút Xóa bảng xóa sạch toàn bộ nét vẽ và đưa bút về tâm bảng vẽ."
    ],
    "part2": [
      "Tích hợp chế độ vẽ đối xứng 4 góc quanh tâm (±x, ±y) hoặc hỏi người dùng nhập số cạnh N (3–12) để tính góc xoay 360/N.",
      "Dùng Khối của tôi (My Blocks) và thanh trượt chỉnh biến Cỡ nét từ 1 đến 12.",
      "Cho phép đổi nền sáng/tối để họa tiết nổi bật hơn."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo mở rộng Pen, biến Cỡ nét và bố trí 3 nút công cụ gọn đẹp",
        "maxPoints": 1.5
      },
      {
        "criteria": "Vẽ tự do giới hạn vùng Y < 110 + phím 1–4 đổi màu + phím H/T vẽ hình cơ bản",
        "maxPoints": 2.0
      },
      {
        "criteria": "Vẽ chính xác họa tiết Đối xứng và Cầu vồng bằng vòng lặp lồng nhau & đổi màu",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chức năng Xóa bảng hoạt động dứt khoát, không để vệt thừa",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao (My Blocks, đối xứng/đa giác N cạnh)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tính thẩm mỹ và tư duy hình học cao",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Mở rộng Pen. Tin nhắn: Hoa vuông, Hoa tròn, Xóa bảng. Biến: Cỡ nét. Bút chì màu vẽ tự do khi chuột nhấn & Y < 110; phím 1–4 đổi màu; phím H/T vẽ hình cơ bản; nút bấm vẽ họa tiết xoay nhiều cánh.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H37-1.svg",
      "end": "assets/minh-hoa/D1-H37-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H38",
    "title": "TÌM NHANH THẺ KHOA HỌC",
    "topic": "Khoa học & Vũ trụ",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trên bảng điều khiển vũ trụ, Ngôi sao (+1 điểm), Viên pha lê (+3 điểm) và Đám mây nhiễu (-1 năng lượng) liên tục đổi chỗ nhanh dần. Em hãy lập trình trò chơi luyện phản xạ 3 cấp độ nhé.",
    "sprites": [
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Nháy trúng +1 điểm",
        "x": -90,
        "y": 40,
        "size": 80,
        "needSprite3": true
      },
      {
        "name": "Viên pha lê",
        "assetKey": "gem",
        "role": "Nháy trúng +3 điểm",
        "x": 90,
        "y": 40,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Đám mây nhiễu",
        "assetKey": "cloud",
        "role": "Nháy nhầm -1 năng lượng",
        "x": 0,
        "y": -40,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Công bố kết quả",
        "x": -175,
        "y": -110,
        "size": 65,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Kích hoạt bảng",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1 và Thời gian = 50 giây.",
      "Phối hợp 3 đối tượng: Ngôi sao (+1 điểm), Viên pha lê (+3 điểm thưởng) và Đám mây nhiễu (-1 Năng lượng) cùng tự động đổi vị trí ngẫu nhiên trên sân khấu.",
      "Khi đạt mốc 10 và 18 điểm tự động tăng Cấp độ, rút ngắn thời gian chuyển vị trí để tăng tốc độ thử thách phản xạ.",
      "Khi Thời gian = 0 hoặc Năng lượng = 0 thì phát tin Kết thúc, ẩn các đối tượng, MC công bố kết quả và hiện nút Chơi lại."
    ],
    "part2": [
      "Thêm biến Chuỗi đúng: nháy đúng 5 lần liên tiếp thưởng thêm 2 điểm.",
      "Thu nhỏ nhẹ kích thước mục tiêu ở Cấp độ 3 và đổi hiệu ứng màu rực rỡ.",
      "Thống kê thêm tỷ lệ nháy chính xác ở cuối lượt."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều phối đồng thời 3 nhân vật (Ngôi sao, Viên pha lê, Đám mây nhiễu) nhảy vị trí mượt",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý đúng điểm thưởng (+1/+3), trừ năng lượng (-1) và tăng Cấp độ",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc gọn gàng, công bố tổng điểm và hỗ trợ chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Nhịp độ tăng tiến tốt, phản hồi nhạy",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Ngôi sao được bấm +1đ, Viên pha lê +3đ, Đám mây nhiễu -1 Năng lượng; tự tăng Cấp độ theo mốc điểm.",
    "params": {
      "targetScore": 24,
      "timeLimit": 50,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H38-1.svg",
      "end": "assets/minh-hoa/D1-H38-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H39",
    "title": "CÔNG DÂN SỐ AN TOÀN",
    "topic": "An toàn & Kỹ năng sống",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Em hãy tạo phần mềm trắc nghiệm tình huống An toàn mạng & An toàn giao thông nâng cao gồm danh sách 6 tình huống thực tế, theo dõi Điểm và Năng lượng, giải thích cụ thể từng câu và trao cúp khi đạt xuất sắc.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "MC tình huống an toàn",
        "x": -140,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Cúp công dân số nhí",
        "x": 145,
        "y": 45,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào vòng thử thách",
        "x": 0,
        "y": -10,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3, Chỉ số = 1 và tổ chức dữ liệu câu hỏi – đáp án khoa học.",
      "Mèo Scratch điều phối vòng thi gồm 6 câu hỏi, kết hợp điều kiện lồng nhau để chấm đúng/sai, cộng điểm và trừ Năng lượng khi trả lời nhầm.",
      "Khi trả lời sai, giải thích hoặc nhắc đáp án đúng ngắn gọn; tự động chuyển cảnh khi hoàn thành hoặc khi Năng lượng về 0.",
      "Trên Sân khấu hội diễn cuối bài, công bố tổng điểm, xếp loại thành tích và hiện nút Chơi lại khôi phục đầy đủ dữ liệu ban đầu."
    ],
    "part2": [
      "Dùng thêm Danh sách Nhật ký lưu lại trạng thái Đúng/Sai của từng câu để hiển thị cuối bài.",
      "Thêm quyền Trợ giúp gợi ý (dùng tối đa 2 lần) và nhập tên học sinh nhận giấy khen.",
      "Thêm đồng hồ giới hạn thời gian cho từng câu hỏi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, tổ chức dữ liệu câu hỏi và khởi tạo đầy đủ biến/danh sách",
        "maxPoints": 1.5
      },
      {
        "criteria": "Chạy chính xác vòng thi 6 câu với kiểm tra điều kiện lồng nhau",
        "maxPoints": 2.5
      },
      {
        "criteria": "Quản lý Điểm, Năng lượng, phản hồi chi tiết khi đúng/sai",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển cảnh tổng kết và chơi lại nạp đủ dữ liệu gốc",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc dữ liệu sạch sẽ, chuẩn kiến thức tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Chỉ số (+ Danh sách Câu hỏi/Đáp án). Mèo Scratch lặp 6 lần hỏi, so sánh đáp án, cộng điểm hoặc trừ Năng lượng rồi chuyển Sân khấu hội diễn tổng kết.",
    "params": {
      "targetScore": 6,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 6,
      "quizMode": "safety"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H39-1.svg",
      "end": "assets/minh-hoa/D1-H39-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H40",
    "title": "ĐỘI QUÂN ONG TÌM MẬT",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Trên thảo nguyên rộng lớn, chú ong chăm chỉ thu thập đồng thời 3 bản sao bông hoa nở rộ trong khi né tránh hai chướng ngại vật (đám mây gió và hòn đá) di chuyển chéo tăng tốc theo cấp độ.",
    "sprites": [
      {
        "name": "Chú ong",
        "assetKey": "bee",
        "role": "Bay 4 hướng thu mật",
        "x": -165,
        "y": -95,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Sinh 3 bản sao hoa mật",
        "x": 100,
        "y": 45,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Đám mây gió",
        "assetKey": "cloud",
        "role": "Di chuyển chéo cản đường",
        "x": 0,
        "y": 75,
        "size": 68,
        "needSprite3": true
      },
      {
        "name": "Hòn đá",
        "assetKey": "obstacle",
        "role": "Di chuyển chéo ngược chiều",
        "x": 65,
        "y": -60,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Rời tổ tìm mật",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Đồng cỏ xanh mát",
        "assetKey": "meadow"
      },
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      },
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Dùng kỹ thuật Bản sao (Clone) để luôn duy trì đồng thời 3 bản sao Bông hoa ở vị trí ngẫu nhiên; khi Chú ong chạm bản sao nào thì cộng 1 điểm, phát âm thanh, xóa bản sao đó và tạo bản sao mới.",
      "Hai chướng ngại vật Đám mây gió và Hòn đá di chuyển chéo ngược hướng (bật cạnh) với tốc độ tăng theo biến Cấp độ (tăng Cấp độ khi Điểm đạt 8 và 15 kèm đổi phông nền).",
      "Chạm Đám mây gió hoặc Hòn đá trừ 1 Năng lượng và đưa Chú ong về góc xuất phát; đạt 22 điểm thắng sớm, hoặc kết thúc khi hết giờ/năng lượng (xóa sạch bản sao) kèm nút Chơi lại."
    ],
    "part2": [
      "Thêm 1 giây miễn chạm (hiệu ứng nhấp nháy) sau khi Chú ong quay về góc xuất phát.",
      "Thêm vật phẩm thưởng hiếm đổi màu cộng 3 điểm hoặc hồi 1 Năng lượng.",
      "Lưu biến Kỷ lục điểm cao nhất và xếp hạng huy chương."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin điều phối và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quản lý đồng thời 3 bản sao Bông hoa, xóa sạch bản sao khi kết thúc",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hai vật cản Đám mây gió, Hòn đá di chuyển chéo tăng tốc theo Cấp độ và xử lý va chạm chuẩn",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển phông nền theo cấp độ, điều kiện thắng/thua và nút Chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tư duy điều khiển đa đối tượng tốt, chạy mượt không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Sinh 3 bản sao Bông hoa; mỗi bản sao bị chạm thì +1 Điểm, tạo 1 bản sao mới rồi xóa bản thân. Đám mây gió và Hòn đá chạy chéo 45/135 độ tốc độ (3 + Cấp độ).",
    "params": {
      "targetScore": 22,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H40-1.svg",
      "end": "assets/minh-hoa/D1-H40-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H41",
    "title": "HÀNH TRÌNH VỀ THƯ VIỆN",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Chú chim cánh cụt cần mang giỏ sách đi qua 3 làn vật cản tuần tra tốc độ tăng dần để hoàn thành 4 chặng giao sách cho các góc đọc của trường.",
    "sprites": [
      {
        "name": "Chim cánh cụt",
        "assetKey": "penguin",
        "role": "Đi 4 hướng qua 4 chặng",
        "x": -190,
        "y": 0,
        "size": 64,
        "needSprite3": false
      },
      {
        "name": "Quyển sách",
        "assetKey": "book",
        "role": "Kệ sách đích bên phải",
        "x": 190,
        "y": 0,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Quả bóng 1",
        "assetKey": "ball",
        "role": "Tuần tra cột trái",
        "x": -75,
        "y": 115,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Hòn đá 2",
        "assetKey": "obstacle",
        "role": "Tuần tra cột giữa",
        "x": 0,
        "y": -115,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Quả bóng 3",
        "assetKey": "ball",
        "role": "Tuần tra cột phải",
        "x": 75,
        "y": 115,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Bắt đầu giao sách",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      },
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt 4 biến: Điểm = 0, Cấp độ = 1, Năng lượng = 3, Thời gian = 60 giây và chuyển về phông nền chặng 1.",
      "Điều khiển Chim cánh cụt di chuyển 4 hướng mượt mà bằng phím mũi tên, xoay hướng hợp lý.",
      "Ba chướng ngại vật tuần tra đồng thời trên 3 làn lệch pha nhau với tốc độ tỷ lệ thuận theo biến Cấp độ; chạm bất kỳ vật cản nào sẽ trừ 1 Năng lượng và quay lại vạch xuất phát.",
      "Chạm tới Quyển sách cộng 2 điểm, tăng Cấp độ thêm 1, chuyển sang phông nền vùng kế tiếp và đưa Chim cánh cụt về vạch xuất phát; vượt qua đủ 4 chặng sẽ chiến thắng trọn vẹn."
    ],
    "part2": [
      "Thêm vật phẩm thưởng xuất hiện ngẫu nhiên giữa làn đường giúp cộng thêm 5 giây thời gian.",
      "Hiển thị tên chặng mới trong 1,5 giây mỗi lần chuyển cảnh.",
      "Lưu biến Kỷ lục thời gian hoàn thành nhanh nhất và hiện nút Chơi lại."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, 4 phông nền chặng và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Chim cánh cụt 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Ba làn vật cản chạy lệch pha tăng tốc theo Cấp độ, xử lý va chạm chính xác",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển liên tiếp qua 4 phông nền, thắng/thua rõ ràng và nút Chơi lại",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cốt truyện đa chặng liền mạch, cân bằng độ khó xuất sắc",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Cấp độ, Năng lượng, Thời gian. Ba vật cản chạy 3 làn tốc độ (3 + Cấp độ). Chim cánh cụt chạm cản -> -1 Năng lượng về xuất phát; chạm Quyển sách -> +2 Điểm, +1 Cấp độ, đổi phông nền tiếp theo; đủ 4 chặng thắng.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H41-1.svg",
      "end": "assets/minh-hoa/D1-H41-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H42",
    "title": "CHUYẾN PHIÊU LƯU SÔNG BIỂN",
    "topic": "Thể thao & Khám phá",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "story_scene",
    "story": "Em hãy dựng bộ phim hoạt hình tương tác 3 cảnh kể hành trình chiếc Thuyền sông Hàn cùng Chú cá nhỏ đi từ Sông Hàn ra Biển Mỹ Khê rồi lặn xuống Lòng biển san hô, có biến Cảnh, điểm tương tác và nút Bắt đầu.",
    "sprites": [
      {
        "name": "Thuyền sông Hàn",
        "assetKey": "boat",
        "role": "Nhân vật dẫn chuyện",
        "x": -140,
        "y": -75,
        "size": 76,
        "needSprite3": false
      },
      {
        "name": "Chú cá nhỏ",
        "assetKey": "fish",
        "role": "Bạn đồng hành đại dương",
        "x": 125,
        "y": -45,
        "size": 76,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi hành hải trình",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt biến Cảnh = 1, Điểm = 0 và chuyển về phông nền chặng 1.",
      "Thuyền sông Hàn và Chú cá nhỏ thực hiện kịch bản hoạt hình tương tác xuyên suốt 3 phông nền khác nhau, kết hợp di chuyển, đổi trang phục, âm thanh và cập nhật biến Cảnh.",
      "Tích hợp tương tác nháy chuột vào Chú cá nhỏ để cộng điểm cổ vũ và phản hồi hội thoại tức thời mà không làm gián đoạn mạch chuyện chính.",
      "Cuối cảnh 3, tổng kết thông điệp giáo dục, công bố Điểm tương tác và phát tin Kết thúc để hiện nút Xem lại từ đầu."
    ],
    "part2": [
      "Thêm nút Chuyển cảnh thủ công và nút Tạm dừng cho người xem tự điều khiển nhịp kể chuyện.",
      "Bổ sung 2 câu hỏi tương tác ngắn ở cuối cảnh 3 để học sinh ôn lại bài học vừa xem.",
      "Tạo hiệu ứng chuyển động trang trí (bản sao bong bóng/lá rơi) nhẹ nhàng ở từng cảnh."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu có Nút Bắt đầu và khởi tạo biến Cảnh, Điểm",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều phối kịch bản đa nhân vật xuyên suốt 3 phông nền không lệch nhịp",
        "maxPoints": 2.5
      },
      {
        "criteria": "Tương tác nháy chuột vào Chú cá nhỏ cộng điểm hoạt động song song mượt mà",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tổng kết thông điệp giàu ý nghĩa và nút Xem lại khôi phục chuẩn Cảnh 1",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Câu chuyện sáng tạo, hình ảnh đẹp và giàu tính nhân văn",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Cảnh, Điểm. Nút Bắt đầu phát tin Bắt đầu. Thuyền sông Hàn và Chú cá nhỏ phối hợp chuyển qua 3 phông nền, cập nhật Cảnh và Điểm, kết hợp sự kiện nháy chuột cộng điểm tương tác.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H42-1.svg",
      "end": "assets/minh-hoa/D1-H42-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H43",
    "title": "HỨNG GIỌT NƯỚC RỪNG GIÀ",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Khu bảo tồn rừng xanh triển khai hệ thống hứng nước mưa tự động: thùng tái chế hứng các bản sao Giọt nước (+1 điểm), Chiếc lá non (+3 điểm) và tránh Hòn đá (-1 năng lượng) qua 3 cấp độ.",
    "sprites": [
      {
        "name": "Thùng tái chế",
        "assetKey": "bin",
        "role": "Di chuyển ngang hứng nước",
        "x": 0,
        "y": -135,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Giọt nước",
        "assetKey": "water",
        "role": "Bản sao rơi +1 điểm",
        "x": -90,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Chiếc lá non",
        "assetKey": "leaf",
        "role": "Vật thưởng +3 điểm",
        "x": 0,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Hòn đá",
        "assetKey": "obstacle",
        "role": "Vật tránh -1 năng lượng",
        "x": 95,
        "y": 155,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi động hệ thống",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Rừng xanh Sơn Trà",
        "assetKey": "mountain"
      },
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Sử dụng kỹ thuật Bản sao (Clone) để sinh liên tục Giọt nước rơi từ tọa độ X ngẫu nhiên (+1 điểm khi Thùng tái chế hứng trúng, xóa bản sao khi chạm Thùng tái chế hoặc đáy).",
      "Kết hợp đồng thời vật thưởng hiếm Chiếc lá non (+3 điểm) và vật cản Hòn đá (-1 Năng lượng); tự động tăng Cấp độ tại mốc 10 và 20 điểm kèm tăng tốc độ rơi và đổi phông nền.",
      "Khi hết thời gian hoặc Năng lượng = 0, xóa toàn bộ bản sao đang chạy, chuyển sang Sân khấu tổng kết Điểm, Cấp độ và hiện lại nút Chơi lại."
    ],
    "part2": [
      "Thêm cơ chế Chuỗi hoàn hảo: hứng đúng liên tiếp 5 vật phẩm sẽ hồi thêm 1 Năng lượng (tối đa 3).",
      "Cho người chơi chọn chế độ điều khiển bằng Phím mũi tên hoặc Con trỏ chuột ở màn hình đầu.",
      "Lưu biến Kỷ lục điểm cao nhất giữa các lượt chơi và thêm phím P tạm dừng."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin nhắn và khởi tạo 4 biến trạng thái chuẩn xác",
        "maxPoints": 1.5
      },
      {
        "criteria": "Dùng Bản sao (Clone) sinh Giọt nước đúng chuẩn, xóa bản sao sạch không rò rỉ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Phối hợp đủ 3 loại vật rơi (Giọt nước +1, Chiếc lá non +3, Hòn đá -1 NL) và tăng Cấp độ tự động",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc sạch sẽ trên sân khấu tổng kết, nút Chơi lại chạy chuẩn nhiều lượt",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc khối lệnh khoa học, hiệu năng mượt trên máy phòng Tin",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Giọt nước tạo bản sao rơi tốc độ (4 + Cấp độ), chạm Thùng tái chế +1 Điểm rồi xóa bản sao; Chiếc lá non +3 Điểm; Hòn đá -1 Năng lượng. Khi Kết thúc xóa mọi bản sao.",
    "params": {
      "targetScore": 25,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H43-1.svg",
      "end": "assets/minh-hoa/D1-H43-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H44",
    "title": "THỬ TÀI NHÂN CHIA NHANH",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Rô-bốt trợ lý tổ chức vòng thi tính nhẩm bảng cửu chương nâng cao gồm 9 câu hỏi liên tiếp, có kiểm soát 3 Năng lượng, hiệu ứng âm thanh chúc mừng và chuyển cảnh sân khấu tổng kết.",
    "sprites": [
      {
        "name": "Rô-bốt trợ lý",
        "assetKey": "robot",
        "role": "Chủ khảo toán học",
        "x": -140,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Huy hiệu chúc mừng",
        "x": 145,
        "y": 50,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào vòng thi",
        "x": 0,
        "y": -10,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3, Chỉ số = 1 và tổ chức dữ liệu câu hỏi – đáp án khoa học.",
      "Rô-bốt trợ lý điều phối vòng thi gồm 9 câu hỏi, kết hợp điều kiện lồng nhau để chấm đúng/sai, cộng điểm và trừ Năng lượng khi trả lời nhầm.",
      "Khi trả lời sai, giải thích hoặc nhắc đáp án đúng ngắn gọn; tự động chuyển cảnh khi hoàn thành hoặc khi Năng lượng về 0.",
      "Trên Sân khấu hội diễn cuối bài, công bố tổng điểm, xếp loại thành tích và hiện nút Chơi lại khôi phục đầy đủ dữ liệu ban đầu."
    ],
    "part2": [
      "Dùng thêm Danh sách Nhật ký lưu lại trạng thái Đúng/Sai của từng câu để hiển thị cuối bài.",
      "Thêm quyền Trợ giúp gợi ý (dùng tối đa 2 lần) và nhập tên học sinh nhận giấy khen.",
      "Thêm đồng hồ giới hạn thời gian cho từng câu hỏi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, tổ chức dữ liệu câu hỏi và khởi tạo đầy đủ biến/danh sách",
        "maxPoints": 1.5
      },
      {
        "criteria": "Chạy chính xác vòng thi 9 câu với kiểm tra điều kiện lồng nhau",
        "maxPoints": 2.5
      },
      {
        "criteria": "Quản lý Điểm, Năng lượng, phản hồi chi tiết khi đúng/sai",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển cảnh tổng kết và chơi lại nạp đủ dữ liệu gốc",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc dữ liệu sạch sẽ, chuẩn kiến thức tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Chỉ số (+ Danh sách Câu hỏi/Đáp án). Rô-bốt trợ lý lặp 9 lần hỏi, so sánh đáp án, cộng điểm hoặc trừ Năng lượng rồi chuyển Sân khấu hội diễn tổng kết.",
    "params": {
      "targetScore": 9,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 9,
      "quizMode": "mul"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H44-1.svg",
      "end": "assets/minh-hoa/D1-H44-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H45",
    "title": "NHANH MẮT VƯỜN XUÂN",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "clicker",
    "story": "Trong lễ hội hoa xuân, các bản sao Bông hoa (+1 điểm), Cúp vàng (+3 điểm) và Lá khô (-1 năng lượng) xuất hiện luân phiên với nhịp độ tăng dần. Em hãy lập trình trò chơi phản xạ 3 cấp độ nhé.",
    "sprites": [
      {
        "name": "Bông hoa",
        "assetKey": "flower",
        "role": "Nháy trúng +1 điểm",
        "x": -90,
        "y": 40,
        "size": 80,
        "needSprite3": true
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Nháy trúng +3 điểm",
        "x": 90,
        "y": 40,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Lá khô",
        "assetKey": "leaf",
        "role": "Nháy nhầm -1 năng lượng",
        "x": 0,
        "y": -40,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "MC công bố điểm",
        "x": -175,
        "y": -110,
        "size": 64,
        "needSprite3": false
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào lễ hội hoa",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Khu vườn hoa lá",
        "assetKey": "garden"
      },
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1 và Thời gian = 50 giây.",
      "Phối hợp 3 đối tượng: Bông hoa (+1 điểm), Cúp vàng (+3 điểm thưởng) và Lá khô (-1 Năng lượng) cùng tự động đổi vị trí ngẫu nhiên trên sân khấu.",
      "Khi đạt mốc 10 và 18 điểm tự động tăng Cấp độ, rút ngắn thời gian chuyển vị trí để tăng tốc độ thử thách phản xạ.",
      "Khi Thời gian = 0 hoặc Năng lượng = 0 thì phát tin Kết thúc, ẩn các đối tượng, MC công bố kết quả và hiện nút Chơi lại."
    ],
    "part2": [
      "Thêm biến Chuỗi đúng: nháy đúng 5 lần liên tiếp thưởng thêm 2 điểm.",
      "Thu nhỏ nhẹ kích thước mục tiêu ở Cấp độ 3 và đổi hiệu ứng màu rực rỡ.",
      "Thống kê thêm tỷ lệ nháy chính xác ở cuối lượt."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, Nút Bắt đầu và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều phối đồng thời 3 nhân vật (Bông hoa, Cúp vàng, Lá khô) nhảy vị trí mượt",
        "maxPoints": 2.0
      },
      {
        "criteria": "Xử lý đúng điểm thưởng (+1/+3), trừ năng lượng (-1) và tăng Cấp độ",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc gọn gàng, công bố tổng điểm và hỗ trợ chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Nhịp độ tăng tiến tốt, phản hồi nhạy",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Bông hoa được bấm +1đ, Cúp vàng +3đ, Lá khô -1 Năng lượng; tự tăng Cấp độ theo mốc điểm.",
    "params": {
      "targetScore": 24,
      "timeLimit": 50,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H45-1.svg",
      "end": "assets/minh-hoa/D1-H45-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H46",
    "title": "XE BUÝT VƯỢT BỐN PHỐ",
    "topic": "An toàn & Kỹ năng sống",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "avoid_goal",
    "story": "Xe buýt trường học đón học sinh vượt qua 3 tuyến đường cắt ngang có chướng ngại di chuyển lệch pha tăng dần tốc độ để hoàn thành 4 điểm dừng an toàn.",
    "sprites": [
      {
        "name": "Xe buýt trường",
        "assetKey": "bus",
        "role": "Lái 4 hướng qua 4 phố",
        "x": 0,
        "y": -142,
        "size": 58,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Trạm trường học phía trên",
        "x": 0,
        "y": 148,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Vật cản 1",
        "assetKey": "obstacle",
        "role": "Làn 1 (Y = -55)",
        "x": -165,
        "y": -55,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Vật cản 2",
        "assetKey": "ball",
        "role": "Làn 2 (Y = 10)",
        "x": 165,
        "y": 10,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Vật cản 3",
        "assetKey": "obstacle",
        "role": "Làn 3 (Y = 75)",
        "x": -125,
        "y": 75,
        "size": 56,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khởi hành tuyến xe",
        "x": 0,
        "y": -15,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Công viên cây xanh",
        "assetKey": "park"
      },
      {
        "name": "Bờ sông Hàn nắng sớm",
        "assetKey": "river"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, đặt 4 biến: Điểm = 0, Cấp độ = 1, Năng lượng = 3, Thời gian = 60 giây và chuyển về phông nền chặng 1.",
      "Điều khiển Xe buýt trường di chuyển 4 hướng mượt mà bằng phím mũi tên, xoay hướng hợp lý.",
      "Ba chướng ngại vật tuần tra đồng thời trên 3 làn lệch pha nhau với tốc độ tỷ lệ thuận theo biến Cấp độ; chạm bất kỳ vật cản nào sẽ trừ 1 Năng lượng và quay lại vạch xuất phát.",
      "Chạm tới Cúp vàng cộng 2 điểm, tăng Cấp độ thêm 1, chuyển sang phông nền vùng kế tiếp và đưa Xe buýt trường về vạch xuất phát; vượt qua đủ 4 chặng sẽ chiến thắng trọn vẹn."
    ],
    "part2": [
      "Thêm vật phẩm thưởng xuất hiện ngẫu nhiên giữa làn đường giúp cộng thêm 5 giây thời gian.",
      "Hiển thị tên chặng mới trong 1,5 giây mỗi lần chuyển cảnh.",
      "Lưu biến Kỷ lục thời gian hoàn thành nhanh nhất và hiện nút Chơi lại."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, 4 phông nền chặng và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Điều khiển Xe buýt trường 4 hướng mượt mà",
        "maxPoints": 1.5
      },
      {
        "criteria": "Ba làn vật cản chạy lệch pha tăng tốc theo Cấp độ, xử lý va chạm chính xác",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển liên tiếp qua 4 phông nền, thắng/thua rõ ràng và nút Chơi lại",
        "maxPoints": 1.5
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cốt truyện đa chặng liền mạch, cân bằng độ khó xuất sắc",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Cấp độ, Năng lượng, Thời gian. Ba vật cản chạy 3 làn tốc độ (3 + Cấp độ). Xe buýt trường chạm cản -> -1 Năng lượng về xuất phát; chạm Cúp vàng -> +2 Điểm, +1 Cấp độ, đổi phông nền tiếp theo; đủ 4 chặng thắng.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H46-1.svg",
      "end": "assets/minh-hoa/D1-H46-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H47",
    "title": "CÁ NHỎ TÌM SAO BIỂN",
    "topic": "Môi trường & Thiên nhiên",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "collect",
    "story": "Dưới lòng biển san hô rộng lớn, chú cá nhỏ bơi thu thập đồng thời 3 bản sao ngôi sao biển trong khi né tránh hai hòn đá ngầm di chuyển chéo tốc độ tăng theo cấp độ.",
    "sprites": [
      {
        "name": "Chú cá nhỏ",
        "assetKey": "fish",
        "role": "Bơi 4 hướng thu sao",
        "x": -165,
        "y": -95,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao biển",
        "assetKey": "star",
        "role": "Sinh 3 bản sao dưới biển",
        "x": 100,
        "y": 45,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Đá ngầm 1",
        "assetKey": "obstacle",
        "role": "Trôi chéo cản đường",
        "x": 0,
        "y": 80,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Đá ngầm 2",
        "assetKey": "ball",
        "role": "Trôi chéo ngược chiều",
        "x": 65,
        "y": -60,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Lặn khám phá",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Lòng biển san hô",
        "assetKey": "underwater"
      },
      {
        "name": "Bờ cát nắng vàng",
        "assetKey": "beach"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Dùng kỹ thuật Bản sao (Clone) để luôn duy trì đồng thời 3 bản sao Ngôi sao biển ở vị trí ngẫu nhiên; khi Chú cá nhỏ chạm bản sao nào thì cộng 1 điểm, phát âm thanh, xóa bản sao đó và tạo bản sao mới.",
      "Hai chướng ngại vật Đá ngầm 1 và Đá ngầm 2 di chuyển chéo ngược hướng (bật cạnh) với tốc độ tăng theo biến Cấp độ (tăng Cấp độ khi Điểm đạt 8 và 15 kèm đổi phông nền).",
      "Chạm Đá ngầm 1 hoặc Đá ngầm 2 trừ 1 Năng lượng và đưa Chú cá nhỏ về góc xuất phát; đạt 22 điểm thắng sớm, hoặc kết thúc khi hết giờ/năng lượng (xóa sạch bản sao) kèm nút Chơi lại."
    ],
    "part2": [
      "Thêm 1 giây miễn chạm (hiệu ứng nhấp nháy) sau khi Chú cá nhỏ quay về góc xuất phát.",
      "Thêm vật phẩm thưởng hiếm đổi màu cộng 3 điểm hoặc hồi 1 Năng lượng.",
      "Lưu biến Kỷ lục điểm cao nhất và xếp hạng huy chương."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin điều phối và khởi tạo 4 biến trạng thái",
        "maxPoints": 1.5
      },
      {
        "criteria": "Quản lý đồng thời 3 bản sao Ngôi sao biển, xóa sạch bản sao khi kết thúc",
        "maxPoints": 2.0
      },
      {
        "criteria": "Hai vật cản Đá ngầm 1, Đá ngầm 2 di chuyển chéo tăng tốc theo Cấp độ và xử lý va chạm chuẩn",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chuyển phông nền theo cấp độ, điều kiện thắng/thua và nút Chơi lại",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tư duy điều khiển đa đối tượng tốt, chạy mượt không lỗi",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Sinh 3 bản sao Ngôi sao biển; mỗi bản sao bị chạm thì +1 Điểm, tạo 1 bản sao mới rồi xóa bản thân. Đá ngầm 1 và Đá ngầm 2 chạy chéo 45/135 độ tốc độ (3 + Cấp độ).",
    "params": {
      "targetScore": 22,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H47-1.svg",
      "end": "assets/minh-hoa/D1-H47-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H48",
    "title": "BẢNG VẼ NGHỆ SĨ NHÍ",
    "topic": "Nghệ thuật & Âm nhạc",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "draw_stage",
    "story": "Em hãy xây dựng phần mềm Bảng vẽ nghệ sĩ nhí dùng mở rộng Bút vẽ (Pen): cho phép vẽ tự do khi giữ chuột ở vùng bảng vẽ (Y < 110), 4 phím 1–4 đổi màu, phím H/T vẽ hình cơ bản và 3 nút tự động vẽ hoa vuông, hoa lục giác, xóa bảng.",
    "sprites": [
      {
        "name": "Bút chì màu",
        "assetKey": "pencil",
        "role": "Bút vẽ thông minh",
        "x": 0,
        "y": 0,
        "size": 70,
        "needSprite3": false
      },
      {
        "name": "Nút Hoa vuông",
        "assetKey": "button",
        "role": "Vẽ vòng hoa vuông xoay",
        "x": -155,
        "y": 145,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Nút Hoa tròn",
        "assetKey": "button",
        "role": "Vẽ vòng hoa lục giác xoay",
        "x": 0,
        "y": 145,
        "size": 68,
        "needSprite3": false
      },
      {
        "name": "Nút Xóa bảng",
        "assetKey": "button",
        "role": "Xóa toàn bộ tranh",
        "x": 155,
        "y": 145,
        "size": 68,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Bảng vẽ kẻ ô",
        "assetKey": "grid"
      }
    ],
    "part1": [
      "Khởi tạo mở rộng Bút vẽ (Pen), biến Cỡ nét = 4 và bố trí gọn 3 nút chức năng (Hoa vuông, Hoa tròn, Xóa bảng) ở hàng trên cùng (Y = 145).",
      "Bút chì màu hỗ trợ vẽ tự do mượt mà khi giữ chuột trong vùng bảng vẽ (Y < 110); phím 1–4 đổi 4 màu bút; phím H và T vẽ hình vuông/tam giác đều.",
      "Bấm nút Hoa vuông phát tin nhắn vẽ họa tiết 12 hình vuông xoay 30 độ đổi màu; bấm nút Hoa tròn vẽ họa tiết 18 lục giác xoay 20 độ bằng vòng lặp lồng nhau.",
      "Bấm nút Xóa bảng xóa sạch toàn bộ nét vẽ và đưa bút về tâm bảng vẽ."
    ],
    "part2": [
      "Tích hợp chế độ vẽ đối xứng 4 góc quanh tâm (±x, ±y) hoặc hỏi người dùng nhập số cạnh N (3–12) để tính góc xoay 360/N.",
      "Dùng Khối của tôi (My Blocks) và thanh trượt chỉnh biến Cỡ nét từ 1 đến 12.",
      "Cho phép đổi nền sáng/tối để họa tiết nổi bật hơn."
    ],
    "rubric": [
      {
        "criteria": "Khởi tạo mở rộng Pen, biến Cỡ nét và bố trí 3 nút công cụ gọn đẹp",
        "maxPoints": 1.5
      },
      {
        "criteria": "Vẽ tự do giới hạn vùng Y < 110 + phím 1–4 đổi màu + phím H/T vẽ hình cơ bản",
        "maxPoints": 2.0
      },
      {
        "criteria": "Vẽ chính xác họa tiết Hoa vuông và Hoa tròn bằng vòng lặp lồng nhau & đổi màu",
        "maxPoints": 2.5
      },
      {
        "criteria": "Chức năng Xóa bảng hoạt động dứt khoát, không để vệt thừa",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao (My Blocks, đối xứng/đa giác N cạnh)",
        "maxPoints": 2.0
      },
      {
        "criteria": "Tính thẩm mỹ và tư duy hình học cao",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Mở rộng Pen. Tin nhắn: Hoa vuông, Hoa tròn, Xóa bảng. Biến: Cỡ nét. Bút chì màu vẽ tự do khi chuột nhấn & Y < 110; phím 1–4 đổi màu; phím H/T vẽ hình cơ bản; nút bấm vẽ họa tiết xoay nhiều cánh.",
    "params": {
      "targetScore": 10,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H48-1.svg",
      "end": "assets/minh-hoa/D1-H48-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H49",
    "title": "CHU VI ĐA HÌNH HỌC",
    "topic": "Học tập & Đố vui",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "quiz",
    "story": "Mèo Scratch tổ chức cuộc thi tính chu vi hình học 8 câu liên tiếp với kiểm soát Năng lượng, phản hồi công thức chi tiết khi sai và vinh danh quán quân trên sân khấu hội diễn.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Giám khảo hình học",
        "x": -140,
        "y": -55,
        "size": 84,
        "needSprite3": false
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Cúp Toán học nhí",
        "x": 145,
        "y": 45,
        "size": 74,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Vào cuộc thi",
        "x": 0,
        "y": -10,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Phòng học vui vẻ",
        "assetKey": "classroom"
      },
      {
        "name": "Thư viện sắc màu",
        "assetKey": "library"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo Điểm = 0, Năng lượng = 3, Chỉ số = 1 và tổ chức dữ liệu câu hỏi – đáp án khoa học.",
      "Mèo Scratch điều phối vòng thi gồm 8 câu hỏi, kết hợp điều kiện lồng nhau để chấm đúng/sai, cộng điểm và trừ Năng lượng khi trả lời nhầm.",
      "Khi trả lời sai, giải thích hoặc nhắc đáp án đúng ngắn gọn; tự động chuyển cảnh khi hoàn thành hoặc khi Năng lượng về 0.",
      "Trên Sân khấu hội diễn cuối bài, công bố tổng điểm, xếp loại thành tích và hiện nút Chơi lại khôi phục đầy đủ dữ liệu ban đầu."
    ],
    "part2": [
      "Dùng thêm Danh sách Nhật ký lưu lại trạng thái Đúng/Sai của từng câu để hiển thị cuối bài.",
      "Thêm quyền Trợ giúp gợi ý (dùng tối đa 2 lần) và nhập tên học sinh nhận giấy khen.",
      "Thêm đồng hồ giới hạn thời gian cho từng câu hỏi."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, tổ chức dữ liệu câu hỏi và khởi tạo đầy đủ biến/danh sách",
        "maxPoints": 1.5
      },
      {
        "criteria": "Chạy chính xác vòng thi 8 câu với kiểm tra điều kiện lồng nhau",
        "maxPoints": 2.5
      },
      {
        "criteria": "Quản lý Điểm, Năng lượng, phản hồi chi tiết khi đúng/sai",
        "maxPoints": 2.0
      },
      {
        "criteria": "Chuyển cảnh tổng kết và chơi lại nạp đủ dữ liệu gốc",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc dữ liệu sạch sẽ, chuẩn kiến thức tiểu học",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Chỉ số (+ Danh sách Câu hỏi/Đáp án). Mèo Scratch lặp 8 lần hỏi, so sánh đáp án, cộng điểm hoặc trừ Năng lượng rồi chuyển Sân khấu hội diễn tổng kết.",
    "params": {
      "targetScore": 8,
      "timeLimit": 60,
      "speed": 5,
      "lives": 3,
      "questions": 8,
      "quizMode": "perimeter"
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H49-1.svg",
      "end": "assets/minh-hoa/D1-H49-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  },
  {
    "code": "D1-H50",
    "title": "MƯA SAO KỶ NIỆM TRƯỜNG",
    "topic": "Thể thao & Khám phá",
    "level": "hard",
    "levelLabel": "Nâng cao",
    "duration": 60,
    "submitFile": "D1.sb3",
    "templateType": "catch",
    "story": "Đêm hội giao lưu Trường Tiểu học Huỳnh Ngọc Huệ rực rỡ ánh sao. Em hãy điều khiển chú mèo Scratch hứng các bản sao Ngôi sao (+1 điểm), Cúp vàng (+3 điểm) và né Hòn đá (-1 năng lượng) qua 3 cấp độ tốc độ tăng dần.",
    "sprites": [
      {
        "name": "Mèo Scratch",
        "assetKey": "cat",
        "role": "Di chuyển ngang hứng sao",
        "x": 0,
        "y": -125,
        "size": 72,
        "needSprite3": false
      },
      {
        "name": "Ngôi sao",
        "assetKey": "star",
        "role": "Tạo bản sao rơi +1 điểm",
        "x": -90,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Cúp vàng",
        "assetKey": "trophy",
        "role": "Vật thưởng hiếm +3 điểm",
        "x": 0,
        "y": 155,
        "size": 66,
        "needSprite3": true
      },
      {
        "name": "Hòn đá",
        "assetKey": "obstacle",
        "role": "Vật cản -1 năng lượng",
        "x": 95,
        "y": 155,
        "size": 62,
        "needSprite3": true
      },
      {
        "name": "Nút Bắt đầu",
        "assetKey": "button",
        "role": "Khai mạc đêm hội",
        "x": 0,
        "y": -20,
        "size": 88,
        "needSprite3": false
      }
    ],
    "backdrops": [
      {
        "name": "Sân trường nắng sớm",
        "assetKey": "school"
      },
      {
        "name": "Bầu trời sao đêm",
        "assetKey": "space"
      },
      {
        "name": "Sân khấu hội diễn",
        "assetKey": "stage"
      }
    ],
    "part1": [
      "Màn hình mở đầu có Nút Bắt đầu; bấm nút phát tin Bắt đầu, khởi tạo 4 biến: Điểm = 0, Năng lượng = 3, Cấp độ = 1, Thời gian = 60 giây.",
      "Sử dụng kỹ thuật Bản sao (Clone) để sinh liên tục Ngôi sao rơi từ tọa độ X ngẫu nhiên (+1 điểm khi Mèo Scratch hứng trúng, xóa bản sao khi chạm Mèo Scratch hoặc đáy).",
      "Kết hợp đồng thời vật thưởng hiếm Cúp vàng (+3 điểm) và vật cản Hòn đá (-1 Năng lượng); tự động tăng Cấp độ tại mốc 10 và 20 điểm kèm tăng tốc độ rơi và đổi phông nền.",
      "Khi hết thời gian hoặc Năng lượng = 0, xóa toàn bộ bản sao đang chạy, chuyển sang Sân khấu tổng kết Điểm, Cấp độ và hiện lại nút Chơi lại."
    ],
    "part2": [
      "Thêm cơ chế Chuỗi hoàn hảo: hứng đúng liên tiếp 5 vật phẩm sẽ hồi thêm 1 Năng lượng (tối đa 3).",
      "Cho người chơi chọn chế độ điều khiển bằng Phím mũi tên hoặc Con trỏ chuột ở màn hình đầu.",
      "Lưu biến Kỷ lục điểm cao nhất giữa các lượt chơi và thêm phím P tạm dừng."
    ],
    "rubric": [
      {
        "criteria": "Màn mở đầu, phát tin nhắn và khởi tạo 4 biến trạng thái chuẩn xác",
        "maxPoints": 1.5
      },
      {
        "criteria": "Dùng Bản sao (Clone) sinh Ngôi sao đúng chuẩn, xóa bản sao sạch không rò rỉ",
        "maxPoints": 2.0
      },
      {
        "criteria": "Phối hợp đủ 3 loại vật rơi (Ngôi sao +1, Cúp vàng +3, Hòn đá -1 NL) và tăng Cấp độ tự động",
        "maxPoints": 2.5
      },
      {
        "criteria": "Kết thúc sạch sẽ trên sân khấu tổng kết, nút Chơi lại chạy chuẩn nhiều lượt",
        "maxPoints": 1.0
      },
      {
        "criteria": "Hoàn thành phần mở rộng sáng tạo nâng cao",
        "maxPoints": 2.0
      },
      {
        "criteria": "Cấu trúc khối lệnh khoa học, hiệu năng mượt trên máy phòng Tin",
        "maxPoints": 1.0
      }
    ],
    "creativityCriteria": [
      "Ứng dụng hiệu quả Bản sao (Clone), Danh sách, hoặc đa phông nền không lỗi rò rỉ.",
      "Phân bậc độ khó rõ rệt qua biến Cấp độ, nhiều nhân vật phối hợp nhịp nhàng.",
      "Giao diện hoàn chỉnh từ màn chào, màn chơi đến màn tổng kết và chơi lại."
    ],
    "answerGuide": "Tin nhắn: Bắt đầu, Kết thúc. Biến: Điểm, Năng lượng, Cấp độ, Thời gian. Ngôi sao tạo bản sao rơi tốc độ (4 + Cấp độ), chạm Mèo Scratch +1 Điểm rồi xóa bản sao; Cúp vàng +3 Điểm; Hòn đá -1 Năng lượng. Khi Kết thúc xóa mọi bản sao.",
    "params": {
      "targetScore": 25,
      "timeLimit": 60,
      "speed": 8,
      "lives": 3
    },
    "illustrations": {
      "start": "assets/minh-hoa/D1-H50-1.svg",
      "end": "assets/minh-hoa/D1-H50-2.svg",
      "startCaption": "Hình 1. Cảnh bắt đầu",
      "endCaption": "Hình 2. Kết quả mong đợi"
    }
  }
];
  global.D1_BANK = D1_BANK;
})(typeof window !== 'undefined' ? window : globalThis);
