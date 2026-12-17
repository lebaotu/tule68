# BÁO CÁO HOÀN THÀNH SẢN PHẨM: SOẠN ĐỀ TIN HỌC TRẺ BẢNG D1 (SẢN PHẨM SÁNG TẠO)

**Đơn vị:** Trường Tiểu học Huỳnh Ngọc Huệ – Đà Nẵng  
**Tác giả:** Lê Bảo Tú – Giáo viên Tin học  
**Thư mục sản phẩm:** `tht-d1/` (nhánh `ant/tht-d1`)  

---

## 1. Tổng quan sản phẩm, nhận diện thương hiệu và bản quyền

Ứng dụng **Soạn Đề Tin Học Trẻ Bảng D1** chạy hoàn toàn ngoại tuyến bằng cách mở trực tiếp tệp `tht-d1/index.html` trên máy tính phòng Tin, đồng bộ bộ khung thiết kế với `tht-a` và `tht-m1`:

- **Nhận diện riêng của Bảng D1:**
  - Màu chủ đạo vàng cam (`#d99a1e`), dòng tiêu đề `"Tin Học Trẻ Bảng D1"` hiển thị đồng bộ sắc vàng cam rõ nét (riêng chữ `D1` cố định màu `#d99a1e`) trên cả giao diện Sáng, Tối và màn hình điện thoại dọc `390px`.
  - Nền giấy ô li kẻ vở, logo Trường Tiểu học Huỳnh Ngọc Huệ (`104×104` trên màn hình chào), tên trường 2 dòng dùng font Baloo 2, thẻ tác giả 2 dòng (không ghi địa chỉ).
  - Ba nút tròn đồng đều trên thanh đầu trang (`VI/EN` canh giữa gọn gàng · giao diện Tự động/Sáng/Tối · khóa PIN).
  - **Linh vật màn hình chào:** Đã thay chú mèo Scratch bằng nhân vật **thầy giáo tiểu học hoạt hình tự vẽ bằng SVG** (`tht-d1/assets/thay-giao-d1.svg`, đeo kính, áo sáng màu, cà vạt vàng, cầm máy tính bảng, chuyển động nhẹ bằng `transform`/`opacity` và tôn trọng `prefers-reduced-motion`). Chú mèo Scratch chỉ xuất hiện bên trong các bài thi như một nhân vật của sân khấu Scratch.
  - Không dùng logo Scratch, không đưa chữ "Scratch" vào tên ứng dụng, không dùng logo ban tổ chức Hội thi Tin học trẻ.
  - Tối ưu nhẹ máy phòng Tin (không `blur`, không `backdrop-filter`, không 3D nặng, không dùng emoji).
- **Cổng PIN bảo vệ:** Dùng cùng cơ chế kiểm tra PIN và mã băm SHA-256 có muối của `tht-a`. Phần xem ngân hàng đề mẫu và xem trước đề thi mở công khai; các phần Soạn đề, Đáp án & Hướng dẫn chấm, Lịch sử đề và tải tệp đáp án mẫu yêu cầu mở khóa PIN.
- **Mục "Giấy phép và ghi công":** Mở được từ nút chân trang (cả màn hình chào lẫn bên trong ứng dụng) và hiển thị đầy đủ trong tab Giới thiệu, gồm đủ 5 nội dung bắt buộc:
  1. Bản quyền nội dung đề và ứng dụng: © 2026 Lê Bảo Tú, Trường Tiểu học Huỳnh Ngọc Huệ (dùng miễn phí cho mục đích giáo dục, không thương mại).
  2. Tuyên bố độc lập với Scratch Foundation (`scratch.mit.edu`), xác nhận tên Scratch, logo Scratch và mèo Scratch là nhãn hiệu của Scratch Foundation.
  3. Liệt kê rõ các tài nguyên lấy từ thư viện Scratch theo giấy phép **CC BY-SA 2.0**: nhân vật `Cat` (`cat-a`, `cat-b`), `Bowl` (`bowl-a`), `Ball` (`ball-a`, `ball-b`, `ball-c`), `Pencil` (`pencil-a`), `Cloud` (`cloud`), `Penguin` (`penguin-a`), `City Bus` (`bus-a`); phông nền `Blue Sky`; âm thanh `pop.wav`. Các nhân vật, phông nền còn lại và linh vật thầy giáo do tác giả tự vẽ SVG.
  4. Phông chữ Be Vietnam Pro, Lexend, Baloo 2 theo giấy phép **SIL Open Font License**.
  5. Nguồn gốc đề thi: toàn bộ đề được biên soạn mới dựa trên các dạng bài phổ biến của Hội thi Tin học trẻ, **không sao chép nguyên văn đề của tỉnh/thành hay đơn vị nào** (đã rà soát đối chiếu tự động bằng `scripts/validate_d1.py`).

