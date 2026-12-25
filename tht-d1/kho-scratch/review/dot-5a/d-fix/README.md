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

## Checkpoint 2 — 25/12/2026, 20/50 (nhóm 3–4)

| Mã | Cơ chế kiểm thực | Ca GUI đúng/đối chứng | Bản lỗi |
|---|---|---:|---:|
| S122 | Hai nguồn nhận mưa độc lập, giọt lướt tới đúng x, đếm và sáng riêng, khóa trong lúc rơi | 3 | 1 |
| S123 | Bốn nấc 60 bước, tùy chọn đổi màu ở nhịp 3; hook kiểm thứ tự màu [0,0,80,80] hoặc [0,0,0,0] | 3 | 1 |
| S137 | Kéo ngang, kẹp ±150, mức trái/phải tổng 100, kích cỡ sáng riêng, Nốt nhạc dịch đúng phía | 4 | 1 |
| S138 | 2 giọt thưa, 2/4 giọt dày, 2 thưa; hook ghi nhịp rơi thật và khoảng chờ, lướt mỗi giọt, chạy lại | 3 | 1 |
| S139 | Chọn hai chuỗi số độc lập, khớp biên thì nối 5 số không nhân đôi điểm nối, khác thì báo lỗi | 4 | 1 |
| S171 | Đuôi cờ chữ V lõm 30/60; Pen 5 đoạn thật, chu vi 598,1665/640, thay nét trước | 3 | 1 |
| S190 | 3 lô riêng cao 40/80/120; Pen đường chân trời và đường đất chung, tổng cao và độ dài đúng | 4 | 1 |
| S191 | Bấm 3 điểm trái thật; không nhận trùng; lưu x/y, đọc ngược đổi dấu x, hook đối chiếu đủ 8 đoạn gương; xóa | 4 | 1 |
| S192 | Hàng/cột 2–4 độc lập, tô bằng Pen đúng từng ô giao, kiểm tọa độ thật và 2 đường biên; 12/4/8 ô | 4 | 1 |
| S198 | Lưới 3×3, mã ô từ tọa độ thật, kẹp biên; xây/nối không trùng, chỉ nối ô đã xây; Pen đường chung và hành lang; danh sách Còn cập nhật, xóa | 4 | 1 |

- **36 ca GUI đúng/đối chứng + 10 lỗi**, lũy kế 5A 75 + 20 lỗi. GUI scratch-gui 5.3.0 Chromium với chuột/giữ và đọc thành quả thật, không gán biến kiểm giả. Log cuối: S123 `d5a-cp2-gui-0`; S122/S138/S139/S171 `d5a-cp2-gui-r1`; S137/S191 `d5a-cp2-gui-r2`; S190/S192 `d5a-cp2-gui-r3`; S198 `d5a-cp2-gui-r5`. S198 chia lại hai cột phiếu tại ranh giới câu lệnh, chuyển stack ngắn sang cột trái và kiểm GUI lại.
- **420 VM hồi quy / 6.254 điều kiện / 468 lỗi cố ý lộ**, thêm 186 điều kiện, weak/repeated/quiet/failed rỗng; `d5a-cp2-full-exact`. `vat-the.cjs --check` đạt, 410 data cũ nguyên byte, 410 frame JSON cũ không đổi.
- **360 trang A4** nhóm 3/4 (80 mỗi nền/đợt 2/3/4, 40 đợt 5), 20 PDF, đủ 40 trang HS/GV mới nhìn trực quan ở sáng/tối; không trang thừa/trắng, filter/ZIP/vùng in đạt. Log `d5a-cp2-print-exact`. Xem ảnh bắt đầu/kết quả 20 cảnh và sửa che nút, trùng bảng, kích cỡ, độ tương phản. 31 SVG tạm riêng, giữ nguyên hình cũ; không tạo âm thanh. Chưa nghiệm thu đồ họa, Windows, WebKitGTK, in thật.
- Main giữ 400 chính thức. Tiếp 30 bài, kiểm toàn bộ 450 VM, 1.800 trang A4, 50 GUI và 3 cảnh Blockly độc lập trước phát hành.
