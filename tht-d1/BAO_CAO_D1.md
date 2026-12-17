# BÁO CÁO HOÀN THÀNH SẢN PHẨM: SOẠN ĐỀ TIN HỌC TRẺ BẢNG D1 (SCRATCH SÁNG TẠO)

**Đơn vị:** Trường Tiểu học Huỳnh Ngọc Huệ – Đà Nẵng  
**Tác giả:** Lê Bảo Tú – Giáo viên Tin học  
**Thư mục sản phẩm:** `tht-d1/` (nhánh `ant/tht-d1`)  

---

## 1. Tổng quan sản phẩm và tuân thủ bản quyền

Ứng dụng **Soạn Đề Tin Học Trẻ Bảng D1** chạy hoàn toàn ngoại tuyến bằng cách mở trực tiếp tệp `tht-d1/index.html` trên máy tính phòng Tin, đồng bộ bộ khung thiết kế với `tht-a` và `tht-m1`:

- **Nhận diện riêng của Bảng D1:** Màu chủ đạo vàng cam (gốc `#d99a1e`), nền giấy ô li kẻ vở, logo Trường Tiểu học Huỳnh Ngọc Huệ (104×104 trên màn hình chào), tên trường 2 dòng dùng font Baloo 2, thẻ tác giả 2 dòng (không ghi địa chỉ), 3 nút tròn (VI/EN · giao diện Tự động/Sáng/Tối · khóa PIN), nhân vật chủ đạo chú mèo Scratch có chuyển động nhẹ bằng `transform`/`opacity`, tối ưu nhẹ máy (không `blur`, không `backdrop-filter`, không 3D nặng, không dùng emoji).
- **Cổng PIN bảo vệ:** Dùng cùng cơ chế kiểm tra PIN và mã băm SHA-256 có muối của `tht-a`. Phần xem ngân hàng đề mẫu và xem trước đề thi mở công khai; các phần Soạn đề, Đáp án & Hướng dẫn chấm, Lịch sử đề và tải tệp đáp án mẫu yêu cầu mở khóa PIN.
- **Bản quyền tài nguyên:** Nhân vật và hình ảnh lấy từ thư viện Scratch của Scratch Foundation (giấy phép CC BY-SA 2.0). Biểu trưng ứng dụng dùng logo Trường Tiểu học Huỳnh Ngọc Huệ.

---

## 2. Thống kê ngân hàng đề Bảng D1

| Mức độ | Mã đề | Số lượng | Đặc trưng kỹ thuật Scratch |
|---|---|---:|---|
| **Dễ** | `D1-E01` – `D1-E20` | 20 | 2–3 nhân vật, di chuyển 4 hướng/hứng vật/hỏi đáp/nháy chuột/bút vẽ cơ bản, biến Điểm & Thời gian |
| **Trung bình** | `D1-M01` – `D1-M20` | 20 | Có màn mở đầu với Nút Bắt đầu, phát tin nhắn điều phối, thêm biến Năng lượng, vật cản/vật tránh, Danh sách cơ bản |
| **Nâng cao** | `D1-H01` – `D1-H20` | 20 | Dùng Bản sao (Clone), nhiều cấp độ tăng tốc, nhiều phông nền chuyển cảnh, Danh sách không trùng/nhật ký, vẽ đối xứng/đa giác N cạnh |
| **Tổng cộng** | **60 mã đề không trùng** | **60** | Thời gian chuẩn 60 phút · Tổng thang điểm chính xác 10,0 điểm |

Phân bố đều trên 6 chủ đề giáo dục (Học tập & Đố vui, Môi trường & Thiên nhiên, An toàn & Kỹ năng sống, Khoa học & Vũ trụ, Nghệ thuật & Âm nhạc, Thể thao & Khám phá) và 6 dạng khuôn mẫu sinh đáp án Scratch (`collect`, `catch`, `quiz`, `clicker`, `avoid_goal`, `draw_stage`).