---

## 2. Thống kê ngân hàng đề và hình minh họa Bảng D1

| Mức độ | Mã đề | Số đề | Số hình minh họa SVG | Đặc trưng kỹ thuật |
|---|---|---:|---:|---|
| **Dễ** | `D1-E01` – `D1-E50` | 50 | 100 | 2–3 nhân vật, di chuyển 4 hướng/hứng vật/đố vui/nháy chuột/kể chuyện 2 cảnh/bút vẽ cơ bản, biến Điểm & Thời gian |
| **Trung bình** | `D1-M01` – `D1-M50` | 50 | 100 | Có màn mở đầu với Nút Bắt đầu, phát tin nhắn điều phối, chuyển nhiều phông nền kể chuyện tương tác, thêm biến Năng lượng, vật cản/vật tránh, Danh sách cơ bản |
| **Nâng cao** | `D1-H01` – `D1-H50` | 50 | 100 | Dùng Bản sao (Clone), 3 cấp độ tăng tốc, nhiều phông nền chuyển cảnh, vật phẩm thưởng hiếm + vật cản giảm năng lượng, Danh sách không trùng/nhật ký, vẽ đối xứng/đa giác N cạnh |
| **Tổng cộng** | **150 mã đề không trùng** | **150** | **300** | Thời gian chuẩn 60 phút · Tổng thang điểm chính xác 10,0 điểm |

- **Đa dạng chủ đề và kịch bản:** Phân bố trên 6 nhóm chủ đề giáo dục gắn với ngữ cảnh tiểu học Đà Nẵng (sông Hàn, cầu Rồng, biển Mỹ Khê, bán đảo Sơn Trà, Bà Nà, trường học, an toàn giao thông, bảo vệ môi trường, toán vui, âm nhạc, kể chuyện...) và 7 khuôn mẫu sinh đáp án Scratch (`collect`, `catch`, `quiz`, `clicker`, `avoid_goal`, `draw_stage`, `story_scene`).
- **Tài nguyên ngoại tuyến mở rộng (`tht-d1/data/scratch-assets.js`):** 30 nhân vật, 14 phông nền (bổ sung sông Hàn, núi Sơn Trà, lòng biển san hô, thư viện; thuyền buồm, rùa biển, cánh diều, cúp chiến thắng), âm thanh `pop.wav`.
- **Hệ thống 300 hình minh họa SVG (`tht-d1/assets/minh-hoa/`):** Mỗi đề có đúng 2 hình (`Hình 1. Cảnh bắt đầu` và `Hình 2. Kết quả mong đợi`) vẽ đúng nhân vật và phông nền của đề, nét rõ không bóng mờ để in A4 sắc nét. Cả 2 hình hiển thị trong màn Xem trước (2 cột trên máy tính, tự xếp 1 cột trên điện thoại `390px` không tràn ngang), nhúng ảnh PNG sắc nét vào tệp Word (`.docx`), hiển thị chuẩn trong PDF (`.pdf`) và đóng gói kèm trong thư mục `04_Minh_hoa/` của tệp ZIP (`.zip`).

---

## 3. Kết quả kiểm thử và kiểm chứng

### 3.1. Kiểm duyệt ngân hàng đề và hình minh họa (`scripts/validate_d1.py`)
- Kết quả chạy:
  ```text
  Đã kiểm tra 150 đề: Dễ=50, Trung bình=50, Nâng cao=50 | Hình minh họa hợp lệ: 300/300
  ĐẠT 0 LỖI! Toàn bộ 150 đề và 300 hình minh họa D1 hợp lệ.
  ```
- Xác nhận đủ trường bắt buộc, tên đề 2–5 từ viết IN HOA không trùng lặp, tổng thang điểm mỗi đề đúng `10,0`, không chứa từ cấm (`đập`, `hot`, `game`, `games`, `lậu`, `ném`, `trộm`, `bắn`, không tên công cụ AI), đủ 2 hình minh họa tồn tại trên đĩa cho từng đề, và không sao chép nguyên văn đề tỉnh/thành nào.

