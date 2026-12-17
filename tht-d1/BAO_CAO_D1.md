# BÁO CÁO HOÀN THÀNH SẢN PHẨM: SOẠN ĐỀ TIN HỌC TRẺ BẢNG D1 (ĐỢT 3)

**Đơn vị:** Trường Tiểu học Huỳnh Ngọc Huệ – Đà Nẵng  
**Tác giả:** Lê Bảo Tú – Giáo viên Tin học  
**Thư mục sản phẩm:** `tht-d1/` (nhánh `ant/tht-d1-dot3`)  

---

## 1. Tổng quan nâng cấp Đợt 3 và tuân thủ bảo mật / bản quyền

Ứng dụng **Soạn Đề Tin Học Trẻ Bảng D1** chạy hoàn toàn ngoại tuyến bằng cách mở trực tiếp tệp `tht-d1/index.html`, giữ nguyên bố cục, màu chủ đạo vàng cam (`#d99a1e`) và phông chữ gốc, đồng thời bổ sung và khắc phục toàn diện các hạng mục của Đợt 3:

1. **Mở rộng ngân hàng lên đúng 300 đề (bổ sung 150 đề dài chuẩn 2–4 trang A4):**
   - Giữ nguyên 150 đề hiện có (`D1-E01..E50`, `D1-M01..M50`, `D1-H01..H50`).
   - Bổ sung 150 đề dài mới (`format: "long"`, đánh mã nối tiếp `D1-E51..E100`, `D1-M51..M100`, `D1-H51..H100`), mỗi đề đủ 8 phần: Thông tin chung, Câu chuyện mở đầu (4–6 câu), Bảng nhân vật & phông nền (tên, vai trò, vị trí ban đầu), Phần 1–2–3 chi tiết, Bảng thang điểm cộng đúng `10,0`, Tiêu chí chấm sáng tạo, Gợi ý chấm & các lỗi học sinh hay mắc, và Lưu ý nộp bài (*"Học sinh không tự chép bài ra USB, thầy chép giúp."*).
   - Bổ sung **350 hình minh họa SVG mới** (2 hình cho Dễ/Trung bình mới; **3 hình** gồm Cảnh bắt đầu, Bước xử lý giữa và Kết quả mong đợi cho 50 đề Nâng cao mới) -> tổng cộng **650 hình minh họa SVG** trong `tht-d1/assets/minh-hoa/`.
   - Thêm bộ lọc **"Đề dài (2 đến 4 trang)"** tại màn hình Ngân hàng đề; các nút soạn nhanh chạy đều trên toàn bộ 300 đề.
2. **Khung câu châm ngôn, ca dao trên màn chào:**
   - Bổ sung khung ca dao, tục ngữ, châm ngôn về tôn sư trọng đạo và tinh thần học tập đồng bộ kiểu dáng với `tht-a` và `tht-m1`, dùng điểm nhấn màu vàng `#d99a1e` của Bảng D1.
   - Hiện ngẫu nhiên 1 câu mỗi lần mở ứng dụng kèm nguồn (`Ca dao`, `Tục ngữ`, `Châm ngôn`, tác giả), tự chuyển nhẹ sau 20 giây, không tràn hay đè nút ở `390px`.
3. **Bịt triệt để lỗ hổng mã PIN:**
   - Nút **"Xem đề mẫu công khai"** đi qua đúng hộp thoại nhập mã PIN như nút **"Vào soạn đề ngay"**.
   - Khóa chặt mọi lối vào khác: 4 nút Soạn nhanh, hàm `openApp`/`switchTab`, đường dẫn có dấu `#` (`#compose`, `#bank`, `#preview`, `#answer`, `#history`, `#about`), tham số truy vấn (`?tab=...`, `?exam=...`), nút quay lại/tiến tới trình duyệt (`hashchange`/`popstate`), phím tắt (`Ctrl/Cmd+P`, `Alt+1..6`) và mọi nút xuất tệp.
   - Giữ nguyên tuyệt đối cơ chế khóa và mã băm SHA-256 hiện có trong `tht-d1/js/pin.js`, không ghi mã PIN ra bất kỳ tệp hay báo cáo nào.
4. **Vẽ lại linh vật thầy giáo trên khung Sân khấu D1:**
   - Vẽ lại `tht-d1/assets/thay-giao-d1.svg` đồng bộ phong cách minh họa nhân vật của `tht-a` và `tht-m1` (cùng tỉ lệ đầu–thân `0.72`, nét viền ấm `#7d3c30`/`#29395b`, mắt sáng có điểm bắt sáng, má hồng, độ bo tròn); vẫn là thầy giáo nam đeo kính, cà vạt vàng D1, vẫy tay thân thiện, cầm máy tính bảng hiển thị 3 khối chuẩn màu Scratch 3; chuyển động nhẹ bằng `transform`/`opacity` và tôn trọng `prefers-reduced-motion`.
