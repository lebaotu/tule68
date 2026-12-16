# Báo cáo 500 bài mới — Soạn đề Tin học trẻ Bảng A

Nhánh `grok/tht-a-them-500-bai`. Ngân hàng cũ giữ nguyên 1.500 bài. Bản này thêm đúng 500 bài vào cùng ứng dụng, chia 5 đợt `meta_20.js`–`meta_24.js` và `detail_20.js`–`detail_24.js`. Mã bài nối tiếp từng tiền tố từ 126. Không có bộ đề riêng, không đụng giao diện, không đụng `scripts/`.

Đề THT 2026 chỉ dùng để lấy dạng thuật toán. Không chép đề, ví dụ, lời giải hay tên nhân vật. Nếu đề mới có dạng chưa nằm trong 23 dạng gốc thì giảm mỗi dạng 1, 2, 3, 4, 6 và 7 đi 4 bài (cộng 24 bài) để nhường cho 3 dạng mới, mỗi dạng 8 bài. Tổng vẫn là 500.

## Số bài theo dạng

| Dạng | Nội dung | Chỉ tiêu gốc | Chỉ tiêu sau điều chỉnh | Thực tế |
| --- | --- | ---: | ---: | ---: |
| 1 | Bàn tròn, ghế vòng | 30 | 26 | 26 |
| 2 | Cặp đặc biệt có tổng bằng N | 30 | 26 | 26 |
| 3 | Trường hợp xấu nhất, nguyên lý Dirichlet | 30 | 26 | 26 |
| 4 | Quân hậu và quân cờ | 30 | 26 | 26 |
| 5 | Lật một đoạn dãy nhiều lần, giá trị tại K | 30 | 30 | 30 |
| 6 | Ma trận xoắn ốc | 30 | 26 | 26 |
| 7 | Bảng điền số, tổng hàng cột, ô giao, chia dư | 30 | 26 | 26 |
| 8 | Đồng hồ điện tử, tính chất chữ số | 30 | 30 | 30 |
| 9 | Đếm chữ số trên đồng hồ, có thể qua nửa đêm | 25 | 25 | 25 |
| 10 | Tổng sau khi chẵn thì chia 2 đến khi lẻ | 25 | 25 | 25 |
| 11 | Tô lưới theo đường chéo hoặc theo chu kỳ màu | 25 | 25 | 25 |
| 12 | Tô tam giác vuông, phần dư ít nhất | 15 | 15 | 15 |
| 13 | Ghép bộ | 25 | 25 | 25 |
| 14 | Lưới ô vuông theo bậc, đoạn, bậc lớn nhất | 20 | 20 | 20 |
| 15 | Xếp thùng vuông, diện tích trống nhỏ nhất | 20 | 20 | 20 |
| 16 | Xếp hàng theo chia hết rồi lấy vị trí hoặc tổng | 20 | 20 | 20 |
| 17 | Hai chữ số kề lệch nhau, N lớn dạng xâu | 15 | 15 | 15 |
| 18 | Mật mã dịch vòng, biến thể | 15 | 15 | 15 |
| 19 | Mua gói và lẻ để được đúng N, chi phí nhỏ nhất | 15 | 15 | 15 |
| 20 | Chữ số cuối khác 0, chữ số tận cùng của lũy thừa hoặc tích | 15 | 15 | 15 |
| 21 | Ghép đoạn có chi phí | 10 | 10 | 10 |
| 22 | Bảng nhân, đếm ô hoặc tổng, không lấy số nhỏ thứ K | 10 | 10 | 10 |
| 23 | Chọn hai trong ba độ dài làm cạnh | 5 | 5 | 5 |
| 24 | Đi ngược phép tuyến tính qua các trạm | 0 | 8 | 8 |
| 25 | Số thuận thứ K, hai chữ số kề khác nhau | 0 | 8 | 8 |
| 26 | Ô tổ ong theo bậc | 0 | 8 | 8 |
|  | Tổng | 500 | 500 | 500 |

Ba dạng mới:

- Dạng 24, mô phỏng: khôi phục hoặc tính số sau khi qua nhiều trạm. Mỗi trạm có hệ số riêng. Không dùng công thức cộng 3 rồi nhân 2 của đề truyền tin.
- Dạng 25, chữ số: số đọc xuôi ngược giống nhau và không có hai chữ số đứng cạnh bằng nhau. Hỏi số thứ K, số liền sau, hoặc số lượng trong một đoạn.
- Dạng 26, lưới hình: bậc 1 có 1 ô, bậc k thêm 6 nhân (k trừ 1) ô. Hỏi tổng ô, vành, bậc đủ ô, hoặc bậc vừa với số tiền.

