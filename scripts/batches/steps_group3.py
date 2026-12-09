# -*- coding: utf-8 -*-
"""
Lời giải từng bước (STEPS) cho 150 bài (batch_05a..05c, batch_06a..06c)
và mã lời giải có chú thích tiếng Việt (COMMENTED_SOLUTIONS) cho 75 bài chưa có chú thích.
"""

STEPS = {
    # ==================== BATCH 05A (25 bài) ====================
    "SH024": [
        "Đọc số nguyên dương N và lưu vào biến tạm để thực hiện phép chia.",
        "Dùng vòng lặp while chia nguyên biến tạm liên tiếp cho 2 chừng nào còn chia hết cho 2.",
        "Kiểm tra nếu giá trị còn lại bằng 1 thì in YES, ngược lại in NO.",
    ],
    "SH025": [
        "Đọc số nguyên dương N và duyệt ngược từng số x từ N giảm dần về 2.",
        "Với mỗi số x, kiểm tra tính nguyên tố bằng cách thử các ước u từ 2 đến khi u * u vượt quá x.",
        "Ngay khi gặp số x đầu tiên không có ước nào chia hết, gán làm kết quả rồi dừng vòng lặp.",
        "In ra số nguyên tố lớn nhất tìm được.",
    ],
    "SH026": [
        "Đọc tử số và mẫu số của hai phân số A/B và C/D.",
        "Quy đồng cộng hai phân số thành tử số tu = A * D + C * B và mẫu số mau = B * D.",
        "Tìm ước chung lớn nhất của tu và mau bằng thuật toán Euclid.",
        "Chia cả tu và mau cho ước chung lớn nhất rồi in ra phân số tối giản.",
    ],
    "SH027": [
        "Đọc N và tìm phần nguyên căn bậc hai can lớn nhất sao cho can * can <= N, vì số có đúng 3 ước là bình phương số nguyên tố.",
        "Nếu can < 2 thì in 0; ngược lại khởi tạo mảng sàng Eratosthenes từ 0 đến can.",
        "Đánh dấu loại bỏ các bội số của từng số nguyên tố p với p * p <= can.",
        "Đếm số lượng số nguyên tố từ 2 đến can rồi in kết quả.",
    ],
    "SH028": [
        "Đọc ba số nguyên dương A, B, M rồi tách số mũ B thành dãy các bit nhị phân từ thấp lên cao.",
        "Khởi tạo kết quả bằng 1 mod M và cơ số ban đầu bằng A mod M.",
        "Duyệt qua từng bit của B: nếu bit bằng 1 thì nhân kết quả với cơ số rồi lấy dư theo M, sau đó bình phương cơ số lấy dư theo M.",
        "In ra phần dư cuối cùng của A^B khi chia cho M.",
    ],
    "SH029": [
        "Đọc hai số nguyên dương A và B giới hạn đoạn cần xét.",
        "Dùng tìm kiếm nhị phân trên đoạn [1, 10000] để tìm số nguyên nhỏ nhất dau thỏa mãn dau^3 >= A.",
        "Tiếp tục dùng tìm kiếm nhị phân trên [1, 10000] để tìm số nguyên lớn nhất cuoi thỏa mãn cuoi^3 <= B.",
        "In ra số lượng số lập phương là cuoi - dau + 1 ở dòng đầu và số lập phương lớn nhất cuoi^3 ở dòng sau.",
    ],
    "CS024": [
        "Đọc số N dưới dạng xâu ký tự và khởi tạo hai biến tổng cho vị trí lẻ và vị trí chẵn bằng 0.",
        "Duyệt từng vị trí i của xâu, chuyển ký tự sang chữ số và cộng vào tổng lẻ nếu i + 1 là số lẻ, ngược lại cộng vào tổng chẵn.",
        "So sánh hai tổng vừa tính: nếu bằng nhau thì in YES, ngược lại in NO.",
    ],
    "CS025": [
        "Đọc số nguyên dương N và khởi tạo biến số đảo ngược r = 0.",
        "Lặp khi bản sao của N lớn hơn 0: lấy chữ số cuối bằng phép chia dư cho 10 ghép vào r = r * 10 + chữ số cuối, rồi chia nguyên cho 10.",
        "Tính và in ra giá trị tuyệt đối của hiệu N - r.",
    ],
    "CS026": [
        "Đọc số nguyên dương N và chuẩn bị xâu bảng ký tự hệ 16 gồm 0 đến 9 và A đến F.",
        "Lặp khi biến tạm lớn hơn 0: lấy số dư khi chia cho 16, tra ký tự tương ứng trong bảng rồi ghép lên đầu xâu kết quả, sau đó chia nguyên cho 16.",
        "In ra xâu biểu diễn hệ thập lục phân thu được.",
    ],
    "CS027": [
        "Đọc số N dưới dạng xâu ký tự rồi xác định chữ số đầu tiên s[0] và chữ số cuối cùng s[-1].",
        "Duyệt qua từng ký tự của xâu để tăng biến đếm tương ứng mỗi khi gặp chữ số đầu hoặc chữ số cuối.",
        "In ra số lần xuất hiện của chữ số đầu và chữ số cuối trên cùng một dòng.",
    ],
    "CS028": [
        "Đọc M và S, tạo mảng M chữ số bằng 0 và giữ sẵn 1 đơn vị cho chữ số đầu tiên bằng cách đặt con = S - 1.",
        "Duyệt tham lam từ chữ số cuối cùng về vị trí thứ hai: mỗi vị trí điền giá trị lớn nhất có thể là min(9, con) rồi trừ dần con.",
        "Cộng phần dư còn lại của con vào 1 để gán cho chữ số đầu tiên cs[0].",
        "Ghép các chữ số trong mảng thành xâu rồi in ra số nhỏ nhất tìm được.",
    ],
    "CS029": [
        "Đọc N và D, xét tập N + 1 số từ 0 đến N rồi chia thành số khối tròn 100 và phần dư du.",
        "Trong mỗi khối 100 số có đúng 10 số có chữ số hàng chục bằng D, còn trong phần dư thì đếm số phần tử nằm trong khoảng [D * 10, D * 10 + 9].",
        "Nếu D = 0 thì trừ đi các số có ít hơn hai chữ số (từ 0 đến min(N, 9)) vì đề yêu cầu số có ít nhất hai chữ số.",
        "In ra tổng số lượng tìm được.",
    ],
    "DS025": [
        "Đọc hai số nguyên dương A và N, khởi tạo số hạng hiện tại và tổng ban đầu đều bằng A.",
        "Duyệt chỉ số i từ 2 đến N: mỗi bước tính độ tăng (i % 3) + 1 rồi cộng vào số hạng hiện tại.",
        "Cộng dồn từng số hạng vừa tính vào biến tổng rồi in ra kết quả sau vòng lặp.",
    ],
    "DS026": [
        "Đọc bốn số A, P, Q, N rồi khởi tạo số hạng hiện tại cur và tổng ban đầu đều bằng A.",
        "Duyệt bước k từ 1 đến N - 1: nếu k lẻ thì tăng cur thêm P, nếu k chẵn thì tăng cur thêm Q, sau đó cộng cur vào tổng.",
        "In ra số hạng thứ N và tổng N số hạng đầu tiên trên cùng một dòng.",
    ],
    "DS027": [
        "Đọc số nguyên dương X và khởi tạo hai số Fibonacci đầu tiên f1 = 1, f2 = 1.",
        "Dùng vòng lặp sinh dần số Fibonacci tiếp theo bằng tổng hai số liền trước cho đến khi f2 >= X.",
        "Kiểm tra nếu X bằng 1 hoặc f2 bằng X thì in YES, ngược lại in NO.",
    ],
    "DS028": [
        "Đọc M và dùng sàng Eratosthenes để xác định tất cả các số nguyên tố trong đoạn từ 2 đến M.",
        "Duyệt từng số nguyên tố p tăng dần từ 2 đến M rồi cộng dồn vào tổng tiền tố tong.",
        "Nếu tong vượt quá M thì dừng ngay; nếu tong vẫn là số nguyên tố thì tăng biến đếm thêm 1.",
        "In ra tổng số lượng tổng tiền tố nguyên tố không vượt quá M.",
    ],
    "DS029": [
        "Đọc số nguyên dương N và gán hằng số chia dư mod = 1000000007.",
        "Áp dụng công thức đóng cho tổng các số tam giác S(1) + S(2) + ... + S(N) = N * (N + 1) * (N + 2) // 6.",
        "Lấy phần dư của tổng vừa tính khi chia cho mod rồi in kết quả.",
    ],
    "DS030": [
        "Đọc N và K, tính số lượng số lẻ so_le = (N + 1) // 2 và số chẵn lớn nhất chan_max không vượt quá N.",
        "Tìm giá trị tại vị trí K: nếu K <= so_le thì là 2 * K - 1, ngược lại lấy chan_max trừ đi 2 lần số bước lùi trong nửa chẵn.",
        "Tìm vị trí mới của số K: nếu K lẻ thì nằm ở (K + 1) // 2, nếu K chẵn thì nằm ở so_le + (chan_max - K) // 2 + 1.",
        "In lần lượt giá trị ở vị trí K và vị trí mới của số K trên hai dòng.",
    ],
    "CK024": [
        "Đọc ba số tự nhiên S, A, B và lưu danh sách 8 tên phần quà theo đúng thứ tự từ ô 0 đến ô 7.",
        "Tính chỉ số ô dừng lại trên vòng tròn 8 ô bằng biểu thức (S + A - B) % 8.",
        "Tra cứu và in ra tên phần quà tương ứng với chỉ số vừa tính.",
    ],
    "CK025": [
        "Đọc hai mốc L và R của đoạn vị trí cần đếm lá cờ màu Xanh (vị trí chia 4 dư 3).",
        "Tính vị trí lá cờ xanh đầu tiên không nhỏ hơn L bằng công thức dau = L + (3 - L % 4) % 4.",
        "Nếu dau > R thì in 0; ngược lại tính số phần tử cấp số cộng công sai 4 là (R - dau) // 4 + 1 rồi in kết quả.",
    ],
    "CK026": [
        "Đọc chu kỳ A, B của hai đồng hồ cát và tổng thời gian T.",
        "Tính tổng số lần lật của cả hai đồng hồ bằng (T // A) + (T // B).",
        "Tính thời gian chờ đến lần lật tiếp theo của từng đồng hồ là A - (T % A) và B - (T % B), rồi lấy giá trị nhỏ hơn.",
        "In ra tổng số lần lật và số phút cần chờ thêm trên cùng một dòng.",
    ],
    "CK027": [
        "Đọc N và rút gọn theo chu kỳ Pisano độ dài 60 bằng cách tính du = N % 60.",
        "Xử lý nhanh trường hợp du = 0 in 0 và du = 1 in 1.",
        "Với du >= 2, sinh các chữ số tận cùng Fibonacci từ vị trí 3 đến du và cộng dồn theo modulo 10.",
        "In ra chữ số tận cùng của tổng N số Fibonacci đầu tiên.",
    ],
    "CK028": [
        "Đọc xâu mẫu đèn S cùng hai thời điểm T1, T2 và lấy độ dài m của xâu S.",
        "Quy đổi T1 và T2 về chỉ số trong xâu mẫu bằng (T1 - 1) % m và (T2 - 1) % m để lấy trạng thái hai đèn.",
        "So sánh hai trạng thái: cùng bằng '1' in CUNG SANG, cùng bằng '0' in CUNG TAT, ngược lại in KHAC NHAU.",
    ],
    "CK029": [
        "Đọc N và giới hạn vòng lặp ở min(N, 9) vì từ 10! trở đi mọi giai thừa đều chia hết cho 100.",
        "Duyệt k từ 1 đến min(N, 9), cập nhật k! mod 100 và cộng dồn vào biến tổng theo modulo 100.",
        "In ra phần dư của tổng giai thừa khi chia cho 100.",
    ],
    "CK030": [
        "Đọc số điểm N trên vòng tròn và độ dài mỗi bước nhảy K.",
        "Tìm ước chung lớn nhất ucln của N và K bằng thuật toán Euclid.",
        "Tính số bước nhảy đến khi quay về 0 là N // ucln và số vòng tròn đầy đủ là K // ucln rồi in ra cùng dòng.",
    ],

    # ==================== BATCH 05B (25 bài) ====================
    "XK024": [
        "Đọc dòng họ tên và tách thành danh sách các từ bằng phương thức split() để loại bỏ mọi khoảng trắng thừa.",
        "Duyệt qua tất cả các từ đứng trước từ cuối cùng, lấy chữ cái đầu viết in hoa ghép thành phần viết tắt.",
        "Chuẩn hóa từ cuối cùng bằng cách viết hoa chữ cái đầu và viết thường các chữ cái còn lại.",
        "Nối phần viết tắt, dấu chấm và từ cuối đã chuẩn hóa rồi in ra màn hình.",
    ],
    "XK025": [
        "Đọc hai xâu ký tự A và B có cùng độ dài và khởi tạo biến đếm vị trí khác nhau bằng 0.",
        "Duyệt chỉ số i từ 0 đến hết độ dài xâu, mỗi khi A[i] khác B[i] thì tăng biến đếm lên 1.",
        "In ra khoảng cách Hamming vừa đếm được.",
    ],
    "XK026": [
        "Đọc xâu S và dùng mảng 26 phần tử để đếm tần suất xuất hiện của từng chữ cái thường từ 'a' đến 'z'.",
        "Đếm số lượng chữ cái có số lần xuất hiện là số lẻ trong mảng tần suất.",
        "Kiểm tra điều kiện xếp đối xứng: nếu có tối đa 1 chữ cái xuất hiện lẻ lần thì in YES, ngược lại in NO.",
    ],
    "XK027": [
        "Đọc xâu S, chuẩn bị tập nguyên âm 'aeiou' và danh sách rỗng lưu kết quả.",
        "Duyệt từng ký tự trong S: nếu không phải nguyên âm thì thêm dấu chấm và ký tự đó vào danh sách kết quả.",
        "Nếu danh sách kết quả rỗng thì in RONG, ngược lại ghép danh sách thành xâu và in ra.",
    ],
    "XK028": [
        "Đọc hai xâu S1 và S2, tạo hai mảng độ dài 26 để đếm số lần xuất hiện của từng chữ cái thường trong mỗi xâu.",
        "Duyệt qua 26 chữ cái từ 'a' đến 'z', cộng dồn độ chênh lệch tuyệt đối |dem1[i] - dem2[i]| vào tổng số ký tự cần xóa.",
        "In ra tổng số phép xóa ít nhất thu được.",
    ],
    "XK029": [
        "Đọc xâu mật thư S, khởi tạo cờ trạng thái dang_doc cùng các biến lưu giá trị số hiện tại, số lớn nhất và số lượng số chẵn.",
        "Duyệt từng ký tự của S: nếu là chữ số thì ghép vào số đang đọc; nếu gặp chữ cái khi đang đọc số thì chốt số đó để cập nhật giá trị lớn nhất và đếm số chẵn rồi đặt lại.",
        "Sau vòng lặp kiểm tra thêm nếu kết thúc xâu vẫn đang đọc dở một số thì cập nhật nốt số cuối cùng đó.",
        "In ra số tự nhiên lớn nhất ở dòng đầu và số lượng số chẵn ở dòng thứ hai.",
    ],
    "TG024": [
        "Đọc giờ phút bắt đầu (h1, m1) và giờ phút kết thúc (h2, m2).",
        "Quy đổi cả hai mốc thời gian sang phút, lấy hiệu hai mốc rồi trừ đi 15 phút giải lao để được thời gian học thực tế.",
        "Đổi số phút thực tế sang giờ bằng phép chia nguyên cho 60 và phút bằng phép chia dư cho 60 rồi in ra.",
    ],
    "TG025": [
        "Đọc tháng M và ngày D từ dữ liệu vào.",
        "Xác định số quý theo công thức (M - 1) // 3 + 1 và kiểm tra D <= 15 để chọn nhãn DAU THANG hay CUOI THANG.",
        "Ghép và in ra chuỗi theo đúng định dạng QUY X - TRANG THAI.",
    ],
    "TG026": [
        "Đọc hai mốc thời gian và quy đổi cả hai mốc sang tổng số giây tính từ 00:00:00.",
        "Duyệt từng giây t từ mốc bắt đầu đến mốc kết thúc, tách ngược lại thành giờ h, phút m và giây s.",
        "Tính tổng 6 chữ số hiển thị của h, m, s và tăng biến đếm nếu tổng đó chia hết cho 9.",
        "In ra tổng số giây thỏa mãn điều kiện.",
    ],
    "TG027": [
        "Đọc N, P, Q, quy đổi mốc giới hạn 11:30 thành 690 phút và tính thời điểm kết thúc buổi đầu tiên là 450 + P phút.",
        "Duyệt các buổi tiếp theo từ buổi 2 đến N: cộng thêm Q phút nghỉ và P phút học để kiểm tra mốc kết thúc mới.",
        "Nếu mốc mới không vượt quá 690 phút thì cập nhật thời điểm kết thúc và tăng số buổi, ngược lại dừng vòng lặp.",
        "In ra số buổi tổ chức được cùng giờ và phút kết thúc của buổi cuối cùng.",
    ],
    "TG028": [
        "Đọc số ngày N và thứ của ngày đầu tiên S.",
        "Tìm chỉ số ngày Chủ Nhật đầu tiên trong đợt là cn_dau = 9 - S.",
        "Nếu N < cn_dau thì in 0; ngược lại áp dụng công thức (N - cn_dau) // 7 + 1 để đếm số ngày Chủ Nhật rồi in ra.",
    ],
    "TG029": [
        "Đọc số ngày D và chu kỳ ghi nhật ký K, tính tổng số giây hoạt động tong_giay = D * 86400.",
        "Tính số bản ghi được tạo kể cả mốc 0 là tong_giay // K + 1 và số giây dư sau bản ghi cuối là tong_giay % K.",
        "In ra số bản ghi ở dòng đầu và số giây dư ở dòng thứ hai.",
    ],
    "DL024": [
        "Đọc số lượng phần tử N và danh sách N số tự nhiên.",
        "Duyệt chỉ số i từ 0 đến N - 2, kiểm tra nếu a[i] % 2 bằng a[i + 1] % 2 thì tăng biến đếm lên 1.",
        "In ra số lượng cặp phần tử liền kề cùng tính chẵn lẻ.",
    ],
    "DL025": [
        "Đọc N và danh sách N số tự nhiên, khởi tạo biến tổng tích lũy bằng 0 và danh sách kết quả rỗng.",
        "Duyệt từng phần tử của dãy, cộng dồn vào biến tổng và lưu chuỗi giá trị tổng vừa cập nhật vào danh sách kết quả.",
        "Ghép các phần tử trong danh sách kết quả cách nhau bởi dấu cách rồi in ra.",
    ],
    "DL026": [
        "Đọc N và danh sách N số tự nhiên.",
        "Duyệt mảng lần thứ nhất để tìm vị trí vi_tri của phần tử có giá trị lớn nhất trong dãy.",
        "Duyệt mảng lần thứ hai bỏ qua vị trí vi_tri để tìm phần tử lớn nhất còn lại (lớn nhì).",
        "In ra phần tử lớn nhì trước rồi đến phần tử lớn nhất theo thứ tự không giảm.",
    ],
    "DL027": [
        "Đọc N và danh sách N số tự nhiên, khởi tạo giá trị lớn nhất phía bên phải max_phai = -1 và biến đếm bằng 0.",
        "Duyệt ngược chỉ số i từ N - 1 về 0: mỗi khi a[i] > max_phai thì tăng biến đếm và cập nhật max_phai = a[i].",
        "In ra tổng số phần tử vượt trội tìm được.",
    ],
    "DL028": [
        "Đọc N và dãy A, tạo mảng đánh dấu độ dài N + 2 vì số nguyên dương nhỏ nhất bị thiếu luôn nằm trong đoạn [1, N + 1].",
        "Duyệt từng phần tử x trong dãy: nếu 1 <= x <= N + 1 thì đánh dấu co[x] = 1.",
        "Duyệt v từ 1 đến N + 1, tìm giá trị đầu tiên có co[v] == 0 rồi in ra màn hình.",
    ],
    "DL029": [
        "Đọc N, M rồi lưu hai dãy số trực tiếp vào hai tập hợp set để tự động loại bỏ phần tử trùng lặp.",
        "Tìm tập giao của hai tập hợp bằng phép toán giao (&).",
        "In số lượng phần tử của tập giao ở dòng thứ nhất và tổng các phần tử của tập giao ở dòng thứ hai.",
    ],
    "DT023": [
        "Đọc A, B và dùng sàng Eratosthenes để đánh dấu toàn bộ các số nguyên tố từ 2 đến A + B.",
        "Dùng hai vòng lặp lồng nhau duyệt mọi cặp (x, y) với 1 <= x <= A và 1 <= y <= B.",
        "Mỗi khi tổng x + y được đánh dấu là số nguyên tố thì tăng biến đếm thêm 1 rồi in kết quả cuối cùng.",
    ],
    "DT024": [
        "Đọc N và K rồi khởi tạo biến đếm bằng 0.",
        "Chỉ duyệt các số chẵn x từ 2 đến N với bước nhảy 2 để đảm bảo chữ số tận cùng luôn chẵn.",
        "Với mỗi số x, tách từng chữ số để tính tổng chữ số; nếu tổng này chia hết cho K thì tăng biến đếm rồi in kết quả.",
    ],
    "DT025": [
        "Đọc số học sinh nam N và số học sinh nữ M, tính tổng số học sinh tong = N + M.",
        "Tính tổng số cách chọn 3 học sinh bất kỳ C(tong, 3), số cách chọn toàn nam C(N, 3) và số cách chọn toàn nữ C(M, 3).",
        "Lấy tổng số cách trừ đi hai trường hợp toàn nam và toàn nữ rồi in ra số cách hợp lệ.",
    ],
    "DT026": [
        "Đọc N và K, chia trước cho mỗi hộp K viên bi nên số viên bi còn lại cần phân phối là con_lai = N - 3 * K.",
        "Áp dụng công thức chia kẹo Euler cho 3 hộp phân biệt với số cách bằng (con_lai + 2) * (con_lai + 1) // 2.",
        "In ra tổng số cách chia bi thỏa mãn.",
    ],
    "DT027": [
        "Đọc N và S, duyệt giá trị phần tử nhỏ nhất a từ 1 đến N - 2.",
        "Với mỗi a, đặt con_lai = S - a và xác định khoảng giá trị hợp lệ của b từ b_min = max(a + 1, con_lai - N) đến b_max = (con_lai - 1) // 2.",
        "Nếu b_max >= b_min thì cộng thêm b_max - b_min + 1 vào biến đếm rồi in tổng kết quả.",
    ],
    "DT028": [
        "Đọc N rồi đếm số lượng số chẵn là N // 2 và số lượng số lẻ là N - N // 2 trong đoạn [1, N].",
        "Tính số cặp cùng chẵn bằng so_chan * (so_chan + 1) // 2 và số cặp cùng lẻ bằng so_le * (so_le + 1) // 2.",
        "Cộng hai kết quả lại và in ra tổng số cặp có tổng chẵn.",
    ],
    "DT029": [
        "Đọc N, nhận xét viên gạch đầu có 3 cách tô và mỗi viên tiếp theo có 2 cách tô khác viên liền trước nên số cách là 3 * 2^(N - 1).",
        "Dùng thuật toán lũy thừa nhị phân để tính 2^(N - 1) chia lấy dư cho 1000000007.",
        "Nhân kết quả lũy thừa với 3, tiếp tục lấy dư cho 1000000007 rồi in ra màn hình.",
    ],

    # ==================== BATCH 05C (25 bài) ====================
    "MP024": [
        "Đọc chiều cao ban đầu H, mức tăng ngày lẻ A, ngày chẵn B và tổng số ngày N.",
        "Khởi tạo chiều cao hiện tại bằng H rồi duyệt từng ngày từ 1 đến N.",
        "Nếu số thứ tự ngày là lẻ thì cộng thêm A, ngược lại là chẵn thì cộng thêm B, cuối cùng in chiều cao sau N ngày.",
    ],
    "MP025": [
        "Đọc số lượt N và xâu kết quả S, khởi tạo tổng điểm, chuỗi vào hiện tại và chuỗi dài nhất đều bằng 0.",
        "Duyệt từng ký tự trong S: nếu gặp 'V' thì tăng chuỗi hiện tại thêm 1, cộng vào tổng điểm và cập nhật kỷ lục chuỗi dài nhất.",
        "Nếu gặp 'T' thì đặt chuỗi hiện tại về 0; sau vòng lặp in ra tổng điểm và độ dài chuỗi dài nhất.",
    ],
    "MP026": [
        "Đọc N và dãy giá trị thẻ, đặt hai con trỏ trai = 0, phai = N - 1 cùng biến cờ luot_an để luân phiên lượt chơi.",
        "Lặp khi trai <= phai: so sánh hai đầu để lấy thẻ lớn hơn (ưu tiên đầu trái nếu bằng nhau) và dịch con trỏ tương ứng vào trong.",
        "Cộng giá trị thẻ vừa chọn vào điểm của An hoặc Bình tùy theo cờ lượt rồi đổi lượt.",
        "In tổng điểm của An ở dòng thứ nhất và tổng điểm của Bình ở dòng thứ hai.",
    ],
    "MP027": [
        "Đọc N, sức chứa C cùng danh sách lượng rác tại từng điểm, khởi tạo số chuyến bằng 1 và lượng rác đang chứa bằng 0.",
        "Duyệt từng điểm gom rác: nếu lượng rác đang chứa cộng thêm điểm mới vượt quá C thì tăng số chuyến lên 1 và bắt đầu thùng mới bằng lượng rác điểm này.",
        "Ngược lại cộng dồn lượng rác vào thùng hiện tại; sau vòng lặp in ra tổng số chuyến đổ rác.",
    ],
    "MP028": [
        "Đọc số ong ban đầu A, số ong tách đàn B và mục tiêu M, khởi tạo số tuần bằng 0 và số ong hiện tại bằng A.",
        "Lặp chừng nào số ong hiện tại nhỏ hơn M: cập nhật số ong bằng so_ong * 2 - B và tăng số tuần thêm 1.",
        "Khi vòng lặp kết thúc, in ra số tuần ít nhất đạt được từ M con ong trở lên.",
    ],
    "MP029": [
        "Đọc số viên sỏi A và B của hai đống sỏi.",
        "Kiểm tra thế cờ đối xứng: nếu A bằng B thì người đi sau luôn bắt chước được nên in BINH THANG.",
        "Ngược lại, An đi trước chỉ cần bốc đúng phần chênh lệch |A - B| ở đống lớn hơn để đưa về cân bằng nên in AN THANG kèm hiệu hai đống.",
    ],
    "LH024": [
        "Đọc chiều dài A, chiều rộng B của mảnh vườn và bề rộng lối đi W.",
        "Tính kích thước hình chữ nhật bao ngoài gồm lối đi ở cả hai phía là A + 2 * W và B + 2 * W.",
        "Lấy diện tích hình chữ nhật bao ngoài trừ đi diện tích mảnh vườn A * B rồi in kết quả.",
    ],
    "LH025": [
        "Đọc tọa độ ba đỉnh (x1, y1), (x2, y2) và (x3, y3) của hình chữ nhật.",
        "So sánh ba hoành độ để chọn giá trị chỉ xuất hiện đúng một lần làm x4.",
        "Tương tự so sánh ba tung độ để chọn giá trị xuất hiện một lần làm y4 rồi in ra tọa độ (x4, y4).",
    ],
    "LH026": [
        "Đọc kích thước M, N và lưu toàn bộ bảng độ cao vào danh sách hai chiều.",
        "Duyệt mọi vị trí góc trên trái (r, c) hợp lệ với 0 <= r < M - 1 và 0 <= c < N - 1.",
        "Tính tổng 4 ô của hình vuông con 2 x 2 tại mỗi vị trí, cập nhật giá trị lớn nhất rồi in kết quả.",
    ],
    "LH027": [
        "Đọc kích thước N của bảng vuông và khởi tạo hai biến tổng đường chéo chính, đường chéo phụ bằng 0.",
        "Duyệt từng hàng i từ 0 đến N - 1: đọc hàng số, cộng phần tử hang[i] vào tổng chéo chính và hang[N - 1 - i] vào tổng chéo phụ.",
        "In tổng đường chéo chính ở dòng đầu và tổng đường chéo phụ ở dòng thứ hai.",
    ],
    "LH028": [
        "Đọc tọa độ hai vùng hình chữ nhật rồi tính số ô s1 và s2 của từng vùng.",
        "Xác định tọa độ vùng giao bằng cách lấy biên trái/trên lớn hơn và biên phải/dưới nhỏ hơn giữa hai vùng.",
        "Nếu vùng giao hợp lệ thì tính số ô giao nhau, ngược lại bằng 0.",
        "Áp dụng công thức s1 + s2 - 2 * giao để đếm số ô chỉ thuộc đúng một vùng rồi in kết quả.",
    ],
    "LH029": [
        "Đọc chiều dài L và chiều rộng W của sân vận động hình chữ nhật.",
        "Tìm ước chung lớn nhất x của L và W bằng thuật toán Euclid để làm khoảng cách lớn nhất D giữa hai cột đèn.",
        "Lấy chu vi sân 2 * (L + W) chia nguyên cho x rồi in ra số cột đèn ít nhất.",
    ],
    "TU023": [
        "Đọc N, K cùng dãy điểm độ ngon của các chiếc bánh rồi sắp xếp dãy tăng dần.",
        "Tính tổng toàn bộ dãy và chọn kích thước phần nhỏ hơn là nho = min(K, N - K) để gom các bánh ít ngon nhất vào phần đó.",
        "Tính tổng nho phần tử nhỏ nhất ở đầu dãy rồi in hiệu lớn nhất bằng tong - 2 * tong_nho.",
    ],
    "TU024": [
        "Đọc N, giá tiền P cùng danh sách mệnh giá xu rồi sắp xếp danh sách giảm dần.",
        "Duyệt lần lượt các đồng xu từ lớn đến bé, cộng dồn mệnh giá và tăng số xu đã chọn cho đến khi tổng đạt ít nhất P thì dừng.",
        "In ra số lượng xu đã dùng và số tiền thừa tong - P trên cùng một dòng.",
    ],
    "TU025": [
        "Đọc N và danh sách thời gian in các tệp rồi sắp xếp theo thứ tự giảm dần.",
        "Khởi tạo tổng thời gian hai máy bằng 0 rồi duyệt từng tệp, luôn giao cho máy có tổng thời gian nhỏ hơn hoặc bằng (ưu tiên máy 1 nếu bằng nhau).",
        "So sánh tổng thời gian của hai máy và in ra giá trị lớn hơn.",
    ],
    "TU026": [
        "Đọc N và danh sách trạng thái các ô đất trên luống hoa.",
        "Duyệt tham lam từng ô i từ trái sang phải: nếu ô đang trống và cả hai ô kề bên trái, bên phải (nếu có) đều trống thì trồng hoa ngay tại ô i.",
        "Đánh dấu a[i] = 1 và tăng biến đếm thêm 1 mỗi khi trồng được, cuối cùng in tổng số khóm hoa trồng thêm.",
    ],
    "TU027": [
        "Đọc N và dãy độ dài bước nhảy tối đa tại từng ô, khởi tạo tầm xa nhất có thể chạm tới xa_nhat = 0.",
        "Duyệt từng vị trí i từ 0 đến N - 1: nếu i vượt quá xa_nhat thì không thể đi tiếp nên đánh dấu thất bại và dừng ngay.",
        "Ngược lại cập nhật xa_nhat = max(xa_nhat, i + a[i]); sau vòng lặp in YES nếu đến được đích, ngược lại in NO.",
    ],
    "TU028": [
        "Đọc số thí sinh N cùng giới hạn mỗi phòng từ A đến B thí sinh.",
        "Tính số phòng nhiều nhất có thể dùng là N // A và số phòng ít nhất theo phép chia làm tròn lên là (N + B - 1) // B.",
        "In ra hiệu giữa số phòng nhiều nhất và số phòng ít nhất.",
    ],
    "TU029": [
        "Đọc N, số ngày D và dãy khối lượng các kiện hàng, đặt khoảng tìm kiếm nhị phân sức chứa từ max(w) đến sum(w).",
        "Tại mỗi giá trị sức chứa thử giua, duyệt dãy kiện hàng để đếm số ngày cần chở bằng cách gom liên tiếp miễn không vượt quá giua.",
        "Nếu số ngày cần dùng không vượt quá D thì thu hẹp biên phải về giua, ngược lại đẩy biên trái lên giua + 1.",
        "Khi hai biên gặp nhau, in ra sức chứa nhỏ nhất tìm được.",
    ],
    "TT024": [
        "Đọc công thức pha một bình (A gam đường, B quả chanh, rót C cốc) và lượng nguyên liệu hiện có X, Y.",
        "Tính số bình tối đa pha được theo đường là X // A và theo chanh là Y // B rồi lấy giá trị nhỏ hơn.",
        "Nhân số bình pha được với C để in ra tổng số cốc nước chanh tối đa.",
    ],
    "TT025": [
        "Đọc số người lớn A, số trẻ em B và đơn giá vé tương ứng P1, P2.",
        "Tính số vé trẻ em được tặng là (A + B) // 10 nhưng giới hạn không vượt quá số trẻ em B.",
        "Tính tổng chi phí bằng A * P1 + (B - duoc_tang) * P2 rồi in số vé miễn phí cùng tổng số tiền.",
    ],
    "TT026": [
        "Đọc tổng số trang P, số trang ngày đầu A, mức tăng D và trần M, khởi tạo số trang đã đọc và số ngày bằng 0.",
        "Lặp khi chưa đọc hết P trang: nếu số trang đọc hôm nay đã đạt trần M hoặc D = 0 thì tính thẳng số ngày còn lại bằng phép chia làm tròn lên rồi kết thúc.",
        "Ngược lại cộng số trang hôm nay vào tổng đã đọc, tăng số ngày thêm 1 và tăng định mức ngày kế tiếp thêm D nhưng không vượt quá M.",
        "In ra tổng số ngày ít nhất đọc hết sách.",
    ],
    "TT027": [
        "Đọc N, hai ngưỡng điểm M, T và danh sách điểm của các học sinh.",
        "Duyệt từng mức điểm: nếu từ T trở lên thì tăng số giải Vàng, ngược lại nếu từ M trở lên thì tăng số giải Bạc.",
        "Tính tổng số ngôi sao bằng vang * 2 + bac rồi in số giải Vàng, Bạc ở dòng đầu và tổng số sao ở dòng hai.",
    ],
    "TT028": [
        "Đọc số giờ T cùng đơn giá giờ H, ngày D và tuần W rồi tối ưu đơn giá thực tế của 1 ngày là min(D, 24 * H) và 1 tuần là min(W, 7 * gia_ngay).",
        "Tách T thành số tuần nguyên, số ngày lẻ và số giờ lẻ còn lại.",
        "So sánh ba phương án chi phí cho phần dư dưới 1 tuần: thuê ngày lẻ cộng giờ lẻ, làm tròn lên thêm một ngày, hoặc thuê trọn một tuần.",
        "Cộng chi phí các tuần nguyên với phương án phần dư rẻ nhất rồi in tổng chi phí tối thiểu.",
    ],
    "TT029": [
        "Đọc năm số nguyên dương N, A, B, C và E.",
        "Tính tổng xu từ N bài tập theo công thức cấp số cộng N * A + B * N * (N - 1) // 2.",
        "Tính thêm tiền thưởng cột mốc (N // C) * E rồi in ra tổng số xu nhận được.",
    ],

    # ==================== BATCH 06A (25 bài) ====================
    "SH030": [
        "Đọc số nguyên dương N, khởi tạo biến tạm bằng N và biến đếm tổng số thừa số nguyên tố bằng 0.",
        "Duyệt các ước thử u từ 2 khi u * u <= tam và dem <= 2: liên tục chia tam cho u và tăng dem mỗi lần chia hết.",
        "Nếu sau vòng lặp phần còn lại tam > 1 thì nó là một thừa số nguyên tố nữa nên tăng dem thêm 1.",
        "Kiểm tra nếu dem == 2 thì in YES, ngược lại in NO.",
    ],
    "SH031": [
        "Đọc ba tổng từng cặp X, Y, Z tương ứng với A + B, B + C và C + A.",
        "Tính tổng của cả ba số bằng công thức tong_ba = (X + Y + Z) // 2.",
        "Suy ra lần lượt A = tong_ba - Y, B = tong_ba - Z, C = tong_ba - X rồi in ra trên cùng một dòng.",
    ],
    "SH032": [
        "Đọc hai cận L và R rồi khởi tạo mảng sàng Eratosthenes từ 0 đến R để tìm toàn bộ số nguyên tố không vượt quá R.",
        "Duyệt từng số x trong đoạn [L, R]: nếu x là số nguyên tố và chữ số tận cùng x % 10 bằng 3 hoặc 7 thì cộng x vào tổng.",
        "In ra tổng các số nguyên tố thỏa mãn điều kiện.",
    ],
    "SH033": [
        "Đọc hai số nguyên dương A và B rồi tìm ước chung lớn nhất u của chúng bằng thuật toán Euclid.",
        "Duyệt các số d từ 1 đến căn bậc hai của u: mỗi khi u chia hết cho d thì cộng cả d và ước đối u // d (nếu khác d) vào biến đếm và biến tổng.",
        "In ra số lượng ước chung ở dòng thứ nhất và tổng các ước chung ở dòng thứ hai.",
    ],
    "SH034": [
        "Đọc số nguyên dương N và khởi tạo kết quả K = 1 để tích lũy các thừa số nguyên tố có số mũ lẻ.",
        "Phân tích N ra thừa số nguyên tố bằng cách thử d = 2 rồi các số lẻ tăng dần khi d * d <= tam, đếm số mũ mu của mỗi thừa số d.",
        "Nếu mu là số lẻ thì nhân thêm d vào K; sau vòng lặp nếu phần còn lại tam > 1 thì cũng nhân thêm tam vào K.",
        "In ra số nguyên dương K nhỏ nhất tìm được.",
    ],
    "SH035": [
        "Đọc N, A, B rồi tìm ước chung lớn nhất của A và B bằng thuật toán Euclid để suy ra bội chung nhỏ nhất bcnn = (A // ucln) * B.",
        "Tính tổng tất cả các bội của A không vượt quá N theo công thức cấp số cộng và tương tự tính tổng các bội của bcnn không vượt quá N.",
        "Lấy tổng các bội của A trừ đi tổng các bội của bcnn rồi in kết quả.",
    ],
    "CS030": [
        "Đọc số N dưới dạng xâu ký tự và khởi tạo xâu rỗng moi để xây dựng số mới.",
        "Duyệt từng ký tự chữ số: nếu chữ số lẻ thì tăng thêm 1 rồi lấy dư theo 10 (số 9 thành 0), nếu chẵn thì giữ nguyên rồi nối vào xâu moi.",
        "Chuyển xâu moi sang kiểu số nguyên bằng int() để tự động bỏ các chữ số 0 ở đầu rồi in ra.",
    ],
    "CS031": [
        "Đọc số nguyên dương N và khởi tạo hai biến đếm số chữ số chẵn và số chữ số lẻ bằng 0.",
        "Dùng vòng lặp chia lấy dư cho 10 để tách từng chữ số, tăng biến đếm chẵn hoặc lẻ tương ứng rồi chia nguyên cho 10.",
        "So sánh hai biến đếm: nếu bằng nhau thì in YES, ngược lại in NO.",
    ],
    "CS032": [
        "Đọc số nguyên dương N và khởi tạo biến đếm số bước thực hiện bằng 0.",
        "Lặp chừng nào N >= 10: tính tích tất cả các chữ số của N, gán lại N bằng tích vừa tìm và tăng số bước lên 1.",
        "Khi N chỉ còn một chữ số, in ra tổng số bước đã thực hiện.",
    ],
    "CS033": [
        "Đọc hai số nguyên dương N và K, khởi tạo xâu kết quả rỗng và biến tạm bằng N.",
        "Lặp khi biến tạm lớn hơn 0: lấy phần dư khi chia cho K ghép lên đầu xâu kết quả rồi chia nguyên biến tạm cho K.",
        "In ra xâu biểu diễn số N trong hệ cơ số K.",
    ],
    "CS034": [
        "Đọc số N dưới dạng xâu và số chữ số cần xóa K, khởi tạo ngăn xếp rỗng và số lượt xóa còn lại bằng K.",
        "Duyệt từng chữ số từ trái sang phải: chừng nào còn lượt xóa và đỉnh ngăn xếp nhỏ hơn chữ số hiện tại thì bật đỉnh ngăn xếp ra và giảm lượt xóa, rồi đẩy chữ số hiện tại vào.",
        "Nếu duyệt hết xâu mà vẫn còn lượt xóa chưa dùng hết thì cắt bỏ đúng số chữ số đó ở cuối ngăn xếp.",
        "Ghép các chữ số còn lại trong ngăn xếp thành xâu rồi in ra số lớn nhất.",
    ],
    "CS035": [
        "Đọc số nguyên dương N.",
        "Tính số lượng bội của 10 là N // 10 và số lượng bội của 100 (có ít nhất hai chữ số 0 tận cùng) là N // 100.",
        "Lấy số bội của 10 trừ đi số bội của 100 để ra lượng số có đúng một chữ số 0 tận cùng rồi in hai kết quả trên cùng dòng.",
    ],
    "DS031": [
        "Đọc số nguyên dương N và khởi tạo biến tổng bằng 0.",
        "Duyệt chỉ số k từ 1 đến N, tính số hạng ngũ giác thứ k bằng k * (3 * k - 1) // 2 rồi cộng dồn vào biến tổng.",
        "In ra tổng N số hạng đầu tiên của dãy số hình ngũ giác.",
    ],
    "DS032": [
        "Đọc N và khởi tạo hai số hạng đầu của dãy Lucas là truoc = 2 và hien = 1.",
        "Duyệt i từ 3 đến N: tính số hạng tiếp theo bằng (truoc + hien) % 1000 rồi dịch chuyển hai biến truoc và hien tiến lên một bước.",
        "In lần lượt phần dư của L_N và L_{N-1} trên cùng một dòng.",
    ],
    "DS033": [
        "Đọc số khởi đầu X và vị trí N, đặt giá trị hiện tại bằng X.",
        "Lặp đúng N - 1 lần: ở mỗi lượt tách từng chữ số của số hiện tại để tính tổng chữ số rồi cộng tổng đó vào số hiện tại.",
        "Sau khi hoàn thành N - 1 bước, in ra giá trị của số hạng thứ N.",
    ],
    "DS034": [
        "Đọc N và duyệt độ dài dãy liên tiếp k bắt đầu từ 2 chừng nào tổng nhỏ nhất k * (k + 1) // 2 <= N.",
        "Với mỗi độ dài k, kiểm tra xem N - k * (k - 1) // 2 có chia hết cho k hay không để tồn tại số bắt đầu nguyên dương.",
        "Nếu tìm thấy ít nhất một độ dài k thỏa mãn thì đánh dấu có thể và dừng ngay, cuối cùng in YES hoặc NO.",
    ],
    "DS035": [
        "Đọc A và N, sử dụng công thức tổng quát của dãy truy hồi x_N = (A + 1) * 2^N - 1.",
        "Dùng thuật toán lũy thừa nhị phân để tính 2^N chia lấy dư cho 1000000007.",
        "Tính ((A + 1) * luy_thua - 1) % 1000000007 rồi in kết quả.",
    ],
    "DS036": [
        "Đọc N và M, tính phần tổng u cho 1 <= X <= N - 1 trực tiếp trong O(1) bằng cách gom các cặp có cùng giá trị a(X).",
        "Tính phần tổng v cho 1 <= X <= M - 1 bằng cách duyệt từng giá trị b tăng dần từ 1, gom đoạn chỉ số [b^2 + 1, min((b + 1)^2, M - 1)] có cùng giá trị b.",
        "Cộng hai tổng u và v rồi in ra kết quả cuối cùng.",
    ],
    "CK031": [
        "Đọc năm dương lịch Y và lập bảng ánh xạ 12 số dư từ 0 đến 11 sang tên 12 con giáp bắt đầu từ CHUOT ứng với năm 2020.",
        "Tính chỉ số tương ứng trong chu kỳ 12 năm bằng biểu thức (Y - 2020) % 12.",
        "Tra cứu và in ra tên con giáp viết hoa không dấu tương ứng.",
    ],
    "CK032": [
        "Đọc bốn số N, A, B, C rồi tách N giây thành số chu kỳ đầy đủ N // 3 và số giây dư N % 3.",
        "Nhân số chu kỳ đầy đủ với tổng (A + B + C), sau đó cộng thêm A nếu dư 1 hoặc cộng thêm A + B nếu dư 2.",
        "In ra tổng số byte đã phát sóng trong N giây đầu tiên.",
    ],
    "CK033": [
        "Đọc số nguyên dương lẻ M, khởi tạo số dư hiện tại bằng 1, độ dài chu kỳ K = 0 và tổng số dư bằng 0.",
        "Lặp cộng số dư hiện tại vào tổng, tăng K thêm 1 rồi nhân đôi số dư theo modulo M cho đến khi quay lại đúng 1 thì dừng.",
        "In ra độ dài chu kỳ K và tổng các số dư trong chu kỳ trên cùng một dòng.",
    ],
    "CK034": [
        "Đọc số cabin N, bước quay K và cabin đích T, đặt vị trí ban đầu tại cabin 1 và số lượt quay bằng 0.",
        "Lặp chừng nào chưa đến cabin T: cập nhật vị trí mới theo công thức vòng tròn (vi_tri - 1 + K) % N + 1 và tăng số lượt quay thêm 1.",
        "In ra số lượt quay ít nhất để đưa cabin T về đúng cổng đón khách.",
    ],
    "CK035": [
        "Đọc xâu ký tự S và lấy độ dài N của xâu.",
        "Duyệt các độ dài chu kỳ thử d từ 1 đến N // 2: chỉ xét những d là ước của N và kiểm tra xem đoạn đầu s[:d] lặp lại N // d lần có khớp đúng xâu S không.",
        "Nếu tìm thấy ít nhất một chu kỳ d thỏa mãn thì in YES, ngược lại in NO.",
    ],
    "CK036": [
        "Đọc S, K, N, X rồi mô phỏng từ bước đầu tiên (S + K) % 100 để lưu toàn bộ chu kỳ lặp lại của trạng thái (dài tối đa 100).",
        "Chia N bước cho độ dài chu kỳ p để lấy số chu kỳ trọn vẹn vong = N // p và phần dư du = N % p.",
        "Duyệt qua một chu kỳ để đếm số lần X xuất hiện trong cả chu kỳ và trong du vị trí đầu tiên.",
        "Tính tổng số lần xuất hiện bằng vong * dem_vong + dem_du rồi in kết quả.",
    ],
    "CK037": [
        "Đọc chu kỳ sáng tắt của hai đèn và thời gian T, tính chu kỳ riêng p1 = A1 + B1, p2 = A2 + B2 rồi tìm chu kỳ chung chu_ky = BCNN(p1, p2).",
        "Chia T cho chu_ky để xác định số chu kỳ nguyên so_vong và phần dư du.",
        "Duyệt từng giây s từ 0 đến chu_ky - 1 để kiểm tra trạng thái sáng của hai đèn, đếm riêng số giây hai đèn cùng sáng và chỉ một đèn sáng cho cả chu kỳ lẫn phần dư.",
        "Nhân số lượng trong một chu kỳ với so_vong, cộng thêm phần dư tương ứng rồi in hai kết quả trên hai dòng.",
    ],

    # ==================== BATCH 06B (25 bài) ====================
    "XK030": [
        "Đọc câu S, tạo mảng đánh dấu 26 chữ cái thường ban đầu đều là False và biến đếm số loại chữ cái bằng 0.",
        "Duyệt từng ký tự của S: nếu là chữ cái thường từ 'a' đến 'z' và chưa xuất hiện trước đó thì đánh dấu đã thấy và tăng biến đếm thêm 1.",
        "Kiểm tra nếu đếm đủ 26 chữ cái phân biệt thì in YES, ngược lại in NO.",
    ],
    "XK031": [
        "Đọc xâu snake_case S và tách thành danh sách các từ dựa theo dấu gạch dưới '_'.",
        "Duyệt từng từ không rỗng trong danh sách, viết in hoa chữ cái đầu tiên ghép với phần còn lại của từ rồi thêm vào danh sách kết quả.",
        "Ghép liền tất cả các từ đã chuyển đổi thành một xâu duy nhất không dấu gạch dưới rồi in ra.",
    ],
    "XK032": [
        "Đọc câu S và tách thành danh sách các từ theo dấu cách đơn.",
        "Duyệt từng từ trong danh sách, duyệt ngược chỉ số ký tự từ cuối về đầu để tạo từ đảo ngược rồi lưu vào danh sách mới.",
        "Ghép các từ đã đảo ngược lại bằng một dấu cách giữ đúng thứ tự ban đầu rồi in ra.",
    ],
    "XK033": [
        "Đọc N và danh sách N xâu ký tự, đồng thời ghi nhận độ dài ngắn nhất trong các xâu.",
        "Duyệt từng vị trí ký tự pos từ 0 đến độ dài ngắn nhất trừ 1: lấy ký tự của xâu đầu tiên làm mẫu rồi so sánh với tất cả các xâu còn lại.",
        "Nếu mọi xâu đều trùng khớp tại pos thì tăng độ dài tiền tố chung thêm 1, ngược lại dừng vòng lặp ngay và in kết quả.",
    ],
    "XK034": [
        "Đọc hai xâu A và B, tạo hai mảng đánh dấu 26 chữ cái để ghi nhận loại chữ cái nào xuất hiện trong A và trong B.",
        "Duyệt qua 26 vị trí chữ cái từ 'a' đến 'z': nếu xuất hiện ở cả hai mảng thì tăng biến chung, nếu chỉ xuất hiện ở đúng một mảng thì tăng biến riêng.",
        "In ra số loại chữ cái chung và số loại chữ cái riêng trên cùng một dòng.",
    ],
    "XK035": [
        "Đọc xâu S và khởi tạo một danh sách làm ngăn xếp rỗng để lưu các ký tự còn giữ lại.",
        "Duyệt từng ký tự ch của S: nếu ngăn xếp khác rỗng và phần tử đỉnh bằng ch thì xóa phần tử đỉnh đi, ngược lại đẩy ch vào đỉnh ngăn xếp.",
        "Sau vòng lặp, nếu ngăn xếp rỗng thì in RONG, ngược lại ghép các ký tự trong ngăn xếp thành xâu và in ra.",
    ],
    "XK036": [
        "Đọc giới hạn K và xâu S, sử dụng kỹ thuật cửa sổ trượt với hai con trỏ trai, phai và từ điển dem lưu tần suất ký tự trong cửa sổ.",
        "Mở rộng đầu phai từng bước để thêm ký tự mới vào từ điển dem; nếu số loại ký tự vượt quá K thì thu hẹp đầu trai và giảm hoặc xóa ký tự ở vị trí trai.",
        "Tại mỗi bước khi cửa sổ hợp lệ, cập nhật độ dài lớn nhất phai - trai + 1 rồi in kết quả cuối cùng.",
    ],
    "TG030": [
        "Đọc giờ phút xuất phát (h1, m1) và giờ phút cập bến (h2, m2), quy đổi cả hai mốc sang số phút từ đầu ngày.",
        "Nếu mốc cập bến nhỏ hơn hoặc bằng mốc xuất phát thì cộng thêm 1440 phút vì tàu đến vào ngày hôm sau.",
        "Lấy hiệu giữa mốc cập bến và mốc xuất phát rồi in ra tổng số phút hành trình.",
    ],
    "TG031": [
        "Đọc danh sách 7 số nguyên là số phút tự học của bảy ngày trong tuần.",
        "Duyệt qua danh sách để cộng dồn thành tổng số phút tự học cả tuần.",
        "Đổi tổng số phút sang số giờ nguyên bằng phép chia nguyên cho 60 và số phút lẻ bằng phép chia dư cho 60 rồi in ra.",
    ],
    "TG032": [
        "Đọc ngày D, tháng M, năm Y và chuẩn bị bảng số ngày từng tháng, cập nhật tháng 2 thành 29 ngày nếu Y là năm nhuận.",
        "Nếu D > 1 thì chỉ cần giảm D đi 1; ngược lại lùi về tháng trước đó.",
        "Khi lùi tháng làm M về 0 thì đổi thành ngày 31 tháng 12 năm Y - 1, còn lại lấy ngày cuối cùng của tháng M mới rồi in theo định dạng DD/MM/YYYY.",
    ],
    "TG033": [
        "Đọc N và tạo mảng hiệu thay_doi kích thước 1442 ứng với các phút trong ngày.",
        "Với mỗi cuộc họp [s, e], tăng thay_doi[s] thêm 1 khi bắt đầu và giảm thay_doi[e] đi 1 khi kết thúc.",
        "Duyệt lần lượt từng phút từ 0 đến 1440 để tính tổng tiền tố số phòng đang dùng tại mỗi thời điểm và cập nhật giá trị lớn nhất cần chuẩn bị.",
    ],
    "TG034": [
        "Đọc hai năm Y1 và Y2, tính tổng số năm là so_nam = Y2 - Y1 + 1.",
        "Áp dụng công thức đếm năm nhuận từ năm 1 đến Y là Y // 4 - Y // 100 + Y // 400 cho Y2 và Y1 - 1 rồi lấy hiệu để tìm số năm nhuận trong đoạn [Y1, Y2].",
        "Tính tổng số ngày bằng so_nam * 365 + tong_nhuan rồi in ra màn hình.",
    ],
    "TG035": [
        "Đọc H, M, K rồi quy đổi thời điểm bắt đầu thành phút bat_dau = H * 60 + M và kết thúc là bat_dau + K * 60.",
        "Với từng mốc rung cố định trong ngày (360, 720 và 1080 phút), đếm số lần xuất hiện trong đoạn [bat_dau, ket_thuc] bằng hiệu giữa số lần tới ket_thuc và số lần tới bat_dau - 1 theo chu kỳ 1440 phút.",
        "Tính giờ kết thúc bằng (H + K) % 24 rồi in tổng số lần rung ở dòng đầu và giờ kết thúc ở dòng hai.",
    ],
    "DL030": [
        "Đọc N và danh sách N số tự nhiên, khởi tạo biến đếm bằng 0.",
        "Duyệt chỉ số i từ 0 đến N - 1, xác định số thứ tự chi_so = i + 1 và kiểm tra nếu a[i] chia hết cho chi_so thì tăng biến đếm.",
        "In ra số lượng phần tử thỏa mãn điều kiện.",
    ],
    "DL031": [
        "Đọc N và dãy A, khởi tạo mảng đánh dấu da_co kích thước N + 1 và cờ hop_le = True.",
        "Duyệt từng phần tử x trong dãy: nếu x nằm ngoài đoạn [1, N] hoặc đã xuất hiện trước đó thì đặt hop_le = False và dừng ngay, ngược lại đánh dấu da_co[x] = True.",
        "Sau vòng lặp, in YES nếu hop_le đúng, ngược lại in NO.",
    ],
    "DL032": [
        "Đọc N và dãy số A, khởi tạo danh sách kq lưu các số khác 0 và biến đếm số lượng phần tử bằng 0.",
        "Duyệt từng phần tử của dãy: nếu bằng 0 thì tăng biến đếm, ngược lại đưa chuỗi biểu diễn phần tử đó vào danh sách kq.",
        "Nối thêm đúng so_khong chuỗi '0' vào cuối danh sách kq rồi in ra trên một dòng.",
    ],
    "DL033": [
        "Đọc N và dãy A, áp dụng thuật toán bỏ phiếu Boyer-Moore để tìm ra một ứng viên duy nhất có khả năng là phần tử đa số.",
        "Duyệt lại toàn bộ dãy A một lần nữa để đếm chính xác số lần xuất hiện của ứng viên vừa tìm được.",
        "Nếu số lần xuất hiện lớn hơn N // 2 thì in giá trị ứng viên, ngược lại in 0.",
    ],
    "DL034": [
        "Đọc N và dãy A rồi nén các phần tử giống nhau đứng liên tiếp thành các khối gồm giá trị và số lượng.",
        "Duyệt qua từng khối để duy trì đoạn liên tiếp hợp lệ chứa tối đa hai giá trị hơn kém nhau 1 (v1 và v2) cùng tổng độ dài hiện tại.",
        "Mỗi khi gặp giá trị mới không thuộc {v1, v2}, kiểm tra xem có ghép được với khối liền trước không để mở đoạn mới, đồng thời luôn cập nhật kỷ lục lớn nhất.",
        "In ra độ dài đoạn con liên tiếp dài nhất thỏa mãn.",
    ],
    "DL035": [
        "Đọc N, Q cùng dãy A rồi xây dựng mảng tổng tiền tố tien_to độ dài N + 1 sao cho tien_to[i + 1] = tien_to[i] + a[i].",
        "Với mỗi truy vấn (L, R), tính nhanh tổng đoạn trong O(1) bằng tien_to[R] - tien_to[L - 1].",
        "Cộng dồn kết quả từng truy vấn vào tổng chung và cập nhật kết quả truy vấn lớn nhất, cuối cùng in hai giá trị trên hai dòng.",
    ],
    "DT030": [
        "Đọc hai mốc A và B rồi khởi tạo biến đếm vé may mắn bằng 0.",
        "Duyệt từng số có 4 chữ số trong đoạn [A, B], tách riêng bốn chữ số hàng nghìn, trăm, chục và đơn vị.",
        "Nếu tổng hai chữ số đầu bằng tổng hai chữ số cuối thì tăng biến đếm thêm 1 rồi in kết quả.",
    ],
    "DT031": [
        "Đọc N và danh sách N số tự nhiên, khởi tạo biến đếm bằng 0.",
        "Duyệt chỉ số i từ 0 đến N - 3, kiểm tra điều kiện cấp số cộng a[i + 1] - a[i] == a[i + 2] - a[i + 1].",
        "Mỗi khi thỏa mãn thì tăng biến đếm thêm 1, sau vòng lặp in tổng số bộ ba tìm được.",
    ],
    "DT032": [
        "Đọc số tiền N và khởi tạo mảng quy hoạch động dp kích thước N + 1 với dp[0] = 1.",
        "Duyệt lần lượt từng mệnh giá đồng xu trong danh sách [1, 2, 5] ở vòng lặp ngoài để không đếm trùng các hoán vị thứ tự.",
        "Với mỗi mệnh giá, duyệt số tiền từ menh_gia đến N và cộng dồn dp[tien] += dp[tien - menh_gia], cuối cùng in dp[N].",
    ],
    "DT033": [
        "Đọc N và K, khởi tạo hàng đầu tiên của tam giác Pascal là [1].",
        "Duyệt từng bậc từ 1 đến N: xây dựng hàng mới với hai đầu bằng 1 và mỗi phần tử ở giữa bằng tổng hai phần tử liền kề ở hàng trước.",
        "Sau khi xây dựng đến hàng thứ N, in ra phần tử hang[K] chính là tổ hợp C(N, K).",
    ],
    "DT034": [
        "Đọc N, M, K rồi chia nguyên và chia dư N, M cho K để biết tần suất mỗi lớp số dư từ 0 đến K - 1.",
        "Tính riêng số cặp cùng chia hết cho K là (N // K) * (M // K) làm giá trị khởi đầu.",
        "Duyệt số dư du từ 1 đến K - 1, tìm số lượng giá trị a có dư du và b có dư bù K - du rồi cộng tích của chúng vào tổng số cặp.",
        "In ra tổng số cặp (a, b) có tổng chia hết cho K.",
    ],
    "DT035": [
        "Đọc N và sử dụng công thức tổ hợp cho số xâu dài N gồm 3 chữ cái có số chữ A chẵn là (3^N + 1) / 2.",
        "Tính 3^N mod (10^9 + 7) bằng hàm pow(3, N, mod) và tính nghịch đảo modulo của 2 là (mod + 1) // 2.",
        "Nhân (3^N + 1) với nghịch đảo của 2 rồi lấy dư cho mod và in ra kết quả.",
    ],

    # ==================== BATCH 06C (25 bài) ====================
    "MP030": [
        "Đọc N, ô xuất phát S, mảng trạng thái bụi và xâu lệnh; chuyển S sang chỉ số 0-based, hút bụi ngay tại ô xuất phát và đặt ô đó về 0.",
        "Duyệt từng ký tự trong xâu lệnh: dịch sang trái nếu gặp 'L' và chưa chạm ô 0, dịch sang phải nếu gặp 'R' và chưa chạm ô N - 1.",
        "Mỗi khi đến ô mới còn bụi (a[vi_tri] == 1), tăng tổng bụi hút được lên 1 và đặt ô đó thành 0, cuối cùng in tổng bụi.",
    ],
    "MP031": [
        "Đọc dung tích tối đa C1, C2, C3 và lượng nước ban đầu W1, W2, W3 của ba bình.",
        "Thực hiện lần lượt ba lượt rót: từ bình 1 sang 2, bình 2 sang 3 và bình 3 sang 1, mỗi lần rót lượng bằng min(nước bình nguồn, chỗ trống bình đích).",
        "Cập nhật giảm nước bình nguồn và tăng nước bình đích sau từng lượt rồi in lượng nước cuối cùng của ba bình.",
    ],
    "MP032": [
        "Đọc N, K cùng dãy sức mạnh các lá bài; chọn lá đầu tiên a[0] làm lá đang giữ đầu hàng với chuỗi thắng ban đầu bằng 0.",
        "Duyệt từng lá bài tiếp theo từ vị trí 1 đến N - 1: nếu lá đang giữ lớn hơn thì tăng chuỗi thắng thêm 1, ngược lại thay lá đang giữ bằng lá mới và đặt chuỗi thắng bằng 1.",
        "Ngay khi chuỗi thắng đạt đúng K thì dừng vòng lặp; nếu duyệt hết dãy thì lá mạnh nhất đã ở đầu hàng và chắc chắn thắng nên in dang_giu.",
    ],
    "MP033": [
        "Đọc N, số giây T và chuyển xâu hàng xếp sang danh sách ký tự để dễ hoán đổi.",
        "Lặp mô phỏng đúng T giây: trong mỗi giây duyệt chỉ số i từ đầu đến cuối hàng, hễ gặp cặp 'B' đứng ngay trước 'G' thì đổi chỗ thành 'G', 'B' và nhảy i tăng thêm 2 để mỗi bạn chỉ đổi tối đa một lần.",
        "Nếu không phải cặp 'BG' thì tăng i thêm 1; sau T giây ghép danh sách lại thành xâu và in ra.",
    ],
    "MP034": [
        "Đọc N, M cùng danh sách M bước chuyền, khởi tạo mảng đếm số lần nhận bóng độ dài N + 1 và đặt vị trí cầm bóng ban đầu ở bạn số 1.",
        "Duyệt từng bước chuyền x: cập nhật vị trí mới trên vòng tròn bằng (hien_tai - 1 + x) % N + 1 và tăng số lần nhận của bạn đó thêm 1.",
        "Duyệt từ bạn số 2 đến N để tìm bạn có số lần nhận bóng nhiều nhất (giữ bạn có số hiệu nhỏ hơn nếu hòa).",
        "In ra số hiệu bạn giữ bóng cuối cùng ở dòng đầu và bạn nhận bóng nhiều nhất ở dòng thứ hai.",
    ],
    "MP035": [
        "Đọc A, B, H, C, T rồi tính tổng lượng nước tăng ròng tích lũy sau T giờ là tong_vao = (A - B) * T.",
        "Kiểm tra nếu tong_vao < H thì mực nước chưa từng chạm trần nên số lần mở van bằng 0.",
        "Ngược lại, vì mỗi lần mở van xả đi C lít nên tổng số lần van kích hoạt đúng bằng (tong_vao - H) // C + 1 rồi in kết quả.",
    ],
    "MP036": [
        "Đọc tổng số kẹo S và đặt khoảng tìm kiếm nhị phân cho số túi k từ 1 đến 20000000.",
        "Ở mỗi bước tìm kiếm, tính tổng kẹo cần cho giua túi là giua * (giua + 1) // 2; nếu không vượt quá S thì ghi nhận giua và tăng biên trái, ngược lại giảm biên phải.",
        "Sau khi tìm được số túi lớn nhất so_tui, tính số kẹo dư là S - so_tui * (so_tui + 1) // 2 rồi in hai số trên cùng dòng.",
    ],
    "LH030": [
        "Đọc tọa độ hai đỉnh đối diện (x1, y1), (x2, y2) và tọa độ điểm cần kiểm tra (px, py).",
        "Chuẩn hóa bốn biên của hình chữ nhật gồm trai = min(x1, x2), phai = max(x1, x2), duoi = min(y1, y2) và tren = max(y1, y2).",
        "Kiểm tra nếu trai <= px <= phai và duoi <= py <= tren thì in YES, ngược lại in NO.",
    ],
    "LH031": [
        "Đọc kích thước M, N, khởi tạo mảng tong_cot gồm N số 0 và biến lon_nhat bằng 0.",
        "Đọc lần lượt từng hàng: vừa tính tổng của hàng hiện tại để cập nhật lon_nhat, vừa cộng từng phần tử vào mảng tong_cot tương ứng.",
        "Duyệt qua mảng tong_cot để cập nhật tiếp giá trị lon_nhat rồi in ra tổng lớn nhất tìm được.",
    ],
    "LH032": [
        "Đọc kích thước M, N và bảng số, đồng thời lưu giá trị nhỏ nhất của từng hàng vào mảng min_hang.",
        "Duyệt theo từng cột j từ 0 đến N - 1 để tìm giá trị lớn nhất của mỗi cột lưu vào mảng max_cot.",
        "Duyệt qua tất cả các ô (i, j) của bảng: mỗi khi bang[i][j] vừa bằng min_hang[i] vừa bằng max_cot[j] thì tăng biến đếm điểm yên ngựa rồi in kết quả.",
    ],
    "LH033": [
        "Đọc kích thước bàn cờ N cùng tọa độ (r, c) của quân mã và khai báo 8 độ dịch chuyển hình chữ L.",
        "Duyệt từng hướng nhảy (dr, dc), tính tọa độ ô đích (nr, nc) = (r + dr, c + dc).",
        "Nếu ô đích nằm trong phạm vi 1 <= nr <= N và 1 <= nc <= N thì tăng số ô hợp lệ lên 1 và cộng nr vào tổng chỉ số hàng, cuối cùng in hai kết quả.",
    ],
    "LH034": [
        "Đọc kích thước sân M, N và độ dài thanh gỗ K.",
        "Nếu K == 1 thì thanh gỗ chiếm đúng một ô nên có M * N cách đặt khác nhau.",
        "Nếu K > 1 thì tính riêng số cách đặt ngang M * (N - K + 1) khi N >= K và số cách đặt dọc N * (M - K + 1) khi M >= K rồi cộng lại in kết quả.",
    ],
    "LH035": [
        "Đọc số lẻ N và tính số vòng xoắn ốc quanh tâm là k = (N - 1) // 2.",
        "Áp dụng công thức đóng cho tổng bốn góc qua k vòng xoắn ốc cộng thêm ô tâm 1 gồm 8k(k + 1)(2k + 1) // 3 + 2k(k + 1) + 4k + 1.",
        "Lấy phần dư của tổng thu được khi chia cho 1000000007 rồi in ra màn hình.",
    ],
    "TU030": [
        "Đọc N, M cùng danh sách kích thước bánh và nhu cầu các bạn nhỏ, sau đó sắp xếp cả hai danh sách tăng dần.",
        "Dùng hai con trỏ i, j duyệt song song từ đầu hai danh sách: nếu bánh hiện tại đáp ứng được nhu cầu bạn đang xét thì tăng biến đếm và dịch cả hai con trỏ.",
        "Nếu bánh quá nhỏ thì chỉ tăng con trỏ i để thử chiếc bánh lớn hơn; kết thúc vòng lặp in số bạn tối đa được thỏa mãn.",
    ],
    "TU031": [
        "Đọc N và danh sách N số tự nhiên, tìm giá trị lớn nhất ban đầu lon_nhat của dãy.",
        "Duyệt từng phần tử x trong dãy và cộng dồn phần chênh lệch (lon_nhat - x) vào tổng số đơn vị cần tăng.",
        "In ra giá trị lớn nhất ban đầu và tổng số đơn vị cần tăng thêm trên cùng một dòng.",
    ],
    "TU032": [
        "Đọc N và danh sách độ dài cạnh các chiếc hộp rồi sắp xếp tăng dần.",
        "Nhận xét các hộp cùng cạnh không thể lồng vào nhau nên số chồng hộp ít nhất chính là tần suất lớn nhất của một kích thước cạnh.",
        "Duyệt dãy đã sắp xếp để đếm độ dài mỗi đoạn phần tử bằng nhau liên tiếp, cập nhật giá trị lớn nhất rồi in kết quả.",
    ],
    "TU033": [
        "Đọc N và dãy 2*N điểm kỹ năng của các học sinh rồi sắp xếp dãy tăng dần.",
        "Ghép tham lam từng cặp đối xứng giữa học sinh điểm thấp thứ i với học sinh điểm cao tương ứng ở vị trí 2*N - 1 - i.",
        "Cập nhật tổng điểm lớn nhất trong tất cả N cặp đã ghép rồi in ra kết quả tối ưu.",
    ],
    "TU034": [
        "Đọc N, số giờ H cùng số kẹo trong từng hộp và đặt khoảng tìm kiếm nhị phân tốc độ ăn K từ 1 đến max(a).",
        "Tại mỗi tốc độ thử giua, tính tổng số giờ cần thiết bằng tổng các phép chia làm tròn lên (x + giua - 1) // giua trên mọi hộp.",
        "Nếu tổng số giờ không vượt quá H thì lưu đáp án giua và thu hẹp biên phải xuống giua - 1, ngược lại tăng biên trái lên giua + 1.",
        "In ra tốc độ ăn K nhỏ nhất thỏa mãn.",
    ],
    "TU035": [
        "Đọc A, B, K và xác định số nhỏ hơn nho = min(A, B) cùng số lớn hơn lon = max(A, B).",
        "Xét bội của K nhỏ nhất lớn hơn hoặc bằng nho là x_tren = ((nho + K - 1) // K) * K để tính tổng bước |A - x_tren| + |B - x_tren|.",
        "Nếu tồn tại bội dương x_duoi = (nho // K) * K thì tính thêm chi phí tương ứng và lấy giá trị nhỏ hơn giữa hai phương án rồi in ra.",
    ],
    "TT030": [
        "Đọc đơn giá ba loại sách P1, P2, P3, mức giảm giá mỗi bộ G và số lượng cần mua A, B, C.",
        "Tính số bộ trọn vẹn ghép được nhiều nhất là so_bo = min(A, B, C) và tổng tiền mua lẻ a*P1 + b*P2 + c*P3.",
        "Lấy tổng tiền mua lẻ trừ đi tổng tiền được giảm so_bo * G rồi in số tiền ít nhất phải trả.",
    ],
    "TT031": [
        "Đọc điểm tổng kết S của thí sinh.",
        "Dùng cấu trúc rẽ nhánh if-elif-else kiểm tra lần lượt các ngưỡng điểm từ cao xuống thấp: 90, 75, 60 và 45.",
        "In ra tên mức giải viết hoa không dấu tương ứng với khoảng điểm của S.",
    ],
    "TT032": [
        "Đọc tổng quỹ M, số phần quà chính K, giá mỗi phần quà P và giá mỗi quyển vở Q.",
        "Tính tiền mua quà chính bằng K * P và số tiền còn lại bằng M - tien_qua.",
        "Tính số quyển vở mua thêm bằng con_lai // Q và tiền thừa cuối bằng con_lai % Q rồi in ba số trên cùng dòng.",
    ],
    "TT033": [
        "Đọc số học sinh N, đơn giá ngày thường P1, cuối tuần P2 cùng mức hoàn tiền R và khởi tạo tổng doanh thu bằng 0.",
        "Duyệt qua từng học sinh: tính tiền gửi a * P1 + b * P2, nếu tổng lượt a + b >= 10 thì trừ đi R đồng hoàn lại rồi cộng vào tổng doanh thu.",
        "In ra tổng số tiền thực thu của bãi xe.",
    ],
    "TT034": [
        "Đọc số tiền tiết kiệm mỗi ngày K, thưởng tuần W, thưởng 30 ngày M và mục tiêu S, đặt khoảng tìm kiếm nhị phân số ngày từ 1 đến (S + K - 1) // K.",
        "Với mỗi số ngày thử ngay, tính tổng tiền tích lũy bằng ngay * K + (ngay // 7) * W + (ngay // 30) * M.",
        "Nếu tổng tiền đạt ít nhất S thì lưu kết quả ngay và thu hẹp biên phải xuống ngay - 1, ngược lại đẩy biên trái lên ngay + 1.",
        "In ra số ngày ít nhất đạt mục tiêu S đồng.",
    ],
    "TT035": [
        "Đọc năng suất A, B, chu kỳ chạy C, thời gian bảo trì D và mục tiêu N hộp sữa.",
        "Tính tổng năng suất mỗi phút nang_suat = A + B và số phút chạy tối thiểu phut_chay = (N + nang_suat - 1) // nang_suat.",
        "Tính số lần nghỉ bảo trì xảy ra trước khi hoàn thành là (phut_chay - 1) // C rồi cộng vào để ra tổng số phút và tính tổng hộp đóng được.",
        "In tổng số phút ít nhất ở dòng thứ nhất và tổng số hộp sữa thực tế đã đóng ở dòng thứ hai.",
    ],
}