5. **Chuẩn hóa màu và mấu nối 3 khối lệnh trên Sân khấu D1 theo Scratch 3:**
   - `Khi bấm lá cờ xanh`: Sự kiện – màu vàng **`#FFBF00`** (dáng khối mũ có mấu nối đáy).
   - `Di chuyển 10 bước`: Chuyển động – màu xanh dương **`#4C97FF`** (có hõm trên và mấu đáy).
   - `Thay đổi Điểm thêm 1`: Biến số – màu cam **`#FF8C1A`** (đã sửa từ màu xanh lá sai trước đây; có hõm trên và mấu đáy).
   - Các khối lệnh minh họa trong 50 hình bước xử lý giữa (`-mid.svg`) cũng dùng đúng màu theo nhóm Scratch 3.
6. **Chuyển động nhẹ 200–350 ms cho 3 nút tròn góc phải:**
   - Nút `VI/EN`: lật nhẹ quanh trục ngang (`rotateX`, 260 ms) rồi hiện chữ mới.
   - Nút giao diện Tự động/Sáng/Tối: xoay nhẹ (`±28°`) và mờ dần (280 ms) sang biểu tượng mới, luôn canh đúng giữa nút.
   - Nút khóa: rung nhẹ khi bấm (280 ms), bật quai khóa lên khi mở khóa thành công (280 ms).
   - Chỉ dùng `transform` và `opacity`, không `blur`, không lặp liên tục, tôn trọng `prefers-reduced-motion`.

---

## 2. Thống kê ngân hàng 300 đề và 650 hình minh họa Bảng D1

| Mức độ | Đề chuẩn gọn (cũ) | Đề dài 2–4 trang (mới) | Tổng số đề | Tổng hình minh họa SVG |
|---|---:|---:|---:|---:|
| **Dễ** | 50 (`D1-E01`–`D1-E50`) | 50 (`D1-E51`–`D1-E100`) | **100** | **200** (2 hình/đề) |
| **Trung bình** | 50 (`D1-M01`–`D1-M50`) | 50 (`D1-M51`–`D1-M100`) | **100** | **200** (2 hình/đề) |
| **Nâng cao** | 50 (`D1-H01`–`D1-H50`) | 50 (`D1-H51`–`D1-H100`) | **100** | **250** (2 hình cho đề cũ · 3 hình cho 50 đề dài mới) |
| **Tổng cộng** | **150** | **150** | **300** | **650** |

---

## 3. Kết quả kiểm tra trước khi gửi (Mục 7)

### 3.1. Kiểm duyệt tự động (`scripts/validate_d1.py`)
```text
Đã kiểm tra 300 đề: Dễ=100, Trung bình=100, Nâng cao=100 (Đề dài: 150) | Hình minh họa hợp lệ: 650/650
ĐẠT 0 LỖI! Toàn bộ 300 đề và 650 hình minh họa D1 hợp lệ.
```
- Xác nhận đủ 8 phần cho toàn bộ 150 đề dài mới, đủ 650 tệp SVG tồn tại trên đĩa, tổng điểm từng đề đúng `10,0`, không có từ cấm (`đập`, `hot`, `game`, `lậu`, `ném`, `trộm`, `bắn`, không tên công cụ AI), không trùng tên đề và không sao chép nguyên văn đề nguồn.

### 3.2. Số trang PDF A4 thực tế và xuất Word/ZIP của 3 đề dài mới đại diện
| Mã đề | Tên sản phẩm | Mức độ | Số trang PDF A4 | Ảnh nhúng trong Word (`.docx`) | SVG trong ZIP (`04_Minh_hoa/`) |
|---|---|---|---:|---:|---:|
| `D1-E51` | CHÚ MÈO DẠO CẦU RỒNG | Dễ | **2 trang** (Tải PDF) | 2 PNG (`hinh1.png`, `hinh2.png`) | 2 SVG |
| `D1-M51` | CHUYẾN PHÀ SÔNG HÀN XANH | Trung bình | **3 trang** (Tải PDF) | 2 PNG (`hinh1.png`, `hinh2.png`) | 2 SVG |
| `D1-H51` | CHIẾN DỊCH SÔNG HÀN XANH | Nâng cao | **3 trang** (Tải PDF) | 3 PNG (`hinh1.png`–`hinh3.png`) | 3 SVG (có bước giữa) |

Tất cả 3 đề dài mới đều đạt đúng khung **2 đến 4 trang A4** bằng nút **Tải PDF (.pdf)** trực tiếp trong ứng dụng: cắt trang thông minh theo ranh giới hàng bảng/mục danh sách/tiêu đề, lề trên–dưới đồng đều trên mọi trang, giữ tỉ lệ 1:1, không cắt chữ hay hàng bảng và không sinh trang trắng thừa.

