# TIẾN ĐỘ XÂY DỰNG ỨNG DỤNG SOẠN ĐỀ TIN HỌC TRẺ BẢNG A (PYTHON)

- **Tác giả:** Lê Bảo Tú – Giáo viên Tin học, Trường Tiểu học Huỳnh Ngọc Huệ, Đà Nẵng
- **Kho GitHub:** `https://github.com/lebaotu/tule68` (nhánh `main`)
- **Thư mục ứng dụng:** `tht-a/` (chạy trực tiếp `tht-a/index.html` và tại `https://lebaotu.github.io/tule68/tht-a/`; địa chỉ cũ `tht-a1/` tự chuyển hướng)
- **Logo trường đã tìm thấy và nhúng:** `logo-truong-huynh-ngoc-hue-tron-sach.png` → tối ưu thành `tht-a/assets/logo-truong.png` và `assets/logo-truong.png` (320×320 PNG).

## 0. Tóm tắt khảo sát thư mục `THT 2026`

Tổng số tệp đã kiểm kê và đọc trong `THT 2026/`: **255 tệp** (136 PDF, 90 DOCX, 29 JPG).
- Đã trích xuất toàn văn 120 tệp PDF có lớp văn bản + 3 tệp DOCX có văn bản; đã đọc trực tiếp bằng thị giác các đề PDF scan trọng tâm của Đà Nẵng 2025–2026 (`2026 THT Bảng A - TP Đà Nẵng.pdf`, `2026 THT Bảng A - P. Thanh Khê.pdf`, `2026 THT Bảng A - P. Ngũ Hành Sơn.pdf`, `2026 THT Bảng A - P. Hoà Khánh.pdf`, `THT2025-Chung ket-Toanquoc-BangA.pdf`) cùng các ảnh đề mẫu (`SỐ ĐẶC BIỆT.jpg`, `Tỉnh Vĩnh Long - Đề thi mẫu.jpg`).
- Đã lọc bỏ hoàn toàn các bài/đề yêu cầu vẽ hình (Scratch, bút vẽ, turtle — phát hiện trong 28 tệp tham khảo) và **không** đưa dạng vẽ hình vào ứng dụng.

### 0.1. Cấu trúc đề thi chuẩn rút ra từ `THT 2026`
1. **Quốc hiệu / Tiêu đề:** Đơn vị tổ chức, Hội thi Tin học trẻ cấp Phường/Thành phố/Tỉnh, Năm học, Bảng A – Khối Tiểu học, Thời gian làm bài (90 / 100 / 120 phút).
2. **Bảng TỔNG QUAN ĐỀ THI:** Bài (1..4), Tên bài, Tên tệp chương trình (`TENBAI.PY` hoặc `BAI1-TENBAI.PY`), Giới hạn thời gian (1 giây/test), Điểm.
3. **Cấu trúc từng bài:** `Bài k. TÊN BÀI (TENBAI.PY)` → Câu chuyện bối cảnh thực tế → Yêu cầu → Dữ liệu vào (stdin) → Kết quả (stdout) → Ràng buộc & Subtest (40% / 60%) → Bảng Ví dụ gồm 3 cột (Dữ liệu vào | Kết quả | Giải thích chi tiết theo số).
4. **Đối chiếu thang điểm:**
   - **Cấp phường (Đà Nẵng 2025–2026):** Phường Hòa Khánh và Phường Ngũ Hành Sơn dùng **2,5 × 4 = 10 điểm** (90 phút). Riêng Phường Thanh Khê 2026 dùng 30 + 30 + 25 + 15 = 100 điểm (100 phút). Ứng dụng áp dụng chuẩn mặc định **2,5 × 4 = 10 điểm (90 phút)** cho Cấp phường.
   - **Cấp thành phố (TP Đà Nẵng 2025–2026):** Đề chính thức TP Đà Nẵng dùng **2,5 × 4 = 10 điểm** (100 phút) — khớp hoàn toàn với yêu cầu.
   - **Cấp tỉnh / khu vực:** Các đề tỉnh/khu vực dùng thang 100 điểm tăng dần độ khó; ứng dụng áp dụng chuẩn **20 + 20 + 30 + 30 = 100 điểm (120 phút)**.

### 0.2. 12 dạng bài thuật toán (không vẽ hình) rút ra từ `THT 2026`
1. `so-hoc` – Số học và chia hết (ước, bội, ƯCLN, BCNN, số nguyên tố, số chính phương, chia hết)
2. `chu-so` – Chữ số và cấu tạo số (tổng/tích chữ số, biến đổi chữ số, số đối xứng, đếm chữ số)
3. `day-so` – Dãy số và quy luật (dãy bậc nhất/bậc hai, tổng dãy, dãy loại bội, số hạng thứ N)
4. `chu-ky` – Chu kỳ và vòng tròn (đèn giao thông, nhảy vòng tròn, con lắc, chuỗi lặp)
5. `xau-ky-tu` – Xâu ký tự và mật mã (đếm ký tự, tách số trong xâu, mật thư dịch vòng, chuỗi lặp đều)
6. `thoi-gian` – Thời gian và lịch (đồng hồ giờ-phút-giây, thứ trong tuần, lịch ngày-tháng, thời điểm đẹp)
7. `danh-sach` – Dãy phần tử và thống kê (min/max, chênh lệch nhỏ nhất, tần suất, chia đoạn tối ưu)
8. `dem-to-hop` – Đếm và tổ hợp (đếm cặp/bộ ba, chọn thẻ số, chia nhóm, tổ hợp điều kiện)
9. `mo-phong` – Mô phỏng và trò chơi (rút thẻ, chia kẹo theo lượt, tưới hoa, xếp hàng theo quy tắc)
10. `luoi-hinh` – Lưới ô và đo lường (tô màu bảng/màn hình LED, lát gạch, giao hình chữ nhật – thuần số học)
11. `toi-uu` – Tối ưu và tham lam (mua gói tiết kiệm, ghép thuyền, đổi mệnh giá, cân bằng cột)
12. `thuc-te` – Toán thực tế và tiêu dùng (tính bậc thang, khuyến mãi mua tặng, đổi vỏ, đóng gói)