COMMENTED_SOLUTIONS = {
    # ==================== BATCH 05C (25 bài) ====================
    "MP024": (
        "# Đọc chiều cao ban đầu, mức tăng ngày lẻ/chẵn và số ngày\n"
        "h, a, b, n = map(int, input().split())\n"
        "cao = h\n"
        "# Duyệt từng ngày để cộng mức tăng tương ứng ngày lẻ hoặc ngày chẵn\n"
        "for ngay in range(1, n + 1):\n"
        "    if ngay % 2 == 1:\n"
        "        cao = cao + a\n"
        "    else:\n"
        "        cao = cao + b\n"
        "print(cao)"
    ),
    "MP025": (
        "# Đọc số lượt ném và xâu kết quả các lượt\n"
        "n = int(input())\n"
        "s = input().strip()\n"
        "tong = 0\n"
        "chuoi = 0\n"
        "dai_nhat = 0\n"
        "# Duyệt từng lượt để cộng điểm theo độ dài chuỗi ném vào liên tiếp\n"
        "for ch in s:\n"
        "    if ch == 'V':\n"
        "        chuoi = chuoi + 1\n"
        "        tong = tong + chuoi\n"
        "        if chuoi > dai_nhat:\n"
        "            dai_nhat = chuoi\n"
        "    else:\n"
        "        # Ném trượt thì đặt lại chuỗi về 0\n"
        "        chuoi = 0\n"
        "print(tong, dai_nhat)"
    ),
    "MP026": (
        "# Đọc số lượng thẻ và danh sách giá trị các thẻ\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "# Hai con trỏ quản lý đầu trái và đầu phải của hàng thẻ còn lại\n"
        "trai = 0\n"
        "phai = n - 1\n"
        "diem_an = 0\n"
        "diem_binh = 0\n"
        "luot_an = True\n"
        "while trai <= phai:\n"
        "    # Chọn thẻ lớn hơn ở hai đầu (ưu tiên đầu trái nếu bằng nhau)\n"
        "    if a[trai] >= a[phai]:\n"
        "        chon = a[trai]\n"
        "        trai = trai + 1\n"
        "    else:\n"
        "        chon = a[phai]\n"
        "        phai = phai - 1\n"
        "    # Cộng điểm cho người đến lượt và đổi lượt chơi\n"
        "    if luot_an:\n"
        "        diem_an = diem_an + chon\n"
        "        luot_an = False\n"
        "    else:\n"
        "        diem_binh = diem_binh + chon\n"
        "        luot_an = True\n"
        "print(diem_an)\n"
        "print(diem_binh)"
    ),
    "MP027": (
        "# Đọc số điểm gom rác, sức chứa thùng và lượng rác từng điểm\n"
        "n, c = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "# Khởi tạo ít nhất 1 chuyến đổ rác cuối hành trình\n"
        "chuyen = 1\n"
        "dang_chua = 0\n"
        "for x in a:\n"
        "    # Nếu gom thêm vượt quá sức chứa thì đổ chuyến hiện tại rồi gom sang thùng mới\n"
        "    if dang_chua + x > c:\n"
        "        chuyen = chuyen + 1\n"
        "        dang_chua = x\n"
        "    else:\n"
        "        dang_chua = dang_chua + x\n"
        "print(chuyen)"
    ),
    "MP028": (
        "# Đọc số ong ban đầu A, số ong tách đàn B và mục tiêu M\n"
        "a, b, m = map(int, input().split())\n"
        "tuan = 0\n"
        "so_ong = a\n"
        "# Mô phỏng từng tuần cho đến khi đàn ong đạt ít nhất M con\n"
        "while so_ong < m:\n"
        "    so_ong = so_ong * 2 - b\n"
        "    tuan = tuan + 1\n"
        "print(tuan)"
    ),
    "MP029": (
        "# Đọc số sỏi của hai đống\n"
        "a, b = map(int, input().split())\n"
        "# Hai đống bằng nhau thì Bình thắng; khác nhau thì An bốc đúng phần chênh lệch\n"
        "if a == b:\n"
        "    print('BINH THANG')\n"
        "elif a > b:\n"
        "    print('AN THANG', a - b)\n"
        "else:\n"
        "    print('AN THANG', b - a)"
    ),
    "LH024": (
        "# Đọc kích thước vườn A, B và bề rộng lối đi W\n"
        "a, b, w = map(int, input().split())\n"
        "# Tính kích thước hình chữ nhật bao ngoài gồm lối đi hai phía\n"
        "dai_ngoai = a + 2 * w\n"
        "rong_ngoai = b + 2 * w\n"
        "# Diện tích lối đi bằng diện tích toàn phần trừ diện tích vườn\n"
        "dien_tich = dai_ngoai * rong_ngoai - a * b\n"
        "print(dien_tich)"
    ),
    "LH025": (
        "# Đọc tọa độ ba đỉnh đã biết của hình chữ nhật\n"
        "x1, y1 = map(int, input().split())\n"
        "x2, y2 = map(int, input().split())\n"
        "x3, y3 = map(int, input().split())\n"
        "# Hoành độ đỉnh thứ tư là giá trị chỉ xuất hiện 1 lần trong ba hoành độ\n"
        "if x1 == x2:\n"
        "    x4 = x3\n"
        "elif x1 == x3:\n"
        "    x4 = x2\n"
        "else:\n"
        "    x4 = x1\n"
        "# Tung độ đỉnh thứ tư là giá trị chỉ xuất hiện 1 lần trong ba tung độ\n"
        "if y1 == y2:\n"
        "    y4 = y3\n"
        "elif y1 == y3:\n"
        "    y4 = y2\n"
        "else:\n"
        "    y4 = y1\n"
        "print(x4, y4)"
    ),
    "LH026": (
        "# Đọc kích thước M x N và toàn bộ bảng độ cao\n"
        "m, n = map(int, input().split())\n"
        "bang = []\n"
        "for i in range(m):\n"
        "    hang = list(map(int, input().split()))\n"
        "    bang.append(hang)\n"
        "# Duyệt mọi hình vuông con 2 x 2 để tìm tổng lớn nhất\n"
        "lon_nhat = 0\n"
        "for r in range(m - 1):\n"
        "    for c in range(n - 1):\n"
        "        tong = bang[r][c] + bang[r][c + 1] + bang[r + 1][c] + bang[r + 1][c + 1]\n"
        "        if tong > lon_nhat:\n"
        "            lon_nhat = tong\n"
        "print(lon_nhat)"
    ),
    "LH027": (
        "# Đọc kích thước bảng vuông và cộng dồn hai đường chéo theo từng hàng\n"
        "n = int(input())\n"
        "chinh = 0\n"
        "phu = 0\n"
        "for i in range(n):\n"
        "    hang = list(map(int, input().split()))\n"
        "    # Ô chéo chính ở cột i, ô chéo phụ ở cột n - 1 - i\n"
        "    chinh = chinh + hang[i]\n"
        "    phu = phu + hang[n - 1 - i]\n"
        "print(chinh)\n"
        "print(phu)"
    ),
    "LH028": (
        "# Đọc tọa độ hai vùng hình chữ nhật\n"
        "r1, c1, r2, c2 = map(int, input().split())\n"
        "r3, c3, r4, c4 = map(int, input().split())\n"
        "# Tính số ô của từng vùng riêng lẻ\n"
        "s1 = (r2 - r1 + 1) * (c2 - c1 + 1)\n"
        "s2 = (r4 - r3 + 1) * (c4 - c3 + 1)\n"
        "# Tìm vùng giao nhau của hai hình chữ nhật\n"
        "trai_r = max(r1, r3)\n"
        "phai_r = min(r2, r4)\n"
        "trai_c = max(c1, c3)\n"
        "phai_c = min(c2, c4)\n"
        "giao = 0\n"
        "if trai_r <= phai_r and trai_c <= phai_c:\n"
        "    giao = (phai_r - trai_r + 1) * (phai_c - trai_c + 1)\n"
        "# Số ô thuộc đúng một vùng bằng tổng hai vùng trừ hai lần phần giao\n"
        "print(s1 + s2 - 2 * giao)"
    ),
    "LH029": (
        "# Đọc chiều dài L và chiều rộng W của sân\n"
        "l, w = map(int, input().split())\n"
        "# Tìm ƯCLN(L, W) bằng thuật toán Euclid để có khoảng cách lớn nhất giữa hai cột\n"
        "x = l\n"
        "y = w\n"
        "while y != 0:\n"
        "    du = x % y\n"
        "    x = y\n"
        "    y = du\n"
        "# Số cột đèn ít nhất bằng chu vi sân chia cho ƯCLN\n"
        "so_cot = 2 * (l + w) // x\n"
        "print(so_cot)"
    ),
    "TU023": (
        "# Đọc N, K và sắp xếp dãy độ ngon tăng dần\n"
        "n, k = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "a.sort()\n"
        "tong = sum(a)\n"
        "# Chọn phần có kích thước nhỏ hơn để gom các bánh ít ngon nhất\n"
        "nho = k\n"
        "if n - k < nho:\n"
        "    nho = n - k\n"
        "tong_nho = 0\n"
        "for i in range(nho):\n"
        "    tong_nho = tong_nho + a[i]\n"
        "# Hiệu lớn nhất bằng tổng phần lớn trừ tổng phần nhỏ = tong - 2 * tong_nho\n"
        "print(tong - 2 * tong_nho)"
    ),
    "TU024": (
        "# Đọc N, giá món quà P và sắp xếp mệnh giá xu giảm dần\n"
        "n, p = map(int, input().split())\n"
        "xu = list(map(int, input().split()))\n"
        "xu.sort(reverse=True)\n"
        "tong = 0\n"
        "dem = 0\n"
        "# Tham lam chọn các đồng xu lớn nhất cho đến khi đủ tiền P\n"
        "for gia in xu:\n"
        "    if tong < p:\n"
        "        tong = tong + gia\n"
        "        dem = dem + 1\n"
        "    else:\n"
        "        break\n"
        "print(dem, tong - p)"
    ),
    "TU025": (
        "# Đọc N và sắp xếp thời gian in các tệp giảm dần\n"
        "n = int(input())\n"
        "t = list(map(int, input().split()))\n"
        "t.sort(reverse=True)\n"
        "may1 = 0\n"
        "may2 = 0\n"
        "# Luôn giao tệp tiếp theo cho máy có tổng thời gian nhỏ hơn (ưu tiên máy 1)\n"
        "for x in t:\n"
        "    if may1 <= may2:\n"
        "        may1 = may1 + x\n"
        "    else:\n"
        "        may2 = may2 + x\n"
        "# Thời điểm hoàn thành chung là thời gian của máy xong muộn hơn\n"
        "if may1 >= may2:\n"
        "    print(may1)\n"
        "else:\n"
        "    print(may2)"
    ),
    "TU026": (
        "# Đọc số ô N và trạng thái ban đầu của luống hoa\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "them = 0\n"
        "# Tham lam trồng hoa ngay khi ô hiện tại và hai ô kề đều trống\n"
        "for i in range(n):\n"
        "    if a[i] == 0:\n"
        "        trai_trong = (i == 0) or (a[i - 1] == 0)\n"
        "        phai_trong = (i == n - 1) or (a[i + 1] == 0)\n"
        "        if trai_trong and phai_trong:\n"
        "            a[i] = 1\n"
        "            them = them + 1\n"
        "print(them)"
    ),
    "TU027": (
        "# Đọc số ô N và độ dài bước nhảy tối đa tại mỗi ô\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "xa_nhat = 0\n"
        "den_duoc = True\n"
        "# Duyệt từng ô để cập nhật tầm xa nhất có thể nhảy tới\n"
        "for i in range(n):\n"
        "    if i > xa_nhat:\n"
        "        den_duoc = False\n"
        "        break\n"
        "    if i + a[i] > xa_nhat:\n"
        "        xa_nhat = i + a[i]\n"
        "if den_duoc:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "TU028": (
        "# Đọc số thí sinh N và giới hạn mỗi phòng từ A đến B thí sinh\n"
        "n, a, b = map(int, input().split())\n"
        "# Nhiều phòng nhất khi xếp ít nhất A em/phòng; ít phòng nhất khi xếp tối đa B em/phòng\n"
        "nhieu_nhat = n // a\n"
        "it_nhat = (n + b - 1) // b\n"
        "print(nhieu_nhat - it_nhat)"
    ),
    "TU029": (
        "# Đọc số kiện hàng N, số ngày tối đa D và khối lượng từng kiện\n"
        "n, d = map(int, input().split())\n"
        "w = list(map(int, input().split()))\n"
        "# Tìm kiếm nhị phân sức chứa nhỏ nhất trên đoạn [max(w), sum(w)]\n"
        "trai = max(w)\n"
        "phai = sum(w)\n"
        "while trai < phai:\n"
        "    giua = (trai + phai) // 2\n"
        "    # Đếm số ngày cần thiết nếu xe có sức chứa bằng giua\n"
        "    ngay = 1\n"
        "    tong = 0\n"
        "    for x in w:\n"
        "        if tong + x > giua:\n"
        "            ngay = ngay + 1\n"
        "            tong = x\n"
        "        else:\n"
        "            tong = tong + x\n"
        "    if ngay <= d:\n"
        "        phai = giua\n"
        "    else:\n"
        "        trai = giua + 1\n"
        "print(trai)"
    ),
    "TT024": (
        "# Đọc công thức pha mỗi bình và lượng đường, chanh hiện có\n"
        "a, b, c = map(int, input().split())\n"
        "x, y = map(int, input().split())\n"
        "# Số bình tối đa bị giới hạn bởi nguyên liệu ít hơn\n"
        "binh_duong = x // a\n"
        "binh_chanh = y // b\n"
        "so_binh = binh_duong\n"
        "if binh_chanh < so_binh:\n"
        "    so_binh = binh_chanh\n"
        "print(so_binh * c)"
    ),
    "TT025": (
        "# Đọc số người lớn, trẻ em và đơn giá vé từng loại\n"
        "a, b = map(int, input().split())\n"
        "p1, p2 = map(int, input().split())\n"
        "# Cứ đủ 10 người tặng 1 vé trẻ em nhưng không vượt quá số trẻ em B\n"
        "duoc_tang = (a + b) // 10\n"
        "if duoc_tang > b:\n"
        "    duoc_tang = b\n"
        "tong_tien = a * p1 + (b - duoc_tang) * p2\n"
        "print(duoc_tang, tong_tien)"
    ),
    "TT026": (
        "# Đọc tổng số trang P, số trang ngày đầu A, mức tăng D và trần M\n"
        "p, a, d, m = map(int, input().split())\n"
        "da_doc = 0\n"
        "ngay = 0\n"
        "hom_nay = a\n"
        "while da_doc < p:\n"
        "    # Khi đã đạt tốc độ tối đa M hoặc không tăng thêm, tính thẳng số ngày còn lại\n"
        "    if hom_nay >= m or d == 0:\n"
        "        con_lai = p - da_doc\n"
        "        ngay = ngay + (con_lai + hom_nay - 1) // hom_nay\n"
        "        da_doc = p\n"
        "    else:\n"
        "        # Cộng số trang đọc hôm nay và tăng định mức cho ngày mai\n"
        "        da_doc = da_doc + hom_nay\n"
        "        ngay = ngay + 1\n"
        "        hom_nay = hom_nay + d\n"
        "        if hom_nay > m:\n"
        "            hom_nay = m\n"
        "print(ngay)"
    ),
    "TT027": (
        "# Đọc số học sinh, hai ngưỡng điểm M, T và danh sách điểm\n"
        "n, m, t = map(int, input().split())\n"
        "diem = list(map(int, input().split()))\n"
        "vang = 0\n"
        "bac = 0\n"
        "# Đếm số học sinh đạt huy hiệu Vàng và huy hiệu Bạc\n"
        "for s in diem:\n"
        "    if s >= t:\n"
        "        vang = vang + 1\n"
        "    elif s >= m:\n"
        "        bac = bac + 1\n"
        "# Mỗi huy hiệu Vàng cần 2 sao, huy hiệu Bạc cần 1 sao\n"
        "sao = vang * 2 + bac\n"
        "print(vang, bac)\n"
        "print(sao)"
    ),
    "TT028": (
        "# Đọc số giờ thuê T và giá thuê theo giờ, ngày, tuần\n"
        "t, h, d, w = map(int, input().split())\n"
        "# Chuẩn hóa đơn giá rẻ nhất cho 1 ngày (24h) và 1 tuần (7 ngày)\n"
        "gia_ngay = d\n"
        "if 24 * h < gia_ngay:\n"
        "    gia_ngay = 24 * h\n"
        "gia_tuan = w\n"
        "if 7 * gia_ngay < gia_tuan:\n"
        "    gia_tuan = 7 * gia_ngay\n"
        "# Tách số tuần nguyên và phần giờ dư dưới 1 tuần\n"
        "so_tuan = t // 168\n"
        "du_tuan = t % 168\n"
        "so_ngay = du_tuan // 24\n"
        "du_gio = du_tuan % 24\n"
        "# So sánh 3 phương án cho phần giờ dư: lẻ ngày+giờ, làm tròn ngày, hoặc trọn tuần\n"
        "pa1 = so_ngay * gia_ngay + du_gio * h\n"
        "pa2 = (so_ngay + 1) * gia_ngay\n"
        "pa3 = gia_tuan\n"
        "them = pa1\n"
        "if pa2 < them:\n"
        "    them = pa2\n"
        "if pa3 < them:\n"
        "    them = pa3\n"
        "print(so_tuan * gia_tuan + them)"
    ),
    "TT029": (
        "# Đọc số bài N, xu khởi đầu A, mức tăng B, chu kỳ mốc C và thưởng mốc E\n"
        "n, a, b, c, e = map(int, input().split())\n"
        "# Tổng xu bài tập theo công thức cấp số cộng và thưởng cột mốc\n"
        "xu_bai = n * a + b * n * (n - 1) // 2\n"
        "xu_moc = (n // c) * e\n"
        "print(xu_bai + xu_moc)"
    ),

    # ==================== BATCH 06B (25 bài) ====================
    "XK030": (
        "# Đọc câu S và khởi tạo mảng đánh dấu 26 chữ cái thường\n"
        "s = input()\n"
        "da_thay = [False] * 26\n"
        "so_loai = 0\n"
        "# Duyệt từng ký tự để đếm số chữ cái phân biệt xuất hiện\n"
        "for ch in s:\n"
        "    if 'a' <= ch <= 'z':\n"
        "        vi_tri = ord(ch) - ord('a')\n"
        "        if not da_thay[vi_tri]:\n"
        "            da_thay[vi_tri] = True\n"
        "            so_loai = so_loai + 1\n"
        "# Đủ 26 chữ cái thì là pangram\n"
        "if so_loai == 26:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "XK031": (
        "# Đọc xâu snake_case và tách thành từng từ theo dấu gạch dưới\n"
        "s = input().strip()\n"
        "cac_tu = s.split('_')\n"
        "ket_qua = []\n"
        "# Viết hoa chữ cái đầu mỗi từ rồi ghép liền sang dạng CamelCase\n"
        "for tu in cac_tu:\n"
        "    if len(tu) > 0:\n"
        "        ket_qua.append(tu[0].upper() + tu[1:])\n"
        "print(''.join(ket_qua))"
    ),
    "XK032": (
        "# Đọc câu S và tách thành danh sách các từ theo dấu cách\n"
        "s = input().strip()\n"
        "danh_sach_tu = s.split(' ')\n"
        "da_dao = []\n"
        "# Đảo ngược từng từ riêng lẻ nhưng giữ nguyên vị trí các từ\n"
        "for tu in danh_sach_tu:\n"
        "    tu_nguoc = ''\n"
        "    for idx in range(len(tu) - 1, -1, -1):\n"
        "        tu_nguoc = tu_nguoc + tu[idx]\n"
        "    da_dao.append(tu_nguoc)\n"
        "print(' '.join(da_dao))"
    ),
    "XK033": (
        "# Đọc N xâu và tìm độ dài của xâu ngắn nhất\n"
        "n = int(input())\n"
        "ds = []\n"
        "ngan_nhat = 10**9\n"
        "for _ in range(n):\n"
        "    s = input().strip()\n"
        "    ds.append(s)\n"
        "    if len(s) < ngan_nhat:\n"
        "        ngan_nhat = len(s)\n"
        "# So sánh từng vị trí ký tự từ đầu cho đến khi có xâu khác biệt\n"
        "do_dai = 0\n"
        "for pos in range(ngan_nhat):\n"
        "    ch = ds[0][pos]\n"
        "    giong = True\n"
        "    for i in range(1, n):\n"
        "        if ds[i][pos] != ch:\n"
        "            giong = False\n"
        "            break\n"
        "    if giong:\n"
        "        do_dai = do_dai + 1\n"
        "    else:\n"
        "        break\n"
        "print(do_dai)"
    ),
    "XK034": (
        "# Đọc hai xâu A, B và đánh dấu các chữ cái xuất hiện ở mỗi xâu\n"
        "a = input().strip()\n"
        "b = input().strip()\n"
        "co_a = [False] * 26\n"
        "co_b = [False] * 26\n"
        "for ch in a:\n"
        "    co_a[ord(ch) - ord('a')] = True\n"
        "for ch in b:\n"
        "    co_b[ord(ch) - ord('a')] = True\n"
        "# Đếm số loại chữ cái chung của cả hai xâu và chỉ thuộc đúng một xâu\n"
        "chung = 0\n"
        "rieng = 0\n"
        "for i in range(26):\n"
        "    if co_a[i] and co_b[i]:\n"
        "        chung = chung + 1\n"
        "    elif co_a[i] or co_b[i]:\n"
        "        rieng = rieng + 1\n"
        "print(chung, rieng)"
    ),
    "XK035": (
        "# Đọc xâu S và dùng ngăn xếp để xóa các cặp ký tự kề nhau giống hệt\n"
        "s = input().strip()\n"
        "ngan_xep = []\n"
        "for ch in s:\n"
        "    # Nếu ký tự hiện tại trùng đỉnh ngăn xếp thì xóa cặp đó đi\n"
        "    if len(ngan_xep) > 0 and ngan_xep[-1] == ch:\n"
        "        ngan_xep.pop()\n"
        "    else:\n"
        "        ngan_xep.append(ch)\n"
        "if len(ngan_xep) == 0:\n"
        "    print('RONG')\n"
        "else:\n"
        "    print(''.join(ngan_xep))"
    ),
    "XK036": (
        "# Đọc giới hạn K loại ký tự và xâu S\n"
        "k = int(input())\n"
        "s = input().strip()\n"
        "# Dùng cửa sổ trượt [trai, phai] và từ điển dem lưu tần suất ký tự\n"
        "dem = {}\n"
        "trai = 0\n"
        "dai_nhat = 0\n"
        "for phai in range(len(s)):\n"
        "    ch = s[phai]\n"
        "    if ch in dem:\n"
        "        dem[ch] = dem[ch] + 1\n"
        "    else:\n"
        "        dem[ch] = 1\n"
        "    # Thu hẹp đầu trái nếu số loại ký tự vượt quá K\n"
        "    while len(dem) > k:\n"
        "        cu = s[trai]\n"
        "        dem[cu] = dem[cu] - 1\n"
        "        if dem[cu] == 0:\n"
        "            del dem[cu]\n"
        "        trai = trai + 1\n"
        "    # Cập nhật độ dài đoạn con hợp lệ dài nhất\n"
        "    do_dai = phai - trai + 1\n"
        "    if do_dai > dai_nhat:\n"
        "        dai_nhat = do_dai\n"
        "print(dai_nhat)"
    ),
    "TG030": (
        "# Đọc giờ phút xuất phát, cập bến và quy đổi cả hai mốc sang phút\n"
        "h1, m1, h2, m2 = map(int, input().split())\n"
        "xuat_phat = h1 * 60 + m1\n"
        "cap_ben = h2 * 60 + m2\n"
        "# Nếu mốc cập bến không lớn hơn mốc xuất phát thì tàu đến vào ngày hôm sau\n"
        "if cap_ben <= xuat_phat:\n"
        "    cap_ben = cap_ben + 1440\n"
        "thoi_gian = cap_ben - xuat_phat\n"
        "print(thoi_gian)"
    ),
    "TG031": (
        "# Đọc số phút tự học của 7 ngày và cộng tổng cả tuần\n"
        "phut_tuan = list(map(int, input().split()))\n"
        "tong_phut = 0\n"
        "for p in phut_tuan:\n"
        "    tong_phut = tong_phut + p\n"
        "# Đổi tổng số phút sang giờ nguyên và phút lẻ\n"
        "so_gio = tong_phut // 60\n"
        "phut_le = tong_phut % 60\n"
        "print(so_gio, phut_le)"
    ),
    "TG032": (
        "# Đọc ngày, tháng, năm và thiết lập số ngày của từng tháng\n"
        "d, m, y = map(int, input().split())\n"
        "ngay_trong_thang = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
        "# Kiểm tra năm nhuận để cập nhật tháng 2 có 29 ngày\n"
        "la_nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
        "if la_nhuan:\n"
        "    ngay_trong_thang[2] = 29\n"
        "# Lùi lại 1 ngày, xử lý chuyển tháng và chuyển năm khi d = 1\n"
        "if d > 1:\n"
        "    d = d - 1\n"
        "else:\n"
        "    m = m - 1\n"
        "    if m == 0:\n"
        "        m = 12\n"
        "        y = y - 1\n"
        "        d = 31\n"
        "    else:\n"
        "        d = ngay_trong_thang[m]\n"
        "print(f'{d:02d}/{m:02d}/{y:04d}')"
    ),
    "TG033": (
        "# Đọc số cuộc họp và dùng mảng hiệu đánh dấu tăng/giảm phòng tại mốc s, e\n"
        "n = int(input())\n"
        "thay_doi = [0] * 1442\n"
        "for _ in range(n):\n"
        "    s, e = map(int, input().split())\n"
        "    thay_doi[s] = thay_doi[s] + 1\n"
        "    thay_doi[e] = thay_doi[e] - 1\n"
        "# Cộng dồn qua từng phút trong ngày để tìm số phòng đồng thời lớn nhất\n"
        "dang_dung = 0\n"
        "can_nhat = 0\n"
        "for phut in range(1441):\n"
        "    dang_dung = dang_dung + thay_doi[phut]\n"
        "    if dang_dung > can_nhat:\n"
        "        can_nhat = dang_dung\n"
        "print(can_nhat)"
    ),
    "TG034": (
        "# Đọc hai mốc năm Y1, Y2 và tính số năm trong đoạn\n"
        "y1, y2 = map(int, input().split())\n"
        "so_nam = y2 - y1 + 1\n"
        "truoc = y1 - 1\n"
        "# Đếm số năm nhuận từ Y1 đến Y2 bằng công thức tổng tiền tố O(1)\n"
        "nhuan_den_y2 = y2 // 4 - y2 // 100 + y2 // 400\n"
        "nhuan_truoc_y1 = truoc // 4 - truoc // 100 + truoc // 400\n"
        "tong_nhuan = nhuan_den_y2 - nhuan_truoc_y1\n"
        "# Mỗi năm thường 365 ngày, mỗi năm nhuận cộng thêm 1 ngày\n"
        "tong_ngay = so_nam * 365 + tong_nhuan\n"
        "print(tong_ngay)"
    ),
    "TG035": (
        "# Đọc thời điểm bắt đầu (H, M) và thời lượng K giờ, quy đổi sang phút\n"
        "h, m, k = map(int, input().split())\n"
        "bat_dau = h * 60 + m\n"
        "ket_thuc = bat_dau + k * 60\n"
        "truoc_bd = bat_dau - 1\n"
        "tong_rung = 0\n"
        "# Đếm số lần rung cho từng mốc 06:00 (360), 12:00 (720) và 18:00 (1080) theo chu kỳ 1440 phút\n"
        "for moc in [360, 720, 1080]:\n"
        "    den_kt = 0\n"
        "    if ket_thuc >= moc:\n"
        "        den_kt = (ket_thuc - moc) // 1440 + 1\n"
        "    truoc = 0\n"
        "    if truoc_bd >= moc:\n"
        "        truoc = (truoc_bd - moc) // 1440 + 1\n"
        "    tong_rung = tong_rung + (den_kt - truoc)\n"
        "# Tính giá trị giờ của thời điểm kết thúc theo đồng hồ 24 giờ\n"
        "gio_kt = (h + k) % 24\n"
        "print(tong_rung)\n"
        "print(gio_kt)"
    ),
    "DL030": (
        "# Đọc N và danh sách N số tự nhiên\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "dem = 0\n"
        "# Đếm số phần tử chia hết cho số thứ tự (tính từ 1) của chính nó\n"
        "for i in range(n):\n"
        "    chi_so = i + 1\n"
        "    if a[i] % chi_so == 0:\n"
        "        dem = dem + 1\n"
        "print(dem)"
    ),
    "DL031": (
        "# Đọc N, dãy A và tạo mảng đánh dấu các số từ 1 đến N\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "da_co = [False] * (n + 1)\n"
        "hop_le = True\n"
        "# Kiểm tra mỗi phần tử đều thuộc [1, N] và không bị trùng lặp\n"
        "for x in a:\n"
        "    if x < 1 or x > n or da_co[x]:\n"
        "        hop_le = False\n"
        "        break\n"
        "    da_co[x] = True\n"
        "if hop_le:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "DL032": (
        "# Đọc N và dãy số A\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "kq = []\n"
        "so_khong = 0\n"
        "# Giữ nguyên thứ tự các số khác 0 và đếm số lượng phần tử bằng 0\n"
        "for x in a:\n"
        "    if x == 0:\n"
        "        so_khong = so_khong + 1\n"
        "    else:\n"
        "        kq.append(str(x))\n"
        "# Bổ sung toàn bộ các số 0 vào cuối danh sách kết quả\n"
        "for _ in range(so_khong):\n"
        "    kq.append('0')\n"
        "print(' '.join(kq))"
    ),
    "DL033": (
        "# Đọc N và dãy A, tìm ứng viên đa số bằng thuật toán Boyer-Moore\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "ung_vien = 0\n"
        "phieu = 0\n"
        "for x in a:\n"
        "    if phieu == 0:\n"
        "        ung_vien = x\n"
        "        phieu = 1\n"
        "    elif x == ung_vien:\n"
        "        phieu = phieu + 1\n"
        "    else:\n"
        "        phieu = phieu - 1\n"
        "# Kiểm tra lại số lần xuất hiện thực tế của ứng viên có vượt quá N // 2 không\n"
        "so_lan = 0\n"
        "for x in a:\n"
        "    if x == ung_vien:\n"
        "        so_lan = so_lan + 1\n"
        "if so_lan > n // 2:\n"
        "    print(ung_vien)\n"
        "else:\n"
        "    print(0)"
    ),
    "DL034": (
        "# Đọc N và dãy chiều cao các cây\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "# Nén các phần tử bằng nhau đứng liên tiếp thành các khối (giá trị, số lượng)\n"
        "khoi_gt = []\n"
        "khoi_sl = []\n"
        "for x in a:\n"
        "    if len(khoi_gt) > 0 and khoi_gt[-1] == x:\n"
        "        khoi_sl[-1] = khoi_sl[-1] + 1\n"
        "    else:\n"
        "        khoi_gt.append(x)\n"
        "        khoi_sl.append(1)\n"
        "# Duyệt các khối để duy trì đoạn dài nhất có tối đa 2 giá trị chênh nhau 1\n"
        "v1 = khoi_gt[0]\n"
        "v2 = -1\n"
        "hien_tai = khoi_sl[0]\n"
        "tot_nhat = hien_tai\n"
        "for i in range(1, len(khoi_gt)):\n"
        "    g = khoi_gt[i]\n"
        "    sl = khoi_sl[i]\n"
        "    if g == v1 or g == v2:\n"
        "        hien_tai = hien_tai + sl\n"
        "    elif v2 == -1 and abs(g - v1) == 1:\n"
        "        v2 = g\n"
        "        hien_tai = hien_tai + sl\n"
        "    elif abs(g - khoi_gt[i - 1]) == 1:\n"
        "        v1 = khoi_gt[i - 1]\n"
        "        v2 = g\n"
        "        hien_tai = khoi_sl[i - 1] + sl\n"
        "    else:\n"
        "        v1 = g\n"
        "        v2 = -1\n"
        "        hien_tai = sl\n"
        "    if hien_tai > tot_nhat:\n"
        "        tot_nhat = hien_tai\n"
        "print(tot_nhat)"
    ),
    "DL035": (
        "# Đọc N, Q cùng dãy A và dựng mảng tổng tiền tố\n"
        "n, q = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "tien_to = [0] * (n + 1)\n"
        "for i in range(n):\n"
        "    tien_to[i + 1] = tien_to[i] + a[i]\n"
        "# Trả lời từng truy vấn [L, R] trong O(1), cộng tổng và tìm giá trị lớn nhất\n"
        "tong_tat_ca = 0\n"
        "lon_nhat = -1\n"
        "for _ in range(q):\n"
        "    l, r = map(int, input().split())\n"
        "    gia_tri = tien_to[r] - tien_to[l - 1]\n"
        "    tong_tat_ca = tong_tat_ca + gia_tri\n"
        "    if gia_tri > lon_nhat:\n"
        "        lon_nhat = gia_tri\n"
        "print(tong_tat_ca)\n"
        "print(lon_nhat)"
    ),
    "DT030": (
        "# Đọc hai cận A, B và duyệt mọi số 4 chữ số trong đoạn [A, B]\n"
        "a, b = map(int, input().split())\n"
        "dem = 0\n"
        "for so in range(a, b + 1):\n"
        "    # Tách riêng bốn chữ số hàng nghìn, trăm, chục, đơn vị\n"
        "    nghin = so // 1000\n"
        "    tram = (so // 100) % 10\n"
        "    chuc = (so // 10) % 10\n"
        "    don_vi = so % 10\n"
        "    if nghin + tram == chuc + don_vi:\n"
        "        dem = dem + 1\n"
        "print(dem)"
    ),
    "DT031": (
        "# Đọc N và dãy số A\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "dem = 0\n"
        "# Kiểm tra từng bộ ba phần tử đứng liên tiếp có tạo thành cấp số cộng không\n"
        "for i in range(n - 2):\n"
        "    if a[i + 1] - a[i] == a[i + 2] - a[i + 1]:\n"
        "        dem = dem + 1\n"
        "print(dem)"
    ),
    "DT032": (
        "# Đọc số tiền N và dùng quy hoạch động đếm số cách đổi xu không tính thứ tự\n"
        "n = int(input())\n"
        "dp = [0] * (n + 1)\n"
        "dp[0] = 1\n"
        "# Duyệt từng mệnh giá ở vòng ngoài để không đếm trùng hoán vị\n"
        "for menh_gia in [1, 2, 5]:\n"
        "    for tien in range(menh_gia, n + 1):\n"
        "        dp[tien] = dp[tien] + dp[tien - menh_gia]\n"
        "print(dp[n])"
    ),
    "DT033": (
        "# Đọc N, K và xây dựng từng hàng của tam giác Pascal đến bậc N\n"
        "n, k = map(int, input().split())\n"
        "hang = [1]\n"
        "for bac in range(1, n + 1):\n"
        "    hang_moi = [1]\n"
        "    # Mỗi phần tử ở giữa bằng tổng hai phần tử kề nhau ở hàng trên\n"
        "    for j in range(1, bac):\n"
        "        hang_moi.append(hang[j - 1] + hang[j])\n"
        "    hang_moi.append(1)\n"
        "    hang = hang_moi\n"
        "print(hang[k])"
    ),
    "DT034": (
        "# Đọc N, M, K và tính thương, số dư để đếm số phần tử theo từng lớp số dư mod K\n"
        "n, m, k = map(int, input().split())\n"
        "qn = n // k\n"
        "rn = n % k\n"
        "qm = m // k\n"
        "rm = m % k\n"
        "# Ghép các cặp cùng chia hết cho K (số dư 0 + 0)\n"
        "tong_cap = qn * qm\n"
        "# Ghép từng lớp số dư du với lớp số dư bù k - du\n"
        "for du in range(1, k):\n"
        "    so_a = qn\n"
        "    if du <= rn:\n"
        "        so_a = so_a + 1\n"
        "    bu = k - du\n"
        "    so_b = qm\n"
        "    if bu <= rm:\n"
        "        so_b = so_b + 1\n"
        "    tong_cap = tong_cap + so_a * so_b\n"
        "print(tong_cap)"
    ),
    "DT035": (
        "# Đọc N và áp dụng công thức (3^N + 1) / 2 mod (10^9 + 7)\n"
        "n = int(input())\n"
        "mod = 1000000007\n"
        "ba_mu_n = pow(3, n, mod)\n"
        "# Nghịch đảo modulo của 2 theo số nguyên tố lẻ mod là (mod + 1) // 2\n"
        "nghich_dao_2 = (mod + 1) // 2\n"
        "ket_qua = ((ba_mu_n + 1) * nghich_dao_2) % mod\n"
        "print(ket_qua)"
    ),

    # ==================== BATCH 06C (25 bài) ====================
    "MP030": (
        "# Đọc số ô N, vị trí xuất phát S, mảng bụi và xâu lệnh điều khiển\n"
        "n, s = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "lenh = input().strip()\n"
        "# Hút bụi ngay tại ô xuất phát (đổi sang chỉ số bắt đầu từ 0)\n"
        "vi_tri = s - 1\n"
        "tong_bui = a[vi_tri]\n"
        "a[vi_tri] = 0\n"
        "# Thực hiện lần lượt từng lệnh di chuyển trái/phải trong biên hành lang\n"
        "for ch in lenh:\n"
        "    if ch == 'L':\n"
        "        if vi_tri > 0:\n"
        "            vi_tri = vi_tri - 1\n"
        "    else:\n"
        "        if vi_tri < n - 1:\n"
        "            vi_tri = vi_tri + 1\n"
        "    if a[vi_tri] == 1:\n"
        "        tong_bui = tong_bui + 1\n"
        "        a[vi_tri] = 0\n"
        "print(tong_bui)"
    ),
    "MP031": (
        "# Đọc dung tích tối đa và lượng nước ban đầu của ba bình\n"
        "c1, c2, c3 = map(int, input().split())\n"
        "w1, w2, w3 = map(int, input().split())\n"
        "# Bước 1: rót từ bình 1 sang bình 2 không làm tràn\n"
        "rot12 = min(w1, c2 - w2)\n"
        "w1 = w1 - rot12\n"
        "w2 = w2 + rot12\n"
        "# Bước 2: rót từ bình 2 sang bình 3\n"
        "rot23 = min(w2, c3 - w3)\n"
        "w2 = w2 - rot23\n"
        "w3 = w3 + rot23\n"
        "# Bước 3: rót từ bình 3 sang bình 1\n"
        "rot31 = min(w3, c1 - w1)\n"
        "w3 = w3 - rot31\n"
        "w1 = w1 + rot31\n"
        "print(w1, w2, w3)"
    ),
    "MP032": (
        "# Đọc số lá bài N, số trận thắng liên tiếp K và sức mạnh từng lá bài\n"
        "n, k = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "# Lá đầu tiên giữ vị trí đầu hàng, so sức dần với các lá kế tiếp\n"
        "dang_giu = a[0]\n"
        "lien_tiep = 0\n"
        "for i in range(1, n):\n"
        "    if dang_giu > a[i]:\n"
        "        lien_tiep = lien_tiep + 1\n"
        "    else:\n"
        "        dang_giu = a[i]\n"
        "        lien_tiep = 1\n"
        "    # Dừng ngay khi có lá bài đạt đủ K trận thắng liên tiếp\n"
        "    if lien_tiep == k:\n"
        "        break\n"
        "print(dang_giu)"
    ),
    "MP033": (
        "# Đọc số học sinh N, số giây T và chuyển hàng xếp sang danh sách ký tự\n"
        "n, t = map(int, input().split())\n"
        "hang = list(input().strip())\n"
        "# Mô phỏng từng giây: mọi cặp 'BG' đứng cạnh nhau đồng thời đổi thành 'GB'\n"
        "for _ in range(t):\n"
        "    i = 0\n"
        "    while i < n - 1:\n"
        "        if hang[i] == 'B' and hang[i + 1] == 'G':\n"
        "            hang[i], hang[i + 1] = 'G', 'B'\n"
        "            # Nhảy qua 2 vị trí để mỗi bạn chỉ đổi chỗ tối đa 1 lần trong giây này\n"
        "            i = i + 2\n"
        "        else:\n"
        "            i = i + 1\n"
        "print(''.join(hang))"
    ),
    "MP034": (
        "# Đọc số học sinh N, số lượt chuyền M và danh sách độ dài bước chuyền\n"
        "n, m = map(int, input().split())\n"
        "buoc = list(map(int, input().split()))\n"
        "dem = [0] * (n + 1)\n"
        "hien_tai = 1\n"
        "# Mô phỏng từng lượt chuyền trên vòng tròn và đếm số lần nhận bóng\n"
        "for x in buoc:\n"
        "    hien_tai = (hien_tai - 1 + x) % n + 1\n"
        "    dem[hien_tai] = dem[hien_tai] + 1\n"
        "# Tìm bạn có số lần nhận bóng nhiều nhất (ưu tiên số hiệu nhỏ nhất nếu hòa)\n"
        "tot_nhat = 1\n"
        "for i in range(2, n + 1):\n"
        "    if dem[i] > dem[tot_nhat]:\n"
        "        tot_nhat = i\n"
        "print(hien_tai)\n"
        "print(tot_nhat)"
    ),
    "MP035": (
        "# Đọc lưu lượng vào A, ra B, mức trần H, lượng xả C và số giờ T\n"
        "a, b, h, c, t = map(int, input().split())\n"
        "# Tính tổng lượng nước tăng ròng tích lũy sau T giờ\n"
        "tang = a - b\n"
        "tong_vao = tang * t\n"
        "# Chưa đạt ngưỡng H thì không mở van; ngược lại tính trực tiếp số lần xả C lít\n"
        "if tong_vao < h:\n"
        "    so_lan = 0\n"
        "else:\n"
        "    so_lan = (tong_vao - h) // c + 1\n"
        "print(so_lan)"
    ),
    "MP036": (
        "# Đọc tổng số viên kẹo S và tìm kiếm nhị phân số túi đầy đủ đóng được\n"
        "s = int(input())\n"
        "trai = 1\n"
        "phai = 20000000\n"
        "so_tui = 0\n"
        "while trai <= phai:\n"
        "    giua = (trai + phai) // 2\n"
        "    # Tổng kẹo cần cho giua túi là 1 + 2 + ... + giua\n"
        "    can = giua * (giua + 1) // 2\n"
        "    if can <= s:\n"
        "        so_tui = giua\n"
        "        trai = giua + 1\n"
        "    else:\n"
        "        phai = giua - 1\n"
        "# Tính số viên kẹo còn dư sau khi đóng đủ so_tui túi\n"
        "du = s - so_tui * (so_tui + 1) // 2\n"
        "print(so_tui, du)"
    ),
    "LH030": (
        "# Đọc hai đỉnh đối diện của hình chữ nhật và tọa độ điểm P\n"
        "x1, y1, x2, y2 = map(int, input().split())\n"
        "px, py = map(int, input().split())\n"
        "# Xác định bốn biên trái, phải, dưới, trên của hình chữ nhật\n"
        "trai = min(x1, x2)\n"
        "phai = max(x1, x2)\n"
        "duoi = min(y1, y2)\n"
        "tren = max(y1, y2)\n"
        "# Kiểm tra điểm P có nằm trong hoặc trên cạnh hình chữ nhật không\n"
        "if trai <= px <= phai and duoi <= py <= tren:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "LH031": (
        "# Đọc kích thước M x N, vừa đọc từng hàng vừa tính tổng hàng và cộng dồn tổng cột\n"
        "m, n = map(int, input().split())\n"
        "tong_cot = [0] * n\n"
        "lon_nhat = 0\n"
        "for i in range(m):\n"
        "    hang = list(map(int, input().split()))\n"
        "    tong_hang = 0\n"
        "    for j in range(n):\n"
        "        tong_hang = tong_hang + hang[j]\n"
        "        tong_cot[j] = tong_cot[j] + hang[j]\n"
        "    if tong_hang > lon_nhat:\n"
        "        lon_nhat = tong_hang\n"
        "# So sánh tiếp với tổng của tất cả các cột để lấy giá trị lớn nhất\n"
        "for j in range(n):\n"
        "    if tong_cot[j] > lon_nhat:\n"
        "        lon_nhat = tong_cot[j]\n"
        "print(lon_nhat)"
    ),
    "LH032": (
        "# Đọc bảng M x N và lưu sẵn giá trị nhỏ nhất trên mỗi hàng\n"
        "m, n = map(int, input().split())\n"
        "bang = []\n"
        "min_hang = []\n"
        "for i in range(m):\n"
        "    hang = list(map(int, input().split()))\n"
        "    bang.append(hang)\n"
        "    min_hang.append(min(hang))\n"
        "# Tìm giá trị lớn nhất trên từng cột\n"
        "max_cot = []\n"
        "for j in range(n):\n"
        "    ln = bang[0][j]\n"
        "    for i in range(1, m):\n"
        "        if bang[i][j] > ln:\n"
        "            ln = bang[i][j]\n"
        "    max_cot.append(ln)\n"
        "# Đếm số ô vừa nhỏ nhất hàng vừa lớn nhất cột (điểm yên ngựa)\n"
        "dem = 0\n"
        "for i in range(m):\n"
        "    for j in range(n):\n"
        "        if bang[i][j] == min_hang[i] and bang[i][j] == max_cot[j]:\n"
        "            dem = dem + 1\n"
        "print(dem)"
    ),
    "LH033": (
        "# Đọc kích thước bàn cờ N, vị trí quân mã (r, c) và 8 bước nhảy hình chữ L\n"
        "n, r, c = map(int, input().split())\n"
        "buoc = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]\n"
        "dem = 0\n"
        "tong_hang = 0\n"
        "# Thử từng nước đi và kiểm tra ô đích có nằm trong bàn cờ 1..N không\n"
        "for dr, dc in buoc:\n"
        "    nr = r + dr\n"
        "    nc = c + dc\n"
        "    if 1 <= nr <= n and 1 <= nc <= n:\n"
        "        dem = dem + 1\n"
        "        tong_hang = tong_hang + nr\n"
        "print(dem, tong_hang)"
    ),
    "LH034": (
        "# Đọc kích thước sân M x N và chiều dài thanh gỗ K\n"
        "m, n, k = map(int, input().split())\n"
        "# Khi K = 1, đặt ngang hay dọc tại cùng một ô là như nhau nên có đúng M * N cách\n"
        "if k == 1:\n"
        "    kq = m * n\n"
        "else:\n"
        "    # Tính riêng số cách đặt nằm ngang và số cách đặt nằm dọc\n"
        "    ngang = 0\n"
        "    if n >= k:\n"
        "        ngang = m * (n - k + 1)\n"
        "    doc = 0\n"
        "    if m >= k:\n"
        "        doc = n * (m - k + 1)\n"
        "    kq = ngang + doc\n"
        "print(kq)"
    ),
    "LH035": (
        "# Đọc kích thước lẻ N và số vòng xoắn ốc quanh tâm k = (N - 1) // 2\n"
        "n = int(input())\n"
        "mod = 1000000007\n"
        "k = (n - 1) // 2\n"
        "# Áp dụng công thức đóng cho tổng các ô trên hai đường chéo bảng xoắn ốc\n"
        "phan1 = 8 * k * (k + 1) * (2 * k + 1) // 3\n"
        "phan2 = 2 * k * (k + 1)\n"
        "phan3 = 4 * k + 1\n"
        "tong = (phan1 + phan2 + phan3) % mod\n"
        "print(tong)"
    ),
    "TU030": (
        "# Đọc kích thước bánh, nhu cầu các bạn nhỏ và sắp xếp cả hai tăng dần\n"
        "n, m = map(int, input().split())\n"
        "banh = list(map(int, input().split()))\n"
        "nhu_cau = list(map(int, input().split()))\n"
        "banh.sort()\n"
        "nhu_cau.sort()\n"
        "# Dùng hai con trỏ ghép tham lam bánh nhỏ nhất đủ đáp ứng bạn có nhu cầu nhỏ nhất\n"
        "i = 0\n"
        "j = 0\n"
        "dem = 0\n"
        "while i < n and j < m:\n"
        "    if banh[i] >= nhu_cau[j]:\n"
        "        dem = dem + 1\n"
        "        i = i + 1\n"
        "        j = j + 1\n"
        "    else:\n"
        "        i = i + 1\n"
        "print(dem)"
    ),
    "TU031": (
        "# Đọc N, dãy số và tìm giá trị lớn nhất ban đầu\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "lon_nhat = max(a)\n"
        "# Cộng tổng phần chênh lệch cần tăng của từng phần tử lên bằng lon_nhat\n"
        "tong_tang = 0\n"
        "for x in a:\n"
        "    tong_tang = tong_tang + (lon_nhat - x)\n"
        "print(lon_nhat, tong_tang)"
    ),
    "TU032": (
        "# Đọc N, độ dài cạnh các hộp và sắp xếp tăng dần\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "a.sort()\n"
        "# Số chồng hộp ít nhất bằng tần suất xuất hiện lớn nhất của cùng một kích thước cạnh\n"
        "it_nhat = 1\n"
        "chuoi = 1\n"
        "for i in range(1, n):\n"
        "    if a[i] == a[i - 1]:\n"
        "        chuoi = chuoi + 1\n"
        "        if chuoi > it_nhat:\n"
        "            it_nhat = chuoi\n"
        "    else:\n"
        "        chuoi = 1\n"
        "print(it_nhat)"
    ),
    "TU033": (
        "# Đọc N, danh sách 2*N điểm kỹ năng và sắp xếp tăng dần\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "a.sort()\n"
        "# Ghép đối xứng học sinh yếu nhất với mạnh nhất để cực tiểu hóa tổng cặp lớn nhất\n"
        "kq = 0\n"
        "for i in range(n):\n"
        "    tong_cap = a[i] + a[2 * n - 1 - i]\n"
        "    if tong_cap > kq:\n"
        "        kq = tong_cap\n"
        "print(kq)"
    ),
    "TU034": (
        "# Đọc số hộp N, số giờ H và số kẹo mỗi hộp\n"
        "n, h = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "# Tìm kiếm nhị phân tốc độ ăn K nhỏ nhất trên đoạn [1, max(a)]\n"
        "trai = 1\n"
        "phai = max(a)\n"
        "kq = phai\n"
        "while trai <= phai:\n"
        "    giua = (trai + phai) // 2\n"
        "    # Tính tổng số giờ cần thiết với tốc độ ăn giua viên/giờ\n"
        "    tong_gio = 0\n"
        "    for x in a:\n"
        "        tong_gio = tong_gio + (x + giua - 1) // giua\n"
        "    if tong_gio <= h:\n"
        "        kq = giua\n"
        "        phai = giua - 1\n"
        "    else:\n"
        "        trai = giua + 1\n"
        "print(kq)"
    ),
    "TU035": (
        "# Đọc A, B, K và xác định số nhỏ hơn, lớn hơn giữa A và B\n"
        "a, b, k = map(int, input().split())\n"
        "nho = min(a, b)\n"
        "lon = max(a, b)\n"
        "# Thử bội của K nhỏ nhất không bé hơn nho\n"
        "x_tren = ((nho + k - 1) // k) * k\n"
        "kq = abs(a - x_tren) + abs(b - x_tren)\n"
        "# Thử thêm bội dương của K lớn nhất không vượt quá nho (nếu tồn tại)\n"
        "q_duoi = nho // k\n"
        "if q_duoi >= 1:\n"
        "    x_duoi = q_duoi * k\n"
        "    chi_phi = abs(a - x_duoi) + abs(b - x_duoi)\n"
        "    if chi_phi < kq:\n"
        "        kq = chi_phi\n"
        "print(kq)"
    ),
    "TT030": (
        "# Đọc đơn giá ba loại sách, mức giảm mỗi bộ G và số lượng cần mua\n"
        "p1, p2, p3, g = map(int, input().split())\n"
        "a, b, c = map(int, input().split())\n"
        "# Số bộ ghép được tối đa bằng số lượng ít nhất trong ba loại sách\n"
        "so_bo = min(a, b, c)\n"
        "tong_le = a * p1 + b * p2 + c * p3\n"
        "phai_tra = tong_le - so_bo * g\n"
        "print(phai_tra)"
    ),
    "TT031": (
        "# Đọc điểm tổng kết S và xét lần lượt các ngưỡng giải từ cao xuống thấp\n"
        "s = int(input())\n"
        "if s >= 90:\n"
        "    print('GIAI NHAT')\n"
        "elif s >= 75:\n"
        "    print('GIAI NHI')\n"
        "elif s >= 60:\n"
        "    print('GIAI BA')\n"
        "elif s >= 45:\n"
        "    print('KHUYEN KHICH')\n"
        "else:\n"
        "    print('CHUA DAT GIAI')"
    ),
    "TT032": (
        "# Đọc tổng quỹ M, số quà chính K, giá quà P và giá mỗi quyển vở Q\n"
        "m, k, p, q = map(int, input().split())\n"
        "# Tính tiền mua quà chính, tiền còn lại, số vở mua thêm và tiền thừa\n"
        "tien_qua = k * p\n"
        "con_lai = m - tien_qua\n"
        "so_vo = con_lai // q\n"
        "tien_thua = con_lai % q\n"
        "print(tien_qua, so_vo, tien_thua)"
    ),
    "TT033": (
        "# Đọc số học sinh N, mức phí ngày thường/cuối tuần và tiền hoàn R\n"
        "n, p1, p2, r = map(int, input().split())\n"
        "tong_thu = 0\n"
        "# Duyệt từng học sinh, trừ tiền hoàn R nếu tổng lượt gửi đạt từ 10 trở lên\n"
        "for _ in range(n):\n"
        "    a, b = map(int, input().split())\n"
        "    tien = a * p1 + b * p2\n"
        "    if a + b >= 10:\n"
        "        tien = tien - r\n"
        "    tong_thu = tong_thu + tien\n"
        "print(tong_thu)"
    ),
    "TT034": (
        "# Đọc tiết kiệm ngày K, thưởng tuần W, thưởng 30 ngày M và mục tiêu S\n"
        "k, w, m, s = map(int, input().split())\n"
        "# Tìm kiếm nhị phân số ngày ít nhất trên đoạn [1, ceil(S / K)]\n"
        "trai = 1\n"
        "phai = (s + k - 1) // k\n"
        "kq = phai\n"
        "while trai <= phai:\n"
        "    ngay = (trai + phai) // 2\n"
        "    # Tính tổng tiền tích lũy sau đúng ngay ngày\n"
        "    tong = ngay * k + (ngay // 7) * w + (ngay // 30) * m\n"
        "    if tong >= s:\n"
        "        kq = ngay\n"
        "        phai = ngay - 1\n"
        "    else:\n"
        "        trai = ngay + 1\n"
        "print(kq)"
    ),
    "TT035": (
        "# Đọc năng suất hai dây chuyền A, B, chu kỳ C, thời gian nghỉ D và mục tiêu N\n"
        "a, b, c, d, n = map(int, input().split())\n"
        "nang_suat = a + b\n"
        "# Số phút vận hành tối thiểu để đóng đạt hoặc vượt N hộp\n"
        "phut_chay = (n + nang_suat - 1) // nang_suat\n"
        "# Số lần nghỉ bảo trì xen giữa trước khi hoàn thành (không tính nghỉ sau phút cuối)\n"
        "so_lan_nghi = (phut_chay - 1) // c\n"
        "tong_phut = phut_chay + so_lan_nghi * d\n"
        "tong_hop = phut_chay * nang_suat\n"
        "print(tong_phut)\n"
        "print(tong_hop)"
    ),
}
