# Đợt 5B — nghiệm thu kỹ thuật riêng
Mục tiêu cuối: đủ 500 bài, chưa phải duyệt nội dung sư phạm toàn kho. Giữ 450 bài đang công khai; mỗi mã có 3 SB3 và phiếu HS/GV. Các góp ý tổng thể/đồ họa của thầy và M được gom vào đợt rà soát sau 500, không phân tán sửa nhỏ trong lúc xây kho.

## Checkpoint 1 — 10/50 (25/12/2026)
| Mã | Cơ chế kiểm thật | Ca đúng | Lỗi |
|---|---|---:|---:|
| S041 | Chuyền bóng luân phiên, đường chạy vòng sau, đổi sân ở lượt 3; kiểm glide thực | 3 | 1 |
| S042 | Kéo mốc góc, chặn biên; đo bốn cạnh, Pen thực, thời gian theo chu vi và tốc độ | 3 | 1 |
| S048 | Click lá sen trên bảng, không đếm trùng, đánh dấu lá đã rời, bến đủ ba lá, xóa | 4 | 1 |
| S049 | Ba thẻ gió, ba cung nảy, giảm đà, ba dấu Pen, điểm dừng -44/-62/-78 | 3 | 1 |
| S050 | Véc-tơ hướng/độ dài, giới hạn, trở lại bằng véc-tơ đảo thứ tự và đổi dấu; nút Mới thật | 4 | 1 |
| S066 | Kích thước Bướm 30/40/50 theo costume thật, Chim đọc chính kích thước | 3 | 1 |
| S071 | Mặt vui/buồn/ngạc nhiên, lời chào và đáp tương ứng | 3 | 1 |
| S072 | Kéo Cá theo trục y, đo độ sâu và hiệu ứng sáng thật; Rùa đọc ngưỡng | 3 | 1 |
| S073 | Cửa mở, khách xuống xong mới lên, cửa đóng; hook thời gian giữa glide, lỗi đồng thời | 3 | 1 |
| S100 | Gửi A/B, mã thư, hộp thư riêng, chặn sai người và trả trùng; danh sách Chờ thật | 4 | 1 |

- Scratch GUI Chromium, chuột thật; 33 ca đúng + 10 ca lỗi chủ đích. Không gán biến kết quả. S100 chờ animation xong trước thao tác tiếp; S073 đo thứ tự glide thực, lỗi phải có hai glide quá gần nhau. S049/S050 dịch thẻ và nút để tránh monitor che, kiểm lại đúng bản cuối. Log các nhóm `5b1-gui-S041/S048/S066`, `5b1-gui-S100-exact`, `5b1-gui-fix49`, `5b1-gui-fix73`.
- 460 VM hồi quy / 6.883 điều kiện / 508 lỗi chủ đích, weak/repeated/quiet/failed rỗng; `5b1-full-exact`. 450 data cũ không đổi; 450 frame JSON cũ nguyên; 35 SVG tạm mới, không nhạc/âm thanh.
- 400 trang A4 / 20 PDF kiểm sáng/tối, lọc, ZIP, không thừa trang; xem 40 trang mới. Chưa thử WebKitGTK/Windows, giấy in thật, họa sĩ M chưa nghiệm thu. S073 hướng dẫn chờ lượt kết thúc; rà soát tổng thể sau 500 nên thêm kiểm cờ xanh giữa lượt và chặn bấm vé liên tục.
- Chưa phát hành 460. Mốc 500 cần toàn bộ 500 VM, 2000 A4, 50 GUI và 3 cảnh mẫu độc lập rồi kiểm trang công khai.
