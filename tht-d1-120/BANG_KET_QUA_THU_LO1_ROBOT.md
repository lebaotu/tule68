# BẢNG KẾT QUẢ THỬ NGHIỆM THỰC THI LÔ 1 — 47 ĐỀ ROBOT & ĐIỀU PHỐI (ĐỦ 3 MỐC NGƯỠNG)

- **Tổng hợp Lô 1:** **47/47 ĐẠT (100%)** (`16 Dễ`, `16 Trung bình`, `15 Nâng cao`; cộng 3 đề mẫu `E001`, `M001`, `H001` = **50/50 ĐẠT** cho toàn dòng `Robot & điều phối`).
- **Phương pháp:** Giải nén trực tiếp `D1-120-XXX_DapAn.sb3` từ `tht-d1-120/goi-giao-vien/`, nạp `project.json` và thực thi trực tiếp đồ thị khối Scratch 3 qua `scripts/test_d1_120_runtime.py` kiểm chứng đủ **ngay dưới ngưỡng**, **đúng ngưỡng**, **vượt ngưỡng** và **khởi động lại sạch**.

| Mã đề | Mức độ | Cấu trúc | Nhóm luật | Ngay dưới ngưỡng | Đúng ngưỡng | Vượt ngưỡng / Ngoại lệ | Hoàn thành & Khởi động lại | Kết quả |
|---|---|---|---|---|---|---|---|---|
| `D1-120-E006` | Dễ | Kiểu phường Thanh Khê | `E_APPOINTMENT` | 7h bị chặn (Lỗi=1) | 8h & 10h đều giao OK | 11h bị chặn (Lỗi=2) | Đạt 3 lượt + đặt lại sạch | **ĐẠT** |
| `D1-120-E007` | Dễ | Kiểu TP Đà Nẵng | `E_CAPACITY` | Nạp 7 < 10 OK | Chạm đúng 10 đổi trang phục đầy | Nạp vượt 10 bị chặn (Tải giữ 10) | Đủ 2 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-E008` | Dễ | Kiểu phường Thanh Khê | `E_PRIORITY` | Khẩn=1 vẫn chặn Thường | Khẩn=0 mở khóa phím 2 OK | Khẩn=2 & phím U chặn phím 2 | Hoàn thành + đặt lại sạch | **ĐẠT** |
| `D1-120-E009` | Dễ | Kiểu TP Đà Nẵng | `E_FIFO_QUEUE` | Xếp 3 < 4 OK | Đúng 4/4 báo đầy | Mục 5 bị chặn (giữ 4) | FIFO đúng đầu hàng + đặt lại sạch | **ĐẠT** |
| `D1-120-E010` | Dễ | Kiểu phường Thanh Khê | `E_RESERVE` | Trên ngưỡng giảm đều -5 | Chạm sàn 5 >= 5 OK | Bấm tiếp bị chặn (min=5>0) | Nạp N đạt 4 lượt + đặt lại sạch | **ĐẠT** |
| `D1-120-E011` | Dễ | Kiểu TP Đà Nẵng | `E_DETOUR` | Cổng Mở đi thẳng OK | Cổng Chặn khóa phím 1 (Lỗi=1) | Phím 2 đi vòng an toàn (+1) | Đạt 4 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-E012` | Dễ | Kiểu TP Đà Nẵng | `E_APPOINTMENT` | 8h bị chặn (Lỗi=1) | 9h & 11h đều giao OK | 12h bị chặn (Lỗi=2) | Đạt 3 lượt + đặt lại sạch | **ĐẠT** |
| `D1-120-E013` | Dễ | Kiểu phường Thanh Khê | `E_CAPACITY` | Nạp 9 < 12 OK | Chạm đúng 12 đổi trang phục đầy | Nạp vượt 12 bị chặn (Tải giữ 12) | Đủ 2 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-E014` | Dễ | Kiểu TP Đà Nẵng | `E_PRIORITY` | Khẩn=1 vẫn chặn Thường | Khẩn=0 mở khóa phím 2 OK | Khẩn=2 & phím U chặn phím 2 | Hoàn thành + đặt lại sạch | **ĐẠT** |
| `D1-120-E015` | Dễ | Kiểu phường Thanh Khê | `E_FIFO_QUEUE` | Xếp 4 < 5 OK | Đúng 5/5 báo đầy | Mục 6 bị chặn (giữ 5) | FIFO đúng đầu hàng + đặt lại sạch | **ĐẠT** |
| `D1-120-E016` | Dễ | Kiểu TP Đà Nẵng | `E_RESERVE` | Trên ngưỡng giảm đều -4 | Chạm sàn 6 >= 6 OK | Bấm tiếp bị chặn (min=6>0) | Nạp N đạt 4 lượt + đặt lại sạch | **ĐẠT** |
| `D1-120-E017` | Dễ | Kiểu phường Thanh Khê | `E_DETOUR` | Cổng Mở đi thẳng OK | Cổng Chặn khóa phím 1 (Lỗi=1) | Phím 2 đi vòng an toàn (+1) | Đạt 4 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-E018` | Dễ | Kiểu phường Thanh Khê | `E_APPOINTMENT` | 13h bị chặn (Lỗi=1) | 14h & 16h đều giao OK | 17h bị chặn (Lỗi=2) | Đạt 3 lượt + đặt lại sạch | **ĐẠT** |
| `D1-120-E019` | Dễ | Kiểu TP Đà Nẵng | `E_CAPACITY` | Nạp 5 < 8 OK | Chạm đúng 8 đổi trang phục đầy | Nạp vượt 8 bị chặn (Tải giữ 8) | Đủ 2 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-E020` | Dễ | Kiểu phường Thanh Khê | `E_PRIORITY` | Khẩn=1 vẫn chặn Thường | Khẩn=0 mở khóa phím 2 OK | Khẩn=2 & phím U chặn phím 2 | Hoàn thành + đặt lại sạch | **ĐẠT** |
| `D1-120-E021` | Dễ | Kiểu TP Đà Nẵng | `E_FIFO_QUEUE` | Xếp 3 < 4 OK | Đúng 4/4 báo đầy | Mục 5 bị chặn (giữ 4) | FIFO đúng đầu hàng + đặt lại sạch | **ĐẠT** |
| `D1-120-M006` | Trung bình | Kiểu phường Thanh Khê | `M_SCHED_DEADLINE` | Đơn 1 (10p < 12p) đúng hạn | Đủ 3 đơn <= hạn chót OK | D (+5p) đẩy vượt hạn -> Trễ=1 | Đặt lại sạch đồng hồ & Nhật ký | **ĐẠT** |
| `D1-120-M007` | Trung bình | Kiểu TP Đà Nẵng | `M_DUAL_CAP` | Nạp 3 < 4 kiện OK | Đúng 4 kiện báo đầy | Vượt 4 kiện & vượt 12 đều chặn | Đủ 2 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-M008` | Trung bình | Kiểu phường Thanh Khê | `M_PRIO_AGING` | Chờ 2 < 3: chưa tăng cấp | Đúng lượt 3: tự tăng cấp +1 | Bấm sai cấp 2/3 đều bị chặn | Hoàn thành + đặt lại sạch | **ĐẠT** |
| `D1-120-M009` | Trung bình | Kiểu TP Đà Nẵng | `M_QUEUE_2LANES` | Hàng 3 < 4 OK | Đúng 4/4 báo đầy | Mục 5 bị chặn (Từ chối=1) | Cân bằng 2 làn (2/2) + reset | **ĐẠT** |
| `D1-120-M010` | Trung bình | Kiểu phường Thanh Khê | `M_SHARED_POOL` | Trên sàn > 6 cấp 2 khu OK | Chạm sàn 8 >= 6 | Dưới sàn chặn trước lượt (min=8) | Đạt 4 lượt + đặt lại sạch | **ĐẠT** |
| `D1-120-M011` | Trung bình | Kiểu TP Đà Nẵng | `M_ALT_BLOCK` | Đủ giờ đi T1 (-4p) OK | Xoay X chặn T1 -> né sang T2 OK | Đâm tuyến chặn bị chặn (Quỹ >=0) | Đạt 3 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-M012` | Trung bình | Kiểu TP Đà Nẵng | `M_SCHED_DEADLINE` | Đơn 1 (8p < 10p) đúng hạn | Đủ 3 đơn <= hạn chót OK | D (+4p) đẩy vượt hạn -> Trễ=1 | Đặt lại sạch đồng hồ & Nhật ký | **ĐẠT** |
| `D1-120-M013` | Trung bình | Kiểu phường Thanh Khê | `M_DUAL_CAP` | Nạp 4 < 5 kiện OK | Đúng 5 kiện báo đầy | Vượt 5 kiện & vượt 15 đều chặn | Đủ 2 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-M014` | Trung bình | Kiểu TP Đà Nẵng | `M_PRIO_AGING` | Chờ 1 < 2: chưa tăng cấp | Đúng lượt 2: tự tăng cấp +1 | Bấm sai cấp 2/3 đều bị chặn | Hoàn thành + đặt lại sạch | **ĐẠT** |
| `D1-120-M015` | Trung bình | Kiểu phường Thanh Khê | `M_QUEUE_2LANES` | Hàng 4 < 5 OK | Đúng 5/5 báo đầy | Mục 6 bị chặn (Từ chối=1) | Cân bằng 2 làn (2/2) + reset | **ĐẠT** |
| `D1-120-M016` | Trung bình | Kiểu TP Đà Nẵng | `M_SHARED_POOL` | Trên sàn > 4 cấp 2 khu OK | Chạm sàn 6 >= 4 | Dưới sàn chặn trước lượt (min=6) | Đạt 4 lượt + đặt lại sạch | **ĐẠT** |
| `D1-120-M017` | Trung bình | Kiểu phường Thanh Khê | `M_ALT_BLOCK` | Đủ giờ đi T1 (-5p) OK | Xoay X chặn T1 -> né sang T2 OK | Đâm tuyến chặn bị chặn (Quỹ >=0) | Đạt 3 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-M018` | Trung bình | Kiểu phường Thanh Khê | `M_SCHED_DEADLINE` | Đơn 1 (6p < 8p) đúng hạn | Đủ 3 đơn <= hạn chót OK | D (+4p) đẩy vượt hạn -> Trễ=1 | Đặt lại sạch đồng hồ & Nhật ký | **ĐẠT** |
| `D1-120-M019` | Trung bình | Kiểu TP Đà Nẵng | `M_DUAL_CAP` | Nạp 3 < 4 kiện OK | Đúng 4 kiện báo đầy | Vượt 4 kiện & vượt 10 đều chặn | Đủ 2 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-M020` | Trung bình | Kiểu phường Thanh Khê | `M_PRIO_AGING` | Chờ 2 < 3: chưa tăng cấp | Đúng lượt 3: tự tăng cấp +1 | Bấm sai cấp 2/3 đều bị chặn | Hoàn thành + đặt lại sạch | **ĐẠT** |
| `D1-120-M021` | Trung bình | Kiểu TP Đà Nẵng | `M_QUEUE_2LANES` | Hàng 3 < 4 OK | Đúng 4/4 báo đầy | Mục 5 bị chặn (Từ chối=1) | Cân bằng 2 làn (2/2) + reset | **ĐẠT** |
| `D1-120-H006` | Nâng cao | Kiểu phường Thanh Khê | `H_AUTO_EDF` | Từ 0p chạy kịp 3 đơn EDF | Biên <= hạn chót chấp nhận OK | Trễ D (+5p) tự lọc đơn quá hạn | Tự chạy tiếp đơn sau + reset sạch | **ĐẠT** |
| `D1-120-H007` | Nâng cao | Kiểu TP Đà Nẵng | `H_AUTO_BATCH_PRIO` | Nạp Khẩn trước, Tải <= 10 | Tải đỉnh 10 <= 10 | Sắp vượt tải tự xuất chuyến cũ | Hết sạch hàng + đặt lại sạch | **ĐẠT** |
| `D1-120-H008` | Nâng cao | Kiểu phường Thanh Khê | `H_OVERFLOW_LANE` | Hàng 2: Làn dự phòng TẮT | Đúng 3: tự BẬT xả 2/nhịp | Vượt trần 5 chặn; <=1 tự TẮT | Giải tỏa >= 5 + đặt lại sạch | **ĐẠT** |
| `D1-120-H009` | Nâng cao | Kiểu TP Đà Nẵng | `H_DUAL_RESERVE` | Hai nguồn luôn >= (5,6) | Chạm sàn tự chuyển Kho dự phòng | Min thực tế (5,6) > 0 | Đạt 5 lượt + đặt lại sạch | **ĐẠT** |
| `D1-120-H010` | Nâng cao | Kiểu phường Thanh Khê | `H_DYNAMIC_REROUTE` | Thẳng mở đi -4p OK | Kẹt thẳng tự đổi Vòng -7p | Kẹt kép dừng an toàn (Quỹ >= 0) | Đạt 3 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-H011` | Nâng cao | Kiểu TP Đà Nẵng | `H_AUTO_EDF` | Từ 0p chạy kịp 3 đơn EDF | Biên <= hạn chót chấp nhận OK | Trễ D (+5p) tự lọc đơn quá hạn | Tự chạy tiếp đơn sau + reset sạch | **ĐẠT** |
| `D1-120-H012` | Nâng cao | Kiểu phường Thanh Khê | `H_AUTO_BATCH_PRIO` | Nạp Khẩn trước, Tải <= 12 | Tải đỉnh 10 <= 12 | Sắp vượt tải tự xuất chuyến cũ | Hết sạch hàng + đặt lại sạch | **ĐẠT** |
| `D1-120-H013` | Nâng cao | Kiểu TP Đà Nẵng | `H_OVERFLOW_LANE` | Hàng 2: Làn dự phòng TẮT | Đúng 3: tự BẬT xả 2/nhịp | Vượt trần 5 chặn; <=1 tự TẮT | Giải tỏa >= 5 + đặt lại sạch | **ĐẠT** |
| `D1-120-H014` | Nâng cao | Kiểu phường Thanh Khê | `H_DUAL_RESERVE` | Hai nguồn luôn >= (3,5) | Chạm sàn tự chuyển Kho dự phòng | Min thực tế (6,7) > 0 | Đạt 5 lượt + đặt lại sạch | **ĐẠT** |
| `D1-120-H015` | Nâng cao | Kiểu TP Đà Nẵng | `H_DYNAMIC_REROUTE` | Thẳng mở đi -5p OK | Kẹt thẳng tự đổi Vòng -8p | Kẹt kép dừng an toàn (Quỹ >= 0) | Đạt 3 chuyến + đặt lại sạch | **ĐẠT** |
| `D1-120-H016` | Nâng cao | Kiểu phường Thanh Khê | `H_AUTO_EDF` | Từ 0p chạy kịp 3 đơn EDF | Biên <= hạn chót chấp nhận OK | Trễ D (+4p) tự lọc đơn quá hạn | Tự chạy tiếp đơn sau + reset sạch | **ĐẠT** |
| `D1-120-H017` | Nâng cao | Kiểu TP Đà Nẵng | `H_AUTO_BATCH_PRIO` | Nạp Khẩn trước, Tải <= 8 | Tải đỉnh 7 <= 8 | Sắp vượt tải tự xuất chuyến cũ | Hết sạch hàng + đặt lại sạch | **ĐẠT** |
| `D1-120-H018` | Nâng cao | Kiểu phường Thanh Khê | `H_OVERFLOW_LANE` | Hàng 3: Làn dự phòng TẮT | Đúng 4: tự BẬT xả 2/nhịp | Vượt trần 6 chặn; <=1 tự TẮT | Giải tỏa >= 6 + đặt lại sạch | **ĐẠT** |
| `D1-120-H019` | Nâng cao | Kiểu TP Đà Nẵng | `H_DUAL_RESERVE` | Hai nguồn luôn >= (10,12) | Chạm sàn tự chuyển Kho dự phòng | Min thực tế (14,20) > 0 | Đạt 5 lượt + đặt lại sạch | **ĐẠT** |
| `D1-120-H020` | Nâng cao | Kiểu phường Thanh Khê | `H_DYNAMIC_REROUTE` | Thẳng mở đi -5p OK | Kẹt thẳng tự đổi Vòng -9p | Kẹt kép dừng an toàn (Quỹ >= 0) | Đạt 3 chuyến + đặt lại sạch | **ĐẠT** |
