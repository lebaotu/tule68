# Đợt 3A · Checkpoint 1 (10/50)

Nền ứng viên: e3be2b242d1a351f2ff55b4e7c6fbd246d752b63 (200 bài gồm 100 chính thức và 100 chờ duyệt). Không gộp main. Số nhóm, mức, mã, mục tiêu của kế hoạch giữ nguyên; bổ sung vai phụ thực hiện nhiệm vụ ở S035, S045, S095 theo chuẩn số vai của mức 4–5, giữ vai chính.

## Phân bổ 300 bài chưa có

[PHAN_BO_300.json](PHAN_BO_300.json) chia đúng 300 mã chưa có thành 6 lô, 50/lô, 5 bài mỗi nhóm trong từng lô. Không thay cấp độ để ép cân bằng; tổng mức còn lại 56/51/68/69/56.

| Lô | Mức 1 | Mức 2 | Mức 3 | Mức 4 | Mức 5 |
|---|---:|---:|---:|---:|---:|
| 3A | 10 | 10 | 10 | 10 | 10 |
| 3B | 9 | 8 | 12 | 12 | 9 |
| 4A | 9 | 9 | 11 | 12 | 9 |
| 4B | 10 | 8 | 11 | 12 | 9 |
| 5A | 9 | 8 | 12 | 11 | 10 |
| 5B | 9 | 8 | 12 | 12 | 9 |

## Cơ chế thực

| Mã | Khối | Cơ chế / ca đối chứng |
|---|---:|---|
| S013 | 15 | Bướm chuyển hoa trái/phải; Ong hướng về đúng đối tượng rồi lướt tới hoa cả hai phía. |
| S019 | 28 | Kéo mốc dưới sân, Rùa ra hiệu Thỏ vẽ đoạn ngang tới mốc và quay góc vuông, y cuối cố định. |
| S026 | 39 | Rô-bốt đổi cổng; xe lướt qua tâm, vẽ đường rẽ sang đúng bên, đến cổng đúng vị trí. |
| S035 | 54 | Thỏ tiến từng bước, cờ theo x; từ chối chuyền sớm, Rùa hạ xuống cùng tâm rồi chạy tiếp, khóa lượt đã xong. |
| S045 | 83 | Bấm ba hoa (bản sao), đọc số cánh/màu, kiểm biên, vẽ đường, ghi lệnh và tọa độ kho mật; không ghi lệnh vượt vùng. |
| S063 | 14 | Rèm phía trước hai nhân vật; giữ/kéo thật để hé từng bên hoặc mở hẳn; bấm bạn xác nhận. |
| S069 | 23 | Chuột ở gần/xa làm mầm co/vươn, hoa đổi dáng đúng cảm biến liên tục. |
| S076 | 36 | Chọn câu hỏi; dò ký tự từ cuối về dấu cách, ghép từ đúng thứ tự để đáp — không gán sẵn từ cuối. |
| S085 | 66 | Chia 6 giọt từng lượt vào hai luống, ngưỡng riêng 3/2, kiểm nước không âm và báo luống khát. |
| S095 | 83 | Xếp 3 vai A/B với thời lượng 1–3 giây, chạy theo lịch, mỗi vai diễn và đợi thật; ghi thời gian tích lũy. |

## Tái tạo và tài nguyên

`node tools/xay-dot3.js` đọc các mô-đun `tools/dot[3-5][ab]-lessons.cjs`, kế hoạch và phân bổ; kiểm ngân sách khối, mã không trùng, ca kiểm và tạo dữ liệu/catalog riêng. 200 data và 200 frame cũ không đổi. Không tạo nhạc/âm thanh; các bài chạy không cần loa. [Bảng vật thể tạm Đợt 3](../../../do-hoa/BANG_VAT_THE_TAM_DOT_3.md) ghi kích thước/tâm/vùng chạm Rèm và hoa/giọt nước dùng lại, chưa nghiệm thu đồ họa.