<details>
<summary>Danh sách đầy đủ 255 tệp đã kiểm kê trong THT 2026</summary>

#### Tệp PDF (136)
1. `01 Trang trí - Newton Grammar School.pdf`
2. `01. Truyen tin.pdf`
3. `01.pdf`
4. `02 Tô màu - Newton Grammar School.pdf`
5. `02. mat thu dich chuyen.pdf`
6. `02.pdf`
7. `03 Tích 9 - Newton Grammar School.pdf`
8. `03. Vuong quoc keo.pdf`
9. `03.pdf`
10. `04 Số đối xứng đặc biệt - Newton Grammar School.pdf`
11. `04.pdf`
12. `05 Số còn thiếu - Newton Grammar School.pdf`
13. `05.pdf`
14. `08074c90-3525-42e9-be57-773ae7f35021.pdf`
15. `1901ea61-b435-4360-b66d-4364fce10174.pdf`
16. `1ac89a8d-7f75-4c96-b6ef-3c51214fe345.pdf`
17. `1d798a15-827b-4854-8f0f-ccd6870a4d96.pdf`
18. `1f5a3958-3935-495e-805e-5c41d5cbffe9.pdf`
19. `1fa982b9-1b7a-4c58-bffe-b1875febb19f.pdf`
20. `2024-07-23 THT .pdf`
21. `2026 - THT BẢNG A KHU VỰC MIỀN NAM - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
22. `2026 - THT BẢNG A TP HUẾ - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
23. `2026 - THT BẢNG A TỈNH BẮC NINH - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
24. `2026 - THT BẢNG A TỈNH CẦN THƠ - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
25. `2026 - THT BẢNG A TỈNH GIA LAI - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
26. `2026 - THT BẢNG A TỈNH HÀ TĨNH - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
27. `2026 - THT BẢNG A TỈNH KHÁNH HOÀ - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
28. `2026 - THT BẢNG A TỈNH LÂM ĐỒNG - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
29. `2026 - THT BẢNG A TỈNH LẠNG SƠN - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
30. `2026 - THT BẢNG A TỈNH NGHỆ AN - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
31. `2026 - THT BẢNG A TỈNH NINH BÌNH - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
32. `2026 - THT BẢNG A TỈNH QUẢNG NINH - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
33. `2026 - THT BẢNG A TỈNH QUẢNG TRỊ - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
34. `2026 - THT BẢNG A TỈNH THANH HOÁ - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
35. `2026 - THT BẢNG A TỈNH TUYÊN QUANG - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
36. `2026 - THT BẢNG A VÒNG KHU VỰC BẮC TRUNG - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
37. `2026 - THT TỈNH HƯNG YÊN - CodeKidsOJ_ CodeKidsOI Online Judge.pdf`
38. `2026 THT Bảng A - P. Hoà Khánh.pdf`
39. `2026 THT Bảng A - P. Ngũ Hành Sơn.pdf`
40. `2026 THT Bảng A - P. Thanh Khê.pdf`
41. `2026 THT Bảng A - TP Đà Nẵng.pdf`
42. `2026 THT Bảng A - Đắk Lắk.pdf`
43. `2026-03-26 Mật mã.pdf`
44. `2026-03-26 Trồng cây.pdf`
45. `2026-03-26 Tô màu bàn cờ.pdf`
46. `2026-03-26 Tô màu bóng.pdf`
47. `2026-03-26 Tổng dãy số.pdf`
48. `23fb237a-32a1-43a5-805d-f981db674fc4.pdf`
49. `60191060-bb11-4677-a5b7-0187015c9223.pdf`
50. `6a426674-c1e8-4d4b-966c-d8fbb8a6e8d2.pdf`
51. `6e18c052-c067-4ee1-8bae-65d10a3195f3.pdf`
52. `77043fbd-d7f0-417a-bf39-9a48ee07f403.pdf`
53. `7c791226-5946-482e-96b6-bc722968da00.pdf`
54. `841aa9aa-5dd3-4120-ad49-612cca716b12.pdf`
55. `84ac222e-7626-40b7-b943-c7ebf9048c00.pdf`
56. `999adb13-074f-4a06-9aa0-3123e8e4c0f1.pdf`
57. `9acf09bc-8c48-43e1-8503-995f3d98a49b.pdf`
58. `A-1.pdf`
59. `A-2.pdf`
60. `A-3.pdf`
61. `A-4.pdf`
62. `A-5.pdf`
63. `An toàn giao thông.pdf`
64. `Bai 1 - Tách lẻ.pdf`
65. `BÀI TẬP - BẮC NINH 2026.pdf`
66. `Bài 2 - Rút thẻ.pdf`
67. `Bài 3 - Vòng số.pdf`
68. `Bài 4 - Số X2.pdf`
69. `Chia hết cho 6 (THTA Vòng KV Nam 2025) - 5.pdf`
70. `Chia hết.pdf`
71. `Chia kẹo 2 - .pdf`
72. `Chia kẹo.pdf`
73. `Chậm mà chắc - LQDOJ_ Le Quy Don Online Judge.pdf`
74. `DÃY SỐ HAI PHÍA.pdf`
75. `Dãy số Liên Chiểu.pdf`
76. `Dãy số chia hết.pdf`
77. `Dãy số con lắc (THTA Vòng KV Nam 2025) - 3.pdf`
78. `Dãy số.pdf`
79. `Dự án.pdf`
80. `HOÀ KHÁNH.docx.pdf`
81. `HOÀ VANG.docx (1).pdf`
82. `HOÀ XUÂN - THANH KHÊ.pdf`
83. `Huyện Gia Bình, tỉnh Bắc Ninh.pdf`
84. `HẢI CHÂU.docx (1).pdf`
85. `Họ tên.pdf`
86. `LIÊN CHIỂU.docx.pdf`
87. `Lâm Đồng 1.pdf`
88. `Lâm Đồng 2 chia bánh.pdf`
89. `Lâm Đồng.pdf`
90. `Máy lưu trữ.pdf`
91. `NHS_De1_level_A(2023).pdf`
92. `NHS_De3_level_A(2024)NHS.pdf`
93. `NHS_De6_level_A(2024).pdf`
94. `QUÂN XE VÀ QUÂN TƯỢNG.pdf`
95. `QUẢNG NINH A.docx.pdf`
96. `Số chẵn tròn -.pdf`
97. `Số thuộc địa.pdf`
98. `Số đẹp.pdf`
99. `TAM GIÁC SỐ - BẮC NINH 2026.pdf`
100. `THANH HÓA.pdf`
101. `THIẾU NHI HÀ NỘI.pdf`
102. `THT2025-Chung ket-Toanquoc-BangA.pdf`
103. `THTA 2024 Bang A (Thanh Khe) - Tong hop.pdf`
104. `TP VĨNH LONG.pdf`
105. `Thời điểm đẹp - .pdf`
106. `TÍCH HAI SỐ CHIA HẾT CHO 6.pdf`
107. `Tìm kho báu (bản khó) - LQDOJ_ Le Quy Don Online Judge.pdf`
108. `Tính tổng cột (THTA Vòng KV Nam 2025) - LQDOJ_ 2.pdf`
109. `TỔNG DÃY SỐ.pdf`
110. `Tổng chẵn lẻ - .pdf`
111. `Tổng đoạn của dãy gấp đôi.pdf`
112. `Vẽ hình - LQDOJ_ Le Quy Don Online Judge.pdf`
113. `Xuân Lộc - Đồng Nai.pdf`
114. `Xâu (THTA Vòng KV Nam 2025) - 4.pdf`
115. `Xâu gương ba màu.pdf`
116. `Xóa xâu - LQDOJ_ Le Quy Don Online Judge.pdf`
117. `Xếp hàng.pdf`
118. `ad65b250-0c88-4351-a962-f29e1143137c.pdf`
119. `b776f2de-383b-4963-b38c-38db02f2a5b7.pdf`
120. `bab66b20-55ad-46b6-b060-35eb89606ec4.pdf`
121. `c72bfdd7-4fee-46a7-94b8-cda02e147ebe.pdf`
122. `d3a21b14-0b85-4c6d-bcf6-f14ef22a6ac1.pdf`
123. `f910132d-8ca4-4e30-9fc3-6db490b8f739.pdf`
124. `f97502d9-db47-4a63-b1e0-a826555543fe.pdf`
125. `lâm đồng 3.pdf`
126. `Ăn kẹo - Bắc Ninh 2026 2.pdf`
127. `Đan hai đầu.pdf`
128. `Đếm hình.pdf`
129. `Đếm ô xanh.pdf`
130. `Đề Bảng B2.pdf`
131. `Đề khu vực miền Nam.pdf`
132. `Đề thi THT bảng A 2025.pdf`
133. `Đề-Tin-học-trẻ-tỉnh-Đắk-Lắk-2026-2027-Vòng-sơ-loại-Bảng-A.pdf`
134. `Đồng hồ (THTA Vòng KV Nam 2025) - LQDOJ_ 1.pdf`
135. `Đổi chỗ chia hết cho 11.pdf`
136. `đề Ngũ Hành Sơn.docx.pdf`

