# Xưởng Gỡ Lỗi (`tht-lab/`)

Phòng thí nghiệm gỡ lỗi Scratch và Python tiểu học (khối 3–5) hoạt động 100% ngoại tuyến, thuộc hệ sản phẩm Trường Tiểu học Huỳnh Ngọc Huệ.

## Cách mở ngoại tuyến
1. Giải nén gói ZIP (hoặc mở thư mục `tht-lab/`).
2. Mở trực tiếp `index.html` bằng trình duyệt bất kỳ (hỗ trợ cả `file://` và HTTP server, không cần mạng hay CDN).

## Cấu trúc mã nguồn
- `index.html`, `style.css`: Giao diện 3 màn (Màn chào → Kho bài → Phòng gỡ lỗi), 3 chủ đề sáng/tối/tự động, hỗ trợ giảm chuyển động.
- `core/python-vm.js`: Trình thông dịch tập con Python tiểu học có giới hạn (không dùng `eval`, chặn `import`/`sys`/`stdin`/`stdout`, giới hạn dòng/bước/thời gian).
- `core/scratch-vm.js`: Trình mô phỏng cây khối Scratch có cấu trúc có giới hạn (hỗ trợ điều kiện kết hợp `và`/`hoặc`, toán tử chia dư `%`, hoán đổi thứ tự khối).
- `core/verifier.js`: Bộ kiểm thử 4 ca gốc, kiểm trạng thái từng phần cho 16 bài Boss đa lỗi, tìm phản ví dụ và kiểm thử dữ liệu tự nhập đối chiếu oracle độc lập.
- `data/cases.js`: 20 hồ sơ gốc (10 Scratch `SC01–SC10` + 10 Python `PY01–PY10`, giữ nguyên bản).
- `data/cases-scratch-extra.js`, `data/cases-python-extra.js`: 80 hồ sơ mở rộng Giai đoạn 2 (`SC11–SC50`, `PY11–PY50`), gồm 16 bài Boss đa lỗi (2 lỗi độc lập), nâng tổng lên **100 hồ sơ** (50 Scratch + 50 Python, mỗi kho 20 Dễ · 20 Trung bình · 10 Nâng cao).
- `ui/covers.js`, `ui/covers-extra.js`, `ui/visualizers.js`, `ui/app.js`: 100 bìa SVG riêng, sa bàn động chuyên biệt (gồm tường 2 lớp 3D cho `SC50`) và bộ điều phối tương tác đa lỗi.
- `tests/verify-core.cjs`: Bộ kiểm thử Node + đối chiếu CPython (`python3`) thật cho toàn bộ 100 bài và ma trận 16 bài Boss đa lỗi.
- `DESIGN.md`, `CHECKPOINT.md`: Hồ sơ thiết kế Visual+ Signal · Motion UI 12.3 và bảng đối soát nghiệm thu chi tiết từng ca sửa thiếu/đủ.

## Chạy bộ kiểm lõi (yêu cầu Node.js ≥ 18 và Python 3)
```bash
node tests/verify-core.cjs
```
