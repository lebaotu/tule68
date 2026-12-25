# Đợt 4B — kiểm định kỹ thuật D

Cơ sở: main 55e5140c9d14cfbd953118a96bc4c9138edbb80c (350 bài đã phát hành). Phân bổ giữ đúng PHAN_BO_300.json, không phát hành lô dở. Hình vật thể tạm, M chưa duyệt đồ họa.

## Checkpoint 1 — 25/12/2026, 10/50 (nhóm 1–2)

| Mã | Cơ chế | GUI đúng/đối chứng | Lỗi cố ý |
|---|---|---:|---:|
| S021 | Chọn chiều ±30; 12/24 điểm thật trên đường tròn bán kính 80, không chồng lượt; hoa sáng | 3 | 1 |
| S022 | Chờ xe tới x=170 rồi mới sang, ghi x xe tại lúc bắt đầu bước; bấm lại giữa lượt không bỏ chờ | 3 | 1 |
| S023 | Kéo Cá đặt độ trôi -10/0/+10, chèo 4 nhịp cộng độ trôi, phao đánh dấu cột tới | 3 | 1 |
| S028 | Hai vật tới giao điểm cùng thời điểm (chênh đo 0 ms), đi chéo đổi làn ở độ cao 85/40 | 3 | 1 |
| S029 | Chọn ba hoa theo thứ tự bất kỳ, tránh chọn lặp, cộng khoảng cách thực, nét tam giác khép về hoa đầu; xóa lượt | 4 | 1 |
| S064 | Cá lặn thật, đổi nền mặt biển sang đáy biển rồi trở về bằng phao | 3 | 1 |
| S065 | Vé lật hai mặt thật và chọn hai nền khác nhau | 3 | 1 |
| S070 | Đêm–lời kể–bình minh, sách mở/khép; bấm kép không hủy lượt | 3 | 1 |
| S079 | Kéo mặt nạ, đo khoảng cách 35, đổi trang phục/lời thoại rồi tháo; không cần loa | 3 | 1 |
| S092 | Đại từ chỉ nhận sau đúng một tên, chặn mơ hồ và trùng; thư mở khi đủ câu | 4 | 1 |

- 32 ca tương tác đúng/đối chứng trong scratch-gui 5.3.0 Chromium, 10/10 bản lỗi thật bị phát hiện.
- 10 bài VM mới: 126 điều kiện. Hồi quy toàn kho: 360 bài, 5.019 điều kiện, 408 lỗi cố ý lộ; không weak/repeated/quiet/failed. `node vat-the.cjs --check` đạt. 350 tệp data cũ không đổi, 350 frame JSON cũ khớp chính xác.
- 320 trang A4 Chromium nhóm 1–2 (80 nền, 80 đợt 2, 80 đợt 3, 80 đợt 4), gồm HS/GV sáng/tối, no undefined, bộ lọc và ZIP 3 biến thể kiểm đạt. Đã xem đủ 20 trang HS/GV của 10 mã mới cả hai giao diện, kiểm ảnh sân khấu; vị trí S022/S023 và nét/cast S029 đã chỉnh rồi chạy lại.
- Thêm hỗ trợ nền thứ hai có tài nguyên riêng cho S064/S065 và tải offline; hành vi nền cũ giữ nguyên. Tài nguyên tạm 7 SVG theo manifest `do-hoa/BANG_VAT_THE_TAM_DOT_3.md`. Không thêm âm thanh.
- Các ca GUI sau chỉnh cuối: S021/S028/S064/S065/S070/S079/S092 trong d4b-gui-final; S022/S023 trong d4b-gui-vis; S029 trong d4b-gui29. Full VM d4b-cp1-full-final, print d4b-cp1-print-final. Tệp log/ảnh là dữ liệu kiểm thử tại môi trường thực thi, không đưa ảnh/log trung gian lên main.
- Giới hạn: chưa WebKitGTK, Windows phòng Tin hay máy in thật; không phải nghiệm thu đồ họa. Main vẫn 350 chính thức; tiếp 40 bài 4B, nghiệm thu toàn lô rồi phát hành 400.

## Checkpoint 2 — 25/12/2026, 20/50 (nhóm 3–4)