### 3.3. Kết quả thử lỗ hổng mã PIN (khi chưa mở khóa)
Đã kiểm thử tự động 13 kịch bản truy cập trái phép trên Chrome khi ở trạng thái khóa:
- Bấm **"Xem đề mẫu công khai"** (`#btnPublicBank`): mở hộp thoại PIN, `#appShell` vẫn ẩn -> **ĐẠT**.
- Bấm **"Vào soạn đề ngay"** (`#btnStartApp`): mở hộp thoại PIN, `#appShell` vẫn ẩn -> **ĐẠT**.
- Bấm cả 4 nút **Soạn nhanh** (`Ngẫu nhiên 1 đề`, `Mức Dễ`, `Mức Trung bình`, `Mức Nâng cao`): cả 4 đều mở hộp thoại PIN -> **ĐẠT**.
- Gọi trực tiếp `D1App.openApp('bank')` và `D1App.switchTab('preview')`: mở hộp thoại PIN, không mở giao diện bên trong -> **ĐẠT**.
- Đổi hash URL (`#compose`, `#bank`, `#preview`, `#answer`) và tải trực tiếp đường dẫn `index.html?tab=bank#compose`: giữ màn chào, mở ngay hộp thoại PIN -> **ĐẠT**.

### 3.4. Kiểm chứng tệp Scratch 3 (`.sb3` / `.sprite3`)
- **Kiểm chứng tự động 100% 300 đề (900 tệp Scratch):** 0 lỗi cấu trúc ZIP, 0 lỗi MD5 tài nguyên, 0 lỗi liên kết khối lệnh.
- **Mở thử trực tiếp đáp án `.sb3` của 3 đề dài mới trên Scratch 3 (`scratch.mit.edu/projects/editor/`):**
  1. **`D1-E51_dap_an.sb3` (*CHÚ MÈO DẠO CẦU RỒNG* – Dễ):** Nạp sạch không lỗi, đủ 2 nhân vật (`Mèo nhỏ`, `Ngôi sao sáng`), 2 phông nền, 2 biến (`Điểm`, `Thời gian`); bấm cờ xanh đồng hồ đếm ngược `45 → 43`.
  2. **`D1-M51_dap_an.sb3` (*CHUYẾN PHÀ SÔNG HÀN XANH* – Trung bình):** Nạp sạch không lỗi, đủ 4 nhân vật (`Thuyền thu gom`, `Chai nhựa nổi`, `Khúc gỗ trôi`, `Nút Bắt đầu`), 3 biến (`Điểm`, `Thời gian`, `Năng lượng`); bấm cờ xanh & `BẮT ĐẦU` vật rơi hoạt động mượt, đồng hồ chạy `50 → 48`.
  3. **`D1-H51_dap_an.sb3` (*CHIẾN DỊCH SÔNG HÀN XANH* – Nâng cao):** Nạp sạch không lỗi, đủ 5 nhân vật (`Thuyền sinh thái`, `Chai nhựa nổi`, `Phù hiệu xanh`, `Khúc gỗ trôi`, `Nút Bắt đầu`), 3 phông nền, 4 biến (`Điểm`, `Thời gian`, `Năng lượng`, `Cấp độ`); bấm cờ xanh & `BẮT ĐẦU` các bản sao rơi đúng kịch bản, đồng hồ đếm `60 → 58`, `Điểm` tăng `0 → 4`.

### 3.5. Kiểm chứng ngoại tuyến & bộ test tự động
- Chế độ ngắt mạng hoàn toàn (`offline=true` trên Chrome): **0** yêu cầu mạng ngoài, **0** lỗi console, tràn ngang `0px` trên 1280px và 390px.
- Bộ kiểm thử `tht-d1/test-bank-and-scratch.cjs` và `tht-d1/test-export-and-history.cjs` đã cập nhật cho 300 đề, 650 SVG, đề dài 8 phần và vượt qua kiểm tra cú pháp V8.

---

## 4. Danh sách ảnh chụp kiểm chứng Đợt 3

- Màn hình chào 1280px (Sáng, có câu châm ngôn và thầy giáo mới): `dot3-welcome-1280-light.png`
- Cận cảnh Sân khấu D1 (3 khối đúng màu Scratch 3 `#FFBF00`/`#4C97FF`/`#FF8C1A` có mấu nối & thầy giáo mới): `dot3-stage-closeup.png`
- Màn hình chào điện thoại dọc 390px (Sáng & Tối): `dot3-welcome-390-light.png`, `dot3-welcome-390-dark.png`
- Trang PDF A4 đề dài Nâng cao mới `D1-H51` (đủ 3 hình minh họa & bảng nhân vật): `dot3-pdf-D1-H51-1.png`, `dot3-pdf-D1-H51-2.png`
- Chạy thực tế đáp án `D1-H51_dap_an.sb3` trên Scratch 3: `final_step_24.png`
