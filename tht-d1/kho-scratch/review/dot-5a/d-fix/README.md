# Đợt 5A — checkpoint 1, 10/50 (25/12/2026)

Căn cứ bản 400 chính thức: `db07919a59f423a5b2a2fe6fbe6d77865eeac930`. Chỉ sửa Kho Scratch. Chưa phát hành 410; chờ đủ 50 bài đợt 5A và nghiệm thu toàn bộ.

| Mã | Cơ chế kiểm thực | Ca đúng/đối chứng GUI | Bản lỗi |
|---|---|---:|---:|
| S030 | Chọn 1/2/3 bến; xe lướt 100 bước mỗi chặng, ghi số bến đã ghé và dừng chính xác | 4 | 1 |
| S031 | Kéo phao, hai bến cố định; đo khoảng cách bằng cảm biến Scratch, vẽ hai đoạn Pen; 300/340/392, xóa nét cũ | 4 | 1 |
| S032 | Lá trôi 40 bước mỗi nhịp; chọn nhịp nhảy thực, đo sai lệch ở nhịp tiếp; không nhận khi chưa trôi | 4 | 1 |
| S040 | Hai độ trễ 0,3/0,6 giây; quan sát trực tiếp lần nhô A/B/C và khoảng thời gian tối thiểu giữa các lần; lặp lại, cả ba hạ về | 3 | 1 |
| S047 | Ba phao đổi mũi tên độc lập, thuyền thật theo tọa độ, ghi điểm ghé, phân biệt thoát và lặp ở A/B | 4 | 1 |
| S080 | Bong bóng đổi vai người kể, hai nhân vật đổi vị trí, chỉ người kể hiện lời; trở lại vai ban đầu | 4 | 1 |
| S081 | Ba lựa chọn hành lý dẫn tới ba bến thật; nhật ký không mang theo lượt trước | 4 | 1 |
| S082 | Giữ tay, nhả và giữ tiếp; hiệu ứng mờ thật Chim/Bướm, bước 2/4 ghi đúng thứ tự | 4 | 1 |
| S098 | Kéo và kẹp vị trí người xem ±70; gần dịch gấp đôi xa, đo khoảng cách; kiểm thứ tự lớp thực qua renderer và VM | 4 | 1 |
| S099 | Cỡ bóng nghịch với khoảng cách, mẫu 60/70/105 độc lập, kéo đèn thật, bóng/viền cùng hình, mở khi sai ≤1 | 4 | 1 |

- **39 ca đúng/đối chứng thực trên scratch-gui 5.3.0 Chromium + 10 lỗi cố ý lộ.** Test dùng click, kéo, giữ và đọc trạng thái/renderer; không đặt trực tiếp biến hoặc đáp án. Log cuối: S030 `d5a-cp1-gui-0`; S099 `d5a-cp1-gui-2`; S098 `d5a-cp1-gui-r1`; S080 `d5a-cp1-gui-r2`; S032/S040/S082 `d5a-cp1-gui-r3`; S031/S047/S081 `d5a-cp1-gui-r4`. Không tính lượt thử trung gian đã sửa. Đã xem đủ 20 cảnh bắt đầu/kết quả, sửa che thẻ, lời thoại, bảng biến; nhật ký vẫn có thể cuộn khi dài.
- **410 bài VM hồi quy, 6.068 điều kiện, 458 lỗi cố ý lộ**, thêm 201 điều kiện. Không weak/repeated/quiet/failed. `d5a-cp1-full-final`. 400 data cũ nguyên byte, 400 frame JSON cũ không đổi; `node vat-the.cjs --check` đạt. Thêm khối lớp `looks_gotofrontback` và dịch đúng nhãn cho S098; không thay hành vi khối cũ.
- **360 trang A4** (80 nền, 80 đợt 2, 80 đợt 3, 80 đợt 4, 40 đợt 5) nhóm 1/2; 20 PDF, 20 trang HS/GV mới trong mỗi giao diện sáng/tối, xem trực quan đủ 40 trang; filter/ZIP/vùng in đạt. Log `d5a-cp1-print-final`. Không âm thanh; 31 SVG tạm riêng theo manifest, chưa nghiệm thu đồ họa.
- Giới hạn: chưa WebKitGTK, Windows phòng Tin, in giấy và rebuild độc lập cảnh mẫu của cả đợt 5A (thực hiện khi đủ 50 bài).
- Mốc kế tiếp 5A nhóm 3/4: S122 S123 S137 S138 S139 S171 S190 S191 S192 S198; giữ nguyên 410 bài đã kiểm.
