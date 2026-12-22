# Kho Scratch D1 · Tiến độ

## Đợt mẫu sau PR #53

Nhánh `codex/kho-scratch-khung-moi` tách từ `main` tại `d64c69b`. Chỉ sửa `tht-d1/kho-scratch/`. Dừng ở đợt mẫu để thầy dùng thử. Chờ thầy nhắn “mẫu đạt, chạy hết” trước khi làm đợt 1.

- 100 bài có cảnh mẫu, bài hoàn chỉnh, bản tìm lỗi và hai phiếu A4. Tệp Scratch sinh tại máy khi tải. Tải theo loại, tối đa 25 bài một gói. Giữ hình của 10 mẫu đầu mỗi nhóm.
- Viết lại S002, S059, S102, S152, S207, S253, S305, S352, S410, S460. S253 đổi từ “Đèn phím phải” sang “Đèn đọc sách” vì học sinh bấm đèn. S305 ở mức 4 và S352 ở mức 3 theo độ dài và số nhân vật. Chỉ S460 có sẵn lệnh của bốn vé trong cảnh mẫu.
- `KE_HOACH_500.md` có 500 mã và tên riêng, mỗi nhóm 50 bài chia theo năm mức lần lượt 10, 10, 12, 10, 8. Có 400 bài mới ở bước lập kế hoạch. `do-hoa/NHU_CAU_VAT_THE.md` mô tả 20 mã vật thể với 23 hình SVG tạm.
- Mở `tht-d1/kho-scratch/index.html` sau khi tải và giải nén nhánh, giữ thư mục `tht-d1/assets` cạnh `kho-scratch`. Thử S059 để xem thư theo chim, S305 để đối chiếu nút Chạy với mũi tên phải và S460 để xem phần cho sẵn.

## Kết quả kiểm thử

| Mục | Số đạt | Cách kiểm |
|---|---|---|
| 1. Ba bản | 100/100 bài | Nạp 300/300 tệp qua scratch-vm, kiểm cấu trúc khối, biến, danh sách, hình và âm thanh. |
| 2. Cảnh mẫu | 100/100 | 99 cảnh trống lệnh, 1 cảnh chỉ giữ phần đã khai báo. Đối chiếu tài nguyên và ghi chú. |
| 3. Từng bước | 100/100 | Ghép lại các đoạn lệnh theo thứ tự bước rồi so với khối trong bản hoàn chỉnh. |
| 4. Chạy hai lần | 100/100 | Mỗi lượt đạt ít nhất ba điều kiện riêng sau khi bấm cờ. |
| 5. Giây đầu | 100/100 | Ghi nhận thay đổi trạng thái sân khấu, lời nói hoặc lệnh âm thanh trong máy ảo. |
| 6. Điều khiển | 10/10 mẫu, 80/100 toàn kho không cần nhập câu trả lời | Mô phỏng bấm nhân vật, con trỏ và cờ. 20 bài cũ dùng trả lời bằng sự kiện ANSWER. Không bài nào buộc dùng phím cách. S305 thử thêm mũi tên phải. |
| 7. Tìm lỗi | 100/100 | 147/147 lỗi bật riêng làm trượt ít nhất một điều kiện. 100 bản có lỗi đều trượt và 100 bản khôi phục theo dữ liệu đáp án đều đạt. |
| 8. Quy mô và vật thể | 10/10 mẫu, 12/100 toàn kho đạt quy mô | S054 và S303 cũng đạt. Tên nhân vật và vật thể khớp kế hoạch ở 100/100 bài. |
| 9. Trùng lặp và từ ngữ | 100/100 | So cấu trúc lệnh và đầu vào, toàn bộ chuỗi hướng dẫn, tiêu đề 200 thử thách và quét từ cấm. Phép so trùng không đánh giá được độ khác nhau về ý tưởng. |
| 10. Phiếu A4 | 100/100 bài, 800/800 lượt | Hai phiếu × hai giao diện × hai trình duyệt. Mỗi phiếu một trang, chữ trong lề và không có mảng đen vượt ngưỡng kiểm tra. |

