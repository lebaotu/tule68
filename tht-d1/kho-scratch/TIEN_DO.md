# Kho Scratch • Chặng 1

Nhánh `codex/kho-scratch`. Dừng để thầy duyệt PR. Chưa làm Chặng 2.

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

Mỗi nhóm giữ một dải 50 mã. Sau khi thầy nhắn “mẫu đạt, chạy hết”, lô tiếp theo dự kiến S002–S026. Bổ sung dữ liệu và phép kiểm riêng cho từng mã. Không đánh lại số các mẫu trên.

## Mở và kiểm tra

Giữ nguyên cấu trúc kho để trang đọc được logo và phông ở thư mục assets của D1. Mở index.html trực tiếp, chọn một thẻ, tải tệp rồi mở trong Scratch 3. Chọn nhóm trên trang chính để tải cả hai phiên bản trong một ZIP. Khi chiếu, dùng phím trái, phải và Esc hoặc các nút trên màn hình.

Chạy trong thư mục này với Node.js 24, cài công cụ bằng `npm install --no-package-lock` rồi chạy `npm test`. Mỗi dòng cho một mã có ba nhóm kết quả theo thứ tự hoàn chỉnh, tìm lỗi, đã sửa. Mỗi bản tìm lỗi phải có ít nhất một giá trị false.

- Đã chạy 30 lượt bằng scratch-vm 5.0.300. Cả 10 bản hoàn chỉnh đạt, 10 bản lỗi nạp được và sai như dự kiến, 10 bản sửa đúng một giá trị đạt lại. Dùng phím hoặc chuột giả lập và đồng hồ ảo. Đã kiểm cả lượt hết giờ của S351.
- Đã kiểm CRC, mã băm tài nguyên, tham chiếu biến và danh sách, liên kết khối, độ phủ các bước, từ cấm nguyên từ và một số lỗi chính tả thường gặp. Không có cặp nào đạt ngưỡng giống 80% tính theo khoảng cách chỉnh sửa trên chuỗi mã khối và tên đầu vào.
- Đã mở bằng file:// trong Chromium kiểm thử ngoại tuyến. Đã thử tìm không dấu, lọc nhóm, tải riêng, tải nhóm, ZIP toàn kho 20 tệp, các thẻ chi tiết, ẩn và hiện đáp án, chiếu từng bước và xuất 10 phiếu PDF, mỗi phiếu một trang A4.
- Chưa phát hiện lỗi còn lại trong các phép kiểm đã chạy. VM không có bộ dựng hình và phát âm thật. Cảnh báo thiếu bộ dựng hình khi nạp trong Node là dự kiến. Phép kiểm ghi nhận lệnh phát âm, nét bút và dùng kích thước trang phục mô phỏng. Chưa kiểm trong ứng dụng Scratch thực, chưa nghe loa thật, chưa in giấy, chưa thử trên iPhone, iPad, MacBook hoặc máy phòng Tin thực tế.
