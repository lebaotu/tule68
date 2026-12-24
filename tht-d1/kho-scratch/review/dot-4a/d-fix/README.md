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

## Checkpoint 2 — nhóm 3/4

| Mã | Mức | Cơ chế và đối chứng |
|---|---:|---|
| S115 | 1 | Đèn đổi hai trang phục/mức, Bạn nhỏ đổi lựa chọn độc lập. So hai mức đang có, không phụ thuộc nghe. Hai mức trùng và khác, không nhầm hình thẻ 5 cố định. |
| S116 | 1 | Mặt số đứng yên, kim dài quay 90° ở bốn mốc thật, Còn đếm ngược. Bấm giữa lượt không mở lượt khác, bấm sau lượt chạy lại. |
| S146 | 5 | Ba lá riêng có số 1–3, ghi tối đa 4 mục. Ếch đọc tọa độ ứng với từng mục, tính căn bậc hai của tổng bình phương hiệu tọa độ, thời lượng lướt bằng khoảng cách/120; tổng độ dài làm tròn từng chặng. Khóa sửa khi chạy, cờ xanh trả Ếch về bờ, bấm Ếch khi rảnh xóa tuyến. |
| S147 | 5 | Khung 8 đoạn, phần có sẵn 5/6/7; tính thiếu, thử thẻ 1/2/3. Báo thiếu/thừa/đủ, chỉ nối thật khi tổng 8, không nối lần hai, không nhận trong lúc vẽ khung. |
| S148 | 5 | Mốc 2 giây, timer hiện số Đang, một lần bấm mỗi lượt, độ lệch = thời gian làm tròn - mốc. Phân loại sớm/đúng/muộn, danh sách, max và trung bình trị tuyệt đối, nút Xóa. Bấm chưa chạy không tính. |
| S179 | 3 | Hai đĩa T/P kéo thật theo x. Dây nối hai tâm; chia bốn phần bằng nhau, mỗi tâm treo tam giác đều cạnh 20. Đổi hue 50 luân phiên hai nhóm màu; Scratch có sai biệt lượng tử hóa RGB nhỏ nhưng hai nhóm màu đối lập rõ. |
| S180 | 3 | Chọn cua 45/90, chia 6; bút quay góc nhỏ và đi 15 mỗi đoạn, xe đi lần lượt sáu bước trùng từng đầu đoạn. Chặn đổi góc/chồng hành trình khi đang chạy. |
| S181 | 3 | Kéo giọt theo y=0 trong x ±100, vẽ 3 vòng 12 đoạn bán kính 20/40/60, phao trùng điểm ngoài. Nhấc bút giữa các vòng; cờ xanh trả tâm và giọt về -40. |
| S188 | 4 | Kéo góc thật, chọn 40/50, tính `floor` cột/hàng và số ô đầy đủ. Hai vòng lặp vẽ đủ đường, bút sáng; đặt nút 40/50 ngoài vùng kéo. Kiểm kéo tới góc mới và kéo lại. |
| S189 | 4 | Phao di chuyển y theo mặt nước; ba tầng nổi dài 120/90/60, bóng đối xứng y dài 90/60/30, mỗi màu nhạt khác nhau. Phao ở x=150 không che các bóng. |

Bổ sung generator `pen_changePenColorParamBy` native Scratch, menu màu tiếng Việt, nhãn căn bậc hai. Dùng tín hiệu/trạng thái/thời gian trực quan thay các bài phụ thuộc loa, giữ mã, mức và phân bổ 10/10/12/10/8. Các kiểm tra GUI bổ sung quan sát tọa độ/nét thật, thời lượng quay/lướt, màu thật và khung lưới; không dùng kết quả cố định để thay thao tác. Hình tạm mới xem bảng vật thể, không thay ảnh M đã duyệt.

### Nghiệm thu checkpoint 2 — 25/12, 05:29 ICT

- **10/10 bài mới, 184 điều kiện VM**; hồi quy **320/320 bài, 4404 điều kiện, 368 lỗi chủ đích lộ**. weak/repeated/quiet/failed rỗng, vat-the check đạt. Đối chiếu 310 dữ liệu và frames trước giữ nguyên byte/JSON; chỉ phạm vi Kho Scratch.
- **37 ca đúng/đối chứng +10 lỗi chủ đích** Scratch GUI Chromium: S115 3, S116 3, S146 4, S147 4, S148 6, S179 3, S180 4, S181 3, S188 4, S189 3. Ca final S115/S116 ở GUI2 (kim cách 0,66–0,70 s); S147 ở GUI4; S179 ở GUI6; S180/S181/S146/S148 ở GUI7; S188/S189 ở GUI8. Không tính các lần lỗi trung gian; đã sửa mốc kéo trống tâm, nhân vật/lời thoại che mục tiêu, vị trí cờ xanh, guard lượt, bộ đếm và phiếu. S146 lướt thực 2,493 s tuyến 3, 1,126 + 1,029 s tuyến 1–2; S148 đồng hồ Đang 0,9 s khi đang chờ, phân loại và max/TB đúng. S179 bốn tam giác đều, hai họ màu xen kẽ (sai biệt lượng tử hóa RGB cùng họ nhỏ); S180 từng bước xe trùng Pen; S181 3 vòng khép kín; S188 kích thước 6×4,4×3,3×2,5×3 thực; S189 phản chiếu đối xứng có ba nét ngắn/màu khác nhau. Kiểm ảnh GUI thực sau sửa.
- **280 trang A4** nhóm 3/4 Chromium (16 PDF; 80 nền, 80 Đợt 2, 80 Đợt 3, 40 Đợt 4; HS/GV, sáng/tối), tất cả không undefined; kiểm mẫu phiếu thực cả 10 mã mới. 6 bài Pen mới lưu màu/độ dày từ Pen renderer vào frame; phiếu vẽ chính xác màu thật (nét in tối thiểu 3 px để đọc ở hình nhỏ), giữ frame và cách trình bày 310 bài cũ. Kiểm ZIP/bộ lọc theo đợt 4. Đọc lại phiếu màu cuối, không tràn/thiếu phần sửa lỗi và gợi ý.
- Chưa thử WebKitGTK, máy phòng Tin/Windows thực hoặc in giấy thật; hình tạm vẫn chờ M duyệt. Không tạo âm thanh. 320/500 kỹ thuật, mốc chính thức vẫn 300; tiếp tục 30 bài 4A, chỉ phát hành 350 sau gate toàn lô đã thống nhất.