| Mã | Cơ chế | GUI đúng/đối chứng | Lỗi cố ý |
|---|---|---:|---:|
| S121 | Vuốt xuống ít nhất 30 bước, mức tín hiệu -20, kẹp đáy 20; kích cỡ thay đổi thật, y trở về 65; vuốt lên không giảm, Sách đặt lại | 4 | 1 |
| S130 | Hai lá Tắt/Bật riêng; nháy đúng vai được bật, vòng 2 lượt, hook đếm hiệu ứng sáng thật 0/2/4 | 4 | 1 |
| S131 | Thẻ ½/1 ghi theo thứ tự, con trỏ +30/+60 và nét Pen đúng độ dài, tổng phách, chặn vượt 4 và xóa được | 4 | 1 |
| S132 | 4/6 phách, đo thứ tự Thỏ lên ở phách lẻ, Rùa xoay 90° phách chẵn, chào chung, chống bấm chồng | 3 | 1 |
| S136 | Chọn 6/8/10/12; hai trống đổi mặt SÁNG theo chu kỳ 3/2; ghi phách chung 6,12, đo mỗi lượt thực | 4 | 1 |
| S165 | Bấm đúng chấm hai bên lá, vẽ gân đứng 70, trở về tâm rồi rẽ 47,434 bước, thay nét cũ | 3 | 1 |
| S166 | Hai đỉnh A/B thật; hai nét nối từ hai chân mái tới đúng điểm chạm, thân nhà không có mái vẽ sẵn | 3 | 1 |
| S167 | Kéo đúng Bút, đồng hành đi theo x và y+40; hook đo 24/18/30 cặp đầu/cuối nét song song thật, gồm cả đường gấp khúc | 3 | 1 |
| S196 | Hai độ rộng 20/40; tim qua bốn góc, đếm cạnh chéo để chặn đường tự cắt; tim hợp lệ tạo hai mép vuông kín, đo 3 đường kín/cạnh thực | 4 | 1 |
| S197 | Hai điểm chạm độc lập, bán kính tăng tối đa 10, chia đều phần còn thiếu ở nhịp cuối, đánh dấu tọa độ tiếp xúc; đo 90/50 x20, 40/100 x-30, 95/45 x25, 140/0 x70, chạm lặp/reset | 6 | 1 |

- 38 ca tương tác đúng/đối chứng trong scratch-gui 5.3.0 Chromium và 10 bản lỗi cố ý. Đợt 4B lũy kế 70 ca đúng/đối chứng + 20 lỗi. Không đặt biến/đáp án trực tiếp trong test; GUI dùng thao tác thật, VM gửi tín hiệu và quan sát trạng thái.
- 214 điều kiện VM mới; 370 bài hồi quy, 5.233 điều kiện, 418 lỗi cố ý lộ; không weak/repeated/quiet/failed. 360 data cũ không đổi, 360 frame JSON cũ giống chính xác. Kiểm node vat-the.cjs --check.
- 320 trang A4 Chromium nhóm 3/4 (80 nền, 80 đợt 2, 80 đợt 3, 80 đợt 4); 16 PDF kiểm filter/ZIP 3 biến thể, không undefined, đủ 20 trang HS/GV mới ở từng giao diện sáng/tối. Đã xem ảnh GUI, phiếu in và sửa che nút/mốc ở S131/S136/S196.
- Tài nguyên tạm riêng 23 SVG, chi tiết mã/khung/vùng bấm trong do-hoa/BANG_VAT_THE_TAM_DOT_3.md. Nhóm 3 chỉ dùng tín hiệu thị giác, không thêm âm thanh. M chưa nghiệm thu đồ họa; chưa thử WebKitGTK, Windows thực địa, in giấy.
- Log cuối: d4b-cp2-full-exact, d4b-cp2-print-exact; GUI S121 d4b-cp2-gui1, S130/S132/S136/S165/S166 d4b-cp2-gui-a, S131/S167 d4b-cp2-gui-d, S196/S197 d4b-cp2-gui-c. Không tính ca trung gian thất bại đã sửa.
- Main giữ 350 bài chính thức. Chỉ phát hành đủ 50 bài đợt 4B sau gate toàn lô 400/400, 1.600 trang A4 và 3 cảnh mẫu dựng độc lập.