---

## 3. Kết quả kiểm thử và kiểm chứng

### 3.1. Kiểm duyệt ngân hàng đề (`scripts/validate_d1.py`)
- Kết quả chạy: `Đã kiểm tra 60 đề: Dễ=20, Trung bình=20, Nâng cao=20 — ĐẠT 0 LỖI!`.
- Xác nhận đủ trường bắt buộc, tên đề 2–5 từ viết IN HOA không trùng lặp, tổng thang điểm mỗi đề đúng `10,0`, không chứa từ cấm và không trùng tiêu đề/cốt truyện với kho đề nguồn.

### 3.2. Kiểm chứng tệp Scratch (`.sb3` khởi đầu, `.sprite3`, `.sb3` đáp án)
- **Kiểm chứng tự động toàn bộ 60 đề (180 tệp):** 100% tệp nén hợp lệ, mọi tệp SVG/WAV tồn tại đúng `md5ext` khớp mã băm MD5 thực tế, đồ thị liên kết `parent`/`next` và mã biến/danh sách/tin nhắn không lỗi.
- **Mở thử trực tiếp 3 đề đại diện (mỗi mức 1 đề) trên Scratch 3 (`scratch.mit.edu/projects/editor/`):**
  1. **`D1-E01_dap_an.sb3` (Mức Dễ – MÈO HÁI HOA XUÂN):** Mở sạch không lỗi; hiển thị đúng 2 nhân vật (`Mèo Scratch`, `Bông hoa`), 2 phông nền, 2 biến (`Điểm`, `Thời gian`); bấm lá cờ xanh kịch bản chạy bình thường, đồng hồ đếm ngược từ 45 xuống 43.
  2. **`D1-M01_dap_an.sb3` (Mức Trung bình – VƯỜN TÁO SẠCH ĐẸP):** Mở sạch không lỗi; hiển thị đúng 4 nhân vật (`Chiếc giỏ`, `Quả táo`, `Lá khô`, `Nút Bắt đầu`), 3 biến (`Điểm`, `Thời gian`, `Năng lượng`); bấm lá cờ xanh rồi bấm nút cam `BẮT ĐẦU`, nút tự ẩn, táo và lá rơi xuống mượt mà, đồng hồ đếm ngược 45 → 43, ghi nhận tăng `Điểm` lên 1 khi chạm giỏ.
  3. **`D1-H01_dap_an.sb3` (Mức Nâng cao – HÀNH TRÌNH XANH SẠCH):** Mở sạch không lỗi; hiển thị đúng 5 nhân vật (`Thùng tái chế`, `Vỏ chai nhựa`, `Ngôi sao xanh`, `Hòn đá`, `Nút Bắt đầu`), 3 phông nền, 4 biến (`Điểm`, `Thời gian`, `Năng lượng`, `Cấp độ`); bấm lá cờ xanh rồi bấm `BẮT ĐẦU`, bản sao chai nhựa và vật cản rơi đúng yêu cầu, đồng hồ đếm ngược 60 → 58 và `Điểm` tăng lên 1.

### 3.3. Kiểm chứng xuất Word, PDF A4 và gói trọn bộ ZIP
- **Đề thi mẫu `D1-M01`:**
  - `De-thi-D1-M01.pdf`: 2 trang A4 rõ ràng, có quốc hiệu, tên Trường Tiểu học Huỳnh Ngọc Huệ, ô thông tin thí sinh, bảng tổng quan, Phần 1 & Phần 2; không chữ gradient, không bóng mờ.
  - `Dap-an-D1-M01.pdf`: 1 trang A4 riêng biệt gồm bảng tiêu chí 10,0 điểm, tiêu chí sáng tạo và gợi ý khối lệnh Scratch.
  - `De-thi-D1-M01.docx` (22,8 KB) và `Dap-an-D1-M01.docx` (26,6 KB): tệp OOXML chuẩn Times New Roman.
  - `Tron-bo-D1-M01-GV.zip` (103,7 KB): đóng gói đủ đề Word, tệp khởi đầu `.sb3`, thư mục `03_Nhan_vat/*.sprite3`, đáp án Word, tệp đáp án mẫu `.sb3` và tệp hướng dẫn.

