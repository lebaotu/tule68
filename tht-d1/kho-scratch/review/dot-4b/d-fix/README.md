# Đợt 4B — kiểm định kỹ thuật D

Cơ sở: main 55e5140c9d14cfbd953118a96bc4c9138edbb80c (350 bài đã phát hành). Phân bổ giữ đúng PHAN_BO_300.json, không phát hành lô dở. Hình vật thể tạm, M chưa duyệt đồ họa.

## Checkpoint 1 — 25/12/2026, 10/50 (nhóm 1–2)

| Mã | Cơ chế | GUI đúng/đối chứng | Lỗi cố ý |
|---|---|---:|---:|
| S021 | Chọn chiều ±30; 12/24 điểm thật trên đường tròn bán kính 80, không chồng lượt; hoa sáng | 3 | 1 |
| S022 | Chờ xe tới x=170 rồi mới sang, ghi x xe tại lúc bắt đầu bước; bấm lại giữa lượt không bỏ chờ | 3 | 1 |
| S023 | Kéo Cá đặt độ trôi -10/0/+10, chèo 4 nhịp cộng độ trôi, phao đánh dấu cột tới | 3 | 1 |
| S028 | Hai vật tới giao điểm cùng thời điểm (chênh đo 0 ms), đi chéo đổi làn ở độ cao 85/40 | 3 | 1 |
| S029 | Chọn ba hoa theo thứ tự bất kỳ, tránh chọn lặp, cộng khoảng cách thực, nét tam giác khép về hoa đầu; xóa lượt | 4 | 1 |
| S064 | Cá lặn thật, đổi nền mặt biển sang đáy biển rồi trở về bằng phao | 3 | 1 |
| S065 | Vé lật hai mặt thật và chọn hai nền khác nhau | 3 | 1 |
| S070 | Đêm–lời kể–bình minh, sách mở/khép; bấm kép không hủy lượt | 3 | 1 |
| S079 | Kéo mặt nạ, đo khoảng cách 35, đổi trang phục/lời thoại rồi tháo; không cần loa | 3 | 1 |
| S092 | Đại từ chỉ nhận sau đúng một tên, chặn mơ hồ và trùng; thư mở khi đủ câu | 4 | 1 |

- 32 ca tương tác đúng/đối chứng trong scratch-gui 5.3.0 Chromium, 10/10 bản lỗi thật bị phát hiện.
- 10 bài VM mới: 126 điều kiện. Hồi quy toàn kho: 360 bài, 5.019 điều kiện, 408 lỗi cố ý lộ; không weak/repeated/quiet/failed. `node vat-the.cjs --check` đạt. 350 tệp data cũ không đổi, 350 frame JSON cũ khớp chính xác.
- 320 trang A4 Chromium nhóm 1–2 (80 nền, 80 đợt 2, 80 đợt 3, 80 đợt 4), gồm HS/GV sáng/tối, no undefined, bộ lọc và ZIP 3 biến thể kiểm đạt. Đã xem đủ 20 trang HS/GV của 10 mã mới cả hai giao diện, kiểm ảnh sân khấu; vị trí S022/S023 và nét/cast S029 đã chỉnh rồi chạy lại.
- Thêm hỗ trợ nền thứ hai có tài nguyên riêng cho S064/S065 và tải offline; hành vi nền cũ giữ nguyên. Tài nguyên tạm 7 SVG theo manifest `do-hoa/BANG_VAT_THE_TAM_DOT_3.md`. Không thêm âm thanh.
- Các ca GUI sau chỉnh cuối: S021/S028/S064/S065/S070/S079/S092 trong d4b-gui-final; S022/S023 trong d4b-gui-vis; S029 trong d4b-gui29. Full VM d4b-cp1-full-final, print d4b-cp1-print-final. Tệp log/ảnh là dữ liệu kiểm thử tại môi trường thực thi, không đưa ảnh/log trung gian lên main.
- Giới hạn: chưa WebKitGTK, Windows phòng Tin hay máy in thật; không phải nghiệm thu đồ họa. Main vẫn 350 chính thức; tiếp 40 bài 4B, nghiệm thu toàn lô rồi phát hành 400.
