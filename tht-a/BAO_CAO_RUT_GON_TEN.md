# Báo cáo rút gọn tên 1500 bài cũ

Nhánh `grok/tht-a-rut-gon-ten`. Đã xử lý đủ `meta_01.js` đến `meta_19.js`. Không sửa `meta_20.js` đến `meta_24.js`, không sửa đề, test, lời giải hay giao diện.

Mỗi tên mới có 2 đến 5 từ, viết hoa, có dấu, nói việc bài yêu cầu tính. Tên được đặt theo yêu cầu và câu chuyện của từng bài.

## Kết quả kiểm tra

| Hạng mục | Kết quả |
| --- | --- |
| Số bài đã đổi tên | 1500 / 1500 |
| Số từ mỗi tên | 2 đến 5. Trong đó 3 từ: 1, 4 từ: 85, 5 từ: 1414 |
| Viết hoa toàn bộ | 1500 / 1500 |
| Trùng tên trong 2000 bài | 0 |
| Dấu câu trong tên | 0 |
| Từ cấm đập, hot, game, lậu, ném, trộm, bắn | 0 |
| `python3 scripts/validate_bank.py` | 2000 bài, 24000 test, 0 lỗi |
| Test Node `test-exam.cjs`, `test-browser.cjs` | Không chạy được vì máy không có lệnh `node` |

Bốn tên mới giữ nguyên cụm của tên cũ vì cụm đó đã đúng việc cần tính và đã đủ 4 hoặc 5 từ, chỉ chuyển sang chữ hoa: TG009, TG010, DS063, SH072.

## Bảng tên

