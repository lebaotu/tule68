/* ===== Ngân hàng 60 kịch bản Tin học trẻ Bảng D1 (20 Dễ · 20 Trung bình · 20 Nâng cao) =====
 * Tác giả: Lê Bảo Tú – Giáo viên Tin học – Trường Tiểu học Huỳnh Ngọc Huệ
 * Nhân vật và hình ảnh theo chuẩn thư viện Scratch của Scratch Foundation (giấy phép CC BY-SA 2.0).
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
    }
  }
];
  global.D1_BANK = D1_BANK;
})(typeof window !== 'undefined' ? window : globalThis);
