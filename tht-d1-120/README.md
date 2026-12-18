# D1 · THI THỬ 120 PHÚT — TRỌN BỘ 250 ĐỀ (5 DÒNG × 50 ĐỀ)

> **Trạng thái:** Hoàn tất trọn bộ **250 đề thi thử 120 phút** (`84 Dễ`, `83 Trung bình`, `83 Nâng cao`), gồm **15 đề mẫu đã duyệt + 47 đề Lô 1 (Robot & điều phối) + 188 đề Lô 2–5** trên nhánh PR #28. **Giữ nguyên 100% 62 đề trước đó và toàn bộ kho 750 đề cũ (`tht-d1/`), chưa tự gộp và chưa công bố lên trang chủ.**

## 1. Bảng phân bố 250 đề theo dòng nội dung và mức độ

| Dòng nội dung | Dễ | Trung bình | Nâng cao | Tổng | Tệp dữ liệu | Bảng đối chiếu cơ chế | Kết quả chạy Scratch 3 VM |
|---|---:|---:|---:|---:|---|---|---|
| **Robot & điều phối** | 17 | 17 | 16 | **50** | `data/exams_15.json` + `data/exams_lo1_robot_47.json` | `BANG_DOI_CHIEU_CO_CHE_LO1.md` | `BANG_KET_QUA_THU_LO1_ROBOT.md` |
| **Học tương tác** | 17 | 16 | 17 | **50** | `data/exams_15.json` + `data/exams_lo2_hoc_47.json` | `BANG_DOI_CHIEU_CO_CHE_LO2.md` | `BANG_KET_QUA_THU_LO2_HOC.md` |
| **Dữ liệu & ra quyết định** | 16 | 17 | 17 | **50** | `data/exams_15.json` + `data/exams_lo3_dulieu_47.json` | `BANG_DOI_CHIEU_CO_CHE_LO3.md` | `BANG_KET_QUA_THU_LO3_DULIEU.md` |
| **Mô phỏng khoa học** | 17 | 17 | 16 | **50** | `data/exams_15.json` + `data/exams_lo4_khoahoc_47.json` | `BANG_DOI_CHIEU_CO_CHE_LO4.md` | `BANG_KET_QUA_THU_LO4_KHOAHOC.md` |
| **Truyện tương tác** | 17 | 16 | 17 | **50** | `data/exams_15.json` + `data/exams_lo5_truyen_47.json` | `BANG_DOI_CHIEU_CO_CHE_LO5.md` | `BANG_KET_QUA_THU_LO5_TRUYEN.md` |
| **Tổng cộng** | **84** | **83** | **83** | **250** | 6 tệp JSON (0 trùng kho 750) | **250/250 độc nhất** (AST & hành vi cốt lõi) | **250/250 ĐẠT** |

- **Định dạng:** 120 phút, đội 2 học sinh phối hợp nộp chung **01 tệp `D1.sb3`**.
- **Cấu trúc đề:** **125 Kiểu phường Thanh Khê** + **125 Kiểu TP Đà Nẵng** (cân bằng 50/50), toàn bộ **250/250 PDF A4 tiếng Việt = 3 trang** nội dung thực.

## 2. Cấu trúc thư mục
- `data/` — 6 tệp dữ liệu đề (`exams_15.json` + `exams_lo1..5_*.json`), giữ nguyên 15 mẫu và 47 đề Lô 1.
- `pdf/` — **250 tệp PDF A4** in ấn (đều 3 trang, không trang trắng, không thu nhỏ chữ).
- `goi-hoc-sinh/` — **250 gói ZIP học sinh** (`*_HocSinh.zip`), dùng ngoại tuyến (**tuyệt đối không chứa đáp án**).
- `goi-giao-vien/` — **250 gói ZIP giáo viên** tách riêng (`*_GiaoVien.zip`) gồm `_DapAn.sb3`, `_HuongDanCham.md` và `_BangThuNghiem.md`.
- `assets/` — 100% tài nguyên tự thiết kế mới (**60 nhân vật SVG** `D120-SP01..SP60`, **38 phông nền SVG** `D120-BG01..BG38`, **750 hình minh họa cảnh SVG**, 1 âm báo WAV), kèm danh mục `assets/MANIFEST_TAI_NGUYEN.md`.
- `RA_SOAT_CHONG_TRUNG.md` — Bảng nhận diện chống trùng toàn bộ 250 đề với kho 750 đề cũ và giữa các đề mới.
- `BANG_DOI_CHIEU_CO_CHE_LO1..5.md` — Bảng đối chiếu từng dòng cơ chế, điều kiện quyết định, kết quả cần đạt và ca thử phân biệt cho cả 5 lô.
- `BANG_KET_QUA_THU_15_DE.md` & `BANG_KET_QUA_THU_LO1..5_*.md` — Bảng kết quả thực thi đồ thị khối Scratch 3 VM cho đủ 250 tệp đáp án `.sb3`.

## 3. Lệnh kiểm định nhanh
```bash
python3 scripts/validate_d1.py          # Kiểm định kho 750 đề cũ (0 lỗi, nguyên vẹn)
python3 scripts/validate_d1_120.py      # Kiểm định toàn bộ 250 đề, PDF, ZIP, SVG, AST & Hành vi cốt lõi (0 lỗi)
python3 scripts/test_d1_120_runtime.py  # Thực thi kiểm thử 250/250 tệp đáp án .sb3 trong Scratch 3 VM
```