| Mã | Tên cũ | Tên mới |
| --- | --- | --- |
| SH001 | Chia túi quà dã ngoại | SỐ TÚI CHIA ĐỀU |
| SH002 | Tách tổng hai số lẻ | TỔNG HAI SỐ LẺ |
| SH003 | Xếp hàng hình chữ nhật | CẶP TÍCH BẰNG N |
| SH004 | Đèn lồng bên sông Hàn | ĐẾM BỘI A HOẶC B |
| SH005 | Viên gạch khảm vỏ sò | ĐẾM SỐ CHÍNH PHƯƠNG |
| CS001 | Biến đổi vé may mắn | ĐỔI CHỮ VỀ BỐN TÁM |
| CS002 | Số bậc thang liền kề | SỐ BẬC THANG |
| CS003 | Tổng chữ số chẵn và lẻ | TỔNG CHỮ CHẴN LẺ |
| CS004 | Đánh số kiện hàng | N DÙNG ĐÚNG K CHỮ |
| CS005 | Thu gọn một chữ số | ĐẾM BƯỚC VỀ MỘT CHỮ |
| DS001 | Xếp sỏi bậc thang | HẠNG N HIỆU TĂNG DẦN |
| DS002 | Cộng đuôi tạo dãy số | HẠNG N CỘNG CHỮ CUỐI |
| DS003 | Tổng khối lẻ và khối chẵn | TỔNG LẺ RỒI TỔNG CHẴN |
| DS004 | Dãy số lọc bội đặc biệt | HẠNG N TRÁNH BA BỘI |
| CK001 | Đèn giao thông ngã tư | MÀU ĐÈN TẠI GIÂY T |
| CK002 | Nhảy ô quanh vòng tròn | Ô SAU K LẦN NHẢY |
| CK003 | Đoạn chữ trên dây cờ | ĐOẠN LẶP TỪ VỊ TRÍ |
| CK004 | Con lắc đồng hồ Bà Nà | VẠCH LẮC TẠI BƯỚC N |
| XK001 | Đếm ký tự mật khẩu | ĐẾM HOA THƯỜNG VÀ SỐ |
| XK002 | Giải mã mật thư số | GHÉP CẮT ĐUÔI VÀ TỔNG |
| XK003 | Mật mã dịch vòng | DỊCH CHỮ HOA TIẾN K |
| XK004 | Xếp lại chuỗi lặp đều | HOÁN VỊ K ĐOẠN GIỐNG |
| TG001 | Tính thứ ngày bế mạc | THỨ SAU ĐÚNG N NGÀY |
| TG002 | Đồng hồ ga Đà Nẵng | GIỜ PHÚT SAU K PHÚT |
| TG003 | Đổi thời gian tàu robot | ĐỔI GIÂY RA BỐN MỐC |
| TG004 | Đồng hồ đối xứng | ĐẾM MỐC GIỜ ĐỐI XỨNG |
| DL001 | Thống kê điểm thi | ĐIỂM CAO THẤP KÈM LẦN |
| DL002 | Chiều cao gần nhau nhất | HIỆU TUYỆT ĐỐI NHỎ NHẤT |
| DL003 | Mã thẻ phổ biến nhất | MÃ DÀY NHẤT KÈM LẦN |
| DL004 | Chia đội kéo co | TÍCH HAI TỔNG ĐOẠN LIỀN |
| DT001 | Góp tiền mua quà | ĐẾM CẶP TỔNG ĐẠT P |
| DT002 | Số thẻ có tổng chữ số | ĐẾM M CHỮ TỔNG S |
| DT003 | Ghép khung tam giác | ĐẾM BỘ BA TAM GIÁC |
| DT004 | Cặp số chia hết cho K | ĐẾM CẶP TỔNG CHIA K |
| MP001 | Robot leo dốc Sơn Trà | SỐ NGÀY LEO VƯỢT MỐC |
| MP002 | Chia kẹo theo vòng | CHIA KẸO VÒNG VÀ DƯ |
| MP003 | Tưới vườn hoa công viên | PHÚT PHỦ HẾT MỌI LUỐNG |
| MP004 | Xếp hàng ba nhóm | SỐ THỨ K BA NHÓM |
| LH001 | Lát gạch sân khấu | TỔNG GẠCH KÈM VIỀN NGOÀI |
| LH002 | Tô màu hai chữ thập | SỐ Ô HAI CHỮ THẬP |
| LH003 | Hai tấm thảm chồng nhau | HAI HÌNH CÓ GIAO DƯƠNG |
| LH004 | Bảng đèn LED cầu Rồng | ĐẾM XANH ĐỎ SAU LẬT |
| TU001 | Mua bánh liên hoan | SỐ BÁNH MUA TỐI ĐA |
| TU002 | Chèo thuyền trên sông Hàn | ÍT THUYỀN CHỞ HAI NGƯỜI |
| TU003 | Đổi tiền ít tờ nhất | SỐ TỜ BA MỆNH GIÁ |
| TU004 | Cân bằng ba chồng sách | SỐ BƯỚC CÂN BA CHỒNG |
| TT001 | Tiền nước sinh hoạt | TIỀN NƯỚC BA BẬC THANG |
| TT002 | Khuyến mãi mua vở | VỞ PHẢI MUA VÀ TẶNG |
| TT003 | Đổi vỏ hộp sữa | SỐ HỘP UỐNG ĐỔI VỎ |
| TT004 | Đóng thùng hàng cứu trợ | ÍT THÙNG ĐÓNG HẾT KIỆN |
| SH006 | Biển số nguyên tố | SỐ CÓ ĐÚNG HAI ƯỚC |
| SH007 | Gộp hộp bánh chia tổ | THƯƠNG DƯ VÀ SỐ BÙ |
| SH008 | Tổng ước thưởng câu lạc bộ | TỔNG ƯỚC NHỎ HƠN N |
| SH009 | Thừa số nhỏ nhất và lớn nhất | THỪA SỐ NGUYÊN TỐ BIÊN |
| SH010 | Chữ số không cuối giai thừa | SỐ KHÔNG CUỐI GIAI THỪA |
| SH011 | Tổng các bội số trong đoạn | TỔNG BỘI K ĐẾN N |
| CS006 | Kiểm tra thẻ số đối xứng | ĐỌC XUÔI NGƯỢC NHƯ NHAU |
| CS007 | Chữ số lớn nhất và nhỏ nhất | CHỮ SỐ LỚN VÀ NHỎ |
| CS008 | Đếm số thẻ mang chữ số may mắn | ĐẾM SỐ CHỨA CHỮ D |
| CS009 | Xóa một chữ số được số lớn nhất | SỐ LỚN NHẤT SAU XÓA |
| CS010 | Số đối xứng kế tiếp | SỐ ĐỐI XỨNG LIỀN SAU |
| CS011 | Chữ số thứ K trên băng số | CHỮ SỐ VỊ TRÍ K |
| DS005 | Chữ số cuối dãy Fibonacci | CHỮ CUỐI HẠNG TỔNG HAI |
| DS006 | Tổng ô vuông mô hình bậc thang | TỔNG BÌNH PHƯƠNG ĐẾN N |
| DS007 | Tìm tầng của thẻ số tam giác | HÀNG TAM GIÁC CHỨA X |
| DS008 | Hành trình dãy số Collatz | BƯỚC VỀ MỘT KÈM ĐỈNH |
| DS009 | Tổng lũy thừa gấp đôi | TỔNG CÁC LŨY THỪA HAI |
| DS010 | Tổng các số không chia hết cho ba | TỔNG ĐOẠN KHÔNG BỘI BA |
| DS011 | Số thứ N trong dãy lặp bậc thang | HẠNG N DÃY LẶP TĂNG |
| CK005 | Lịch trực nhật vòng tròn | BẠN TRỰC NGÀY THỨ N |
| CK006 | Chữ số tận cùng lũy thừa | CHỮ ĐƠN VỊ LŨY THỪA |
| CK007 | Hai chiếc đèn tín hiệu cùng sáng | GIÂY CÙNG SÁNG KÈM LẦN |
| CK008 | Vòng quay bảng chữ cái | CHỮ CÁI SAU K NHẢY |
| CK009 | Tổng sóng số tăng giảm tuần hoàn | TỔNG ĐẦU DÃY SÓNG SỐ |
| CK010 | Tọa độ robot tuần tra lưới | TỌA ĐỘ SAU S BƯỚC |
| XK005 | Chuẩn hóa họ tên | HỌ TÊN VIẾT HOA ĐẦU |
| XK006 | Kiểm tra xâu đảo chữ | KIỂM TRA HAI XÂU ĐẢO |
| XK007 | Đếm từ đủ độ dài | ĐẾM TỪ DÀI ĐẠT K |
| XK008 | Nén xâu ký tự | NÉN ĐOẠN CHỮ GIỐNG NHAU |
| XK009 | Giải nén xâu ký tự | GIẢI NÉN CẶP CHỮ SỐ |
| XK010 | Đoạn con đối xứng dài nhất | ĐOẠN ĐỐI XỨNG DÀI NHẤT |
| XK011 | Ký tự xuất hiện một lần | SỐ LOẠI KÈM CHỮ ĐƠN |
| TG005 | Kiểm tra năm nhuận | CÓ PHẢI NĂM NHUẬN |
| TG006 | Khoảng cách giữa hai mốc giờ | SỐ PHÚT GIỮA HAI MỐC |
| TG007 | Ngày thứ mấy trong năm | THỨ TỰ NGÀY TRONG NĂM |
| TG008 | Tổng thời gian chạy tiếp sức | TỔNG GIỜ PHÚT GIÂY |
| TG009 | Đếm năm nhuận trong đoạn | ĐẾM NĂM NHUẬN TRONG ĐOẠN |
| TG010 | Ngày tháng sau K ngày | NGÀY THÁNG SAU K NGÀY |
| DL005 | Phần tử vượt trung bình | ĐẾM SỐ VƯỢT TRUNG BÌNH |
| DL006 | Giá trị lớn nhất và lớn nhì | MỨC LỚN NHẤT VÀ NHÌ |
| DL007 | Đoạn tăng liên tiếp dài nhất | ĐOẠN TĂNG CHẶT DÀI NHẤT |
| DL008 | Xoay vòng trái danh sách | XOAY TRÁI K VỊ TRÍ |
| DL009 | Tổng đoạn K phần tử lớn nhất | TỔNG LỚN NHẤT ĐOẠN K |
| DL010 | Đếm cặp có tổng bằng S | ĐẾM CẶP TỔNG BẰNG S |
| DT005 | Đếm hình chữ nhật theo chu vi | ĐẾM KHUNG CÙNG CHU VI |
| DT006 | Cách đổi tiền mệnh giá 10 và 20 | ĐẾM CÁCH ĐỔI HAI MỆNH |
| DT007 | Đếm cặp có tích chẵn | ĐẾM CẶP TÍCH CHẴN |
| DT008 | Lập số có ba chữ số khác nhau | ĐẾM SỐ BA CHỮ KHÁC |
| DT009 | Đếm bộ ba có tổng bằng N | ĐẾM BỘ BA TỔNG N |
| DT010 | Đếm cặp có tích chia hết cho 6 | ĐẾM CẶP TÍCH CHIA SÁU |
| MP005 | Trò chơi bốc sỏi bên bờ biển | SỐ LƯỢT GIẢM VỀ KHÔNG |
| MP006 | Đường chạy công viên ven sông | HAI VỊ TRÍ KÈM CÁCH |
| MP007 | Vòng tròn truyền cờ sân trường | SỐ CUỐI VÒNG LOẠI K |
| MP008 | Hành trình robot trở về trạm | KIỂM TRA ROBOT VỀ GỐC |
| MP009 | Chiến dịch trồng cây xanh Sơn Trà | ÍT NGÀY TRỒNG ĐỦ CÂY |
| MP010 | Hộp xếp bi tháp lẻ | TẦNG LẺ ĐẦY KÈM DƯ |
| LH005 | Cắt mảnh bìa làm thẻ học tập | SỐ HÌNH VUÔNG CẠNH K |
| LH006 | Hai quân hậu trên bàn cờ lớn | KIỂM TRA HAI HẬU CHIẾU |
| LH007 | Diện tích phủ hai tấm bạt sân trường | DIỆN TÍCH HỢP HAI HÌNH |
| LH008 | Tìm ghế ngồi trong hội trường lớn | HÀNG VÀ CỘT CHỨA X |
| LH009 | Ô đen trên khung viền bàn cờ | SỐ Ô ĐEN VIỀN NGOÀI |
| LH010 | Đếm hình vuông trên lưới lớn | TỔNG HÌNH VUÔNG LẤY DƯ |
| TU005 | Chọn đồ chơi tiết kiệm nhất | TIỀN NHỎ NHẤT MUA K |
| TU006 | Mua nhiều quà nhất trong ngân sách | MÓN NHIỀU NHẤT VỪA TIỀN |
| TU007 | Xếp hàng mua sách giảm thời gian chờ | TỔNG THỜI CHỜ NHỎ NHẤT |
| TU008 | Xếp tháp gạch bền vững | CHIỀU CAO THÁP VÀ DƯ |
| TU009 | Máy biến đổi số hai nút bấm | BƯỚC ÍT CỘNG NHÂN ĐÔI |
| TU010 | Mua sữa cho buổi dã ngoại | ÍT TIỀN MUA ĐỦ SỮA |
| TT005 | Ngân sách tham quan Bảo tàng Đà Nẵng | TIỀN VÉ DƯ HAY THIẾU |
| TT006 | Tính cước gửi bưu kiện sách báo | TIỀN CƯỚC THEO KHỐI LƯỢNG |
| TT007 | Đóng gói phần quà khuyến học | QUÀ NHIỀU NHẤT KÈM DƯ |
| TT008 | Nuôi heo đất cuối tuần | TỔNG TIẾT KIỆM K TUẦN |
| TT009 | Tính tiền photo tài liệu ôn tập | TỔNG TRANG KÈM TIỀN IN |
| TT010 | Đổi phiếu thưởng hội chợ xuân | NHIỀU QUÀ HAI CÔNG THỨC |
| TT011 | Hai vòi bơm nước vườn trường | ÍT PHÚT HAI VÒI ĐẦY |
| SH012 | Thẻ số hoàn hảo | TỔNG ƯỚC ĐÚNG BẰNG N |
| SH013 | Đếm biển nguyên tố trong đoạn | ĐẾM NGUYÊN TỐ TRONG ĐOẠN |
| SH014 | Rút gọn phân số về tối giản | PHÂN SỐ RÚT TỐI GIẢN |
| SH015 | Đếm ước số lẻ của tấm vé | ĐẾM ƯỚC NGUYÊN DƯƠNG LẺ |
| SH016 | Số mũ thừa số trong giai thừa | SỐ MŨ TRONG GIAI THỪA |
| SH017 | Hai bội số kẹp gần nhất | HAI BỘI KẸP SÁT N |
| CS012 | Tích các chữ số khác không | TÍCH CÁC CHỮ KHÁC KHÔNG |
| CS013 | Dãy chữ số leo dốc tăng dần | KIỂM TRA CHỮ TĂNG CHẶT |
| CS014 | Ghép số lớn nhất và nhỏ nhất | HAI SỐ LỚN NHỎ GHÉP |
| CS015 | Tổng chữ số là số nguyên tố | ĐẾM SỐ TỔNG NGUYÊN TỐ |
| CS016 | Đảo một đoạn tạo số lớn nhất | SỐ LỚN NHẤT MỘT LẬT |
| CS017 | Đếm số có chữ số hàng đơn vị | ĐẾM SỐ CUỐI BẰNG D |
| DS012 | Tổng tháp khối lập phương | TỔNG LẬP PHƯƠNG ĐẾN N |
| DS013 | Hai chữ số cuối dãy Tribonacci | DƯ TRĂM KÈM CHỮ CUỐI |
| DS014 | Số hạng thứ N của dãy biến đổi | HẠNG N THEO CHẴN LẺ |
| DS015 | Kiểm tra thẻ số tam giác | KIỂM TRA SỐ TAM GIÁC |
| DS016 | Số thứ K chia hết cho A hoặc B | HẠNG K BỘI HAI SỐ |
| DS017 | Hàng số lẻ trên bảng đèn | ĐẦU HÀNG LẺ KÈM TỔNG |
| DS018 | Tổng thương nguyên chia liên tiếp | TỔNG CÁC THƯƠNG NGUYÊN |
| CK011 | Vòng quay năm sắc màu | MÀU DỪNG SAU K NẤC |
| CK012 | Đếm giây sáng của dây đèn nháy | TỔNG GIÂY ĐÈN ĐANG SÁNG |
| CK013 | Ba chiếc chuông cùng ngân vang | MỐC VÀ LẦN BA CHUÔNG |
| CK014 | Độ dài chu kỳ máy tạo mã số | ĐỘ DÀI CHU KỲ LẶP |
| CK015 | Số bóng đèn được bật trên vòng | SỐ ĐÈN NHẢY KHÁC NHAU |
| CK016 | Phát phiếu khuyến học theo tuần | TỔNG PHIẾU KÈM NGÀY KẾT |
| XK012 | Đếm nguyên âm trong xâu | ĐẾM KÝ TỰ NGUYÊN ÂM |
| XK013 | Đảo ngược thứ tự từ | THỨ TỰ TỪ ĐẢO NGƯỢC |
| XK014 | Rút gọn ký tự giống nhau liền kề | GOM KÝ TỰ GIỐNG KỀ |
| XK015 | Đếm số lần xuất hiện xâu mẫu | SỐ LẦN MẪU GỐI CHỒNG |
| XK016 | Kiểm tra xâu dãy con | KIỂM TRA LÀ DÃY CON |
| XK017 | Tìm từ dài nhất trong câu | TỪ DÀI NHẤT CÙNG SỐ |
| TG011 | Số ngày của tháng | ĐỘ DÀI THÁNG DƯƠNG LỊCH |
| TG012 | Giờ kết thúc chiếu phim | MỐC KẾT THÚC BUỔI CHIẾU |
| TG013 | Khoảng cách giữa hai ngày | SỐ NGÀY CHÊNH HAI MỐC |
| TG014 | Đồng hồ sau một giây | ĐỊNH DẠNG SAU THÊM GIÂY |
| TG015 | Kiểm tra ngày hợp lệ | NGÀY THÁNG NĂM HỢP LỆ |
| TG016 | Hai đồng hồ vang cùng lúc | ĐẾM LẦN VANG CÙNG LÚC |
| TG017 | Gộp khung giờ ôn luyện | PHÚT VÀ KHUNG SAU GỘP |
| DL011 | Kiểm tra dãy số đối xứng | DÃY ĐỌC XUÔI GIỐNG NGƯỢC |
| DL012 | Sắp xếp chẵn trước lẻ sau | CHẴN TRƯỚC GIỮ THỨ TỰ |
| DL013 | Tìm số bị mất trong dãy | SỐ DUY NHẤT BỊ THIẾU |
| DL014 | Loại bỏ số trùng lặp | BỎ TRÙNG GIỮ LẦN ĐẦU |
| DL015 | Đoạn con dài nhất có tổng không quá S | ĐỘ DÀI ĐOẠN TỔNG S |
| DL016 | Vị trí cân bằng đầu tiên | CÂN HAI PHÍA ĐẦU TIÊN |
| DT011 | Phối bộ trang phục biểu diễn | SỐ CÁCH PHỐI BA MÓN |
| DT012 | Số hai chữ số chia hết cho A hoặc B | ĐẾM BỘI HAI CHỮ SỐ |
| DT013 | Đếm nghiệm nguyên dương phương trình | ĐẾM NGHIỆM NGUYÊN DƯƠNG |
| DT014 | Ghép cặp bạn cùng tầm chiều cao | ĐẾM CẶP LỆCH CHIỀU CAO |
| DT015 | Dãy đèn tín hiệu không sáng kề nhau | ĐẾM CÁCH BẬT KHÔNG KỀ |
| DT016 | Chọn hai số có hiệu không quá K | ĐẾM CẶP HIỆU TỐI ĐA |
| MP011 | So điểm rút thẻ hai đội | TỔNG ĐIỂM HAI ĐỘI |
| MP012 | Giải đấu kéo búa bao | BÊN THẮNG NHIỀU VÁN HƠN |
| MP013 | Hàng đợi mua vé hội chợ | SỐ NGƯỜI ĐƯỢC THỐI LIỀN |
| MP014 | Hành trình thang máy thư viện | TỔNG TẦNG VÀ THỜI GIAN |
| MP015 | Thử thách gấp đôi tờ giấy | LẦN GẤP ĐÔI ÍT NHẤT |
| MP016 | Cân bằng hai hộp kẹo | BƯỚC SAN HAI HỘP BẰNG |
| MP017 | Chiến thuật bốc sỏi Bachet | NGƯỜI THẮNG BỐC TỐI ƯU |
| LH011 | Phân loại tam giác gỗ | LOẠI HÌNH TỪ BA CẠNH |
| LH012 | Trải thảm phòng tin học | SỐ VUÔNG PHỦ CHỮ NHẬT |
| LH013 | Khung chữ nhật bao các cột cờ | DIỆN TÍCH BAO NHỎ NHẤT |
| LH014 | Bảng số chữ chi | GIÁ TRỊ Ô CÙNG HÀNG |
| LH015 | Đếm hình chữ nhật trên lưới ô vuông | ĐẾM CHỮ NHẬT TRONG LƯỚI |
| LH016 | Chu vi nhỏ nhất của khu vườn | CHU VI NGUYÊN NHỎ NHẤT |
| TU011 | Lắp máy điều hòa cho các phòng học | MÁY LÀM MÁT ÍT NHẤT |
| TU012 | Phiếu giảm giá mua bút | TIỀN GỐC VÀ SAU GIẢM |
| TU013 | Sắp xếp lịch biểu diễn văn nghệ | SỐ ĐOẠN KHÔNG TRÙNG LỊCH |
| TU014 | Nối dây ruy băng tiết kiệm | CHI PHÍ NỐI NHỎ NHẤT |
| TU015 | Tách số đạt tích lớn nhất | PHẦN DƯ TÍCH KHI TÁCH |
| TU016 | Sắp xếp ba kho gạo từ thiện | BAO LẤY ÍT ĐỂ TĂNG |
| TT012 | Điểm tổng kết ba môn | ĐIỂM HỆ SỐ NHÂN MƯỜI |
| TT013 | Xét danh hiệu học sinh xuất sắc | ĐỦ ĐIỀU KIỆN XUẤT SẮC |
| TT014 | Đặt may đồng phục theo bậc giá | TIỀN ĐỒNG PHỤC ÍT NHẤT |
| TT015 | Nhật ký kho sách thư viện | SÁCH CUỐI VÀ MỨC CAO |
| TT016 | Tính phí bãi giữ xe thông minh | CƯỚC GỬI XE CÓ TRẦN |
| TT017 | In tài liệu bằng hai máy tốc độ cao | GIÂY ÍT ĐỂ IN ĐỦ |
| SH018 | Cặp thẻ nguyên tố cùng nhau | CẶP CÓ ƯỚC CHUNG ĐƠN |
| SH019 | Chữ số khác không tận cùng của giai thừa | CHỮ KHÁC KHÔNG CUỐI GIAI |
| SH020 | Cặp số nguyên tố sinh đôi đầu tiên | CẶP SINH ĐÔI ĐẦU TIÊN |
| SH021 | Đếm số phong phú trên kệ sách | ĐẾM SỐ PHONG PHÚ |
| SH022 | Đếm mã số nguyên tố cùng nhau | ĐẾM SỐ CÙNG NGUYÊN TỐ |
| SH023 | Phân tích thừa số mã khóa lớn | SỐ LOẠI VÀ TỔNG MŨ |
| CS018 | Kiểm tra thẻ số Harshad | SỐ CHIA HẾT TỔNG CHỮ |
| CS019 | Mã hóa số thẻ sang nhị phân | BIỂU DIỄN NHỊ PHÂN CHUẨN |
| CS020 | Giải mã dãy tín hiệu nhị phân | GIÁ TRỊ THẬP PHÂN NHỊ |
| CS021 | Chữ số xuất hiện nhiều nhất | CHỮ NHIỀU NHẤT VÀ LẦN |
| CS022 | Đếm số siêu chẵn trong đoạn | ĐẾM TOÀN CHẴN CHIA BỐN |
| CS023 | Tổng chữ số dãy số chẵn | TỔNG CHỮ VIẾT SỐ CHẴN |
| DS019 | Tổng tích hai số liên tiếp | TỔNG K NHÂN LIỀN SAU |
| DS020 | Đếm và cộng dãy cấp số nhân | SỐ HẠNG VÀ TỔNG CẤP |
| DS021 | Số hạng thứ N của dãy truy hồi | GIÁ TRỊ HẠNG TRUY HỒI |
| DS022 | Vị trí ô số trên vòng xoắn vuông | VÒNG VUÔNG VÀ VỊ TRÍ |
| DS023 | Số thứ N bỏ số chính phương | HẠNG BỎ CÁC SỐ VUÔNG |
| DS024 | Phân số thứ N theo tổng đường chéo | TỬ VÀ MẪU PHÂN SỐ |
| CK017 | Phân công trực nhật ba lớp | LỚP TRỰC NHẬT NGÀY N |
| CK018 | Điểm thưởng robot nhảy vòng tròn | ĐIỂM NHẢY VÀO Ô CHẴN |
| CK019 | Số vòng chạy khi tái ngộ vạch đích | SỐ VÒNG KHI TÁI NGỘ |
| CK020 | Bóng đèn sáng trên vòng cầu Rồng | BÓNG ĐANG SÁNG SAU GIÂY |
| CK021 | Hai chữ số cuối của lũy thừa | DƯ LŨY THỪA CHIA TRĂM |
| CK022 | Chữ số tận cùng tổng lũy thừa | CHỮ CUỐI TỔNG CÁC MŨ |
| CK023 | Hệ thống tưới nước tự động | CHU KỲ TRỌN VÀ PHÚT |
| XK018 | Kiểm tra mật khẩu an toàn | MẬT KHẨU ĐỦ BỐN ĐIỀU |
| XK019 | Đổi chữ hoa và chữ thường | ĐẢO KIỂU CHỮ HOA THƯỜNG |
| XK020 | Mật mã gương Atbash | ĐỔI GƯƠNG RỒI ĐẢO XÂU |
| XK021 | Đoạn con toàn nguyên âm | ĐẾM ĐOẠN K NGUYÊN ÂM |
| XK022 | Kiểm tra dãy ngoặc cân bằng | NGOẶC LỒNG KHỚP ĐÚNG CẶP |
| XK023 | Đoạn con không lặp ký tự | ĐOẠN DÀI NHẤT KHÔNG LẶP |
| TG018 | Đổi giờ 24 sang định dạng 12 giờ | ĐỊNH DẠNG GIỜ MƯỜI HAI |
| TG019 | Thời gian xem video tua nhanh | GIÂY XEM Ở TỐC ĐỘ |
| TG020 | Đếm tháng có 31 ngày | ĐẾM THÁNG BA MƯƠI MỐT |
| TG021 | Thời gian làm bài trung bình | PHÚT VÀ GIÂY TRUNG BÌNH |
| TG022 | Đếm ngày thứ Sáu ngày 13 | ĐẾM NGÀY MƯỜI BA SÁU |
| TG023 | Đồng hồ chạy nhanh theo ngày | GIỜ PHÚT GIÂY CHẠY NHANH |
| DL017 | Đếm số đỉnh núi trong dãy | ĐẾM ĐỈNH LỚN HƠN KỀ |
| DL018 | Trộn hai dãy đã sắp xếp | TRỘN HAI DÃY KHÔNG GIẢM |
| DL019 | Chênh lệch tăng lớn nhất | CHÊNH TĂNG LỚN NHẤT |
| DL020 | Giá trị phân biệt và trung vị | PHÂN BIỆT VÀ TRUNG VỊ |
| DL021 | Kiểm tra dãy núi hợp lệ | DÃY TĂNG RỒI GIẢM CHẶT |
| DL022 | Đếm đoạn con có tổng bằng S | ĐẾM ĐOẠN TỔNG ĐÚNG S |
| DL023 | Dãy con tăng chặt dài nhất | ĐỘ DÀI DÃY TĂNG CHẶT |
| DT017 | Đếm tam giác cân theo chu vi | ĐẾM TAM GIÁC CÂN NGUYÊN |
| DT018 | Số ba chữ số cân bằng hàng trăm | ĐẾM SỐ CÂN HÀNG TRĂM |
| DT019 | Số đường đi của robot trên lưới | ĐẾM LỐI PHẢI VÀ XUỐNG |
| DT020 | Số cách bước lên cầu thang | ĐẾM CÁCH BƯỚC BA LOẠI |
| DT021 | Đếm cặp số có tích không quá N | ĐẾM CẶP TÍCH KHÔNG QUÁ |
| DT022 | Đếm số có số chữ số lẻ | ĐẾM SỐ ĐỘ DÀI LẺ |
| MP018 | Hành trình xúc xắc trên bảng số | Ô CUỐI VÀ LƯỢT ĐỨNG |
| MP019 | Bể cá bảy màu góc lớp | SỐ CÁ SAU NHIỀU TUẦN |
| MP020 | Công tắc đèn dọc hành lang | ĐÈN SÁNG VÀ MÃ LỚN |
| MP021 | Trọng tài bàn cờ caro nhỏ | KẾT QUẢ BÀN CHÍN Ô |
| MP022 | Gian hàng bán táo cuối mùa | NGÀY BÁN HẾT SẠCH |
| MP023 | Hai robot tiến về phía nhau | LƯỢT GẶP VÀ KHOẢNG CÁCH |
| LH017 | Đặt khung ảnh vào hộp quà | KIỂM TRA KHUNG LỌT HỘP |
| LH018 | Dán giấy màu và tính thể tích hộp gỗ | DIỆN TÍCH CÙNG THỂ TÍCH |
| LH019 | Hàng rào bao quanh vườn cây xanh | CHU VI VÙNG CÂY XANH |
| LH020 | Ngôi nhà gần trường và xa trường nhất | KHOẢNG GẦN NHẤT VÀ XA |
| LH021 | Cắt giấy thủ công thành hình vuông | ĐẾM VUÔNG CẮT TỪ GIẤY |
| LH022 | Khối lập phương sơn đỏ và cắt nhỏ | KHỐI MỘT MẶT VÀ LÕI |
| LH023 | Đường chéo xuyên qua sân gạch vuông | ĐẾM Ô CHÉO ĐI QUA |
| TU017 | Chọn vật phẩm trưng bày hội chợ | TỔNG GIÁ TRỊ CHỌN LỚN |
| TU018 | Rót sữa vào cốc không để tràn | RÓT HẾT MÀ KHÔNG TRÀN |
| TU019 | Hành trình xe điện qua các trạm sạc | LẦN SẠC PIN ÍT NHẤT |
| TU020 | Ghép đôi nhảy múa sân trường | TỔNG CHÊNH CAO NHỎ NHẤT |
| TU021 | Cắt thanh gỗ làm cọc hàng rào | ĐỘ DÀI CỌC LỚN NHẤT |
| TU022 | Đóng gói kẹo hộp ba và hộp năm | HỘP BA NĂM ÍT NHẤT |
| TT018 | Chia tiền liên hoan cuối học kỳ | TIỀN ĐỀU VÀ PHẦN TRƯỞNG |
| TT019 | Tính cước xe taxi theo trăm mét | CƯỚC TAXI THEO TRĂM MÉT |
| TT020 | Chọn gói cước Internet tiết kiệm cho trường | GÓI CƯỚC NÀO RẺ HƠN |
| TT021 | Ưu đãi mua ba tính tiền hai ở nhà sách | TIỀN SÁCH GHÉP NHÓM BA |
| TT022 | Đổi tem tích điểm nhận thêm sản phẩm | SỐ MÓN NHẬN TỐI ĐA |
| TT023 | Kế hoạch tiết kiệm mua máy tính học tập | TUẦN TRỌN VÀ NGÀY ĐỦ |
| SH024 | Lũy thừa đúng của hai | KIỂM TRA LŨY THỪA HAI |
| SH025 | Số nguyên tố lớn nhất không vượt quá N | SỐ NGUYÊN TỐ KHÔNG VƯỢT |
| SH026 | Cộng hai phân số tối giản | TỔNG HAI PHÂN SỐ |
| SH027 | Đếm số có đúng ba ước | ĐẾM SỐ ĐÚNG BA ƯỚC |
| SH028 | Lũy thừa lớn chia lấy dư | PHẦN DƯ A MŨ B |
| SH029 | Số lập phương trong đoạn | ĐẾM LẬP PHƯƠNG KÈM LỚN |
| CS024 | Cân bằng vị trí chẵn lẻ | TỔNG CHỮ VỊ LẺ CHẴN |
| CS025 | Hiệu của số và số đảo ngược | HIỆU TUYỆT ĐỐI SỐ ĐẢO |
| CS026 | Chuyển số sang hệ thập lục phân | ĐỔI SANG HỆ MƯỜI SÁU |
| CS027 | Đếm chữ số đầu và chữ số cuối | ĐẾM CHỮ ĐẦU VÀ CUỐI |
| CS028 | Số nhỏ nhất theo số chữ số và tổng | SỐ NHỎ NHẤT TỔNG CHỮ |
| CS029 | Đếm số có chữ số hàng chục D | ĐẾM SỐ HÀNG CHỤC D |
| DS025 | Tổng dãy bước nhảy theo chu kỳ ba | TỔNG DÃY CỘNG DƯ BA |
| DS026 | Dãy nhảy bước luân phiên | HẠNG N VÀ TỔNG LUÂN |
| DS027 | Kiểm tra số thuộc dãy Fibonacci | SỐ THUỘC DÃY FIBONACCI |
| DS028 | Tổng tiền tố nguyên tố | ĐẾM TIỀN TỐ NGUYÊN TỐ |
| DS029 | Tổng bậc thang số tam giác | PHẦN DƯ TỔNG BẬC THANG |
| DS030 | Xếp số lẻ tăng chẵn giảm | LẺ TĂNG RỒI CHẴN GIẢM |
| CK024 | Vòng quay tám ô quà thưởng | PHẦN QUÀ SAU XOAY |
| CK025 | Đếm lá cờ màu xanh trên dây | ĐẾM VỊ TRÍ CỜ XANH |
| CK026 | Hai chiếc đồng hồ cát | LẦN LẬT VÀ PHÚT CHỜ |
| CK027 | Chữ số tận cùng tổng Fibonacci | CHỮ CUỐI TỔNG FIBONACCI |
| CK028 | So sánh trạng thái chuỗi đèn nháy | SO ĐÈN HAI THỜI ĐIỂM |
| CK029 | Hai chữ số cuối tổng giai thừa | TỔNG GIAI THỪA CHIA TRĂM |
| CK030 | Hành trình chú bọ trên vòng điểm | BƯỚC NHẢY VÀ SỐ VÒNG |
| XK024 | Tạo tên viết tắt học sinh | DẠNG TÊN VIẾT TẮT |
| XK025 | Khoảng cách Hamming giữa hai xâu | KHOẢNG CÁCH HAI XÂU |
| XK026 | Sắp xếp thành xâu đối xứng | XẾP ĐƯỢC XÂU ĐỐI XỨNG |
| XK027 | Chèn dấu chấm trước phụ âm | CHẤM TRƯỚC MỖI PHỤ ÂM |
| XK028 | Số phép xóa tạo hai xâu đảo chữ | XÓA ÍT ĐỂ ĐẢO CHỮ |
| XK029 | Tìm số lớn nhất và đếm số chẵn trong mật thư | SỐ LỚN NHẤT KÈM CHẴN |
| TG024 | Thời gian học thực tế trong ca | GIỜ PHÚT HỌC THỰC |
| TG025 | Xác định quý và nửa tháng | NHÃN QUÝ VÀ NỬA THÁNG |
| TG026 | Đồng hồ điện tử tổng chữ số chia hết 9 | ĐẾM GIÂY TỔNG CHIA CHÍN |
| TG027 | Lịch học ngoại khóa buổi sáng | SỐ BUỔI VÀ GIỜ CUỐI |
| TG028 | Đếm số ngày Chủ Nhật trong đợt tập huấn | ĐẾM NGÀY CHỦ NHẬT |
| TG029 | Nhật ký trạm cảm biến môi trường | SỐ BẢN GHI VÀ DƯ |
| DL024 | Cặp phần tử liền kề cùng chẵn lẻ | ĐẾM CẶP KỀ CÙNG CHẴN |
| DL025 | Dãy tổng tiền tố tích lũy | DÃY TỔNG TIỀN TỐ |
| DL026 | Hai phần tử có tích lớn nhất | HAI SỐ TÍCH LỚN NHẤT |
| DL027 | Đếm phần tử vượt trội bên phải | ĐẾM PHẦN TỬ VƯỢT PHẢI |
| DL028 | Số nguyên dương nhỏ nhất bị thiếu | SỐ DƯƠNG NHỎ NHẤT THIẾU |
| DL029 | Giao của hai tập mã số học sinh | ĐẾM GIAO KÈM TỔNG |
| DT023 | Đếm cặp số có tổng là số nguyên tố | ĐẾM CẶP TỔNG NGUYÊN TỐ |
| DT024 | Số chẵn có tổng chữ số chia hết cho K | ĐẾM SỐ CHẴN TỔNG CHIA |
| DT025 | Chọn nhóm ba học sinh đủ cả nam và nữ | ĐẾM NHÓM BA HỖN HỢP |
| DT026 | Chia bi vào ba hộp có định mức | ĐẾM CÁCH CHIA BA HỘP |
| DT027 | Đếm bộ ba tăng dần có tổng cho trước | ĐẾM BỘ BA TỔNG S |
| DT028 | Đếm cặp số có tổng chẵn | ĐẾM CẶP TỔNG CHẴN |
| DT029 | Tô màu dãy gạch bằng ba màu | DƯ CÁCH TÔ BA MÀU |
| MP024 | Cây tre lớn nhanh trong vườn trường | CHIỀU CAO NGÀY CHẴN LẺ |
| MP025 | Chuỗi ghi điểm ném bóng rổ | TỔNG ĐIỂM VÀ CHUỖI DÀI |
| MP026 | Trò chơi chọn thẻ ở hai đầu | TỔNG HAI NGƯỜI RÚT THẺ |
| MP027 | Robot gom rác trên đường phố | ĐẾM CHUYẾN ĐỔ RÁC |
| MP028 | Sự phát triển của đàn ong mật | TUẦN ÍT NHẤT ĐẠT M |
| MP029 | Chiến thuật trò chơi hai đống sỏi | KẾT QUẢ HAI ĐỐNG SỎI |
| LH024 | Diện tích lối đi quanh vườn hoa | DIỆN TÍCH LỐI BAO QUANH |
| LH025 | Tìm tọa độ góc vườn còn thiếu | TỌA ĐỘ ĐỈNH THỨ TƯ |
| LH026 | Vùng đất cao nhất trên bản đồ lưới | TỔNG VUÔNG HAI LỚN NHẤT |
| LH027 | Tổng hai đường chéo bảng số vuông | TỔNG HAI ĐƯỜNG CHÉO |
| LH028 | Bóng đèn sáng đúng một lần trên bảng lớn | ĐẾM Ô ĐÚNG MỘT VÙNG |
| LH029 | Lắp cột đèn đều quanh sân vận động | SỐ CỘT ĐÈN ÍT NHẤT |
| TU023 | Chia bánh tạo chênh lệch lớn nhất | HIỆU HAI PHẦN LỚN NHẤT |
| TU024 | Dùng ít đồng xu nhất mua quà | XU ÍT NHẤT KÈM THỪA |
| TU025 | Phân chia tệp cho hai máy in | THỜI GIAN MÁY IN MUỘN |
| TU026 | Trồng thêm hoa trên luống dài | KHÓM HOA THÊM TỐI ĐA |
| TU027 | Thử thách nhảy đến ô đích | NHẢY TỚI ĐƯỢC Ô CUỐI |
| TU028 | Chênh lệch số phòng thi hợp lệ | CHÊNH SỐ PHÒNG THI |
| TU029 | Sức chứa nhỏ nhất của xe chở sách | SỨC CHỨA XE NHỎ NHẤT |
| TT024 | Pha nước chanh cho ngày hội | TỔNG CỐC PHA TỐI ĐA |
| TT025 | Mua vé công viên nước theo đoàn | VÉ MIỄN VÀ TỔNG TIỀN |
| TT026 | Kế hoạch đọc hết cuốn truyện dày | NGÀY ÍT NHẤT ĐỌC HẾT |
| TT027 | Trao huy hiệu sao câu lạc bộ | SỐ HUY HIỆU VÀ SAO |
| TT028 | Thuê máy chiếu hội trường tiết kiệm | CHI PHÍ THUÊ RẺ NHẤT |
| TT029 | Tích lũy xu trong chuỗi bài luyện tập | TỔNG XU CHUỖI LIÊN TIẾP |
| SH030 | Kiểm tra số nửa nguyên tố | TÍCH ĐÚNG HAI NGUYÊN TỐ |
| SH031 | Tìm ba số từ tổng từng cặp | BA SỐ TỪ TỔNG CẶP |
| SH032 | Tổng số nguyên tố tận cùng 3 hoặc 7 | TỔNG NGUYÊN TỐ HAI ĐUÔI |
| SH033 | Đếm và tính tổng ước chung | ĐẾM ƯỚC CHUNG KÈM TỔNG |
| SH034 | Nhân nhỏ nhất thành số chính phương | NHÂN NHỎ NHẤT RA VUÔNG |
| SH035 | Tổng bội chia hết A không chia hết B | TỔNG BỘI A TRỪ B |
| CS030 | Tăng chữ số lẻ giữ nguyên chữ số chẵn | TĂNG CHỮ LẺ GIỮ CHẴN |
| CS031 | Cân bằng số lượng chữ số chẵn lẻ | CHỮ CHẴN BẰNG CHỮ LẺ |
| CS032 | Số bước nhân chữ số về một chữ số | BƯỚC NHÂN VỀ MỘT CHỮ |
| CS033 | Chuyển đổi số sang hệ cơ số K | ĐỔI SANG HỆ CƠ K |
| CS034 | Xóa K chữ số tạo số lớn nhất | SỐ LỚN NHẤT XÓA K |
| CS035 | Đếm số có một và nhiều chữ số không cuối | HAI LOẠI SỐ KHÔNG CUỐI |
| DS031 | Tổng dãy số hình ngũ giác | TỔNG SỐ HẠNG NGŨ GIÁC |
| DS032 | Phần dư hai số hạng dãy Lucas | HAI DƯ DÃY LUCAS |
| DS033 | Số hạng thứ N của dãy tự sinh | HẠNG N CỘNG TỔNG CHỮ |
| DS034 | Biểu diễn tổng các số liên tiếp | LÀ TỔNG SỐ LIÊN TIẾP |
| DS035 | Dãy số gấp đôi rồi cộng một | DƯ DÃY GẤP ĐÔI CỘNG |
| DS036 | Tổng số quá bán và số cấp dưới | TỔNG QUÁ BÁN CẤP DƯỚI |
| CK031 | Tra cứu con giáp theo năm | CON GIÁP THEO NĂM DƯƠNG |
| CK032 | Tổng dung lượng phát sóng chu kỳ ba giây | TỔNG BYTE CHU KỲ BA |
| CK033 | Chu kỳ số dư lũy thừa của hai | CHU KỲ NGẮN KÈM TỔNG |
| CK034 | Số lượt quay cabin vòng đu quay | LƯỢT DỊCH VÒNG ÍT NHẤT |
| CK035 | Kiểm tra xâu lặp chu kỳ | XÂU LẶP ÍT NHẤT HAI |
| CK036 | Đếm số lần hiện số trên hộp hai chữ số | ĐẾM BƯỚC BẰNG ĐÚNG X |
| CK037 | Hai bóng đèn nhấp nháy tuần hoàn | GIÂY CÙNG SÁNG VÀ ĐƠN |
| XK030 | Kiểm tra câu đủ hai mươi sáu chữ cái | XÂU ĐỦ BẢNG CHỮ CÁI |
| XK031 | Đổi tên tệp sang kiểu lạc đà | XÂU HOA CHỮ MỞ ĐẦU |
| XK032 | Mật thư đảo ngược từng từ | ĐẢO NGƯỢC TỪNG TỪ RIÊNG |
| XK033 | Độ dài tiền tố chung dài nhất | ĐỘ DÀI TIỀN TỐ CHUNG |
| XK034 | Chữ cái chung và chữ cái riêng | LOẠI CHỮ CHUNG VÀ RIÊNG |
| XK035 | Xóa liên tiếp cặp ký tự kề nhau | XÂU SAU XÓA CẶP KỀ |
| XK036 | Đoạn con dài nhất tối đa K loại ký tự | ĐOẠN DÀI NHẤT K LOẠI |
| TG030 | Thời gian hành trình đội tàu qua đêm | TỔNG PHÚT CHUYẾN ĐI |
| TG031 | Tổng giờ phút tự học trong tuần | TỔNG GIỜ PHÚT CẢ TUẦN |
| TG032 | Xác định ngày hôm qua trên tờ lịch | NGÀY LIỀN TRƯỚC ĐẦY ĐỦ |
| TG033 | Số phòng họp ít nhất trong ngày hội | SỐ PHÒNG HỌP ÍT NHẤT |
| TG034 | Tổng số ngày trong nhiều năm liên tiếp | TỔNG NGÀY TRỌN CÁC NĂM |
| TG035 | Lịch rung cố định của đồng hồ nhắc giờ | LẦN RUNG KÈM GIỜ CUỐI |
| DL030 | Phần tử chia hết cho số thứ tự đứng | ĐẾM SỐ CHIA HẾT VỊ |
| DL031 | Kiểm tra bộ thẻ hoán vị từ 1 đến N | DÃY LÀ HOÁN VỊ ĐỦ |
| DL032 | Dồn các ô trống về cuối hàng | DỒN SỐ KHÔNG VỀ CUỐI |
| DL033 | Tìm mã áo được bình chọn quá bán | SỐ XUẤT HIỆN QUÁ BÁN |
| DL034 | Đoạn cây chênh lệch chiều cao tối đa một | ĐỘ DÀI CHÊNH KHÔNG VƯỢT |
| DL035 | Truy vấn tổng sản lượng các đoạn gian hàng | TỔNG TRUY VẤN VÀ LỚN |
| DT030 | Đếm vé xe buýt bốn chữ số may mắn | ĐẾM SỐ HAI NỬA BẰNG |
| DT031 | Đếm bộ ba số liên tiếp tạo cấp số cộng | ĐẾM BỘ BA CẤP LIỀN |
| DT032 | Số cách đổi tiền bằng xu 1, 2 và 5 nghìn | ĐẾM CÁCH ĐỔI BA XU |
| DT033 | Tính hệ số tổ hợp trên tam giác Pascal | GIÁ TRỊ TỔ HỢP CHỌN |
| DT034 | Ghép cặp hai hộp thẻ có tổng chia hết cho K | CẶP HAI ĐOẠN CHIA K |
| DT035 | Đếm xâu ba chữ cái có số chữ A chẵn | DƯ XÂU CHỮ A CHẴN |
| MP030 | Robot hút bụi dọc hành lang | SỐ HẠT BỤI ĐÃ HÚT |
| MP031 | Trò chơi đổ nước giữa ba bình | NƯỚC CUỐI BA BÌNH |
| MP032 | Thẻ bài đấu sức liên tiếp | THẺ THẮNG ĐỦ K VÒNG |
| MP033 | Nhường chỗ xếp hàng ở căn-tin | HÀNG XẾP SAU T GIÂY |
| MP034 | Truyền bóng trên vòng tròn | SỐ HIỆU GIỮ VÀ NHẬN |
| MP035 | Đếm số lần mở van an toàn hồ chứa | TỔNG LẦN XẢ VAN |
| MP036 | Đóng gói kẹo theo bậc tăng dần | TÚI ĐẦY VÀ KẸO DƯ |
| LH030 | Kiểm tra điểm trong khung hình chữ nhật | ĐIỂM NẰM TRONG CHỮ NHẬT |
| LH031 | Tổng lớn nhất theo hàng và cột | TỔNG LỚN NHẤT HÀNG CỘT |
| LH032 | Đếm điểm yên ngựa trên bảng số | ĐẾM Ô YÊN NGỰA |
| LH033 | Nước nhảy của quân mã trên bàn cờ | SỐ Ô MÃ CỘNG HÀNG |
| LH034 | Đặt thanh gỗ thẳng trên mặt sân lưới | ĐẾM CÁCH ĐẶT THANH |
| LH035 | Tổng hai đường chéo bảng xoắn ốc | DƯ TỔNG CHÉO XOẮN TÂM |
| TU030 | Chia bánh hợp ý cho các bạn nhỏ | BẠN THỎA MÃN NHIỀU NHẤT |
| TU031 | San bằng mức điểm cao nhất | LỚN NHẤT VÀ TỔNG TĂNG |
| TU032 | Xếp lồng hộp vuông ít chồng nhất | CHỒNG HỘP LỒNG ÍT NHẤT |
| TU033 | Ghép cặp đồng đội cân bằng nhất | TỔNG CẶP MẠNH NHỎ NHẤT |
| TU034 | Tốc độ ăn kẹo chậm nhất vừa kịp giờ | TỐC ĐỘ ĂN NHỎ NHẤT |
| TU035 | Đưa hai số về cùng một bội số | BƯỚC ÍT TỚI BỘI K |
| TT030 | Mua sách giáo khoa trọn bộ giảm giá | TIỀN MUA SÁCH ÍT NHẤT |
| TT031 | Xếp giải Hội thi Tin học trẻ | TÊN GIẢI THEO ĐIỂM |
| TT032 | Chi quỹ lớp mua quà và vở thưởng | QUÀ CHÍNH VỞ VÀ DƯ |
| TT033 | Tổng doanh thu bãi gửi xe đạp | TIỀN THU SAU HOÀN LẠI |
| TT034 | Tiết kiệm có thưởng định kỳ mua xe đạp | NGÀY TIẾT KIỆM ĐẠT MỨC |
| TT035 | Dây chuyền đóng hộp sữa có bảo trì | PHÚT ÍT NHẤT VÀ HỘP |
| SH036 | Kiểm tra số thuận nghịch nguyên tố | NGUYÊN TỐ THUẬN NGHỊCH |
| SH037 | Bội chung nhỏ nhất và tổng thương ba số | BỘI CHUNG VÀ TỔNG THƯƠNG |
| SH038 | Đếm số không chia hết cho bình phương | ĐẾM SỐ KHÔNG ƯỚC VUÔNG |
| SH039 | Đếm cặp số nguyên tố tổng bằng N | ĐẾM CẶP NGUYÊN TỐ CỘNG |
| SH040 | Ước lớn nhất và số mũ thừa số nhỏ nhất | ƯỚC LỚN VÀ SỐ MŨ |
| SH041 | Bội chung nhỏ nhất không nhỏ hơn A | BỘI BA KHÔNG DƯỚI MỐC |
| SH042 | Đếm cặp tích bằng N nguyên tố cùng nhau | ĐẾM CẶP TÍCH CÙNG NHAU |
| CS036 | Kiểm tra số hạnh phúc | TỚI MỘT BẰNG BÌNH PHƯƠNG |
| CS037 | Đổi chỗ chữ số đầu và cuối | HOÁN ĐẦU CUỐI VÀ TỔNG |
| CS038 | Đếm số có các chữ số đôi một khác nhau | ĐẾM SỐ CHỮ KHÁC NHAU |
| CS039 | Chuyển đổi số sang chữ số La Mã | ĐỔI SANG CHỮ LA MÃ |
| CS040 | Giải mã số La Mã sang hệ thập phân | ĐỔI LA MÃ RA THẬP |
| CS041 | Đếm tổng số chữ số một từ một đến N | ĐẾM CHỮ MỘT ĐẾN N |
| DS037 | Tổng dãy tích vị trí và số lẻ | TỔNG TÍCH VỊ TRÍ LẺ |
| DS038 | Số hạng và tổng dãy Pell chia dư | DƯ HẠNG NHÂN CỘNG TỔNG |
| DS039 | Dãy cộng tổng chữ số hai số trước | HẠNG TỔNG CHỮ HAI TRƯỚC |
| DS040 | Số nguyên tố theo vị trí và tổng đoạn | NGUYÊN TỐ ĐẦU CUỐI TỔNG |
| DS041 | Tổng nhóm lũy thừa của hai chứa N | TỔNG NHÓM LŨY THỪA HAI |
| DS042 | Tổng N phần tử đầu dãy bậc thang | TỔNG ĐẦU DÃY BẬC THANG |
| CK038 | Nốt nhạc ở nhịp thứ N | NỐT NHẠC NHỊP THỨ N |
| CK039 | Đếm phút có xe buýt xuất bến | ĐẾM PHÚT CÓ XE XUẤT |
| CK040 | Mã khóa ba bánh xoay | CHỮ BA BÁNH VÀ TỔNG |
| CK041 | Tổng N chữ số tận cùng nhân lặp | TỔNG CHỮ NHÂN THEO VÒNG |
| CK042 | Đếm bit một trong đoạn tín hiệu tuần hoàn | ĐẾM BIT MỘT TUẦN HOÀN |
| CK043 | Điểm thưởng robot trên vòng tròn trạm | ĐIỂM THƯỞNG VÀ TRẠM DỪNG |
| XK037 | Kiểm tra vòng chữ xoay tròn | KIỂM TRA XOAY VÒNG XÂU |
| XK038 | Điểm vị trí bảng chữ cái mật mã | TỔNG ĐIỂM VÀ CHỮ LỚN |
| XK039 | Mã hóa bàn phím điện thoại cổ điển | ĐỔI CHỮ HOA RA PHÍM |
| XK040 | Đếm xâu con đầu cuối giống nhau | ĐẾM XÂU ĐẦU CUỐI GIỐNG |
| XK041 | Hai mật thư đẳng cấu một đối một | KIỂM TRA XÂU ĐẲNG CẤU |
| XK042 | Đoạn ký tự giống nhau dài nhất | ĐOẠN GIỐNG NHAU DÀI NHẤT |
| TG036 | Kiểm tra hai khung giờ trùng lịch | KIỂM TRA HAI KHUNG TRÙNG |
| TG037 | Số buổi tập bóng đá ngày chẵn | ĐẾM NGÀY CHẴN GIỮA HAI |
| TG038 | Tờ lịch ngày mai và nhãn chuyển kỳ | NGÀY KẾ VÀ MỐC KỲ |
| TG039 | Lập lịch làm tối đa bài tập buổi tối | NHIỀU BÀI NHẤT PHÚT DƯ |
| TG040 | Số lần hai kim đồng hồ trùng khít | ĐẾM LẦN HAI KIM TRÙNG |
| TG041 | Khoảng cách ngày qua nhiều thiên niên kỷ | SỐ NGÀY GIỮA HAI MỐC |
| DL036 | Tổng chênh lệch các bậc cầu thang | TỔNG CHÊNH TUYỆT ĐỐI KỀ |
| DL037 | Kiểm tra dãy cột mốc cách đều nhau | KIỂM TRA CẤP SỐ CỘNG |
| DL038 | Phân nhóm điểm thưởng theo mức chuẩn | ĐẾM VÀ TỔNG THEO NGƯỠNG |
| DL039 | Đoạn số chẵn liên tiếp tổng lớn nhất | TỔNG ĐOẠN CHẴN LỚN NHẤT |
| DL040 | Đếm cặp số đứng sai thứ tự | SỐ CẶP NGHỊCH THẾ |
| DL041 | Đoạn liên tiếp ngắn nhất đủ mục tiêu | ĐOẠN NGẮN ĐẠT TỔNG MỤC |
| DT036 | Chọn cặp thẻ chia hết cho nhau | ĐẾM CẶP CHIA HẾT NHAU |
| DT037 | Số ba chữ số có tích chữ số lẻ | ĐẾM SỐ TÍCH CHỮ LẺ |
| DT038 | Đường đi chú kiến tránh ô gạch hỏng | ĐẾM ĐƯỜNG TRÁNH Ô HỎNG |
| DT039 | Số cách tách kẹo thành các phần | ĐẾM CÁCH TÁCH THÀNH TỔNG |
| DT040 | Đếm bộ ba vị trí tăng dần chặt | ĐẾM BỘ BA TĂNG CHẶT |
| DT041 | Đếm tam giác nguyên theo chu vi | ĐẾM TAM GIÁC THEO CHU |
| DT042 | Chọn ba số phân biệt lập cấp số cộng | ĐẾM CẤP SỐ TRONG ĐOẠN |
| MP037 | Trò chơi bắn bóng giảm nửa điểm | TỔNG ĐIỂM KHI GIẢM NỬA |
| MP038 | Kiểm tra hành trình robot giao hàng | VỊ TRÍ LUÔN KHÔNG ÂM |
| MP039 | Đếm bội số để đủ mười chữ số | BỘI ĐỦ MƯỜI CHỮ SỐ |
| MP040 | Tổng thời gian chờ máy in | TỔNG THỜI GIAN CHỜ IN |
| MP041 | Bước nhảy tăng dần chạm đích | ÍT BƯỚC ĐÁP ĐÚNG ĐÍCH |
| MP042 | Hộp bi rút theo chu kỳ ba bước | CHU KỲ ĐẦY BI DƯ |
| LH036 | Tổng các ô trên viền bảng số | TỔNG GIÁ TRỊ VIỀN BẢNG |
| LH037 | Vạch sơn và diện tích sân bóng mini | TỔNG VẠCH SƠN VÀ DIỆN |
| LH038 | Đếm số đảo cô lập trên bản đồ lưới | ĐẾM Ô ĐẤT CÔ LẬP |
| LH039 | Xoay bảng vuông chín mươi độ | TỔNG HÀNG CỘT SAU XOAY |
| LH040 | Chu vi hình ghép từ các ô vuông | CHU VI DÃY HÌNH VUÔNG |
| LH041 | Đếm ô tô màu theo đường chéo | ĐẾM Ô TỔNG HÀNG CỘT |
| LH042 | Cắt khối gỗ thành các hình lập phương | CẠNH LỚN VÀ SỐ KHỐI |
| TU036 | Nhân đôi bài cao và bỏ bài thấp nhất | TỔNG LỚN NHẤT NHÂN BỎ |
| TU037 | Chọn ít quả táo nhất đạt đủ khối lượng | ÍT QUẢ NHẤT ĐỦ NẶNG |
| TU038 | Ít bước nhảy nhất tới ô cuối cùng | ÍT BƯỚC TỚI Ô CUỐI |
| TU039 | Chia giá sách cho hai bạn cân bằng nhất | CHIA DÃY CÂN BẰNG NHẤT |
| TU040 | Tối ưu lợi nhuận làm hai loại bánh | LÃI LỚN NHẤT HAI LOẠI |
| TU041 | Xếp hàng giữ khoảng cách xa nhất | KHOẢNG GẦN NHAU XA NHẤT |
| TT036 | Tính phí gửi bưu kiện kèm bảo hiểm | TỔNG CƯỚC KÈM PHÍ BẢO |
| TT037 | Nướng bánh quy tặng thầy cô | SỐ LƯỢT VÀ PHÚT NƯỚNG |
| TT038 | So sánh hai cách mua vở khuyến mãi | SO HAI CÁCH MUA VỞ |
| TT039 | Quỹ quyên góp và phần tài trợ thêm | TỔNG GÓP KÈM PHẦN THÊM |
| TT040 | Ba máy dệt vải hoàn thành đơn hàng | ÍT GIÂY NHẤT BA MÁY |
| TT041 | Kế hoạch trồng cây xanh nhân đôi hằng năm | TỔNG CÂY VÀ NĂM TRẦN |
| SH043 | Đếm ước chung lẻ của hai số | ĐẾM ƯỚC CHUNG LẺ |
| SH044 | Bội chung nhỏ nhất có đúng K chữ số | BỘI CHUNG ĐÚNG K CHỮ |
| SH045 | Hai ước nhân nhau bằng N gần nhau nhất | CẶP TÍCH LỆCH NHỎ NHẤT |
| CS042 | Kiểm tra số toàn chữ số nguyên tố | TOÀN CHỮ SỐ NGUYÊN TỐ |
| CS043 | Hiệu chữ số lớn nhất và nhỏ nhất của tích | HIỆU CHỮ LỚN NHỎ TÍCH |
| CS044 | Đếm chữ số 0 từ 1 đến N | ĐẾM CHỮ KHÔNG ĐẾN N |
| CS045 | Tổng chữ số từ 1 đến N và độ dài của N | TỔNG CHỮ VÀ ĐỘ DÀI |
| DS043 | Số hạng và tổng dãy nhân hai trừ một | HẠNG NHÂN TRỪ VÀ TỔNG |
| DS044 | Tổng bình phương N số lẻ đầu tiên | TỔNG BÌNH PHƯƠNG SỐ LẺ |
| DS045 | Tổng N số đầu tiên không chia hết cho K | TỔNG N SỐ KHÔNG BỘI |
| CK044 | Tín hiệu đèn hải đăng theo chu kỳ | TRẠNG THÁI ĐÈN THEO GIÂY |
| CK045 | Điểm thưởng hai bánh răng quay đồng thời | TỔNG ĐIỂM HAI BÁNH RĂNG |
| XK043 | Đếm số từ bắt đầu bằng nguyên âm | ĐẾM TỪ ĐẦU NGUYÊN ÂM |
| XK044 | Mã hóa dịch vòng theo vị trí ký tự | DỊCH VÒNG THEO CHỈ SỐ |
| XK045 | Độ dài lớn nhất từ chữ cái chung hai xâu | ĐỘ DÀI CHỮ CÁI CHUNG |
| TG042 | Kiểm tra mốc thời gian đồng hồ 24 giờ | KIỂM TRA MỐC GIỜ HỢP |
| TG043 | Tổng thời gian hoàn thành ba chặng bơi | TỔNG BA CHẶNG PHÚT GIÂY |
| TG044 | Đếm năm chẵn không phải năm nhuận | ĐẾM NĂM CHẴN KHÔNG NHUẬN |
| TG045 | Ngày và giờ chuông trường reo lần thứ N | NGÀY GIỜ CHUÔNG LẦN N |
| DL042 | Đếm số lẻ nằm trong khoảng mở (L, R) | ĐẾM LẺ TRONG KHOẢNG MỞ |
| DL043 | Kẹp giá trị dãy số trong đoạn cho trước | TỔNG SAU KẸP VÀ ĐỔI |
| DL044 | Đếm đoạn con có tổng chia hết cho K | ĐẾM ĐOẠN TỔNG CHIA K |
| DL045 | Tổng lớn nhất của hai phần tử cách xa nhau | TỔNG CẶP XA VÀ LỚN |
| DT043 | Đếm cặp số tổng lẻ và tích chia hết cho 6 | CẶP TỔNG LẺ TÍCH SÁU |
| DT044 | Đếm cặp số có cùng số dư khi chia cho K | ĐẾM CẶP CÙNG PHẦN DƯ |
| DT045 | Đếm bộ ba số nguyên dương có tích chẵn | ĐẾM BỘ BA TÍCH CHẴN |
| MP043 | Phân định thắng thua trò chơi ba vòng | THẮNG THUA THEO TỔNG VÒNG |
| MP044 | Ngày đầu tiên bình nước đầy tràn | NGÀY ĐẦU BỂ ĐẦY NƯỚC |
| MP045 | Số bước nhảy quân cờ chẵn lẻ | ÍT BƯỚC XEN CHẴN LẺ |
| LH043 | Diện tích phần tranh và viền khung gỗ | DIỆN TÍCH TRANH VÀ VIỀN |
| LH044 | Đếm điểm lưới trong góc phần tư hình tròn | ĐẾM ĐIỂM TRONG GÓC TRÒN |
| LH045 | Tổng số ô xanh trên các khung viền đồng tâm | ĐẾM Ô XANH KHUNG LẺ |
| TU042 | Cân bằng số bi trong ba chiếc hộp | CÂN BẰNG BA HỘP THÊM |
| TU043 | Chiều cao của kệ lớn hơn khi phân loại hộp | CHIỀU CAO KỆ CAO HƠN |
| TU044 | Cắt ba thanh gỗ thành các đoạn bằng nhau dài nhất | ĐOẠN BẰNG NHAU DÀI NHẤT |
| TU045 | Xây tháp tứ diện cao nhất và đếm gạch dư | TẦNG THÁP ĐẦY VÀ DƯ |
| TT042 | Tính tiền mua trái cây ở chợ Cồn | TIỀN TRÁI THEO MỐC GIẢM |
| TT043 | Rót nước từ bồn lớn vào hai loại bình | SỐ BÌNH ĐẦY VÀ THỪA |
| TT044 | Thời gian tối thiểu hoàn thành đơn bánh | GIỜ ÍT NHẤT ĐỦ BÁNH |
| TT045 | Tính điện năng và chi phí điện nhiều năm | TỔNG ĐIỆN VÀ TIỀN PHÍ |
| SH046 | Số chính phương có tổng chữ số chia hết cho 3 | CHÍNH PHƯƠNG TỔNG CHIA BA |
| SH047 | Hai ước kẹp sát mốc K | ƯỚC DƯỚI VÀ TRÊN K |
| SH048 | Tổng chữ số của ước chung lớn nhất | TỔNG CHỮ ƯỚC CHUNG LỚN |
| SH049 | Phân tích thừa số nguyên tố và số mũ | PHÂN TÍCH THỪA SỐ TỐ |
| SH050 | Số nguyên tố kế tiếp có tổng chữ số chẵn | NGUYÊN TỐ SAU TỔNG CHẴN |
| SH051 | Đếm bội của A hoặc B nhưng không chia hết cho C | ĐẾM BỘI TRỪ BỘI C |
| SH052 | Tổng tối giản của ba phân số | TỔNG BA PHÂN SỐ GỌN |
| SH053 | Đếm số ước chia hết cho K | ĐẾM ƯỚC LÀ BỘI K |
| CS046 | Mã hóa chẵn lẻ từng chữ số | MÃ CHẴN LẺ TỪNG CHỮ |
| CS047 | Số có tổng cặp chữ số đối xứng bằng nhau | CẶP ĐỐI XỨNG CÙNG TỔNG |
| CS048 | Hiệu số lớn nhất và nhỏ nhất từ các chữ số | HIỆU XẾP CHỮ GIẢM TĂNG |
| CS049 | Chữ số xuất hiện ít lần nhất | CHỮ THƯA NHẤT KÈM LẦN |
| CS050 | Đếm số chia hết cho 9 có tận cùng bằng D | ĐẾM BỘI CHÍN TẬN D |
| CS051 | Thống kê chữ số của số nguyên lớn | TẦN SUẤT CHỮ SỐ TĂNG |
| CS052 | Số đối xứng lớn nhất không vượt quá N | SỐ XUÔI NGƯỢC LỚN NHẤT |
| XK046 | Viết hoa chữ cái đầu và cuối mỗi từ | HOA CHỮ ĐẦU VÀ CUỐI |
| XK047 | Đếm chữ hoa, chữ thường và chữ số | ĐẾM BA LOẠI KÝ TỰ |
| XK048 | Kiểm tra chuỗi trò chơi nối chữ | CHỮ CUỐI TRÙNG CHỮ ĐẦU |
| XK049 | Đảo ngược đoạn chữ trong dấu ngoặc | ĐẢO KÝ TỰ BỎ NGOẶC |
| XK050 | Đếm số lần chuyển giữa nguyên âm và phụ âm | ĐẾM NHỊP ĐỔI NGUYÊN PHỤ |
| XK051 | Tìm mọi vị trí xuất hiện của xâu mẫu | ĐẾM VỊ TRÍ MẪU CHỒNG |
| XK052 | Xâu xoay vòng nhỏ nhất theo thứ tự từ điển | XÂU XOAY TỪ ĐIỂN NHỎ |
| DL046 | Đếm số điểm đỉnh và điểm thung lũng | ĐẾM ĐỈNH CAO VÀ ĐÁY |
| DL047 | Kiểm tra dãy xen kẽ chẵn lẻ | LIÊN TIẾP KHÁC TÍNH CHẴN |
| DL048 | Đoạn liên tiếp dài nhất gồm các số bằng nhau | DÀI NHẤT ĐOẠN TOÀN BẰNG |
| DL049 | Cặp phần tử bằng nhau gần nhau nhất | CHỈ SỐ TRÙNG GẦN NHẤT |
| DL050 | Tổng lớn nhất đoạn không chứa bội của K | TỔNG LỚN TRÁNH BỘI K |
| DL051 | Đếm cặp phần tử có tổng không vượt quá S | ĐẾM CẶP TỔNG TỚI S |
| DL052 | Giá trị lớn nhất tiền tố và hậu tố theo truy vấn | LỚN NHẤT HAI PHÍA MỐC |
| DS046 | Tổng các bội dương của 5 không vượt quá N | TỔNG BỘI NĂM TỚI N |
| DS047 | Số hạng thứ N và tổng dãy tăng 3 đơn vị | HẠNG TỔNG DÃY CỘNG BA |
| DS048 | Tổng các số hạng chẵn trong dãy Fibonacci | DƯ TỔNG CHẴN CỘNG TRƯỚC |
| DS049 | Kiểm tra tổng hai số chính phương dương | HAI BÌNH PHƯƠNG RA N |
| DS050 | Tổng các số lẻ trong đoạn cho trước | TỔNG MỌI SỐ LẺ ĐOẠN |
| DS051 | Số hạng thứ N không chia hết cho 3 và 5 | SỐ HẠNG TRÁNH BA NĂM |
| DS052 | Tìm hàng và vị trí trong tháp số độ dài lẻ | VỊ TRÍ TRONG THÁP LẺ |
| CK046 | Màu sắc lá cờ lễ hội thứ N | MÀU THEO CHU KỲ BỐN |
| CK047 | Vị trí chú ếch sau K bước nhảy tiến lùi | VỊ TRÍ NHẢY TIẾN LÙI |
| CK048 | Chữ số tận cùng của hai lũy thừa và tổng | CHỮ CUỐI HAI LŨY TỔNG |
| CK049 | Tổng N phần tử đầu của dãy chu kỳ cho trước | TỔNG N MỤC LẶP LẠI |
| CK050 | Đếm số lần xuất hiện giá trị X trong dãy tuần hoàn | ĐẾM X TRONG CHU KỲ |
| CK051 | Tổng các phần tử ở vị trí chia hết cho 3 | TỔNG MỤC VỊ TRÍ BA |
| CK052 | Theo dõi trạng thái hai bóng đèn nhấp nháy | SỐ GIÂY SÁNG VÀ TẮT |
| TG046 | Quy đổi giây ra tuần, ngày, giờ, phút, giây | ĐỔI GIÂY THÀNH NĂM PHẦN |
| TG047 | Xác định buổi trong ngày theo giờ | PHÂN LOẠI BUỔI MỘT NGÀY |
| TG048 | Đếm mốc thời gian có hai chữ số phút giống nhau | ĐẾM PHÚT CÓ CẶP GIỐNG |
| TG049 | Ngày Chủ Nhật đầu tiên và cuối cùng trong tháng | HAI MỐC CHỦ NHẬT THÁNG |
| TG050 | Đếm năm tròn thế kỷ không phải năm nhuận | ĐẾM NĂM CHIA TRĂM THƯỜNG |
| TG051 | Cộng K giây rất lớn vào đồng hồ 24 giờ | NGÀY TRÔI CÙNG GIỜ MỚI |
| TG052 | Đếm thời điểm giờ bằng phút qua nhiều ngày | ĐẾM MỐC TRÙNG GIỜ PHÚT |
| DT046 | Chọn hai học sinh thuộc hai lớp khác nhau | ĐẾM CÁCH CHỌN KHÁC LỚP |
| DT047 | Đếm số ba chữ số có hàng trăm vượt tổng hai chữ số sau | ĐẾM HÀNG TRĂM VƯỢT TỔNG |
| DT048 | Đếm bộ ba nghiệm nguyên dương của phương trình hệ số 1, 2, 3 | ĐẾM NGHIỆM BA HỆ SỐ |
| DT049 | Đếm cách lát hành lang bằng gạch 1x2 và 2x2 | ĐẾM CÁCH LÁT HAI HÀNG |
| DT050 | Đếm cặp số có hiệu chia hết cho K | ĐẾM CẶP KHOẢNG CÁCH BỘI |
| DT051 | Đếm chuỗi nhị phân không có ba số 1 liền nhau | ĐẾM XÂU CẤM DẢI BA |
| DT052 | Chia kẹo giống nhau cho bốn bạn với mức tối thiểu | ĐẾM CHIA BỐN ĐỦ MỨC |
| LH046 | Kiểm tra khung gỗ tam giác vuông | BA CẠNH TAM GIÁC VUÔNG |
| LH047 | Đường chéo và tổng góc đa giác lồi | SỐ CHÉO VÀ TỔNG GÓC |
| LH048 | Tổng phần tử tam giác trên bảng vuông | TỔNG NỬA TRÊN KỂ CHÉO |
| LH049 | Chuyển vị bảng điểm thi đua | BẢNG CHUYỂN VỊ HÀNG CỘT |
| LH050 | Đếm khối lập phương trong và ngoài khối hộp | SỐ KHỐI LÕI VÀ VỎ |
| LH051 | Diện tích phần giao ba hình chữ nhật | DIỆN TÍCH GIAO BA MIỀN |
| LH052 | Khoảng cách ngắn nhất tới khu vườn hình chữ nhật | LƯỚI NGẮN TỚI CHỮ NHẬT |
| MP046 | Hành khách trên tuyến xe buýt trường học | SỐ KHÁCH ĐỈNH VÀ CUỐI |
| MP047 | Số lần robot quay lại vạch xuất phát | ĐẾM LẦN VỀ MỐC KHÔNG |
| MP048 | Phân loại sách chẵn lẻ vào hai ngăn | TÁCH MÃ CHẴN RỒI LẺ |
| MP049 | Số bước nhảy tới vòng lặp đầu tiên | BƯỚC TỚI Ô ĐÃ QUA |
| MP050 | Lượng nước trong bể chứa sau K giờ | NƯỚC CÒN SAU BƠM XẢ |
| MP051 | San bằng hai chồng bi theo quy tắc trừ | BƯỚC TRỪ VÀ MỨC CHUNG |
| MP052 | Đưa mã năng lượng về 0 nhanh nhất | BƯỚC CHIA K HOẶC TRỪ |
| TT046 | Đổi điểm tích lũy nhận phiếu siêu thị | SỐ PHIẾU GIÁ TRỊ DƯ |
| TT047 | Xếp loại thành tích chạy bền 500 mét | MỨC THÀNH TÍCH THEO GIÂY |
| TT048 | Tính hóa đơn tiền điện theo bốn bậc thang | TỔNG TIỀN ĐIỆN BẬC LŨY |
| TT049 | Thuê xe lớn và xe nhỏ đi dã ngoại | XE LỚN NHỎ RẺ NHẤT |
| TT050 | Thời gian chạy máy kèm chu kỳ làm mát | PHÚT LÀM HÀNG CÓ NGHỈ |
| TT051 | Mua vở tiết kiệm nhất với ba loại gói | MUA BA CỠ RẺ NHẤT |
| TT052 | Chia quỹ khuyến học kèm mức thưởng thêm | SUẤT LỚN NHẤT VÀ DƯ |
| TU046 | Tổng ba điểm thưởng lớn nhất | TỔNG LỚN BA PHẦN TỬ |
| TU047 | Độ chênh lệch nhỏ nhất và lớn nhất giữa hai cây | HIỆU TUYỆT ĐỐI NHỎ LỚN |
| TU048 | Mua nhiều quà nhất với một phiếu giảm nửa giá | SỐ MÓN NHIỀU NHẤT GIẢM |
| TU049 | Chia hàng kiện sách thành ít chuyến vận chuyển nhất | ÍT ĐOẠN TỔNG KHÔNG QUÁ |
| TU050 | San bằng chiều cao các cột gạch xếp hình | ÍT THAO TÁC SAN BẰNG |
| TU051 | Ghép đôi giày thể thao ít chênh cỡ nhất | TỔNG LỆCH GHÉP NHỎ NHẤT |
| TU052 | Chọn chậu hoa không đứng kề nhau giá trị nhất | TỔNG LỚN KHÔNG KỀ NHAU |
| SH054 | Kiểm tra số thiếu hụt | ƯỚC THỰC NHỎ HƠN N |
| SH055 | Chữ số lớn nhất của bội chung nhỏ nhất | CHỮ LỚN NHẤT BỘI CHUNG |
| SH056 | Hai số chính phương liên tiếp kẹp N | HAI MỐC VUÔNG BAO N |
| SH057 | Tổng các ước nguyên tố phân biệt | TỔNG ƯỚC NGUYÊN TỐ RIÊNG |
| SH058 | Liệt kê các số chính phương trong đoạn | LIỆT KÊ CHÍNH PHƯƠNG ĐOẠN |
| SH059 | Đếm số ước chính phương của số lớn | ĐẾM ƯỚC CHÍNH PHƯƠNG |
| SH060 | Bội nhỏ nhất và lớn nhất trong đoạn lớn | BỘI ĐẦU CUỐI TRONG ĐOẠN |
| CS053 | Tổng bình phương các chữ số | TỔNG MỖI CHỮ NHÂN LẠI |
| CS054 | Kiểm tra số tự mãn Armstrong | TỔNG LŨY CHỮ BẰNG N |
| CS055 | Đổi chữ số 0 thành 5 rồi đảo ngược | MÃ ĐỔI KHÔNG ĐẢO NỐI |
| CS056 | Tách chữ số vị trí lẻ và chẵn | GHÉP CHỮ LẺ RỒI CHẴN |
| CS057 | Đổi chỗ tối đa một cặp chữ số để được số lớn nhất | LỚN NHẤT HOÁN MỘT LẦN |
| CS058 | Kiểm tra số gợn sóng chữ số | CHỮ SỐ TĂNG GIẢM XEN |
| CS059 | Đếm số có tất cả chữ số giống nhau | ĐẾM SỐ MỌI CHỮ BẰNG |
| CS060 | Số siêu chẵn nhỏ nhất không nhỏ hơn N | CHỮ CHẴN NHỎ TỪ MỐC |
| XK053 | Xóa toàn bộ nguyên âm khỏi xâu | LỌC BỎ NGUYÊN ÂM XÂU |
| XK054 | Đếm số từ đối xứng trong câu | ĐẾM TỪ ĐỌC XUÔI NGƯỢC |
| XK055 | Kiểm tra xâu ký tự không giảm | CHỮ CÁI XẾP KHÔNG GIẢM |
| XK056 | Trộn xen kẽ hai xâu ký tự | ĐAN XEN HAI XÂU CHỮ |
| XK057 | Tìm từ ngắn nhất và dài nhất đầu tiên | TỪ BIÊN NGẮN VÀ DÀI |
| XK058 | Đếm cửa sổ độ dài K đủ M chữ cái khác nhau | ĐẾM ĐOẠN ĐỦ LOẠI CHỮ |
| XK059 | Sắp xếp ký tự theo tần suất giảm dần | SẮP CHỮ NHIỀU ĐẾN ÍT |
| DL053 | Tổng phần tử ở các vị trí nguyên tố | TỔNG PHẦN CHỖ NGUYÊN TỐ |
| DL054 | Vị trí xuất hiện đầu tiên và cuối cùng | CHỖ ĐẦU CUỐI CỦA X |
| DL055 | Kiểm tra dãy số nguyên liên tiếp sau sắp xếp | LIỀN NHAU SAU KHI SẮP |
| DL056 | Nén dãy số theo từng đoạn giống nhau | NÉN ĐOẠN GIÁ TRỊ LẶP |
| DL057 | Đếm phần tử xuất hiện đúng một lần | ĐẾM GIÁ TRỊ ĐỘC NHẤT |
| DL058 | Đoạn con ngắn nhất chứa cả giá trị nhỏ nhất và lớn nhất | ĐOẠN NGẮN BAO HAI CỰC |
| DL059 | Đếm cặp phần tử có hiệu tuyệt đối bằng K | ĐẾM CẶP CHÊNH ĐÚNG K |
| DS053 | Tổng các số có chữ số tận cùng là 3 hoặc 7 | TỔNG SỐ CUỐI BA BẢY |
| DS054 | Tổng các số chẵn và tổng các số lẻ đến N | TỔNG CHẴN RỒI TỔNG LẺ |
| DS055 | Kiểm tra số ngũ giác | ĐÚNG CÔNG THỨC NGŨ GIÁC |
| DS056 | Số hạng thứ N của dãy nhân đôi cộng chỉ số | DƯ HẠNG NHÂN ĐÔI CỘNG |
| DS057 | K bội số dương đầu tiên không nhỏ hơn L | K BỘI ĐẦU KÈM TỔNG |
| DS058 | Tổng tích chéo ngược của dãy 1 đến N | DƯ TỔNG TÍCH ĐỐI XỨNG |
| DS059 | Số hạng thứ N sau khi loại bỏ các số lập phương | HẠNG MỚI BỎ LẬP PHƯƠNG |
| CK053 | Thống kê số phút sáng ba màu đèn phòng máy | SỐ PHÚT XANH VÀNG ĐỎ |
| CK054 | Đếm số nguyên dương đồng dư theo chu kỳ K | ĐẾM SỐ CÙNG SỐ DƯ |
| CK055 | Tọa độ robot đi zíc zắc theo chu kỳ 4 bước | TỌA ĐỘ SAU BỐN NHỊP |
| CK056 | Độ dài chu kỳ của máy sinh mã đồng dư | ĐỘ DÀI VÒNG LẶP MÃ |
| CK057 | Kiểm tra hai răng bánh xe có khớp nhau không | HAI RĂNG ĐÁNH DẤU KHỚP |
| CK058 | Chữ số tận cùng của lũy thừa tầng | CHỮ CUỐI LŨY THỪA TẦNG |
| CK059 | Đếm giây ba đèn và đúng hai đèn cùng bật | ĐẾM GIÂY CẢ BA ĐÔI |
| TG053 | Đổi thời lượng ngày giờ phút sang tổng số phút | TỔNG PHÚT CỦA NGÀY GIỜ |
| TG054 | Kiểm tra thời điểm trong giờ hành chính | NẰM TRONG GIỜ LÀM VIỆC |
| TG055 | Thời gian còn lại đến nửa đêm | KHOẢNG GIỜ TỚI NỬA ĐÊM |
| TG056 | Lùi đồng hồ 24 giờ đi K phút | MỐC GIỜ TRƯỚC K PHÚT |
| TG057 | Tổng số phút trùng nhau của hai khung giờ | PHÚT GIAO HAI KHUNG GIỜ |
| TG058 | Tìm năm nhuận thứ K kể từ mốc năm Y | NĂM NHUẬN ĐẾM THỨ K |
| TG059 | Quy đổi giây sang đồng hồ hành tinh giả tưởng | GIÂY RA BỐN MỨC LẠ |
| DT053 | Đếm cách chọn ban cán sự lớp gồm 3 chức vụ | SỐ CÁCH BẦU BA CHỨC |
| DT054 | Đếm số 4 chữ số đầu cuối giống nhau tổng giữa chẵn | ĐẾM ĐẦU CUỐI GIỮA CHẴN |
| DT055 | Đếm bộ ba số nguyên dương có tích bằng N | ĐẾM BỘ BA NHÂN N |
| DT056 | Đếm cách thỏ nhảy tránh các ô chia hết cho K | ĐẾM CÁCH NHẢY TRÁNH BỘI |
| DT057 | Đếm cặp phần tử có tích chia hết cho 10 | ĐẾM CẶP TÍCH BỘI MƯỜI |
| DT058 | Đếm cặp có thứ tự có tổng chia hết cho K | ĐẾM HAI LƯỢT TỔNG BỘI |
| DT059 | Đếm số tam giác tạo từ điểm trên hai đường song song | ĐẾM TAM GIÁC HAI ĐƯỜNG |
| LH053 | Chu vi và diện tích tấm bìa hình chữ L | VIỀN VÀ DIỆN HÌNH L |
| LH054 | Kiểm tra ba cột mốc thẳng hàng | BA ĐIỂM THẲNG HÀNG |
| LH055 | Đếm ô bàn cờ chẵn chứa số lẻ | ĐẾM Ô CHẴN MANG LẺ |
| LH056 | Tâm chữ thập năm ô có tổng lớn nhất | TỔNG CHỮ THẬP LỚN NHẤT |
| LH057 | Lật ngược bảng số theo chiều dọc | BẢNG LẬT NGƯỢC CÁC HÀNG |
| LH058 | Đếm điểm nguyên trên đường chéo trong hình chữ nhật | ĐẾM MỐC NGUYÊN NẰM CHÉO |
| LH059 | Diện tích hình vuông nhỏ nhất bao trọn các điểm | DIỆN NHỎ VUÔNG THEO TRỤC |
| MP053 | Theo dõi phần trăm pin máy tính bảng | MỨC PIN SAU CÁC PHIÊN |
| MP054 | Tính tổng điểm thi đấu bài số | TỔNG ĐIỂM HAI BÊN VÁN |
| MP055 | So sánh lượt đi lên và đi xuống của thang máy | SO SỐ LƯỢT LÊN XUỐNG |
| MP056 | Đếm số khách rút tiền thành công tại máy ATM | ĐẾM LƯỢT RÚT ĐỦ TIỀN |
| MP057 | Gập đôi dãy số từ hai đầu vào giữa | TỔNG CẶP GẬP HAI ĐẦU |
| MP058 | Chiếc thẻ cuối cùng còn lại trên vòng tròn | THẺ CUỐI VÒNG LOẠI DẦN |
| MP059 | Thời gian đuổi kịp lần thứ K trên đường chạy tròn | ÍT GIÂY ĐUỔI ĐỦ K |
| TT053 | Tính tiền vé xem phim cho gia đình | TIỀN VÉ SAU MỨC GIẢM |
| TT054 | Xếp trứng gà vào vỉ đầy đủ | VỈ ĐẦY KÈM PHẦN BÙ |
| TT055 | Xếp loại mức tiết kiệm nước sinh hoạt | MỨC DÙNG NƯỚC THEO NGƯỜI |
| TT056 | Tính hóa đơn siêu thị theo bậc khuyến mãi | TIỀN HÀNG SAU CHIẾT KHẤU |
| TT057 | Cắt lá cờ lễ hội từ nhiều tấm vải | SỐ CỜ VÀ TỔNG THỪA |
| TT058 | Chọn gói thuê xe đạp tiết kiệm nhất | CHI PHÍ THUÊ ÍT NHẤT |
| TT059 | Nuôi heo đất tiết kiệm tăng dần mỗi ngày | NGÀY ÍT NHẤT ĐỦ TIỀN |
| TU053 | Tính tổng điểm sau khi bỏ hai cực trị | TỔNG SAU LOẠI HAI CỰC |
| TU054 | Chia bi đều nhất vào các túi quà | MỨC ĐÔNG VÀ SỐ TÚI |
| TU055 | Ghép đôi hai dãy để tổng tích lớn nhất | TỔNG TÍCH GHÉP LỚN NHẤT |
| TU056 | Nâng mức kẹo ít nhất trong các túi quà | TỐI ĐA PHẦN NHỎ NHẤT |
| TU057 | Chọn K phần tử có độ chênh lệch nhỏ nhất | CHÊNH NHỎ NHẤT K PHẦN |
| TU058 | Lấy K hộp quà ở hai đầu đạt tổng lớn nhất | TỔNG K PHẦN HAI ĐẦU |
| TU059 | Ghép cặp học sinh đồng diễn theo chiều cao | CẶP NHIỀU NHẤT LỆCH D |
| SH061 | Nhận diện lũy thừa của ba | LŨY THỪA ĐÚNG CỦA BA |
| SH062 | Tổng ước chung lớn nhất theo cặp của ba số | TỔNG UCLN CẶP VÀ BA |
| SH063 | Đếm số nguyên tố không sinh đôi | ĐẾM NGUYÊN TỐ ĐƠN ĐỘC |
| SH064 | Kiểm tra cặp số thân thiết | CẶP SỐ THÂN THIẾT |
| SH065 | Cặp số nguyên tố Goldbach gần tâm nhất | CẶP NGUYÊN TỐ HIỆU NHỎ |
| SH066 | Tổng hai lũy thừa theo modulo lớn | DƯ TỔNG HAI LŨY THỪA |
| SH067 | Đếm số có đúng ba ước trong đoạn lớn | BA ƯỚC TRONG ĐOẠN |
| CS061 | Tổng chữ số ở vị trí chia hết cho ba | TỔNG CHỮ VỊ CHIA BA |
| CS062 | Số tự chia hết cho mọi chữ số | CHIA HẾT CHO TỪNG CHỮ |
| CS063 | Mã chữ cái từ số bù chín | MÃ CHỮ TỪ BÙ CHÍN |
| CS064 | Hiệu chữ số nhỏ nhất và lớn nhất | HIỆU CHỮ NHỎ VÀ LỚN |
| CS065 | Số toàn chữ số lẻ kế tiếp | SỐ TOÀN CHỮ LẺ TIẾP |
| CS066 | Tổng chữ số hàng đơn vị trên đoạn lớn | TỔNG HÀNG ĐƠN VỊ ĐOẠN |
| CS067 | Ghép số lớn nhất và nhỏ nhất từ các chữ số | GHÉP SỐ LỚN VÀ NHỎ |
| XK060 | Lọc bỏ toàn bộ chữ số trong xâu | XÂU SAU BỎ CHỮ SỐ |
| XK061 | Đếm cặp ký tự giống nhau đứng kề | ĐẾM KÝ TỰ GIỐNG KỀ |
| XK062 | Kiểm tra từ không lặp chữ cái | XÂU KHÔNG LẶP CHỮ CÁI |
| XK063 | Đảo ngược thứ tự các nguyên âm | ĐẢO THỨ TỰ NGUYÊN ÂM |
| XK064 | Vị trí đầu, cuối và tần suất ký tự | ĐẦU CUỐI VÀ SỐ LẦN |
| XK065 | Tổng các số nguyên ẩn trong mật thư | TỔNG SỐ NGUYÊN TRONG XÂU |
| XK066 | Số dấu ngoặc ít nhất cần chèn để cân bằng | SỐ NGOẶC CẦN CHÈN THÊM |
| XK067 | Xâu giao chung dài nhất theo thứ tự từ điển | XÂU CHỮ CHUNG TĂNG DẦN |
| DL060 | Tổng phần tử ở vị trí lẻ và vị trí chẵn | HAI TỔNG VỊ LẺ CHẴN |
| DL061 | Kiểm tra dãy có phần tử trùng lặp | DÃY CÓ GIÁ TRỊ TRÙNG |
| DL062 | Phần tử lớn hơn đầu tiên bên phải | GIÁ TRỊ LỚN HƠN PHẢI |
| DL063 | Đếm số lần lập kỷ lục mới | ĐẾM LẦN LẬP KỶ LỤC |
| DL064 | Đếm đoạn con không vượt ngưỡng | ĐẾM ĐOẠN KHÔNG VƯỢT NGƯỠNG |
| DL065 | Đếm cặp phần tử có tổng chia hết cho K | CẶP CHỈ SỐ CHIA K |
| DL066 | Giá trị lớn nhất và nhỏ nhất sau cập nhật đoạn | LỚN NHỎ SAU CỘNG ĐOẠN |
| DS060 | Tổng các số không chia hết cho 2 và 3 | TỔNG LOẠI BỘI HAI BA |
| DS061 | Số hạng và tổng dãy tích hai số liên tiếp | HẠNG TÍCH KỀ VÀ TỔNG |
| DS062 | Số hạng thứ N của dãy truy hồi hệ số 3 và 2 | HẠNG TRUY HỒI BA HAI |
| DS063 | Kiểm tra số lục giác | KIỂM TRA SỐ LỤC GIÁC |
| DS064 | Tổng lập phương N số chẵn dương đầu tiên | DƯ TỔNG LẬP PHƯƠNG CHẴN |
| DS065 | Tìm K nhỏ nhất để tổng từ 1 đến K đạt N | CHỈ SỐ TỔNG ĐẠT NGƯỠNG |
| DS066 | Xác định tầng và vị trí trong tháp lũy thừa 2 | TẦNG THÁP VÀ VỊ TRÍ |
| CK060 | Tra lịch môn ngoại khóa theo chu kỳ 7 ngày | MÔN HỌC NGÀY THỨ N |
| CK061 | Đếm ký tự trong đoạn đầu của xâu lặp vô hạn | ĐẾM CHỮ TRONG XÂU LẶP |
| CK062 | Vị trí kim trên bàn xoay tròn M ô | Ô KIM SAU HAI MỐC |
| CK063 | Tổng chữ số hàng đơn vị của các lũy thừa | TỔNG HÀNG ĐƠN LŨY THỪA |
| CK064 | Hai bạn chạy gặp lại nhau tại vạch xuất phát | GIÂY GẶP VÀ SỐ VÒNG |
| CK065 | Tổng dãy có đoạn mở đầu và đoạn chu kỳ lặp mãi | TỔNG DÃY MỞ ĐẦU LẶP |
| CK066 | Đếm số giây đèn A sáng trong khi đèn B tắt | GIÂY MỘT SÁNG MỘT TẮT |
| TG060 | Đổi mốc giờ phút giây sang tổng số giây | TỔNG GIÂY TỪ NỬA ĐÊM |
| TG061 | Kiểm tra năm nhuận thuộc thế kỷ chẵn | NĂM NHUẬN THẾ KỶ CHẴN |
| TG062 | So sánh hai mốc thời gian trong cùng ngày | THỨ TỰ HAI MỐC GIỜ |
| TG063 | Tính giờ kết thúc kỳ thi nhiều phần | GIỜ KẾT THÚC KỲ THI |
| TG064 | Đếm số ngày còn lại trong năm | NGÀY CÒN LẠI TRONG NĂM |
| TG065 | Tổng số giây của đoạn nhiều năm liên tiếp | TỔNG GIÂY ĐOẠN NĂM |
| TG066 | Thời gian hiển thị của đồng hồ chạy chậm | GIỜ PHÚT GIÂY CHẠY CHẬM |
| DT060 | Đếm mật mã 3 chữ số tăng dần chặt | ĐẾM SỐ BA CHỮ TĂNG |
| DT061 | Số cách chọn cặp song ca và người dẫn chương trình | CÁCH CHỌN CẶP VÀ DẪN |
| DT062 | Đếm số bộ ba thanh gỗ ghép thành tam giác | TAM GIÁC TỪ BA THANH |
| DT063 | Đếm xâu 3 chữ cái không có hai chữ A kề nhau | ĐẾM XÂU KHÔNG A KỀ |
| DT064 | Đếm đoạn con liên tiếp có tổng lẻ | ĐẾM ĐOẠN CON TỔNG LẺ |
| DT065 | Đếm cặp số nguyên dương khác nhau có tổng không vượt quá N | ĐẾM CẶP TỔNG KHÔNG VƯỢT |
| DT066 | Số cách chọn 4 bạn ghép thành 2 cặp cờ vua | SỐ CÁCH GHÉP HAI CẶP |
| LH060 | Kiểm tra điểm nằm trong hình tròn | ĐIỂM THUỘC HÌNH TRÒN |
| LH061 | Cắt hình vuông lớn nhất từ tấm bìa | VUÔNG LỚN NHẤT VÀ THỪA |
| LH062 | Tổng các ô trên đường chéo phụ | TỔNG CHÉO PHỤ MA TRẬN |
| LH063 | Lật ngang bảng mã tranh ô vuông | BẢNG SAU KHI LẬT NGANG |
| LH064 | Đếm số hàng vượt mức trung bình của bảng | ĐẾM HÀNG TRÊN TRUNG BÌNH |
| LH065 | Đếm điểm lưới có tổng tọa độ không quá K | ĐẾM ĐIỂM LƯỚI TỔNG K |
| LH066 | Đếm gạch đen và gạch trắng trên sân bàn cờ | SỐ Ô ĐEN VÀ TRẮNG |
| MP060 | Đếm số lần rót đầy bình nước cá nhân | SỐ LẦN RÓT ĐẦY BÌNH |
| MP061 | Hành trình tàu hỏa qua hai chế độ tốc độ | CHẶNG NHANH VÀ TỔNG PHÚT |
| MP062 | Điều khiển quân cờ chạy trên băng ô số | VỊ TRÍ CUỐI KÈM BIÊN |
| MP063 | Xếp kiện hàng vào thùng theo quy tắc chọn sớm nhất | SỐ THÙNG VÀ KHỐI LƯỢNG |
| MP064 | Đấu bài rút thẻ tính điểm hiệu | CHÊNH ĐIỂM HAI NGƯỜI |
| MP065 | Vị trí quả bóng nảy giữa hai bức tường | VỊ TRÍ BÓNG NẢY TƯỜNG |
| MP066 | Số viên bi lấy ra vào ngày cuối cùng | VIÊN LẤY NGÀY CUỐI |
| TT060 | Tính tiền gửi xe ô tô theo giờ | TỔNG PHÍ GỬI XE |
| TT061 | Pha nước cam cho gian hàng hội xuân | CỐC CAM DƯ VÀ ĐƯỜNG |
| TT062 | Kiểm tra tải trọng an toàn của thang máy | TỔNG KHỐI KHÔNG VƯỢT TẢI |
| TT063 | Đổi sách cũ lấy bộ bút kèm quà khuyến mãi | SỐ BỘ BÚT SAU THƯỞNG |
| TT064 | Đặt in tờ rơi tối ưu theo bậc giảm giá | TỜ IN RẺ NHẤT ĐỦ |
| TT065 | Sản xuất bánh trên hai dây chuyền lệch giờ | GIỜ ÍT NHẤT HAI DÂY |
| TT066 | Tính chi phí thuê gian hàng hội chợ bậc thang | TỔNG PHÍ THUÊ THEO BẬC |
| TU060 | Chọn mua hai cây bút rẻ nhất cửa hàng | TỔNG HAI GIÁ NHỎ NHẤT |
| TU061 | Tổng nhỏ nhất và lớn nhất của K món đồ | HAI TỔNG CỦA K PHẦN |
| TU062 | Đặt ít trạm phát Wi-Fi nhất phủ kín dãy nhà | ÍT TRẠM PHỦ KÍN NHÀ |
| TU063 | Đường đi thu gom nhiều đồng xu nhất trên lưới | TỔNG ĐƯỜNG ĐI LỚN NHẤT |
| TU064 | Tăng tối thiểu để biến dãy thành không giảm | ÍT THÊM ĐỂ KHÔNG GIẢM |
| TU065 | Mua nhiên liệu rẻ nhất qua N chặng đường | PHÍ NHIÊN LIỆU ÍT NHẤT |
| TU066 | Tối đa lợi nhuận mua bán bánh qua nhiều ngày | LÃI MUA BÁN LỚN NHẤT |
| SH068 | Kiểm tra số nguyên tố Mersenne | NGUYÊN TỐ VÀ LŨY HAI |
| SH069 | Chữ số lớn nhất của tổng ước thực sự | CHỮ LỚN NHẤT TỔNG ƯỚC |
| SH070 | Tìm cặp số tổng nhỏ nhất biết ƯCLN và BCNN | CẶP UCLN BCNN TỔNG NHỎ |
| SH071 | Đếm cặp số nguyên tố họ hàng | ĐẾM NGUYÊN TỐ CÁCH BỐN |
| SH072 | Đếm ước lập phương đúng | ĐẾM ƯỚC LẬP PHƯƠNG ĐÚNG |
| SH073 | Ước chung lớn nhất của cả dãy số | UCLN DÃY VÀ SỐ LẦN |
| SH074 | Tổng các số chính phương trên đoạn | DƯ TỔNG CHÍNH PHƯƠNG ĐOẠN |
| CS068 | Đếm chữ số chia hết cho ba | ĐẾM CHỮ CHIA HẾT BA |
| CS069 | Nhận diện số đầu nặng | CHỮ ĐẦU VƯỢT PHẦN CÒN |
| CS070 | Đổi số sang mã bát phân | NHÃN SỐ HỆ BÁT PHÂN |
| CS071 | Đếm bước trừ chữ số lớn nhất | SỐ BƯỚC TRỪ CHỮ LỚN |
| CS072 | Chữ số hàng chục của lũy thừa | HÀNG CHỤC CỦA LŨY THỪA |
| CS073 | Đếm số may mắn gồm chữ số bốn và bảy | ĐẾM SỐ TOÀN BỐN BẢY |
| CS074 | Thống kê chữ số chẵn lẻ số rất lớn | LƯỢNG TỔNG CHỮ CHẴN LẺ |
| XK068 | Nhân đôi nguyên âm trong xâu | XÂU NHÂN ĐÔI NGUYÊN ÂM |
| XK069 | Câu cùng chữ cái mở đầu | MỌI TỪ CÙNG CHỮ ĐẦU |
| XK070 | Đếm tần suất năm nguyên âm | TẦN SUẤT NĂM NGUYÊN ÂM |
| XK071 | Tạo mã tài khoản học sinh | MÃ TÊN VÀ CHỮ ĐẦU |
| XK072 | Độ dài hậu tố chung dài nhất | HẬU TỐ CHUNG DÀI NHẤT |
| XK073 | Đếm xâu con có nguyên âm | ĐẾM ĐOẠN CHỨA NGUYÊN ÂM |
| XK074 | Gom nhóm các từ đảo chữ | SỐ NHÓM VÀ NHÓM ĐÔNG |
| DL067 | Đếm số chính phương trong dãy | ĐẾM PHẦN TỬ CHÍNH PHƯƠNG |
| DL068 | Vị trí đầu của nhỏ nhất và cuối của lớn nhất | ĐẦU NHỎ NHẤT CUỐI LỚN |
| DL069 | Nén thứ hạng dãy số phân biệt | DÃY THỨ HẠNG TĂNG DẦN |
| DL070 | Đoạn con liên tiếp dài nhất có tổng chẵn | ĐỘ DÀI ĐOẠN TỔNG CHẴN |
| DL071 | Kiểm tra dãy con không liên tiếp | KIỂM TRA DÃY CON |
| DL072 | Hợp và hiệu đối xứng hai danh sách mã thẻ | SỐ PHẦN HỢP VÀ HIỆU |
| DL073 | Hai đoạn con không giao nhau độ dài K tổng lớn nhất | HAI ĐOẠN K TỔNG LỚN |
| DL074 | Đếm bộ ba cấp số nhân theo thứ tự | ĐẾM BỘ BA NHÂN ĐỀU |
| DS067 | Tổng tích ba số nguyên dương liên tiếp | TỔNG TÍCH BA SỐ LIỀN |
| DS068 | Tổng bội của 3 và tổng bội của 7 | HAI TỔNG BỘI BA BẢY |
| DS069 | Tổng dãy bậc thang số chính phương | DƯ TỔNG BẬC CHÍNH PHƯƠNG |
| DS070 | K số Fibonacci đầu tiên từ ngưỡng L | TỔNG K HẠNG VƯỢT MỐC |
| DS071 | Số hạng thứ N không chia hết cho 2, 3 và 5 | HẠNG LOẠI HAI BA NĂM |
| DS072 | Tổng các số chia hết cho A hoặc B trong đoạn | TỔNG BỘI TRONG ĐOẠN |
| DS073 | Số Fibonacci rất lớn chia lấy dư M | PHẦN DƯ HẠNG ĐỆ QUY |
| CK067 | Lịch tưới cây zích zắc sáu tổ | TÊN TỔ NGÀY THỨ N |
| CK068 | Lượt chảy trọn vẹn của đồng hồ cát | LƯỢT CHẢY VÀ PHÚT DỞ |
| CK069 | Con trỏ nhảy tăng dần trên vòng tròn | Ô DỪNG KÈM SỐ VÒNG |
| CK070 | Độ dài chu kỳ phân số 1/N | CHU KỲ THẬP PHÂN NGẮN |
| CK071 | Kiểm tra dãy tuần hoàn theo chu kỳ P | TUẦN HOÀN ĐÚNG CHU KỲ |
| CK072 | Tổng bình phương số dư theo chu kỳ M | TỔNG BÌNH PHƯƠNG SỐ DƯ |
| CK073 | Hai robot chạy ngược chiều trên đường tròn | SỐ GẶP VÀ VỀ VẠCH |
| TG067 | Quy đổi phút sang ngày, giờ và phút | NGÀY GIỜ PHÚT TỪ TỔNG |
| TG068 | Số tiết học trọn vẹn trong buổi học | TIẾT TRỌN VẸN TỐI ĐA |
| TG069 | Kiểm tra năm có 53 ngày Chủ Nhật | NĂM ĐÚNG NĂM BA CHỦ |
| TG070 | Tìm mốc giờ sớm nhất và muộn nhất | GIỜ SỚM NHẤT VÀ MUỘN |
| TG071 | Đếm ngày cuối tuần trong một tháng | SỐ NGÀY CUỐI TUẦN |
| TG072 | Đếm số ngày Thứ Hai trong chiến dịch dài | SỐ NGÀY THỨ HAI |
| TG073 | Cộng K ngày lớn từ đầu năm lịch Gregory | NĂM VÀ NGÀY SAU CỘNG |
| DT067 | Đếm số ba chữ số có đúng hai chữ số giống nhau | ĐẾM MÃ ĐÚNG HAI GIỐNG |
| DT068 | Tổng số cái bắt tay theo từng bàn | TỔNG BẮT TAY CÙNG BÀN |
| DT069 | Đếm đường đi ba hướng tránh chướng ngại | ĐẾM HÀNH TRÌNH BA KIỂU |
| DT070 | Đếm bộ ba có tổng là số chẵn | SỐ BỘ BA TỔNG CHẴN |
| DT071 | Đếm cách tách số thành tổng các số lẻ | ĐẾM PHÂN HOẠCH SỐ LẺ |
| DT072 | Sơn màu N cột cờ liền kề khác màu | ĐẾM CÁCH SƠN KHÁC KỀ |
| DT073 | Đếm xâu có số chữ cái A và B đều chẵn | ĐẾM XÂU CHẴN A B |
| LH067 | Khoảng cách Manhattan và Chebyshev giữa hai ô tọa độ | HAI ĐỘ DÀI MANHATTAN CHEBYSHEV |
| LH068 | Kiểm tra ma trận vuông đối xứng qua đường chéo chính | ĐỐI XỨNG QUA CHÉO CHÍNH |
| LH069 | Đếm số ô đỉnh cao trên bản đồ độ cao lưới | ĐẾM Ô VƯỢT MỌI KỀ |
| LH070 | Truy vấn tổng hình chữ nhật bằng mảng cộng dồn 2D | TỔNG Ô HÌNH CHỮ NHẬT |
| LH071 | Tìm khung chữ nhật nhỏ nhất bao trọn mọi ô số 1 | BỐN MỐC KHUNG BAO ĐẦY |
| LH072 | Tính tổng số ô được sơn khi tô kín hàng và cột | TỔNG Ô THUỘC HÀNG CỘT |
| LH073 | Diện tích mảnh vườn lớn nhất với chu vi và cạnh giới hạn | DIỆN TÍCH LỚN VỪA HẠN |
| MP067 | Đếm thời gian chiếu sáng của đèn pin hai chế độ | SỐ PHÚT ĐÈN ĐỦ PIN |
| MP068 | Giám sát trạng thái ngưỡng nhiệt độ kho bảo quản | NHÃN NHIỆT THEO NGƯỠNG |
| MP069 | Rót nước từ bình lớn lần lượt vào dãy N cốc | CỐC ĐẦY VÀ CÓ NƯỚC |
| MP070 | Đảo ngược thứ tự đoạn toa tàu sau nhiều lệnh | DÃY SAU CÁC LỆNH ĐẢO |
| MP071 | Đếm số lượt có đổi chỗ trong sắp xếp nổi bọt | ĐẾM LƯỢT NỔI BỌT ĐỔI |
| MP072 | Đếm số giây biến đổi số nguyên về 1 theo chẵn lẻ | BƯỚC TỚI MỐC CHẴN LẺ |
| MP073 | Tổng tiếng chuông tích lũy của tháp đồng hồ sau N giờ | TỔNG CHUÔNG CÙNG GIỜ CUỐI |
| TT067 | Tính tiền vé tham quan ưu đãi cứ 10 người tặng 1 vé | TIỀN VÉ MIỄN PHẦN MƯỜI |
| TT068 | Chia đội bóng đá mini và tính số bóng phát cùng bạn dự bị | SỐ ĐỘI TỔNG BÓNG DƯ |
| TT069 | Kiểm tra cân nặng và kích thước hành lý xách tay | NHÃN HÀNH LÝ CÂN CỠ |
| TT070 | Tính tiền mua quà khi giảm giá cho khoản thành tiền lớn hơn | TỔNG TIỀN GIẢM PHẦN LỚN |
| TT071 | Thống kê doanh thu theo ba ca và tìm ngày cao điểm | TỔNG BA CA NGÀY ĐỈNH |
| TT072 | Tính thời gian tải tệp tin khi băng thông đổi tốc độ | SỐ GIÂY TẢI HAI TỐC |
| TT073 | Số tháng tiết kiệm ống heo có thưởng cuối mỗi năm | SỐ THÁNG ĐẠT MỐC THƯỞNG |
| TU067 | Nhân đôi đúng một phần tử để tối đa hóa tổng dãy | TỔNG LỚN KHI NHÂN ĐÔI |
| TU068 | Chọn ít bạn nhất để tổng sức mang đạt tải trọng kiện hàng | SỐ ÍT VÀ TỔNG SỨC |
| TU069 | Chia kẹo thành hai nhóm sao cho độ chênh lệch nhỏ nhất | CHÊNH NHỎ NHẤT HAI TẬP |
| TU070 | Xếp đồ vào ba lô dã ngoại tối đa tổng giá trị | TỔNG GIÁ TRỊ VỪA TẢI |
| TU071 | Xếp lịch công việc trên nhiều máy song song tối thiểu tổng thời điểm xong | TỔNG MỐC XONG NHỎ NHẤT |
| TU072 | Lập tối đa đội ba học sinh có độ lệch kỹ năng cho phép | SỐ ĐỘI BA VỪA LỆCH |
| TU073 | Vượt tối đa thử thách để tích lũy năng lượng nhân vật | SỐ THỬ THÁCH TỐI ĐA |
| SH075 | Kiểm tra số siêu nguyên tố bậc hai | NGUYÊN TỐ KÈM BỎ ĐUÔI |
| SH076 | Tổng các ước trong đoạn cho trước | TỔNG ƯỚC N CẮT ĐOẠN |
| SH077 | Tách tổng hai số nguyên tố cùng nhau tích lớn nhất | CẶP CỘNG CÙNG NHAU LỚN |
| SH078 | Đếm số tích hai nguyên tố phân biệt | ĐẾM TÍCH NGUYÊN TỐ KHÁC |
| SH079 | Bội chung ba số gần nhất từ mốc N | MỐC BỘI CHUNG SỚM NHẤT |
| SH080 | Ước nguyên tố lớn nhất và số mũ | THỪA SỐ LỚN VÀ MŨ |
| SH081 | Tổng các số lập phương trong đoạn | TỔNG BẬC BA THUỘC ĐOẠN |
| CS075 | Mã hóa xu hướng cặp chữ số liền kề | XÂU SO SÁNH CHỮ KỀ |
| CS076 | Tổng chữ số là số tam giác | TỔNG CHỮ DẠNG TAM GIÁC |
| CS077 | Tổng các số tạo thành khi xóa một chữ số | TỔNG SỐ BỎ TỪNG CHỮ |
| CS078 | Đếm bit 1 và chuỗi bit 1 dài nhất | BIT MỘT TỔNG VÀ DÀI |
| CS079 | Số kế tiếp có cùng tổng chữ số | SỐ SAU KHỚP TỔNG CHỮ |
| CS080 | Tổng chữ số hàng chục trong đoạn | CỘNG CHỮ CHỤC SUỐT ĐOẠN |
| CS081 | Độ dài và tổng chữ số nhị phân, tam phân | BỐN SỐ HỆ NHỊ TAM |
| XK075 | Đổi chỗ từng cặp ký tự liền kề | XÂU SAU HOÁN TỪNG CẶP |
| XK076 | Đếm từ có chữ cái đầu và cuối giống nhau | ĐẾM TỪ KHỚP HAI ĐẦU |
| XK077 | Kiểm tra xâu ghép đôi hai nửa giống nhau | XÂU LẶP ĐÚNG HAI LẦN |
| XK078 | Giải mã từ dịch vòng theo độ dài | GIẢI MÃ LÙI THEO DÀI |
| XK079 | Thống kê độ dài từ phổ biến nhất | SỐ KIỂU DÀI PHỔ BIẾN |
| XK080 | Đoạn ký tự không giảm dài nhất | DÀI NHẤT CHỮ KHÔNG GIẢM |
| XK081 | Xóa K ký tự để được xâu nhỏ nhất | XÂU NHỎ NHẤT XÓA ĐÚNG |
| DL075 | Đếm phần tử lớn hơn trung bình hai phần tử kề | ĐẾM MỐC VƯỢT HAI KỀ |
| DL076 | Đếm phần tử chia hết cho 2, cho 3 và cho 6 | ĐẾM BỘI HAI BA SÁU |
| DL077 | Phần tử gần nhất bên trái nhỏ hơn | MỐC NHỎ GẦN BÊN TRÁI |
| DL078 | Đoạn con xen kẽ chẵn lẻ dài nhất | DÀI NHẤT XEN CHẴN LẺ |
| DL079 | Đếm đoạn con toàn số chẵn độ dài từ K | ĐẾM ĐOẠN CHẴN ĐỦ DÀI |
| DL080 | Đoạn con dài nhất gồm các phần tử khác nhau | DÀI NHẤT ĐOẠN TOÀN KHÁC |
| DL081 | Truy vấn số lượng và tổng phần tử lẻ trên đoạn | CẶP ĐẾM LẺ VÀ TỔNG |
| DS074 | Tổng các số chính phương chẵn không vượt quá N | TỔNG BÌNH PHƯƠNG CHẴN VỪA |
| DS075 | Số hạng và tổng dãy có hiệu tăng dần đều | HẠNG N TỔNG HIỆU TĂNG |
| DS076 | Kiểm tra số Pronic | TÍCH HAI LIỀN TIẾP |
| DS077 | Tổng dãy truy hồi nhân ba trừ một | TỔNG GẤP BA RỒI BỚT |
| DS078 | Đếm số lẻ và số chẵn trong dãy Fibonacci | ĐẾM LẺ CHẴN FIBONACCI ĐẦU |
| DS079 | Tổng bội của K không chia hết cho K bình phương | TỔNG BỘI KHÔNG BÌNH PHƯƠNG |
| DS080 | Số thứ N chia hết cho ít nhất một trong ba số | HẠNG N HỢP BA BỘI |
| DS081 | Tổng dãy lặp bậc thang giới hạn lớn | TỔNG DÃY SỐ LẶP DẦN |
| CK074 | Lịch trực thư viện chu kỳ 12 ngày | NGƯỜI TRỰC NGÀY THỨ N |
| CK075 | Chênh lệch hạt đỏ và hạt xanh trên dây tuần hoàn | CHÊNH SỐ HẠT HAI MÀU |
| CK076 | Đếm ba màu đèn RGB trên đoạn vị trí | ĐẾM BA MÀU TRÊN ĐOẠN |
| CK077 | Độ dài chu kỳ Pisano của dãy Fibonacci | ĐỘ DÀI VÒNG DƯ FIBONACCI |
| CK078 | So sánh hai xâu chu kỳ lặp vô hạn | HAI CHU KỲ LẶP TRÙNG |
| CK079 | Tổng đoạn dài trên dãy số lặp chu kỳ | TỔNG ĐOẠN DÃY LẶP |
| CK080 | Chữ số thập phân thứ N của phân số A trên B | CHỮ THỨ N SAU PHẨY |
| TG074 | Tổng thời lượng buổi chiếu phim kèm quảng cáo | TỔNG PHÚT PHIM KÈM CHÈN |
| TG075 | Thời gian còn lại đến giờ nguyên tiếp theo | PHÚT GIÂY TỚI GIỜ TRÒN |
| TG076 | Năm nhuận có tổng chữ số chia hết cho 4 | NHUẬN VÀ CHỮ CHIA BỐN |
| TG077 | Lùi lịch về K ngày trước đó | MỐC NGÀY LÙI ĐÚNG K |
| TG078 | Số phút mở cửa thực tế có trừ giờ nghỉ trưa | PHÚT MỞ THỰC SAU NGHỈ |
| TG079 | Đếm ngày làm việc trong dự án kéo dài N ngày | ĐẾM NGÀY HÀNH CHÍNH LIỀN |
| TG080 | Cộng K giây vào mốc thứ và giờ phút giây | THỨ MỚI VÀ MỐC GIỜ |
| DT074 | Đếm số có ba chữ số chia hết cho hàng đơn vị | ĐẾM SỐ ĐẦU CHIA ĐUÔI |
| DT075 | Tổng số trận giải bóng đá vòng tròn hai lượt | TỔNG TRẬN HAI LƯỢT KÈM |
| DT076 | Đếm cách tách thành tổng ba số chẵn | ĐẾM NGHIỆM BA CHẴN SẮP |
| DT077 | Đếm đường đi trên lưới bắt buộc qua một trạm | ĐẾM LỐI GHÉ ĐÚNG ĐIỂM |
| DT078 | Đếm cặp phần tử cùng chữ số hàng đơn vị | ĐẾM CẶP TRÙNG CHỮ ĐUÔI |
| DT079 | Đếm xâu chữ hoa có ít nhất một chữ A | ĐẾM XÂU HOA CÓ A |
| DT080 | Đếm nghiệm không âm phương trình 2x cộng 3y bằng N | ĐẾM CẶP NGHIỆM HAI BA |
| LH074 | Tổng chu vi các mảnh vườn hình vuông | TỔNG VÀNH CÁC HÌNH VUÔNG |
| LH075 | Kiểm tra hai đường tròn có điểm chung | HAI BIÊN TRÒN CÓ GIAO |
| LH076 | Hàng có tổng lớn nhất và hàng có tổng nhỏ nhất | HAI HÀNG TỔNG CỰC TRỊ |
| LH077 | Xoay bảng vuông ngược chiều kim đồng hồ 90 độ | XOAY TRÁI MỘT GÓC VUÔNG |
| LH078 | Đếm hình vuông 2x2 toàn ký tự 1 | ĐẾM VUÔNG HAI BẬT KÍN |
| LH079 | Diện tích phần giao chung của N hình chữ nhật | DIỆN TÍCH VÙNG PHỦ CHUNG |
| LH080 | Đếm khối lập phương nhỏ được sơn mặt | KHỐI THEO SỐ MẶT SƠN |
| MP074 | Chuỗi ngày liên tiếp đạt mục tiêu bước chân | CHUỖI ĐẠT NGƯỠNG DÀI NHẤT |
| MP075 | Tính điểm trò chơi bắn mục tiêu | ĐIỂM CUỐI KÈM LƯỢT TRÚNG |
| MP076 | Mô phỏng soạn thảo chuỗi ký tự | XÂU SAU LỆNH THÊM XÓA |
| MP077 | Truyền xu lẻ dọc theo hàng ngang | DÃY SAU MỘT LƯỢT TRUYỀN |
| MP078 | Thời điểm hoàn thành ở hai quầy phục vụ | PHÚT HAI QUẦY XONG HẾT |
| MP079 | Giá trị sau K bước biến đổi về 1 | SỐ SAU ĐÚNG K BƯỚC |
| MP080 | Xếp bóng luân phiên vào hai hộp theo lũy thừa 2 | SỐ BÓNG CHIA LŨY THỪA |
| TT074 | Tính tiền mua gạch vuông ốp tường phòng học | TIỀN MUA GẠCH LÀM TRÒN |
| TT075 | Đổi tiền bằng bốn mệnh giá ít tờ nhất | BỐN SỐ TỜ THEO MỆNH |
| TT076 | Xếp loại phong trào đọc sách thiếu nhi | XẾP LOẠI TRANG VÀ SÁCH |
| TT077 | Tính tổng thu nhập nhân viên giao hàng | TỔNG THU NHẬP KÈM THƯỞNG |
| TT078 | Số thùng nước và số chai dư cho toàn trường | SỐ THÙNG ÍT VÀ DƯ |
| TT079 | Chọn gói cước 4G tiết kiệm nhất cho N ngày | TIỀN ÍT NHẤT ĐỦ NGÀY |
| TT080 | Số năm trồng rừng đạt chỉ tiêu phủ xanh | SỐ NĂM ĐẠT MỐC CÂY |
| TU074 | Tổng lẻ lớn nhất của hai phần tử | TỔNG LẺ CAO CỦA CẶP |
| TU075 | Tổng lớn nhất và nhỏ nhất khi bỏ đúng một hộp | HAI TỔNG SAU KHI BỚT |
| TU076 | Đổi đúng số tiền S bằng ít đồng xu nhất | SỐ XU ÍT KHỚP ĐÚNG |
| TU077 | Cắt thanh gỗ thu tổng giá bán lớn nhất | TỔNG GIÁ ĐOẠN CẮT LỚN |
| TU078 | Leo cầu thang đến bậc cuối với chi phí nhỏ nhất | TỔNG PHÍ LEO NHỎ NHẤT |
| TU079 | Tổng giá trị lớn nhất khi ghép cặp hai dãy | TỔNG GHÉP LẤY SỐ LỚN |
| TU080 | Chia dãy thành hai đoạn có tổng cân bằng nhất | CHÊNH NHỎ NHẤT HAI ĐOẠN |
| SH082 | Số có tổng chữ số bằng số lượng ước | TỔNG CHỮ KHỚP SỐ ƯỚC |
| SH083 | Tổng các ước chẵn và tổng các ước lẻ | TỔNG ƯỚC CHẴN KÈM LẺ |
| SH084 | Số có nhiều ước nhất trong đoạn | SỐ ĐÔNG ƯỚC NHẤT ĐOẠN |
| SH085 | Kiểm tra số mạnh mẽ | KIỂM TRA SỐ MẠNH |
| SH086 | Liệt kê các số Emirp trong đoạn | LIỆT KÊ NGUYÊN TỐ ĐẢO |
| SH087 | Tổng các số nguyên tố cùng nhau với N | TỔNG SỐ CÙNG NHAU DƯ |
| SH088 | Đếm ước chung của ba số lớn | SỐ ƯỚC CỦA CẢ BA |
| CS082 | Tích chữ số lớn nhất và nhỏ nhất khác không | TÍCH CHỮ CỰC BỎ KHÔNG |
| CS083 | Chuỗi hiệu tuyệt đối các chữ số liền kề | CÁC HIỆU CHỮ ĐỨNG KỀ |
| CS084 | Kiểm tra số tự hình | ĐUÔI BÌNH PHƯƠNG TRÙNG SỐ |
| CS085 | Tổng các chữ số của lũy thừa hai | TỔNG CHỮ CỦA HAI MŨ |
| CS086 | Xoay vòng chữ số đạt giá trị lớn nhất | SỐ LỚN NHẤT ÍT XOAY |
| CS087 | Chữ số thứ K của dãy số chẵn viết liền | CHỮ K TRÊN DẢI CHẴN |
| CS088 | Đếm số chỉ gồm các chữ số một, hai, ba | ĐẾM SỐ CHỈ BA PHÍM |
| XK082 | Che nguyên âm bằng dấu sao | XÂU NGUYÊN ÂM THÀNH SAO |
| XK083 | Đếm chữ cái ở hai nửa bảng chữ cái | ĐẾM CHỮ NỬA TRƯỚC SAU |
| XK084 | Xâu đối xứng sau khi bỏ tối đa một ký tự | CÒN ĐỐI XỨNG KHI BỚT |
| XK085 | Mã hóa xâu kiểu đường ray hai hàng | XÂU CHẴN TRƯỚC RỒI LẺ |
| XK086 | Đổi ít nhất để thành xâu nhị phân xen kẽ | ÍT ĐẢO NHẤT THÀNH XEN |
| XK087 | Đếm tổng số xâu con liên tiếp đối xứng | ĐẾM MỌI ĐOẠN ĐỐI XỨNG |
| XK088 | Chữ cái xuất hiện nhiều nhất và ít nhất | CHỮ PHỔ BIẾN VÀ HIẾM |
| DL082 | Tổng bình phương hiệu hai phần tử liền kề | TỔNG BÌNH PHƯƠNG BƯỚC KỀ |
| DL083 | Kiểm tra dãy cấp số nhân nguyên tăng chặt | DÃY NHÂN CHẶT CÔNG NGUYÊN |
| DL084 | Tích mọi phần tử ngoại trừ vị trí hiện tại | TÍCH BỎ TỪNG VỊ TRÍ |
| DL085 | Đoạn con dài nhất có số không bằng số một | DÀI NHẤT HAI LOẠI CÂN |
| DL086 | Đếm đoạn con có tổng không vượt quá S | ĐẾM ĐOẠN TỔNG DƯỚI NGƯỠNG |
| DL087 | Đếm cặp phần tử chênh lệch không quá D | ĐẾM CẶP CHÊNH TỚI ĐA |
| DL088 | Cặp hai số gần nhau nhất từ hai dãy | CẶP LỆCH NHỎ HAI DÃY |
| DS082 | Tổng lập phương N số lẻ dương đầu tiên | TỔNG BẬC BA LẺ ĐẦU |
| DS083 | Số hạng và tổng dãy k^2 + k + 1 | HẠNG TỔNG DÃY K VUÔNG |
| DS084 | Số hạng thứ N của dãy Recaman | SỐ HẠNG ƯU TIÊN LÙI |
| DS085 | Kiểm tra hiệu hai số chính phương dương | N LÀ HIỆU CHÍNH PHƯƠNG |
| DS086 | Tổng các tích cặp lẻ chẵn liên tiếp | TỔNG TÍCH CẶP LẤY DƯ |
| DS087 | Bội thứ N của A không chia hết cho B | BỘI A LOẠI BỘI B |
| DS088 | Số hạng Tribonacci thứ N với N rất lớn | PHẦN DƯ TỔNG BA HẠNG |
| CK081 | Màu đèn sân khấu đổi mỗi 2 giây | MÀU ĐÈN GIÂY THỨ N |
| CK082 | Số chuyến khứ hồi và hướng tàu du lịch | SỐ LƯỢT TRỌN VÀ CHIỀU |
| CK083 | Đếm bit 1 trên đoạn trong chuỗi bit tuần hoàn | SỐ BIT MỘT ĐOẠN LẶP |
| CK084 | Chu kỳ ngắn nhất sinh ra xâu S | P NHỎ NHẤT SINH XÂU |
| CK085 | Độ dài tiền chu kỳ và chu trình trạm mũi tên | HAI ĐỘ DÀI VÀO VÒNG |
| CK086 | Thời điểm đầu tiên hai đèn cùng bật sáng | GIÂY SỚM NHẤT CÙNG SÁNG |
| CK087 | Tổng phần tử ở vị trí lẻ trong dãy tuần hoàn | TỔNG VỊ LẺ CHU KỲ |
| CK088 | Vị trí dừng sau K bước nhảy lớn | Ô ROBOT SAU NHIỀU NHẢY |
| TG081 | Khoảng nghỉ dài nhất giữa hai mốc thời gian | KHOẢNG PHÚT DÀI NHẤT |
| TG082 | Chia đoạn phim thành các clip đều nhau | SỐ PHẦN VÀ PHẦN CUỐI |
| TG083 | Chuyển đổi đồng hồ 12 giờ sang 24 giờ | CHUỖI GIỜ HAI MƯƠI TƯ |
| TG084 | Đếm ngày chẵn trong đoạn thời gian cùng năm | ĐẾM NGÀY CHẴN HAI MỐC |
| TG085 | Thời gian chờ và giờ tàu điện kế tiếp | PHÚT ĐỢI KÈM MỐC TÀU |
| TG086 | Đếm số lần qua mốc giờ tròn trong K giây | SỐ LẦN CHẠM GIỜ ĐÚNG |
| TG087 | Đếm ngày Thứ Bảy và Chủ Nhật trong N ngày | ĐẾM HAI NGÀY CUỐI TUẦN |
| DT081 | Đếm số 4 chữ số cân bằng không vượt quá N | HAI NỬA BẰNG ĐẾN N |
| DT082 | Thống kê học sinh thích hai môn thể thao | SĨ SỐ VÀ MỘT MÔN |
| DT083 | Đếm cặp phần tử có cùng tổng chữ số | SỐ CẶP TRÙNG TỔNG CHỮ |
| DT084 | Đếm cách robot nhảy lên bậc N theo tập bước | SỐ CÁCH NHẢY LÊN N |
| DT085 | Đếm tam giác không cân có chu vi bằng N | SỐ TAM GIÁC CẠNH LỆCH |
| DT086 | Đếm xâu độ dài N chứa đủ ba chữ cái A, B, C | SỐ XÂU ĐỦ BA LOẠI |
| DT087 | Đếm bộ bốn số có chặn dưới và tổng không vượt quá N | ĐẾM BỘ BỐN TỔNG CHẶN |
| LH081 | Chênh lệch tổng giữa hàng lẻ và hàng chẵn | ĐỘ LỆCH TỔNG HÀNG XEN |
| LH082 | Đặt đĩa tròn lọt khung chữ nhật | ĐƯỜNG TRÒN NẰM TRỌN KHUNG |
| LH083 | Hình vuông toàn số 1 lớn nhất trên lưới | DIỆN TÍCH VUÔNG MỘT LỚN |
| LH084 | Điền bảng số xoắn ốc theo chiều kim đồng hồ | BẢNG SỐ XOẮN THUẬN |
| LH085 | Đếm ô số 1 đứng cô lập và có ô kề | SỐ Ô ĐƠN VÀ KỀ |
| LH086 | Đặt trạm giao sách tổng quãng đường nhỏ nhất | TỔNG KHOẢNG GÓC NHỎ NHẤT |
| LH087 | Đếm điểm nguyên nằm ngoài vùng lõi vuông | ĐIỂM NGUYÊN NGOÀI HÌNH LÕI |
| MP081 | Đếm khách mua nước ở máy bán hàng tự động | ĐẾM LƯỢT MUA ĐỦ THỐI |
| MP082 | Thống kê số chặng dẫn đầu cuộc đua rùa | SỐ CHẶNG HAI RÙA DẪN |
| MP083 | Xóa liên tiếp các cặp số kề nhau bằng nhau | DÃY CÒN SAU XÓA CẶP |
| MP084 | Mô phỏng robot quay hướng trên sân lưới | TỌA ĐỘ VÀ HƯỚNG CUỐI |
| MP085 | Thời điểm xong kiện hàng thứ K trên máy đóng gói | MỐC XONG MÓN THỨ K |
| MP086 | Số pháo hoa bắn ở phút cuối cùng | SỐ QUẢ Ở PHÚT CUỐI |
| MP087 | Tổng số kẹo của bạn thứ P khi chia tăng dần | TỔNG KẸO NGƯỜI SỐ P |
| TT081 | Tính tiền mua xấp giấy kiểm tra cho học sinh | CHI PHÍ XẤP GIẤY ĐỦ |
| TT082 | Tính tổng điểm quy đổi và điểm trung bình học kỳ | TỔNG ĐIỂM KÈM TRUNG BÌNH |
| TT083 | Chọn phương án mua nước suối tiết kiệm nhất | GÓI NƯỚC RẺ NHẤT |
| TT084 | Tính tổng cước vận chuyển hàng theo ba bậc cân nặng | TIỀN CHUYỂN BA NẤC CÂN |
| TT085 | Thống kê khen thưởng và tìm lớp dẫn đầu toàn trường | TỔNG KHEN VÀ LỚP DẪN |
| TT086 | Tính tiền thuê hội trường phân biệt ngày thường và cuối tuần | CƯỚC THUÊ THEO THỨ TUẦN |
| TT087 | Thời gian ngắn nhất để N máy làm đủ K sản phẩm | PHÚT ÍT NHẤT ĐỦ K |
| TU081 | Chọn hai thẻ có tổng chẵn lớn nhất | HAI SỐ TỔNG CHẴN LỚN |
| TU082 | Làm được nhiều bài tập nhất và thời gian còn dư | SỐ BÀI VÀ PHÚT DƯ |
| TU083 | Xếp ba lô không giới hạn số lượng từng loại vật phẩm | GIÁ TRỊ LỚN LẶP LOẠI |
| TU084 | Đường đi có tổng trọng số nhỏ nhất qua bảng ô vuông | TỔNG PHẢI XUỐNG NHỎ NHẤT |
| TU085 | Mua được nhiều gói kẹo nhất trong ngân sách M | NHIỀU GÓI NHẤT CÒN TỒN |
| TU086 | Chọn bánh tổng giá trị lớn nhất không có ba chiếc kề nhau | TỔNG CHỌN KHÔNG BA LIỀN |
| TU087 | Ghép cặp học sinh sao cho tổng hành lý lớn nhất là nhỏ nhất | MỨC CẶP NẶNG NHỎ NHẤT |
| SH089 | Số có đúng ba ước nguyên tố khác nhau | BA THỪA SỐ KHÁC NHAU |
| SH090 | Đếm ước chung chẵn và ước chung lẻ | CHẴN LẺ CỦA ƯỚC CHUNG |
| SH091 | Số có độ dư ước lớn nhất | X KÈM ĐỘ DƯ ƯỚC |
| SH092 | Đếm số chia hết cho đúng một trong ba số | ĐẾM BỘI ĐÚNG MỘT LOẠI |
| SH093 | Tổng thừa số nguyên tố và số mũ cao nhất | TỔNG CƠ SỐ KÈM MŨ |
| SH094 | Đếm số chính phương chia hết cho K | ĐẾM CHÍNH PHƯƠNG BỘI K |
| SH095 | Đếm ước chung và tìm ước chung nhỏ thứ K | SỐ ƯỚC CHUNG KÈM HẠNG |
| CS089 | Kiểm tra số răng cưa | CHỮ SỐ LÊN RỒI XUỐNG |
| CS090 | Tách chữ số chẵn lẻ ghép thành hai số | SỐ GHÉP CHẴN LẺ TỔNG |
| CS091 | Đổi chỗ đúng một cặp chữ số để đạt số lớn nhất | SỐ LỚN SAU MỘT ĐỔI |
| CS092 | Đếm số bậc thang liền kề trong đoạn | ĐẾM BẬC KỀ TRONG ĐOẠN |
| CS093 | Nén các đoạn chữ số giống nhau liên tiếp | CÁC ĐOẠN CHỮ GIỐNG KỀ |
| CS094 | Tìm số đối xứng dương nhỏ thứ K | SỐ ĐỌC NGƯỢC THỨ K |
| CS095 | Tổng tất cả chữ số và số lần xuất hiện chữ số 9 | TỔNG CHỮ VÀ LẦN CHÍN |
| XK089 | Đảo ngược từng từ trong câu mật thư | MỖI TỪ ĐẢO CHỮ CÁI |
| XK090 | Khôi phục văn bản có phím xóa lùi | KÝ TỰ CÒN SAU XÓA |
| XK091 | Đoạn liên tiếp dài nhất không lặp ký tự kề | ĐOẠN KỀ KHÁC DÀI NHẤT |
| XK092 | Kiểm tra biến đổi xâu bằng đúng một phép đổi chỗ | ĐỔI MỘT CẶP THÀNH XÂU |
| XK093 | Giải mã mật thư đảo khối xen kẽ | XÂU SAU ĐẢO KHỐI CHẴN |
| XK094 | Xếp hạng tần suất chữ cái trong văn bản | TẦN SUẤT CHỮ GIẢM DẦN |
| XK095 | Kiểm tra số lần xuất hiện ký tự trên băng chữ vô hạn | CHỮ LẶP ĐỦ K LẦN |
| DL089 | Đếm phần tử lớn hơn và nhỏ hơn trung bình cộng | TRÊN VÀ DƯỚI TRUNG BÌNH |
| DL090 | Kiểm tra dãy độ cao hình ngọn núi | KIỂM TRA DÃY NÚI |
| DL091 | Chia dãy thành hai phần chênh lệch tổng nhỏ nhất | VỊ TRÍ CẮT CHÊNH NHỎ |
| DL092 | Dãy số sau nhiều lượt xoay vòng sang trái | DÃY SAU NHIỀU VÒNG TRÁI |
| DL093 | Thống kê mã thẻ bị thất lạc nhỏ nhất và lớn nhất | MÃ THIẾU VÀ HAI BIÊN |
| DL094 | Đếm đoạn con liên tiếp có tổng chia hết cho K | ĐẾM ĐOẠN TỔNG LÀ BỘI |
| DL095 | Chọn bộ ba theo thứ tự đạt điểm hệ số tối đa | ĐIỂM BA HỆ SỐ LỚN |
| DS089 | Dãy nhân đôi cộng hằng số và tổng N số hạng | HẠNG NHÂN CỘNG VÀ TỔNG |
| DS090 | Hành trình biến đổi về 1 và đỉnh cao nhất | BƯỚC CHIA NHÂN VÀ ĐỈNH |
| DS091 | Tổng các số lớn nhất trong các nhóm liên tiếp | TỔNG ĐUÔI NHÓM TĂNG DẦN |
| DS092 | Xác định giá trị và thứ tự trong dãy lặp bậc thang | SỐ Ô KÈM LẦN NHÓM |
| DS093 | Tổng lập phương các số chẵn trong đoạn | TỔNG KHỐI CẠNH CHẴN ĐOẠN |
| DS094 | Số hạng thứ K không chia hết cho A và B | HẠNG K TRÁNH HAI BỘI |
| DS095 | Tổng các khối số tô màu xen kẽ Đỏ và Xanh | TỔNG KHỐI ĐỎ VÀ XANH |
| CK089 | Màu đèn tín hiệu ở giây thứ T | MÀU ĐÈN ĐỎ XANH VÀNG |
| CK090 | Vị trí và số vòng trọn trên bàn xoay N ghế | GHẾ DỪNG KÈM SỐ VƯỢT |
| CK091 | Hai chữ số tận cùng của lũy thừa A mũ N | CHỮ CHỤC ĐƠN LŨY THỪA |
| CK092 | N vận động viên cùng gặp lại ở vạch xuất phát | LÚC GẶP VÀ TỔNG VÒNG |
| CK093 | Con lắc robot đi lại trên dãy N ô | Ô ĐỨNG VÀ HƯỚNG TIẾP |
| CK094 | Dò chu kỳ bước nhảy trên bản đồ cổng dịch chuyển | TRẠM DỪNG SAU K BƯỚC |
| CK095 | Hai robot có gặp nhau trên đường tròn lớn hay không | HAI ĐIỂM GẶP TRÊN VÒNG |
| TG088 | Tính giờ kết thúc chương trình có cộng ngày | MỐC CUỐI KÈM SỐ NGÀY |
| TG089 | Xác định quý và thứ tự ngày trong năm | QUÝ KÈM THỨ TỰ NGÀY |
| TG090 | Xác định ca trực hiện tại và thời gian còn lại | SỐ CA VÀ PHÚT CÒN |
| TG091 | Khoảng thời gian giữa hai mốc đồng hồ trong chu kỳ 24 giờ | HIỆU HAI MỐC QUA NGÀY |
| TG092 | Đếm số ngày Chủ Nhật và Thứ Sáu ngày 13 trong năm | CHỦ NHẬT KÈM NGÀY 13 |
| TG093 | Tìm ngày tháng năm sau khi cộng K ngày rất lớn | NGÀY ĐÍCH SAU K NGÀY |
| TG094 | Đếm số năm nhuận và tổng số ngày trong khoảng năm lớn | SỐ NHUẬN KÈM TỔNG NGÀY |
| TG095 | Thời điểm ít nhất hai thiết bị hải đăng cùng phát tín hiệu | GIÂY TRÙNG HAI VÀ BA |
| DT088 | Số cách lập đội văn nghệ ba bạn có cả nam và nữ | SỐ NHÓM BA HAI GIỚI |
| DT089 | Đếm hình vuông và hình chữ nhật không vuông trên lưới | VUÔNG VÀ CHỮ NHẬT LỆCH |
| DT090 | Đếm cặp số có tổng chẵn và cặp có tổng lẻ | CẶP CHẴN LẺ THEO TỔNG |
| DT091 | Đếm số tam giác nguyên có chu vi P | ĐẾM TAM GIÁC MỌI DẠNG |
| DT092 | Đếm số cặp phần tử có độ chênh lệch đúng bằng K | ĐẾM CẶP HIỆU BẰNG K |
| DT093 | Đếm cách chọn ba thẻ số có thứ tự tổng bằng S | BA SỐ CÓ THỨ TỰ |
| DT094 | Chia N viên kẹo cho ba bạn có giới hạn tối đa mỗi bạn | SỐ CÁCH CHIA CÓ TRẦN |
| DT095 | Đếm cặp số phân biệt trong 1..N có tổng chia hết cho K | SỐ CẶP TỔNG LÀ BỘI |
| MP088 | Xếp tháp bi tam giác đủ tầng và số bi dư | SỐ TẦNG VÀ BI DƯ |
| MP089 | Hai bạn tưới hàng chậu hoa từ hai đầu vào giữa | ĐỔ THÊM VÀ NƯỚC DƯ |
| MP090 | Trò chơi rút bi tăng dần theo từng lượt | NGƯỜI THẮNG VÀ BI DƯ |
| MP091 | Xếp hàng lên xe đẩy theo thứ tự trên băng chuyền | SỐ XE VÀ TẢI NẶNG |
| MP092 | Mô phỏng chuyển bi giữa các chiếc cốc | CỐC NHIỀU NHẤT VÀ ÍT |
| MP093 | Robot leo tháp có đêm nghỉ sạc không trượt | NGÀY CHẠM ĐỈNH CÓ KHÓA |
| MP094 | Phát K viên kẹo đi lại dọc hàng ngang | MỨC KẸO NHIỀU VÀ ÍT |
| MP095 | Đếm số lượt trừ luân phiên trên máy đổi xu | SỐ LẦN TRỪ ĐẾN BẰNG |
| LH088 | Tổng các ô đường viền và các ô bên trong bảng số | TỔNG VIỀN VÀ TỔNG LÕI |
| LH089 | Tổng đường chéo chính, đường chéo phụ và hợp hai đường chéo | TỔNG CHÉO CHÍNH PHỤ HỢP |
| LH090 | Khung hình chữ nhật nhỏ nhất bao trọn tập điểm | VI VÀ DIỆN HÌNH BAO |
| LH091 | Diện tích phần giao và phần hợp hai hình chữ nhật | DIỆN TÍCH GIAO VÀ HỢP |
| LH092 | Tìm hàng có tổng lớn nhất và cột có tổng lớn nhất | HÀNG CỘT TỔNG LỚN NHẤT |
| LH093 | Đếm số ô đen và ô trắng trong hình chữ nhật bàn cờ | ĐẾM Ô THEO MÀU BÀN |
| LH094 | Cắt tấm ván hình chữ nhật thành các mảnh vuông lớn nhất | SỐ MẢNH VÀ CẠNH CUỐI |
| LH095 | Tìm giá trị ô (r, c) trong ma trận xoắn ốc cỡ lớn | SỐ Ở Ô XOẮN THUẬN |
| TU088 | Ghép cặp chèo thuyền kayak ít thuyền nhất | THUYỀN HAI NGƯỜI ÍT NHẤT |
| TU089 | Mua nhiều đầu sách nhất với ngân sách S | SỐ SÁCH VÀ TIỀN DƯ |
| TU090 | San đều N chồng sách bằng ít bước chuyển nhất | ÍT LẦN CHUYỂN CHO BẰNG |
| TU091 | Đổi phiếu thưởng bằng bốn mệnh giá dùng ít tờ nhất | ÍT TỜ NHẤT BỐN MỆNH |
| TU092 | Chọn xem nhiều tiết mục văn nghệ không trùng giờ nhất | NHIỀU ĐOẠN RỜI NHAU NHẤT |
| TU093 | Mua bút chì theo chiếc, vỉ 6 và hộp 12 tiết kiệm nhất | TIỀN ÍT NHẤT ĐỦ BÚT |
| TU094 | Chia dãy gói hàng vào K xe có tải trọng tối đa nhỏ nhất | TỔNG ĐOẠN LỚN NHỎ NHẤT |
| TU095 | Thuê hai loại xe chở N kiện hàng tiết kiệm nhất | TIỀN XE THẤP VÀ CHUYẾN |
| TT088 | Tính cước bãi giữ xe tự động theo block 30 phút | TIỀN GỬI THEO KHỐI PHÚT |
| TT089 | Tích tem hóa đơn đổi vở thưởng và số tem còn dư | VỞ THƯỞNG VÀ TEM CÒN |
| TT090 | Tính hóa đơn tiền điện sinh hoạt bốn bậc thang | TỔNG TIỀN ĐIỆN BỐN BẬC |
| TT091 | Khuyến mãi mua A tặng B và số hộp thực sự mang về | TIỀN ÍT VÀ HỘP NHẬN |
| TT092 | Mua nước trái cây đổi vỏ liên tiếp và số vỏ dư | SỐ CHAI VÀ VỎ DƯ |
| TT093 | Ngày đủ tiền mua bộ lắp ráp robot theo lịch tiết kiệm tuần | NGÀY TÍCH LŨY ĐẠT MỐC |
| TT094 | Đóng gói vừa khít N sản phẩm vào hai cỡ thùng dùng ít thùng nhất | HAI CỠ THÙNG ĐÓNG KHÍT |
| TT095 | Tính cước vận tải hàng hóa khối lượng lớn theo 3 khung ưu đãi | TỔNG CƯỚC BA KHUNG TẢI |
| SH096 | Đếm ước chia hết cho 3 và ước không chia hết cho 3 | HAI NHÓM ƯỚC THEO BA |
| SH097 | Hai số nguyên tố gần nhất kẹp hai phía của N | NGUYÊN TỐ HAI PHÍA |
| SH098 | Kiểm tra bộ ba số đôi một nguyên tố cùng nhau | ĐÔI MỘT NGUYÊN TỐ |
| SH099 | Tổng bình phương các ước nguyên dương của N | TỔNG BÌNH PHƯƠNG CÁC ƯỚC |
| SH100 | Đếm cách biểu diễn N thành tổng hai số chính phương dương | ĐẾM CÁCH TỔNG CHÍNH PHƯƠNG |
| SH101 | Số mũ của hai số nguyên tố trong tích đoạn liên tiếp | MŨ HAI NGUYÊN TỐ TÍCH |
| SH102 | Đếm số có lượng ước lẻ và lượng ước chẵn trong đoạn lớn | LƯỢNG ƯỚC LẺ HAY CHẴN |
| SH103 | Rút lũy thừa của 2 và phần lẻ của ước chung lớn nhất | MŨ HAI VÀ PHẦN LẺ |
| CS096 | Ghép số nhỏ nhất và lớn nhất giữ nguyên số chữ số | GHÉP SỐ NHỎ VÀ LỚN |
| CS097 | Đổi số thập phân sang hệ bát phân và thập lục phân | HỆ TÁM VÀ MƯỜI SÁU |
| CS098 | Lặp cộng số đảo ngược cho tới khi đạt số đối xứng | CỘNG ĐẢO TỚI ĐỐI XỨNG |
| CS099 | Đếm vị trí cắt xâu chữ số để hai nửa có tổng chia hết cho K | VỊ TRÍ CẮT CHIA K |
| CS100 | Xóa ít chữ số nhất để ghép được số lớn nhất chia hết cho 3 | SỐ LỚN CHIA HẾT BA |
| CS101 | Tổng số chữ số 1 trong biểu diễn nhị phân từ 1 đến N | TỔNG BIT MỘT NHỊ PHÂN |
| CS102 | Tìm số nguyên dương thứ K không chứa chữ số 0 | SỐ THỨ K VẮNG KHÔNG |
| CS103 | Số chữ số ít nhất và chữ số đầu của số nhỏ nhất có tổng chữ số S | ĐỘ DÀI VÀ CHỮ ĐẦU |
| XK096 | Đếm nguyên âm, phụ âm và cặp nguyên âm đứng kề nhau | NGUYÊN ÂM PHỤ ÂM CẶP |
| XK097 | Tạo mã viết tắt in hoa kèm số lượng từ của câu | MÃ ĐẦU TỪ KÈM SỐ |
| XK098 | Kiểm tra xâu xoay vòng và tìm số bước xoay trái ít nhất | XOAY TRÁI THÀNH XÂU |
| XK099 | Mã hóa bản tin bằng từ khóa dịch vòng tuần hoàn | MÃ DỊCH THEO KHÓA |
| XK100 | Đếm xâu mẫu xuất hiện không chồng lấp và có thể chồng lấp | ĐẾM MẪU CHỒNG VÀ RỜI |
| XK101 | Độ sâu lồng ngoặc lớn nhất và số ngoặc cần bổ sung | ĐỘ SÂU VÀ NGOẶC THÊM |
| XK102 | Độ dài xâu con liên tiếp đối xứng dài nhất | ĐỘ DÀI XÂU ĐỐI XỨNG |
| XK103 | Tìm ký tự thứ K của xâu gấp đôi đảo ngược vô hạn | KÝ TỰ GẤP ĐÔI ĐẢO |
| DL096 | Đếm số lần phá kỷ lục cao nhất và thấp nhất qua N lượt thi | KỶ LỤC CAO THẤP CHUỖI |
| DL097 | Gộp hai dãy đã sắp xếp và tìm nhỏ nhất, trung vị, lớn nhất | NHỎ TRUNG VỊ VÀ LỚN |
| DL098 | Đoạn con liên tiếp ngắn nhất có tổng đạt ít nhất S | ĐỘ DÀI ĐOẠN TỔNG ĐỦ |
| DL099 | Dồn các ô trống về cuối hàng và tính tổng K ô đầu | DỒN TRỐNG TỔNG K ĐẦU |
| DL100 | Thống kê các mã sản phẩm xuất hiện ít nhất K lần | NHÓM TẦN SUẤT ĐẠT K |
| DL101 | Tổng lớn nhất và nhỏ nhất của mọi cửa sổ độ dài K | CỬA SỔ TỔNG LỚN NHỎ |
| DL102 | Trả lời nhanh nhiều truy vấn tổng đoạn bằng mảng cộng dồn | TỔNG CÁC ĐOẠN TRUY VẤN |
| DL103 | Lợi nhuận tối đa một lượt và nhiều lượt mua bán vật phẩm | HAI KIỂU LỢI NHUẬN |
| DS096 | Đếm số Fibonacci không vượt quá N và tổng các số chẵn | HẠNG KHÔNG VƯỢT VÀ CHẴN |
| DS097 | Kiểm tra dãy số có lập thành cấp số nhân | KIỂM TRA CẤP SỐ NHÂN |
| DS098 | Tổng các số hạng không chia hết cho 5 của cấp số cộng | TỔNG HẠNG KHÔNG BỘI NĂM |
| DS099 | Tìm chữ số thứ K trong dãy viết liền các số lẻ | CHỮ THỨ K DÃY LẺ |
| DS100 | Đoạn con liên tiếp tăng nghiêm ngặt có tổng lớn nhất | TỔNG ĐOẠN TĂNG LỚN NHẤT |
| DS101 | Phân tích N thành tổng lũy thừa phân biệt của 2 | PHÂN TÍCH LŨY THỪA HAI |
| DS102 | Tổng tích ba số nguyên liên tiếp trên đoạn lớn | DƯ TÍCH BA SỐ ĐOẠN |
| DS103 | Tổng chữ số tận cùng của dãy Fibonacci trên đoạn lớn | CHỮ CUỐI DÃY VÀ KHÔNG |
| CK096 | Chuyền bóng tăng bước trên vòng tròn N bạn | BÓNG CUỐI VÀ SỐ VÒNG |
| CK097 | Trích đoạn nhịp trống chiêng từ chu kỳ biểu diễn | TRÍCH ĐOẠN CHU KỲ LẶP |
| CK098 | Chữ số tận cùng của tổng lũy thừa 1^K + 2^K + ... + N^K | CHỮ TẬN TỔNG MŨ |
| CK099 | Độ dài phần bất thường và chu kỳ của phân số thập phân | HAI ĐỘ DÀI THẬP PHÂN |
| CK100 | Khoảng cách và hướng của robot lặp K lần chuỗi lệnh | KHOẢNG TUYỆT ĐỐI VÀ HƯỚNG |
| CK101 | Thời điểm đầu tiên hai đèn nhấp nháy lệch pha cùng bật | PHÚT HAI ĐÈN CÙNG BẬT |
| CK102 | Tổng đoạn lớn [P, Q] và số lần đạt đỉnh trên dãy chu kỳ L | TỔNG CHU KỲ VÀ ĐỈNH |
| CK103 | Chữ số tận cùng của A^N và tổng chữ số tận cùng từ A^1 đến A^N | CHỮ CUỐI MŨ VÀ TỔNG |
| TG096 | Tính tuổi tròn và số ngày còn lại tới sinh nhật kế tiếp | TUỔI TRÒN VÀ NGÀY CHỜ |
| TG097 | Lịch học cố định Thứ Hai, Thứ Tư, Thứ Sáu cho buổi thứ K | NGÀY VÀ THỨ BUỔI HỌC |
| TG098 | Thời gian trùng nhau và tổng thời gian sử dụng hai khung giờ | PHÚT TRÙNG VÀ PHÚT HỢP |
| TG099 | Tìm ngày thứ T lần thứ K trong tháng của lịch dương | THỨ K LẦN TRONG THÁNG |
| TG100 | Thời điểm đồng hồ đối xứng gần nhất tiếp theo | GIỜ ĐỐI XỨNG KẾ TIẾP |
| TG101 | Đếm số ngày làm việc trong dự án kéo dài N ngày | SỐ NGÀY LÀM VIỆC |
| TG102 | Tổng số giây hoạt động và nghỉ bảo trì theo chu kỳ | GIÂY CHẠY VÀ GIÂY NGHỈ |
| DT096 | Đếm số thực đơn hợp lệ sau khi loại K cặp không hợp vị | SỐ THỰC ĐƠN HỢP LỆ |
| DT097 | Số đường chéo và số tam giác của đa giác lồi N đỉnh | CHÉO VÀ TAM GIÁC LỒI |
| DT098 | Đếm cặp số trong dãy có tích chia hết cho 12 | CẶP TÍCH BỘI MƯỜI HAI |
| DT099 | Đếm xâu nhị phân độ dài N không có hai số 1 đứng kề | XÂU NHỊ PHÂN TRÁNH KỀ |
| DT100 | Đếm bộ ba phần tử trong dãy có tổng chia hết cho 3 | BỘ BA TỔNG CHIA BA |
| DT101 | Đếm bộ ba số tăng dần trong 1..N lập thành cấp số cộng | ĐẾM BỘ BA CẤP CỘNG |
| DT102 | Đếm cặp tọa độ trong lưới vuông N×N có tổng không vượt quá K | ĐẾM Ô TỔNG KHÔNG VƯỢT |
| MP096 | Thống kê tổng số tầng đi lên và đi xuống của thang máy | TẦNG ĐI LÊN VÀ XUỐNG |
| MP097 | Mô phỏng quân cờ nhảy trên băng ô có chắn biên | Ô CUỐI VÀ TỔNG ĐIỂM |
| MP098 | Quầy vé trò chơi kiểm tra khả năng thối tiền lẻ | THỐI ĐỦ TIỀN LẺ |
| MP099 | Hàng đợi máy in trường học và thời gian chờ lâu nhất | THỜI GIAN IN VÀ CHỜ |
| MP100 | Phát phiếu thưởng tăng dần vòng tròn tìm lượt cuối cùng | BẠN CUỐI VÀ SỐ PHIẾU |
| MP101 | Đếm số ngày nuôi hạt giống nhân đôi trừ thu hoạch đạt mục tiêu | NGÀY HẠT ĐẠT MỤC TIÊU |
| MP102 | Đưa số lớn N về 0 bằng phép trừ 1 và chia cho K ít bước nhất | BƯỚC ÍT NHẤT VỀ KHÔNG |
| LH096 | Đếm ô đỉnh nổi bật cao hơn cả 8 ô lân cận | Ô NỔI HƠN TÁM LÂN |
| LH097 | Xoay bảng số vuông 90 độ theo chiều kim đồng hồ | XOAY VUÔNG CHÍN MƯƠI ĐỘ |
| LH098 | Diện tích hình vuông toàn ô trống lớn nhất trên sân | VUÔNG TOÀN MỘT LỚN NHẤT |
| LH099 | Đếm số đường đi trên lưới tránh các ô chướng ngại vật | SỐ ĐƯỜNG TRÁNH Ô CẢN |
| LH100 | Hình vuông con K×K có tổng giá trị lớn nhất trong bảng | TỔNG VUÔNG K VÀ GÓC |
| LH101 | Số ô vuông đơn vị bị đường chéo hình chữ nhật cắt xuyên qua | Ô ĐƯỜNG CHÉO CẮT QUA |
| LH102 | Lát gạch vuông trên sân lớn: tổng số viên, viên nguyên và viên cắt | TỔNG VIÊN NGUYÊN VÀ CẮT |
| TU096 | Ưu đãi mua 3 tính tiền 2 tiết kiệm tối đa cho giỏ hàng | TRẢ ÍT VÀ MIỄN NHIỀU |
| TU097 | Phân phát quà cho học sinh sao cho nhiều bạn vui nhất | NHIỀU BẠN NHẬN QUÀ VỪA |
| TU098 | Sắp ghép hai dãy để đạt tổng tích nhỏ nhất và lớn nhất | TỔNG TÍCH NHỎ VÀ LỚN |
| TU099 | Gộp các đoạn tưới nước chồng lấn và tính tổng chiều dài phủ | DẢI HỢP VÀ TỔNG DÀI |
| TU100 | Sắp xếp thứ tự nộp bài để tổng thời gian chờ nhỏ nhất | TỔNG CHỜ NHỎ NHẤT |
| TU101 | Cắt N khúc gỗ lấy ít nhất K thanh dài bằng nhau lớn nhất | THANH CẮT DÀI NHẤT ĐỦ |
| TU102 | Đặt K trạm phát sóng sao cho khoảng cách gần nhất lớn nhất | KHOẢNG NHỎ NHẤT LỚN NHẤT |
| TT096 | Tính tổng điểm hệ số và xếp loại học lực cuối kỳ | ĐIỂM HỆ SỐ VÀ LOẠI |
| TT097 | Pha chế tối đa số bình nước chanh và tính nguyên liệu dư | SỐ BÌNH VÀ PHẦN DƯ |
| TT098 | Tính cước taxi điện ba mức kèm khuyến mãi đường dài | CƯỚC BA MỨC GIẢM DÀI |
| TT099 | Điều phối xe 45 chỗ có giới hạn và xe 16 chỗ dùng ít xe nhất | XE LỚN VÀ XE NHỎ |
| TT100 | So sánh chi phí hai gói cước dữ liệu theo dung lượng sử dụng | GÓI DỮ LIỆU RẺ HƠN |
| TT101 | Mua tối đa số quyển sách với chính sách giảm giá theo lô | SỐ SÁCH THEO LÔ GIẢM |
| TT102 | Quỹ khuyến học tăng đều hằng tháng kèm thưởng cuối quý | TIỀN QUỸ VÀ SỐ THÁNG |
| SH104 | Kiểm tra số siêu nguyên tố cắt phải liên tiếp | CẮT PHẢI VẪN NGUYÊN TỐ |
| SH105 | Bội chung nhỏ nhất không nhỏ hơn ngưỡng M | BỘI CHUNG KHÔNG NHỎ HƠN |
| SH106 | Đếm cách tách số chẵn thành tổng hai số nguyên tố (Goldbach) | CẶP NGUYÊN TỐ KÈM NHỎ |
| SH107 | Tổng các ước nguyên tố lớn nhất từ 2 đến N | TỔNG ƯỚC TỐ LỚN NHẤT |
| SH108 | Tổng các số trong đoạn [L, R] chia hết cho A nhưng không chia hết cho B | TỔNG BỘI A KHÔNG B |
| SH109 | Đếm số nguyên dương không vượt quá N nguyên tố cùng nhau với N | HÀM PHI CỦA N |
| SH110 | Tổng các ước lẻ lớn nhất của mọi số từ 1 đến N | TỔNG ƯỚC LẺ LỚN NHẤT |
| CS104 | Kiểm tra số tự đẳng hình có bình phương kết thúc bằng chính nó | SỐ TỰ ĐẲNG HÌNH |
| CS105 | Đổi chuỗi nhị phân sang thập phân và đếm bit 1, bit 0 | GIÁ TRỊ VÀ ĐẾM BIT |
| CS106 | Tìm chữ số xuất hiện nhiều lần nhất trong N | CHỮ XUẤT HIỆN NHIỀU NHẤT |
| CS107 | Lặp nhân các chữ số khác 0 cho đến khi còn một chữ số | BƯỚC TÍCH CHỮ KHÁC KHÔNG |
| CS108 | Tìm số đối xứng khác N có khoảng cách gần N nhất | SỐ ĐỐI XỨNG GẦN NHẤT |
| CS109 | Đếm và tính tổng các số đồng nhất chữ số trong đoạn lớn | SỐ ĐỒNG NHẤT VÀ TỔNG |
| CS110 | Tổng căn số và đếm căn số bằng K trong đoạn lớn [L, R] | CĂN SỐ TỔNG VÀ ĐẾM |
| XK104 | Thống kê số từ, từ đầu cuối giống nhau và độ dài từ dài nhất | SỐ TỪ ĐẦU CUỐI DÀI |
| XK105 | Xóa liên tiếp nhóm K ký tự giống nhau liền kề | XÓA NHÓM KÝ TỰ GIỐNG |
| XK106 | Tách các số nguyên trong xâu tìm số lượng, lớn nhất và tổng | TÁCH SỐ ĐẾM LỚN TỔNG |
| XK107 | Liệt kê các chữ cái còn thiếu để hoàn thành bộ chữ Pangram | CHỮ CÁI CÒN THIẾU |
| XK108 | Đoạn con liên tiếp dài nhất có tất cả ký tự đôi một khác nhau | ĐOẠN KHÔNG TRÙNG KÝ TỰ |
| XK109 | Xóa ít ký tự nhất để hai xâu trở thành hoán vị của nhau | XÓA ÍT ĐỂ HOÁN VỊ |
| XK110 | Tìm ký tự thứ K trong xâu nén độ dài cực lớn | CHỮ THỨ K XÂU NÉN |
| DL104 | Thống kê phần tử chia hết cho 2, 3, 5 và không chia hết số nào | BỘI HAI BA NĂM KHÁC |
| DL105 | Tìm giá trị lớn thứ hai và nhỏ thứ hai phân biệt trong dãy | LỚN NHÌ VÀ NHỎ NHÌ |
| DL106 | Đếm số cặp nghịch thế và số cặp thuận thế trong dãy | CẶP NGHỊCH THẾ VÀ THUẬN |
| DL107 | Đoạn con liên tiếp có tổng lớn nhất trong dãy có số âm | TỔNG LỚN ĐỘ DÀI NGẮN |
| DL108 | Đếm phần tử chung và phần tử riêng của hai danh sách câu lạc bộ | MÃ CHUNG VÀ MÃ RIÊNG |
| DL109 | Đếm số phần tử nằm trong đoạn giá trị [L, R] cho nhiều truy vấn | ĐẾM PHẦN TỬ TRONG ĐOẠN |
| DL110 | Tổng khoảng cách tuyệt đối giữa mọi cặp điểm trên đường thẳng | TỔNG KHOẢNG CÁCH MỌI CẶP |
| DS104 | Dãy Tribonacci và tổng phần dư | HẠNG BẬC BA VÀ TỔNG |
| DS105 | Thống kê độ chênh lệch liền kề | CHÊNH KỀ LỚN NHỎ TỔNG |
| DS106 | Số đẹp nhân tử 2, 3, 5 thứ K | SỐ HÀI HÒA THỨ K |
| DS107 | Đoạn cấp số cộng liên tiếp dài nhất | ĐOẠN CẤP CỘNG DÀI NHẤT |
| DS108 | Tổng cấp số nhân theo modulo bất kỳ | TỔNG CẤP NHÂN THEO MODULO |
| DS109 | Đếm ký tự 1 trong dãy Thue-Morse | ĐẾM MỘT DÃY LẬT BIT |
| DS110 | Tổng bình phương dãy cấp số cộng | CẠNH VÀ TỔNG BÌNH PHƯƠNG |
| CK104 | Vòng quay ba màu tại hội xuân | LẦN DỪNG BA MÀU |
| CK105 | Mật mã dịch vòng chẵn lẻ | DỊCH LẺ TIẾN CHẴN LÙI |
| CK106 | Chu kỳ lặp lại của phép tráo thẻ | CHU KỲ HOÁN VỊ THẺ |
| CK107 | Chu kỳ lặp ngắn nhất của dải hoa văn | ĐỘ DÀI CHU KỲ XÂU |
| CK108 | Hai bạn chạy trên đường chạy vòng tròn | SỐ LẦN GẶP HAI CHIỀU |
| CK109 | Chú ếch nhảy vòng quanh hồ sen | LÁ SEN CUỐI VÀ ĐIỂM |
| CK110 | Dãy tám bóng đèn sau K giây | TRẠNG THÁI TÁM ĐÈN |
| TG103 | Xếp tiết học trong buổi sáng | SỐ TIẾT VÀ PHÚT DƯ |
| TG104 | Quy đổi múi giờ quốc tế từ Đà Nẵng | QUY ĐỔI MÚI GIỜ |
| TG105 | Thống kê năm nhuận và tổng số ngày | NĂM NHUẬN VÀ TỔNG NGÀY |
| TG106 | Khoảng cách ngày giữa hai mốc lịch | KHOẢNG CÁCH HAI MỐC NGÀY |
| TG107 | Lịch bảo trì hai máy lọc nước trong năm | NGÀY BẢO MỘT VÀ HAI |
| TG108 | Tổng thời gian vận hành K mẻ sản xuất | TỔNG THỜI GIAN CÁC MẺ |
| TG109 | Đếm phút đồng điệu trên đồng hồ số | ĐẾM PHÚT ĐỒNG ĐIỆU |
| TG110 | Xác định thứ và đếm ngày Chủ nhật sau K ngày | MÃ THỨ VÀ CHỦ NHẬT |
| DT103 | Số lượt bắt tay giữa các đội giao lưu | BẮT TAY KHÁC ĐỘI |
| DT104 | Đếm mã khóa thư viện năm ký tự | MÃ KHÓA CHẶT VÀ MỞ |
| DT105 | Đếm tam giác cân có chu vi trong đoạn | TAM GIÁC CÂN TRONG ĐOẠN |
| DT106 | Đếm tam giác nhọn, vuông và tù từ các que tính | TAM GIÁC NHỌN VUÔNG TÙ |
| DT107 | Số cách gieo N viên xúc xắc được tổng S | SỐ CÁCH XÚC XẮC TỔNG |
| DT108 | Đếm cặp bi cùng màu và khác màu | CẶP BI CÙNG VÀ KHÁC |
| DT109 | Đếm hình chữ nhật chứa và không chứa ô đặc biệt | HÌNH CHỨA Ô VÀ KHÔNG |
| DT110 | Chọn đội đại diện với tổ hợp lớn | TỔ HỢP CHẬP K |
| MP103 | Hành trình rô-bốt quay hướng trên mặt phẳng | HAI KHOẢNG VÀ SỐ BƯỚC |
| MP104 | Tích điểm đổi xu tại khu trò chơi | MÁY ĐÃ CHƠI VÀ XU |
| MP105 | Xếp chồng thùng hàng trong kho ngăn xếp | KHAY CÒN TỔNG KHỐI |
| MP106 | Trò chơi chuyền bóng loại vòng tròn | MÃ RỜI ĐẦU VÀ CUỐI |
| MP107 | Theo dõi viên bi dưới dãy chiếc cốc tráo chỗ | CUỐI BI VÀ LẦN ĐỔI |
| MP108 | Hai máy quét mã vạch song song tại bưu cục | THỜI XONG KIỆN HAI MÁY |
| MP109 | Thời điểm đầy bể nước theo chu kỳ bơm xả | PHÚT ĐẦU BỂ ĐỦ |
| MP110 | Rô-bốt lặp chương trình K lần trên lưới | KHOẢNG CUỐI VÀ TỌA CỰC |
| LH103 | Phân loại tam giác theo góc từ ba cạnh | LOẠI TAM GIÁC THEO GÓC |
| LH104 | Kiểm tra ba điểm thẳng hàng và diện tích kép | THẲNG HÀNG HOẶC DIỆN KÉP |
| LH105 | Khung chữ nhật nhỏ nhất bao trọn các điểm | RỘNG CAO CHU VI KHUNG |
| LH106 | Diện tích phần giao và phần hợp hai thảm hình chữ nhật | DIỆN GIAO VÀ HỢP THẢM |
| LH107 | Phân vùng điểm so với vùng phủ sóng hình tròn | ĐIỂM TRONG TRÊN NGOÀI TRÒN |
| LH108 | Lát sân gạch vuông lớn nhất và tính gạch viền | CẠNH GẠCH TỔNG SỐ VIỀN |
| LH109 | Thể tích vỏ và diện tích toàn phần hộp rỗng cỡ lớn | VỎ HỘP THỂ TÍCH DIỆN |
| LH110 | Đếm mọi hình vuông trên bàn cờ cỡ lớn | ĐẾM VUÔNG MỌI KÍCH CỠ |
| TU103 | Đổi vỏ chai và nắp chai lấy nước uống thưởng | TỔNG CHAI VỎ NẮP DƯ |
| TU104 | Ghép nhóm học sinh lên xe bốn chỗ | SỐ XE ÍT GHẾ TRỐNG |
| TU105 | Ghép cặp thẻ đỏ xanh tối ưu tổng lớn nhất | TỔNG CẶP LỚN VÀ NHỎ |
| TU106 | Đổi số tiền với ít đồng xu nhất | SỐ XU ĐỔI ÍT NHẤT |
| TU107 | Đoạn con liên tiếp có tổng lớn nhất và ngắn nhất | TỔNG ĐOẠN LỚN NGẮN NHẤT |
| TU108 | Chia túi kẹo cho hai nhóm chênh lệch nhỏ nhất | CHÊNH HAI TỔ NHỎ NHẤT |
| TU109 | Đặt K đèn đường sao cho khoảng cách nhỏ nhất lớn nhất | KHOẢNG ĐÈN NHỎ LỚN NHẤT |
| TU110 | Chỉnh độ cao lưỡi cưa thu đủ M mét gỗ | CAO CƯA THU ĐỦ GỖ |
| TT103 | Đếm tổng chữ số và chữ số 0 đánh số trang sách | CHỮ TRANG VÀ CHỮ KHÔNG |
| TT104 | Tìm hai số báo danh bị thất lạc trong dãy | HAI SỐ BÁO DANH THIẾU |
| TT105 | Sắp xếp danh sách số theo tổng chữ số | DÃY XẾP TỔNG CHỮ SỐ |
| TT106 | Đếm cặp phần tử có tổng bằng S | CẶP CHỈ SỐ TỔNG S |
| TT107 | Đếm đoạn con liên tiếp có tổng đúng bằng K | ĐẾM ĐOẠN TỔNG ĐÚNG K |
| TT108 | Truy vấn nhanh tổng các đoạn doanh thu | TỔNG TRUY VẤN VÀ CỰC |
| TT109 | Đổi số nguyên lớn sang hệ cơ số B | ĐỔI SANG HỆ CƠ SỐ |
| TT110 | Đếm chữ số 0 tận cùng và số mũ của 2 trong giai thừa | SỐ KHÔNG VÀ MŨ HAI |
| SH111 | Tìm bội gần nhất hai phía của số K | HAI BỘI KỀ VÀ KHOẢNG |
| SH112 | Thống kê ước nguyên tố phân biệt, tổng số mũ và ước nguyên tố lớn nhất | SỐ TỐ RIÊNG MŨ LỚN |
| SH113 | Phân loại số hoàn hảo, số thừa và số thiếu | LOẠI HOÀN HẢO THỪA THIẾU |
| SH114 | Đếm số nguyên tố và cặp nguyên tố sinh đôi trong đoạn | ĐẾM TỐ KÈM CẶP ĐÔI |
| SH115 | Phân tích phần chính phương và phần không chứa bình phương | TÁCH NHÂN TỬ BÌNH PHƯƠNG |
| SH116 | Đếm số nguyên tố cùng nhau với M trong đoạn lớn | ĐẾM SỐ NGUYÊN TỐ CÙNG |
| SH117 | Tổng số lượng ước và tổng mọi ước từ 1 đến N | HAI TỔNG ƯỚC ĐẾN N |
| SH118 | Đếm nghiệm nguyên không âm phương trình A*x + B*y = C | ĐẾM NGHIỆM KHÔNG ÂM |
| CS111 | Số đảo ngược, tổng đối xứng và hiệu tuyệt đối | SỐ ĐẢO TỔNG VÀ HIỆU |
| CS112 | Hành trình hằng số Kaprekar 6174 cho số bốn chữ số | BƯỚC HỘI TỤ KÈM ĐẦU |
| CS113 | Phân loại dáng điệu dãy chữ số của N | LOẠI DÃY CHỮ SỐ |
| CS114 | Chữ số xuất hiện nhiều nhất và ít nhất trong đoạn số | CHỮ SỐ DÀY VÀ THƯA |
| CS115 | Xóa K chữ số để nhận số lớn nhất và tổng chữ số của nó | SỐ LỚN VÀ TỔNG CHỮ |
| CS116 | Số đối xứng nhỏ nhất lớn hơn hẳn N | SỐ XUÔI NGƯỢC KẾ TIẾP |
| CS117 | Số lượng và tổng các số lặp cùng một chữ số trong đoạn lớn | LƯỢNG SỐ ĐỒNG CHỮ TỔNG |
| CS118 | Đếm số có độ dài chẵn và độ dài lẻ từ 1 đến N | ĐẾM ĐỘ DÀI CHẴN LẺ |
| XK111 | Chuẩn hóa họ tên học sinh từ bản nhập thô | CHUẨN HÓA XÂU HỌ TÊN |
| XK112 | Kiểm tra biểu thức ba loại dấu ngoặc hợp lệ | XÂU NGOẶC CÂN BẰNG |
| XK113 | Giải nén chuỗi ký tự mã hóa độ dài lặp | GIẢI NÉN ĐỘ DÀI LẶP |
| XK114 | Xâu con chung liên tiếp dài nhất và số vị trí đạt cực đại | ĐOẠN CHUNG DÀI VÀ SỐ |
| XK115 | Đảo thứ tự từ và đảo ngược các từ độ dài chẵn | ĐẢO TỪ CHẴN RỒI CÂU |
| XK116 | Ký tự thứ K trong xâu Fibonacci siêu dài | CHỮ GHÉP KÈM ĐỘ DÀI |
| XK117 | Đếm cặp vị trí a đứng trước b trong xâu lặp K lần | CẶP AB CỘNG CHỮ A |
| DL111 | Lọc trùng danh sách và thống kê phần tử duy nhất | SỐ RIÊNG TỔNG VÀ TRÙNG |
| DL112 | Đếm đỉnh núi, thung lũng và đoạn phẳng của địa hình | ĐỈNH THUNG LŨNG VÀ PHẲNG |
| DL113 | Đối chiếu giao và hiệu đối xứng của hai danh sách tăng dần | GIAO HIỆU HỢP HAI TẬP |
| DL114 | Cửa sổ trượt tổng lớn nhất và nhỏ nhất độ dài K | TỔNG SỔ LỚN NHỎ SỚM |
| DL115 | Đếm nhóm liên tiếp giống nhau và tìm nhóm dài nhất | SỐ CỤM DÀI VÀ GIÁ |
| DL116 | Tìm mã ứng viên chiếm quá bán bằng Boyer-Moore | MÃ QUÁ BÁN VÀ LẦN |
| DL117 | Điểm cắt cân bằng nhất chia dãy số lớn thành hai phần | ĐỘ CHÊNH CẮT SỚM NHẤT |
| DS111 | Dãy số Lucas và tổng các số hạng vị trí chẵn | HẠNG CUỐI VÀ TỔNG CHẴN |
| DS112 | Dãy số Recamán nhảy lùi nhảy tiến và số bước lùi | GIÁ CUỐI LỚN VÀ LÙI |
| DS113 | Thống kê chẵn lẻ và tổng dãy sinh tuyến tính | ĐẾM CHẴN LẺ TỔNG SINH |
| DS114 | Dãy con tăng chặt dài nhất và số điểm kết thúc cực đại | ĐỘ DÀI TĂNG SỐ ĐIỂM |
| DS115 | Đoạn liên tiếp ngắn nhất có tổng không nhỏ hơn S | ĐOẠN NGẮN TỔNG ĐỦ LỚN |
| DS116 | Số nguyên dương thứ K không chia hết cho A và B | THỨ K TRÁNH BỘI HAI |
| DS117 | Tổng lập phương, tổng bậc bốn và tổng bình phương số lẻ | BA TỔNG BẬC CAO LẺ |
| DS118 | Số hạng thứ N của dãy truy hồi bậc hai bằng ma trận | HẠNG TRUY HỒI BẬC HAI |
| CK111 | Trạng thái đèn tín hiệu ngã tư và thời gian đếm ngược | MÀU ĐÈN VÀ ĐẾM NGƯỢC |
| CK112 | Xoay vòng danh sách sang phải K bước và trích ba vị trí | BA Ô SAU XOAY PHẢI |
| CK113 | Chuyển động tiến lùi của kim giờ trên mặt đồng hồ | GIỜ DỪNG VÀ SỐ VÒNG |
| CK114 | Độ dài phần không tuần hoàn và chu kỳ của phân số 1/N | KHÔNG LẶP VÀ CHU KỲ |
| CK115 | Đếm thời điểm một, hai và ba vòi phun cùng hoạt động | GIÂY MỘT HAI BA VÒI |
| CK116 | Chữ số tận cùng của lũy thừa lớn và tổng lũy thừa | HAI CHỮ CUỐI LŨY THỪA |
| CK117 | Chia kho kẹo khổng lồ theo từng vòng tăng dần | SỐ VÒNG EM VÀ KẸO |
| CK118 | Hành trình đồ thị mũi tên có chu kỳ sau K bước | ĐỈNH DỪNG VÀ TỔNG ĐIỂM |
| TG111 | Giờ phản chiếu trên gương soi đồng hồ kim | GIỜ GƯƠNG VÀ LỆCH PHÚT |
| TG112 | Tổng thời gian và phiên làm việc dài nhất trong ngày | TỔNG PHÚT VÀ PHIÊN DÀI |
| TG113 | Đếm ngày Thứ Bảy và Chủ Nhật trong một tháng | NGÀY THÁNG VÀ CUỐI TUẦN |
| TG114 | Hai lần góc nhỏ và góc lớn giữa kim giờ và kim phút | GÓC KÉP NHỎ VÀ LỚN |
| TG115 | Lịch xuất bến đồng thời của hai tuyến xe buýt trong ngày | LẦN CHUNG VÀ PHÚT CUỐI |
| TG116 | Xác định thứ ngày mùng 1 tháng 1 và đếm Thứ Sáu ngày 13 | THỨ ĐẦU VÀ NGÀY NĂM |
| TG117 | Số lần kim giờ và kim phút trùng nhau, thẳng hàng và vuông góc | LẦN TRÙNG NGƯỢC VÀ VUÔNG |
| DT111 | Đếm cặp thẻ số có tổng chia hết cho K | CẶP TỔNG CHIA HẾT K |
| DT112 | Chọn đội trực nhật bốn bạn có đủ cả nam và nữ | SỐ CÁCH CHỌN ĐỦ GIỚI |
| DT113 | Đếm đường đi qua mê cung lưới có chướng ngại vật | ĐẾM ĐƯỜNG TRÁNH Ô CHẶN |
| DT114 | Đếm số cách sắp xếp chữ cái tạo xâu phân biệt | SỐ HOÁN VỊ PHÂN BIỆT |
| DT115 | Số cách phân tích N thành tổng các số không vượt quá K | CÁCH TÁCH KHÔNG QUÁ K |
| DT116 | Bài toán chia kẹo Euler có điều kiện và tự do | CHIA ĐỦ MỖI VÀ THẢ |
| DT117 | Đếm xâu nhị phân không có hai số 1 kề nhau và phần bù | SỐ XÂU SẠCH VÀ NHIỄU |
| MP111 | Tính điện năng tiêu thụ và biên độ tầng của thang máy | ĐIỆN NĂNG TẦNG CAO THẤP |
| MP112 | Đi tưới hàng chậu hoa và quay về lấy nước | BƯỚC TƯỚI VÀ LẦN QUAY |
| MP113 | Quả bóng nảy giảm dần độ cao theo phép chia nguyên | SỐ CHẠM ĐẤT VÀ ĐƯỜNG |
| MP114 | Thời gian hoàn tất mua vé trong hàng đợi quay vòng | THỜI ĐIỂM MUA XONG VÉ |
| MP115 | Mô phỏng đong nước qua lại giữa hai bình A và B | LÍT CUỐI VÀ LÍT ĐỔ |
| MP116 | Cuộc đua Rùa và Thỏ trên chặng đường siêu dài | MÃ THẮNG VÀ GIÂY ĐÍCH |
| MP117 | Thời gian ngắn nhất hai máy in hoàn thành N bản tài liệu | THỜI GIAN IN ĐỦ BẢN |
| MP118 | Vượt chặng trò chơi tuần hoàn với ngân sách năng lượng lớn | SỐ VÒNG VÀ TỔNG ĐIỂM |
| LH111 | Diện tích, chu vi và góc khoét lớn nhất của mảnh đất khuyết bốn góc | DIỆN CÒN GÓC KHOÉT CHU |
| LH112 | Diện tích và tổng chu vi các ô đất liền trên bản đồ lưới | DIỆN ĐẤT LIỀN VÀ BỜ |
| LH113 | Tổng hai đường chéo và đường viền ma trận vuông | BA TỔNG CHÉO VÀ VIỀN |
| LH114 | Số nước đi hợp lệ của quân Mã, quân Vua và quân Xe | SỐ NƯỚC MÃ VUA XE |
| LH115 | Số đường chéo và tổng góc trong của đa giác lồi N cạnh | CHÉO TAM GIÁC TỔNG GÓC |
| LH116 | Tra giá trị ô (r, c) trên bảng số xoắn lớp vô hạn | SỐ TẠI Ô XOẮN LỚP |
| LH117 | Số miền tối đa khi cắt bánh phẳng và cắt bánh không gian | MIỀN PHẲNG VÀ KHÔNG GIAN |
| LH118 | Khung chữ nhật chu vi nhỏ nhất chứa trọn N ô vuông đơn vị | VI KHUNG NHỎ VÀ DƯ |
| TU111 | Tăng ít nhất số đơn vị để dãy chiều cao tăng dần chặt | TỔNG TĂNG VÀ CAO CUỐI |
| TU112 | Số phòng sinh hoạt ít nhất để tổ chức đồng thời N câu lạc bộ | PHÒNG ÍT VÀ TỔNG BUỔI |
| TU113 | Chọn trạm xuất phát hoàn thành vòng chạy xe điện | TRẠM XUẤT PHÁT ĐIỆN DƯ |
| TU114 | Xếp ba-lô 0/1 đạt giá trị lớn nhất với ít món đồ nhất | TÚI GIÁ CAO ÍT MÓN |
| TU115 | Nối các đoạn dây thừng với tổng chi phí nhỏ nhất | TỔNG PHÍ NỐI DÂY ÍT |
| TU116 | Chia túi kẹo đều lớn nhất cho K em nhỏ | KẸO MỖI PHẦN LỚN NHẤT |
| TU117 | Số phép biến đổi ít nhất từ A lên B bằng cộng 1 hoặc nhân 2 | ÍT BƯỚC CỘNG HOẶC NHÂN |
| TT111 | Tính hóa đơn tiền điện bậc thang có thuế VAT | TIỀN ĐIỆN TRƯỚC SAU THUẾ |
| TT112 | Tính điểm chấm tranh sau khi loại điểm cao nhất và thấp nhất | TỔNG VÀ TRUNG BÌNH ĐIỂM |
| TT113 | Đổi tiền Việt Nam theo bộ chín mệnh giá chuẩn | SỐ TỜ VÀ LOẠI TIỀN |
| TT114 | Khoảng trống lớn nhất và nhỏ nhất giữa các xe đang đỗ | KHOẢNG KỀ LỚN VÀ NHỎ |
| TT115 | Quản lý kho sách qua các giao dịch nhập xuất | MƯỢN THÀNH CÔNG VÀ TỒN |
| TT116 | Xếp kiện hàng lớn vào container theo giới hạn tải trọng và thể tích | KIỆN MỖI THÙNG VÀ CUỐI |
| TT117 | Số năm gửi tiết kiệm lãi kép đạt mục tiêu lớn | NĂM ĐẠT VÀ SỐ DƯ |
| SH119 | Kiểm tra số lũy thừa nguyên tố p^k | LŨY THỪA MỘT NGUYÊN TỐ |
| SH120 | Cộng nhiều phân số và rút gọn tối giản | TỔNG PHÂN SỐ TỐI GIẢN |
| SH121 | Phân tích số chẵn theo giả thuyết Goldbach | CẶP TỔNG NGUYÊN TỐ NHỎ |
| SH122 | Đếm tổng số ước và tìm ước thứ K của N | SỐ ƯỚC VÀ THỨ K |
| SH123 | Tính hàm phi Euler và số lượng số có ước chung lớn hơn 1 | HÀM PHI VÀ PHẦN BÙ |
| SH124 | Biểu diễn số lớn thành tổng hai số chính phương | HAI BÌNH PHƯƠNG VÀ TỔNG |
| SH125 | Tổng các bội của A hoặc B trong đoạn số lớn | TỔNG BỘI A HOẶC B |
| CS119 | Kiểm tra số có chữ số chẵn lẻ xen kẽ nhau | CHỮ CHẴN LẺ XEN KẼ |
| CS120 | Thống kê chữ số phân biệt, chữ số lặp và chữ số lớn nhất | CHỮ KHÁC LẶP VÀ LỚN |
| CS121 | Đổi chỗ tối đa một cặp chữ số để được số lớn nhất và nhỏ nhất | LỚN NHỎ SAU MỘT ĐỔI |
| CS122 | Đếm và tính tổng các số Armstrong trong đoạn [L, R] | LƯỢNG SỐ TỰ MÃN TỔNG |
| CS123 | Phân tích chuỗi bit nhị phân của số nguyên lớn | BA CHỈ SỐ NHỊ PHÂN |
| CS124 | Đếm chính xác số lần xuất hiện chữ số D từ 1 đến N lớn | LẦN XUẤT HIỆN CHỮ D |
| CS125 | Tổng chữ số và tổng bình phương mọi chữ số từ 1 đến N lớn | TỔNG CHỮ VÀ BÌNH PHƯƠNG |
| XK118 | Kiểm tra hai xâu là đảo chữ (anagram) của nhau | HAI XÂU CÙNG TẦN SUẤT |
| XK119 | Thống kê nguyên âm, phụ âm và chuỗi nguyên âm dài nhất | NGUYÊN ÂM DÀI VÀ PHỤ |
| XK120 | Kiểm tra độ phủ bảng chữ cái (pangram) của câu văn | PHỦ CHỮ VÀ TẦN CAO |
| XK121 | Tìm tiền tố chung dài nhất của danh sách từ | TIỀN TỐ CHUNG DÀI NHẤT |
| XK122 | Đếm mọi xâu con đối xứng và tìm xâu đối xứng dài nhất | SỐ ĐOẠN ĐỐI XỨNG DÀI |
| XK123 | Khoảng cách chỉnh sửa ít thao tác nhất giữa hai từ | SỐ THAO TÁC SỬA XÂU |
| XK124 | Ký tự thứ K trong dãy gấp giấy nhị phân bậc N | CHỮ GẤP VÀ ĐỘ DÀI |
| XK125 | Đếm và tính tổng các số nguyên trích xuất từ xâu lặp K lần | LƯỢNG SỐ VÀ TỔNG XÂU |
| DL118 | Thống kê số lượng và tổng các điểm trên dưới mức trung bình | TRÊN DƯỚI TRUNG BÌNH CỘNG |
| DL119 | Dồn các phần tử 0 về cuối mảng giữ nguyên thứ tự | DỒN KHÔNG RỒI TỔNG LẺ |
| DL120 | Tìm vị trí cân bằng có tổng bên trái bằng tổng bên phải | ĐIỂM CÂN VÀ VỊ ĐẦU |
| DL121 | Đếm số cặp nghịch thế trong dãy bằng cây chỉ số nhị phân | ĐẾM CẶP NGHỊCH THẾ |
| DL122 | Phần tử lớn hơn gần nhất bên phải bằng ngăn xếp đơn điệu | CAO PHẢI VÀ TỔNG KHOẢNG |
| DL123 | Tích hai số lớn nhất, hai số nhỏ nhất và ba số lớn nhất | BA TÍCH CỰC CỦA MẢNG |
| DL124 | Đoạn con liên tiếp dài nhất có tổng chia hết cho K | ĐOẠN CHIA HẾT DÀI SỚM |
| DL125 | Độ chênh lệch nhỏ nhất, số cặp đạt nó và biên độ toàn dãy | KHOẢNG NHỎ SỐ CẶP BIÊN |
| DS119 | Số tam giác, số tứ diện và kiểm tra số tam giác | TAM GIÁC TỨ DIỆN CỜ |
| DS120 | Chia dãy thành các khối liên tiếp cỡ K và tìm tổng cực trị | SỐ KHỐI TỔNG LỚN NHỎ |
| DS121 | Đoạn liên tiếp tăng chặt có tổng lớn nhất | TỔNG ĐOẠN TĂNG CHẶT DÀI |
| DS122 | Dãy đọc số Look-and-Say thứ N và tần suất chữ số | DÀI XÂU CHỮ MỘT HAI |
| DS123 | Phân tích biểu diễn hệ cơ số 3 của số nguyên siêu lớn | BỐN SỐ LIỆU CƠ BA |
| DS124 | Tổng dãy cộng nhân cơ số 2 và cơ số 3 đến N lớn | TỔNG CỘNG NHÂN HAI BA |
| DS125 | Đếm số chính phương, số lập phương và hợp của chúng đến N | ĐẾM VUÔNG LẬP VÀ HỢP |
| CK119 | Di chuyển theo cung ngắn nhất qua các trạm trên vòng tròn | QUÃNG NGẮN VÀ CHẶNG THUẬN |
| CK120 | Đối chiếu hai dải đèn LED lặp tuần hoàn trong T nhịp | NHỊP TRÙNG MÀU VÀ KHÁC |
| CK121 | Vị trí và số lần nảy tường của viên bi chạy qua lại | VỊ BI CUỐI SỐ CHẠM |
| CK122 | Chữ số thập phân thứ K và thứ K+1 của phân số A/B | HAI CHỮ THẬP PHÂN KỀ |
| CK123 | Con lắc trượt trên đoạn thẳng dài cỡ lớn có vị trí xuất phát bất kỳ | TỌA CUỐI CHẠM HAI ĐẦU |
| CK124 | Chu kỳ Pisano của dãy Fibonacci theo modulo M | CHU KỲ DƯ SỐ HẠNG |
| CK125 | Xác định vị trí tuyến xe buýt vòng tròn sau T giây lớn | VÒNG CHẶNG VÀ GIÂY CÒN |
| TG118 | Cộng K giây vào đồng hồ và đếm số lần qua nửa đêm | GIỜ KẾT THÚC VÀ NGÀY |
| TG119 | Tìm mốc sớm nhất, muộn nhất và biên độ thời gian trong ngày | MỐC SỚM MUỘN VÀ KHOẢNG |
| TG120 | Tính tuổi tròn năm và số tháng lẻ chính xác theo ngày sinh | TUỔI TRÒN VÀ THÁNG LẺ |
| TG121 | Thứ tự ngày trong năm, số ngày còn lại và tuần thứ mấy | BA CHỈ SỐ NGÀY NĂM |
| TG122 | Xác định ngày lịch dương sau đúng K ngày | NGÀY DƯƠNG SAU ĐÚNG K |
| TG123 | Thời gian trùng ca, tổng phủ và làm riêng của hai nhân viên | PHÚT GIAO HỢP VÀ RIÊNG |
| TG124 | Đếm thời điểm đối xứng trên đồng hồ số 24 giờ cỡ lớn | SỐ LẦN GIỜ XUÔI NGƯỢC |
| TG125 | Đếm sinh nhật đúng ngày 29/02 và tìm năm nhuận kế tiếp | LẦN NHUẬN VÀ NĂM KẾ |
| DT118 | Chọn ba quả bóng đủ ba màu hoặc cùng một màu | CÁCH ĐỦ BA MÀU CÙNG |
| DT119 | Đếm bộ ba thẻ số có tổng chẵn và tổng lẻ | BỘ BA CHẴN LẺ TỔNG |
| DT120 | Nguyên lý Dirichlet rút bóng đảm bảo điều kiện màu sắc | RÚT CHẮC CÙNG MÀU ĐỦ |
| DT121 | Đếm hình chữ nhật có cả bốn góc đều là ô số 1 | ĐẾM CHỮ NHẬT GÓC SÁNG |
| DT122 | Số hoán vị mất thứ tự hoàn toàn (Derangement) | SỐ HOÁN VỊ KHÔNG ĐIỂM |
| DT123 | Chia N học sinh vào K nhóm không rỗng (Số Stirling loại 2) | SỐ CÁCH CHIA K ĐỘI |
| DT124 | Tô màu băng giấy thẳng và vòng tròn khép kín với K màu | CÁCH TÔ DẢI VÀ VÒNG |
| DT125 | Đếm tập con cỡ chẵn, cỡ lẻ và tổng kích thước mọi tập con | TẬP CON CHẴN LẺ TỔNG |
| MP119 | Rô-bốt lau sàn di chuyển trên hành lang có hai vách chặn | QUÃNG ĐI VÀ HAI VÁCH |
| MP120 | Trò chơi rút thẻ hai đầu giữa An và Bình | ĐIỂM NGƯỜI TRƯỚC VÀ SAU |
| MP121 | Đảo trạng thái dãy bóng đèn theo đoạn bằng mảng hiệu | BÓNG BẬT VÀ BÓNG ĐỔI |
| MP122 | Quầy bán bánh trả tiền thừa đúng mệnh giá | KHÁCH THÀNH CÔNG VÀ KÉT |
| MP123 | Nuôi cấy vi khuẩn nhân đôi mỗi đêm đến đúng N tế bào | SỐ MỘT ƯỚC HAI BIT |
| MP124 | Xe tự hành vận chuyển khối hàng khổng lồ giữa cảng và kho | CHUYẾN ĐƯỜNG VÀ HÀNG CUỐI |
| MP125 | Mô phỏng nhiệt độ lò nung theo chu kỳ gia nhiệt và làm mát | NHIỆT PHÚT K VÀ ĐỈNH |
| LH119 | Cắt tấm bảng chữ nhật bằng H đường ngang và V đường dọc | MẢNH CẮT DÀI VÀ GIAO |
| LH120 | Đếm ô đen, ô trắng và ô đen viền ngoài trên bàn cờ M x N | Ô ĐEN TRẮNG VÀ VIỀN |
| LH121 | Tính hai lần diện tích đa giác đơn bằng công thức dây giày | HAI LẦN DIỆN ĐA GIÁC |
| LH122 | Truy vấn nhanh tổng hình chữ nhật con trên bảng số 2D | TỔNG Ô VÙNG VÀ CỰC |
| LH123 | Đếm ô vuông bị đường chéo hình chữ nhật cắt qua | GẠCH CẮT ĐIỂM VÀ NGUYÊN |
| LH124 | Xếp kim tự tháp đáy vuông cao nhất từ N quả cầu lớn | CAO THÁP CẦU DÙNG DƯ |
| LH125 | Tổng khoảng cách mọi cặp điểm trên đường thẳng | TỔNG KHOẢNG MỌI CẶP ĐIỂM |
| TU118 | Phát bánh thưởng làm hài lòng nhiều em nhỏ nhất | EM HÀI LÒNG BÁNH DƯ |
| TU119 | Bể chứa nước lớn nhất tạo bởi hai vách ngăn | DUNG TÍCH LỚN KHOẢNG NGẮN |
| TU120 | Mua vé tàu điện tiết kiệm nhất bằng vé lẻ và vé gói | TIỀN VÉ ÍT SỐ GÓI |
| TU121 | Số bước nhảy ít nhất để tới đích cuối hàng | ÍT BƯỚC NHẢY TỚI ĐÍCH |
| TU122 | Chọn đội đông nhất có chênh lệch trình độ không quá D | ĐÔNG NHẤT VÀ MỨC THẤP |
| TU123 | Đường đi thu hoạch nhiều điểm thưởng nhất trên lưới số | TỔNG ĐƯỜNG LỚN NHẤT LƯỚI |
| TU124 | Số nhỏ thứ K trong bảng cửu chương cỡ lớn M x N | NHỎ THỨ K BẢNG NHÂN |
| TU125 | Nâng hàng rào đạt độ cao tối thiểu lớn nhất với B viên gạch | HÀNG RÀO CAO ĐỀU NHẤT |
| TT118 | Tính cước xe taxi bốn bậc theo quãng đường di chuyển | CƯỚC TAXI BỐN BẬC |
| TT119 | Tính giỏ hàng nhà sách áp dụng chiết khấu thành viên | TIỀN GỐC GIẢM VÀ TRẢ |
| TT120 | Pha chế nước cam theo tỷ lệ ba nguyên liệu và tính phần dư | SỐ LY TỐI ĐA DƯ |
| TT121 | Thống kê bốn mức xếp loại học lực theo điểm có hệ số | BỐN MỨC HỌC LỰC |
| TT122 | So sánh số phòng thi khi chia riêng từng lớp và ghép chung | PHÒNG RIÊNG GỘP VÀ CHÊNH |
| TT123 | Tổng hợp doanh số và tìm mặt hàng bán chạy nhất | MÃ CHẠY NHẤT VÀ LOẠI |
| TT124 | Chọn chiều lát phiến đá chữ nhật tiết kiệm nhất cho quảng trường lớn | SỐ PHIẾN ÍT VÀ CHÊNH |
| TT125 | Tổng thu nhập và tiền tiết kiệm qua K năm tăng bậc lương | TỔNG THU NHẬP TIẾT KIỆM |

