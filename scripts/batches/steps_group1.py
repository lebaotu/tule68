# -*- coding: utf-8 -*-
"""
Lời giải từng bước (STEPS) cho 125 bài thuộc nhóm 1
(batch_01a, batch_01b, batch_02a, batch_02b, batch_02c)
và mã nguồn đã bổ sung chú thích tiếng Việt (COMMENTED_SOLUTIONS)
cho các bài chưa có chú thích # (25 bài trong batch_02c).
"""

STEPS = {
    # ==================== batch_01a (25 bài) ====================
    "SH001": [
        "Đọc ba số nguyên dương A, B, C là số quả xoài, ổi và mận.",
        "Tìm ước chung lớn nhất của A và B bằng thuật toán Euclid (chia lấy dư liên tiếp), sau đó tiếp tục tìm ước chung lớn nhất của kết quả với C để được số túi nhiều nhất.",
        "Chia nguyên A, B, C cho số túi để tính số quả mỗi loại trong từng túi và in cả 4 số trên một dòng.",
    ],
    "SH002": [
        "Đọc số tự nhiên N từ đầu vào.",
        "Nhận xét rằng tổng hai số tự nhiên lẻ khác nhau luôn là số chẵn và nhỏ nhất bằng 1 + 3 = 4.",
        "Kiểm tra điều kiện N >= 4 và N chia hết cho 2; nếu đúng thì in YES, ngược lại in NO.",
    ],
    "SH003": [
        "Đọc tổng số học sinh N và khởi tạo biến đếm bằng 0.",
        "Duyệt số hàng i tăng dần từ 1 chừng nào i * i < N để bảo đảm số hàng i luôn nhỏ hơn số cột N // i.",
        "Mỗi khi N chia hết cho i thì tăng biến đếm thêm 1, cuối cùng in ra tổng số cách xếp.",
    ],
    "SH004": [
        "Đọc hai đầu đoạn L, R cùng hai số nguyên dương A, B.",
        "Tìm ước chung lớn nhất của A và B bằng thuật toán Euclid để tính bội chung nhỏ nhất BCNN = (A // UCLN) * B.",
        "Tính số bội của A, số bội của B và số bội của BCNN trong đoạn [L, R] bằng công thức R // d - (L - 1) // d.",
        "Áp dụng nguyên lý bù trừ lấy số bội của A cộng số bội của B rồi trừ đi số bội chung của cả hai và in kết quả.",
    ],
    "SH005": [
        "Đọc hai số nguyên dương L và R biểu diễn hai đầu đoạn cần xét.",
        "Dùng tìm kiếm nhị phân tìm số nguyên lớn nhất can_r sao cho can_r * can_r <= R (số lượng số chính phương từ 1 đến R).",
        "Dùng tìm kiếm nhị phân tương tự tìm số nguyên lớn nhất can_truoc sao cho can_truoc * can_truoc <= L - 1.",
        "In ra hiệu can_r - can_truoc là số lượng số chính phương nằm trong đoạn [L, R].",
    ],
    "CS001": [
        "Đọc số N dưới dạng xâu ký tự để dễ duyệt từng chữ số và khởi tạo tổng số bước bằng 0.",
        "Với mỗi chữ số cs, tính khoảng cách tới 4 là abs(cs - 4) và tới 8 là abs(cs - 8).",
        "Cộng giá trị nhỏ hơn giữa hai khoảng cách vào tổng số bước rồi in kết quả sau khi duyệt hết xâu.",
    ],
    "CS002": [
        "Đọc số N dưới dạng xâu ký tự và đặt biến cờ hop_le = True.",
        "Duyệt từng cặp hai chữ số đứng liền kề nhau và tính giá trị tuyệt đối hiệu của chúng.",
        "Nếu có bất kỳ cặp nào có hiệu khác 1 thì gán hop_le = False.",
        "Sau vòng lặp, in YES nếu hop_le vẫn đúng, ngược lại in NO.",
    ],
    "CS003": [
        "Đọc số nguyên dương N và khởi tạo hai biến tong_chan = 0, tong_le = 0.",
        "Lặp chừng nào N > 0: tách chữ số hàng đơn vị cs = N % 10 rồi bỏ chữ số cuối bằng N = N // 10.",
        "Nếu cs chia hết cho 2 thì cộng vào tong_chan, ngược lại cộng vào tong_le; cuối cùng in hai tổng trên một dòng.",
    ],
    "CS004": [
        "Đọc tổng số lượt in chữ số K và bắt đầu xét nhóm số có độ dài 1 chữ số (gồm 9 số).",
        "Lặp qua từng nhóm độ dài 1, 2, 3...: nếu K lớn hơn tổng lượt chữ số của cả nhóm thì trừ đi, cộng số lượng vào da_dem rồi chuyển sang nhóm dài hơn.",
        "Khi dừng lại, kiểm tra xem phần K còn dư có chia hết cho độ dài chữ số hiện tại không.",
        "Nếu chia hết thì in da_dem + K // do_dai, ngược lại in 0.",
    ],
    "CS005": [
        "Đọc số nguyên dương N và khởi tạo biến đếm số bước bằng 0.",
        "Lặp chừng nào N >= 10: tách từng chữ số của N để tính tổng các chữ số rồi gán tổng đó lại cho N.",
        "Mỗi lần thay thế như vậy tăng biến đếm thêm 1, khi N chỉ còn một chữ số thì dừng và in số bước.",
    ],
    "DS001": [
        "Đọc vị trí N cần tìm trong dãy số bậc thang.",
        "Nhận xét số hạng thứ N bằng 2 + 3 + 4 + ... + (N + 1), rút gọn thành công thức N * (N + 3) // 2.",
        "Tính trực tiếp giá trị biểu thức bằng phép chia nguyên và in kết quả.",
    ],
    "DS002": [
        "Đọc số hạng đầu A, vị trí N và đặt số bước còn lại là con_lai = N - 1.",
        "Thực hiện từng bước cộng thêm chữ số tận cùng vào A cho tới khi hết bước hoặc tận cùng đạt 0 hay 2.",
        "Nếu tận cùng là 2 và còn từ 4 bước trở lên, gộp từng chu kỳ 4 bước (tăng đúng 20) bằng phép chia nguyên và chia lấy dư cho 4.",
        "Thực hiện nốt vài bước dư còn lại (nếu tận cùng khác 0) rồi in ra giá trị cuối cùng của A.",
    ],
    "DS003": [
        "Đọc số nguyên dương N.",
        "Tính số lượng số lẻ là so_le = (N + 1) // 2 và tổng các số lẻ bằng so_le * so_le.",
        "Tính số lượng số chẵn là so_chan = N // 2 và tổng các số chẵn bằng so_chan * (so_chan + 1), rồi in cả hai tổng trên một dòng.",
    ],
    "DS004": [
        "Đọc vị trí N cần tìm.",
        "Vì bội chung nhỏ nhất của 4, 5 và 6 là 60, tạo danh sách các số từ 1 đến 60 không chia hết cho 4, 5 và 6.",
        "Dùng phép chia nguyên và chia lấy dư (N - 1) cho số phần tử của danh sách để xác định nhóm 60 và vị trí trong nhóm.",
        "Tính và in kết quả bằng nhom * 60 + hop_le[vi_tri].",
    ],
    "CK001": [
        "Đọc thời lượng ba màu đèn G, Y, R và thời điểm T.",
        "Tính độ dài một chu kỳ chu_ky = G + Y + R và quy T về vị trí trong chu kỳ bằng (T - 1) % chu_ky + 1.",
        "So sánh vị trí đó với G và G + Y để in ra màu đèn tương ứng là XANH, VANG hoặc DO.",
    ],
    "CK002": [
        "Đọc số ô M và số lượt nhảy K, đồng thời tạo mảng đánh dấu thời điểm lần đầu ghé mỗi ô và danh sách lưu hành trình.",
        "Mô phỏng bước nhảy từ ô 1 theo công thức (o + o - 1) % M + 1 cho đến khi đủ K bước hoặc gặp lại một ô đã từng đi qua.",
        "Nếu đã đi đủ K bước thì in ngay ô hiện tại.",
        "Nếu gặp chu kỳ lặp, tính độ dài chu kỳ và dùng phép chia lấy dư để tra trực tiếp ô đích trong danh sách hành trình.",
    ],
    "CK003": [
        "Đọc xâu mẫu S, vị trí bắt đầu P và số ký tự cần lấy K.",
        "Duyệt i từ 0 đến K - 1, với mỗi bước tính chỉ số lặp trong xâu mẫu là (P - 1 + i) % len(S).",
        "Ghép lần lượt các ký tự tương ứng vào xâu kết quả rồi in ra màn hình.",
    ],
    "CK004": [
        "Đọc số vạch M và bước thứ N.",
        "Nhận xét một chu kỳ dao động trọn vẹn từ 1 lên M rồi lùi về 2 gồm đúng 2 * M - 2 bước, nên tính du = (N - 1) % (2 * M - 2).",
        "Nếu du < M thì con lắc đang ở chiều đi lên nên in du + 1, ngược lại đang đi xuống nên in 2 * M - 1 - du.",
    ],
    "XK001": [
        "Đọc xâu mật khẩu S và khởi tạo ba biến đếm chữ hoa, chữ thường, chữ số đều bằng 0.",
        "Duyệt từng ký tự trong S và kiểm tra khoảng 'A'..'Z', 'a'..'z', '0'..'9' để tăng biến đếm tương ứng.",
        "In ba số đếm thu được trên cùng một dòng.",
    ],
    "XK002": [
        "Đọc xâu S, duyệt từng ký tự để vừa nối mọi chữ số vào xâu ghep, vừa tích lũy từng cụm số liên tiếp để cộng vào tổng.",
        "Sau khi kết thúc vòng lặp, cộng nốt cụm số cuối cùng đang đọc dở (nếu có) vào tổng.",
        "Duyệt xâu ghep tìm vị trí cuối cùng xuất hiện chữ số '0' hoặc '5' để cắt lấy tiền tố lớn nhất chia hết cho 5.",
        "In ra 3 dòng: xâu ghep, tiền tố tìm được (hoặc KHONG nếu không có) và tổng các cụm số.",
    ],
    "XK003": [
        "Đọc khóa dịch K và xâu S, đồng thời rút gọn số bước dịch thực tế thành buoc = K % 26.",
        "Duyệt từng ký tự trong S: nếu là chữ cái in hoa từ 'A' đến 'Z' thì đổi sang chỉ số 0..25, cộng buoc rồi chia lấy dư 26 và đổi lại thành ký tự.",
        "Giữ nguyên các ký tự không phải chữ in hoa (như dấu cách), ghép thành xâu kết quả và in ra.",
    ],
    "XK004": [
        "Đọc số đoạn K và xâu chữ thường S.",
        "Dùng mảng 26 phần tử để đếm số lần xuất hiện của từng chữ cái từ 'a' đến 'z' trong xâu S.",
        "Kiểm tra xem tần suất của mọi chữ cái có đều chia hết cho K hay không; nếu đúng thì in YES, ngược lại in NO.",
    ],
    "TG001": [
        "Đọc thứ ban đầu S (từ 2 đến 8) và số ngày cộng thêm N.",
        "Đưa S về chỉ số 0..6 bằng S - 2, cộng thêm N, lấy phần dư khi chia cho 7 rồi cộng lại 2 để được thứ mới.",
        "Nếu kết quả bằng 8 thì in CHU NHAT, ngược lại in THU kèm theo con số tương ứng.",
    ],
    "TG002": [
        "Đọc giờ H, phút M và số phút cộng thêm K.",
        "Quy đổi toàn bộ về tổng số phút rồi chia lấy dư cho 1440 (số phút trong một ngày 24 giờ).",
        "Lấy thương chia 60 làm giờ mới và phần dư chia 60 làm phút mới rồi in trên một dòng.",
    ],
    "TG003": [
        "Đọc tổng số giây T.",
        "Lấy T chia nguyên cho 86400 để ra số ngày và lấy phần dư để tính tiếp.",
        "Tiếp tục chia nguyên phần dư cho 3600 để ra số giờ, rồi chia phần dư còn lại cho 60 để ra số phút và số giây.",
        "In lần lượt bốn kết quả ngày, giờ, phút, giây trên bốn dòng riêng biệt.",
    ],

    # ==================== batch_01b (25 bài) ====================
    "TG004": [
        "Đọc hai mốc thời gian h1:m1 và h2:m2 rồi quy đổi cả hai về tổng số phút tính từ 00:00.",
        "Duyệt từng phút từ mốc bắt đầu đến mốc kết thúc, tách ngược lại thành giờ và phút.",
        "Kiểm tra điều kiện chữ số hàng chục của giờ bằng hàng đơn vị của phút và hàng đơn vị của giờ bằng hàng chục của phút để tăng biến đếm, rồi in kết quả.",
    ],
    "DL001": [
        "Đọc số lượng học sinh N và danh sách N điểm số.",
        "Khởi tạo điểm lớn nhất và nhỏ nhất bằng phần tử đầu tiên, rồi duyệt cả danh sách để cập nhật hai giá trị này.",
        "Duyệt lại danh sách để đếm số phần tử bằng đúng điểm lớn nhất và in ra cả ba số trên một dòng.",
    ],
    "DL002": [
        "Đọc số lượng N và sắp xếp danh sách chiều cao theo thứ tự tăng dần.",
        "Nhận xét rằng sau khi sắp xếp, cặp hai phần tử chênh lệch ít nhất luôn đứng liền kề nhau.",
        "Duyệt hiệu của mọi cặp phần tử kề nhau a[i] - a[i - 1] để tìm và in ra độ chênh lệch nhỏ nhất.",
    ],
    "DL003": [
        "Đọc số lượng N và danh sách mã thẻ, sau đó dùng từ điển để đếm số lần xuất hiện của từng mã.",
        "Khởi tạo đáp án tốt nhất từ mã đầu tiên rồi duyệt tất cả các mã có trong từ điển.",
        "Cập nhật đáp án khi gặp mã có tần suất lớn hơn, hoặc có tần suất bằng nhau nhưng giá trị mã nhỏ hơn.",
        "In mã thẻ tìm được ở dòng đầu và số lần xuất hiện ở dòng thứ hai.",
    ],
    "DL004": [
        "Đọc số lượng N, danh sách chỉ số sức khỏe và tính trước tổng toàn bộ danh sách.",
        "Duyệt từng vị trí đặt vạch chia từ 0 đến N - 2, cộng dồn tong_trai và suy ra tong_phai = tong_het - tong_trai.",
        "Tính tích tong_trai * tong_phai ở mỗi vị trí để cập nhật giá trị lớn nhất rồi in kết quả.",
    ],
    "DT001": [
        "Đọc danh sách số tiền của 4 bạn và giá món quà P.",
        "Dùng hai vòng lặp lồng nhau duyệt tất cả 6 cặp hai bạn khác nhau (i < j).",
        "Mỗi khi tổng tiền của cặp đạt từ P trở lên thì tăng biến đếm thêm 1, cuối cùng in số cặp hợp lệ.",
    ],
    "DT002": [
        "Đọc số chữ số M và tổng mục tiêu S, xác định khoảng duyệt từ 10^(M - 1) đến 10^M - 1.",
        "Với mỗi số trong khoảng, tách từng chữ số bằng phép chia lấy dư và chia nguyên cho 10 để tính tổng chữ số.",
        "Nếu tổng chữ số bằng đúng S thì tăng biến đếm thêm 1, cuối cùng in tổng số đếm được.",
    ],
    "DT003": [
        "Đọc số thanh gỗ N và sắp xếp danh sách độ dài theo thứ tự tăng dần.",
        "Duyệt hai chỉ số i < j làm hai cạnh ngắn hơn và tính tổng a[i] + a[j].",
        "Duyệt k từ j + 1 trở đi: nếu a[i] + a[j] > a[k] thì tăng biến đếm, ngược lại dừng sớm vòng lặp k vì các thanh sau còn dài hơn.",
        "In ra tổng số bộ ba ghép được thành tam giác.",
    ],
    "DT004": [
        "Đọc N và K, tính thương thuong = N // K và số dư du = N % K để biết nhanh số lượng số có mỗi số dư từ 0 đến K - 1.",
        "Tính số cặp gồm hai số cùng chia hết cho K bằng c0 * (c0 - 1) // 2.",
        "Duyệt số dư d từ 1 đến (K - 1) // 2, lấy số phần tử dư d nhân với số phần tử dư K - d rồi cộng vào kết quả.",
        "Nếu K chẵn, cộng thêm số cặp chọn từ các số cùng dư K // 2, sau đó in tổng số cặp.",
    ],
    "MP001": [
        "Đọc chiều dài dốc H, quãng leo ban ngày A và quãng trượt ban đêm B.",
        "Nếu A >= H thì robot chạm đỉnh ngay trong ngày đầu tiên nên kết quả là 1.",
        "Ngược lại, trước ngày cuối cần lên ít nhất H - A mét với mỗi chu kỳ tiến A - B mét, nên tính số ngày bằng (H - A + A - B - 1) // (A - B) + 1 và in ra.",
    ],
    "MP002": [
        "Đọc số kẹo N, số bạn K và khởi tạo danh sách K phần tử bằng 0 để lưu kẹo của từng bạn.",
        "Lặp theo số lượt tăng dần từ 1 chừng nào số kẹo còn lại đủ cho lượt hiện tại: cộng số kẹo lượt đó cho bạn ở vị trí (luot - 1) % K và trừ số kẹo còn lại.",
        "In danh sách số kẹo từng bạn nhận được trên dòng đầu và số kẹo còn thừa ở dòng thứ hai.",
    ],
    "MP003": [
        "Đọc số luống N, số vòi K và danh sách vị trí đặt vòi tăng dần.",
        "Tính thời gian tưới tới đầu trái là x[0] và đầu phải là N - x[K - 1] + 1, lấy giá trị lớn hơn làm mốc ban đầu.",
        "Duyệt từng cặp hai vòi liên tiếp để tính thời gian tưới phủ đoạn giữa là (x[i] - x[i - 1]) // 2 + 1 và cập nhật giá trị lớn nhất.",
        "In thời gian lớn nhất tìm được.",
    ],
    "MP004": [
        "Đọc N và vị trí K, tính số lượng phần tử nhóm 1 là g1 = N // 5 và nhóm 2 là g2 = N // 3 - N // 15.",
        "Nếu K <= g1 thì phần tử nằm ở nhóm 1 tăng dần nên có giá trị bằng K * 5.",
        "Nếu K thuộc nhóm 2 giảm dần, đảo ngược về thứ tự tăng dần m rồi quy đổi theo từng khối 15 (mỗi khối có 4 bội của 3 không chia hết cho 5).",
        "Nếu K thuộc nhóm 3 tăng dần, tính vị trí trong nhóm rồi quy đổi theo từng khối 15 (mỗi khối gồm 8 số dư hợp lệ) và in đáp án.",
    ],
    "LH001": [
        "Đọc số hàng ban đầu A, số cột B và số hàng lát thêm N.",
        "Tính tổng số hàng mới tong_hang = A + N và tổng số viên gạch bằng tong_hang * B.",
        "Tính số viên gạch ở đường viền ngoài cùng bằng 2 * (tong_hang + B) - 4 rồi in cả hai số trên một dòng.",
    ],
    "LH002": [
        "Đọc kích thước bảng vuông N và tọa độ hai ô (a, b), (x, y).",
        "Đếm số hàng phân biệt được tô (1 nếu a == x, ngược lại 2) và số cột phân biệt được tô (1 nếu b == y, ngược lại 2).",
        "Áp dụng công thức bù trừ so_hang * N + so_cot * N - so_hang * so_cot để tránh đếm trùng ô giao nhau rồi in kết quả.",
    ],
    "LH003": [
        "Đọc tọa độ góc dưới trái và góc trên phải của hai tấm thảm hình chữ nhật.",
        "Tính chiều rộng phần giao bằng min(x2, x4) - max(x1, x3) và chiều cao phần giao bằng min(y2, y4) - max(y1, y3).",
        "Nếu cả chiều rộng và chiều cao phần giao đều dương thì in YES, ngược lại in NO.",
    ],
    "LH004": [
        "Đọc kích thước bảng đèn gồm M hàng và N cột.",
        "Tính số hàng lẻ, hàng chẵn, cột lẻ và cột chẵn bằng phép chia nguyên cho 2.",
        "Nhận xét bóng giữ màu Xanh khi bị đổi màu 0 lần (hàng chẵn, cột lẻ) hoặc 2 lần (hàng lẻ, cột chẵn), từ đó suy ra số bóng Đỏ là M * N - xanh và in hai dòng kết quả.",
    ],
    "TU001": [
        "Đọc số tiền N và giá tiền P1, P2, P3 của hộp 30 cái, hộp 5 cái và bánh lẻ.",
        "Ưu tiên mua tối đa hộp lớn bằng phép chia nguyên N // P1 rồi lấy tiền dư tiếp tục mua hộp nhỏ và bánh lẻ.",
        "Cộng tổng số bánh mua được từ cả ba loại và in ra màn hình.",
    ],
    "TU002": [
        "Đọc số học sinh N, tải trọng tối đa W và sắp xếp danh sách cân nặng theo thứ tự tăng dần.",
        "Dùng hai con trỏ trai ở đầu danh sách (nhẹ nhất) và phai ở cuối danh sách (nặng nhất).",
        "Ở mỗi lượt xếp một thuyền, nếu ghép được hai bạn a[trai] + a[phai] <= W thì tăng trai thêm 1, sau đó luôn giảm phai đi 1 và tăng số thuyền thêm 1.",
        "Khi hai con trỏ vượt qua nhau thì dừng và in ra tổng số thuyền ít nhất.",
    ],
    "TU003": [
        "Đọc số tiền N nghìn đồng.",
        "Ưu tiên đổi tối đa số tờ 50 nghìn bằng N // 50, sau đó lấy phần dư N % 50 để đổi tiếp sang tờ 20 nghìn.",
        "Chia phần dư cuối cùng cho 10 để được số tờ 10 nghìn rồi in cả ba số lượng trên một dòng.",
    ],
    "TU004": [
        "Đọc số sách của ba chồng, sắp xếp tăng dần và tính tổng cùng thương q = tong // 3, số dư r = tong % 3.",
        "Xác định trạng thái cân bằng mục tiêu tăng dần cho ba chồng gồm r chồng có q + 1 quyển và các chồng còn lại có q quyển.",
        "Tính tổng giá trị tuyệt đối độ lệch giữa mỗi chồng với mục tiêu tương ứng rồi chia đôi (vì mỗi bước giảm 1 ở một chồng và tăng 1 ở chồng khác) để in số bước ít nhất.",
    ],
    "TT001": [
        "Đọc lượng nước S và ba mức giá bậc thang G1, G2, G3.",
        "Chia ba trường hợp: S <= 50 tính theo G1; 50 < S <= 100 tính 50 khối đầu theo G1 và phần vượt theo G2; S > 100 tính thêm phần vượt 100 theo G3.",
        "In ra tổng số tiền nước phải trả.",
    ],
    "TT002": [
        "Đọc tổng số vở cần mang về N và mức khuyến mãi K.",
        "Nhận xét cứ mỗi nhóm K + 1 quyển thì có đúng 1 quyển được tặng, nên số quyển được tặng là N // (K + 1).",
        "Tính số quyển phải trả tiền bằng N trừ đi số quyển được tặng rồi in cả hai số trên một dòng.",
    ],
    "TT003": [
        "Đọc số hộp sữa mua ban đầu N và số vỏ K cần để đổi một hộp mới; đặt tong_sua = N và vo_hop = N.",
        "Lặp chừng nào vo_hop >= K: tính số hộp đổi được bằng vo_hop // K và cộng vào tong_sua.",
        "Cập nhật lại số vỏ hộp mới bằng phần vỏ lẻ (vo_hop % K) cộng thêm số vỏ từ các hộp vừa đổi được, cuối cùng in tong_sua.",
    ],
    "TT004": [
        "Đọc số kiện 2kg là A, số kiện 1kg là B và sức chứa mỗi thùng là C.",
        "Tính số kiện 2kg tối đa mỗi thùng là suc_2 = C // 2 và số thùng ít nhất để chứa hết A kiện 2kg bằng công thức làm tròn lên (A + suc_2 - 1) // suc_2.",
        "Tính tổng khoảng trống (kg) còn thừa trong các thùng đó là thung_2 * C - 2 * A để xếp kiện 1kg.",
        "Nếu B vượt quá khoảng trống này thì cộng thêm số thùng mới cần dùng cho phần B dư rồi in tổng số thùng.",
    ],

    # ==================== batch_02a (25 bài) ====================
    "SH006": [
        "Đọc số tự nhiên N và kiểm tra nhanh trường hợp N < 2 không phải số nguyên tố.",
        "Với N >= 2, duyệt ước thử từ 2 chừng nào uoc * uoc <= N; nếu N chia hết cho ước nào thì đánh dấu không nguyên tố và dừng ngay.",
        "In YES nếu không tìm thấy ước nào chia hết N, ngược lại in NO.",
    ],
    "SH007": [
        "Đọc số bánh A, B của hai lớp cùng số đội C và tính tổng số bánh tong = A + B.",
        "Tính thương tong // C và số dư tong % C.",
        "Nếu số dư bằng 0 thì không cần mua thêm (0), ngược lại cần mua thêm C - so_du chiếc rồi in ba số trên một dòng.",
    ],
    "SH008": [
        "Đọc số nguyên dương N và khởi tạo tổng ước thực sự bằng 1 (vì 1 luôn là ước nhỏ hơn N).",
        "Duyệt các số d từ 2 chừng nào d * d <= N: mỗi khi N chia hết cho d thì cộng d vào tổng.",
        "Đồng thời cộng thêm ước đối xứng N // d nếu ước này khác d, cuối cùng in ra tổng thu được.",
    ],
    "SH009": [
        "Đọc số N, sao chép sang biến tam và duyệt ước d từ 2 chừng nào d * d <= tam.",
        "Mỗi khi tam chia hết cho d, ghi nhận d làm thừa số nhỏ nhất (nếu chưa có), cập nhật làm thừa số lớn nhất và chia liên tiếp tam cho d đến hết.",
        "Sau vòng lặp, nếu tam > 1 thì tam chính là thừa số nguyên tố lớn nhất còn sót lại (và cũng là nhỏ nhất nếu N nguyên tố).",
        "In thừa số nguyên tố nhỏ nhất ở dòng 1 và thừa số nguyên tố lớn nhất ở dòng 2.",
    ],
    "SH010": [
        "Đọc số nguyên dương N và khởi tạo biến đếm bằng 0.",
        "Nhận xét số chữ số 0 tận cùng của N! bằng số thừa số 5 trong phân tích N!, nên lần lượt tính N // 5, N // 25, N // 125... chừng nào lũy thừa của 5 không vượt quá N.",
        "Cộng dồn tất cả các thương vào biến đếm và in ra kết quả.",
    ],
    "SH011": [
        "Đọc hai số nguyên dương N và K.",
        "Tính số lượng bội của K trong đoạn từ 1 đến N bằng phép chia nguyên so_luong = N // K.",
        "Áp dụng công thức tổng cấp số cộng K * so_luong * (so_luong + 1) // 2 và in ra kết quả.",
    ],
    "CS006": [
        "Đọc số N dưới dạng chuỗi ký tự s.",
        "Tạo chuỗi đảo ngược dao = s[::-1].",
        "So sánh s với dao: nếu bằng nhau thì in YES, ngược lại in NO.",
    ],
    "CS007": [
        "Đọc số N dưới dạng xâu ký tự và khởi tạo lon_nhat = -1, nho_nhat = 10.",
        "Duyệt từng ký tự, đổi sang chữ số nguyên rồi cập nhật giá trị lớn nhất và nhỏ nhất tương ứng.",
        "In chữ số lớn nhất và chữ số nhỏ nhất trên cùng một dòng.",
    ],
    "CS008": [
        "Đọc hai đầu đoạn L, R và chữ số cần tìm D dưới dạng ký tự.",
        "Duyệt lần lượt mọi số tự nhiên từ L đến R, đổi mỗi số sang xâu ký tự để kiểm tra xem D có xuất hiện trong đó không.",
        "Mỗi khi có xuất hiện thì tăng biến đếm thêm 1 và in tổng kết quả sau vòng lặp.",
    ],
    "CS009": [
        "Đọc số N dưới dạng xâu ký tự và khởi tạo lon_nhat = -1.",
        "Duyệt từng vị trí i từ 0 đến len(s) - 1, ghép phần trước và phần sau vị trí i rồi đổi sang số nguyên.",
        "Cập nhật lon_nhat nếu số mới tạo thành lớn hơn, cuối cùng in ra số lớn nhất tìm được.",
    ],
    "CS010": [
        "Đọc số N dưới dạng xâu ký tự s có độ dài k; nếu toàn chữ số '9' thì số đối xứng kế tiếp là N + 2.",
        "Ngược lại, cắt nửa đầu của s gồm (k + 1) // 2 chữ số rồi phản chiếu sang nửa sau để tạo ứng viên đối xứng đầu tiên.",
        "Nếu ứng viên này lớn hơn N thì in ngay kết quả.",
        "Nếu không lớn hơn N, tăng nửa đầu thêm 1 rồi phản chiếu lại sang nửa sau để tạo và in ra số đối xứng kế tiếp.",
    ],
    "CS011": [
        "Đọc vị trí K và bắt đầu xét từng nhóm số có độ dài 1, 2, 3... chữ số.",
        "Lặp chừng nào K lớn hơn tổng số chữ số của nhóm hiện tại: trừ đi phần đã bỏ qua, tăng độ dài thêm 1 và nhân 10 cho số lượng cũng như số bắt đầu của nhóm.",
        "Xác định số tự nhiên chứa vị trí K bằng bat_dau + (K - 1) // do_dai và vị trí chữ số trong số đó bằng (K - 1) % do_dai.",
        "Đổi số vừa tìm sang xâu ký tự và in ra đúng chữ số tại vị trí cần tìm.",
    ],
    "DS005": [
        "Đọc vị trí N; nếu N <= 2 thì in ngay chữ số 1.",
        "Với N >= 3, lưu chữ số tận cùng của hai số Fibonacci liên tiếp bắt đầu từ 1 và 1.",
        "Lặp từ 3 đến N, mỗi bước tính chữ số tận cùng mới bằng (truoc + sau) % 10 rồi cập nhật lại cặp hai số liền kề và in kết quả cuối cùng.",
    ],
    "DS006": [
        "Đọc số tầng N và khởi tạo biến tổng bằng 0.",
        "Duyệt i từ 1 đến N, mỗi bước cộng bình phương i * i vào tổng.",
        "In tổng số ô vuông sau khi kết thúc vòng lặp.",
    ],
    "DS007": [
        "Đọc số X và khởi tạo ở tầng 1 với số cuối tầng là 1.",
        "Lặp chừng nào số cuối tầng còn nhỏ hơn X: tăng số tầng thêm 1 và cộng thêm số tầng mới vào cuoi_tang.",
        "Khi cuoi_tang >= X thì dừng lại và in ra số thứ tự của tầng hiện tại.",
    ],
    "DS008": [
        "Đọc số N, khởi tạo so_buoc = 0, lon_nhat = N và hien_tai = N.",
        "Lặp chừng nào hien_tai > 1: nếu chẵn thì chia đôi, nếu lẻ thì nhân 3 cộng 1, đồng thời tăng so_buoc thêm 1.",
        "Cập nhật lon_nhat nếu giá trị mới vượt mốc cũ; khi về 1 thì in số bước và giá trị lớn nhất trên một dòng.",
    ],
    "DS009": [
        "Đọc giới hạn N, khởi tạo tổng bằng 0 và số hạng lũy thừa đầu tiên bằng 1.",
        "Lặp chừng nào lũy thừa không vượt quá N: cộng nó vào tổng rồi nhân đôi lũy thừa lên.",
        "Khi vượt quá N thì dừng vòng lặp và in ra tổng thu được.",
    ],
    "DS010": [
        "Đọc hai đầu đoạn L và R rồi tính tổng mọi số tự nhiên trong [L, R] bằng công thức (L + R) * (R - L + 1) // 2.",
        "Tính chỉ số bội của 3 lớn nhất không vượt quá R là R // 3 và nhỏ hơn L là (L - 1) // 3.",
        "Tính tổng tất cả các bội của 3 trong đoạn [L, R] bằng công thức tổng cấp số cộng rồi lấy tổng toàn bộ trừ đi để in kết quả.",
    ],
    "DS011": [
        "Đọc vị trí N cần tìm trong dãy lặp bậc thang.",
        "Nhận xét tổng số lượng các số từ 1 đến k là k * (k + 1) // 2, nên số cần tìm là số nguyên dương k nhỏ nhất thỏa mãn k * (k + 1) // 2 >= N.",
        "Dùng tìm kiếm nhị phân trên đoạn từ 1 đến 20 000 000 để tìm giá trị k nhỏ nhất thỏa điều kiện và in kết quả.",
    ],
    "CK005": [
        "Đọc ngày thứ N và lưu danh sách 4 bạn AN, BINH, CHI, DUNG theo đúng thứ tự.",
        "Tính vị trí trong chu kỳ 4 ngày bằng phép chia lấy dư (N - 1) % 4.",
        "In ra tên bạn đứng tại vị trí tương ứng trong danh sách.",
    ],
    "CK006": [
        "Đọc hai số nguyên dương A và B, lấy chữ số tận cùng của cơ số là A % 10.",
        "Nhận xét chữ số tận cùng của lũy thừa lặp lại theo chu kỳ là ước của 4, nên thu gọn số mũ thành (B - 1) % 4 + 1.",
        "Nhân lặp co_so đúng so_mu lần (mỗi bước lấy phần dư cho 10) rồi in ra chữ số tận cùng.",
    ],
    "CK007": [
        "Đọc chu kỳ A, B của hai đèn và mốc thời gian T.",
        "Tìm ước chung lớn nhất của A và B bằng thuật toán Euclid rồi suy ra thời điểm cùng sáng tiếp theo là BCNN = (A // UCLN) * B.",
        "Tính số lần cả hai cùng sáng trong đoạn từ 1 đến T bằng T // BCNN và in cả hai số trên một dòng.",
    ],
    "CK008": [
        "Đọc chữ cái xuất phát C, bước nhảy S và số lần nhảy K.",
        "Đổi C sang chỉ số 0..25 bằng ord(C) - ord('A') và tính tổng bước rút gọn theo modulo 26 là (S % 26) * (K % 26).",
        "Cộng vào chỉ số ban đầu, lấy phần dư khi chia 26 rồi đổi ngược sang chữ cái in hoa và in ra.",
    ],
    "CK009": [
        "Đọc K và N; mỗi chu kỳ dài 2 * K - 1 phần tử có tổng đúng bằng K * K.",
        "Chia nguyên N cho độ dài chu kỳ để tính số chu kỳ trọn vẹn và lấy phần dư cho phần lẻ còn lại.",
        "Nếu phần dư không vượt quá K thì cộng tổng dãy tăng từ 1 đến du; ngược lại cộng tổng phần tăng đến K rồi cộng thêm phần giảm dần.",
        "In ra tổng N phần tử đầu tiên.",
    ],
    "CK010": [
        "Đọc bốn độ dài bước A, B, C, D và tổng số bước S; tính độ dài một chu kỳ là A + B + C + D.",
        "Chia nguyên S cho độ dài chu kỳ để nhân thẳng độ dời (A - C, B - D) cho tất cả các chu kỳ trọn vẹn.",
        "Với phần bước dư còn lại, mô phỏng lần lượt tối đa A bước Đông (+x), B bước Bắc (+y), C bước Tây (-x) và D bước Nam (-y).",
        "In ra tọa độ (x, y) cuối cùng trên một dòng.",
    ],

    # ==================== batch_02b (25 bài) ====================
    "XK005": [
        "Đọc xâu họ tên S và dùng split() để tách thành danh sách các từ, tự động bỏ mọi khoảng trắng thừa.",
        "Với mỗi từ, viết hoa chữ cái đầu bằng upper() và viết thường phần còn lại bằng lower().",
        "Nối tất cả các từ đã chuẩn hóa bằng đúng một dấu cách rồi in kết quả.",
    ],
    "XK006": [
        "Đọc hai xâu chữ cái thường S1 và S2.",
        "Sắp xếp các ký tự của từng xâu theo thứ tự bảng chữ cái bằng hàm sorted().",
        "So sánh hai danh sách ký tự sau khi sắp xếp: nếu giống hệt nhau thì in YES, ngược lại in NO.",
    ],
    "XK007": [
        "Đọc ngưỡng độ dài K và câu văn đầu vào.",
        "Dùng split() tách câu thành danh sách các từ và khởi tạo biến đếm bằng 0.",
        "Duyệt từng từ, nếu độ dài lớn hơn hoặc bằng K thì tăng biến đếm thêm 1 rồi in kết quả.",
    ],
    "XK008": [
        "Đọc xâu S và khởi tạo biến đếm độ dài đoạn giống nhau hiện tại dem = 1.",
        "Duyệt từ vị trí thứ hai đến hết xâu: nếu ký tự hiện tại giống ký tự liền trước thì tăng dem, ngược lại lưu ký tự trước kèm dem vào danh sách kết quả và đặt lại dem = 1.",
        "Sau vòng lặp, lưu nốt đoạn ký tự cuối cùng rồi ghép toàn bộ danh sách thành xâu nén và in ra.",
    ],
    "XK009": [
        "Đọc xâu nén S và khởi tạo con trỏ duyệt i = 0 cùng danh sách kết quả.",
        "Lặp chừng nào i < len(S): lấy chữ cái tại vị trí i rồi đọc liên tiếp các chữ số đứng ngay sau nó để ghép thành số lần lặp so_lan.",
        "Nhân bản chữ cái đó đúng so_lan lần rồi thêm vào danh sách kết quả.",
        "Ghép toàn bộ danh sách thành xâu hoàn chỉnh và in ra màn hình.",
    ],
    "XK010": [
        "Đọc xâu S và khởi tạo độ dài lớn nhất max_len = 1.",
        "Duyệt từng vị trí i từ 0 đến len(S) - 1 để xét hai trường hợp tâm đối xứng: tâm lẻ tại (i, i) và tâm chẵn tại (i, i + 1).",
        "Từ mỗi tâm, mở rộng hai biên trái l và phải r chừng nào còn hợp lệ và s[l] == s[r], đồng thời cập nhật max_len.",
        "Sau khi xét hết các tâm, in ra độ dài đoạn con đối xứng dài nhất.",
    ],
    "XK011": [
        "Đọc xâu S và dùng mảng 26 phần tử để đếm tần suất xuất hiện của từng chữ cái từ 'a' đến 'z'.",
        "Đếm số phần tử có tần suất lớn hơn 0 trong mảng để biết số loại chữ cái khác nhau.",
        "Duyệt lại xâu S từ trái sang phải để tìm chữ cái đầu tiên có tần suất bằng 1 (nếu không có thì giữ là KHONG).",
        "In số loại chữ cái ở dòng đầu và ký tự tìm được ở dòng thứ hai.",
    ],
    "TG005": [
        "Đọc số năm dương lịch Y.",
        "Kiểm tra quy tắc năm nhuận: Y chia hết cho 400, hoặc Y chia hết cho 4 nhưng không chia hết cho 100.",
        "Nếu thỏa mãn thì in YES, ngược lại in NO.",
    ],
    "TG006": [
        "Đọc hai mốc thời gian (h1, m1) và (h2, m2).",
        "Đổi mỗi mốc thời gian sang tổng số phút tính từ đầu ngày bằng công thức giờ * 60 + phút.",
        "Lấy hiệu mốc sau trừ mốc trước và in ra số phút chênh lệch.",
    ],
    "TG007": [
        "Đọc ngày D, tháng M, năm Y và lập bảng số ngày của 12 tháng trong năm thường.",
        "Kiểm tra nếu năm Y là năm nhuận thì cập nhật số ngày tháng 2 thành 29.",
        "Cộng ngày D với tổng số ngày của tất cả các tháng từ 1 đến M - 1 rồi in thứ tự ngày trong năm.",
    ],
    "TG008": [
        "Đọc số lượng thành viên N và khởi tạo tổng số giây bằng 0.",
        "Duyệt N dòng tiếp theo, đổi phút và giây của từng bạn sang giây (m * 60 + s) rồi cộng dồn vào tổng.",
        "Quy đổi tổng số giây ngược lại thành giờ, phút và giây bằng phép chia nguyên, chia lấy dư cho 3600 và 60 rồi in trên một dòng.",
    ],
    "TG009": [
        "Đọc hai mốc năm A và B.",
        "Áp dụng công thức đếm số năm nhuận từ năm 1 đến năm X là X // 4 - X // 100 + X // 400 cho cả B và A - 1.",
        "Lấy hiệu hai kết quả để thu được số năm nhuận trong đoạn [A, B] và in ra.",
    ],
    "TG010": [
        "Đọc ngày D, tháng M, năm Y cùng số ngày cộng thêm K, và lập bảng số ngày các tháng.",
        "Lặp chừng nào K > 0: xác định số ngày tối đa của tháng hiện tại (xét cả tháng 2 năm nhuận) và số ngày còn lại trong tháng là so_ngay - D.",
        "Nếu K không vượt quá số ngày còn lại thì cộng thẳng K vào D và kết thúc; ngược lại trừ đi (con_lai + 1) để nhảy sang ngày 1 tháng kế tiếp (qua tháng 12 thì tăng năm).",
        "In ra ngày, tháng, năm mới trên cùng một dòng.",
    ],
    "DL005": [
        "Đọc số lượng N, danh sách các số và tính tổng toàn bộ phần tử.",
        "Duyệt lại từng phần tử x trong danh sách và kiểm tra điều kiện nguyên x * N > tong (tương đương x lớn hơn trung bình cộng nhưng tránh sai số số thực).",
        "Đếm số phần tử thỏa điều kiện và in kết quả.",
    ],
    "DL006": [
        "Đọc số lượng N, danh sách số và khởi tạo hai biến max1 = -1, max2 = -1.",
        "Duyệt một lượt từng phần tử x: nếu x > max1 thì đẩy max1 cũ sang max2 và gán max1 = x; nếu max2 < x < max1 thì cập nhật max2 = x.",
        "In ra giá trị lớn nhất max1 và lớn nhì phân biệt max2 trên một dòng.",
    ],
    "DL007": [
        "Đọc dãy N số tự nhiên, khởi tạo độ dài đoạn tăng hiện tại và lớn nhất đều bằng 1.",
        "Duyệt từ vị trí 1 đến N - 1: nếu a[i] > a[i - 1] thì tăng độ dài hiện tại thêm 1 và cập nhật kỷ lục lớn nhất, ngược lại đặt lại độ dài hiện tại bằng 1.",
        "In ra độ dài đoạn con tăng chặt liên tiếp dài nhất.",
    ],
    "DL008": [
        "Đọc N, K và danh sách N số tự nhiên.",
        "Rút gọn số bước xoay vòng trái thực tế bằng phép chia lấy dư buoc = K % N.",
        "Ghép đoạn từ vị trí buoc đến cuối dãy lên trước đoạn đầu từ 0 đến buoc - 1 rồi in dãy kết quả trên một dòng.",
    ],
    "DL009": [
        "Đọc N, K và danh sách N số tự nhiên.",
        "Tính tổng K phần tử đầu tiên làm cửa sổ ban đầu và gán cho lon_nhat.",
        "Dịch cửa sổ từng bước sang phải từ vị trí K đến N - 1 bằng cách cộng phần tử mới a[i] và trừ phần tử rời cửa sổ a[i - K], cập nhật lon_nhat rồi in kết quả.",
    ],
    "DL010": [
        "Đọc N, S, danh sách số và khởi tạo từ điển dem_so cùng biến ket_qua = 0.",
        "Duyệt từng phần tử x: tính số bù can_tim = S - x; nếu can_tim đã có trong từ điển thì cộng số lần xuất hiện của nó vào ket_qua.",
        "Cập nhật tăng tần suất của x trong từ điển lên 1 rồi in tổng số cặp tìm được sau vòng lặp.",
    ],
    "DT005": [
        "Đọc chu vi chẵn P.",
        "Tính nửa chu vi là nua_chu_vi = P // 2 (tổng hai cạnh a + b).",
        "Vì 1 <= a <= b và a + b = nua_chu_vi nên số cách chọn cạnh nhỏ a đúng bằng nua_chu_vi // 2; in kết quả này.",
    ],
    "DT006": [
        "Đọc số tiền N nghìn đồng chia hết cho 10.",
        "Xác định số tờ 20 nghìn tối đa có thể dùng là N // 20; ứng với mỗi lựa chọn từ 0 đến N // 20 tờ 20 nghìn đều có duy nhất một cách bù bằng tờ 10 nghìn.",
        "Tính số cách đổi bằng (N // 20) + 1 và in ra màn hình.",
    ],
    "DT007": [
        "Đọc N và danh sách số, duyệt một lượt để đếm số lượng số chẵn và số lượng số lẻ.",
        "Nhận xét tích hai số chẵn khi chọn 2 số đều chẵn hoặc 1 số chẵn ghép với 1 số lẻ.",
        "Tính tổng số cặp bằng chan * (chan - 1) // 2 + chan * le và in kết quả.",
    ],
    "DT008": [
        "Đọc số lượng K và danh sách K chữ số phân biệt, kiểm tra xem trong danh sách có chứa chữ số 0 hay không.",
        "Nếu có chữ số 0 thì hàng trăm có K - 1 cách chọn, hàng chục có K - 1 cách và hàng đơn vị có K - 2 cách.",
        "Nếu không có chữ số 0 thì ba hàng lần lượt có K, K - 1 và K - 2 cách chọn; tính tích tương ứng và in kết quả.",
    ],
    "DT009": [
        "Đọc số nguyên dương N.",
        "Áp dụng công thức đếm số bộ ba nguyên dương không giảm có tổng bằng N là (N * N + 6) // 12.",
        "Tính trực tiếp bằng phép chia nguyên và in kết quả.",
    ],
    "DT010": [
        "Đọc hai số nguyên dương A, B và tính tổng số cặp là A * B.",
        "Tính số cặp có tích không chia hết cho 2 (cả x và y đều lẻ) và số cặp có tích không chia hết cho 3 (cả x và y đều không chia hết cho 3).",
        "Tính thêm số cặp vừa không chia hết cho 2 vừa không chia hết cho 3 bằng công thức bù trừ trên từng đoạn [1, A] và [1, B].",
        "Áp dụng nguyên lý bù trừ lấy tổng số cặp trừ đi hai nhóm không chia hết cho 2, không chia hết cho 3 rồi cộng lại phần giao và in kết quả.",
    ],

    # ==================== batch_02c (25 bài) ====================
    "MP005": [
        "Đọc số viên sỏi ban đầu N và khởi tạo biến đếm lượt bằng 0.",
        "Lặp chừng nào N > 0: nếu N chẵn thì chia đôi N // 2, nếu N lẻ thì trừ đi 1, đồng thời tăng số lượt thêm 1.",
        "Khi số sỏi về 0 thì dừng vòng lặp và in tổng số lượt.",
    ],
    "MP006": [
        "Đọc hai vị trí xuất phát X1, X2, hai vận tốc V1, V2 và thời gian chạy K.",
        "Tính vị trí mới của từng bạn sau K phút bằng công thức X1 + V1 * K và X2 + V2 * K.",
        "Tính khoảng cách giữa hai bạn bằng giá trị tuyệt đối hiệu hai vị trí mới rồi in cả ba số trên một dòng.",
    ],
    "MP007": [
        "Đọc số học sinh N, bước đếm K và tạo danh sách đánh số từ 1 đến N cùng vị trí bắt đầu vt = 0.",
        "Lặp chừng nào vòng tròn còn nhiều hơn 1 bạn: tính vị trí người bị loại bằng (vt + K - 1) % len(vong) rồi xóa khỏi danh sách bằng pop(vt).",
        "Khi chỉ còn đúng 1 bạn trong danh sách thì in ra số thứ tự của bạn đó.",
    ],
    "MP008": [
        "Đọc chuỗi lệnh S và khởi tạo tọa độ robot ở gốc (x = 0, y = 0).",
        "Duyệt từng ký tự lệnh: U tăng y, D giảm y, L giảm x và R tăng x thêm 1 đơn vị.",
        "Sau khi thực hiện hết lệnh, nếu x == 0 và y == 0 thì in QUAY VE, ngược lại in KHONG VE.",
    ],
    "MP009": [
        "Đọc số cây ngày đầu A, mức tăng mỗi ngày D và mục tiêu M.",
        "Nhận xét tổng số cây trồng sau k ngày là cấp số cộng k * (2 * A + (k - 1) * D) // 2 tăng dần theo k.",
        "Dùng tìm kiếm nhị phân trên đoạn [1, M] để tìm số ngày k nhỏ nhất sao cho tổng số cây đạt từ M trở lên rồi in kết quả.",
    ],
    "MP010": [
        "Đọc tổng số viên bi N và nhận xét tổng số bi của k tầng đầu tiên (1 + 3 + ... + 2k - 1) đúng bằng k * k.",
        "Dùng tìm kiếm nhị phân để tìm số tầng lớn nhất tang thỏa mãn tang * tang <= N.",
        "In số tầng tối đa tang ở dòng đầu và số bi còn dư N - tang * tang ở dòng thứ hai.",
    ],
    "LH005": [
        "Đọc kích thước tấm bìa A, B và cạnh hình vuông K.",
        "Tính số thẻ cắt được theo chiều dài là A // K và theo chiều rộng là B // K.",
        "Nhân hai kết quả lại để thu được tổng số hình vuông tối đa và in ra.",
    ],
    "LH006": [
        "Đọc kích thước bàn cờ N cùng tọa độ (r1, c1) và (r2, c2) của hai quân hậu.",
        "Kiểm tra điều kiện ăn nhau: cùng hàng (r1 == r2), cùng cột (c1 == c2) hoặc cùng đường chéo (abs(r1 - r2) == abs(c1 - c2)).",
        "Nếu thỏa mãn ít nhất một trong ba điều kiện thì in YES, ngược lại in NO.",
    ],
    "LH007": [
        "Đọc tọa độ hai hình chữ nhật và tính diện tích riêng từng hình là s1, s2.",
        "Tính chiều rộng phần giao min(x2, x4) - max(x1, x3) và chiều cao phần giao min(y2, y4) - max(y1, y3).",
        "Nếu cả chiều rộng và chiều cao phần giao đều dương thì diện tích giao bằng tích của chúng, ngược lại bằng 0.",
        "In diện tích phần hợp theo công thức s1 + s2 - giao.",
    ],
    "LH008": [
        "Đọc số hàng M, số cột N và số ghế X.",
        "Đưa X về chỉ số đếm từ 0 là X - 1 để chia nguyên và chia lấy dư cho N.",
        "Tính chỉ số hàng bằng (X - 1) // N + 1 và chỉ số cột bằng (X - 1) % N + 1 rồi in trên một dòng.",
    ],
    "LH009": [
        "Đọc kích thước lưới M hàng và N cột.",
        "Tính tổng số ô màu Đen của cả bảng M x N là (M * N + 1) // 2 và số ô màu Đen ở phần ruột bên trong (M - 2) x (N - 2) là ((M - 2) * (N - 2) + 1) // 2.",
        "Lấy hiệu tổng số ô Đen trừ số ô Đen ở phần ruột để thu được số ô Đen trên đường viền rồi in ra.",
    ],
    "LH010": [
        "Đọc kích thước cạnh lưới N và đặt hằng số chia dư mod = 1 000 000 007.",
        "Nhận xét tổng số hình vuông mọi kích thước trong lưới N x N bằng 1^2 + 2^2 + ... + N^2 = N * (N + 1) * (2 * N + 1) // 6.",
        "Tính trực tiếp công thức trên rồi chia lấy dư cho mod và in kết quả.",
    ],
    "TU005": [
        "Đọc N, K và danh sách giá tiền của N món đồ chơi.",
        "Sắp xếp danh sách giá tiền theo thứ tự tăng dần để các món rẻ nhất đứng đầu.",
        "Cộng tổng giá của K phần tử đầu tiên và in ra tổng tiền ít nhất.",
    ],
    "TU006": [
        "Đọc số món quà N, ngân sách B và sắp xếp danh sách giá tiền theo thứ tự tăng dần.",
        "Duyệt lần lượt từng món từ rẻ nhất: nếu tổng tiền cộng thêm giá món đó không vượt quá B thì mua và tăng biến đếm, ngược lại dừng vòng lặp.",
        "In ra số lượng món quà nhiều nhất mua được.",
    ],
    "TU007": [
        "Đọc số học sinh N và sắp xếp danh sách thời gian phục vụ theo thứ tự tăng dần (người nhanh nhất đứng trước).",
        "Duyệt từng bạn trong hàng: cộng tổng thời gian đã chờ của các bạn trước đó vào tong_cho, rồi cộng thêm thời gian phục vụ của bạn hiện tại vào da_cho.",
        "In ra tổng thời gian chờ đợi nhỏ nhất của cả N bạn.",
    ],
    "TU008": [
        "Đọc số viên gạch N và sắp xếp danh sách độ cứng tăng dần để xây chồng gạch từ trên xuống dưới.",
        "Khởi tạo chiều cao cao = 0 và duyệt từng viên gạch: nếu độ cứng viên hiện tại lớn hơn hoặc bằng số viên đã xếp bên trên (cao) thì đặt xuống đáy và tăng cao thêm 1.",
        "Tính số viên gạch dư bằng N - cao rồi in chiều cao lớn nhất cùng số viên dư trên một dòng.",
    ],
    "TU009": [
        "Đọc hai số nguyên dương A, B và khởi tạo biến đếm bước bằng 0.",
        "Đi ngược từ B về A chừng nào B >= 2 * A: nếu B chẵn thì chia đôi, nếu B lẻ thì giảm 1, mỗi phép biến đổi tăng số bước thêm 1.",
        "Khi B < 2 * A, cộng thêm số bước giảm từng đơn vị (B - A) vào tổng số bước rồi in kết quả.",
    ],
    "TU010": [
        "Đọc số gói sữa cần mua N, số gói mỗi lốc K, giá lẻ P1 và giá một lốc P2.",
        "Tính chi phí của ba phương án: mua toàn gói lẻ (N * P1), mua kết hợp lốc và gói lẻ, hoặc mua làm tròn lên thành toàn lốc.",
        "So sánh lấy giá trị nhỏ nhất trong ba phương án và in ra số tiền ít nhất phải trả.",
    ],
    "TT005": [
        "Đọc số học sinh N, giá một vé G và số tiền mang theo M.",
        "Tính tổng tiền vé N * G; nếu N >= 20 thì áp dụng giảm giá 15% bằng tong * 85 // 100.",
        "So sánh M với tổng tiền: nếu M >= tong thì in DU kèm tiền thừa M - tong, ngược lại in THIEU kèm tiền thiếu tong - M.",
    ],
    "TT006": [
        "Đọc cân nặng W cùng hai mức cước P1 (500g đầu) và P2 (mỗi 100g tiếp theo).",
        "Nếu W <= 500 thì tổng cước bằng đúng P1.",
        "Ngược lại, tính phần cân vượt mức W - 500, làm tròn lên số bậc 100g bằng (vuot + 99) // 100 rồi cộng thêm vào P1 và in kết quả.",
    ],
    "TT007": [
        "Đọc số vở N, số bút M và định mức A quyển vở, B cây bút cho mỗi phần quà.",
        "Số phần quà nhiều nhất đóng được bằng giá trị nhỏ hơn giữa N // A và M // B.",
        "Tính số vở dư N - so_qua * A và số bút dư M - so_qua * B rồi in cả ba số trên một dòng.",
    ],
    "TT008": [
        "Đọc số tuần K, số tiền tuần đầu S, mức tăng D và khoản thưởng thêm T mỗi 4 tuần.",
        "Duyệt từng tuần từ 1 đến K: cộng số tiền tuần hiện tại vào tổng, nếu số thứ tự tuần chia hết cho 4 thì cộng thêm tiền thưởng T.",
        "Tăng số tiền tiết kiệm tuần kế tiếp thêm D sau mỗi lượt và in tổng tiền sau K tuần.",
    ],
    "TT009": [
        "Đọc số học sinh N, số trang mỗi bộ P và tính tổng số trang tong_trang = N * P.",
        "Tính tiền in theo ba bậc lũy tiến: 100 trang đầu giá 400đ, từ trang 101 đến 500 giá 350đ và từ trang 501 trở đi giá 300đ.",
        "In tổng số trang ở dòng đầu và tổng số tiền in ở dòng thứ hai.",
    ],
    "TT010": [
        "Đọc số phiếu Xanh X và số phiếu Đỏ Y.",
        "Nhận xét mỗi phần quà tốn đúng 3 phiếu và cần ít nhất 1 phiếu mỗi loại, nên số quà tối đa không thể vượt quá X, Y và (X + Y) // 3.",
        "Tính và in ra giá trị nhỏ nhất min(X, Y, (X + Y) // 3).",
    ],
    "TT011": [
        "Đọc lưu lượng A, B, chu kỳ mở T, nghỉ R của vòi 2 và dung tích bể V; tính độ dài chu kỳ T + R.",
        "Dùng tìm kiếm nhị phân trên số phút nguyên từ 1 đến V để tìm thời gian ít nhất đạt đủ V lít nước.",
        "Với mỗi mốc thời gian mid, tính số phút vòi 2 thực sự chảy là (mid // chu_ky) * T + min(mid % chu_ky, T) rồi suy ra tổng lượng nước hai vòi bơm được.",
        "Nếu tổng lượng nước đạt từ V trở lên thì lưu đáp án và thu hẹp về nửa nhỏ hơn, cuối cùng in số phút ít nhất.",
    ],
}

