# -*- coding: utf-8 -*-
"""
Lời giải từng bước (STEPS) cho 115 bài thuộc các tệp batch_07a, batch_07b,
batch_07c, batch_08a, batch_08b và lời giải mẫu có chú thích tiếng Việt
(COMMENTED_SOLUTIONS) cho 70 bài chưa có chú thích thuộc batch_07b, batch_07c, batch_08b.
"""

STEPS = {
    # ==================== batch_07a (25 bài) ====================
    "SH036": [
        "Đọc số nguyên dương N và chuyển N sang xâu ký tự để so sánh đọc xuôi ngược.",
        "Kiểm tra nhanh nếu N < 2 hoặc xâu không đối xứng thì kết luận ngay không thỏa mãn.",
        "Ngược lại, duyệt các ước u từ 2 đến căn bậc hai của N để kiểm tra tính nguyên tố.",
        "In ra YES nếu N thỏa mãn cả hai điều kiện, ngược lại in ra NO.",
    ],
    "SH037": [
        "Đọc ba số nguyên dương A, B, C từ dòng dữ liệu đầu vào.",
        "Áp dụng thuật toán Euclid tìm ước chung lớn nhất để tính bội chung nhỏ nhất của A và B, rồi tiếp tục tìm bội chung nhỏ nhất M với C.",
        "Tính tổng ba thương nguyên M // A + M // B + M // C rồi in ra M cùng tổng vừa tìm được.",
    ],
    "SH038": [
        "Đọc hai số nguyên dương L, R và khởi tạo mảng đánh dấu các số hợp lệ từ 0 đến R.",
        "Duyệt i từ 2 đến căn bậc hai của R, với mỗi bình phương i * i thì đánh dấu loại bỏ tất cả các bội của nó đến R.",
        "Đếm số lượng giá trị còn được đánh dấu hợp lệ trong đoạn từ L đến R và in kết quả.",
    ],
    "SH039": [
        "Đọc số nguyên dương chẵn N và dùng sàng Eratosthenes đánh dấu các số nguyên tố từ 2 đến N.",
        "Duyệt p từ 2 đến N // 2, mỗi khi cả p và N - p đều là số nguyên tố thì tăng biến đếm thêm 1.",
        "In ra tổng số cặp số nguyên tố thỏa mãn đếm được.",
    ],
    "SH040": [
        "Đọc số nguyên dương N và duyệt d từ 2 đến căn bậc hai của N để tìm ước nguyên tố nhỏ nhất p_min (nếu không có thì p_min = N).",
        "Tính ước nguyên dương lớn nhất nhỏ hơn N bằng phép chia nguyên N // p_min.",
        "Chia liên tiếp N cho p_min chừng nào còn chia hết để đếm số lần chia, rồi in hai kết quả trên hai dòng.",
    ],
    "SH041": [
        "Đọc bốn số nguyên dương A, P, Q, R từ dữ liệu vào.",
        "Lần lượt áp dụng thuật toán Euclid để tính bội chung nhỏ nhất L của ba số P, Q và R.",
        "Tính số dư của A khi chia cho L; nếu chia hết thì in A, ngược lại làm tròn lên bội kế tiếp là A + L - (A % L).",
    ],
    "SH042": [
        "Đọc số nguyên dương N và nhận xét mỗi thừa số nguyên tố phân biệt của N có 2 cách chọn (đưa trọn lũy thừa về a hoặc về b).",
        "Phân tích N ra thừa số nguyên tố bằng cách chia hết cho 2 rồi duyệt các ước lẻ tới căn bậc hai của phần còn lại, mỗi lần gặp thừa số mới thì nhân kết quả với 2.",
        "Nếu sau vòng lặp phần còn lại vẫn lớn hơn 1 thì đó là một thừa số nguyên tố nữa nên nhân kết quả với 2 rồi in đáp án.",
    ],
    "CS036": [
        "Đọc số nguyên dương N và tạo một tập hợp để ghi nhớ các giá trị đã xuất hiện nhằm phát hiện vòng lặp vô hạn.",
        "Lặp khi số hiện tại khác 1 và chưa có trong tập hợp: lưu nó vào tập hợp rồi tách từng chữ số để tính tổng bình phương làm số mới.",
        "Khi vòng lặp dừng, nếu số hiện tại bằng 1 thì in YES, ngược lại in NO.",
    ],
    "CS037": [
        "Đọc số N dưới dạng xâu ký tự và lưu lại giá trị số nguyên ban đầu của N.",
        "Ghép ký tự cuối cùng, phần giữa và ký tự đầu tiên để tạo xâu mới rồi chuyển sang số nguyên M nhằm tự động bỏ các số 0 vô nghĩa ở đầu.",
        "In ra số mới M và tổng N + M trên cùng một dòng.",
    ],
    "CS038": [
        "Đọc số nguyên dương N và khởi tạo biến đếm bằng 0.",
        "Duyệt từng số x từ 1 đến N, chuyển x thành xâu ký tự và so sánh độ dài xâu với kích thước tập hợp các ký tự của nó.",
        "Nếu hai độ dài bằng nhau thì mọi chữ số của x đôi một khác nhau nên tăng biến đếm lên 1, cuối cùng in kết quả.",
    ],
    "CS039": [
        "Đọc số nguyên dương N và chuẩn bị hai danh sách tương ứng các mốc giá trị và ký hiệu La Mã theo thứ tự giảm dần.",
        "Duyệt từng mốc giá trị, chừng nào N còn lớn hơn hoặc bằng mốc đó thì ghép ký hiệu vào kết quả và trừ N đi giá trị tương ứng.",
        "Nối các ký hiệu đã thu được thành xâu hoàn chỉnh và in ra màn hình.",
    ],
    "CS040": [
        "Đọc xâu số La Mã S và lập bảng tra giá trị thập phân cho bảy ký tự I, V, X, L, C, D, M.",
        "Duyệt từng vị trí i trong xâu S: nếu giá trị tại vị trí i nhỏ hơn giá trị tại vị trí i + 1 thì trừ đi khỏi tổng, ngược lại thì cộng vào tổng.",
        "Sau khi duyệt hết xâu S, in ra tổng giá trị thập phân thu được.",
    ],
    "CS041": [
        "Đọc số nguyên dương N và xét lần lượt từng hàng thập phân bac = 1, 10, 100, ... không vượt quá N.",
        "Tại mỗi hàng, tách N thành phần cao (bên trái), chữ số hiện tại và phần thấp (bên phải).",
        "Tùy chữ số hiện tại bằng 0, bằng 1 hay lớn hơn 1 mà cộng số lần xuất hiện chữ số 1 ở hàng đó vào biến đếm, rồi in tổng kết quả.",
    ],
    "DS037": [
        "Đọc số nguyên dương N và khởi tạo tổng bằng 0, số lẻ đầu tiên bằng 1, chỉ số hàng bằng 1.",
        "Lặp khi chỉ số hàng chưa vượt quá N: cộng tích của hàng hiện tại với số lẻ tương ứng vào tổng, sau đó tăng số lẻ thêm 2 và tăng hàng thêm 1.",
        "In ra giá trị tổng S sau khi kết thúc vòng lặp.",
    ],
    "DS038": [
        "Đọc số nguyên dương N, đặt mod = 10007 và khởi tạo hai số hạng đầu P_0 = 0, P_1 = 1 cùng tổng ban đầu bằng 1.",
        "Lặp từ 2 đến N: tính số hạng mới (2 * P_{k-1} + P_{k-2}) mod 10007, cộng dồn vào tổng theo modulo 10007 và cập nhật hai số hạng gần nhất.",
        "In ra P_N mod 10007 và tổng chia dư cho 10007 trên cùng một dòng.",
    ],
    "DS039": [
        "Đọc A, B, N, lưu hai số hạng đầu vào danh sách và dùng từ điển ghi nhớ vị trí xuất hiện đầu tiên của mỗi cặp hai số liên tiếp.",
        "Lặp sinh số hạng mới bằng tổng chữ số hai số liền trước; nếu cặp hai số cuối đã gặp trước đó thì tính độ dài chu kỳ để lấy ngay phần tử thứ N.",
        "Nếu chưa lặp chu kỳ trước vị trí N thì lấy trực tiếp phần tử thứ N trong danh sách và in kết quả.",
    ],
    "DS040": [
        "Đọc hai vị trí L, R và dùng sàng Eratosthenes đánh dấu các số nguyên tố đến giới hạn 50 000.",
        "Thu thập tất cả các số nguyên tố theo thứ tự tăng dần vào một danh sách.",
        "Lấy p_L, p_R theo chỉ số L - 1 và R - 1, tính tổng đoạn con từ L - 1 đến R rồi in hai dòng kết quả.",
    ],
    "DS041": [
        "Đọc số nguyên dương N và tìm lũy thừa lớn nhất của 2 không vượt quá N làm số đầu nhóm (dau).",
        "Xác định số cuối nhóm là cuoi = 2 * dau - 1 và số phần tử trong nhóm đúng bằng dau.",
        "Tính tổng cấp số cộng ((dau + cuoi) * dau // 2) rồi chia lấy dư cho 1 000 000 007 và in kết quả.",
    ],
    "DS042": [
        "Đọc số nguyên dương N và dùng tìm kiếm nhị phân tìm số nhóm đầy đủ lớn nhất k thỏa mãn k * (k + 1) // 2 <= N.",
        "Tính số phần tử dư ở nhóm chưa đầy đủ là du = N - k * (k + 1) // 2.",
        "Áp dụng công thức tổng k nhóm đầy đủ k * (k + 1) * (k + 2) // 6 cộng tổng phần dư du * (du + 1) // 2, lấy dư cho 1 000 000 007 và in ra.",
    ],
    "CK038": [
        "Đọc ba số S, K, N và lưu 7 tên nốt nhạc DO, RE, MI, FA, SOL, LA, SI theo chỉ số từ 0 đến 6.",
        "Tính tổng số bước tiến sau nhịp đầu là (N - 1) * K rồi xác định chỉ số vòng tròn bằng (S - 1 + buoc) % 7.",
        "Tra tên nốt nhạc tương ứng với chỉ số vừa tính và in ra màn hình.",
    ],
    "CK039": [
        "Đọc ba số nguyên dương P, Q và T.",
        "Dùng thuật toán Euclid tìm ước chung lớn nhất của P và Q để suy ra bội chung nhỏ nhất BCNN(P, Q).",
        "Áp dụng nguyên lý bù trừ tính T // P + T // Q - T // BCNN rồi in kết quả.",
    ],
    "CK040": [
        "Đọc ba chữ số ban đầu a, b, c và số bước xoay K.",
        "Tính trực tiếp chữ số mới của từng bánh xoay sau K bước bằng phép chia lấy dư cho 10: (a + K) % 10, (b + 2K) % 10 và (c + 3K) % 10.",
        "Cộng ba chữ số mới lại rồi in cả bốn số trên cùng một dòng.",
    ],
    "CK041": [
        "Đọc chữ số khởi đầu d, hệ số nhân k và số lượng phần tử N.",
        "Mô phỏng nhân lặp lấy chữ số tận cùng (hien * k) % 10 và dùng từ điển đánh dấu vị trí để phát hiện chu kỳ lặp.",
        "Nếu N nhỏ hơn hoặc bằng độ dài đoạn đã sinh thì tính tổng trực tiếp N phần tử đầu; ngược lại tách thành đoạn mở đầu, số chu kỳ nguyên và phần dư để tính tổng rồi in ra.",
    ],
    "CK042": [
        "Đọc xâu nhị phân S độ dài M cùng hai vị trí L và R.",
        "Xây dựng mảng tổng tiền tố pref đếm số ký tự '1' trên các tiền tố của một chu kỳ S.",
        "Tính số ký tự '1' từ vị trí 1 đến R và từ 1 đến L - 1 dựa theo số chu kỳ trọn vẹn và phần dư, rồi in hiệu hai giá trị.",
    ],
    "CK043": [
        "Đọc M, K, N cùng danh sách điểm thưởng của M trạm, rồi dùng thuật toán Euclid tìm UCLN(M, K % M) để tính độ dài chu kỳ trạm M // UCLN.",
        "Xét tổng cộng N + 1 lượt nhận điểm (kể cả trạm xuất phát 0), tách thành số vòng chu kỳ trọn vẹn và số bước dư.",
        "Duyệt đúng một chu kỳ để tính tổng điểm một vòng và tổng điểm phần dư, sau đó tính tổng điểm toàn bộ cùng trạm dừng cuối (N * (K % M)) % M rồi in hai dòng.",
    ],

    # ==================== batch_07b (25 bài) ====================
    "XK037": [
        "Đọc hai xâu ký tự A và B rồi loại bỏ khoảng trắng thừa ở hai đầu.",
        "Kiểm tra đồng thời hai điều kiện: A và B có cùng độ dài và A xuất hiện như xâu con trong xâu ghép B + B.",
        "In ra YES nếu cả hai điều kiện cùng đúng, ngược lại in ra NO.",
    ],
    "XK038": [
        "Đọc xâu ký tự S và khởi tạo tổng điểm cùng giá trị lớn nhất bằng 0.",
        "Duyệt từng ký tự ch trong S, tính điểm vị trí ord(ch) - ord('a') + 1 rồi cộng vào tổng và cập nhật điểm lớn nhất.",
        "In ra tổng điểm và giá trị lớn nhất tìm được trên cùng một dòng.",
    ],
    "XK039": [
        "Đọc xâu S và lập bảng ánh xạ 26 phím số tương ứng lần lượt cho các chữ cái từ 'A' đến 'Z'.",
        "Duyệt từng ký tự trong S, tra chữ số tương ứng theo chỉ số ord(ch) - ord('A') và thêm vào danh sách kết quả.",
        "Ghép toàn bộ danh sách chữ số thành chuỗi hoàn chỉnh và in ra màn hình.",
    ],
    "XK040": [
        "Đọc xâu S và tạo mảng 26 phần tử để đếm tần suất xuất hiện của từng chữ cái từ 'a' đến 'z'.",
        "Duyệt từng ký tự trong S để tăng bộ đếm tại vị trí tương ứng.",
        "Với mỗi chữ cái xuất hiện c lần, cộng số xâu con đầu cuối giống nhau là c * (c + 1) // 2 vào tổng rồi in kết quả.",
    ],
    "XK041": [
        "Đọc hai xâu A và B cùng độ dài, tạo hai từ điển để lưu ánh xạ hai chiều giữa các ký tự của A và B.",
        "Duyệt từng vị trí i: nếu ký tự đã có ánh xạ trước đó nhưng khác với ký tự hiện tại ở một trong hai chiều thì đánh dấu không hợp lệ và dừng ngay.",
        "Ngược lại lưu cặp ánh xạ mới; kết thúc vòng lặp in YES nếu hợp lệ và NO nếu không hợp lệ.",
    ],
    "XK042": [
        "Đọc xâu S và khởi tạo đoạn dài nhất tốt nhất cùng đoạn hiện tại đều bắt đầu từ ký tự đầu tiên với độ dài 1, vị trí 1.",
        "Duyệt từ vị trí thứ hai đến cuối xâu: nếu ký tự giống ký tự liền trước thì tăng độ dài hiện tại, ngược lại đặt lại độ dài bằng 1 và vị trí bắt đầu là i + 1.",
        "Mỗi khi độ dài hiện tại lớn hơn hẳn độ dài tốt nhất thì cập nhật kết quả, cuối cùng in ký tự, độ dài và vị trí bắt đầu.",
    ],
    "TG036": [
        "Đọc giờ, phút bắt đầu và kết thúc của hai khung giờ trên hai dòng.",
        "Quy đổi cả bốn mốc thời gian về số phút tính từ 0 giờ 0 phút trong ngày.",
        "Tính thời gian giao nhau bằng min(kt1, kt2) - max(bd1, bd2); nếu đạt từ 1 phút trở lên thì in YES, ngược lại in NO.",
    ],
    "TG037": [
        "Đọc ngày tháng bắt đầu (D1, M1), kết thúc (D2, M2) và khai báo bảng số ngày của 12 tháng trong năm không nhuận.",
        "Mô phỏng duyệt từng ngày bắt đầu từ (D1, M1): nếu số ngày chẵn thì tăng biến đếm thêm 1, dừng vòng lặp ngay khi chạm tới (D2, M2).",
        "Tăng ngày lên 1 sau mỗi bước (nếu vượt quá số ngày của tháng thì chuyển sang ngày 1 tháng kế tiếp), cuối cùng in biến đếm.",
    ],
    "TG038": [
        "Đọc D, M, Y và kiểm tra điều kiện năm nhuận để xác định số ngày tối đa max_d của tháng M.",
        "Xác định ngày mai và nhãn chuyển kỳ theo ba trường hợp: còn trong tháng (CUNG THANG), hết tháng nhưng chưa hết năm (SANG THANG MOI), hoặc hết ngày 31/12 (SANG NAM MOI).",
        "Định dạng ngày và tháng đủ 2 chữ số, năm đủ 4 chữ số bằng zfill rồi in hai dòng kết quả.",
    ],
    "TG039": [
        "Đọc N, H, M cùng danh sách thời lượng các bài tập rồi sắp xếp danh sách thời lượng tăng dần.",
        "Quy đổi quỹ thời gian ra phút là H * 60 + M và duyệt tham lam chọn từng bài tập ngắn nhất chừng nào tổng thời gian chưa vượt quỹ.",
        "In ra số bài tập tối đa hoàn thành được và số phút còn thừa (quỹ trừ thời gian đã dùng).",
    ],
    "TG040": [
        "Đọc ngày D, giờ H và phút M của thời điểm kết thúc.",
        "Quy đổi toàn bộ khoảng thời gian từ 00:00 ngày 1 đến thời điểm đã cho thành tổng số phút (D - 1) * 1440 + H * 60 + M.",
        "Vì hai kim trùng nhau sau mỗi 720 / 11 phút và trùng ngay mốc đầu 00:00, tính số lần trùng bằng (tong_phut * 11) // 720 + 1 rồi in ra.",
    ],
    "TG041": [
        "Đọc hai mốc ngày tháng năm (D1, M1, Y1) và (D2, M2, Y2).",
        "Chuyển tháng 1 và tháng 2 thành tháng 13 và tháng 14 của năm liền trước để đưa ngày nhuận về cuối năm tính toán.",
        "Áp dụng công thức lịch Gregory quy đổi mỗi mốc sang số thứ tự ngày tuyệt đối rồi in hiệu giữa hai mốc.",
    ],
    "DL036": [
        "Đọc số phần tử N và danh sách dãy số a.",
        "Duyệt chỉ số i từ 1 đến N - 1, cộng dồn giá trị tuyệt đối hiệu |a[i] - a[i - 1]| vào biến tổng.",
        "In ra tổng chênh lệch giữa các phần tử liền kề.",
    ],
    "DL037": [
        "Đọc N, danh sách a và tính hiệu chuẩn hieu = a[1] - a[0].",
        "Duyệt các chỉ số từ 2 đến N - 1 để kiểm tra xem a[i] - a[i - 1] có luôn bằng hiệu chuẩn hay không; nếu khác thì đánh dấu sai và dừng ngay.",
        "In ra YES nếu toàn bộ dãy giữ nguyên công sai, ngược lại in ra NO.",
    ],
    "DL038": [
        "Đọc N, K, danh sách a và khởi tạo biến đếm nhóm nhỏ hơn K, tổng nhóm nhỏ hơn K cùng tổng nhóm lớn hơn hoặc bằng K.",
        "Duyệt từng phần tử x của dãy: nếu x < K thì tăng biến đếm và cộng x vào tổng nhỏ, ngược lại cộng x vào tổng lớn.",
        "In cả ba giá trị kết quả trên cùng một dòng.",
    ],
    "DL039": [
        "Đọc N, danh sách a và khởi tạo tổng đoạn chẵn hiện tại cùng tổng lớn nhất bằng 0.",
        "Duyệt từng phần tử x: nếu x là số chẵn thì cộng vào tổng hiện tại và cập nhật tổng lớn nhất, ngược lại gặp số lẻ thì đặt lại tổng hiện tại về 0.",
        "In ra tổng lớn nhất tìm được sau khi duyệt hết dãy.",
    ],
    "DL040": [
        "Đọc số phần tử N và danh sách các số tự nhiên a.",
        "Dùng hai vòng lặp lồng nhau duyệt mọi cặp chỉ số (i, j) với 0 <= i < j < N.",
        "Mỗi khi thấy a[i] > a[j] thì tăng biến đếm cặp nghịch thế lên 1, cuối cùng in kết quả.",
    ],
    "DL041": [
        "Đọc N, K, danh sách a và dùng kỹ thuật hai con trỏ (trai, phai) để duy trì tổng đoạn con liên tiếp.",
        "Mở rộng đầu phải từng bước; mỗi khi tổng đoạn đạt từ K trở lên thì cập nhật đoạn ngắn nhất tốt nhất rồi thu hẹp đầu trái.",
        "Nếu không tìm thấy đoạn hợp lệ thì in 0 và 0 0, ngược lại in độ dài ngắn nhất cùng hai vị trí L, R (tính từ 1).",
    ],
    "DT036": [
        "Đọc số lượng phần tử N và danh sách dãy số a.",
        "Dùng hai vòng lặp lồng nhau duyệt mọi cặp chỉ số (i, j) thỏa mãn i < j.",
        "Mỗi khi a[i] chia hết cho a[j] hoặc a[j] chia hết cho a[i] thì tăng biến đếm lên 1, cuối cùng in kết quả.",
    ],
    "DT037": [
        "Đọc hai cận L, R và khởi tạo biến đếm bằng 0.",
        "Duyệt từng số có ba chữ số x từ L đến R, tách riêng chữ số hàng trăm, hàng chục và hàng đơn vị.",
        "Nếu tích ba chữ số là số lẻ thì tăng biến đếm lên 1, sau vòng lặp in kết quả.",
    ],
    "DT038": [
        "Đọc kích thước lưới M, N cùng tọa độ ô hỏng (bx, by) và tạo bảng quy hoạch động dp kích thước (M + 1) x (N + 1) với dp[1][1] = 1.",
        "Duyệt từng ô (i, j) từ trên xuống dưới, từ trái sang phải: nếu gặp ô hỏng thì đặt dp[i][j] = 0, ngược lại cộng dp[i - 1][j] + dp[i][j - 1].",
        "In ra dp[M][N] là tổng số đường đi hợp lệ đến ô đích.",
    ],
    "DT039": [
        "Đọc số nguyên dương N và tạo bảng quy hoạch động dp[tong][lon_nhat] đếm số cách tách tổng bằng các số hạng không vượt quá lon_nhat.",
        "Khởi tạo cơ sở dp[0][lon_nhat] = 1 với mọi lon_nhat từ 0 đến N.",
        "Duyệt từng tổng và số hạng lớn nhất: cộng số cách không dùng lon_nhat và số cách có dùng lon_nhat (khi tong >= lon_nhat), rồi in dp[N][N].",
    ],
    "DT040": [
        "Đọc N, danh sách dãy số a và khởi tạo tổng số bộ ba bằng 0.",
        "Cố định phần tử đứng giữa a[j] với j từ 1 đến N - 2, đếm số phần tử nhỏ hơn a[j] ở bên trái và số phần tử lớn hơn a[j] ở bên phải.",
        "Cộng tích (trai * phai) vào tổng cho mỗi j rồi in kết quả cuối cùng.",
    ],
    "DT041": [
        "Đọc chu vi nguyên dương N của hình tam giác.",
        "Áp dụng công thức tổ hợp đếm tam giác nguyên: nếu N chẵn tính (N^2 + 24) // 48, nếu N lẻ tính ((N + 3)^2 + 24) // 48.",
        "In ra số lượng tam giác tìm được.",
    ],
    "DT042": [
        "Đọc N và nhận xét mỗi bộ ba cấp số cộng (a, b, c) tương ứng duy nhất với một cặp (a, c) cùng tính chẵn lẻ.",
        "Tính số lượng số chẵn là N // 2 và số lượng số lẻ là (N + 1) // 2 trong đoạn 1..N.",
        "Cộng số cặp chọn 2 số chẵn và số cặp chọn 2 số lẻ, chia lấy dư cho 1 000 000 007 rồi in kết quả.",
    ],

    # ==================== batch_07c (25 bài) ====================
    "MP037": [
        "Đọc N, danh sách điểm các quả bóng và khởi tạo tổng điểm bằng điểm quả đầu tiên a[0].",
        "Duyệt từ quả bóng thứ hai đến quả cuối: nếu điểm nhỏ hơn quả liền trước thì cộng phần nguyên một nửa (a[i] // 2), ngược lại cộng đủ a[i].",
        "In ra tổng số điểm đạt được sau khi bắn hết dãy bóng.",
    ],
    "MP038": [
        "Đọc số lệnh N, khởi tạo vị trí robot bằng 0 và biến cờ hợp lệ bằng True.",
        "Duyệt từng lệnh di chuyển: hướng 'P' thì cộng bước vào vị trí, hướng 'T' thì trừ bước; nếu vị trí trở nên âm thì đánh dấu không hợp lệ.",
        "Sau khi thực hiện hết N lệnh, in YES nếu toàn bộ hành trình hợp lệ, ngược lại in NO.",
    ],
    "MP039": [
        "Đọc số nguyên dương N, khởi tạo tập hợp chữ số đã thấy rỗng và số lần nhân k = 0.",
        "Lặp khi tập hợp chưa đủ 10 chữ số: tăng k lên 1, tính bội mới k * N rồi tách từng chữ số của nó đưa vào tập hợp.",
        "Khi gom đủ cả 10 chữ số từ 0 đến 9 thì dừng và in ra k cùng số cuối cùng k * N.",
    ],
    "MP040": [
        "Đọc N, khởi tạo thời điểm máy in rảnh và tổng thời gian chờ đều bằng 0.",
        "Duyệt từng yêu cầu in (t, d): nếu t >= thoi_diem_ranh thì in ngay và cập nhật rảnh lúc t + d; ngược lại cộng (thoi_diem_ranh - t) vào tổng chờ và tăng thời điểm rảnh thêm d.",
        "In ra tổng thời gian chờ đợi của cả N yêu cầu.",
    ],
    "MP041": [
        "Đọc tọa độ đích X và dùng tìm kiếm nhị phân tìm k nhỏ nhất sao cho tổng k bước đầu k * (k + 1) // 2 >= X.",
        "Vì đảo chiều một bước chỉ làm giảm tổng đi một số chẵn, tăng dần k thêm 1 cho đến khi hiệu k * (k + 1) // 2 - X chia hết cho 2.",
        "In ra số bước nhảy ít nhất k tìm được.",
    ],
    "MP042": [
        "Đọc A, B và tính ngay số chu kỳ đầy đủ là min(A // 3, B // 3), sau đó trừ đi số bi đã dùng để lấy lượng bi còn lại.",
        "Mô phỏng tiếp các chu kỳ còn lại chừng nào cả hai màu đều còn bi theo đúng thứ tự: rút 2 Xanh, rút 2 Đỏ, rồi rút 1 Xanh 1 Đỏ.",
        "Khi một màu đã hết, màu còn lại rút từng đôi nên lấy phần dư chia 2, cuối cùng in số chu kỳ đầy đủ và số bi dư mỗi màu.",
    ],
    "LH036": [
        "Đọc kích thước M, N và khởi tạo tổng các ô viền bằng 0.",
        "Đọc từng hàng r từ 0 đến M - 1 và duyệt từng cột c từ 0 đến N - 1.",
        "Nếu ô nằm ở hàng đầu, hàng cuối, cột đầu hoặc cột cuối thì cộng giá trị ô đó vào tổng viền rồi in kết quả.",
    ],
    "LH037": [
        "Đọc chiều dài D và chiều rộng R của sân bóng mini.",
        "Tính tổng chiều dài vạch sơn gồm hai cạnh dài và ba đoạn rộng (2 * D + 3 * R) cùng diện tích mỗi nửa sân (D // 2) * R.",
        "In hai giá trị vừa tính trên cùng một dòng.",
    ],
    "LH038": [
        "Đọc kích thước M, N và lưu toàn bộ bản đồ lưới vào danh sách các xâu.",
        "Duyệt từng ô (r, c): nếu là ô đất '1' thì kiểm tra bốn ô kề cạnh (trên, dưới, trái, phải) trong phạm vi lưới xem có ô '1' nào không.",
        "Nếu không có ô kề cạnh nào là đất thì tăng biến đếm đảo cô lập lên 1, cuối cùng in kết quả.",
    ],
    "LH039": [
        "Đọc kích thước N và ma trận vuông a kích thước N x N.",
        "Tạo ma trận mới sau khi xoay 90 độ theo chiều kim đồng hồ theo công thức xoay[r][c] = a[N - 1 - c][r].",
        "Tính tổng các phần tử hàng đầu tiên và tổng các phần tử cột cuối cùng của bảng mới rồi in trên hai dòng.",
    ],
    "LH040": [
        "Đọc N, danh sách độ dài cạnh các hình vuông và khởi tạo chu vi bằng tổng chu vi riêng lẻ 4 * sum(a).",
        "Duyệt từng cặp hình vuông đứng kề nhau (a[i], a[i + 1]) để tìm độ dài đoạn tiếp xúc chung là min(a[i], a[i + 1]).",
        "Trừ đi 2 lần đoạn tiếp xúc chung ở mỗi cặp kề nhau vì cả hai hình đều mất phần biên đó, rồi in chu vi cuối cùng.",
    ],
    "LH041": [
        "Đọc kích thước bảng N và ngưỡng K.",
        "Nếu K <= N + 1 thì các ô được tô tạo thành tam giác ở góc trên trái có đúng (K - 1) * K // 2 ô.",
        "Nếu K > N + 1 thì lấy tổng số ô N^2 trừ đi tam giác các ô chưa tô ở góc dưới phải với cạnh thieu = 2 * N - K rồi in kết quả.",
    ],
    "LH042": [
        "Đọc ba kích thước A, B, C của khối gỗ hình hộp chữ nhật.",
        "Áp dụng thuật toán Euclid tìm ước chung lớn nhất g của cả ba số A, B và C.",
        "Tính số khối lập phương cắt được bằng (A // g) * (B // g) * (C // g) rồi in ra cạnh g và số khối.",
    ],
    "TU036": [
        "Đọc số bài tập N và danh sách điểm thưởng p.",
        "Duyệt một lượt danh sách để đồng thời tính tổng tất cả điểm, tìm điểm lớn nhất (để nhân đôi) và điểm nhỏ nhất (để loại bỏ).",
        "Tính tổng điểm lớn nhất có thể bằng tong + lon_nhat - nho_nhat rồi in ra màn hình.",
    ],
    "TU037": [
        "Đọc N, khối lượng mục tiêu M và danh sách khối lượng các quả táo.",
        "Sắp xếp danh sách khối lượng theo thứ tự giảm dần để ưu tiên chọn các quả nặng nhất trước.",
        "Cộng dồn từng quả và đếm số quả cho tới khi tổng khối lượng đạt lớn hơn hoặc bằng M thì dừng và in kết quả.",
    ],
    "TU038": [
        "Đọc N, danh sách tầm nhảy a và khởi tạo số bước nhảy, biên hiện tại cùng vị trí xa nhất bằng 0.",
        "Duyệt từ ô 0 đến ô N - 2, liên tục cập nhật vị trí xa nhất có thể tới là i + a[i].",
        "Mỗi khi chạm tới biên hiện tại thì tăng số bước nhảy thêm 1 và mở rộng biên đến vị trí xa nhất; dừng ngay khi biên đạt từ N - 1 trở lên rồi in số bước.",
    ],
    "TU039": [
        "Đọc N, danh sách số sách các ngăn và tính tổng số sách toàn bộ giá sách.",
        "Duyệt vị trí cắt từ ngăn 1 đến ngăn N - 1, cập nhật tổng bên trái, suy ra tổng bên phải và tính độ chênh lệch tuyệt đối.",
        "Mỗi khi độ chênh lệch nhỏ hơn hẳn mức nhỏ nhất hiện tại thì cập nhật vị trí cắt tốt nhất cùng độ chênh lệch, cuối cùng in hai số.",
    ],
    "TU040": [
        "Đọc lượng bột X, lượng sữa Y và lợi nhuận P1, P2 của hai loại bánh.",
        "Xác định tập ứng viên số bánh loại A gần hai biên (0 và min(X // 2, Y)) cùng lân cận giao điểm hai ràng buộc a_giao = (2X - Y) // 3.",
        "Với mỗi số bánh A hợp lệ trong tập ứng viên, tính số bánh loại B tối đa còn làm được là min(X - 2a, (Y - a) // 2), cập nhật lợi nhuận lớn nhất và in ra.",
    ],
    "TU041": [
        "Đọc N, K cùng danh sách tọa độ các vị trí rồi sắp xếp tọa độ theo thứ tự tăng dần.",
        "Dùng tìm kiếm nhị phân trên giá trị khoảng cách tối thiểu giữa hai học sinh trong đoạn từ 1 đến x[N - 1] - x[0].",
        "Với mỗi mức khoảng cách giữa, duyệt tham lam xếp học sinh từ vị trí đầu tiên để kiểm tra có xếp đủ K người hay không, từ đó cập nhật và in đáp án lớn nhất.",
    ],
    "TT036": [
        "Đọc số kiện hàng N, phí cơ bản P và giá trị khai báo V của mỗi kiện.",
        "Nếu V > 500 000 thì tính phí bảo hiểm mỗi kiện là (V - 500 000) * 2 // 100, ngược lại phí bảo hiểm bằng 0.",
        "Nhân tổng chi phí một kiện (P + bảo hiểm) với N rồi in tổng số tiền phải trả.",
    ],
    "TT037": [
        "Đọc số bánh cần nướng N, sức chứa mỗi khay K và thời gian nướng một lượt T.",
        "Tính số lượt nướng ít nhất bằng phép chia làm tròn lên: N // K, nếu N % K != 0 thì cộng thêm 1 lượt.",
        "Tính tổng thời gian bằng số lượt nhân T rồi in cả hai số trên một dòng.",
    ],
    "TT038": [
        "Đọc N, đơn giá G, phần trăm giảm D và mức khuyến mãi M.",
        "Tính số quyển phải trả tiền ở Cách 2 dựa trên số nhóm (M + 1) quyển và phần lẻ còn lại.",
        "So sánh trực tiếp 100 lần chi phí hai cách là N * G * (100 - D) và quyen_tra * G * 100 để tránh sai số số thực rồi in kết luận tương ứng.",
    ],
    "TT039": [
        "Đọc số lớp N, mức mốc K và danh sách số tiền quyên góp của từng lớp.",
        "Duyệt qua số tiền của từng lớp: cộng tiền quyên góp vào tổng quỹ, đồng thời nếu số tiền lớn hơn K thì cộng thêm phần tài trợ (tien - K) // 2.",
        "In ra tổng số tiền toàn trường có được.",
    ],
    "TT040": [
        "Đọc mục tiêu N mét vải cùng thời gian dệt 1 mét của ba máy T1, T2, T3.",
        "Dùng tìm kiếm nhị phân trên thời gian từ 1 đến N * min(T1, T2, T3).",
        "Tại mỗi mốc thời gian giữa, tính tổng số mét vải hoàn chỉnh (giua // T1) + (giua // T2) + (giua // T3) để thu hẹp khoảng tìm kiếm và in thời gian ít nhất.",
    ],
    "TT041": [
        "Đọc số năm N, số cây năm đầu A và mức trần M.",
        "Mô phỏng từng năm nhân đôi số cây chừng nào chưa hết N năm và số cây hiện tại nhỏ hơn M, cộng dồn vào tổng cây.",
        "Nếu còn dư năm sau khi chạm mức trần M, cộng trực tiếp con_lai * M vào tổng cây và gán số năm đạt trần bằng con_lai rồi in hai dòng kết quả.",
    ],

    # ==================== batch_08a (20 bài) ====================
    "SH043": [
        "Đọc hai số nguyên dương A, B và áp dụng thuật toán Euclid tìm ước chung lớn nhất của chúng.",
        "Chia liên tiếp ước chung lớn nhất cho 2 để loại bỏ toàn bộ thừa số 2, thu được phần lẻ lớn nhất.",
        "Duyệt các ước lẻ từ 1 đến căn bậc hai của phần lẻ đó để đếm tổng số ước rồi in kết quả.",
    ],
    "SH044": [
        "Đọc ba số nguyên dương A, B, K và tính bội chung nhỏ nhất BCNN(A, B) bằng thuật toán Euclid.",
        "Xác định số nhỏ nhất có đúng K chữ số là moc = 10^(K - 1).",
        "Tìm bội nhỏ nhất của BCNN không nhỏ hơn moc bằng công thức ((moc + bcnn - 1) // bcnn) * bcnn rồi in kết quả.",
    ],
    "SH045": [
        "Đọc số nguyên dương N và tính căn bậc hai nguyên chính xác r của N (điều chỉnh tăng hoặc giảm để tránh sai số số thực).",
        "Giảm dần r từng đơn vị cho tới khi gặp số đầu tiên mà N chia hết cho r.",
        "In ra cặp ước gần nhau nhất là r và N // r trên cùng một dòng.",
    ],
    "CS042": [
        "Đọc số nguyên dương N và khởi tạo biến cờ hợp lệ bằng True.",
        "Tách lần lượt từng chữ số của N bằng phép chia lấy dư cho 10 và kiểm tra xem chữ số đó có thuộc tập {2, 3, 5, 7} hay không.",
        "Nếu gặp chữ số vi phạm thì đặt cờ bằng False và dừng ngay; cuối cùng in YES hoặc NO theo biến cờ.",
    ],
    "CS043": [
        "Đọc hai số nguyên dương N, K và tính tích P = N * K.",
        "Khởi tạo chữ số lớn nhất bằng 0, nhỏ nhất bằng 9 rồi tách từng chữ số của tích P để cập nhật hai giá trị này.",
        "In ra hiệu giữa chữ số lớn nhất và chữ số nhỏ nhất tìm được.",
    ],
    "CS044": [
        "Đọc số nguyên dương N và duyệt từng hàng thập phân theo biến hang = 1, 10, 100, ... không vượt quá N.",
        "Tách N thành phần cao, chữ số hiện tại và phần thấp; dừng nếu phần cao bằng 0 để không tính số 0 vô nghĩa ở đầu.",
        "Cộng số lần xuất hiện chữ số 0 tại hàng đó tùy theo chữ số hiện tại bằng 0 hay khác 0, cuối cùng in tổng.",
    ],
    "CS045": [
        "Đọc số nguyên dương N và duyệt từng hàng thập phân p = 1, 10, 100, ... không vượt quá N, đồng thời đếm số chữ số của N.",
        "Tại mỗi hàng, tách N thành phần cao, chữ số hiện tại và phần thấp để tính tổng đóng góp của các chữ số 0..9 trong các số từ 1 đến N.",
        "In ra tổng tất cả các chữ số ở dòng đầu và số chữ số của N ở dòng thứ hai.",
    ],
    "DS043": [
        "Đọc hai số A, N và khởi tạo số hạng hiện tại cùng tổng ban đầu đều bằng A.",
        "Lặp từ số hạng thứ 2 đến N: cập nhật số hạng mới bằng 2 * so_hang - 1 và cộng dồn vào tổng.",
        "In ra số hạng thứ N và tổng N số hạng đầu tiên trên cùng một dòng.",
    ],
    "DS044": [
        "Đọc số nguyên dương N và gán số chia dư mod = 1 000 000 007.",
        "Áp dụng công thức tổng bình phương N số lẻ dương đầu tiên là N * (2N - 1) * (2N + 1) // 3.",
        "Chia lấy dư tổng vừa tính cho mod rồi in kết quả.",
    ],
    "DS045": [
        "Đọc N, K và tính số bội của K đứng trước phần tử thứ N là so_boi = (N - 1) // (K - 1), suy ra giá trị phần tử thứ N là M = N + so_boi.",
        "Tính tổng tất cả các số từ 1 đến M và tổng các bội của K từ K đến so_boi * K theo công thức cấp số cộng.",
        "Lấy hiệu hai tổng đó chia lấy dư cho 1 000 000 007 rồi in kết quả.",
    ],
    "CK044": [
        "Đọc số nguyên dương T và tính số dư của T khi chia cho chu kỳ 6 giây.",
        "Dựa vào phần dư để phân loại trạng thái đèn: dư 1 hoặc 2 là TRANG, dư 3 là XANH, dư 4 hoặc 5 là DO, dư 0 là TAT.",
        "In ra đúng tên trạng thái đèn ở giây thứ T.",
    ],
    "CK045": [
        "Đọc ba số A, B, T và dùng thuật toán Euclid tìm ước chung lớn nhất của A và B.",
        "Tính chu kỳ hai bánh răng khớp nhau là bội chung nhỏ nhất BCNN(A, B).",
        "Tính tổng số lần bánh răng A qua vạch (T // A) cộng số lần hai răng khớp nhau (T // BCNN) rồi in kết quả.",
    ],
    "XK043": [
        "Đọc xâu ký tự S và dùng phương thức split() tách S thành danh sách các từ.",
        "Khởi tạo chuỗi các nguyên âm hoa và thường 'aeiouAEIOU' cùng biến đếm bằng 0.",
        "Duyệt từng từ trong danh sách, nếu ký tự đầu tiên thuộc chuỗi nguyên âm thì tăng biến đếm lên 1 rồi in kết quả.",
    ],
    "XK044": [
        "Đọc xâu S và chuẩn bị danh sách kết quả cùng mã ASCII gốc của chữ 'a'.",
        "Duyệt từng vị trí i (tính từ 0), tính số bước dịch (i + 1) % 26 và vị trí ký tự mới theo modulo 26.",
        "Đổi từng mã mới về ký tự chữ cái, ghép lại thành xâu hoàn chỉnh và in ra.",
    ],
    "XK045": [
        "Đọc hai xâu A, B và khởi tạo hai mảng đếm tần suất độ dài 26 cho 26 chữ cái thường.",
        "Duyệt từng ký tự trong A và B để đếm số lần xuất hiện của mỗi chữ cái ở từng xâu.",
        "Với mỗi chữ cái từ 0 đến 25, cộng giá trị nhỏ hơn giữa hai tần suất vào tổng rồi in độ dài lớn nhất tìm được.",
    ],
    "TG042": [
        "Đọc ba số nguyên không âm H, M, S và khởi tạo biến cờ hợp lệ bằng True.",
        "Kiểm tra lần lượt các giới hạn đồng hồ 24 giờ: nếu H > 23, M > 59 hoặc S > 59 thì đặt biến cờ thành False.",
        "In ra YES nếu mốc thời gian hợp lệ, ngược lại in ra NO.",
    ],
    "TG043": [
        "Khởi tạo tổng số giây bằng 0 và lặp đọc 3 dòng dữ liệu phút, giây của ba chặng bơi.",
        "Ở mỗi chặng, quy đổi sang giây bằng m * 60 + s rồi cộng dồn vào tổng số giây.",
        "Chia tổng số giây cho 60 để lấy phần nguyên làm phút và phần dư làm giây rồi in trên cùng một dòng.",
    ],
    "TG044": [
        "Đọc hai mốc năm A và B.",
        "Nhận xét mọi năm nhuận đều là số chẵn nên số năm chẵn không nhuận từ 1 đến X là X // 2 - X // 4 + X // 100 - X // 400.",
        "Áp dụng công thức cho mốc B và mốc A - 1 rồi in hiệu hai giá trị đó.",
    ],
    "TG045": [
        "Đọc chu kỳ P phút và số thứ tự lần reo N.",
        "Tính tổng số phút kể từ 00:00 ngày thứ 1 là 7 * 60 + (N - 1) * P.",
        "Chia cho 1 440 phút/ngày để tìm số thứ tự ngày và số phút trong ngày, rồi chia tiếp cho 60 để lấy giờ, phút và in hai dòng.",
    ],
    "DL042": [
        "Đọc N, L, R cùng danh sách dãy số a và khởi tạo biến đếm bằng 0.",
        "Duyệt từng phần tử x trong dãy, nếu đồng thời thỏa mãn L < x < R và x là số lẻ thì tăng biến đếm thêm 1.",
        "In ra tổng số phần tử thỏa mãn đếm được.",
    ],

    # ==================== batch_08b (20 bài) ====================
    "DL043": [
        "Đọc N, hai ngưỡng T, H và danh sách dãy số a.",
        "Duyệt từng phần tử, kẹp giá trị về đoạn [T, H] bằng min(H, max(T, a[i])) rồi cộng vào tổng; nếu khác giá trị ban đầu thì tăng số phần tử thay đổi.",
        "In ra tổng dãy sau khi kẹp và số phần tử bị thay đổi trên cùng một dòng.",
    ],
    "DL044": [
        "Đọc N, K, danh sách a và khởi tạo mảng đếm số dư tổng tiền tố theo modulo K với dem[0] = 1.",
        "Duyệt từng phần tử x: cập nhật số dư (du + x) % K, cộng số lần số dư đó đã xuất hiện trước đó vào kết quả rồi tăng dem[du] lên 1.",
        "In ra tổng số đoạn con liên tiếp có tổng chia hết cho K.",
    ],
    "DL045": [
        "Đọc N, K, danh sách a và khởi tạo phần tử lớn nhất bên trái là a[0], tổng cặp lớn nhất ban đầu là a[0] + a[K].",
        "Duyệt j từ K đến N - 1: cập nhật giá trị lớn nhất ở vùng cách j ít nhất K bước (a[j - K]) rồi ghép với a[j] để cập nhật tổng lớn nhất.",
        "Duyệt thêm một lượt tìm giá trị lớn nhất của toàn bộ dãy rồi in hai kết quả trên hai dòng.",
    ],
    "DT043": [
        "Đọc N, danh sách dãy số a và khởi tạo biến đếm bằng 0.",
        "Dùng hai vòng lặp lồng nhau duyệt mọi cặp chỉ số (i, j) với i < j.",
        "Nếu tổng a[i] + a[j] là số lẻ và tích a[i] * a[j] chia hết cho 6 thì tăng biến đếm lên 1, cuối cùng in kết quả.",
    ],
    "DT044": [
        "Đọc N, K và tính thương nguyên q = N // K cùng số dư r = N % K để xác định kích thước các nhóm đồng dư.",
        "Nhận xét có r nhóm gồm q + 1 số và (K - r) nhóm gồm q số có cùng số dư khi chia cho K.",
        "Tính tổng số cặp chọn 2 phần tử trong từng nhóm là r * (q + 1) * q // 2 + (K - r) * q * (q - 1) // 2 rồi in ra.",
    ],
    "DT045": [
        "Đọc N, M, P và đặt số chia dư mod = 1 000 000 007.",
        "Tính tổng số bộ ba là N * M * P và số bộ ba gồm toàn số lẻ là ((N + 1) // 2) * ((M + 1) // 2) * ((P + 1) // 2).",
        "Lấy tổng trừ đi số bộ ba toàn lẻ rồi chia lấy dư cho mod và in kết quả.",
    ],
    "MP043": [
        "Đọc điểm ba vòng thi của đội Sao Mai và đội Bình Minh rồi tính tổng điểm của mỗi đội.",
        "So sánh tổng điểm trước; nếu tổng điểm bằng nhau thì so sánh tiếp điểm ở vòng thứ 3.",
        "In ra tên đội chiến thắng (SAO MAI hoặc BINH MINH), hoặc in HOA nếu cả hai tiêu chí đều bằng nhau.",
    ],
    "MP044": [
        "Đọc V, A, B, C và dùng tìm kiếm nhị phân trên ngày d trong đoạn từ 1 đến V // (A - B) + 7.",
        "Với mỗi ngày giữa mid, tính lượng nước tích lũy sau mid - 1 ngày trước đó (tách riêng ngày Chủ Nhật và ngày thường) rồi cộng lượng nước hứng ban ngày thứ mid.",
        "Nếu lượng nước đạt từ V lít trở lên thì thu hẹp cận phải, ngược lại tăng cận trái; cuối cùng in ngày đầu tiên bể đầy.",
    ],
    "MP045": [
        "Đọc bước lẻ A, bước chẵn B và tọa độ đích D, tính quãng đường mỗi cặp hai bước là A + B.",
        "Chia D cho (A + B) để lấy số cặp bước trọn vẹn và quãng đường còn dư.",
        "Nếu dư bằng 0 cần cap * 2 bước, nếu dư <= A cần thêm 1 bước lẻ, ngược lại cần thêm 2 bước rồi in kết quả.",
    ],
    "LH043": [
        "Đọc chiều dài D, chiều rộng R phủ bì và độ dày viền gỗ W.",
        "Tính diện tích phần tranh bên trong là (D - 2W) * (R - 2W), rồi lấy diện tích toàn khung D * R trừ đi để tìm diện tích viền gỗ.",
        "In diện tích phần tranh và diện tích phần viền trên cùng một dòng.",
    ],
    "LH044": [
        "Đọc bán kính R và dùng kỹ thuật hai con trỏ với x tăng từ 0 đến R, còn y bắt đầu từ R và giảm dần.",
        "Với mỗi giá trị x, giảm y cho đến khi x^2 + y^2 <= R^2 để xác định y + 1 điểm nguyên hợp lệ trên cột x.",
        "Cộng dồn y + 1 qua mọi x rồi in tổng số điểm lưới tìm được.",
    ],
    "LH045": [
        "Đọc cạnh bảng vuông chẵn N, tính tổng số khung đồng tâm m = N // 2 và số khung lẻ màu Xanh là so_vong = (m + 1) // 2.",
        "Tính số ô của khung Xanh ngoài cùng 4 * (N - 1) và khung Xanh trong cùng theo chỉ số lẻ cuối k_cuoi = 2 * so_vong - 1.",
        "Áp dụng công thức tổng cấp số cộng so_vong * (vong_dau + vong_cuoi) // 2 rồi in tổng số ô màu Xanh.",
    ],
    "TU042": [
        "Đọc số bi ban đầu A, B, C của ba hộp và số bi dự phòng K.",
        "Tính tổng số bi A + B + C + K và tìm số bi lớn nhất trong ba hộp ban đầu.",
        "Nếu tổng chia hết cho 3 và mức trung bình tong // 3 không nhỏ hơn hộp nhiều bi nhất thì in YES, ngược lại in NO.",
    ],
    "TU043": [
        "Đọc N, ngưỡng chiều cao M và danh sách chiều cao các hộp.",
        "Duyệt từng hộp: nếu chiều cao <= M thì cộng vào tổng chiều cao kệ 1, ngược lại cộng vào tổng chiều cao kệ 2.",
        "So sánh chiều cao hai kệ và in ra giá trị lớn hơn.",
    ],
    "TU044": [
        "Đọc độ dài ba thanh gỗ A, B, C cùng số đoạn cần cắt K.",
        "Dùng tìm kiếm nhị phân trên độ dài đoạn D trong đoạn từ 1 đến thanh gỗ dài nhất max(A, B, C).",
        "Với mỗi độ dài giữa mid, kiểm tra (A // mid) + (B // mid) + (C // mid) >= K để thu hẹp khoảng tìm kiếm và in độ dài lớn nhất.",
    ],
    "TU045": [
        "Đọc tổng số khối gỗ N và dùng tìm kiếm nhị phân tìm số tầng tối đa k thỏa mãn k * (k + 1) * (k + 2) // 6 <= N.",
        "Tính số khối gỗ còn dư bằng N trừ đi số khối dùng cho k tầng đầy đủ.",
        "In ra số tầng tối đa ở dòng đầu và số khối gỗ còn dư ở dòng thứ hai.",
    ],
    "TT042": [
        "Đọc khối lượng W, hai mức giá P1, P2 cùng mức giảm G và cờ mang túi vải T.",
        "Tính tiền hàng ban đầu bằng W * P1 nếu W < 5, ngược lại tính bằng W * P2.",
        "Nếu khách mang túi vải (T == 1) thì trừ thêm G khỏi hóa đơn rồi in số tiền thanh toán.",
    ],
    "TT043": [
        "Đọc dung tích bồn V và dung tích hai loại bình A, B.",
        "Tính số bình A đầy bằng V // A và lượng nước còn lại là V % A.",
        "Tiếp tục lấy lượng nước còn lại chia nguyên và chia dư cho B để tìm số bình B đầy cùng số lít nước thừa rồi in ba số.",
    ],
    "TT044": [
        "Đọc mục tiêu N chiếc bánh, năng suất thợ một A, chu kỳ làm T1 giờ và năng suất thợ hai B.",
        "Dùng tìm kiếm nhị phân trên số giờ H từ 1 đến (N + B - 1) // B.",
        "Với mỗi mốc thời gian giữa, tính số giờ làm thực tế của thợ một theo chu kỳ (T1 + 1) giờ, cộng sản lượng hai thợ và kiểm tra đạt >= N để in số giờ ít nhất.",
    ],
    "TT045": [
        "Đọc số năm Y, hạn mức miễn phí F, đơn giá G cùng điện năng hằng tháng mùa hè H và mùa học S.",
        "Tính tổng điện năng tiêu thụ trong Y năm bằng Y * (3 * H + 9 * S).",
        "Tính phần điện vượt hạn mức mỗi tháng hè và tháng học (không nhỏ hơn 0), nhân với số tháng, số năm Y và đơn giá G để tính tổng tiền rồi in hai dòng.",
    ],
}


