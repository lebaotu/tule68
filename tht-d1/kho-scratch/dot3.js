// Bài mới đợt 3+; tài nguyên tạm chờ M duyệt.
const newStandIns = {"@rem":{"w":164,"h":136,"dir":"dot-3","poses":["<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"164\" height=\"136\" viewBox=\"0 0 164 136\"><rect x=\"1\" y=\"1\" width=\"162\" height=\"134\" rx=\"4\" fill=\"#b25266\" stroke=\"#54283b\" stroke-width=\"2\"/><path d=\"M28 4v128M55 4v128M82 4v128M109 4v128M136 4v128\" stroke=\"#813d51\" stroke-width=\"3\"/></svg>","<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"164\" height=\"136\" viewBox=\"0 0 164 136\"><rect x=\"1\" y=\"1\" width=\"162\" height=\"134\" rx=\"4\" fill=\"#d3a6b0\" stroke=\"#54283b\" stroke-width=\"2\"/><path d=\"M28 4v128M55 4v128M82 4v128M109 4v128M136 4v128\" stroke=\"#aa7885\" stroke-width=\"3\"/></svg>"]},"@may":{"w":120,"h":70,"dir":"dot-3","poses":["<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"120\" height=\"70\" viewBox=\"0 0 120 70\"><path d=\"M25 60Q5 52 11 34Q15 21 35 25Q38 6 59 8Q82 5 88 27Q110 23 113 44Q111 61 92 61Z\" fill=\"#dcebf1\" stroke=\"#648ba0\" stroke-width=\"3\"/></svg>","<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"120\" height=\"70\" viewBox=\"0 0 120 70\"><path d=\"M25 60Q5 52 11 34Q15 21 35 25Q38 6 59 8Q82 5 88 27Q110 23 113 44Q111 61 92 61Z\" fill=\"#92b9ce\" stroke=\"#648ba0\" stroke-width=\"3\"/></svg>"]}};
Object.assign(standIns,newStandIns);
for(const [code,obj] of Object.entries(newStandIns))obj.poses.forEach((svg,i)=>{pixarCache["do-hoa/pixar3d/"+obj.dir+"/"+code.slice(1)+"-"+(i+1)+".svg"]=svg;});
const expansionLessons=[
  {
    "id": "S013",
    "index": 0,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Hương đầu mùa",
    "level": 1,
    "grade": 4,
    "time": 18,
    "topics": [
      "Hướng"
    ],
    "goal": "Chạm hoa, Ong hướng về hoa rồi mới bay.",
    "actors": [
      "Ong",
      "Bướm",
      "Hoa"
    ],
    "color": false,
    "control": "Chạm hoa"
  },
  {
    "id": "S019",
    "index": 0,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Rẽ ở đồi",
    "level": 2,
    "grade": 4,
    "time": 25,
    "topics": [
      "Góc vuông"
    ],
    "goal": "Đặt mốc, Thỏ đến mốc mới rẽ vuông góc.",
    "actors": [
      "Thỏ",
      "Rùa",
      "Mốc vàng"
    ],
    "color": false,
    "control": "Đặt mốc"
  },
  {
    "id": "S026",
    "index": 0,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Ngã tư",
    "level": 3,
    "grade": 5,
    "time": 35,
    "topics": [
      "Ngã rẽ"
    ],
    "goal": "Chọn ngã rẽ, xe phải tới tâm đường mới đổi hướng.",
    "actors": [
      "Xe nhỏ",
      "Rô-bốt",
      "Trường học"
    ],
    "color": false,
    "control": "Chọn ngã rẽ"
  },
  {
    "id": "S035",
    "index": 0,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Tiếp sức",
    "level": 4,
    "grade": 5,
    "time": 45,
    "topics": [
      "Chuyền lượt"
    ],
    "goal": "Chuyền cờ, bạn sau chỉ chạy khi hai tâm gặp nhau.",
    "actors": [
      "Thỏ",
      "Rùa",
      "Đồng hồ",
      "Cờ đỉnh"
    ],
    "color": false,
    "control": "Chuyền cờ"
  },
  {
    "id": "S045",
    "index": 0,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Bản đồ mật",
    "level": 5,
    "grade": 5,
    "time": 60,
    "topics": [
      "Mã hướng"
    ],
    "goal": "Bấm các hoa, số cánh quy định bước và màu quy định hướng.",
    "actors": [
      "Ong",
      "Bướm",
      "Thẻ số",
      "Đồng hồ",
      "Hoa"
    ],
    "color": false,
    "control": "Bấm các hoa"
  },
  {
    "id": "S063",
    "index": 1,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Ai sau rèm",
    "level": 1,
    "grade": 4,
    "time": 18,
    "topics": [
      "Che hình"
    ],
    "goal": "Kéo rèm, chỉ hé một phần để đoán bạn đứng sau.",
    "actors": [
      "Thỏ",
      "Cáo",
      "Rèm"
    ],
    "color": false,
    "control": "Kéo rèm"
  },
  {
    "id": "S069",
    "index": 1,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Mầm xấu hổ",
    "level": 2,
    "grade": 4,
    "time": 25,
    "topics": [
      "Cảm biến"
    ],
    "goal": "Đưa tay lại gần, mầm thu nhỏ và chỉ vươn lên khi tay rời.",
    "actors": [
      "Mầm cây",
      "Bạn nhỏ",
      "Hoa"
    ],
    "color": false,
    "control": "Đưa tay lại gần"
  },
  {
    "id": "S076",
    "index": 1,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Bạn trả lời",
    "level": 3,
    "grade": 5,
    "time": 35,
    "topics": [
      "Ghép từ"
    ],
    "goal": "Chọn câu hỏi, bạn nhắc lại từ cuối để mở lời đáp.",
    "actors": [
      "Bạn nhỏ",
      "Bạn đồng hành",
      "Lá thư"
    ],
    "color": false,
    "control": "Chọn câu hỏi"
  },
  {
    "id": "S085",
    "index": 1,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Vườn khát",
    "level": 4,
    "grade": 5,
    "time": 45,
    "topics": [
      "Cảnh thay đổi"
    ],
    "goal": "Chia nước, mỗi luống héo thay đổi theo phần nhận được.",
    "actors": [
      "Mầm cây",
      "Ong",
      "Giọt nước",
      "Hoa"
    ],
    "color": false,
    "control": "Chia nước"
  },
  {
    "id": "S095",
    "index": 1,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Đạo diễn nhí",
    "level": 5,
    "grade": 5,
    "time": 60,
    "topics": [
      "Lịch diễn"
    ],
    "goal": "Xếp cảnh, đặt thời lượng và tín hiệu vào vai cho từng bạn.",
    "actors": [
      "Bạn nhỏ",
      "Rô-bốt",
      "Thẻ số",
      "Đồng hồ",
      "Rèm"
    ],
    "color": false,
    "control": "Xếp cảnh"
  },
  {
    "id": "S113",
    "index": 2,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Ong vo ve",
    "level": 1,
    "grade": 4,
    "time": 18,
    "topics": [
      "Cao độ"
    ],
    "goal": "Giữ Ong, tiếng vo ve cao dần khi bay lên.",
    "actors": [
      "Ong",
      "Nốt nhạc",
      "Hoa"
    ],
    "color": false,
    "control": "Giữ Ong"
  },
  {
    "id": "S119",
    "index": 2,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Tiếng tí tách",
    "level": 2,
    "grade": 4,
    "time": 25,
    "topics": [
      "Đúng thời điểm"
    ],
    "goal": "Chạm mây, chỉ phát âm khi giọt chạm mặt ao.",
    "actors": [
      "Cá",
      "Nốt nhạc",
      "Giọt nước",
      "Mây"
    ],
    "color": false,
    "control": "Chạm mây"
  },
  {
    "id": "S126",
    "index": 2,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Tín hiệu sương",
    "level": 3,
    "grade": 5,
    "time": 35,
    "topics": [
      "Mã dài ngắn"
    ],
    "goal": "Gõ mã ngắn dài, thuyền chỉ đi khi nghe trọn mẫu.",
    "actors": [
      "Thuyền buồm",
      "Chuông",
      "Phao"
    ],
    "color": false,
    "control": "Gõ mã ngắn dài"
  },
  {
    "id": "S135",
    "index": 2,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Tiếng ngân xa",
    "level": 4,
    "grade": 5,
    "time": 45,
    "topics": [
      "Tiếng vọng"
    ],
    "goal": "Chọn khoảng xa, phát tiếng đáp trễ hơn và nhỏ hơn tiếng gốc.",
    "actors": [
      "Nốt nhạc",
      "Cú",
      "Thẻ số",
      "Đồng hồ",
      "Mốc vàng"
    ],
    "color": false,
    "control": "Chọn khoảng xa"
  },
  {
    "id": "S145",
    "index": 2,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Người nghe tinh",
    "level": 5,
    "grade": 5,
    "time": 60,
    "topics": [
      "Tìm âm khác"
    ],
    "goal": "Nghe hai lượt, tìm vị trí duy nhất đổi nhạc cụ trong câu.",
    "actors": [
      "Nốt nhạc",
      "Cú",
      "Thẻ số",
      "Bạn nhỏ",
      "Đồng hồ"
    ],
    "color": false,
    "control": "Nghe hai lượt"
  },
  {
    "id": "S163",
    "index": 3,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Cột cờ",
    "level": 1,
    "grade": 4,
    "time": 18,
    "topics": [
      "Nét đứng"
    ],
    "goal": "Chọn chân cột, kéo nét thẳng lên tới gốc lá cờ.",
    "actors": [
      "Bút vẽ",
      "Bạn nhỏ",
      "Cờ đỉnh"
    ],
    "color": false,
    "control": "Chọn chân cột"
  },
  {
    "id": "S170",
    "index": 3,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Quạt giấy",
    "level": 2,
    "grade": 4,
    "time": 25,
    "topics": [
      "Chia góc"
    ],
    "goal": "Kéo mở quạt, mỗi nan đi từ cùng một gốc theo góc tăng đều.",
    "actors": [
      "Bút vẽ",
      "Bạn nhỏ",
      "Rèm"
    ],
    "color": false,
    "control": "Kéo mở quạt"
  },
  {
    "id": "S176",
    "index": 3,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Chữ T",
    "level": 3,
    "grade": 5,
    "time": 35,
    "topics": [
      "Điểm giữa"
    ],
    "goal": "Chọn chiều rộng, vẽ thanh ngang rồi quay lại đúng trung điểm.",
    "actors": [
      "Bút vẽ",
      "Bạn nhỏ",
      "Thẻ số"
    ],
    "color": false,
    "control": "Chọn chiều rộng"
  },
  {
    "id": "S185",
    "index": 3,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Hình lục giác đôi",
    "level": 4,
    "grade": 5,
    "time": 45,
    "topics": [
      "Cạnh chung"
    ],
    "goal": "Chạm cạnh, dựng lục giác bên kia cạnh đã chọn.",
    "actors": [
      "Bút vẽ",
      "Ong",
      "Đồng hồ",
      "Hoa"
    ],
    "color": false,
    "control": "Chạm cạnh"
  },
  {
    "id": "S195",
    "index": 3,
    "n": 11,
    "batch": 3,
    "lot": "3A",
    "title": "Trang trí lễ hội",
    "level": 5,
    "grade": 5,
    "time": 60,
    "topics": [
      "Viền"
    ],
    "goal": "Tạo mẫu viền, lặp dọc bốn cạnh và xoay mẫu tại mỗi góc.",
    "actors": [
      "Bút vẽ",
      "Bạn nhỏ",
      "Thẻ số",
      "Đồng hồ",
      "Cờ đỉnh"
    ],
    "color": false,
    "control": "Tạo mẫu viền"
  }
];
catalog.push(...expansionLessons);
catalog.sort((a,b)=>a.id.localeCompare(b.id));
Object.assign(pixarArt,{
  "S013": [
    [
      "ong",
      "buom",
      "@hoa"
    ],
    "khu-vuon"
  ],
  "S019": [
    [
      "tho",
      "rua",
      "@moc"
    ],
    "nui-rung"
  ],
  "S026": [
    [
      "xe-nho",
      "ro-bot-nho",
      "@truong"
    ],
    "duong-pho"
  ],
  "S035": [
    [
      "tho",
      "rua",
      "dong-ho",
      "@co"
    ],
    "san-truong"
  ],
  "S045": [
    [
      "ong",
      "buom",
      "the-so",
      "dong-ho",
      "@hoa"
    ],
    "khu-vuon"
  ],
  "S063": [
    [
      "tho",
      "cao",
      "@rem"
    ],
    "san-khau-nhac"
  ],
  "S069": [
    [
      "mam-cay",
      "ban-nho",
      "@hoa"
    ],
    "khu-vuon"
  ],
  "S076": [
    [
      "ban-nho",
      "ban-dong-hanh",
      "@thu"
    ],
    "lop-hoc"
  ],
  "S085": [
    [
      "mam-cay",
      "ong",
      "@nuoc",
      "@hoa"
    ],
    "khu-vuon"
  ],
  "S095": [
    [
      "ban-nho",
      "ro-bot-nho",
      "the-so",
      "dong-ho",
      "@rem"
    ],
    "san-khau-nhac"
  ],
  "S113": [
    [
      "ong",
      "not-nhac",
      "@hoa"
    ],
    "khu-vuon"
  ],
  "S119": [
    [
      "ca",
      "not-nhac",
      "@nuoc",
      "@may"
    ],
    "ao-sen"
  ],
  "S126": [
    [
      "thuyen-buom",
      "chuong",
      "@phao"
    ],
    "ao-sen"
  ],
  "S135": [
    [
      "not-nhac",
      "cu",
      "the-so",
      "dong-ho",
      "@moc"
    ],
    "nui-rung"
  ],
  "S145": [
    [
      "not-nhac",
      "cu",
      "the-so",
      "ban-nho",
      "dong-ho"
    ],
    "san-khau-nhac"
  ],
  "S163": [
    [
      "but-ve",
      "ban-nho",
      "@co"
    ],
    "dong-co"
  ],
  "S170": [
    [
      "but-ve",
      "ban-nho",
      "@rem"
    ],
    "san-khau-nhac"
  ],
  "S176": [
    [
      "but-ve",
      "ban-nho",
      "the-so"
    ],
    "san-truong"
  ],
  "S185": [
    [
      "but-ve",
      "ong",
      "dong-ho",
      "@hoa"
    ],
    "khu-vuon"
  ],
  "S195": [
    [
      "but-ve",
      "ban-nho",
      "the-so",
      "dong-ho",
      "@co"
    ],
    "dong-co"
  ]
});
Object.assign(criteria,{
  "S013": [
    "Ong quay hướng đúng trước khi di chuyển",
    "Hoa chuyển qua trái/phải khi bấm Bướm",
    "Ong tới đúng hoa cả hai phía và khi đổi lại",
    "Hương đầu mùa · hướng sai",
    "Luôn đặt hướng -90. Thử hoa bên phải."
  ],
  "S019": [
    "Mốc nhận tọa độ kéo thật, giữ hàng y=-75",
    "Vẽ đoạn ngang tới cột mốc, quay đúng 90°",
    "Dừng ở y=5 cùng cột mốc, để lại góc vuông",
    "Rẽ ở đồi · quay nhầm",
    "Thay quay trái bằng quay phải."
  ],
  "S026": [
    "Rô-bốt chọn cổng trái/phải trước khi xe chạy",
    "Xe lướt tới tâm rồi đổi hướng thành ba đoạn",
    "Cổng và xe cùng tọa độ cuối, không sửa tuyến khi đang chạy",
    "Ngã tư · dừng non",
    "Đổi y cuối thành 40, xe dừng trước cổng."
  ],
  "S035": [
    "Thỏ từng bước kéo cờ theo x thật",
    "Chỉ chuyền khi hai bạn gặp ở x=0, từ chối lúc còn xa",
    "Rùa chạy 4 bước và đưa cờ về đích, không chuyền lần hai",
    "Tiếp sức · cho chuyền sớm",
    "Đảo điều kiện khoảng cách để thấy cờ rời Thỏ sớm."
  ],
  "S045": [
    "Ba hoa có mã khác nhau thực sự nhận bấm",
    "Giải mã số cánh và màu thành bước/hướng; không ra ngoài vùng",
    "Ong vẽ đường và lưu đúng từng lệnh, báo vị trí cuối",
    "Bản đồ mật · sai đơn vị bước",
    "Bỏ nhân 30 sẽ không tới đúng kho mật."
  ],
  "S063": [
    "Rèm nằm trước hai bạn và che khuất lúc bắt đầu",
    "Kéo rèm ngang thật, hé bên tùy hướng kéo",
    "Kéo hết nhìn được Thỏ/Cáo; bấm bạn để xác nhận",
    "Ai sau rèm · không theo chuột",
    "Đặt x bằng 0 thì rèm không mở."
  ],
  "S069": [
    "Tay chuột thay đổi vị trí bạn nhỏ theo thời gian",
    "Mầm đổi kích thước theo khoảng cách thật",
    "Hoa khép/nở đồng bộ, cả khi rời tay",
    "Mầm xấu hổ · cảm biến ngược",
    "Đảo nhỏ hơn thành lớn hơn."
  ],
  "S076": [
    "Lá thư đổi được câu hỏi thật, không mã hóa cứng từ cuối",
    "Dò từng ký tự từ cuối đến dấu cách, ghép đúng thứ tự",
    "Lời đáp bắt đầu bằng từ cuối tương ứng cả ba câu",
    "Bạn trả lời · ghép ngược",
    "Đảo vị trí hai phần kết hợp khiến từ bị đảo."
  ],
  "S085": [
    "Chia nước bằng bấm từng luống, không âm",
    "So ngưỡng 3 và 2 riêng, đổi hình theo phần nhận",
    "Ong đếm đúng luống khát khi hết 6 giọt",
    "Vườn khát · ngưỡng ngược",
    "Đảo điều kiện Mầm, cây đủ nước vẫn héo."
  ],
  "S095": [
    "Lập được lịch 3 vai và thời lượng độc lập",
    "Duyệt đúng thứ tự, chỉ vai đúng vào sân và chờ đủ giây",
    "Lịch đã diễn ghi tên vai cùng tổng giây tích lũy",
    "Đạo diễn nhí · bỏ thời lượng",
    "Luôn đặt Chờ=1 nên lịch sai."
  ],
  "S113": [
    "Giữ chuột để Ong lên từng mức",
    "Thả chuột thì dừng; giới hạn tối đa 3 mức",
    "Biến Mức hiển thị tín hiệu trực quan, cờ xanh đặt lại",
    "Cao độ · hướng ngược",
    "Đổi tăng y thành giảm y."
  ],
  "S119": [
    "Mây khởi động giọt thật, không tự chạy",
    "Giọt rơi tới y=-65 mới ghi một lượt",
    "Cá và Nốt nhạc báo tín hiệu hình sau va chạm",
    "Mưa · chạm non",
    "Đổi điểm cuối thành -25."
  ],
  "S126": [
    "Hai nút tạo chuỗi tín hiệu thật",
    "Thêm từng ký tự, dừng đúng ba",
    "So đúng NDN thì thuyền mới đi, sai hoặc thiếu không đi",
    "Mã · đối chiếu nhầm",
    "Đổi mã chuẩn thành DNN."
  ],
  "S135": [
    "Ba mức khoảng cách điều khiển mốc thật",
    "Tín hiệu đáp chỉ sau đủ số nửa giây",
    "Mức đáp 75/50/25 theo khoảng cách, báo trực quan",
    "Tiếng vọng · không giảm mức",
    "Luôn đặt mức đáp bằng 100."
  ],
  "S145": [
    "Tạo hai dãy theo vị trí đổi, trình chiếu từng ký hiệu",
    "So từng phần tử để tìm duy nhất vị trí khác",
    "Chọn rồi đối chiếu đúng/sai, có bằng chứng hai dãy",
    "Tìm khác · luôn chọn vị trí 1",
    "Thay điều kiện bằng chọn=1, thử đổi vị trí."
  ],
  "S163": [
    "Bắt đầu ở chân cột, cờ xanh xóa",
    "Giữ chuột vẽ nét đứng, thả nhấc bút",
    "Tay lệch x vẫn đi cùng cột tới cờ",
    "Nét đứng · lệch x",
    "Dùng tọa độ x chuột sẽ tạo nét xiên."
  ],
  "S170": [
    "Kéo được tay quạt để điều khiển góc",
    "Bốn nan chung đúng một gốc",
    "Góc tăng đều theo số đo thực; nan cuối đúng hướng tay",
    "Quạt · không chia góc",
    "Quay cả Góc sau mỗi nan thay vì chia 3."
  ],
  "S176": [
    "Chọn được ba độ rộng thực",
    "Vẽ ngang, tính Rộng/2 và quay lại giữa",
    "Thân T thẳng xuống từ đúng trung điểm",
    "Chữ T · sai trung điểm",
    "Quay về hết chiều rộng thay vì một nửa."
  ],
  "S185": [
    "Chạm một trong sáu dấu Hoa giữa cạnh thực",
    "Ghi điểm và hướng đầu cạnh trong vòng lặp",
    "Vẽ lục giác bên kia cùng cạnh, đúng hình và đúng điểm cuối",
    "Lục giác · khác chiều dài",
    "Đổi chiều dài cạnh lục giác đầu thành 40, hai ô không cùng cạnh."
  ],
  "S195": [
    "Chọn bước và mẫu viền độc lập",
    "Tính số đoạn nguyên và dư, lặp đúng bốn cạnh",
    "Quay góc đúng, khép kín, ghi dư từng cạnh",
    "Viền · bỏ phần dư",
    "Bỏ phần dư khiến đường không khép chính xác."
  ]
});