## Kiểm thử checkpoint

- `node vat-the.cjs --check`: đạt. `node test.cjs`: 210/210 dự án, 2.625 điều kiện, 258 lỗi cài sẵn bộc lộ; riêng 10 bài mới 149 điều kiện, 10 lỗi. Không có weak/repeated/quiet/failed. Cảnh mẫu, bản đầy đủ, bản tìm lỗi kiểm cùng VM và đối chiếu khối dựng. 200 frame cũ so sánh nội dung giống hoàn toàn.
- Scratch GUI: 33 ca đúng/đối chứng cho 10 bài và 10 ca bản lỗi khác kết quả đúng; tương tác qua chuột trên sân khấu, không gán trực tiếp dữ liệu. Đã xem ảnh kết quả, sửa bố cục S013/S026/S045/S063/S076 rồi chạy lại từng ca. S045 bấm vào các bản sao riêng; S019 vẽ góc thực; S063 rèm thật che/hé; S085 phân nước và đổi dáng cây.
- Chromium: 200 trang A4 nhóm 1–2, gồm 80 trang 100 bài nền (hai nhóm), 80 trang Đợt 2 (hai nhóm) và 40 trang 10 mới, phiếu HS/GV ở cả sáng/tối; kiểm đúng mã, khổ, chữ trong biên, nội dung/không tràn. Các nút lọc đợt 3, tìm kiếm/danh mục, tải ZIP 3 biến thể riêng 10 mã mới đạt. Không hạ ngưỡng kiểm.
- Chưa thử WebKitGTK, máy phòng Tin, bản in vật lý; chưa nghiệm thu đồ họa M. Dựng lại cảnh mẫu thao tác Blockly trực tiếp 3 bài đại diện sẽ thực hiện lúc đủ 50 bài, trước mở lô tiếp.

Kiểm bổ sung S095: thu dấu thời gian thực lúc vai bước vào/ra giữa sân trong Scratch GUI, theo đúng thứ tự. Lịch A–B–A (1,2,2 giây): 1.02/2.01/2.01 giây; B–B–A (1,1,1): 1.03/1.02/1.02; B–A–B (3,3,1): 3.00/3.00/1.02. Ca chưa đủ 3 cảnh không chạy, bản lỗi thời lượng không qua ca đúng.

# Checkpoint 2 · 20/50 (nhóm 3 và 4)

Nền ứng viên: `6caab90ce74ebd8fd45d4e8bc86847f8007da89e`. Giữ nguyên 210 bài trước. Các mã nhóm 3 dùng tín hiệu nhìn được (mức, vị trí, ký hiệu, thời gian chờ) thay vì tạo âm thanh, theo yêu cầu phòng Tin. Nhóm 4 dùng Pen Scratch thực. Không tự gộp main.

