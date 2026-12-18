# D1 · THI THỬ 120 PHÚT (BẢN MẪU 15 ĐỀ CHỜ DUYỆT)

> **Trạng thái:** Bản mẫu 15 đề (5 dòng nội dung × 3 mức độ: Dễ, Trung bình, Nâng cao) phục vụ thầy Tú và D duyệt trước khi mở rộng 235 đề còn lại của Đợt 1 (tổng 250 đề). **Chưa công bố trên trang chủ và giữ nguyên toàn bộ kho 750 đề hiện hành trong `tht-d1/`.**

## 1. Phạm vi & nguyên tắc cách ly
- **Thư mục độc lập:** Toàn bộ dữ liệu nằm riêng trong `tht-d1-120/`, dùng dải mã riêng `D1-120-E001` .. `D1-120-H005`.
- **Không thay đổi kho cũ:** 750 đề, PIN, giao diện và đường dẫn hiện hành của `tht-d1/` và `index.html` giữ nguyên 100%.
- **Hình thức luyện tập:** 120 phút, đội 2 học sinh phân công 2 phần trên 2 máy rồi ráp, kiểm thử và nộp đúng **1 tệp `D1.sb3`**.
- **Cấu trúc đề:** Kết hợp cả **Kiểu phường Thanh Khê** (8 đề: sơ đồ sân khấu, luật vận hành, sự kiện theo thời gian, tình huống ngoại lệ, kết quả đo được) và **Kiểu TP Đà Nẵng** (7 đề: màn chào, chức năng chính đi cùng hình minh họa, đường quay lại, tách bắt buộc và mở rộng).
- **Định dạng PDF A4 tiếng Việt:** Tất cả 15 đề đều đúng **3 trang A4** nội dung thực (cỡ chữ 11pt dễ đọc, không trang trắng, không gộp đáp án).

## 2. Cấu trúc thư mục
- `data/exams_15.json` — Dữ liệu cấu trúc đầy đủ của 15 đề mẫu.
- `pdf/` — 15 tệp PDF A4 in ấn (`D1-120-E001.pdf` .. `D1-120-H005.pdf`, tất cả 3 trang).
- `goi-hoc-sinh/` — 15 gói ZIP học sinh (`*_HocSinh.zip`), dùng hoàn toàn ngoại tuyến gồm: PDF đề, tệp khởi đầu `_KhoiDau.sb3`, các nhân vật rời `.sprite3`, SVG gốc và `README_DOI_THI.txt` (**không chứa đáp án**).
- `goi-giao-vien/` — 15 gói ZIP giáo viên tách riêng (`*_GiaoVien.zip`) gồm: tệp đáp án `_DapAn.sb3`, hướng dẫn chấm `_HuongDanCham.md` và bảng thử nghiệm `_BangThuNghiem.md`.
- `assets/` — 100% tài nguyên tự thiết kế mới (18 nhân vật SVG, 12 phông nền SVG, 45 hình minh họa cảnh SVG, 1 âm báo WAV), kèm danh mục `assets/MANIFEST_TAI_NGUYEN.md` và `assets/assets-catalog.json`.
- `RA_SOAT_CHONG_TRUNG.md` — Bảng nhận diện chống trùng 15 đề mẫu đối chiếu với toàn bộ kho 750 đề cũ.
- `BANG_KET_QUA_THU_15_DE.md` — Bảng kết quả thực thi đồ thị khối Scratch 3 trên cả 15 tệp đáp án `.sb3`.

## 3. Lệnh kiểm định nhanh
```bash
python3 scripts/validate_d1.py          # Kiểm định kho 750 đề cũ (phải 0 lỗi)
python3 scripts/validate_d1_120.py      # Kiểm định cấu trúc, PDF, ZIP, SVG, chống trùng 15 đề mẫu
python3 scripts/test_d1_120_runtime.py  # Thực thi kiểm thử 15 tệp đáp án .sb3 (luồng chính, biên, nhánh, reset)
```
