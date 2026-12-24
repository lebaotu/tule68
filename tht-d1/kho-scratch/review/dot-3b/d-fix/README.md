# Nghiệm thu kỹ thuật Đợt 3B — checkpoint 1 (10/50)

Nền chính thức: main e1710244f7b0d1fd54dcde25e0a57dd03938d2c6 (250/500 dự án). Nhánh riêng, chưa phát hành đến khi hoàn tất toàn bộ 50 bài, theo quy ước đủ 50 mới phát hành thầy Tú đã duyệt. Thiết kế tạm giữ cho M hoàn thiện sau; không thay tài nguyên đã duyệt.

| Mã | Mức | Cơ chế và bằng chứng ca kiểm |
|---|---:|---|
| S014 | 1 | Giữ nút thật, xe tiến từng 20, Còn giảm; thả đứng yên, giữ tiếp, dừng đúng trạm. |
| S015 | 1 | Kéo phao thật, cảm biến thuộc tính x của Phao, Thuyền chỉnh cột rồi lướt dọc; cờ xanh đặt lại. |
| S016 | 1 | Đổi vị trí lá, so độ cao; Ếch ở trên lá thấp hơn, lớp hiển thị không che nhân vật. |
| S020 | 2 | Hai bước âm theo hướng đối nhau, quay trái/phải chứ không lộn đầu, chỉ một lượt. |
| S036 | 4 | Kéo nguồn, đổi trục y=x/y=-x, ảnh phản chiếu đổi x/y có dấu, bút vẽ một đường chéo. |
| S086 | 4 | Hai quyết định Rừng/Sông, lựa chọn sau bị ràng buộc; lối Về hợp lệ; trang cuối nhắc cả hai. |
| S087 | 4 | Đổi người dẫn và tên Trăng/Sao; lưu đúng vai, lời gọi sai không được ghi. |
| S088 | 4 | Ba lớp đá có ba màu và vị trí; mở đúng thứ tự Cam → Tím → Xanh, sai không mở; hiện ngọc. |
| S096 | 5 | Vẽ tuyến thật, vào vùng từng loài, nhớ lần đầu và lời rút gọn lượt sau; Vé ghi số loài duy nhất. |
| S097 | 5 | Chọn tháng 1–12, bốn chặng cách 3 tháng, modulo năm, đổi mùa/áo và ghi album thứ tự. |

Lỗi cố ý từng bài phải bộc lộ trên ca đầu thật, không chỉ thông qua metadata. Giữ mức khối 8–15/15–28/25–45/40–75/60–120, số vai tối thiểu và hai thử thách. S016/S015 làm rõ kết quả quan sát theo đúng cơ chế chính; không thêm hiệu ứng trang trí vượt độ dài mức 1. Không tạo âm thanh. Xem manifest đồ họa tạm.

## Kết quả kiểm độc lập 24/12, 23:12 ICT

- 10/10 dự án: 131 điều kiện VM mới; 10/10 lỗi chủ đích lộ đúng. Hồi quy toàn kho **260/260** dự án, 3.354 điều kiện, 308 lỗi chủ đích; weak/repeated/quiet/failed đều rỗng. Tất cả 250 data và frames cũ, tài nguyên M đã duyệt nguyên vẹn; `vat-the.cjs --check` đạt.
- Scratch GUI Chromium: **33** ca đúng/đối chứng và **10** bản lỗi qua; giữ chuột đúng nhịp, kéo thả thật. Đã chỉnh lại tạo hình lớp đá, hướng lật S020, lá S016, danh sách S097, tránh monitor che loài S096; kiểm lại các ca trên bản cuối.
- Phiếu Chromium nhóm 1/2 **240 trang A4**: 80 đợt nền, 80 đợt 2, 80 đợt 3 (HS/GV sáng/tối). Kiểm bộ lọc phạm vi, đếm bài, ZIP trên ứng viên 260; trang in không tràn.
- Chưa kiểm WebKitGTK, máy lớp học và máy in thật. Tài nguyên mới là hình tạm, không coi là M đã duyệt. Main còn 250 cho tới nghiệm thu và phát hành đủ 300.

