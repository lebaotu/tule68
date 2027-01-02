# Xưởng Gỡ Lỗi (`tht-lab/`)

Phòng thí nghiệm gỡ lỗi Scratch và Python tiểu học (khối 3–5) hoạt động 100% ngoại tuyến, thuộc hệ sản phẩm Trường Tiểu học Huỳnh Ngọc Huệ.

## Cách mở ngoại tuyến
1. Giải nén gói ZIP (hoặc mở thư mục `tht-lab/`).
2. Mở trực tiếp `index.html` bằng trình duyệt bất kỳ (hỗ trợ cả `file://` và HTTP server, không cần mạng hay CDN).

## Cấu trúc mã nguồn
- `index.html`, `style.css`: Giao diện 3 màn (Màn chào → Kho bài → Phòng gỡ lỗi), 3 chủ đề sáng/tối/tự động, hỗ trợ giảm chuyển động.
- `core/python-vm.js`: Trình thông dịch tập con Python tiểu học có giới hạn (không dùng `eval`, chặn `import`/`sys`/`stdin`/`stdout`, giới hạn dòng/bước/thời gian).
- `core/scratch-vm.js`: Trình mô phỏng cây khối Scratch có cấu trúc có giới hạn.
- `core/verifier.js`: Bộ kiểm thử 4 ca gốc, tìm phản ví dụ và kiểm thử dữ liệu tự nhập đối chiếu oracle độc lập.
- `data/cases.js`: 20 hồ sơ chuẩn (10 Scratch `SC01–SC10` + 10 Python `PY01–PY10`), mỗi kho 4 Dễ · 4 Trung bình · 2 Nâng cao.
- `ui/covers.js`, `ui/visualizers.js`, `ui/app.js`: 20 bìa SVG riêng, sa bàn động chuyên biệt cho cả 20 bài và bộ điều phối tương tác.
- `tests/verify-core.cjs`: Bộ kiểm thử Node + đối chiếu CPython (`python3`) thật.
- `DESIGN.md`: Hồ sơ thiết kế Visual+ Signal và Motion UI 12.2.

## Chạy bộ kiểm lõi (yêu cầu Node.js ≥ 18 và Python 3)
```bash
node tests/verify-core.cjs
```