#### Tệp DOCX (90)
1. `Bà Rịa - Vũng Tàu.docx`
2. `BẮC GIANG.docx`
3. `Chợ Mới - An Giang.docx`
4. `Diễn Châu  Nghệ AN.docx`
5. `Gia Bình - Bắc Ninh.docx`
6. `Huyện Long Hồ - Vĩnh Long.docx`
7. `Huyện Nam Đàn - tỉnh Nghệ An.docx`
8. `Huyện Phú Tân - An Giang.docx`
9. `Huyện Tánh Linh - Bình Thuận.docx`
10. `Huyện Tân yên - Bắc Giang.docx`
11. `Huyện Đông Hải - Bạc Liêu.docx`
12. `Hòa Vang - Đà Nẵng.docx`
13. `Hải Châu - Đà Nẵng.docx`
14. `KHU VỰC MIỀN BẮC & MIỀN NAM - BẢNG A.docx`
15. `KHU VỰC MIỀN TRUNG(1).docx`
16. `KHU VỰC MIỀN TRUNG.docx`
17. `Kỳ Anh - Hà Tĩnh.docx`
18. `Liên Chiểu - Đà Nẵng.docx`
19. `Lạng Giang - Bắc Giang.docx`
20. `Ngã Bảy - Hậu Giang.docx`
21. `Ngô Quyền - hải Phòng.docx`
22. `Ngũ Hành Sơn - Đà Nẵng.docx`
23. `Núi Thành - Quảng Nam.docx`
24. `Quảng Ninh.docx`
25. `Quảng Yên - Quảng Ninh.docx`
26. `Quận 1 - TP HCM.docx`
27. `Quận Nam Từ Liêm - Hà Nội.docx`
28. `Quận Sơn Trà - Đà Nẵng.docx`
29. `SƠ KHẢO 2025 LẦN 3.docx`
30. `SƠ KHẢO 2025 lần 1.docx`
31. `SƠ KHẢO 2025 lần 2.docx`
32. `SƠ khảo TP HÀ NỘI.docx`
33. `Sơ khảo Hà Nội.docx`
34. `Sơn Trà - Đà Nẵng.docx`
35. `THT 2023 - Đề thi thử Bảng A.docx`
36. `TP Bắc Giang, Tỉnh Bắc Giang.docx`
37. `TP Hà Nội 2023 - Sơ khảo.docx`
38. `TP Hà Tĩnh - tỉnh Hà Tĩnh.docx`
39. `TP Hải Dương.docx`
40. `TP Nha Trang.docx`
41. `TP Pleiku tỉnh Gia Lai.docx`
42. `TP Pleiku.docx`
43. `TP Sa Đéc - Đồng Tháp.docx`
44. `TP Vũng Tàu(1).docx`
45. `TP Vũng Tàu.docx`
46. `TP Vị Thanh - Hậu Giang.docx`
47. `TP Đà Nẵng.docx`
48. `Thanh Khê - Đà Nẵng.docx`
49. `Thanh Xuân - Hà Nội.docx`
50. `Thuận Thành - Bắc Ninh.docx`
51. `Thạch Hà - Hà Tĩnh.docx`
52. `Thị xã Kỳ Anh - Hà Tĩnh.docx`
53. `Thị xã Phú Mỹ - Bà Rịa Vũng Tàu.docx`
54. `Thị xã Thái Hòa - Nghệ An.docx`
55. `Thị xã Việt Yên, Bắc Giang.docx`
56. `Triệu Phong - Quảng Trị.docx`
57. `Tuy Phong - Bình Thuận.docx`
58. `Tân Yên - Bắc Giang.docx`
59. `Tỉnh Bà Rịa - Vũng Tàu.docx`
60. `Tỉnh Bình Thuận.docx`
61. `Tỉnh Bắc Giang.docx`
62. `Tỉnh Hà Tĩnh.docx`
63. `Tỉnh Hải Dương.docx`
64. `Tỉnh Nghệ An, ...._.docx`
65. `Tỉnh Phú Yên.docx`
66. `Tỉnh Quảng Nam.docx`
67. `Tỉnh Quảng Ninh.docx`
68. `Tỉnh Quảng Trị.docx`
69. `Tỉnh Thanh Hóa.docx`
70. `Tỉnh Yên Bái.docx`
71. `Từ Sơn - Tiên Du, tỉnh Bắc Ninh.docx`
72. `Từ Sơn, Gia Bình, Quế Võ, TP Bắc Ninh, tỉnh Bắc Ninh.docx`
73. `Việt Yên - Bắc Giang.docx`
74. `VÒNG CHUNG KẾT TOÀN QUỐC.docx`
75. `VÒNG SƠ KHẢO TỰ DO.docx`
76. `Vũng Liêm - Vĩnh Long.docx`
77. `Yên Mỹ - Hưng Yên.docx`
78. `quận Hải Châu - Đà Nẵng.docx`
79. `quận Thanh Khê - Đà Nẵng.docx`
80. `Đông Triều - Quảng Ninh.docx`
81. `ĐỀ CHUNG KẾT.docx`
82. `ĐỀ TỈNH BẮC GIANG.docx`
83. `Đề Nghệ An.docx`
84. `Đề Sơ Khảo toàn quốc.docx`
85. `Đề bảng A.docx`
86. `Đề chung kết toàn quốc.docx`
87. `Đề khu vực miền Bắc.docx`
88. `Đề khu vực miền Trung.docx`
89. `Đề thi THT các quận huyện, tỉnh thành năm 2023.docx`
90. `Đề thi các huyện tỉnh năm 2022.docx`

