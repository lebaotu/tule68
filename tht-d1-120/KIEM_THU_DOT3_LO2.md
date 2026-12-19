# D1 120 phút · Đợt 3, lô 2

Nền `b08f9cbd84ff3dd0342735d20b68976b238c0309`. Xem [ma trận 250 mã](MA_TRAN_DOT3_LO2.md). Các đề dùng chung giao diện điều khiển A, B, C. Mỗi nhóm có 16 hoặc 17 bộ chuyển trạng thái ở từng mức. Ví dụ, chuyển vào ô trống bảo toàn số ô sáng, đổi chỗ cho phép chuyển ngược, dịch dải làm mất ô cuối, nhánh bù tính lại ô cuối và phục hồi sao chép từ bản lưu. Phím 4 điều khiển hoạt động riêng, chẳng hạn bơm hoặc thu hồi quyền. Mức trung bình và nâng cao khóa phím 2 theo D. Mức nâng cao ghi lại kết quả kiểm tra ở E, giữ kết quả khi đổi cấu hình rồi mới nộp. Các đề dùng dữ liệu giả. [Quyết định 1862/QĐ-TTg](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2021/11/34757/37451-1-2021949-9501862-qd-ttg.pdf) xác nhận ngày 21/4.

## Tái tạo và kiểm tra

Chạy tại gốc kho với Python 3, fpdf2, Pillow, Liberation Serif, Poppler, PyMuPDF, Playwright và Chromium. Hai lệnh đầu tái tạo gói và chỉ mục.

```sh
python scripts/d1_lo2.py --build
python scripts/build_d1_120_web_index.py
python scripts/d1_lo2.py
python scripts/check_d1_lo2_files.py
python scripts/validate_d1.py
python scripts/validate_d1_120.py
python scripts/test_d1_lo2_web.py
```

- Kiểm tra 750 đề 60 phút và 1.699 hình. Kho 120 phút gồm 1.000 đề với 1.000 dấu vân tay hành vi khác nhau.
- Với từng mã, hàm Python tính kết quả kỳ vọng trên mọi trạng thái đang chạy có thể đạt trước khi chạy trình mô phỏng. Duyệt theo chiều rộng để tìm đường đi. So sánh toàn bộ biến sau mỗi ca, kiểm R trước ca tiếp theo. Đạt 25.572 ca trên đồ thị khối lấy từ ZIP giáo viên. Chưa chạy Scratch Desktop.
- 250 PDF tĩnh đều 2 trang A4, có 3 hình. Kiểm biên khối chữ, nội dung luật trong PDF và XML Word, số DOCX và SB3 trong ZIP học sinh. Chưa in giấy hoặc mở Microsoft Word trực tiếp.
- Chromium cục bộ 1280 px và 390 px, lượt di động chọn EN. Xác nhận hộp PIN xuất hiện, giả lập phiên đã mở khóa trong bộ nhớ trang thử. Kiểm bộ lọc 5 nhóm × 3 mức. Lưu và mở lịch sử, tải Word, PDF và trọn bộ cho E250, E251, M267, H285, M300, H333. Mỗi ZIP tải về có đúng một DOCX. Không kiểm PIN thật hay triển khai Pages.
