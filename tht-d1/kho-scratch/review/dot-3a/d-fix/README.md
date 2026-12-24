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
