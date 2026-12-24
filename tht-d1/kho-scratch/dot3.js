// Bài mới đợt 3+; tài nguyên tạm chờ M duyệt.
const newStandIns = {"@rem":{"w":164,"h":136,"dir":"dot-3","poses":["<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"164\" height=\"136\" viewBox=\"0 0 164 136\"><rect x=\"1\" y=\"1\" width=\"162\" height=\"134\" rx=\"4\" fill=\"#b25266\" stroke=\"#54283b\" stroke-width=\"2\"/><path d=\"M28 4v128M55 4v128M82 4v128M109 4v128M136 4v128\" stroke=\"#813d51\" stroke-width=\"3\"/></svg>","<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"164\" height=\"136\" viewBox=\"0 0 164 136\"><rect x=\"1\" y=\"1\" width=\"162\" height=\"134\" rx=\"4\" fill=\"#d3a6b0\" stroke=\"#54283b\" stroke-width=\"2\"/><path d=\"M28 4v128M55 4v128M82 4v128M109 4v128M136 4v128\" stroke=\"#aa7885\" stroke-width=\"3\"/></svg>"]}};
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
  ]
});