#### Tệp ảnh JPG (29)
1. `0.Sách Ôn thi.jpg`
2. `Lạng Giang - Bắc Giang.jpg`
3. `SỐ THỨ N.jpg`
4. `SỐ ĐẶC BIỆT.jpg`
5. `THị xã Hồng Linh - Hà Tĩnh.jpg`
6. `TRÒ CHƠI.jpg`
7. `Tỉnh Vĩnh Long - Đề thi mẫu.jpg`
8. `Yên Thế - Bắc Giang.jpg`
9. `dl1.jpg`
10. `dl2.jpg`
11. `dl3.jpg`
12. `z5522629102843_25968ed382632d3a9126f0eb175f0b3e.jpg`
13. `z5522629106764_c6dd6275d182a34363cd7490204572d0.jpg`
14. `z5522629107357_601758d7fcd486e4dfea9230553ead6e.jpg`
15. `z5522629124309_cb79a8ae1a8a93539a8c795c7d1ce76c.jpg`
16. `z5522629129130_90e88b2c487753fb19c9af5d7b09170e.jpg`
17. `z7721039139141_96e58e36cdc2571da478af94009998b9.jpg`
18. `z7721039204712_ad912ef74f8509fb8991887a0751c80f.jpg`
19. `z7721039257608_ed118bf71b297d3e9ead72af4598ae8a.jpg`
20. `z7721039323011_1e568f44c7899ad337e99fd3da6a1b1c.jpg`
21. `z7721039427128_51aeb1bd4bba120e252f49a6f6b64123.jpg`
22. `z7824291910429_6df42b71a79e801c527682fdb284afc0.jpg`
23. `z7824291910437_14a7245b3d3b43ec7b22424b91662473.jpg`
24. `z7824291910459_f5a5fe686d9a0f82448aff2aee2b2f91.jpg`
25. `z7824291936287_9598d1cbc3bc89201a7a8bbf7a95f96b.jpg`
26. `z7824291936377_fb04f5b0a6979575556c20e9c18a2ce7.jpg`
27. `z7824291975093_32170323dd6c351ac132ea728f1212c8.jpg`
28. `ĐẾM Ô MÀU.jpg`
29. `ĐỒNG HỒ.jpg`
</details>