## Checkpoint 2 — nhóm 3/4 (thêm 10 bài)

| Mã | Mức | Cơ chế và ca kiểm |
|---|---:|---|
| S114 | 1 | 3 lá ở y=-60,0,60; chạm từng lá, tính mức theo y và Ếch đọc số. |
| S120 | 2 | Chọn ô im 1–4; bốn ô hình, khoảng trống vẫn chờ đủ thời lượng; kiểm thứ tự và nhịp thật. |
| S127 | 3 | 3 thẻ A/B/C mức và độ dài khác nhau; chọn 2 thẻ độc lập, so Mức (không so Dài); chặn chọn trùng, bắt đầu lại được. |
| S128 | 3 | Hai hàng dùng chung danh sách 40/80/40; hàng sau bắt đầu và về đích muộn một ô 1,2 giây. |
| S129 | 3 | Kéo Ong/Bướm vào bên phải ranh giới x=0, đếm mỗi bạn một lớp, kéo ra giảm đúng, hoa đổi dáng. |
| S164 | 1 | Nhấc bút để rời làn đầu trước khi vẽ làn hai; 2 đường đứng dài 200, không có nét nối. |
| S177 | 3 | Chọn 2/3/4 ô, vẽ khung vuông 160 và chia đều ngang/dọc bằng bước tính từ số ô. |
| S178 | 3 | Bấm nhụy Hoa, chọn 4/6/8 đoạn bằng Ong; đường xoáy bắt đầu đúng tâm, góc 90°, độ dài tăng 10. |
| S186 | 4 | 3–6 bông: tính các tâm trên đường tròn bán kính 70 bằng sin/cos, một bông 16 nét, không nối các tâm. |
| S187 | 4 | Kéo Mốc chọn biên độ, cột cố định; hai mép cùng uốn qua các mốc cách 60, cách nhau 60, viền khép. |

Không dùng loa. Không tạo nhạc hoặc âm thanh mới. Giữ cùng module nguồn riêng, tài nguyên được phê duyệt và mọi bài/frames checkpoint trước nguyên vẹn.

### Nghiệm thu checkpoint 2 — 25/12, 00:16 ICT

- 10/10 dự án mới, 163 điều kiện VM, cả 10 lỗi chủ đích lộ. Hồi quy **270/270**, **3517** điều kiện, **318** lỗi; weak/repeated/quiet/failed đều rỗng, vat-the check đạt. 260 data/frames cũ và đồ họa gốc đã duyệt giữ nguyên.
- Scratch GUI Chromium **35 ca đúng/đối chứng + 10 ca lỗi**. S120 đo thực ba khoảng trong từng lượt: 0,79/0,63/0,63; 0,63/0,63/0,63; 0,63/0,63/0,63 giây (mục tiêu 0,6s, gồm ô im). S128 đo trì hoãn hàng sau 1,22/1,19/1,19 giây (mục tiêu 1,2s). Đo ở lượt cô lập, không giả tiến thời gian. S164 đo đúng hai đường đứng, S177 kiểm tọa độ đường chia, S186 kiểm tâm và nét khép từng bông, S187 kiểm cột cố định và từng cặp mốc trên/dưới cách 60.
- S178 nhụy đặt đúng gốc, Ong không bị monitor che. S186 đã đổi hình vuông chồng thành 4 cánh hình thoi thật, 3/4/6 tâm không trùng. S114 chuyển Ếch xuống góc phải để lời nói không che lá. Đã kiểm lại giao diện/mô hình sau chỉnh.
- **240 trang A4** nhóm 3/4 Chromium (80 nền, 80 đợt 2, 80 đợt 3; HS/GV sáng/tối), kiểm ZIP/bộ lọc trên ứng viên 270. Không WebKitGTK, máy lớp học hoặc in giấy thật; M vẫn nghiệm thu đồ họa riêng.
- Main vẫn 250. Tiếp checkpoint 3: S227 S236 S237 S238 S246 S277 S278 S279 S286 S287. Chỉ phát hành mốc 300 khi đủ mọi gate.
