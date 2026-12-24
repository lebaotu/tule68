# Kho dự án Scratch 500 — nghiệm thu đợt 4A

Nhánh riêng từ mốc phát hành 300, PR65, main `4d62d14712ca1c068ed5b21a6081b671e2009fe4`. Phân bổ nguyên tắc 50 bài/lô, 10 bài/checkpoint, không phát hành checkpoint lẻ. Chỉ Kho Scratch; giữ nguyên dữ liệu, khung minh họa, các bộ hình đã duyệt, phạm vi sản phẩm khác. D kiểm kỹ thuật, M nghiệm thu hình riêng. Không bổ sung nhạc/âm thanh; mọi cơ chế đánh giá được bằng tương tác, biến, danh sách và hình.

## Checkpoint 1 — nhóm 1/2

| Mã | Mức | Cơ chế và đối chứng |
|---|---:|---|
| S027 | 3 | Thỏ/Rùa đi 260 ngang + 130 dọc theo hai thứ tự; bấm cờ đổi thứ tự cho lượt mới. Hai nét Pen khác màu đều 390 bước; vị trí giữa đường và hai đích cùng cột kiểm riêng. |
| S037 | 4 | Hoa thật gồm bản sao cánh quanh cùng tâm. Chọn 4/5/6, góc 360/N, từng bấm cánh lệch góc đúng, khóa khi khép vòng, đặt lại xóa bản sao cũ. |
| S038 | 4 | Chọn ga 2/3, mỗi bậc có cùng ba nhịp, độ dịch chuyển trên mỗi nhịp theo bậc, tăng rồi giảm; bảng đoạn 20,40,60,40,20 hoặc 20,40,20, cờ đích đổi thật. |
| S039 | 4 | Kéo hai Phao độc lập, khoảng cách tối thiểu 20; hai nét Pen theo hai bờ, thuyền nhận tọa độ chuột nhưng chặn y, báo hướng vượt. Dời bờ qua vị trí thuyền thì thuyền trở vào dải. |
| S046 | 5 | Lịch 10/20/30, giờ rời 0/3/7/-2, chặng bình thường 10 phút, bù tối đa 2 phút/chặng; lướt theo phút chặng, đánh dấu trạm, bảng từng giờ đến/số phút lệch. Kiểm đúng giờ, muộn và sớm. |
| S077 | 3 | Hai lời hứa độc lập, mỗi bạn chỉ một lần; giọt nước chỉ lướt tới cây khi cả hai xong; hoa hiện thật và không tưới lặp. |
| S078 | 3 | Danh sách trang 1,2,4,5; so mục tiếp theo với trang trước +1, dừng báo thiếu 3, chèn đúng vị trí, đọc hết 1–5. |
| S089 | 4 | Chọn còn 4/5/7 phút. Chờ 4 + đi xe 2 hoặc đi bộ 5 phút; mô phỏng thời gian lướt khác nhau; bằng hạn vẫn kịp, đổi áo GA hiển thị kết quả. |
| S090 | 4 | Hai nhân vật quan sát khác nhau về cùng sự việc; chuyển cảnh làm đổi vị trí/thư, bỏ các lời kể trước, chỉ ghép khi cả hai kể, không kết luận suy đoán. |
| S091 | 4 | Ba phòng với trạng thái riêng, tối đa hai đèn sáng; bật/tắt thật theo độ sáng, Cú đi từng phòng sáng, phải tắt trước khi bật đèn thứ ba; cửa đổi dáng khi đi đủ. |

Các bổ sung generator: `motion_sety` (tọa độ y), `data_insertatlist` (chèn vào danh sách), `operator_and` (và) native Scratch. Giữ các lệnh đã có. Điều chỉnh bài kiểm GUI lấy giá trị danh sách đúng type (tránh nhầm tên broadcast Chuyến) và đối chiếu độ dịch chuyển thật từng nhịp S038. Hình tạm: bảng vật thể tại `do-hoa/BANG_VAT_THE_TAM_DOT_3.md`.

### Nghiệm thu checkpoint 1 — 25/12, 04:21 ICT

- **10/10 bài mới, 173 điều kiện VM**; hồi quy **310/310 bài, 4220 điều kiện, 358 lỗi chủ đích lộ**. weak/repeated/quiet/failed rỗng, vat-the check đạt. 300 dữ liệu/frames trước byte/JSON giữ nguyên. Không đổi phạm vi ngoài Kho Scratch.
- **37 ca đúng/đối chứng +10 lỗi chủ đích** trên Scratch GUI Chromium (S027 3, S037 5, S038 3, S039 5, S046 4, S077 4, S078 4, S089 3, S090 3, S091 3), ca cuối cùng trên ứng viên đã chỉnh: S027 GUI2, S037 GUI đầu, S038/039/046/078 GUI3, S077/089/090/091 GUI final. Các ca đúng/lỗi đều qua; không tính ca lỗi hồi quy trung gian. S038 hook đo thực xuôi/ngược 6,67/13,33/20/13,33/6,67 bước, mỗi bậc 3 nhịp; cả 5 hàng rõ. S039 đường Pen 840 bước (2 ×420); kéo bờ qua thuyền kiểm thuyền trở lại. S046 bốn lịch 0/3/7/-2 và bảng lệch từng trạm. S077 hoa hiện riêng, S078 5 mục đọc trọn, S089 GA ba mặt Chờ/Kịp/Lỡ, S090 đổi sự việc sạch trạng thái, S091 màu sáng/tối thực và đêm.
- **280 trang A4** nhóm 1/2 Chromium (80 nền, 80 đợt 2, 80 đợt 3, 40 đợt 4; HS/GV, sáng/tối). Đọc phiếu thật và rà toàn bộ không có chữ undefined; sửa rubric S038 đúng 3 nhịp bằng thời lượng. Kiểm ZIP/bộ lọc theo scope đợt 4. Không giảm chuẩn để vượt test.
- Chưa thử WebKitGTK, máy phòng Tin/Windows thực hoặc in giấy thật; hình tạm vẫn chờ M duyệt. Không tạo âm thanh. Mốc chính thức vẫn 300, chỉ phát hành 350 khi đủ đợt 4A và qua full VM, 1400 trang A4, 3 mẫu dựng Blockly độc lập, Pages xác minh.