Đã xem 10 ảnh ghép `review/nhom-01.jpg` đến `nhom-10.jpg`. Ba cảnh mỗi bài được dựng từ trạng thái máy ảo, hình trong kho và chú thích rút gọn. Đây là ảnh minh họa. Đã kiểm tra trên Chromium việc hiện 24 thẻ rồi thêm 24 thẻ, ba gói 25 bài, ba nút tải của S059 và năm thẻ nội dung ở chiều rộng 390 px.

## Bài cần làm tiếp

`npm test` chặn ở mục 8 với 88 bài dưới đây. Đây là các bài ngoài 10 mẫu viết lại, gồm cả những bài đầu nhóm đã giữ hình. Đợt 1 theo kế hoạch viết lại 80 bài còn lại của lô 90. Cần tiếp tục rà độ rõ của câu chuyện, lời hướng dẫn còn dùng chung mẫu câu, cách nhập nhiều giá trị và phản hồi khi nhập sai trên các bài cũ.

- Nhóm 1 · S001, S003, S004, S005, S006, S007, S008, S009, S010
- Nhóm 2 · S051, S052, S053, S055, S056, S057, S058, S060
- Nhóm 3 · S101, S103, S104, S105, S106, S107, S108, S109, S110
- Nhóm 4 · S151, S153, S154, S155, S156, S157, S158, S159, S160
- Nhóm 5 · S201, S202, S203, S204, S205, S206, S208, S209, S210
- Nhóm 6 · S251, S252, S254, S255, S256, S257, S258, S259, S260
- Nhóm 7 · S301, S302, S304, S306, S307, S308, S309, S310
- Nhóm 8 · S351, S353, S354, S355, S356, S357, S358, S359, S360
- Nhóm 9 · S401, S402, S403, S404, S405, S406, S407, S408, S409
- Nhóm 10 · S451, S452, S453, S454, S455, S456, S457, S458, S459

## Giới hạn kiểm tra

scratch-vm chạy không có bộ dựng hình và loa. Kiểm lời gọi âm thanh, nét bút, thời gian và va chạm bằng mô phỏng. Bấm nhân vật bằng sự kiện trong máy ảo nên chưa xác nhận vùng chạm thực. Chưa thử trực tiếp trên iPad, iPhone, Scratch Desktop, máy phòng Tin, loa và máy in giấy. WebKitGTK mở trực tiếp bằng `file://`. Chromium bị chặn mở đường dẫn tệp trong môi trường này nên Playwright đọc tài nguyên trên đĩa để đáp ứng yêu cầu localhost, không cần máy chủ hoặc mạng.

## Chạy lại

1. Dùng Node.js 24, chạy `npm ci` và `python3 -m pip install -r tests/requirements.txt` trong thư mục này. Dùng Chromium hệ thống hoặc cài bằng `python3 -m playwright install chromium`.
2. Kiểm in trên Linux cần GTK 3, PyGObject, WebKitGTK 4.1 cùng gói `gir1.2-webkit2-4.1`, máy in PDF “Print to File” của GTK và màn hình X hoặc Xvfb. Đặt `GTK_PYTHON` nếu trình Python có PyGObject khác `/usr/bin/python3`.
3. `npm test` kiểm toàn kho và dừng khi có lỗi. `npm run test:vm` chạy riêng phần Scratch. `npm run test:sample` kiểm cả 100 bài và in phiếu, chỉ cho phép các bài cũ đã nêu thiếu quy mô. Chạy `python3 tests/print.py` để kiểm riêng phần in.
4. Sau khi thay SVG, chạy `node vat-the.cjs`. Dùng `RECORD=1 npm run test:sample` khi cần dựng lại `frames.js` và ảnh ghép, rồi xem từng ảnh. Khi thêm bài thứ 11 mỗi nhóm, cần chia lại lô in trong `tests/` vì hiện mỗi nhóm có 10 bài.

<details>
<summary>Nhật ký cũ của đợt 100 dự án trước PR #53</summary>

Nhánh codex/kho-scratch, PR #52. Chỉ làm 100 dự án. Mười mẫu giữ nguyên bản hoàn chỉnh.

