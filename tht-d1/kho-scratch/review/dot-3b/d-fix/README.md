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
