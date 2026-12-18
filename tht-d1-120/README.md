# D1 · THI THỬ 120 PHÚT (15 MẪU ĐÃ DUYỆT + LÔ 1: 47 ĐỀ ROBOT & ĐIỀU PHỐI)

> **Trạng thái:** Đã duyệt 15 mẫu ban đầu; đang gửi **Lô 1 (47 đề mới dòng Robot & điều phối, cộng 3 mẫu là đủ 50 đề: 17 Dễ / 17 Trung bình / 16 Nâng cao)** chờ D rà trước khi bắt đầu dòng nội dung tiếp theo. **Giữ nguyên 100% 15 mẫu đã duyệt và kho 750 đề cũ (`tht-d1/`), chưa công bố trên trang chủ.**

## 1. Phạm vi hiện có (62 đề)
- **Robot & điều phối:** **50 đề** (`17 Dễ`, `17 Trung bình`, `16 Nâng cao`) — gồm 3 mẫu đã duyệt (`E001`, `M001`, `H001`) + 47 đề Lô 1 (`E006..E021`, `M006..M021`, `H006..H020`), phủ đều 6 nhóm luật điều phối (lịch hẹn khung giờ/EDF, sức chứa đơn & kép, thứ tự ưu tiên & chống chờ lâu, hàng chờ FIFO 1/2 làn & làn dự phòng, tài nguyên dự phòng không dùng pin, đường bị chặn chuyển tuyến vòng).
- **4 dòng còn lại (mỗi dòng 3 đề mẫu đã duyệt, chưa mở rộng):** Học tương tác, Dữ liệu & ra quyết định, Mô phỏng khoa học, Truyện tương tác.
- **Định dạng:** 120 phút, đội 2 học sinh nộp chung **01 tệp `D1.sb3`**, kết hợp cả **Kiểu phường Thanh Khê** và **Kiểu TP Đà Nẵng**, PDF A4 tiếng Việt 2–4 trang (ưu tiên 3 trang).

## 2. Cấu trúc thư mục
- `data/exams_15.json` — 15 đề mẫu đã duyệt (giữ nguyên).
- `data/exams_lo1_robot_47.json` — 47 đề mới Lô 1 (`Robot & điều phối`).
- `pdf/` — 62 tệp PDF A4 in ấn (15 mẫu + 47 đề Lô 1).
- `goi-hoc-sinh/` — 62 gói ZIP học sinh (`*_HocSinh.zip`), dùng ngoại tuyến (**không chứa đáp án**).
- `goi-giao-vien/` — 62 gói ZIP giáo viên tách riêng (`*_GiaoVien.zip`) gồm `_DapAn.sb3`, `_HuongDanCham.md` và `_BangThuNghiem.md` (có đủ 3 mốc biên: ngay dưới ngưỡng, đúng ngưỡng, vượt ngưỡng).
- `assets/` — 100% tài nguyên tự thiết kế mới (36 nhân vật SVG `D120-SP01..SP36`, 22 phông nền SVG `D120-BG01..BG22`, 186 hình minh họa cảnh SVG, 1 âm báo WAV), kèm danh mục `assets/MANIFEST_TAI_NGUYEN.md`.
- `RA_SOAT_CHONG_TRUNG.md` — Bảng nhận diện chống trùng toàn bộ 62 đề với kho 750 đề cũ.
- `BANG_DOI_CHIEU_CO_CHE_LO1.md` — Bảng đối chiếu từng dòng 47 đề Lô 1 (**47/47 cơ chế độc nhất**): trạng thái cần theo dõi, điều kiện ra quyết định, kết quả cần đạt và ca thử phân biệt với đề gần nhất.
- `BANG_KET_QUA_THU_15_DE.md` & `BANG_KET_QUA_THU_LO1_ROBOT.md` — Bảng kết quả thực thi đồ thị khối Scratch 3 trên toàn bộ 62 tệp đáp án `.sb3`.

## 3. Lệnh kiểm định nhanh
```bash
python3 scripts/validate_d1.py          # Kiểm định kho 750 đề cũ (0 lỗi)
python3 scripts/validate_d1_120.py      # Kiểm định toàn bộ 62 đề, PDF, ZIP, SVG, chống trùng (tìm pdfinfo qua PATH)
python3 scripts/test_d1_120_runtime.py  # Thực thi kiểm thử 62 tệp đáp án .sb3 (đủ 3 mốc ngưỡng dưới / đúng / vượt)
```