| Mã | Khối | Cơ chế và kiểm đối chứng |
|---|---:|---|
| S113 | 14 | Giữ chuột vùng gốc trái, Ong lên từng mức; thả sau mức 1 giữ y=-20, giữ tới mức 3 dừng y=40, không giữ/giữ vùng phải không tiến. |
| S119 | 28 | Bấm Mây, giọt lướt thật đến y=-65 mới ghi lượt và phát tín hiệu hình; đang rơi chưa ghi, hai lần rơi ghi đúng hai. |
| S126 | 38 | Bấm Chuông/Phao nhập N/D; nối từng ký tự, đủ NDN mới cho thuyền đi, sai/thiếu đứng lại; bấm thuyền đặt lại. |
| S135 | 52 | Chọn xa 1/2/3, mốc dịch thật; Đồng hồ đếm từng nửa giây, Cú đáp sau 0.5/1/1.5 giây với mức 75/50/25; đặt lại tín hiệu trước lần hai. |
| S145 | 77 | Hai dãy 4 ký hiệu, đúng một vị trí đổi thành D; duyệt từng phần tử để tìm chỗ khác. Chọn đúng/sai, chưa xem thì chưa xét. Danh sách hiện đủ 9 hàng và lời báo không bị che. |
| S163 | 14 | Kéo thật từ chân tới cờ: Bút giữ x=0, lấy y chuột; cả tay lệch ngang vẫn vẽ đứng. Kiểm độ dài 190/115, biên x/y; không dựa vào số frame chuột. |
| S170 | 28 | Kéo tay quạt, tính Góc=x/2, vẽ 4 nan cùng gốc, chia 3 khoảng; kiểm 15°/30°/60° và 4 nét. |
| S176 | 34 | Chọn rộng 80/120/160, vẽ ngang rồi quay đúng nửa chiều dài, thân T ở x=-60/-40/-20. |
| S185 | 63 | Cờ xanh vẽ lục giác 45; sáu bản sao Hoa nằm giữa từng cạnh, bấm trực tiếp cạnh. Đọc hướng bản sao, xác định cạnh, đảo hướng và dựng ô bên kia. Kiểm ba cạnh, không chọn chỉ có một ô; đo 270/540 độ dài nét, biên đúng. |
| S195 | 68 | Chọn bước 30/40/50 và 2 mẫu nhô, chia 160 lấy phần nguyên/dư, lặp mô-típ bốn cạnh rồi xoay đúng góc. Kiểm khép kín, dư 10/0/10, 64/48/40 nét và tổng độ dài đường vẽ. |

Mây ở tệp mới Đợt 3 (120×70, tâm60,35); giữ nguyên tệp Phao, Rèm, Hoa và Giọt nước trước đó. S185 dùng sáu bản Flower cùng một tài nguyên, không thêm minh họa chưa duyệt. [Bảng bàn giao hình tạm](../../../do-hoa/BANG_VAT_THE_TAM_DOT_3.md).

## Kiểm thử checkpoint 2

- `node vat-the.cjs --check` và `node test.cjs` (không ghi khung): exit 0; 220/220 bài, 2.792 điều kiện, 268 lỗi cài sẵn bộc lộ; riêng 10 mới 167 điều kiện, 10 lỗi. Weak/repeated/quiet/failed đều rỗng. 210 tệp data trước không bị sửa; 210 mục frame trước khớp nội dung, thêm 10 mục.
- GUI Chromium Scratch GUI 5.3.0: 38 ca đúng/đối chứng và 10 ca bản lỗi từ chương trình thực trên sân khấu; dùng kéo, giữ/thả, bấm, chờ thật và điểm chạm bản sao. Đã xem ảnh kết quả cả mười bài. S163 sửa điểm chân cờ để nối thật với nét, kiểm độ dài thay số frame (GUI phát nhiều sự kiện hơn VM); S145 sửa bố cục để đủ 9 hàng và lời báo; S185 chọn cạnh bằng sáu bản sao; S195 thu gọn monitor, kiểm đủ 4 hàng, kết quả viền không bị che. Các ca sửa đã chạy lại.
- Chromium `PRINT_GROUPS=2,3 EXPECTED_DOT_COUNT=100 EXPECTED_EXTRA_COUNTS='{"3":20}' python3 tests/print.py chromium`: exit 0, 200 trang (80 nền, 80 đợt 2, 40 đợt 3; HS/GV sáng/tối). S145 từng tràn một dòng, đã rút gọn logic, kiểm lại đủ đúng 10 trang/nhóm/biến thể. Ba ZIP của phạm vi Đợt 3, lọc, tìm kiếm, tải lẻ và bố cục 390px đạt; không hạ tiêu chuẩn.
- WebKitGTK, máy phòng Tin và bản in vật lý chưa thử; đồ họa M chưa nghiệm thu. Dựng mẫu Blockly độc lập 3 bài và kiểm toàn lô phiếu thực hiện khi đủ 50. Không gộp main.