## Nhật ký các đợt thực hiện

| Đợt | Số bài thêm | Tổng bài gốc | Kết quả kiểm tra | Commit | Ghi chú |
|---|---:|---:|---|---|---|
| Đợt 1 | 50 | 50 | 600/600 test PASS, 0 lỗi, 0 trùng AST, 0 câu lặp | `94dbfee` | Khung giao diện + Pyodide offline + 50 bài đầu + bộ kiểm tra |
| Đợt 2 | 75 | 125 | 1500/1500 test PASS, 0 lỗi, 0 trùng AST, 0 câu lặp | `f794fdd` | Thêm 75 bài trải đều 12 dạng (8.0%–8.8%/dạng), 40.8% đa kiểu kết quả |
| Đợt 3 | 75 | 200 | 2400/2400 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `6dda3f3` | Nâng tổng lên 200 bài (8.0%–9.0%/dạng, 41.5% không phải 1 số) |
| Đợt 4 | 75 | 275 | 3300/3300 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `44e5511` | Nâng tổng lên 275 bài (8.0%–8.7%/dạng, 42.9% không phải 1 số) |
| Đợt 5 | 75 | 350 | 4200/4200 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `5879eec` | Nâng tổng lên 350 bài (8.3%–8.6%/dạng, 43.1% không phải 1 số) |
| Đợt 6 | 75 | 425 | 5100/5100 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `33e5184` | Nâng tổng lên 425 bài (8.2%–8.7%/dạng, 43.3% không phải 1 số) |
| Đợt 7 | 75 | 500 | 6000/6000 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `0029bf9` | Cán mốc 500 bài gốc (8.2%–8.6%/dạng, 43.2% không phải 1 số, 78.5% NC > 10^6) |
| Đợt 8 | 40 | 540 | 6480/6480 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `d855259` | Hoàn thiện đúng 540 bài gốc: tròn 45 bài/dạng × 12 dạng (8.3%/dạng), 179 Dễ / 180 TB / 181 NC |
| Kiểm thử `file://` & hoàn thiện UI | 0 | 540 | 6480/6480 test PASS, Chrome `file://` PASS toàn bộ (Worker + Fallback), 0 tràn ngang 390px/768px | `3ea9cac` | Tinh chỉnh SVG màn chào, bỏ lặp nhãn Subtest khi hiển thị/xuất Word, kiểm thử thực tế Pyodide/Word/ZIP/PDF trên `file://` |
| Phần A.1 – Địa danh Đà Nẵng mới | 0 | 540 | 6480/6480 test PASS, 0 lỗi | `89b8194` | Thay 332 địa danh quận/huyện Đà Nẵng bằng phường/xã (từ 01/07/2025) + thêm kiểm tra tự động vào `validate_bank.py` |
| Phần A.2 – Khớp giới hạn Subtest 1 & chung | 0 | 540 | 6480/6480 test PASS, 0 lỗi | `4bf8407` | Sửa 14 bài có test vượt giới hạn ST1/chung + thêm kiểm tra tự động `check_test_bounds` vào `validate_bank.py` |
| Phần A.3 – Đồng bộ `largeLimit` & `outputType` | 0 | 540 | 6480/6480 test PASS, 0 lỗi | `17e2783` | Sửa 60 cờ `largeLimit` & 3 nhãn `outputType` + validator tự tính kiểm chứng từ ràng buộc và output thật |
| Phần A.4 – Giảm dung lượng + IndexedDB | 0 | 540 | 6480/6480 test PASS, 0 lỗi | `cd57602` | Tách `meta/` (1,1MB) + nạp lười `details/` (3,1MB), nén test dài bằng `testgen`, lưu kho JSON vào IndexedDB có báo lỗi rõ |
| Phần A.5 – Năm học mặc định 2026 - 2027 | 0 | 540 | 6480/6480 test PASS, 0 lỗi | `2861311` | Đổi năm học mặc định thành `2026 - 2027` |
| Phần A.6 – Lời giải từng bước + chú thích | 0 | 540 | 6480/6480 test PASS, 0 lỗi | `4598a4e` | Thêm mục "Lời giải từng bước" cho 540/540 bài và chú thích tiếng Việt cho 220 bài thiếu + kiểm tra tự động |
| Phần A.7 – Sửa 390px, toast & tên trường khi in | 0 | 540 | 6480/6480 test PASS, 0 lỗi | `dd0c21c` | Chống cắt cột bảng Tổng quan 390px, không chồng toast, giữ nguyên 2 dòng `TRƯỜNG TIỂU HỌC / HUỲNH NGỌC HUỆ` khi in & Word |
| Phần A.8 – Thay cặp gần trùng SH019 & DT015 | 0 | 540 | 6480/6480 test PASS, 0 lỗi, 0 gần trùng | `e6150d5` | Thay `SH019` (`CHUSOKHAC0GT.PY`) và `DT015` (`DENDOCLAP.PY`) bằng thuật toán hoàn toàn mới |
| Mục 9 – Khóa mã PIN SHA-256 (8 chữ số) | 0 | 540 | Chrome `file://` PASS 8/8 mục (SHA-256 fallback, khóa 60s, Khóa lại, 390px, IndexedDB) | `7eebff0` | Khóa tab Soạn đề/Xem đề/Đáp án/Ngân hàng bằng SHA-256 (`crypto.subtle` + JS fallback), không lưu PIN rõ, khóa 60s khi sai 5 lần, nút Khóa lại |
| Đợt 9 (Phần B.1) | 85 | 625 | 7500/7500 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `b921063` | +85 bài gốc mới (52–53 bài/dạng, 43.2% không phải 1 số, 85.6% NC > 10^6, địa danh mới 100%) |
| Tinh chỉnh Mục 1–5 (PIN toàn app, thương hiệu, 390px, in trang 1, đa dạng câu kết) | 0 | 625 | 7500/7500 test PASS, 0 lỗi; Chrome `file://` PASS (PIN 12/12 lối vào, 390/768/1024/1440px 2 dòng & 0 tràn, PDF Bài 1 trang 1) | `90b5a8e` | Khóa PIN mọi lối vào/7 tab; logo 68px sát góc trái + tên trường phông có chân gold `#d99a1e`; topbar 2 dòng mọi cỡ màn; đưa Bài 1 lên trang 1 khi in; viết lại 309 câu kết (`Em hãy viết chương trình`: 0/625) |
| Đợt 10 (Phần B.2) | 85 | 710 | 8520/8520 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `a1b7516` | +85 bài gốc mới (59–60 bài/dạng, 43.4% không phải 1 số, 86.2% NC > 10^6, địa danh mới 100%) |
| Đợt 11 (Phần B.3) | 85 | 795 | 9540/9540 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `a2edfe3` | +85 bài gốc mới (66–67 bài/dạng, 43.5% không phải 1 số, 86.9% NC > 10^6, địa danh mới 100%) |
| Đợt 12 (Phần B.4) | 85 | 880 | 10560/10560 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `f531e50` | +85 bài gốc mới (73–74 bài/dạng, 43.6% không phải 1 số, 87.5% NC > 10^6, địa danh mới 100%) |
| Đợt 13 (Phần B.5) | 85 | 965 | 11580/11580 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `ae34016` | +85 bài gốc mới (80–81 bài/dạng, 43.6% không phải 1 số, 88.0% NC > 10^6, địa danh mới 100%) |
| Đợt 14 (Phần B.6) | 85 | 1050 | 12600/12600 test PASS, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `18bc13b` | +85 bài gốc mới — vượt mốc 1.000 bài! (87–88 bài/dạng, 349D/349TB/352NC, 43.4% không phải 1 số, 88.4% NC > 10^6) |
| Sửa trước Đợt 15 (Mục 1–3) | 0 | 1050 | 12600/12600 test PASS, 1633/1633 testgen JS=Py, 0 lỗi | `fccc480` | Lưu hằng số lớn dạng chuỗi trong `testgen` (sửa `LH071` test 9) + đối chiếu JS/Py trong `validate_bank.py`; logo topbar 64px máy tính / 48px ở 390px, tên trường 2 dòng; `HUỲNH NGỌC HUỆ` navy (Sáng) / vàng (Tối) |
| Đợt 15 | 90 | 1140 | 13680/13680 test PASS, 1795/1795 JS=Py, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `3c66eb5` | +90 bài gốc mới: tròn 95 bài/dạng × 12 dạng (379D/379TB/382NC, 45.4% không phải 1 số, 89.0% NC > 10^6) |
| Đợt 16 | 90 | 1230 | 14760/14760 test PASS, 2015/2015 JS=Py, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `1670fe5` | +90 bài gốc mới (102–103 bài/dạng, 408D/410TB/412NC, 47.0% không phải 1 số, 89.6% NC > 10^6) |
| Đợt 17 | 90 | 1320 | 15840/15840 test PASS, 2248/2248 JS=Py, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `13bebf0` | +90 bài gốc mới: tròn 110 bài/dạng × 12 dạng (440D/441TB/439NC, 48.6% không phải 1 số, 90.0% NC > 10^6) |
| Đợt 18 | 90 | 1410 | 16920/16920 test PASS, 2451/2451 JS=Py, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `5886631` | +90 bài gốc mới (117–118 bài/dạng, 470D/471TB/469NC, 50.7% không phải 1 số, 90.6% NC > 10^6) |
| Đợt 19 | 90 | 1500 | 18000/18000 test PASS, 2677/2677 JS=Py, 0 lỗi, 0 trùng AST, 0 gần trùng, 0 câu lặp | `17b3300` | +90 bài gốc mới — cán mốc tròn 1.500 bài: 125 bài/dạng × 12 dạng, 500D/500TB/500NC, 52.7% không phải 1 số, 91.2% NC > 10^6 |
| Rà soát cuối (Mục 4–5) | 0 | 1500 | 18000/18000 test PASS, 2677/2677 JS=Py, 0 lỗi, 0 tên bảng A1 sót, 0 tên trường khác sót | (Rà soát cuối) | Đổi hiển thị "bảng A1" → "bảng A" toàn giao diện/nội dung (giữ nguyên thư mục & link `tht-a1`); thay toàn bộ 599 bài có tên trường tiểu học khác sang "Trường Tiểu học Huỳnh Ngọc Huệ" và đồng bộ test (`XK001`, `XK012`, `XK017`, `XK082`) |
| Việc 7 – Đa dạng câu kết (Đợt 15–19) | 0 | 1500 | 18000/18000 test PASS, 2677/2677 JS=Py, 0 lỗi; 0 bài còn câu kết bắt đầu bằng "Em hãy/Hãy" | (xem git log) | Đổi câu kết 204 bài sang 6 kiểu mô tả/nêu vấn đề ("Cần…", "Nhiệm vụ lúc này là…", "Vấn đề đặt ra là…"…), phần "Yêu cầu" giữ nguyên |
| Việc 6 – Topbar 700–744px | 0 | 1500 | Chrome sau khi soạn đề: 0 tràn ngang ở 390/600/700/744/768/820/1024/1440 (5 tab; trước sửa 700 và 744 tràn 751px) | (xem git log) | `css/app.css`: 681–800px cho topbar xuống dòng, thu logo và khoảng cách nút Tự động/Sáng/Tối |
| Việc 5 – Khối QR tác giả cuối đề | 0 | 1500 | validate 0 lỗi; QR giải mã đúng 3 dòng từ PDF (OpenCV, 400dpi); PDF 3 trang chỉ 1 khối ở cuối; Word .docx hợp lệ XML + ảnh nhúng | (xem git log) | `scripts/make_qr.py` (qrcode+Pillow, mức H, chấm bo tròn gradient #1d4aa8→#2f6ad9, mắt bo góc, logo tròn cắt sạch, khung bo viền xanh) → `assets/qr-tac-gia.png` + `js/qr_data.js` (base64, offline); bỏ dòng chấm Họ tên/SBD/Phòng thi; khối QR 2,2cm + 3 dòng chữ nhỏ ở cả in/PDF và Word |
| Việc 4 – Chân trang chỉ số trang | 0 | 1500 | Chrome PDF 3 trang: chân trang chỉ `Trang x/3`, không còn link/ngày giờ/tiêu đề dù bật Đầu trang và chân trang; Word .docx hợp lệ XML, footer PAGE/NUMPAGES | (xem git log) | `@page` margin box `@bottom-right`, lề trên 8mm/dưới 14mm để Chrome không in header/footer mặc định, dòng nhắc "Khi in, tắt mục Đầu trang và chân trang" (không in), Word có chân trang chỉ `Trang X/Y` |
| Việc 3 – Đầu trang 1 theo mẫu phường | 0 | 1500 | validate 0 lỗi; PDF 3 bài (Chrome) đúng đầu trang | (xem git log) | Đầu đề 4 dòng trái (TRƯỜNG TH HUỲNH NGỌC HUỆ / HỘI THI TIN HỌC TRẺ / NĂM HỌC gạch chân / ĐỀ THI CHÍNH THỨC), phải: ĐỀ THI BẢNG A - KHỐI TIỂU HỌC + thời gian, bỏ `(Python)`; ô Năm học ở tab Soạn đề (mặc định 2026-2027, localStorage); cả in/PDF và Word |
| Việc 2 – starterCode 0/10 | 0 | 1500 | 18000/18000 test PASS, 2677/2677 JS=Py, 0 lỗi; starterCode chạy trên TẤT CẢ test: 1500/1500 bài 0/10 | (xem git log) | Sửa 98 starterCode Đợt 17–19 (in `CHUA_LAM`), `validate_bank.py` kiểm tra starter trên mọi test |
| Việc 1 – Sửa harness JS | 0 | 1500 | 18000/18000 test PASS, 2677/2677 JS=Py (0 lệch), 0 lỗi; chạy bằng jsc (máy chưa cài node) | (xem git log) | `var window = globalThis;` → `globalThis.window = globalThis;` trong `validate_bank.py` |

## Kết quả kiểm thử thực tế trên `file://` (Mac M4)

- **Google Chrome (`file:///.../tht-a1/index.html`):**
  - Tải 540/540 bài gốc, logo trường 320×320, phông offline `Be Vietnam Pro` & `Lexend`, 0 lỗi console / 0 ngoại lệ runtime.
  - Soạn đề, đổi riêng từng bài, thang điểm Cấp phường (2,5×4=10), Cấp thành phố (2,5×4=10), Cấp tỉnh (20+20+30+30=100), bộ đếm chống lặp `Đã dùng x/540 bài`: **Đạt**.
  - Chấm bài Python bằng **Pyodide 3.12 offline** (`pyodide/pyodide-offline.js`) ở cả chế độ **Blob Worker** (`mode="worker"`) lẫn chế độ **trực tiếp dự phòng** (`mode="main"` giả lập trình duyệt chặn Worker trên `file://`):
    - `starterCode`: 0/10 test, 0 điểm (không tự ăn điểm).
    - `solution`: 10/10 AC (ST1: 4/4, ST2: 6/6, đạt tối đa điểm, kể cả bài Nâng cao `CS045` giới hạn `10^12`).
    - Vòng lặp vô hạn `while True: pass`: bắt `TLE` đúng hạn mức thời gian, tự phục hồi chạy bài tiếp theo bình thường.
  - Xuất Word đề thi (`.docx`, 62.883 byte) & Đáp án/HDC (`.docx`, 112.512 byte): mở kiểm tra bằng `zipfile` + `xml.etree.ElementTree`, hợp lệ chuẩn OOXML, phông `Times New Roman`.
  - Xuất bộ test `.zip` (183.775 byte, 40 `.inp`, 40 `.out`, 4 `.PY`): kiểm tra CRC32 `testzip() == None`.
  - In / Lưu PDF (`Page.printToPDF`): tạo PDF 5 trang (295.879 byte), đầy đủ bảng `TỔNG QUAN ĐỀ THI` và nội dung tiếng Việt.
  - Responsive: **0 tràn ngang** trên cả 7 tab ở màn hình điện thoại dọc **390×844** (`scrollWidth = 390`) và iPad **768×1024** (`scrollWidth = 768`).
  - Trang mục lục gốc `file:///.../index.html`: tải logo và thẻ dẫn sang `tht-a1/index.html` đầy đủ.
- **Safari (macOS):** `safaridriver` báo máy chưa bật tùy chọn Developer → *Allow Remote Automation* nên không điều khiển tự động được từ CLI; tuy nhiên toàn bộ mã `grader.js` đã dùng `DecompressionStream('gzip')` (Safari 16.4+/iPadOS 16.4+) và đã kiểm thử thành công cơ chế dự phòng `mode="main"` khi Blob Worker bị chặn trên `file://`.

## Cập nhật 10/12/2026 (theo góp ý của thầy Tú)

1. **Đầu đề in A4:** tăng khoảng cách giữa khối trường ("HUỆ") và khối "ĐỀ THI CHÍNH THỨC"; khối bên phải "ĐỀ THI BẢNG A - KHỐI TIỂU HỌC" và dòng thời gian tự xuống dòng, không bị cắt (bản in và Word).
2. **Bỏ đường dẫn web và ngày giờ ở chân trang khi in:** ứng dụng tự dàn trang A4 (`@page { margin: 0 }`, lề nằm trong trang) và tự ghi **Trang X/Y** ở góc dưới bên phải. Riêng Safari trên iPad/iPhone luôn tự in đường dẫn và ngày giờ (không tắt được bằng CSS), nên có thêm nút **Tải PDF (in từ iPad)**: tạo tệp PDF in sạch ngay trên máy, không cần mạng.
3. **Giao diện Tự động:** mặc định theo sáng/tối của hệ thống và đổi ngay khi iPad chuyển chế độ.
4. **Mã PIN:** hỏi lại mỗi lần tải hoặc làm mới trang (chỉ giữ trong bộ nhớ), vẫn khóa 60 giây sau 5 lần sai và có nút **Khóa lại**.
5. **Địa chỉ mới:** `https://lebaotu.github.io/tule68/tht-a/`; địa chỉ cũ `tht-a1/` tự chuyển hướng. Dữ liệu đã lưu trên máy vẫn giữ nguyên.
6. **Mã QR tác giả:** nhỏ (2 cm, mức sửa lỗi H, có logo trường) ở góc dưới bên phải **trang cuối**, không kèm chữ, không sinh thêm trang; quét ra 4 dòng: Tác giả, Chức vụ, Đơn vị, Website `https://thhuynhngochue.edu.vn`. Áp dụng cho bản in, Tải PDF và Word.
7. **Màn chào:** cảnh động học sinh gõ máy và máy chiếu chạy mã Python (màn hình ngang rộng), thẻ thành ngữ, ca dao, châm ngôn về tôn sư trọng đạo tự đổi sau 20 giây.
8. **Ngân hàng đề:** đa dạng câu kết của 170 câu chuyện (bỏ các câu khuôn mẫu), giữ nguyên yêu cầu, dữ liệu và bộ test; kiểm tra lại toàn bộ 1.500 bài: 0 lỗi.

## Cập nhật 10/12/2026 (vòng 2, sau khi thầy Tú thử trên iPad)

1. **Học sinh gõ máy:** vẽ lại cánh tay ngắn, đúng tỉ lệ; bàn tay đặt sát bàn phím, chuyển động gõ nhẹ.
2. **Cảnh động trên điện thoại, máy tính bảng dọc và iPad ngang vừa:** bản thu gọn (học sinh và màn chiếu gõ Python) nằm dưới phần chữ giới thiệu; màn hình ngang rộng vẫn dùng bản lớn ở dải trên. Hỗ trợ giao diện tối và giảm chuyển động.
3. **Logo:** bản cắt sạch từ mép ngoài vòng xanh trở vào, nền ngoài trong suốt, bỏ viền trắng (`tht-a/assets/logo-truong.png`, bản gốc dùng lại: `/workspace/brand-qr/assets/school-logo-tron-sach.png`); cũng dùng ở giữa mã QR.
4. **Đầu đề in A4, Tải PDF và Word:** gạch dưới "NĂM HỌC" cách chữ rõ ràng; dòng "Thời gian làm bài ... (không kể thời gian giao đề)" nằm trọn một dòng; bỏ dòng "ĐỀ THI CHÍNH THỨC".
5. **Mã QR trang cuối:** nằm ở góc phải dưới, cao hơn dòng "Trang X/Y" (QR trên, số trang dưới) ở bản in, Tải PDF và Word.
