# Kiểm lại 80 bài của PR #55

D có thể đối chiếu trực tiếp [bảng kết quả](SAN_KHAU.md), [ảnh đổi thẻ](doi-the.jpg), [ảnh tự lắp](tu-lap.jpg) và [10 cặp phiếu HS/GV](Phieu-5-muc.pdf).

## Ảnh đầu, giữa và cuối

| Bài theo thứ tự trong nhật ký | Ảnh sân khấu Scratch |
|---|---|
| 1–20 · S003 đến S106 | [Lô 1](lo-1.jpg) |
| 21–40 · S107 đến S210 | [Lô 2](lo-2.jpg) |
| 41–60 · S252 đến S356 | [Lô 3](lo-3.jpg) |
| 61–80 · S357 đến S459 | [Lô 4](lo-4.jpg) |

Ảnh chụp lúc bắt đầu, ngay sau thao tác đầu hoặc trong lúc giữ chuột, rồi khi lệnh đã chạy xong. Ở bài cho kết quả tức thì, ảnh giữa và cuối có thể giống nhau. Bài chờ hai giây có thể chưa đổi hình ở ảnh giữa. Với bài âm nhạc, xem thêm kết quả kiểm lệnh phát âm trong VM.

## Mười mục kiểm

| Mục | Kết quả Đợt 1 | Phạm vi |
|---|---|---|
| 1. Tệp, khối, tài nguyên | 80/80 | Nạp 240 SB3, kiểm hình, âm, biến, khối |
| 2. Cảnh mẫu | 80/80 | Cả năm mức đều để trống lệnh |
| 3. Ráp bài | 80/80 bằng mã | Ghép lại từng đoạn trong hướng dẫn, so chồng lệnh, biên dịch rồi so khối với đáp án. Ráp riêng ba bài trong Scratch Blocks |
| 4. Kết quả, cờ lần hai | 80/80 | Từ ba điều kiện riêng mỗi bài, chạy hai lượt |
| 5. Phản hồi đầu lượt | 80/80 | Kiểm trạng thái trong giây đầu bằng VM |
| 6. Chuột và chạm | 80/80 trên trình duyệt | Chromium, Scratch GUI 5.3.0 và WebGL qua SwiftShader. Có 42 bài bấm vật, 14 bài chọn thẻ và 24 bài dùng vị trí hoặc giữ chuột |
| 7. Tìm lỗi | 80/80 | 118 lỗi riêng trong 80 bài, từng lỗi phải làm hỏng điều kiện. Sửa, so lại khối và chạy |
| 8. Mức và vật thể | 80/80 | Mức 1 đến 5 lần lượt 17, 25, 27, 9, 2 bài. Kiểm khối, nhân vật, mã, khung, tâm và trang phục |
| 9. Khác biệt | 80/80 theo bộ kiểm | So cấu trúc, hướng dẫn, 160 thử thách và từ cấm. D xem thêm khác biệt sư phạm qua ảnh và lượt chơi |
| 10. Phiếu | 80/80 | 640 trang thuộc đợt này trong [800 trang đã kiểm](A4.md). Mỗi phiếu một A4, kiểm biên chữ, mảng đen và dòng viết trên Chromium và WebKitGTK, cả sáng và tối |

## Các ca nên xem

- S202 chọn 10 được hai đĩa 5 viên, đổi sang 6 được hai đĩa 3 viên. S203 và S204 dùng vị trí tay. S205 leo bậc, S206 nhảy tới lá, S208 thử từng ước, S209 ghép hai chữ số, S210 tiến qua sáu lần cộng.
- S260 bấm 4 rồi 6 liên tiếp chỉ mở chốt trái, Cú giữ nguyên dáng, trời còn sáng. Bấm lại cờ rồi chọn 6 mở cả hai chốt và đổi sang đêm. S353 chỉ nhận thẻ đầu khi trời tối.
- S404 thả tay ra 40 m, giữ tay ra 60 m. S408 hai hộp giấy về trái, chai nhựa về phải.
- S452 thử giỏ 7 trước rồi bấm cờ, trao 3 và 7 được 10. S453 vé A và Thỏ ra khỏi hàng, Rùa và vé B tiến lên. S454 chỉ thẻ 2, 8 xuống hàng dưới. S455 chọn 4 và 6 được hai dãy hạt khác nhau.
- S456 thu vé 3, 2, 1 thành M321. S457 bấm đồng hồ cho ba bạn chạy cùng lúc, kỷ lục 8 giây. S458 lật ra 1, 2, 2, 1. S459 chấm 7, 8, 9 được tổng 24, hai phiếu đạt, trung bình 8.

[Nhật ký 80 bài](luot-choi.json) ghi lần lượt trạng thái đầu, thử khác, sau cờ mới và kết quả. Mỗi trạng thái lưu tên, x, y, chỉ số trang phục từ 0 của từng đối tượng, rồi các biến và lời nói. Bấm nền ở bài một nút kiểm tra bài chưa chạy. Một số lựa chọn khác vẫn là đáp án hợp lệ.

[14 ca bấm nhanh](bam-nhanh.json) dùng chuỗi trái, phải, phải với khoảng chờ 45 ms giữa hai cú bấm. Bài khóa lượt phải giữ lựa chọn đầu. Bài cho phép đổi thẻ phải nhận lựa chọn cuối. [7 ca bấm lại](bam-lai.json) thử thêm chuột rồi chạm vào vật vừa dùng sau khi hoàn thành. So biến, vị trí và trang phục với trạng thái kết thúc.

[Ba bài tự lắp](tu-lap.json) dùng cảnh mẫu thật và công thức nhập riêng trong `tests/student_blocks.py`. Scratch Blocks lắp 4 chồng S202, 8 chồng S260, 1 chồng S404. Sau đó thử cả hai lựa chọn và đặt lại. Đây là kiểm tự động, chưa có học sinh tự kéo từng khối, chưa thử màn hình cảm ứng vật lý, nghe loa thật hay in ra giấy.

## Chạy lại trong thư mục kho-scratch

```sh
npm run test:sample
python3 -B tests/check_stage_log.py
ROUND_ONE=1 SCRATCH_GUI=/duong-dan/gui STAGE_DIR=/tmp/san-khau python3 -B tests/stage.py
ROUND_ONE=1 STUDENT=1 SCRATCH_GUI=/duong-dan/gui STAGE_DIR=/tmp/tu-lap python3 -B tests/stage.py S202 S260 S404
npm test
```

Cần thư mục Scratch GUI chứa package/dist và node_modules với React, React DOM. Lệnh kiểm nhật ký đọc dữ liệu đã lưu. Hai lệnh stage.py mở Scratch GUI. Kiểm in cần Playwright, Chromium, PyMuPDF, NumPy và phiên đồ họa chạy WebKitGTK 4.1. Có thể đặt GTK_PYTHON tới Python có PyGObject.

[Xem nhật ký lệnh](kiem-thu.txt). Lệnh cuối vẫn chặn mười bài đầu nhóm chưa đủ kích thước. Không tính các bài này vào 80 bài của Đợt 1.
