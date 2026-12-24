# D tiếp quản Kho Scratch — đợt 2B, checkpoint 1
Ngày 24/12/2026. Tú giao D tiếp tục đủ 500, chia từng lô 50, M làm đồ họa. Không tự gộp. Nền PR #60 `4d1de2d2b8ff535c51d0fac12a040d47995b93c1`, đã đưa bản sửa 5 bài từ PR #61 `1141166fba77ab5453ae146933d04bff03a5719c` vào bản làm việc bằng cherry-pick. Main giữ nguyên 100 bài chính thức.

## Đã sửa và kiểm 10/50 bài 2B (nhóm 1,2)
| Mã | Cơ chế đã sửa | Khối |
|---|---|---:|
| S012 | Kéo ngang Chim sẻ; Bướm đối xứng qua trục, cùng độ cao | 15 |
| S018 | Bấm đúng cổng; hai bạn ra hai mép, bạn cuối ra mới khép | 24 |
| S025 | Chọn trái/phải, bóng chạy chéo, chạm tường đổi chiều ngang, đón bóng | 41 |
| S034 | Chọn 3 phố cấm, xe lùi tới ngã trước, lướt đường vòng | 54 |
| S044 | Kéo riêng ba đỉnh, lấy tọa độ thật, vẽ hai tam giác đối xứng tâm | 109 |
| S062 | Bấm sách, hiện hai chữ theo thứ tự, có khoảng chờ | 13 |
| S068 | Chọn hai lời, gửi lời, chỉ nhận trách nhiệm mới đổi dáng làm hòa | 25 |
| S075 | Kéo đèn hai chiều, mảng tranh chỉ hiện trong bán kính, Cú tới đúng tâm | 29 |
| S084 | Chọn 3 khách, tra giờ, ghép tên và giờ, thư đến người nhận xác nhận | 58 |
| S094 | Chọn nhân vật/kết truyện độc lập; lọc hai lần, lọc lại không cộng dồn | 80 |

## Kiểm chứng độc lập
- Generator tái tạo, vật thể `node vat-the.cjs --check` đạt. Không sửa 40 bài 2B còn lại, 45 bài 2A đã ổn, 100 bài main hoặc kế hoạch mã/đồ họa.
- 10 bài/254 điều kiện VM, bản hoàn chỉnh, bản tìm lỗi và bản sửa lại đạt; 10 lỗi cài sẵn lộ. Hồi quy 200/200 VM, 248 lỗi cài sẵn lộ, `weak/repeated/quiet/failed` rỗng.
- Scratch GUI 5.3.0/Chromium: 10/10 bài thật, mỗi bài các tình huống theo `round.gestures` và bản lỗi. S062 kiểm lời “Tin” xuất hiện trước “Tin học”; S044 điều khiển 3 đỉnh bằng chuột, không gán tọa độ trực tiếp. Ảnh đầu/giữa/kết quả/lỗi đã lưu trên máy kiểm. Chưa thử thiết bị chạm vật lý.
- Phiếu Chromium nhóm 1–2 sáng/tối: 80 trang A4 lô cũ + 80 trang A4 đợt 2 (2A/2B) đạt số trang, nội dung, mép chữ và độ đen. S044, S094 có bố cục phiếu GV gọn riêng để giữ 1 trang A4, không thay phiếu khác. Chưa thử WebKitGTK hoặc máy in thật.
- Hồi quy không giảm giới hạn 5 mức; giữ 3 bản SB3. Chưa coi 50 bài 2B hoàn chỉnh, chưa kiểm 3 ca ráp từ cảnh mẫu toàn lô (làm khi hoàn tất 50). Chưa nghiệm thu đồ họa M.

## Tiếp tục
Nhóm 3–4: S112 S118 S125 S134 S144 S162 S169 S175 S184 S194. Rà đúng KE_HOACH_500.md, giữ các chuỗi âm thanh có sẵn (không tạo nhạc mới), làm điều khiển chọn/thử thật và các bài vẽ/drag thực sự. Tiếp theo nhóm 5–6,7–8,9–10. Mỗi 10 bài commit/push nhánh D; đủ 50 mới mở PR sẵn sàng sau kiểm thử đầy đủ. Main chưa đổi. Không tự gộp.