COMMENTED_SOLUTIONS = {
    "MP005": (
        "# Đọc số viên sỏi ban đầu\n"
        "n = int(input())\n"
        "luot = 0\n"
        "# Lặp bốc sỏi theo luật chẵn chia đôi, lẻ trừ 1 cho đến khi hết\n"
        "while n > 0:\n"
        "    if n % 2 == 0:\n"
        "        n = n // 2\n"
        "    else:\n"
        "        n = n - 1\n"
        "    luot = luot + 1\n"
        "print(luot)"
    ),
    "MP006": (
        "# Đọc tọa độ xuất phát, vận tốc của hai bạn và thời gian chạy K phút\n"
        "dong1 = input().split()\n"
        "x1 = int(dong1[0])\n"
        "x2 = int(dong1[1])\n"
        "dong2 = input().split()\n"
        "v1 = int(dong2[0])\n"
        "v2 = int(dong2[1])\n"
        "k = int(input())\n"
        "# Tính vị trí mới của từng bạn và khoảng cách giữa hai bạn\n"
        "vt1 = x1 + v1 * k\n"
        "vt2 = x2 + v2 * k\n"
        "kc = abs(vt1 - vt2)\n"
        "print(vt1, vt2, kc)"
    ),
    "MP007": (
        "# Đọc số học sinh N và bước đếm K\n"
        "parts = input().split()\n"
        "n = int(parts[0])\n"
        "k = int(parts[1])\n"
        "# Khởi tạo vòng tròn gồm các bạn đánh số từ 1 đến N\n"
        "vong = []\n"
        "for i in range(1, n + 1):\n"
        "    vong.append(i)\n"
        "# Lần lượt loại người đứng thứ K tính từ vị trí hiện tại\n"
        "vt = 0\n"
        "while len(vong) > 1:\n"
        "    vt = (vt + k - 1) % len(vong)\n"
        "    vong.pop(vt)\n"
        "print(vong[0])"
    ),
    "MP008": (
        "# Đọc chuỗi lệnh di chuyển và đặt tọa độ ban đầu tại (0, 0)\n"
        "s = input().strip()\n"
        "x = 0\n"
        "y = 0\n"
        "# Cập nhật tọa độ theo từng lệnh U, D, L, R\n"
        "for ch in s:\n"
        "    if ch == 'U':\n"
        "        y = y + 1\n"
        "    elif ch == 'D':\n"
        "        y = y - 1\n"
        "    elif ch == 'L':\n"
        "        x = x - 1\n"
        "    elif ch == 'R':\n"
        "        x = x + 1\n"
        "# Kiểm tra robot có quay về đúng gốc tọa độ hay không\n"
        "if x == 0 and y == 0:\n"
        "    print('QUAY VE')\n"
        "else:\n"
        "    print('KHONG VE')"
    ),
    "MP009": (
        "# Đọc số cây ngày đầu A, mức tăng D và chỉ tiêu M\n"
        "parts = input().split()\n"
        "a = int(parts[0])\n"
        "d = int(parts[1])\n"
        "m = int(parts[2])\n"
        "# Tìm kiếm nhị phân số ngày ít nhất có tổng số cây đạt từ M trở lên\n"
        "trai = 1\n"
        "phai = m\n"
        "kq = m\n"
        "while trai <= phai:\n"
        "    giua = (trai + phai) // 2\n"
        "    tong = giua * (2 * a + (giua - 1) * d) // 2\n"
        "    if tong >= m:\n"
        "        kq = giua\n"
        "        phai = giua - 1\n"
        "    else:\n"
        "        trai = giua + 1\n"
        "print(kq)"
    ),
    "MP010": (
        "# Đọc tổng số viên bi N (k tầng đầu cần đúng k * k viên bi)\n"
        "n = int(input())\n"
        "l = 1\n"
        "r = 10000000\n"
        "if n < r:\n"
        "    r = n\n"
        "# Tìm kiếm nhị phân số tầng tối đa tang sao cho tang * tang <= N\n"
        "tang = 0\n"
        "while l <= r:\n"
        "    mid = (l + r) // 2\n"
        "    if mid * mid <= n:\n"
        "        tang = mid\n"
        "        l = mid + 1\n"
        "    else:\n"
        "        r = mid - 1\n"
        "print(tang)\n"
        "print(n - tang * tang)"
    ),
    "LH005": (
        "# Đọc kích thước tấm bìa A, B và độ dài cạnh hình vuông K\n"
        "parts = input().split()\n"
        "a = int(parts[0])\n"
        "b = int(parts[1])\n"
        "k = int(parts[2])\n"
        "# Nhân số thẻ cắt nguyên vẹn dọc theo từng cạnh\n"
        "so_hinh = (a // k) * (b // k)\n"
        "print(so_hinh)"
    ),
    "LH006": (
        "# Đọc kích thước bàn cờ N và tọa độ hai quân hậu\n"
        "n = int(input())\n"
        "d1 = input().split()\n"
        "r1 = int(d1[0])\n"
        "c1 = int(d1[1])\n"
        "d2 = input().split()\n"
        "r2 = int(d2[0])\n"
        "c2 = int(d2[1])\n"
        "# Hai quân hậu ăn nhau khi cùng hàng, cùng cột hoặc cùng đường chéo\n"
        "if r1 == r2 or c1 == c2 or abs(r1 - r2) == abs(c1 - c2):\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "LH007": (
        "# Đọc tọa độ hai hình chữ nhật trên mặt phẳng\n"
        "d1 = input().split()\n"
        "x1 = int(d1[0])\n"
        "y1 = int(d1[1])\n"
        "x2 = int(d1[2])\n"
        "y2 = int(d1[3])\n"
        "d2 = input().split()\n"
        "x3 = int(d2[0])\n"
        "y3 = int(d2[1])\n"
        "x4 = int(d2[2])\n"
        "y4 = int(d2[3])\n"
        "# Tính diện tích từng hình và diện tích phần chồng nhau (nếu có)\n"
        "s1 = (x2 - x1) * (y2 - y1)\n"
        "s2 = (x4 - x3) * (y4 - y3)\n"
        "rong = min(x2, x4) - max(x1, x3)\n"
        "cao = min(y2, y4) - max(y1, y3)\n"
        "giao = 0\n"
        "if rong > 0 and cao > 0:\n"
        "    giao = rong * cao\n"
        "# Tổng diện tích phủ bằng tổng hai hình trừ phần giao\n"
        "print(s1 + s2 - giao)"
    ),
    "LH008": (
        "# Đọc kích thước hội trường M x N và số thứ tự ghế X\n"
        "parts = input().split()\n"
        "m = int(parts[0])\n"
        "n = int(parts[1])\n"
        "x = int(input())\n"
        "# Quy đổi số ghế X sang chỉ số hàng và cột tính từ 1\n"
        "hang = (x - 1) // n + 1\n"
        "cot = (x - 1) % n + 1\n"
        "print(hang, cot)"
    ),
    "LH009": (
        "# Đọc số hàng M và số cột N của bảng cờ\n"
        "parts = input().split()\n"
        "m = int(parts[0])\n"
        "n = int(parts[1])\n"
        "# Số ô đen trên viền bằng tổng ô đen cả bảng trừ số ô đen phần ruột\n"
        "tong_den = (m * n + 1) // 2\n"
        "ruot_den = ((m - 2) * (n - 2) + 1) // 2\n"
        "vien_den = tong_den - ruot_den\n"
        "print(vien_den)"
    ),
    "LH010": (
        "# Đọc cạnh lưới N và áp dụng công thức tổng bình phương từ 1 đến N\n"
        "n = int(input())\n"
        "mod = 1000000007\n"
        "tong = (n * (n + 1) * (2 * n + 1) // 6) % mod\n"
        "print(tong)"
    ),
    "TU005": (
        "# Đọc số đồ chơi N, số món cần mua K và danh sách giá tiền\n"
        "dong1 = input().split()\n"
        "n = int(dong1[0])\n"
        "k = int(dong1[1])\n"
        "gia = []\n"
        "for s in input().split():\n"
        "    gia.append(int(s))\n"
        "# Sắp xếp tăng dần rồi cộng K món rẻ nhất\n"
        "gia.sort()\n"
        "tong = 0\n"
        "for i in range(k):\n"
        "    tong = tong + gia[i]\n"
        "print(tong)"
    ),
    "TU006": (
        "# Đọc số món quà N, ngân sách B và danh sách giá tiền\n"
        "dong1 = input().split()\n"
        "n = int(dong1[0])\n"
        "b = int(dong1[1])\n"
        "gia = []\n"
        "for s in input().split():\n"
        "    gia.append(int(s))\n"
        "# Sắp xếp tăng dần và ưu tiên mua các món rẻ nhất trước\n"
        "gia.sort()\n"
        "tong = 0\n"
        "dem = 0\n"
        "for x in gia:\n"
        "    if tong + x <= b:\n"
        "        tong = tong + x\n"
        "        dem = dem + 1\n"
        "    else:\n"
        "        break\n"
        "print(dem)"
    ),
    "TU007": (
        "# Đọc số học sinh N và danh sách thời gian phục vụ\n"
        "n = int(input())\n"
        "tg = []\n"
        "for s in input().split():\n"
        "    tg.append(int(s))\n"
        "# Sắp xếp tăng dần để giảm tối đa thời gian chờ tích lũy\n"
        "tg.sort()\n"
        "da_cho = 0\n"
        "tong_cho = 0\n"
        "for x in tg:\n"
        "    tong_cho = tong_cho + da_cho\n"
        "    da_cho = da_cho + x\n"
        "print(tong_cho)"
    ),
    "TU008": (
        "# Đọc số viên gạch N và danh sách độ cứng của từng viên\n"
        "n = int(input())\n"
        "gach = []\n"
        "for s in input().split():\n"
        "    gach.append(int(s))\n"
        "# Sắp xếp độ cứng tăng dần rồi đặt từng viên phù hợp xuống dưới chồng\n"
        "gach.sort()\n"
        "cao = 0\n"
        "for x in gach:\n"
        "    if x >= cao:\n"
        "        cao = cao + 1\n"
        "du = n - cao\n"
        "print(cao, du)"
    ),
    "TU009": (
        "# Đọc hai số A và B\n"
        "parts = input().split()\n"
        "a = int(parts[0])\n"
        "b = int(parts[1])\n"
        "# Biến đổi ngược từ B về A bằng phép chia 2 (khi chẵn) hoặc trừ 1\n"
        "buoc = 0\n"
        "while b >= 2 * a:\n"
        "    if b % 2 == 0:\n"
        "        b = b // 2\n"
        "    else:\n"
        "        b = b - 1\n"
        "    buoc = buoc + 1\n"
        "# Cộng nốt số bước trừ 1 còn lại để về đúng A\n"
        "buoc = buoc + (b - a)\n"
        "print(buoc)"
    ),
    "TU010": (
        "# Đọc số gói sữa cần mua N, cỡ lốc K, giá lẻ P1 và giá lốc P2\n"
        "d1 = input().split()\n"
        "n = int(d1[0])\n"
        "k = int(d1[1])\n"
        "d2 = input().split()\n"
        "p1 = int(d2[0])\n"
        "p2 = int(d2[1])\n"
        "# So sánh 3 phương án: mua lẻ hết, mua kết hợp lốc + lẻ, mua dư thành toàn lốc\n"
        "pa1 = n * p1\n"
        "pa2 = (n // k) * p2 + (n % k) * p1\n"
        "so_loc_du = (n + k - 1) // k\n"
        "pa3 = so_loc_du * p2\n"
        "print(min(pa1, pa2, pa3))"
    ),
    "TT005": (
        "# Đọc số học sinh N, giá vé G và số tiền mang theo M\n"
        "parts = input().split()\n"
        "n = int(parts[0])\n"
        "g = int(parts[1])\n"
        "m = int(parts[2])\n"
        "# Tính tổng tiền vé và áp dụng giảm 15% nếu có từ 20 học sinh trở lên\n"
        "tong = n * g\n"
        "if n >= 20:\n"
        "    tong = tong * 85 // 100\n"
        "# So sánh ngân sách M với tổng tiền cần trả\n"
        "if m >= tong:\n"
        "    print('DU', m - tong)\n"
        "else:\n"
        "    print('THIEU', tong - m)"
    ),
    "TT006": (
        "# Đọc cân nặng W cùng hai mức cước P1 và P2\n"
        "parts = input().split()\n"
        "w = int(parts[0])\n"
        "p1 = int(parts[1])\n"
        "p2 = int(parts[2])\n"
        "# Tính cước 500g đầu và làm tròn lên từng mức 100g cho phần vượt quá\n"
        "if w <= 500:\n"
        "    cuoc = p1\n"
        "else:\n"
        "    vuot = w - 500\n"
        "    so_muc = (vuot + 99) // 100\n"
        "    cuoc = p1 + so_muc * p2\n"
        "print(cuoc)"
    ),
    "TT007": (
        "# Đọc tổng số vở N, tổng số bút M và định mức A, B mỗi phần quà\n"
        "d1 = input().split()\n"
        "n = int(d1[0])\n"
        "m = int(d1[1])\n"
        "d2 = input().split()\n"
        "a = int(d2[0])\n"
        "b = int(d2[1])\n"
        "# Tính số phần quà tối đa cùng lượng vở, bút còn dư\n"
        "so_qua = min(n // a, m // b)\n"
        "vo_du = n - so_qua * a\n"
        "but_du = m - so_qua * b\n"
        "print(so_qua, vo_du, but_du)"
    ),
    "TT008": (
        "# Đọc số tuần K, tiền tuần đầu S, mức tăng D và thưởng T mỗi 4 tuần\n"
        "parts = input().split()\n"
        "k = int(parts[0])\n"
        "s = int(parts[1])\n"
        "d = int(parts[2])\n"
        "t = int(parts[3])\n"
        "# Mô phỏng cộng dồn tiền tiết kiệm qua từng tuần\n"
        "tong = 0\n"
        "hien_tai = s\n"
        "for tuan in range(1, k + 1):\n"
        "    tong = tong + hien_tai\n"
        "    if tuan % 4 == 0:\n"
        "        tong = tong + t\n"
        "    hien_tai = hien_tai + d\n"
        "print(tong)"
    ),
    "TT009": (
        "# Đọc số học sinh N, số trang mỗi bộ P và tính tổng số trang\n"
        "parts = input().split()\n"
        "n = int(parts[0])\n"
        "p = int(parts[1])\n"
        "tong_trang = n * p\n"
        "# Tính tiền photo theo 3 bậc giá lũy tiến\n"
        "if tong_trang <= 100:\n"
        "    tien = tong_trang * 400\n"
        "elif tong_trang <= 500:\n"
        "    tien = 100 * 400 + (tong_trang - 100) * 350\n"
        "else:\n"
        "    tien = 100 * 400 + 400 * 350 + (tong_trang - 500) * 300\n"
        "print(tong_trang)\n"
        "print(tien)"
    ),
    "TT010": (
        "# Đọc số phiếu Xanh X và số phiếu Đỏ Y\n"
        "parts = input().split()\n"
        "x = int(parts[0])\n"
        "y = int(parts[1])\n"
        "# Mỗi phần quà cần 3 phiếu với ít nhất 1 phiếu mỗi loại\n"
        "qua = min(x, y, (x + y) // 3)\n"
        "print(qua)"
    ),
    "TT011": (
        "# Đọc lưu lượng hai vòi A, B, chu kỳ mở T, nghỉ R của vòi 2 và dung tích bể V\n"
        "d1 = input().split()\n"
        "a = int(d1[0])\n"
        "b = int(d1[1])\n"
        "d2 = input().split()\n"
        "t = int(d2[0])\n"
        "r = int(d2[1])\n"
        "v = int(input())\n"
        "# Tìm kiếm nhị phân số phút nguyên ít nhất để bơm đủ ít nhất V lít nước\n"
        "chu_ky = t + r\n"
        "lo = 1\n"
        "hi = v\n"
        "ans = v\n"
        "while lo <= hi:\n"
        "    mid = (lo + hi) // 2\n"
        "    so_ck = mid // chu_ky\n"
        "    du = mid % chu_ky\n"
        "    phut2 = so_ck * t + min(du, t)\n"
        "    nuoc = mid * a + phut2 * b\n"
        "    if nuoc >= v:\n"
        "        ans = mid\n"
        "        hi = mid - 1\n"
        "    else:\n"
        "        lo = mid + 1\n"
        "print(ans)"
    ),
}