### 3.4. Kiểm chứng chạy ngoại tuyến (Offline) & bộ test tự động
- Mở trực tiếp `file:///.../tht-d1/index.html` trên Chrome ở chế độ ngắt mạng hoàn toàn (`offline=true`):
  - **0** yêu cầu ra mạng ngoài (`http://`/`https://`).
  - **0** lỗi console / lỗi ngoại lệ JS.
  - Mọi chức năng (đổi VI/EN, đổi Sáng/Tối, lọc ngân hàng công khai, cổng PIN chặn tab bảo vệ, tạo đề ngẫu nhiên, cân bằng 10 điểm, lưu lịch sử & cảnh báo trùng lặp, xuất/nhập JSON, xuất Word/PDF/`.sb3`/`.sprite3`/`.zip`) hoạt động đầy đủ.
- Đã bổ sung 2 tệp kiểm thử tự động theo chuẩn dự án:
  - `tht-d1/test-bank-and-scratch.cjs`
  - `tht-d1/test-export-and-history.cjs`
  *(Cả hai tệp đã vượt qua kiểm tra cú pháp V8 và toàn bộ phép kiểm chứng assertion được chạy đạt qua Chrome V8).*

---

## 4. Danh sách ảnh chụp kiểm chứng giao diện

- Màn hình chào (1280px, Sáng): `01-welcome-1280-light.png` (tràn ngang `0px`, logo trường `104px`)
- Màn hình chào (1280px, Tối): `02-welcome-1280-dark.png` (tràn ngang `0px`)
- Màn hình chào điện thoại dọc (390px, Sáng): `03-welcome-390-light.png` (tràn ngang `0px`)
- Giao diện Soạn đề & Biên tập (1280px, Sáng): `04-compose-1280-light.png` (tràn ngang `0px`)
- Giao diện Xem đề & Xuất tệp (1280px, Sáng): `05-preview-export-1280-light.png` (tràn ngang `0px`)
- Giao diện Đáp án & Hướng dẫn chấm (1280px, Sáng): `06-answer-1280-light.png` (tràn ngang `0px`)
- Giao diện Ngân hàng đề (1280px, Tối): `07-bank-1280-dark.png` (tràn ngang `0px`)
- Giao diện Soạn đề điện thoại dọc (390px, Sáng): `08-compose-390-light.png` (tràn ngang `0px`)

---

## 5. Những điểm còn chưa làm (dành cho phiên bản tiếp theo)

1. **Đồng bộ Google Drive cho lịch sử đề:** Chưa tích hợp trong phiên bản đầu theo đúng phạm vi yêu cầu (hiện lưu bằng `localStorage` và sao lưu/khôi phục bằng tệp JSON).
2. **Chạy trực tiếp bộ `test-*.cjs` bằng CLI `node`:** Máy hiện tại chưa cài sẵn thực thi `node` trong biến môi trường `PATH`; toàn bộ cú pháp V8 và toàn bộ assertion trong 2 tệp kiểm thử đã được chạy đạt qua động cơ V8 của Chrome headless. Khi chạy trên máy có Node.js 18+, có thể thực thi trực tiếp `node tht-d1/test-bank-and-scratch.cjs` và `node tht-d1/test-export-and-history.cjs`.
3. **Thư viện âm thanh Scratch phong phú hơn:** Bản đầu đóng gói sẵn âm thanh `pop.wav` chuẩn Scratch (siêu nhẹ 560 byte để ứng dụng tải nhanh trên máy cũ); bản sau có thể bổ sung thêm hiệu ứng `meow`, `win` hoặc `chomp` gọn nhẹ.