| Mã | Dự án | Nhóm |
| --- | --- | --- |
| S001 | Tàu qua đảo | 1 |
| S051 | Mầm cây thức giấc | 2 |
| S101 | Tiếng chuông đôi | 3 |
| S151 | Đường đua hình vuông | 4 |
| S201 | Quầy bán cam | 5 |
| S251 | Đèn báo nhiệt | 6 |
| S301 | Hứng sao rơi | 7 |
| S351 | Săn ngọc hai tầng | 8 |
| S401 | Một ngày bên biển | 9 |
| S451 | Trạm phân loại | 10 |


## Mở và kiểm tra

Giữ nguyên cấu trúc kho để trang đọc được logo và phông ở thư mục assets của D1. Mở index.html trực tiếp, chọn một thẻ, tải tệp rồi mở trong Scratch 3. Chọn nhóm trên trang chính để tải cả hai phiên bản trong một ZIP. Khi chiếu, dùng phím trái, phải và Esc hoặc các nút trên màn hình.

Chạy trong thư mục này với Node.js 24, cài công cụ bằng `npm install --no-package-lock` rồi chạy `npm test`. Mỗi dòng cho một mã có ba nhóm kết quả theo thứ tự hoàn chỉnh, tìm lỗi, đã sửa. Mỗi bản tìm lỗi phải có ít nhất một giá trị false.

Kiểm từng lô trên toàn bộ mã đã thêm. Mỗi bài chạy ba lần bằng scratch-vm với phím, chuột và đồng hồ giả lập. Kiểm bản đúng, bản có lỗi phải trượt và bản sửa phải đạt. Dùng mô phỏng cảm biến giao nhau, kích thước, nét vẽ và âm thanh. Chưa thử Scratch trên máy thật.

## Nhật ký

- Lô 1 · 28/100 đã kiểm đạt, không còn lỗi kiểm tự động. Lô 2 thêm 18 bài, mỗi nhóm 1–2 bài. Mã mới gồm S002 S003 S052 S053 S102 S103 S152 S153 S202 S203 S252 S253 S302 S303 S352 S353 S402 S452.

- Lô 2 · 46/100 đã kiểm đạt, không còn lỗi kiểm tự động. Lô 3 bổ sung 18 bài, ưu tiên các nhóm chưa đủ 5 bài. Mã mới gồm S004 S005 S054 S055 S104 S105 S154 S155 S204 S205 S254 S255 S304 S354 S403 S404 S453 S454.

- Lô 3 · 64/100 đã kiểm đạt, không còn lỗi kiểm tự động. Lô 4 thêm 18 bài, mỗi nhóm 1–2 bài. Mã mới gồm S006 S007 S056 S057 S106 S107 S156 S157 S206 S256 S305 S306 S355 S356 S405 S406 S455 S456.

- Lô 4 · 82/100 đã kiểm đạt, không còn lỗi kiểm tự động. Lô cuối thêm S010, S060 và hai mã còn lại mỗi nhóm 3 đến 10. Mã mới gồm S008 S009 S058 S059 S108 S158 S207 S208 S257 S258 S307 S308 S357 S358 S407 S408 S457 S458.

Đối chiếu 10 mẫu với 34ab4e1 cho kết quả giống nhau từng byte ở project.json và từng tài nguyên giải nén. Chromium ngoại tuyến đã thử 100 trang chi tiết ở chiều rộng 390 px, 100 phiếu A4 một trang, ZIP của nhóm 3 và ZIP toàn kho 200 tệp. Ảnh ở review/ là ảnh chụp kích thước mô phỏng. Chưa thử iPhone, iPad, MacBook, máy phòng Tin, loa hay máy in thật.

- Lô 5 · 100/100 đã kiểm đạt, không còn lỗi kiểm tự động. Đã đủ 10 bài mỗi nhóm, dừng ở 100 và chờ thầy duyệt. Mã mới gồm S010 S060 S109 S110 S159 S160 S209 S210 S259 S260 S309 S310 S359 S360 S409 S410 S459 S460.

</details>