COMMENTED_SOLUTIONS = {
    # ==================== batch_07b (25 bài) ====================
    "XK037": (
        "# Đọc hai xâu A và B\n"
        "a = input().strip()\n"
        "b = input().strip()\n"
        "# A là bản xoay vòng của B khi cùng độ dài và A nằm trong B + B\n"
        "if len(a) == len(b) and a in (b + b):\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "XK038": (
        "# Đọc xâu và khởi tạo tổng điểm cùng điểm lớn nhất\n"
        "s = input().strip()\n"
        "tong = 0\n"
        "lon_nhat = 0\n"
        "# Tính giá trị vị trí từng chữ cái trong bảng chữ cái 'a'..'z'\n"
        "for ch in s:\n"
        "    gia_tri = ord(ch) - ord('a') + 1\n"
        "    tong = tong + gia_tri\n"
        "    if gia_tri > lon_nhat:\n"
        "        lon_nhat = gia_tri\n"
        "print(tong, lon_nhat)"
    ),
    "XK039": (
        "# Đọc xâu chữ hoa và lập bảng ánh xạ 26 chữ cái sang phím số 2..9\n"
        "s = input().strip()\n"
        "bang = '22233344455566677778889999'\n"
        "kq = []\n"
        "# Tra phím số tương ứng cho từng ký tự trong xâu\n"
        "for ch in s:\n"
        "    kq.append(bang[ord(ch) - ord('A')])\n"
        "# Ghép kết quả và in ra chuỗi chữ số\n"
        "print(''.join(kq))"
    ),
    "XK040": (
        "# Đếm số lần xuất hiện của từng chữ cái thường 'a'..'z'\n"
        "s = input().strip()\n"
        "dem = [0] * 26\n"
        "for ch in s:\n"
        "    vt = ord(ch) - ord('a')\n"
        "    dem[vt] = dem[vt] + 1\n"
        "# Mỗi chữ cái xuất hiện c lần tạo ra c * (c + 1) // 2 xâu con đầu cuối giống nhau\n"
        "tong = 0\n"
        "for c in dem:\n"
        "    tong = tong + c * (c + 1) // 2\n"
        "print(tong)"
    ),
    "XK041": (
        "# Đọc hai xâu và tạo hai từ điển kiểm tra ánh xạ một-một hai chiều\n"
        "a = input().strip()\n"
        "b = input().strip()\n"
        "ab = {}\n"
        "ba = {}\n"
        "hop_le = True\n"
        "# Kiểm tra tính nhất quán của ánh xạ tại từng vị trí\n"
        "for i in range(len(a)):\n"
        "    ca = a[i]\n"
        "    cb = b[i]\n"
        "    if ca in ab and ab[ca] != cb:\n"
        "        hop_le = False\n"
        "        break\n"
        "    if cb in ba and ba[cb] != ca:\n"
        "        hop_le = False\n"
        "        break\n"
        "    ab[ca] = cb\n"
        "    ba[cb] = ca\n"
        "# In kết quả kiểm tra đẳng cấu\n"
        "if hop_le:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "XK042": (
        "# Đọc xâu và khởi tạo đoạn dài nhất cùng đoạn hiện tại từ ký tự đầu tiên\n"
        "s = input().strip()\n"
        "n = len(s)\n"
        "best_ch = s[0]\n"
        "best_len = 1\n"
        "best_pos = 1\n"
        "cur_len = 1\n"
        "cur_pos = 1\n"
        "# Duyệt xâu để cập nhật đoạn ký tự giống nhau liên tiếp dài nhất\n"
        "for i in range(1, n):\n"
        "    if s[i] == s[i - 1]:\n"
        "        cur_len = cur_len + 1\n"
        "    else:\n"
        "        cur_len = 1\n"
        "        cur_pos = i + 1\n"
        "    # Chỉ cập nhật khi dài hơn hẳn để ưu tiên vị trí bắt đầu nhỏ nhất\n"
        "    if cur_len > best_len:\n"
        "        best_len = cur_len\n"
        "        best_ch = s[i]\n"
        "        best_pos = cur_pos\n"
        "print(best_ch)\n"
        "print(best_len, best_pos)"
    ),
    "TG036": (
        "# Đọc hai khung giờ và đổi toàn bộ mốc sang đơn vị phút trong ngày\n"
        "h1, m1, h2, m2 = map(int, input().split())\n"
        "h3, m3, h4, m4 = map(int, input().split())\n"
        "bd1 = h1 * 60 + m1\n"
        "kt1 = h2 * 60 + m2\n"
        "bd2 = h3 * 60 + m3\n"
        "kt2 = h4 * 60 + m4\n"
        "# Tính độ dài phần thời gian giao nhau giữa hai khung giờ\n"
        "giao = min(kt1, kt2) - max(bd1, bd2)\n"
        "if giao >= 1:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "TG037": (
        "# Đọc mốc bắt đầu, kết thúc và khai báo số ngày mỗi tháng năm không nhuận\n"
        "d1, m1 = map(int, input().split())\n"
        "d2, m2 = map(int, input().split())\n"
        "ngay_thang = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
        "d = d1\n"
        "m = m1\n"
        "dem = 0\n"
        "# Duyệt từng ngày từ (d1, m1) đến (d2, m2) và đếm các ngày chẵn\n"
        "while True:\n"
        "    if d % 2 == 0:\n"
        "        dem = dem + 1\n"
        "    if d == d2 and m == m2:\n"
        "        break\n"
        "    d = d + 1\n"
        "    if d > ngay_thang[m]:\n"
        "        d = 1\n"
        "        m = m + 1\n"
        "print(dem)"
    ),
    "TG038": (
        "# Đọc ngày tháng năm và kiểm tra năm nhuận để tìm số ngày tối đa trong tháng\n"
        "d, m, y = map(int, input().split())\n"
        "nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
        "if m in (1, 3, 5, 7, 8, 10, 12):\n"
        "    max_d = 31\n"
        "elif m in (4, 6, 9, 11):\n"
        "    max_d = 30\n"
        "else:\n"
        "    if nhuan:\n"
        "        max_d = 29\n"
        "    else:\n"
        "        max_d = 28\n"
        "# Xác định ngày mai và nhãn chuyển kỳ tương ứng\n"
        "if d < max_d:\n"
        "    nd, nm, ny = d + 1, m, y\n"
        "    nhan = 'CUNG THANG'\n"
        "elif m < 12:\n"
        "    nd, nm, ny = 1, m + 1, y\n"
        "    nhan = 'SANG THANG MOI'\n"
        "else:\n"
        "    nd, nm, ny = 1, 1, y + 1\n"
        "    nhan = 'SANG NAM MOI'\n"
        "# In ngày mai theo định dạng DD-MM-YYYY và nhãn chuyển kỳ\n"
        "print(str(nd).zfill(2) + '-' + str(nm).zfill(2) + '-' + str(ny).zfill(4))\n"
        "print(nhan)"
    ),
    "TG039": (
        "# Đọc dữ liệu và sắp xếp thời lượng bài tập tăng dần để chọn tham lam\n"
        "n, h, m = map(int, input().split())\n"
        "t = list(map(int, input().split()))\n"
        "t.sort()\n"
        "# Quy đổi quỹ thời gian sang phút rồi lần lượt chọn các bài ngắn nhất\n"
        "quy = h * 60 + m\n"
        "so_bai = 0\n"
        "da_dung = 0\n"
        "for x in t:\n"
        "    if da_dung + x <= quy:\n"
        "        da_dung = da_dung + x\n"
        "        so_bai = so_bai + 1\n"
        "    else:\n"
        "        break\n"
        "print(so_bai, quy - da_dung)"
    ),
    "TG040": (
        "# Đọc ngày, giờ, phút và quy đổi sang tổng số phút kể từ 00:00 ngày thứ 1\n"
        "d, h, m = map(int, input().split())\n"
        "tong_phut = (d - 1) * 1440 + h * 60 + m\n"
        "# Hai kim trùng nhau sau mỗi 720/11 phút (tính thêm lần trùng ở mốc 00:00)\n"
        "so_lan = (tong_phut * 11) // 720 + 1\n"
        "print(so_lan)"
    ),
    "TG041": (
        "# Đọc hai mốc ngày tháng năm\n"
        "d1, m1, y1 = map(int, input().split())\n"
        "d2, m2, y2 = map(int, input().split())\n"
        "# Chuyển tháng 1, 2 thành tháng 13, 14 của năm liền trước để tính ngày nhuận gọn hơn\n"
        "if m1 <= 2:\n"
        "    y1 = y1 - 1\n"
        "    m1 = m1 + 12\n"
        "if m2 <= 2:\n"
        "    y2 = y2 - 1\n"
        "    m2 = m2 + 12\n"
        "# Quy đổi mỗi mốc sang số thứ tự ngày tuyệt đối theo lịch Gregory rồi lấy hiệu\n"
        "s1 = 365 * y1 + y1 // 4 - y1 // 100 + y1 // 400 + (153 * m1 - 457) // 5 + d1\n"
        "s2 = 365 * y2 + y2 // 4 - y2 // 100 + y2 // 400 + (153 * m2 - 457) // 5 + d2\n"
        "print(s2 - s1)"
    ),
    "DL036": (
        "# Đọc dãy số và cộng dồn độ chênh lệch tuyệt đối giữa các phần tử liền kề\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "tong = 0\n"
        "for i in range(1, n):\n"
        "    tong = tong + abs(a[i] - a[i - 1])\n"
        "print(tong)"
    ),
    "DL037": (
        "# Đọc dãy số và lấy hiệu hai phần tử đầu làm công sai chuẩn\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "hieu = a[1] - a[0]\n"
        "dung = True\n"
        "# Kiểm tra mọi cặp phần tử liền kề còn lại có cùng công sai không\n"
        "for i in range(2, n):\n"
        "    if a[i] - a[i - 1] != hieu:\n"
        "        dung = False\n"
        "        break\n"
        "if dung:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "DL038": (
        "# Đọc N, ngưỡng K và dãy số\n"
        "n, k = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "dem_nho = 0\n"
        "tong_nho = 0\n"
        "tong_lon = 0\n"
        "# Phân nhóm từng phần tử theo mốc K để đếm và tính tổng\n"
        "for x in a:\n"
        "    if x < k:\n"
        "        dem_nho = dem_nho + 1\n"
        "        tong_nho = tong_nho + x\n"
        "    else:\n"
        "        tong_lon = tong_lon + x\n"
        "print(dem_nho, tong_nho, tong_lon)"
    ),
    "DL039": (
        "# Đọc dãy số và khởi tạo tổng đoạn chẵn hiện tại cùng tổng lớn nhất\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "hien_tai = 0\n"
        "lon_nhat = 0\n"
        "# Gặp số chẵn thì cộng tiếp vào đoạn hiện tại, gặp số lẻ thì đặt lại về 0\n"
        "for x in a:\n"
        "    if x % 2 == 0:\n"
        "        hien_tai = hien_tai + x\n"
        "        if hien_tai > lon_nhat:\n"
        "            lon_nhat = hien_tai\n"
        "    else:\n"
        "        hien_tai = 0\n"
        "print(lon_nhat)"
    ),
    "DL040": (
        "# Đọc dãy số và duyệt mọi cặp chỉ số (i, j) với i < j để đếm cặp nghịch thế\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "dem = 0\n"
        "for i in range(n - 1):\n"
        "    ai = a[i]\n"
        "    for j in range(i + 1, n):\n"
        "        if ai > a[j]:\n"
        "            dem = dem + 1\n"
        "print(dem)"
    ),
    "DL041": (
        "# Đọc dữ liệu và dùng kỹ thuật hai con trỏ (cửa sổ trượt) tìm đoạn ngắn nhất\n"
        "n, k = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "trai = 0\n"
        "tong = 0\n"
        "best_len = n + 1\n"
        "best_l = 0\n"
        "best_r = 0\n"
        "# Mở rộng đầu phải và thu hẹp đầu trái mỗi khi tổng đoạn đạt từ K trở lên\n"
        "for phai in range(n):\n"
        "    tong = tong + a[phai]\n"
        "    while tong >= k:\n"
        "        do_dai = phai - trai + 1\n"
        "        if do_dai < best_len:\n"
        "            best_len = do_dai\n"
        "            best_l = trai + 1\n"
        "            best_r = phai + 1\n"
        "        tong = tong - a[trai]\n"
        "        trai = trai + 1\n"
        "# In kết quả theo định dạng đề bài (hoặc 0 nếu không tìm thấy)\n"
        "if best_len == n + 1:\n"
        "    print(0)\n"
        "    print(0, 0)\n"
        "else:\n"
        "    print(best_len)\n"
        "    print(best_l, best_r)"
    ),
    "DT036": (
        "# Đọc dãy số và duyệt mọi cặp chỉ số (i, j) với i < j\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "dem = 0\n"
        "for i in range(n - 1):\n"
        "    for j in range(i + 1, n):\n"
        "        x = a[i]\n"
        "        y = a[j]\n"
        "        # Tăng biến đếm nếu một trong hai số chia hết cho số kia\n"
        "        if x % y == 0 or y % x == 0:\n"
        "            dem = dem + 1\n"
        "print(dem)"
    ),
    "DT037": (
        "# Đọc đoạn [L, R] và duyệt từng số có ba chữ số\n"
        "l, r = map(int, input().split())\n"
        "dem = 0\n"
        "for x in range(l, r + 1):\n"
        "    # Tách chữ số hàng trăm, hàng chục, hàng đơn vị rồi kiểm tra tích lẻ\n"
        "    tram = x // 100\n"
        "    chuc = (x // 10) % 10\n"
        "    don_vi = x % 10\n"
        "    if (tram * chuc * don_vi) % 2 == 1:\n"
        "        dem = dem + 1\n"
        "print(dem)"
    ),
    "DT038": (
        "# Đọc kích thước lưới và tọa độ ô hỏng\n"
        "m, n = map(int, input().split())\n"
        "bx, by = map(int, input().split())\n"
        "# Khởi tạo bảng quy hoạch động dp[i][j] là số cách đi tới ô (i, j)\n"
        "dp = []\n"
        "for i in range(m + 1):\n"
        "    dp.append([0] * (n + 1))\n"
        "dp[1][1] = 1\n"
        "# Tính số cách đi tới từng ô, bỏ qua ô hỏng\n"
        "for i in range(1, m + 1):\n"
        "    for j in range(1, n + 1):\n"
        "        if i == 1 and j == 1:\n"
        "            continue\n"
        "        if i == bx and j == by:\n"
        "            dp[i][j] = 0\n"
        "        else:\n"
        "            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]\n"
        "print(dp[m][n])"
    ),
    "DT039": (
        "# Đọc N và khởi tạo bảng quy hoạch động phân tích số nguyên\n"
        "n = int(input())\n"
        "dp = []\n"
        "for i in range(n + 1):\n"
        "    dp.append([0] * (n + 1))\n"
        "# Tổng bằng 0 luôn có đúng 1 cách tách (không chọn số hạng nào)\n"
        "for lon_nhat in range(n + 1):\n"
        "    dp[0][lon_nhat] = 1\n"
        "# dp[tong][lon_nhat]: số cách tách tong thành các số hạng <= lon_nhat\n"
        "for tong in range(1, n + 1):\n"
        "    for lon_nhat in range(1, n + 1):\n"
        "        dp[tong][lon_nhat] = dp[tong][lon_nhat - 1]\n"
        "        if tong >= lon_nhat:\n"
        "            dp[tong][lon_nhat] = dp[tong][lon_nhat] + dp[tong - lon_nhat][lon_nhat]\n"
        "print(dp[n][n])"
    ),
    "DT040": (
        "# Đọc dãy số và cố định phần tử đứng giữa a[j]\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "tong = 0\n"
        "for j in range(1, n - 1):\n"
        "    # Đếm số phần tử nhỏ hơn a[j] bên trái và lớn hơn a[j] bên phải\n"
        "    trai = 0\n"
        "    for i in range(j):\n"
        "        if a[i] < a[j]:\n"
        "            trai = trai + 1\n"
        "    phai = 0\n"
        "    for k in range(j + 1, n):\n"
        "        if a[k] > a[j]:\n"
        "            phai = phai + 1\n"
        "    tong = tong + trai * phai\n"
        "print(tong)"
    ),
    "DT041": (
        "# Đọc chu vi N và áp dụng công thức đếm tam giác nguyên (Alcuin)\n"
        "n = int(input())\n"
        "if n % 2 == 0:\n"
        "    kq = (n * n + 24) // 48\n"
        "else:\n"
        "    kq = ((n + 3) * (n + 3) + 24) // 48\n"
        "print(kq)"
    ),
    "DT042": (
        "# Đọc N và đếm số lượng số chẵn, số lẻ trong đoạn 1..N\n"
        "n = int(input())\n"
        "mod = 1000000007\n"
        "so_chan = n // 2\n"
        "so_le = (n + 1) // 2\n"
        "# Mỗi cặp (a, c) cùng chẵn hoặc cùng lẻ xác định duy nhất một cấp số cộng (a, b, c)\n"
        "cach_chan = so_chan * (so_chan - 1) // 2\n"
        "cach_le = so_le * (so_le - 1) // 2\n"
        "print((cach_chan + cach_le) % mod)"
    ),

    # ==================== batch_07c (25 bài) ====================
    "MP037": (
        "# Đọc dãy điểm bóng bay, quả đầu tiên luôn được cộng trọn điểm\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "tong = a[0]\n"
        "i = 1\n"
        "# Duyệt các quả tiếp theo: nhỏ hơn quả trước chỉ cộng một nửa phần nguyên\n"
        "while i < n:\n"
        "    if a[i] < a[i - 1]:\n"
        "        tong = tong + (a[i] // 2)\n"
        "    else:\n"
        "        tong = tong + a[i]\n"
        "    i = i + 1\n"
        "print(tong)"
    ),
    "MP038": (
        "# Đọc số lệnh, khởi tạo vị trí robot tại 0 và cờ kiểm tra an toàn\n"
        "n = int(input())\n"
        "vi_tri = 0\n"
        "hop_le = True\n"
        "# Mô phỏng từng lệnh di chuyển và kiểm tra xem vị trí có bị âm không\n"
        "for _ in range(n):\n"
        "    phan = input().split()\n"
        "    huong = phan[0]\n"
        "    buoc = int(phan[1])\n"
        "    if huong == 'P':\n"
        "        vi_tri = vi_tri + buoc\n"
        "    else:\n"
        "        vi_tri = vi_tri - buoc\n"
        "    if vi_tri < 0:\n"
        "        hop_le = False\n"
        "if hop_le:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "MP039": (
        "# Đọc N và dùng tập hợp ghi nhận các chữ số 0..9 đã xuất hiện\n"
        "n = int(input())\n"
        "da_thay = set()\n"
        "k = 0\n"
        "so_cuoi = 0\n"
        "# Lần lượt xét các bội k * N và tách chữ số cho tới khi đủ 10 chữ số\n"
        "while len(da_thay) < 10:\n"
        "    k = k + 1\n"
        "    so_cuoi = k * n\n"
        "    tam = so_cuoi\n"
        "    while tam > 0:\n"
        "        da_thay.add(tam % 10)\n"
        "        tam = tam // 10\n"
        "print(k, so_cuoi)"
    ),
    "MP040": (
        "# Đọc số yêu cầu in và khởi tạo thời điểm máy rảnh cùng tổng thời gian chờ\n"
        "n = int(input())\n"
        "thoi_diem_ranh = 0\n"
        "tong_cho = 0\n"
        "# Xử lý tuần tự từng yêu cầu in theo thời điểm gửi\n"
        "for _ in range(n):\n"
        "    t, d = map(int, input().split())\n"
        "    if t >= thoi_diem_ranh:\n"
        "        thoi_diem_ranh = t + d\n"
        "    else:\n"
        "        tong_cho = tong_cho + (thoi_diem_ranh - t)\n"
        "        thoi_diem_ranh = thoi_diem_ranh + d\n"
        "print(tong_cho)"
    ),
    "MP041": (
        "# Đọc vạch đích X và tìm kiếm nhị phân k nhỏ nhất sao cho tổng 1..k >= X\n"
        "x = int(input())\n"
        "trai = 1\n"
        "phai = 2000000\n"
        "while trai < phai:\n"
        "    giua = (trai + phai) // 2\n"
        "    if giua * (giua + 1) // 2 >= x:\n"
        "        phai = giua\n"
        "    else:\n"
        "        trai = giua + 1\n"
        "# Tăng k tới khi độ dư (tổng - X) là số chẵn để có thể đảo chiều một số bước\n"
        "k = trai\n"
        "while (k * (k + 1) // 2 - x) % 2 != 0:\n"
        "    k = k + 1\n"
        "print(k)"
    ),
    "MP042": (
        "# Đọc số bi Xanh, Đỏ và tính ngay số chu kỳ đầy đủ (mỗi chu kỳ dùng 3 Xanh, 3 Đỏ)\n"
        "a, b = map(int, input().split())\n"
        "chu_ky_du = min(a // 3, b // 3)\n"
        "con_a = a - 3 * chu_ky_du\n"
        "con_b = b - 3 * chu_ky_du\n"
        "# Mô phỏng tiếp các chu kỳ còn lại chừng nào cả hai màu vẫn còn bi\n"
        "while con_a > 0 and con_b > 0:\n"
        "    if con_a >= 2:\n"
        "        con_a = con_a - 2\n"
        "    if con_b >= 2:\n"
        "        con_b = con_b - 2\n"
        "    if con_a >= 1 and con_b >= 1:\n"
        "        con_a = con_a - 1\n"
        "        con_b = con_b - 1\n"
        "# Khi một màu hết, màu còn lại rút từng đôi nên số dư là phần chia dư cho 2\n"
        "if con_a == 0:\n"
        "    con_b = con_b % 2\n"
        "if con_b == 0:\n"
        "    con_a = con_a % 2\n"
        "print(chu_ky_du)\n"
        "print(con_a, con_b)"
    ),
    "LH036": (
        "# Đọc kích thước bảng M x N và khởi tạo tổng các ô trên viền\n"
        "m, n = map(int, input().split())\n"
        "tong_vien = 0\n"
        "# Duyệt từng ô và cộng vào tổng nếu ô nằm ở hàng đầu/cuối hoặc cột đầu/cuối\n"
        "for r in range(m):\n"
        "    hang = list(map(int, input().split()))\n"
        "    for c in range(n):\n"
        "        if r == 0 or r == m - 1 or c == 0 or c == n - 1:\n"
        "            tong_vien = tong_vien + hang[c]\n"
        "print(tong_vien)"
    ),
    "LH037": (
        "# Đọc chiều dài D, chiều rộng R rồi tính tổng vạch sơn và diện tích mỗi nửa sân\n"
        "d, r = map(int, input().split())\n"
        "tong_vach = 2 * d + 3 * r\n"
        "dien_tich_nua = (d // 2) * r\n"
        "print(tong_vach, dien_tich_nua)"
    ),
    "LH038": (
        "# Đọc kích thước và bản đồ lưới ký tự '0'/'1'\n"
        "m, n = map(int, input().split())\n"
        "luoi = []\n"
        "for _ in range(m):\n"
        "    luoi.append(input().strip())\n"
        "dem = 0\n"
        "# Kiểm tra từng ô đất '1' xem 4 ô kề cạnh có ô đất nào không\n"
        "for r in range(m):\n"
        "    for c in range(n):\n"
        "        if luoi[r][c] == '1':\n"
        "            co_lap = True\n"
        "            if r > 0 and luoi[r - 1][c] == '1':\n"
        "                co_lap = False\n"
        "            if r + 1 < m and luoi[r + 1][c] == '1':\n"
        "                co_lap = False\n"
        "            if c > 0 and luoi[r][c - 1] == '1':\n"
        "                co_lap = False\n"
        "            if c + 1 < n and luoi[r][c + 1] == '1':\n"
        "                co_lap = False\n"
        "            if co_lap:\n"
        "                dem = dem + 1\n"
        "print(dem)"
    ),
    "LH039": (
        "# Đọc kích thước N và bảng vuông ban đầu\n"
        "n = int(input())\n"
        "a = []\n"
        "for _ in range(n):\n"
        "    a.append(list(map(int, input().split())))\n"
        "# Tạo bảng mới sau khi xoay 90 độ theo chiều kim đồng hồ\n"
        "xoay = []\n"
        "for r in range(n):\n"
        "    hang_moi = []\n"
        "    for c in range(n):\n"
        "        hang_moi.append(a[n - 1 - c][r])\n"
        "    xoay.append(hang_moi)\n"
        "# Tính tổng hàng đầu tiên và tổng cột cuối cùng của bảng đã xoay\n"
        "tong_hang_dau = sum(xoay[0])\n"
        "tong_cot_cuoi = 0\n"
        "for r in range(n):\n"
        "    tong_cot_cuoi = tong_cot_cuoi + xoay[r][n - 1]\n"
        "print(tong_hang_dau)\n"
        "print(tong_cot_cuoi)"
    ),
    "LH040": (
        "# Đọc độ dài cạnh các hình vuông và tính tổng chu vi riêng lẻ ban đầu\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "chu_vi = 4 * sum(a)\n"
        "# Trừ đi hai lần đoạn biên tiếp xúc chung giữa mỗi cặp hình vuông liền kề\n"
        "for i in range(n - 1):\n"
        "    giao = a[i]\n"
        "    if a[i + 1] < giao:\n"
        "        giao = a[i + 1]\n"
        "    chu_vi = chu_vi - 2 * giao\n"
        "print(chu_vi)"
    ),
    "LH041": (
        "# Đọc kích thước bảng N và ngưỡng K\n"
        "n, k = map(int, input().split())\n"
        "# Đếm theo tam giác tô màu (khi K <= N + 1) hoặc lấy N^2 trừ tam giác chưa tô\n"
        "if k <= n + 1:\n"
        "    ket_qua = (k - 1) * k // 2\n"
        "else:\n"
        "    thieu = 2 * n - k\n"
        "    ket_qua = n * n - thieu * (thieu + 1) // 2\n"
        "print(ket_qua)"
    ),
    "LH042": (
        "# Đọc ba kích thước khối gỗ và tìm UCLN(A, B, C) bằng thuật toán Euclid\n"
        "a, b, c = map(int, input().split())\n"
        "x = a\n"
        "y = b\n"
        "while y > 0:\n"
        "    x, y = y, x % y\n"
        "z = c\n"
        "while z > 0:\n"
        "    x, z = z, x % z\n"
        "# Cạnh lớn nhất là g = UCLN(A, B, C), từ đó tính tổng số khối lập phương\n"
        "g = x\n"
        "so_khoi = (a // g) * (b // g) * (c // g)\n"
        "print(g, so_khoi)"
    ),
    "TU036": (
        "# Đọc danh sách điểm thưởng\n"
        "n = int(input())\n"
        "p = list(map(int, input().split()))\n"
        "tong = 0\n"
        "lon_nhat = p[0]\n"
        "nho_nhat = p[0]\n"
        "# Tính tổng điểm đồng thời tìm bài điểm cao nhất và thấp nhất\n"
        "for x in p:\n"
        "    tong = tong + x\n"
        "    if x > lon_nhat:\n"
        "        lon_nhat = x\n"
        "    if x < nho_nhat:\n"
        "        nho_nhat = x\n"
        "# Nhân đôi bài cao nhất và bỏ bài thấp nhất tương đương cộng lon_nhat trừ nho_nhat\n"
        "ket_qua = tong + lon_nhat - nho_nhat\n"
        "print(ket_qua)"
    ),
    "TU037": (
        "# Đọc dữ liệu và sắp xếp khối lượng táo giảm dần để chọn ít quả nhất\n"
        "n, m = map(int, input().split())\n"
        "w = list(map(int, input().split()))\n"
        "w.sort(reverse=True)\n"
        "tong = 0\n"
        "so_qua = 0\n"
        "# Cộng dồn từ quả nặng nhất cho tới khi đạt ít nhất M gam\n"
        "for khoi_luong in w:\n"
        "    tong = tong + khoi_luong\n"
        "    so_qua = so_qua + 1\n"
        "    if tong >= m:\n"
        "        break\n"
        "print(so_qua)"
    ),
    "TU038": (
        "# Đọc số ô và tầm nhảy của từng ô\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "so_buoc = 0\n"
        "bien_hien_tai = 0\n"
        "xa_nhat = 0\n"
        "# Duyệt tham lam mở rộng tầm nhảy xa nhất trong mỗi bước\n"
        "for i in range(n - 1):\n"
        "    if i + a[i] > xa_nhat:\n"
        "        xa_nhat = i + a[i]\n"
        "    if i == bien_hien_tai:\n"
        "        so_buoc = so_buoc + 1\n"
        "        bien_hien_tai = xa_nhat\n"
        "        if bien_hien_tai >= n - 1:\n"
        "            break\n"
        "print(so_buoc)"
    ),
    "TU039": (
        "# Đọc số sách các ngăn và tính tổng số sách cả giá\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "tong_het = sum(a)\n"
        "tong_trai = 0\n"
        "k_tot = 1\n"
        "lech_nho_nhat = tong_het + 1\n"
        "# Thử lần lượt từng vị trí cắt từ 1 đến N - 1 để tìm độ chênh lệch nhỏ nhất\n"
        "for i in range(n - 1):\n"
        "    tong_trai = tong_trai + a[i]\n"
        "    tong_phai = tong_het - tong_trai\n"
        "    lech = abs(tong_trai - tong_phai)\n"
        "    if lech < lech_nho_nhat:\n"
        "        lech_nho_nhat = lech\n"
        "        k_tot = i + 1\n"
        "print(k_tot, lech_nho_nhat)"
    ),
    "TU040": (
        "# Đọc nguyên liệu và lợi nhuận hai loại bánh\n"
        "x, y, p1, p2 = map(int, input().split())\n"
        "a_max = min(x // 2, y)\n"
        "a_giao = (2 * x - y) // 3\n"
        "# Lợi nhuận tối ưu luôn nằm ở hai biên hoặc quanh giao điểm hai đường ràng buộc\n"
        "ung_vien = [\n"
        "    0, 1, 2,\n"
        "    a_max - 2, a_max - 1, a_max,\n"
        "    a_giao - 3, a_giao - 2, a_giao - 1, a_giao, a_giao + 1, a_giao + 2, a_giao + 3\n"
        "]\n"
        "tot_nhat = 0\n"
        "# Thử từng số bánh loại A ứng viên và lấy số bánh loại B tối đa còn làm được\n"
        "for a in ung_vien:\n"
        "    if 0 <= a <= a_max:\n"
        "        b = min(x - 2 * a, (y - a) // 2)\n"
        "        lai = a * p1 + b * p2\n"
        "        if lai > tot_nhat:\n"
        "            tot_nhat = lai\n"
        "print(tot_nhat)"
    ),
    "TU041": (
        "# Đọc N, K và sắp xếp các tọa độ tăng dần\n"
        "n, k = map(int, input().split())\n"
        "x = list(map(int, input().split()))\n"
        "x.sort()\n"
        "# Tìm kiếm nhị phân khoảng cách nhỏ nhất lớn nhất có thể đạt được\n"
        "thap = 1\n"
        "cao = x[n - 1] - x[0]\n"
        "dap_an = 1\n"
        "while thap <= cao:\n"
        "    giua = (thap + cao) // 2\n"
        "    # Kiểm tra tham lam xem có xếp được K học sinh cách nhau ít nhất giua không\n"
        "    da_xep = 1\n"
        "    vi_tri_truoc = x[0]\n"
        "    for i in range(1, n):\n"
        "        if x[i] - vi_tri_truoc >= giua:\n"
        "            da_xep = da_xep + 1\n"
        "            vi_tri_truoc = x[i]\n"
        "            if da_xep >= k:\n"
        "                break\n"
        "    if da_xep >= k:\n"
        "        dap_an = giua\n"
        "        thap = giua + 1\n"
        "    else:\n"
        "        cao = giua - 1\n"
        "print(dap_an)"
    ),
    "TT036": (
        "# Đọc số kiện, phí cơ bản và giá trị khai báo của mỗi kiện\n"
        "n, p, v = map(int, input().split())\n"
        "bao_hiem = 0\n"
        "# Tính phí bảo hiểm 2% cho phần giá trị vượt quá 500000 đồng\n"
        "if v > 500000:\n"
        "    bao_hiem = (v - 500000) * 2 // 100\n"
        "tong_tien = n * (p + bao_hiem)\n"
        "print(tong_tien)"
    ),
    "TT037": (
        "# Đọc số bánh N, sức chứa khay K và thời gian một lượt nướng T\n"
        "n, k, t = map(int, input().split())\n"
        "# Tính số lượt nướng làm tròn lên và tổng thời gian nướng\n"
        "so_luot = n // k\n"
        "if n % k != 0:\n"
        "    so_luot = so_luot + 1\n"
        "tong_phut = so_luot * t\n"
        "print(so_luot, tong_phut)"
    ),
    "TT038": (
        "# Đọc số vở, đơn giá, phần trăm giảm giá và mức khuyến mãi mua M tặng 1\n"
        "n, g, d, m = map(int, input().split())\n"
        "# Tính số quyển phải trả tiền theo Cách 2\n"
        "so_nhom = n // (m + 1)\n"
        "phan_le = n % (m + 1)\n"
        "quyen_tra = so_nhom * m + phan_le\n"
        "# So sánh 100 lần số tiền hai cách bằng số nguyên để tránh sai số số thực\n"
        "tien_1 = n * g * (100 - d)\n"
        "tien_2 = quyen_tra * g * 100\n"
        "if tien_1 < tien_2:\n"
        "    print('CACH 1')\n"
        "elif tien_2 < tien_1:\n"
        "    print('CACH 2')\n"
        "else:\n"
        "    print('BANG NHAU')"
    ),
    "TT039": (
        "# Đọc số lớp, mức mốc K và số tiền quyên góp của từng lớp\n"
        "n, k = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "tong_quy = 0\n"
        "# Cộng tiền từng lớp và cộng thêm một nửa phần vượt mốc K (nếu có)\n"
        "for tien in a:\n"
        "    tong_quy = tong_quy + tien\n"
        "    if tien > k:\n"
        "        tong_quy = tong_quy + (tien - k) // 2\n"
        "print(tong_quy)"
    ),
    "TT040": (
        "# Đọc mục tiêu N mét vải và thời gian dệt 1 mét của ba máy\n"
        "n, t1, t2, t3 = map(int, input().split())\n"
        "nhanh_nhat = min(t1, t2, t3)\n"
        "# Tìm kiếm nhị phân thời gian nhỏ nhất để tổng số mét vải đạt >= N\n"
        "trai = 1\n"
        "phai = n * nhanh_nhat\n"
        "while trai < phai:\n"
        "    giua = (trai + phai) // 2\n"
        "    tong_met = (giua // t1) + (giua // t2) + (giua // t3)\n"
        "    if tong_met >= n:\n"
        "        phai = giua\n"
        "    else:\n"
        "        trai = giua + 1\n"
        "print(trai)"
    ),
    "TT041": (
        "# Đọc số năm N, số cây năm đầu A và mức trần M\n"
        "n, a, m = map(int, input().split())\n"
        "tong_cay = 0\n"
        "so_nam_tran = 0\n"
        "hien_tai = a\n"
        "nam_da_lam = 0\n"
        "# Mô phỏng từng năm nhân đôi cho tới khi chạm trần M hoặc hết N năm\n"
        "while nam_da_lam < n and hien_tai < m:\n"
        "    tong_cay = tong_cay + hien_tai\n"
        "    nam_da_lam = nam_da_lam + 1\n"
        "    hien_tai = hien_tai * 2\n"
        "    if hien_tai > m:\n"
        "        hien_tai = m\n"
        "# Các năm còn lại đều trồng đúng mức trần M cây\n"
        "con_lai = n - nam_da_lam\n"
        "if con_lai > 0:\n"
        "    tong_cay = tong_cay + con_lai * m\n"
        "    so_nam_tran = con_lai\n"
        "print(tong_cay)\n"
        "print(so_nam_tran)"
    ),

    # ==================== batch_08b (20 bài) ====================
    "DL043": (
        "# Đọc N, hai ngưỡng [T, H] và dãy số\n"
        "n, t, h = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "tong = 0\n"
        "doi = 0\n"
        "# Kẹp từng phần tử về đoạn [T, H], cộng dồn tổng và đếm số phần tử bị đổi\n"
        "for i in range(n):\n"
        "    gia_tri = min(h, max(t, a[i]))\n"
        "    tong = tong + gia_tri\n"
        "    if gia_tri != a[i]:\n"
        "        doi = doi + 1\n"
        "print(tong, doi)"
    ),
    "DL044": (
        "# Đọc N, K, dãy số và khởi tạo mảng đếm tần suất số dư tổng tiền tố\n"
        "n, k = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "dem = [0] * k\n"
        "dem[0] = 1\n"
        "du = 0\n"
        "kq = 0\n"
        "# Hai tổng tiền tố có cùng số dư khi chia cho K tạo thành một đoạn con chia hết cho K\n"
        "for x in a:\n"
        "    du = (du + x) % k\n"
        "    kq = kq + dem[du]\n"
        "    dem[du] = dem[du] + 1\n"
        "print(kq)"
    ),
    "DL045": (
        "# Đọc N, K và danh sách dãy số\n"
        "n, k = map(int, input().split())\n"
        "a = list(map(int, input().split()))\n"
        "# Duy trì phần tử lớn nhất ở bên trái cách j ít nhất K bước để tìm tổng cặp lớn nhất\n"
        "max_trai = a[0]\n"
        "tong_max = a[0] + a[k]\n"
        "j = k\n"
        "while j < n:\n"
        "    if a[j - k] > max_trai:\n"
        "        max_trai = a[j - k]\n"
        "    cur = max_trai + a[j]\n"
        "    if cur > tong_max:\n"
        "        tong_max = cur\n"
        "    j = j + 1\n"
        "# Tìm giá trị lớn nhất trên toàn bộ dãy\n"
        "lon_nhat = a[0]\n"
        "for x in a:\n"
        "    if x > lon_nhat:\n"
        "        lon_nhat = x\n"
        "print(tong_max)\n"
        "print(lon_nhat)"
    ),
    "DT043": (
        "# Đọc dãy số và duyệt mọi cặp chỉ số (i, j) với i < j\n"
        "n = int(input())\n"
        "a = list(map(int, input().split()))\n"
        "dem = 0\n"
        "for i in range(n):\n"
        "    for j in range(i + 1, n):\n"
        "        # Kiểm tra tổng lẻ và tích chia hết cho 6\n"
        "        if (a[i] + a[j]) % 2 == 1 and (a[i] * a[j]) % 6 == 0:\n"
        "            dem = dem + 1\n"
        "print(dem)"
    ),
    "DT044": (
        "# Đọc N, K và tách các số 1..N thành K nhóm theo số dư khi chia cho K\n"
        "n, k = map(int, input().split())\n"
        "q = n // k\n"
        "r = n % k\n"
        "# Có r nhóm gồm (q + 1) số và (k - r) nhóm gồm q số; tính tổng số cặp chọn 2 trong mỗi nhóm\n"
        "nhom_lon = r * (q + 1) * q // 2\n"
        "nhom_nho = (k - r) * q * (q - 1) // 2\n"
        "print(nhom_lon + nhom_nho)"
    ),
    "DT045": (
        "# Đọc N, M, P và đặt modulo 1000000007\n"
        "n, m, p = map(int, input().split())\n"
        "mod = 1000000007\n"
        "# Tích chẵn bằng tổng số bộ ba trừ số bộ ba gồm toàn số lẻ\n"
        "tong = n * m * p\n"
        "toan_le = ((n + 1) // 2) * ((m + 1) // 2) * ((p + 1) // 2)\n"
        "kq = (tong - toan_le) % mod\n"
        "print(kq)"
    ),
    "MP043": (
        "# Đọc điểm ba vòng của hai đội và tính tổng điểm từng đội\n"
        "a1, a2, a3 = map(int, input().split())\n"
        "b1, b2, b3 = map(int, input().split())\n"
        "tong_a = a1 + a2 + a3\n"
        "tong_b = b1 + b2 + b3\n"
        "# So sánh tổng điểm trước, nếu bằng nhau thì so sánh điểm vòng 3\n"
        "if tong_a > tong_b:\n"
        "    print('SAO MAI')\n"
        "elif tong_b > tong_a:\n"
        "    print('BINH MINH')\n"
        "elif a3 > b3:\n"
        "    print('SAO MAI')\n"
        "elif b3 > a3:\n"
        "    print('BINH MINH')\n"
        "else:\n"
        "    print('HOA')"
    ),
    "MP044": (
        "# Đọc dung tích V và lượng nước hứng/bay hơi hằng ngày\n"
        "v, a, b, c = map(int, input().split())\n"
        "# Tìm kiếm nhị phân ngày đầu tiên mực nước ban ngày đạt >= V\n"
        "lo = 1\n"
        "hi = v // (a - b) + 7\n"
        "while lo < hi:\n"
        "    mid = (lo + hi) // 2\n"
        "    # Tính lượng nước tích lũy sau (mid - 1) ngày trước đó rồi cộng ban ngày thứ mid\n"
        "    cn_truoc = (mid - 1) // 7\n"
        "    thuong_truoc = (mid - 1) - cn_truoc\n"
        "    nuoc = thuong_truoc * (a - b) + cn_truoc * (c - b)\n"
        "    if mid % 7 == 0:\n"
        "        nuoc = nuoc + c\n"
        "    else:\n"
        "        nuoc = nuoc + a\n"
        "    if nuoc >= v:\n"
        "        hi = mid\n"
        "    else:\n"
        "        lo = mid + 1\n"
        "print(lo)"
    ),
    "MP045": (
        "# Đọc bước lẻ A, bước chẵn B và tọa độ đích D\n"
        "a, b, d = map(int, input().split())\n"
        "# Mỗi cặp hai bước tiến được (A + B); tính số cặp nguyên và phần còn dư\n"
        "chu_ky = a + b\n"
        "cap = d // chu_ky\n"
        "du = d % chu_ky\n"
        "if du == 0:\n"
        "    print(cap * 2)\n"
        "elif du <= a:\n"
        "    print(cap * 2 + 1)\n"
        "else:\n"
        "    print(cap * 2 + 2)"
    ),
    "LH043": (
        "# Đọc kích thước phủ bì D, R và độ dày viền gỗ W\n"
        "d, r, w = map(int, input().split())\n"
        "# Tính diện tích phần tranh bên trong rồi trừ khỏi diện tích toàn khung để ra viền\n"
        "tranh = (d - 2 * w) * (r - 2 * w)\n"
        "vien = d * r - tranh\n"
        "print(tranh, vien)"
    ),
    "LH044": (
        "# Đọc bán kính R và dùng hai con trỏ (x tăng, y giảm) đếm điểm nguyên trong góc phần tư\n"
        "r = int(input())\n"
        "r2 = r * r\n"
        "y = r\n"
        "dem = 0\n"
        "# Với mỗi x, giảm y tới khi x^2 + y^2 <= R^2 để cộng (y + 1) điểm hợp lệ\n"
        "for x in range(r + 1):\n"
        "    x2 = x * x\n"
        "    while y >= 0 and x2 + y * y > r2:\n"
        "        y = y - 1\n"
        "    dem = dem + y + 1\n"
        "print(dem)"
    ),
    "LH045": (
        "# Đọc cạnh bảng chẵn N và xác định số khung đồng tâm màu Xanh (chỉ số lẻ)\n"
        "n = int(input())\n"
        "m = n // 2\n"
        "so_vong = (m + 1) // 2\n"
        "# Số ô trên các khung Xanh lập thành cấp số cộng; tính khung đầu, khung cuối rồi tính tổng\n"
        "vong_dau = 4 * (n - 1)\n"
        "k_cuoi = 2 * so_vong - 1\n"
        "vong_cuoi = 4 * (n - 2 * k_cuoi + 1)\n"
        "kq = so_vong * (vong_dau + vong_cuoi) // 2\n"
        "print(kq)"
    ),
    "TU042": (
        "# Đọc số bi ba hộp cùng số bi dự phòng và tính tổng bi\n"
        "a, b, c, k = map(int, input().split())\n"
        "tong = a + b + c + k\n"
        "# Tìm hộp nhiều bi nhất ban đầu\n"
        "lon = a\n"
        "if b > lon:\n"
        "    lon = b\n"
        "if c > lon:\n"
        "    lon = c\n"
        "# Cân bằng được khi tổng chia hết cho 3 và mức trung bình không nhỏ hơn hộp nhiều bi nhất\n"
        "if tong % 3 == 0 and tong // 3 >= lon:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "TU043": (
        "# Đọc N, ngưỡng chiều cao M và danh sách chiều cao các hộp\n"
        "n, m = map(int, input().split())\n"
        "h = list(map(int, input().split()))\n"
        "ke1 = 0\n"
        "ke2 = 0\n"
        "# Phân loại từng hộp vào kệ 1 (<= M) hoặc kệ 2 (> M) để tính tổng chiều cao\n"
        "for x in h:\n"
        "    if x <= m:\n"
        "        ke1 = ke1 + x\n"
        "    else:\n"
        "        ke2 = ke2 + x\n"
        "# In chiều cao lớn hơn giữa hai kệ\n"
        "if ke1 >= ke2:\n"
        "    print(ke1)\n"
        "else:\n"
        "    print(ke2)"
    ),
    "TU044": (
        "# Đọc độ dài ba thanh gỗ và số đoạn cần cắt K\n"
        "a, b, c, k = map(int, input().split())\n"
        "lo = 1\n"
        "hi = a\n"
        "if b > hi:\n"
        "    hi = b\n"
        "if c > hi:\n"
        "    hi = c\n"
        "# Tìm kiếm nhị phân độ dài đoạn lớn nhất sao cho cắt được ít nhất K đoạn\n"
        "while lo < hi:\n"
        "    mid = (lo + hi + 1) // 2\n"
        "    so_doan = (a // mid) + (b // mid) + (c // mid)\n"
        "    if so_doan >= k:\n"
        "        lo = mid\n"
        "    else:\n"
        "        hi = mid - 1\n"
        "print(lo)"
    ),
    "TU045": (
        "# Đọc số khối gỗ N và tìm kiếm nhị phân số tầng tối đa của tháp tứ diện\n"
        "n = int(input())\n"
        "lo = 1\n"
        "hi = 1000000\n"
        "while lo < hi:\n"
        "    mid = (lo + hi + 1) // 2\n"
        "    # Tổng số khối gỗ cho mid tầng là mid * (mid + 1) * (mid + 2) // 6\n"
        "    can = mid * (mid + 1) * (mid + 2) // 6\n"
        "    if can <= n:\n"
        "        lo = mid\n"
        "    else:\n"
        "        hi = mid - 1\n"
        "# Tính số khối gỗ còn dư sau khi xây xong lo tầng\n"
        "du = n - lo * (lo + 1) * (lo + 2) // 6\n"
        "print(lo)\n"
        "print(du)"
    ),
    "TT042": (
        "# Đọc khối lượng, hai mức giá cùng mức giảm và cờ mang túi vải\n"
        "w, p1, p2 = map(int, input().split())\n"
        "g, t = map(int, input().split())\n"
        "# Áp dụng đơn giá theo khối lượng mua và trừ khuyến mãi nếu mang túi vải\n"
        "if w < 5:\n"
        "    tien = w * p1\n"
        "else:\n"
        "    tien = w * p2\n"
        "if t == 1:\n"
        "    tien = tien - g\n"
        "print(tien)"
    ),
    "TT043": (
        "# Đọc dung tích bồn V và dung tích hai loại bình A, B\n"
        "v, a, b = map(int, input().split())\n"
        "# Rót đầy tối đa số bình A trước, phần dư tiếp tục rót vào bình B\n"
        "binh_a = v // a\n"
        "con_lai = v % a\n"
        "binh_b = con_lai // b\n"
        "thua = con_lai % b\n"
        "print(binh_a, binh_b, thua)"
    ),
    "TT044": (
        "# Đọc mục tiêu N bánh và thông số năng suất của hai thợ\n"
        "n, a, t1, b = map(int, input().split())\n"
        "lo = 1\n"
        "hi = (n + b - 1) // b\n"
        "ck = t1 + 1\n"
        "# Tìm kiếm nhị phân số giờ nhỏ nhất để tổng số bánh hai thợ làm đạt >= N\n"
        "while lo < hi:\n"
        "    mid = (lo + hi) // 2\n"
        "    # Thợ 1 làm t1 giờ rồi nghỉ 1 giờ nên số giờ làm trong mid giờ là gio1\n"
        "    gio1 = (mid // ck) * t1 + (mid % ck)\n"
        "    banh = gio1 * a + mid * b\n"
        "    if banh >= n:\n"
        "        hi = mid\n"
        "    else:\n"
        "        lo = mid + 1\n"
        "print(lo)"
    ),
    "TT045": (
        "# Đọc số năm, hạn mức miễn phí, đơn giá và điện năng tháng hè, tháng học\n"
        "y, f, g = map(int, input().split())\n"
        "h, s = map(int, input().split())\n"
        "# Tính tổng điện năng tiêu thụ trong Y năm\n"
        "dien_nam = 3 * h + 9 * s\n"
        "tong_dien = y * dien_nam\n"
        "# Tính phần điện vượt định mức mỗi tháng hè và tháng học (không âm)\n"
        "vuot_he = h - f\n"
        "if vuot_he < 0:\n"
        "    vuot_he = 0\n"
        "vuot_hoc = s - f\n"
        "if vuot_hoc < 0:\n"
        "    vuot_hoc = 0\n"
        "# Tính tổng tiền điện phải trả trong Y năm rồi in kết quả\n"
        "tong_tien = y * (3 * vuot_he + 9 * vuot_hoc) * g\n"
        "print(tong_dien)\n"
        "print(tong_tien)"
    ),
}