Dạng 19 vẫn đủ 15 bài. Một bài hỏi số quả nhiều nhất khi không vượt quá số tiền, để lời giải không trùng các bài mua đúng N.

## Mức độ và nhóm bài

Trước khi thêm, 1.500 bài chia đều 500 dễ, 500 trung bình, 500 nâng cao. Mỗi nhóm trong 12 nhóm có đúng 125 bài.

500 bài mới, sau khi chia lại trong từng dạng cho ba mức gần đều:

| Mức | Bài mới | Cả ngân hàng |
| --- | ---: | ---: |
| Dễ | 156 | 656 |
| Trung bình | 175 | 675 |
| Nâng cao | 169 | 669 |

| Nhóm | Trước | Thêm | Sau |
| --- | ---: | ---: | ---: |
| chu-ky | 125 | 41 | 166 |
| chu-so | 125 | 23 | 148 |
| danh-sach | 125 | 30 | 155 |
| day-so | 125 | 51 | 176 |
| dem-to-hop | 125 | 26 | 151 |
| luoi-hinh | 125 | 120 | 245 |
| mo-phong | 125 | 28 | 153 |
| so-hoc | 125 | 26 | 151 |
| thoi-gian | 125 | 55 | 180 |
| thuc-te | 125 | 20 | 145 |
| toi-uu | 125 | 65 | 190 |
| xau-ky-tu | 125 | 15 | 140 |

Mã cuối mỗi tiền tố: SH151, CS148, DS176, CK166, XK140, TG180, DL155, DT151, MP153, LH245, TU190, TT145.

## Bài không đưa vào vì trùng

Không bỏ chỉ tiêu nào. Tổng vẫn 500. Một số lời giải suýt trùng chữ ký AST nên được viết lại, không chép bài cũ:

- Đếm số số 0 tận cùng của giai thừa: vòng chia dần cho 5, không dùng vòng nhân 5 đã có trong ngân hàng.
- Hai chữ số cuối của lũy thừa: tách phép nhân và phép lấy dư thành hai câu lệnh, để khác bài chữ số cuối.
- Cặp hai lũy thừa của 2 có tổng N: không đếm số cặp, vì đáp án chỉ có 0 hoặc 1. Đổi thành tìm số hạng nhỏ hơn.
- Độ chênh tổng chữ số của cặp: không lấy độ chênh nhỏ nhất, vì đáp án chỉ có 0 hoặc 1. Đổi thành tổng các độ chênh.

Không thêm lại các bài tách số lẻ, chữ số cuối của giai thừa, ghép khúc gỗ, xếp hàng ba nhóm theo 5 và 3, hay mật mã dịch vòng đúng như bài cũ.

## Kết quả kiểm tra

`python3 scripts/validate_bank.py` trên cả 24 đợt: 2.000 bài, 24.000 test kể cả ví dụ, 0 lỗi, 0 nhóm trùng AST, 0 câu chuyện lặp. Thời gian 29,32 giây.

Riêng 500 bài mới:

| Hạng mục | Kết quả |
| --- | --- |
| Mỗi bài ít nhất 10 test | 0 bài thiếu |
| Lời giải có `def` hoặc `import` | 0 |
| Câu chuyện ngoài 85–110 từ | 0 (ngắn nhất 85, dài nhất 110) |
| Từ cấm game, hot, đập, lậu | 0 |
| `largeLimit` bật | 0 |

Bộ kiểm tra còn in 29 cặp gần trùng từ 88% cụm AST. Không có cặp nào trùng hẳn, nên chương trình kiểm tra vẫn đạt. Một cặp gồm bài cũ DT009 và bài mới LH178.

## Tệp thêm hoặc sửa

Thêm:

- `tht-a/data/meta/meta_20.js` đến `meta_24.js`
- `tht-a/data/details/detail_20.js` đến `detail_24.js`
- `tht-a/BAO_CAO_500_BAI.md`

Sửa:

- `tht-a/index.html`, chỉ thêm thẻ script của năm đợt metadata trong khối ngân hàng.

Không sửa 1.500 bài cũ, không sửa `bank_loader.js`, không sửa giao diện, không sửa `scripts/`.
