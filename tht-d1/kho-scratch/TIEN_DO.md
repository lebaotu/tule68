# Kho Scratch • Đợt 100 dự án

Nhánh codex/kho-scratch, PR #52. Chỉ làm 100 dự án. Mười mẫu giữ nguyên bản hoàn chỉnh.

| Mã | Dự án | Nhóm |
| --- | --- | --- |
| S001 | Tàu qua đảo | 1 |
| S051 | Mầm cây thức giấc | 2 |
| S101 | Tiếng chuông đôi | 3 |
| S151 | Đường đua hình vuông | 4 |
| S201 | Quầy bán cam | 5 |
| S251 | Đèn báo nhiệt | 6 |
| S301 | Hứng sao rơi | 7 |
| S351 | Săn ngọc hai tầng | 8 |
| S401 | Một ngày bên biển | 9 |
| S451 | Trạm phân loại | 10 |


## Mở và kiểm tra

Giữ nguyên cấu trúc kho để trang đọc được logo và phông ở thư mục assets của D1. Mở index.html trực tiếp, chọn một thẻ, tải tệp rồi mở trong Scratch 3. Chọn nhóm trên trang chính để tải cả hai phiên bản trong một ZIP. Khi chiếu, dùng phím trái, phải và Esc hoặc các nút trên màn hình.

Chạy trong thư mục này với Node.js 24, cài công cụ bằng `npm install --no-package-lock` rồi chạy `npm test`. Mỗi dòng cho một mã có ba nhóm kết quả theo thứ tự hoàn chỉnh, tìm lỗi, đã sửa. Mỗi bản tìm lỗi phải có ít nhất một giá trị false.

Kiểm từng lô trên toàn bộ mã đã thêm. Mỗi bài chạy ba lần bằng scratch-vm với phím, chuột và đồng hồ giả lập. Kiểm bản đúng, bản có lỗi phải trượt và bản sửa phải đạt. Dùng mô phỏng cảm biến giao nhau, kích thước, nét vẽ và âm thanh. Chưa thử Scratch trên máy thật.

## Nhật ký

- Lô 1 · 28/100 đã kiểm đạt, không còn lỗi kiểm tự động. Lô 2 thêm 18 bài, mỗi nhóm 1–2 bài. Mã mới gồm S002 S003 S052 S053 S102 S103 S152 S153 S202 S203 S252 S253 S302 S303 S352 S353 S402 S452.

- Lô 2 · 46/100 đã kiểm đạt, không còn lỗi kiểm tự động. Lô 3 bổ sung 18 bài, ưu tiên các nhóm chưa đủ 5 bài. Mã mới gồm S004 S005 S054 S055 S104 S105 S154 S155 S204 S205 S254 S255 S304 S354 S403 S404 S453 S454.

- Lô 3 · 64/100 đã kiểm đạt, không còn lỗi kiểm tự động. Lô 4 thêm 18 bài, mỗi nhóm 1–2 bài. Mã mới gồm S006 S007 S056 S057 S106 S107 S156 S157 S206 S256 S305 S306 S355 S356 S405 S406 S455 S456.

- Lô 4 · 82/100 đã kiểm đạt, không còn lỗi kiểm tự động. Lô cuối thêm S010, S060 và hai mã còn lại mỗi nhóm 3 đến 10. Mã mới gồm S008 S009 S058 S059 S108 S158 S207 S208 S257 S258 S307 S308 S357 S358 S407 S408 S457 S458.

Đối chiếu 10 mẫu với 34ab4e1 cho kết quả giống nhau từng byte ở project.json và từng tài nguyên giải nén. Chromium ngoại tuyến đã thử 100 trang chi tiết ở chiều rộng 390 px, 100 phiếu A4 một trang, ZIP của nhóm 3 và ZIP toàn kho 200 tệp. Ảnh ở review/ là ảnh chụp kích thước mô phỏng. Chưa thử iPhone, iPad, MacBook, máy phòng Tin, loa hay máy in thật.

- Lô 5 · 100/100 đã kiểm đạt, không còn lỗi kiểm tự động. Đã đủ 10 bài mỗi nhóm, dừng ở 100 và chờ thầy duyệt. Mã mới gồm S010 S060 S109 S110 S159 S160 S209 S210 S259 S260 S309 S310 S359 S360 S409 S410 S459 S460.