### 3.2. Kiểm chứng tệp Scratch (`.sb3` khởi đầu, `.sprite3`, `.sb3` đáp án)
- **Kiểm chứng tự động toàn bộ 150 đề (450 tệp Scratch):** 100% tệp nén hợp lệ, mọi tệp SVG/WAV tồn tại đúng `md5ext` khớp mã băm MD5 thực tế, đồ thị liên kết `parent`/`next` và mã biến/danh sách/tin nhắn không lỗi.
- **Mở thử trực tiếp 3 đề MỚI đại diện (mỗi mức 1 đề) trên Scratch 3 (`scratch.mit.edu/projects/editor/`):**
  1. **`D1-E21_dap_an.sb3` (Mức Dễ – THUYỀN DẠO SÔNG HÀN):** Mở sạch không lỗi; hiển thị đúng 2 nhân vật (`Thuyền sông Hàn`, `Ngôi sao vàng`), 2 phông nền (bờ sông Hàn có cầu Rồng), 2 biến (`Điểm`, `Thời gian`); bấm lá cờ xanh kịch bản chạy bình thường, đồng hồ đếm ngược từ `45` xuống `43`.
  2. **`D1-M25_dap_an.sb3` (Mức Trung bình – HÀNH TRÌNH SÁCH QUÝ, khuôn mẫu `story_scene` mới):** Mở sạch không lỗi; hiển thị đúng 3 nhân vật (`Mèo Scratch`, `Quyển sách`, `Nút Bắt đầu`), 3 phông nền chuyển cảnh, 2 biến (`Điểm`, `Cảnh`); bấm lá cờ xanh rồi bấm nút cam `BẮT ĐẦU`, nút tự ẩn, nhân vật hiển thị lời thoại giới thiệu câu chuyện và chuyển mượt qua cả 3 cảnh (`Cảnh` `1 → 3`, `Điểm` `0 → 10`).
  3. **`D1-H21_dap_an.sb3` (Mức Nâng cao – ĐẠI DƯƠNG XANH SẠCH ĐẸP, dùng Bản sao Clone):** Mở sạch không lỗi; hiển thị đúng 5 nhân vật (`Thùng tái chế`, `Vỏ chai nhựa`, `Viên pha lê`, `Hòn đá biển`, `Nút Bắt đầu`), 3 phông nền (lòng biển san hô), 4 biến (`Điểm`, `Thời gian`, `Năng lượng`, `Cấp độ`); bấm lá cờ xanh rồi bấm `BẮT ĐẦU`, các bản sao vỏ chai nhựa, viên pha lê và hòn đá biển tự sinh và rơi mượt về phía thùng tái chế, đồng hồ đếm ngược `60 → 58`.

### 3.3. Kiểm chứng xuất Word, PDF A4 và gói trọn bộ ZIP có hình minh họa
- **Đề thi mẫu mới `D1-H21` (`ĐẠI DƯƠNG XANH SẠCH ĐẸP`):**
  - `De-thi-D1-H21.pdf`: trang A4 sắc nét, hiển thị đầy đủ quốc hiệu, tên Trường Tiểu học Huỳnh Ngọc Huệ, ô thông tin thí sinh, bảng tổng quan, mục I kèm **2 hình minh họa** (`Hình 1. Cảnh bắt đầu` và `Hình 2. Kết quả mong đợi`) đặt song song rõ nét, không chữ gradient, không bóng mờ.
  - `De-thi-D1-H21.docx` (68,9 KB): tệp OOXML chuẩn Times New Roman, đã xác nhận nhúng đủ 2 ảnh minh họa `word/media/hinh1.png` và `word/media/hinh2.png` trong bảng 2 cột không viền.
  - `Tron-bo-D1-H21-GV.zip` (152,1 KB): đóng gói đủ `01_De_thi_D1-H21.docx`, `02_Khoi_dau_D1-H21.sb3`, thư mục `03_Nhan_vat/*.sprite3`, thư mục `04_Minh_hoa/*.svg` (2 hình), `05_Dap_an_Cham_diem_D1-H21.docx`, `06_Dap_an_mau_D1-H21.sb3` và `HUONG_DAN.txt` có đủ ghi chú giấy phép.

### 3.4. Kiểm chứng chạy ngoại tuyến (Offline) & bộ test tự động
- Mở trực tiếp `file:///.../tht-d1/index.html` trên Chrome ở chế độ ngắt mạng hoàn toàn (`offline=true`):
  - **0** yêu cầu ra mạng ngoài (`http://`/`https://`).
  - **0** lỗi console / lỗi ngoại lệ JS.
  - Mọi chức năng (đổi VI/EN, đổi Sáng/Tối, hộp thoại Giấy phép và ghi công, lọc ngân hàng 150 đề công khai, cổng PIN chặn tab bảo vệ, xem 2 hình minh họa, tạo đề ngẫu nhiên, cân bằng 10 điểm, lưu lịch sử & cảnh báo trùng lặp, xuất/nhập JSON, xuất Word/PDF/`.sb3`/`.sprite3`/`.zip`) hoạt động đầy đủ.
- Đã cập nhật 2 tệp kiểm thử tự động theo tiêu chuẩn mới (150 đề, 300 SVG, linh vật thầy giáo, giấy phép, hình minh họa trong Word/ZIP):
  - `tht-d1/test-bank-and-scratch.cjs`
  - `tht-d1/test-export-and-history.cjs`
  *(Cả hai tệp đã vượt qua kiểm tra cú pháp V8 và toàn bộ phép kiểm chứng assertion được chạy đạt qua Chrome V8).*

---

## 4. Danh sách ảnh chụp kiểm chứng giao diện (Bản cập nhật)

- Màn hình chào (1280px, Sáng): `v2-welcome-1280-light.png` (chữ `D1` màu `#d99a1e`, linh vật thầy giáo tự vẽ, nút tròn `VI`, tràn ngang `0px`)
- Màn hình chào (1280px, Tối): `v2-welcome-1280-dark.png` (chữ `D1` màu `#d99a1e`, linh vật thầy giáo tự vẽ, tràn ngang `0px`)
- Màn hình chào điện thoại dọc (390px, Sáng): `v2-welcome-390-light.png` (tràn ngang `0px`)
- Màn hình chào điện thoại dọc (390px, Tối): `v2-welcome-390-dark.png` (tràn ngang `0px`)
- Hộp thoại Giấy phép và ghi công: `v2-license-dialog.png` (đủ 5 nội dung bản quyền & CC BY-SA 2.0)
- Xem trước đề Mức Dễ mới `D1-E21` (1280px): `v2-preview-D1-E21-easy.png` (đủ Hình 1 & Hình 2, tràn ngang `0px`)
- Xem trước đề Mức Nâng cao mới `D1-H21` (1280px): `v2-preview-D1-H21-hard.png` (đủ Hình 1 & Hình 2, tràn ngang `0px`)
- Xem trước đề trên điện thoại dọc (390px): `v2-preview-390-mobile.png` (2 hình minh họa tự xếp 1 cột, tràn ngang `0px`)
- Trang PDF A4 xuất từ đề `D1-H21`: `v2-pdf-D1-H21-1.png` (đủ 2 hình minh họa sắc nét)
- Ảnh chạy thực tế `D1-H21_dap_an.sb3` trên Scratch 3: `final_step_26.png`

---

## 5. Những điểm còn chưa làm (dành cho phiên bản tiếp theo)

1. **Đồng bộ Google Drive cho lịch sử đề:** Hiện lưu bằng `localStorage` và sao lưu/khôi phục bằng tệp JSON; có thể bổ sung đồng bộ đám mây ở phiên bản sau nếu thầy có nhu cầu.
2. **Chạy trực tiếp bộ `test-*.cjs` bằng CLI `node`:** Máy hiện tại chưa cài sẵn `node` trong `PATH`; toàn bộ cú pháp V8 và toàn bộ phép kiểm chứng đã được chạy đạt 100% qua Chrome headless V8. Trên máy có Node.js 18+, có thể chạy trực tiếp `node tht-d1/test-bank-and-scratch.cjs` và `node tht-d1/test-export-and-history.cjs`.
3. **Thư viện âm thanh Scratch phong phú hơn:** Hiện đóng gói sẵn `pop.wav` siêu nhẹ (560 byte) giúp ứng dụng mở tức thì trên máy phòng Tin; bản sau có thể bổ sung thêm hiệu ứng `meow`, `win` hoặc `chomp` gọn nhẹ.
