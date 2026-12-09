# -*- coding: utf-8 -*-
"""
Lời giải từng bước (STEPS) cho 150 bài thuộc batch_03a..04c
và mã lời giải có chú thích tiếng Việt (COMMENTED_SOLUTIONS) cho 50 bài thuộc batch_03c, batch_04c.
"""

STEPS = {
    # ==================== batch_03a (25 bài) ====================
    "SH012": [
        "Đọc số nguyên dương N và khởi tạo tổng các ước thực sự bằng 1.",
        "Duyệt các số d từ 2 đến phần nguyên căn bậc hai của N; nếu N chia hết cho d thì cộng d vào tổng và cộng thêm N // d khi d * d khác N.",
        "Kiểm tra nếu N lớn hơn 1 và tổng ước đúng bằng N thì in YES, ngược lại in NO.",
    ],
    "SH013": [
        "Đọc L, R và khởi tạo mảng sàng Eratosthenes gồm R + 1 phần tử, đánh dấu 0 và 1 không phải số nguyên tố.",
        "Duyệt i từ 2 khi i * i <= R; nếu i còn được đánh dấu là nguyên tố thì loại toàn bộ các bội của i từ i * i đến R.",
        "Đếm số phần tử được đánh dấu là nguyên tố trong đoạn từ L đến R rồi in kết quả.",
    ],
    "SH014": [
        "Đọc tử số A và mẫu số B, sao chép sang hai biến phụ x và y.",
        "Áp dụng thuật toán Euclid chia lấy dư liên tiếp cho đến khi y bằng 0 để tìm ước chung lớn nhất là x.",
        "Chia nguyên A và B cho x rồi in ra tử số và mẫu số sau khi rút gọn.",
    ],
    "SH015": [
        "Đọc số nguyên dương N rồi chia liên tiếp cho 2 chừng nào N còn chẵn để loại hết thừa số 2.",
        "Duyệt các số lẻ u tăng mỗi bước 2 đơn vị trong khi u * u <= N để tìm mọi cặp ước lẻ của phần lẻ còn lại.",
        "Mỗi khi N chia hết cho u thì tăng biến đếm thêm 1 (nếu u * u == N) hoặc thêm 2 (nếu ngược lại), cuối cùng in kết quả.",
    ],
    "SH016": [
        "Đọc số nguyên dương N, số nguyên tố P và khởi tạo số mũ bằng 0.",
        "Áp dụng công thức Legendre: lặp chừng nào N >= P, chia nguyên N cho P rồi cộng thương mới vào biến số mũ.",
        "In ra giá trị số mũ lớn nhất của P trong giai thừa của N.",
    ],
    "SH017": [
        "Đọc hai số nguyên dương N, K và tính số dư du = N % K.",
        "Tính bội lớn nhất không vượt quá N bằng hiệu N - du.",
        "Nếu du bằng 0 thì bội trên bằng chính N, ngược lại bằng bội dưới cộng K, rồi in hai bội trên hai dòng.",
    ],
    "CS012": [
        "Đọc số nguyên dương N dưới dạng xâu ký tự và khởi tạo biến tích bằng 1.",
        "Duyệt từng ký tự chữ số trong xâu; bỏ qua chữ số 0 và nhân dồn giá trị nguyên của các chữ số khác 0 vào biến tích.",
        "In ra tích các chữ số khác 0 thu được.",
    ],
    "CS013": [
        "Đọc số tự nhiên N dưới dạng xâu ký tự và đặt biến cờ hợp lệ bằng True.",
        "Duyệt từng cặp chữ số liền kề từ trái sang phải; nếu chữ số đứng trước lớn hơn hoặc bằng chữ số đứng sau thì gán cờ bằng False và dừng vòng lặp.",
        "Dựa vào biến cờ để in YES nếu các chữ số tăng dần chặt, ngược lại in NO.",
    ],
    "CS014": [
        "Đọc N dưới dạng xâu, sắp xếp các ký tự chữ số tăng dần thành danh sách và đảo ngược danh sách đó để ghép thành số lớn nhất.",
        "Nếu chữ số đầu tiên của danh sách tăng dần là 0, tìm vị trí chữ số khác 0 đầu tiên rồi hoán đổi lên đầu.",
        "Ghép danh sách sau xử lý thành số nhỏ nhất rồi in hai số nối với nhau bằng dấu gạch ngang.",
    ],
    "CS015": [
        "Đọc L, R và tạo sẵn tập hợp các số nguyên tố không vượt quá 45 (vì R <= 10^5 nên tổng chữ số lớn nhất là 45).",
        "Duyệt từng số trong đoạn từ L đến R, tách từng chữ số bằng phép chia lấy dư 10 và chia nguyên 10 để tính tổng chữ số.",
        "Nếu tổng chữ số thuộc tập số nguyên tố đã tạo thì tăng biến đếm lên 1, sau cùng in tổng số đếm được.",
    ],
    "CS016": [
        "Đọc số nguyên dương N dưới dạng xâu s và khởi tạo đáp án tốt nhất bằng chính s.",
        "Duyệt mọi cặp chỉ số biên (i, j) với i < j; khi s[j] > s[i] thì đảo ngược đoạn con từ i đến j để tạo xâu mới.",
        "So sánh xâu mới với đáp án hiện tại để cập nhật giá trị lớn hơn, cuối cùng in ra số lớn nhất.",
    ],
    "CS017": [
        "Đọc N, chữ số D và tách N thành số nhóm tròn chục (N // 10) cùng phần dư cuối (N % 10).",
        "Nếu D bằng 0 thì chỉ có các số tròn chục thỏa mãn nên kết quả bằng số nhóm.",
        "Nếu D khác 0 thì cộng thêm 1 khi phần dư lớn hơn hoặc bằng D, ngược lại giữ nguyên số nhóm rồi in kết quả.",
    ],
    "DS012": [
        "Đọc số nguyên dương N và khởi tạo biến tổng bằng 0, biến đếm k bằng 1.",
        "Lặp trong khi k <= N, mỗi bước cộng k^3 vào biến tổng rồi tăng k lên 1.",
        "In ra tổng các lập phương sau khi kết thúc vòng lặp.",
    ],
    "DS013": [
        "Đọc số nguyên dương N; xử lý trực tiếp các trường hợp nhỏ khi N bằng 1, 2 (dư 1) hoặc N bằng 3 (dư 2).",
        "Với N >= 4, lưu ba số hạng liên tiếp ban đầu là 1, 1, 2 rồi lặp từ 4 đến N, mỗi bước lấy tổng ba số chia dư cho 100 và dịch chuyển ba biến.",
        "In ra phần dư khi chia cho 100 cùng chữ số hàng đơn vị lấy bằng phép chia dư cho 10.",
    ],
    "DS014": [
        "Đọc bốn số A, K, M, N và gán giá trị hiện tại x = A.",
        "Lặp N - 1 lần; mỗi bước kiểm tra tính chẵn lẻ của x để cập nhật x = (x + K) % M nếu chẵn hoặc x = (2 * x + 1) % M nếu lẻ.",
        "In ra giá trị x thu được ở bước cuối cùng.",
    ],
    "DS015": [
        "Đọc số nguyên dương X và tính giá trị d = 8 * X + 1 vì X là số tam giác khi và chỉ khi 8 * X + 1 là số chính phương.",
        "Tính phần nguyên căn bậc hai của d và tinh chỉnh tăng hoặc giảm để tránh sai số số thực.",
        "Kiểm tra nếu bình phương của giá trị căn đúng bằng d thì in YES, ngược lại in NO.",
    ],
    "DS016": [
        "Đọc A, B, K, dùng thuật toán Euclid tìm ước chung lớn nhất để suy ra bội chung nhỏ nhất của A và B.",
        "Thực hiện tìm kiếm nhị phân trên đoạn từ 1 đến min(A, B) * K để tìm số nhỏ nhất thỏa mãn.",
        "Với mỗi mốc giữa, đếm số bội hợp lệ bằng giua // A + giua // B - giua // bcnn rồi thu hẹp đoạn tìm kiếm đến khi gặp nhau và in kết quả.",
    ],
    "DS017": [
        "Đọc chỉ số hàng K.",
        "Áp dụng quy luật dãy số lẻ theo hàng: số đầu tiên của hàng thứ K bằng K * K - K + 1 và tổng toàn bộ hàng thứ K bằng K^3.",
        "In số đầu tiên ở dòng một và tổng các số trên hàng ở dòng hai.",
    ],
    "DS018": [
        "Đọc số nguyên dương N và khởi tạo biến tổng bằng 0, chỉ số i bằng 1.",
        "Lặp khi i <= N: tính thương q = N // i, xác định chỉ số lớn nhất j = N // q có cùng thương q rồi cộng q * (j - i + 1) vào tổng.",
        "Cập nhật i = j + 1 cho nhóm kế tiếp và in ra tổng sau khi hoàn tất vòng lặp.",
    ],
    "CK011": [
        "Đọc ô xuất phát S, số nấc K và lưu bộ 5 tên màu theo đúng thứ tự vòng tròn.",
        "Tính chỉ số màu mới bằng phép chia lấy dư (S - 1 + K) % 5.",
        "Tra bảng màu tại chỉ số vừa tìm và in tên màu tương ứng.",
    ],
    "CK012": [
        "Đọc thời gian sáng A, thời gian tắt B và tổng thời gian T, tính độ dài một chu kỳ là A + B.",
        "Chia T cho độ dài chu kỳ để tìm số chu kỳ trọn vẹn và số giây dư còn lại.",
        "Cộng số giây sáng của các chu kỳ trọn vẹn với phần sáng trong đoạn dư là min(phần dư, A) rồi in kết quả.",
    ],
    "CK013": [
        "Đọc các chu kỳ A, B, C và mốc thời gian T.",
        "Dùng thuật toán Euclid tìm bội chung nhỏ nhất của A và B, sau đó tiếp tục tìm bội chung nhỏ nhất bcnn của kết quả đó với C.",
        "Tính số lần ba chuông cùng reo trong khoảng từ giây 1 đến T bằng T // bcnn rồi in bcnn và số lần.",
    ],
    "CK014": [
        "Đọc X0, A, B, M và tạo mảng kích thước M khởi tạo bằng -1 để ghi nhận bước xuất hiện đầu tiên của từng số dư.",
        "Bắt đầu từ x = X0 % M và bước bằng 0; lặp chừng nào x chưa xuất hiện để lưu bước hiện tại, tính số kế tiếp (A * x + B) % M và tăng bước.",
        "Khi gặp lại một giá trị đã có trong mảng, lấy bước hiện tại trừ bước xuất hiện đầu tiên của giá trị đó để in độ dài chu kỳ.",
    ],
    "CK015": [
        "Đọc tổng số bóng đèn N và bước nhảy K.",
        "Dùng thuật toán Euclid tìm ước chung lớn nhất p của N và K.",
        "Tính số bóng đèn khác nhau được ghé qua bằng N // p rồi in kết quả.",
    ],
    "CK016": [
        "Đọc danh sách 7 số phiếu phát trong tuần, ngày bắt đầu S và tổng số ngày N.",
        "Tách N thành số tuần trọn vẹn (N // 7) nhân tổng phiếu cả tuần, rồi cộng thêm số phiếu của N % 7 ngày dư quay vòng từ vị trí S - 1.",
        "Tính thứ tự ngày kết thúc trong tuần theo công thức (S - 1 + N - 1) % 7 + 1 rồi in tổng phiếu và ngày kết thúc.",
    ],
    # ==================== batch_03b (25 bài) ====================
    "XK012": [
        "Đọc xâu ký tự S và chuẩn bị tập 5 chữ cái nguyên âm a, e, i, o, u cùng biến đếm bằng 0.",
        "Duyệt qua từng ký tự trong xâu S; nếu ký tự nằm trong tập nguyên âm thì tăng biến đếm lên 1.",
        "In ra tổng số ký tự nguyên âm đếm được.",
    ],
    "XK013": [
        "Đọc câu đầu vào và dùng phương thức split() để tách thành danh sách các từ, tự động bỏ khoảng trắng thừa.",
        "Đảo ngược thứ tự các phần tử trong danh sách từ bằng reverse().",
        "Nối lại các từ bằng đúng một dấu cách rồi in câu kết quả.",
    ],
    "XK014": [
        "Đọc xâu ký tự S, tạo danh sách kết quả rỗng và lưu ký tự liền trước khởi tạo bằng xâu rỗng.",
        "Duyệt từng ký tự trong S; nếu ký tự hiện tại khác ký tự liền trước thì thêm vào danh sách kết quả và cập nhật ký tự liền trước.",
        "Ghép các ký tự trong danh sách thành xâu rồi in kết quả.",
    ],
    "XK015": [
        "Đọc xâu văn bản T, xâu mẫu P và khởi tạo biến đếm cùng vị trí bắt đầu tìm bằng 0.",
        "Dùng vòng lặp gọi t.find(p, bat_dau); nếu trả về -1 thì dừng vì không còn xuất hiện thêm.",
        "Mỗi khi tìm thấy tại vị trí vt, tăng biến đếm lên 1 và đặt vị trí tìm tiếp theo là vt + 1 để tính cả trường hợp gối chồng, cuối cùng in biến đếm.",
    ],
    "XK016": [
        "Đọc hai xâu A, B và khởi tạo con trỏ i = 0 trỏ vào ký tự đang cần khớp của xâu A.",
        "Duyệt từng ký tự trong xâu B; nếu i chưa hết xâu A và ký tự hiện tại khớp với A[i] thì tăng i lên 1.",
        "Sau vòng lặp, kiểm tra nếu i đúng bằng độ dài xâu A thì in YES, ngược lại in NO.",
    ],
    "XK017": [
        "Đọc câu đầu vào và tách thành danh sách các từ bằng split().",
        "Khởi tạo từ dài nhất và độ dài lớn nhất bằng từ đầu tiên, sau đó duyệt qua toàn bộ danh sách và chỉ cập nhật khi gặp từ dài hơn hẳn để giữ từ đầu tiên.",
        "In ra từ dài nhất ở dòng một, rồi in độ dài của nó cùng tổng số từ ở dòng hai.",
    ],
    "TG011": [
        "Đọc hai số nguyên dương M và Y tương ứng với tháng và năm.",
        "Nếu M thuộc nhóm tháng 31 ngày hoặc tháng 30 ngày thì in trực tiếp 31 hoặc 30.",
        "Riêng tháng 2, kiểm tra điều kiện năm nhuận (chia hết cho 400 hoặc chia hết cho 4 nhưng không chia hết cho 100) để in 29 hoặc 28.",
    ],
    "TG012": [
        "Đọc năm số H, M, K, L, R tương ứng giờ bắt đầu, phút bắt đầu, số tập, thời lượng mỗi tập và thời gian nghỉ.",
        "Tính tổng thời lượng buổi chiếu gồm K tập phim và K - 1 khoảng nghỉ: K * L + (K - 1) * R.",
        "Cộng thời lượng này vào số phút kể từ đầu ngày (H * 60 + M), lấy dư cho 1440 rồi đổi lại ra giờ và phút để in.",
    ],
    "TG013": [
        "Đọc năm Y cùng hai mốc ngày tháng (d1, m1) và (d2, m2), tạo bảng số ngày của 12 tháng và cập nhật tháng 2 thành 29 nếu Y là năm nhuận.",
        "Tính thứ tự trong năm của từng ngày bằng cách cộng số ngày của các tháng đứng trước nó với số ngày hiện tại.",
        "Lấy hiệu giữa thứ tự ngày thứ hai và thứ tự ngày thứ nhất rồi in kết quả.",
    ],
    "TG014": [
        "Đọc thời điểm hiện tại gồm giờ H, phút M và giây S, sau đó tăng S lên 1.",
        "Kiểm tra tràn theo thứ tự: nếu S bằng 60 thì đặt S = 0 và tăng M; nếu M bằng 60 thì đặt M = 0 và tăng H; nếu H bằng 24 thì đặt H = 0.",
        "In ra thời điểm mới theo định dạng đủ hai chữ số HH:MM:SS.",
    ],
    "TG015": [
        "Đọc ba số nguyên dương D, M, Y và đặt biến cờ hợp lệ bằng False.",
        "Nếu tháng M nằm trong đoạn từ 1 đến 12, xác định số ngày tối đa của tháng M có xét năm nhuận cho tháng 2.",
        "Kiểm tra ngày D nằm từ 1 đến số ngày tối đa để cập nhật cờ, cuối cùng in YES nếu hợp lệ và NO nếu ngược lại.",
    ],
    "TG016": [
        "Đọc chu kỳ P, Q của hai đồng hồ và số ngày T.",
        "Dùng thuật toán Euclid tìm ước chung lớn nhất của P và Q để tính bội chung nhỏ nhất bcnn.",
        "Đổi T ngày thành tổng số phút T * 1440 rồi chia nguyên cho bcnn và in số lần hai đồng hồ cùng vang.",
    ],
    "TG017": [
        "Đọc danh sách N khoảng thời gian [L, R] rồi sắp xếp tăng dần theo thời điểm bắt đầu.",
        "Khởi tạo khung hiện tại bằng khoảng đầu tiên, sau đó duyệt các khoảng còn lại: nếu chồng lấn hoặc chạm đầu mút thì mở rộng đầu phải của khung hiện tại.",
        "Khi gặp khoảng tách rời thì cộng độ dài khung cũ vào tổng phút, tăng số khung lên 1 và mở khung mới; sau vòng lặp cộng nốt khung cuối cùng rồi in hai kết quả.",
    ],
    "DL011": [
        "Đọc số phần tử N, dãy số a và đặt hai chỉ số trái = 0, phải = N - 1 cùng biến cờ đối xứng bằng True.",
        "Lặp trong khi trái < phải để so sánh từng cặp phần tử a[trai] và a[phai]; nếu khác nhau thì đặt cờ bằng False và dừng sớm.",
        "Tăng trái và giảm phải sau mỗi bước khớp; kết thúc vòng lặp in YES nếu cờ là True, ngược lại in NO.",
    ],
    "DL012": [
        "Đọc số phần tử N, dãy số a và khởi tạo hai danh sách rỗng để chứa các số chẵn và các số lẻ.",
        "Duyệt lần lượt từng phần tử trong dãy, phân loại vào danh sách chẵn hoặc lẻ để giữ nguyên thứ tự ban đầu.",
        "Ghép danh sách chẵn đứng trước danh sách lẻ rồi in các phần tử cách nhau bởi dấu cách.",
    ],
    "DL013": [
        "Đọc số lượng N và dãy N số hiện có.",
        "Tính tổng đầy đủ của các số từ 1 đến N + 1 bằng công thức (N + 1) * (N + 2) // 2.",
        "Lấy tổng đầy đủ trừ đi tổng các phần tử trong dãy đã cho rồi in số bị mất.",
    ],
    "DL014": [
        "Đọc N, dãy số a và tạo một tập hợp set rỗng để đánh dấu các giá trị đã gặp cùng danh sách kết quả.",
        "Duyệt từng phần tử của dãy; nếu phần tử chưa có trong tập đã gặp thì thêm vào tập và lưu vào danh sách kết quả.",
        "In các phần tử trong danh sách kết quả cách nhau bởi một dấu cách.",
    ],
    "DL015": [
        "Đọc N, ngưỡng tổng S, dãy số nguyên dương a và khởi tạo cửa sổ trượt với đầu trái = 0, tổng hiện tại = 0, độ dài lớn nhất = 0.",
        "Duyệt đầu phải từ 0 đến N - 1 để cộng a[phai] vào tổng; chừng nào tổng vượt quá S thì trừ a[trai] và dịch đầu trái sang phải.",
        "Cập nhật độ dài lớn nhất bằng phai - trai + 1 sau mỗi bước rồi in kết quả cuối cùng.",
    ],
    "DL016": [
        "Đọc N, dãy số a, tính trước tổng toàn dãy và khởi tạo tổng bên trái bằng 0 cùng kết quả mặc định khi chưa tìm thấy.",
        "Duyệt từng chỉ số i từ 0 đến N - 1, suy ra tổng bên phải bằng tổng toàn dãy trừ tổng bên trái trừ a[i].",
        "Nếu tổng bên trái bằng tổng bên phải thì ghi nhận vị trí i + 1 cùng tổng một bên rồi dừng; nếu không thì cộng a[i] vào tổng bên trái và cuối cùng in hai dòng kết quả.",
    ],
    "DT011": [
        "Đọc số áo A, số quần B, số giày C và số cặp áo quần bị loại K.",
        "Tính số cặp áo quần hợp lệ bằng A * B - K.",
        "Nhân số cặp áo quần hợp lệ với số đôi giày C rồi in tổng số bộ trang phục.",
    ],
    "DT012": [
        "Đọc hai số nguyên dương A, B và khởi tạo biến đếm bằng 0.",
        "Duyệt tất cả các số có hai chữ số từ 10 đến 99.",
        "Mỗi khi gặp số chia hết cho A hoặc chia hết cho B thì tăng biến đếm thêm 1, sau đó in kết quả.",
    ],
    "DT013": [
        "Đọc ba số nguyên dương A, B, C và khởi tạo số nghiệm bằng 0.",
        "Duyệt giá trị nguyên dương x từ 1 đến C // A và tính phần còn lại du = C - A * x.",
        "Nếu du dương và chia hết cho B thì tồn tại nghiệm y nguyên dương nên tăng số nghiệm lên 1, cuối cùng in kết quả.",
    ],
    "DT014": [
        "Đọc N, M, ngưỡng chênh lệch D và hai danh sách chiều cao rồi sắp xếp cả hai danh sách theo thứ tự tăng dần.",
        "Dùng hai con trỏ trái, phải trên dãy B để duy trì đoạn các phần tử thỏa mãn từ x - D đến x + D cho mỗi phần tử x của dãy A.",
        "Cộng số phần tử trong đoạn hợp lệ (phải - trái) vào tổng số cặp sau mỗi bước rồi in tổng cuối cùng.",
    ],
    "DT015": [
        "Đọc số nguyên dương N.",
        "Xét tính chẵn lẻ của N để tính nhanh bằng công thức: nếu N chẵn thì đặt k = N // 2 và kết quả bằng (k - 1) * k; nếu N lẻ thì đặt k = (N - 1) // 2 và kết quả bằng k * k.",
        "In ra tổng số cặp số nguyên dương thỏa mãn.",
    ],
    "DT016": [
        "Đọc hai số nguyên dương N và K.",
        "Áp dụng công thức tổng cấp số cộng của các giá trị từ N - 1 giảm về N - K là K * N - K * (K + 1) // 2.",
        "In ra số cách chọn hai số thỏa mãn yêu cầu.",
    ],
    # ==================== batch_03c (25 bài) ====================
    "MP011": [
        "Đọc số lượt chơi N và khởi tạo tổng điểm của đội Xanh và đội Đỏ đều bằng 0.",
        "Lặp qua N lượt để đọc cặp số (a, b): cộng 3 điểm cho đội có số lớn hơn, hoặc cộng 1 điểm cho cả hai đội nếu bằng nhau.",
        "In ra tổng điểm của đội Xanh và đội Đỏ trên cùng một dòng.",
    ],
    "MP012": [
        "Đọc số ván chơi N và khởi tạo số ván thắng của An và Bình bằng 0.",
        "Duyệt từng ván đọc hai ký tự (x, y): bỏ qua nếu hòa, tăng điểm cho An khi gặp một trong ba cặp thắng (K-G, B-K, G-B), ngược lại tăng điểm cho Bình.",
        "So sánh tổng số ván thắng của hai bạn để in AN, BINH hoặc HOA.",
    ],
    "MP013": [
        "Đọc số học sinh N, danh sách mệnh giá tiền và khởi tạo số tờ 5 nghìn hiện có cùng số bạn được phục vụ bằng 0.",
        "Duyệt lần lượt từng bạn trong hàng: nếu trả tờ 5 thì tăng số tờ 5 và số bạn phục vụ; nếu trả tờ 10 và còn tờ 5 thì giảm tờ 5 đi 1 và tăng số bạn phục vụ.",
        "Nếu gặp bạn trả tờ 10 mà quầy hết tờ 5 thì dừng ngay vòng lặp rồi in số bạn liên tiếp đã phục vụ.",
    ],
    "MP014": [
        "Đọc N, danh sách các tầng yêu cầu và khởi tạo tầng hiện tại bằng 1, tổng tầng di chuyển bằng 0, tổng thời gian bằng 0.",
        "Duyệt từng tầng đích f: tính số tầng chênh lệch rồi cộng vào tổng tầng, sau đó cộng thời gian đi lên (nhân 2 giây) hoặc đi xuống (nhân 1 giây) cùng 5 giây mở cửa.",
        "Cập nhật lại tầng hiện tại bằng f sau mỗi chặng và cuối cùng in tổng số tầng cùng tổng số giây.",
    ],
    "MP015": [
        "Đọc độ dày ban đầu T, độ dày mục tiêu H và khởi tạo số lần gấp bằng 0, độ dày hiện tại bằng T.",
        "Lặp chừng nào độ dày hiện tại nhỏ hơn H, mỗi bước nhân đôi độ dày và tăng số lần gấp lên 1.",
        "In ra số lần gấp ít nhất khi vòng lặp dừng.",
    ],
    "MP016": [
        "Đọc số kẹo A, B của hai hộp và khởi tạo tổng số bước bằng 0.",
        "Lặp chừng nào A khác B bằng cách gộp nhiều phép trừ liên tiếp trên hộp lớn hơn bằng phép chia nguyên và chia lấy dư.",
        "Nếu hộp lớn chia hết cho hộp nhỏ thì cộng thương trừ 1 bước và gán hai hộp bằng nhau, ngược lại cộng thương bước và thay hộp lớn bằng số dư; cuối cùng in tổng số bước.",
    ],
    "MP017": [
        "Đọc số viên sỏi N và số viên tối đa bốc mỗi lượt K.",
        "Tính chu kỳ chiến thắng K + 1 và lấy phần dư của N khi chia cho K + 1.",
        "Nếu phần dư khác 0 thì An có chiến thuật thắng nên in AN, ngược lại in BINH.",
    ],
    "LH011": [
        "Đọc ba độ dài A, B, C rồi sắp xếp tăng dần thành ba cạnh x <= y <= z.",
        "Kiểm tra điều kiện lập thành tam giác x + y <= z để in KHONG nếu không thỏa mãn.",
        "Nếu là tam giác, phân loại theo thứ tự ưu tiên: ba cạnh bằng nhau in DEU, thỏa định lý Pytago in VUONG, có hai cạnh bằng nhau in CAN, còn lại in THUONG.",
    ],
    "LH012": [
        "Đọc chiều dài A, chiều rộng B của phòng và cạnh tấm thảm vuông C.",
        "Tính số tấm thảm cần thiết theo mỗi chiều bằng phép chia làm tròn lên (A + C - 1) // C và (B + C - 1) // C.",
        "Nhân số tấm của hai chiều lại với nhau rồi in tổng số tấm thảm tối thiểu.",
    ],
    "LH013": [
        "Đọc số điểm N cùng tọa độ điểm đầu tiên để khởi tạo min_x, max_x, min_y và max_y.",
        "Duyệt N - 1 điểm còn lại để cập nhật giá trị nhỏ nhất và lớn nhất của hoành độ và tung độ.",
        "Tính diện tích khung chữ nhật bao nhỏ nhất bằng (max_x - min_x) * (max_y - min_y) rồi in kết quả.",
    ],
    "LH014": [
        "Đọc kích thước bảng M, N và tọa độ ô (R, C), sau đó tính số nhỏ nhất và số lớn nhất trên hàng R là (R - 1) * N + 1 và R * N.",
        "Xác định giá trị tại ô (R, C): nếu hàng R lẻ thì đếm tăng từ đầu hàng (dau + C - 1), nếu hàng R chẵn thì đếm giảm từ cuối hàng (cuoi - C + 1).",
        "Tính tổng các số trên hàng R theo công thức cấp số cộng (dau + cuoi) * N // 2 rồi in cả hai giá trị.",
    ],
    "LH015": [
        "Đọc kích thước N của lưới ô vuông và đặt hằng số modulo 1000000007.",
        "Tính số cách chọn một đoạn ngang (hoặc dọc) bằng N * (N + 1) // 2 rồi lấy dư cho modulo.",
        "Bình phương số đoạn vừa tính, chia lấy dư cho 1000000007 rồi in kết quả.",
    ],
    "LH016": [
        "Đọc diện tích S và tính phần nguyên căn bậc hai r của S (có tinh chỉnh tăng giảm để đảm bảo chính xác).",
        "Duyệt ngược ước d từ r về 1 để tìm ước lớn nhất của S không vượt quá căn S (hai cạnh gần nhau nhất cho chu vi nhỏ nhất).",
        "Ngay khi gặp d mà S chia hết cho d, in chu vi 2 * (d + S // d) và dừng vòng lặp.",
    ],
    "TU011": [
        "Đọc số phòng N, công suất mỗi máy C và danh sách công suất yêu cầu của các phòng.",
        "Duyệt từng phòng và cộng dồn số máy tối thiểu cần lắp bằng phép chia làm tròn lên (p + C - 1) // C.",
        "In ra tổng số máy điều hòa ít nhất cần mua.",
    ],
    "TU012": [
        "Đọc số cây bút N và danh sách giá của từng cây bút.",
        "Duyệt danh sách để đồng thời tính tổng giá ban đầu và tìm giá cây bút đắt nhất.",
        "Áp dụng phiếu giảm giá cho cây bút đắt nhất (giảm lon_nhat // 2) rồi in tổng ban đầu cùng số tiền ít nhất phải trả.",
    ],
    "TU013": [
        "Đọc N tiết mục văn nghệ, lưu mỗi tiết mục theo cặp (kết thúc, bắt đầu) rồi sắp xếp tăng dần theo thời điểm kết thúc.",
        "Duyệt danh sách đã sắp xếp theo chiến thuật tham lam: chọn tiết mục đầu tiên hoặc mọi tiết mục có thời điểm bắt đầu >= thời điểm kết thúc của tiết mục vừa chọn.",
        "Cập nhật số tiết mục đã chọn và mốc kết thúc mới sau mỗi lần chọn, cuối cùng in tổng số tiết mục nhiều nhất.",
    ],
    "TU014": [
        "Đọc số đoạn dây N, danh sách độ dài và khởi tạo tổng chi phí bằng 0.",
        "Lặp chừng nào danh sách còn nhiều hơn 1 đoạn: sắp xếp tăng dần để lấy hai đoạn ngắn nhất, cộng tổng độ dài của chúng vào chi phí.",
        "Thay hai đoạn ngắn nhất bằng một đoạn mới có độ dài bằng tổng vừa nối, lặp lại cho đến khi còn 1 đoạn rồi in tổng chi phí.",
    ],
    "TU015": [
        "Đọc số nguyên dương N và đặt hằng số modulo 1000000007; xử lý riêng N = 2 (kết quả 1) và N = 3 (kết quả 2).",
        "Với N >= 4, tách tối đa các số hạng bằng 3 dựa vào thương q = N // 3 và số dư r = N % 3: nếu r = 0 dùng 3^q, nếu r = 1 đổi một số 3 và số 1 thành 4 (3^(q-1) * 4), nếu r = 2 nhân thêm 2 (3^q * 2).",
        "Tính lũy thừa theo modulo bằng hàm pow rồi in ra kết quả cuối cùng.",
    ],
    "TU016": [
        "Đọc số bao gạo A, B, C ở ba kho (giữ nguyên kho C lớn nhất để giảm thiểu lượng lấy bớt).",
        "Xác định số bao tối đa còn lại ở kho hai là b_moi = min(B, C - 1), tiếp theo là kho một là a_moi = min(A, b_moi - 1).",
        "Tính tổng số bao cần lấy bớt bằng (A - a_moi) + (B - b_moi) rồi in kết quả.",
    ],
    "TT012": [
        "Đọc ba điểm số A, B, C của các môn Toán, Tiếng Việt và Tin học.",
        "Tính tổng điểm có hệ số bằng 2 * A + 2 * B + C.",
        "Nhân tổng hệ số với 10 rồi chia nguyên cho 5 và in ra giá trị nguyên thu được.",
    ],
    "TT013": [
        "Đọc ba điểm môn học A, B, C và số ngày nghỉ D.",
        "Kiểm tra đồng thời cả năm điều kiện: A >= 9, B >= 9, C >= 9, tổng A + B + C >= 28 và D <= 2.",
        "In YES nếu mọi điều kiện đều đúng, ngược lại in NO.",
    ],
    "TT014": [
        "Đọc số bộ đồng phục cần mua N và ba mức đơn giá P1, P2, P3.",
        "So sánh chi phí mua đúng N bộ với phương án mua nâng lên mốc 20 bộ (giá P2) hoặc 50 bộ (giá P3) tùy theo khoảng giá trị của N.",
        "Chọn giá trị chi phí nhỏ nhất trong các phương án hợp lệ rồi in kết quả.",
    ],
    "TT015": [
        "Đọc số ngày N, số sách ban đầu S và khởi tạo số sách hiện tại bằng S cùng mức cao nhất bằng -1.",
        "Lặp qua N ngày, mỗi ngày đọc lượng nhập và lượng mượn để cập nhật số sách cuối ngày và cập nhật kỷ lục cao nhất nếu vượt qua.",
        "In số sách tồn kho sau ngày thứ N ở dòng một và mức tồn kho cao nhất ở dòng hai.",
    ],
    "TT016": [
        "Đọc tổng số giờ T cùng bốn mức giá P1, P2, P3, M, tách T thành số ngày trọn vẹn (T // 24) và số giờ lẻ dư (T % 24).",
        "Tính phí một ngày trọn vẹn theo bậc giá (P1 + 4 * P2 + 19 * P3) và giới hạn không vượt quá mức trần M.",
        "Tính phí cho phần giờ lẻ theo đúng ba bậc giá, áp dụng mức trần M nếu vượt quá, rồi in tổng ngay * phi_ngay + phi_du.",
    ],
    "TT017": [
        "Đọc số trang cần in N cùng thời gian in một trang X, Y của hai máy in.",
        "Tìm kiếm nhị phân thời gian T trên đoạn từ 1 đến N * min(X, Y).",
        "Ở mỗi mốc giữa mid, kiểm tra tổng số trang in được mid // X + mid // Y >= N để thu hẹp khoảng tìm kiếm đến khi hai biên gặp nhau rồi in kết quả.",
    ],
    # ==================== batch_04a (25 bài) ====================
    "SH018": [
        "Đọc hai số nguyên dương A và B, sao chép sang hai biến phụ x và y.",
        "Dùng thuật toán Euclid chia lấy dư liên tiếp cho đến khi y bằng 0 để tìm ước chung lớn nhất x.",
        "Kiểm tra nếu x bằng 1 thì in YES (nguyên tố cùng nhau), ngược lại in NO.",
    ],
    "SH019": [
        "Đọc số nguyên dương N; nếu N là số lẻ thì không có ước chẵn nào nên in ngay 0.",
        "Nếu N chẵn, đặt m = N // 2 vì mỗi ước chẵn của N ứng với đúng một ước nguyên dương của m.",
        "Duyệt các số u từ 1 đến căn bậc hai của m để đếm toàn bộ ước của m (cộng 1 khi u * u == m, cộng 2 khi khác nhau) rồi in kết quả.",
    ],
    "SH020": [
        "Đọc N, khởi tạo ứng viên p = max(3, N) và nếu p chẵn thì tăng thêm 1 để bắt đầu từ số lẻ.",
        "Lặp tăng dần p mỗi bước 2 đơn vị: kiểm tra p có phải số nguyên tố bằng cách thử chia các ước lẻ đến căn bậc hai của p.",
        "Nếu p là số nguyên tố, kiểm tra tiếp q = p + 2 tương tự; ngay khi cả hai đều nguyên tố thì in p, q và dừng vòng lặp.",
    ],
    "SH021": [
        "Đọc số nguyên dương N và tạo mảng tong_uoc gồm N + 1 phần tử khởi tạo bằng 0.",
        "Duyệt từng ước d từ 1 đến N // 2 rồi cộng d vào tong_uoc của tất cả các bội của d bắt đầu từ 2 * d đến N.",
        "Đếm số vị trí k từ 1 đến N thỏa mãn tong_uoc[k] > k rồi in số lượng số phong phú tìm được.",
    ],
    "SH022": [
        "Đọc N, khởi tạo kết quả kq = N và phần còn lại con_lai = N để tính hàm phi Euler.",
        "Nếu con_lai chia hết cho 2 thì chia hết thừa số 2 và chia kq cho 2; tiếp tục duyệt các ước lẻ p đến căn bậc hai của con_lai, mỗi khi gặp ước nguyên tố p thì loại bỏ hết thừa số p và cập nhật kq = kq // p * (p - 1).",
        "Nếu sau vòng lặp con_lai vẫn lớn hơn 1 thì đó là thừa số nguyên tố cuối cùng nên cập nhật kq = kq // con_lai * (con_lai - 1), rồi in kết quả.",
    ],
    "SH023": [
        "Đọc N và khởi tạo số thừa số nguyên tố phân biệt cùng tổng số mũ đều bằng 0.",
        "Chia hết thừa số 2 trước, sau đó duyệt các ước lẻ d đến căn bậc hai của phần còn lại; mỗi khi chia hết thì tăng số thừa số phân biệt lên 1 và chia liên tiếp để đếm số mũ cộng vào tổng.",
        "Nếu phần còn lại sau vòng lặp vẫn lớn hơn 1 thì tăng thêm 1 cho cả hai biến, rồi in hai kết quả trên hai dòng.",
    ],
    "CS018": [
        "Đọc số nguyên dương N và sao chép sang biến tạm để tách chữ số.",
        "Lặp tách từng chữ số bằng phép chia lấy dư 10 và chia nguyên 10 để cộng dồn thành tổng chữ số.",
        "Kiểm tra nếu N chia hết cho tổng chữ số thì in YES, ngược lại in NO.",
    ],
    "CS019": [
        "Đọc số nguyên dương N và khởi tạo danh sách rỗng để lưu các chữ số nhị phân.",
        "Lặp chừng nào biến tạm còn lớn hơn 0: lấy số dư khi chia cho 2 thêm vào danh sách rồi chia nguyên cho 2.",
        "Đảo ngược danh sách các bit vừa thu được và ghép lại thành xâu nhị phân để in.",
    ],
    "CS020": [
        "Đọc xâu nhị phân S và khởi tạo giá trị thập phân bằng 0.",
        "Duyệt từng ký tự bit từ trái sang phải: nhân đôi giá trị hiện tại, rồi cộng thêm 1 nếu ký tự đang xét là '1'.",
        "In ra giá trị thập phân thu được sau khi duyệt hết xâu.",
    ],
    "CS021": [
        "Đọc số nguyên dương N và tạo mảng 10 phần tử để đếm tần suất xuất hiện của từng chữ số từ 0 đến 9.",
        "Tách lần lượt từng chữ số của N bằng phép chia lấy dư 10 và chia nguyên 10 để tăng tần suất tương ứng.",
        "Duyệt các chữ số từ 0 đến 9 dùng điều kiện lớn hơn hoặc bằng (>=) để khi bằng tần suất sẽ ưu tiên chữ số lớn hơn, rồi in chữ số và số lần xuất hiện.",
    ],
    "CS022": [
        "Đọc hai đầu mút A, B và khởi tạo biến đếm bằng 0.",
        "Duyệt từng số x trong đoạn từ A đến B, tách từng chữ số của x để kiểm tra mọi chữ số đều chẵn đồng thời cộng dồn tổng chữ số.",
        "Nếu số x không chứa chữ số lẻ nào và tổng chữ số chia hết cho 4 thì tăng biến đếm thêm 1, cuối cùng in kết quả.",
    ],
    "CS023": [
        "Đọc N và làm tròn xuống số chẵn lớn nhất không vượt quá N là m = N - (N % 2).",
        "Duyệt theo từng nhóm độ dài chữ số (1 chữ số từ 2..8, 2 chữ số từ 10..98, ...) chừng nào đầu nhóm không vượt quá m.",
        "Với mỗi nhóm, tính số lượng số chẵn trong đoạn [dau, min(cuoi, m)] là (den - dau) // 2 + 1, nhân với độ dài chữ số cộng vào tổng rồi in kết quả.",
    ],
    "DS019": [
        "Đọc số nguyên dương N.",
        "Áp dụng công thức rút gọn cho tổng 1*2 + 2*3 + ... + N*(N + 1) bằng N * (N + 1) * (N + 2) // 3.",
        "In ra giá trị tổng thu được.",
    ],
    "DS020": [
        "Đọc số hạng đầu A, công bội R, giới hạn M và khởi tạo số hạng hiện tại bằng A, biến đếm và tổng bằng 0.",
        "Lặp chừng nào số hạng hiện tại không vượt quá M: tăng biến đếm thêm 1, cộng số hạng vào tổng rồi nhân số hạng với R.",
        "In số lượng số hạng ở dòng một và tổng các số hạng ở dòng hai.",
    ],
    "DS021": [
        "Đọc bốn số A, B, N, M và khởi tạo hai số hạng gần nhất là truoc_nua = A và truoc = B.",
        "Lặp từ bước 3 đến N: tính số hạng mới bằng (truoc + 2 * truoc_nua) % M rồi dịch chuyển hai biến tiến lên.",
        "In ra giá trị F(N) lưu trong biến truoc sau vòng lặp.",
    ],
    "DS022": [
        "Đọc số nguyên dương X và khởi tạo chỉ số vòng bằng 1.",
        "Tăng dần chỉ số vòng cho đến khi mốc cuối vòng (2 * vong - 1)^2 lớn hơn hoặc bằng X.",
        "Nếu vòng bằng 1 thì vị trí là 1, ngược lại lấy X trừ đi mốc cuối vòng trước là (2 * vong - 3)^2, rồi in chỉ số vòng và vị trí.",
    ],
    "DS023": [
        "Đọc số nguyên dương N và đặt khoảng tìm kiếm nhị phân từ 1 đến 2 * N + 5.",
        "Ở mỗi mốc giữa mid, tính chính xác phần nguyên căn bậc hai can của mid (có điều chỉnh tăng giảm) để suy ra số lượng số không chính phương đến mid là mid - can.",
        "Nếu mid - can >= N thì thu hẹp biên phải về mid, ngược lại tăng biên trái lên mid + 1 cho đến khi hai biên gặp nhau rồi in kết quả.",
    ],
    "DS024": [
        "Đọc thứ tự N và tìm kiếm nhị phân chỉ số nhóm (đường chéo) nhỏ nhất sao cho tổng số phần tử tích lũy nhom * (nhom + 1) // 2 >= N.",
        "Tính số phân số của các nhóm trước đó bằng (nhom - 1) * nhom // 2 để suy ra tử số tu = N - da_qua.",
        "Tính mẫu số bằng nhom + 1 - tu rồi in ra tử số và mẫu số.",
    ],
    "CK017": [
        "Đọc số ngày N và quy đổi về vị trí từ 1 đến 5 trong chu kỳ 5 ngày bằng công thức (N - 1) % 5 + 1.",
        "Phân nhánh kiểm tra: nếu vị trí là 1 hoặc 2 thì in 5A, nếu là 3 hoặc 4 thì in 5B.",
        "Trường hợp còn lại (vị trí 5) thì in 5C.",
    ],
    "CK018": [
        "Đọc ô xuất phát S, độ dài bước nhảy D, số bước K và khởi tạo ô hiện tại bằng S, điểm thưởng bằng 0.",
        "Lặp K lần: cập nhật ô mới bằng (o_hien_tai + D) % 10 và tăng điểm thêm 1 nếu ô mới là số chẵn.",
        "In ra tổng số điểm thưởng thu được sau K bước.",
    ],
    "CK019": [
        "Đọc thời gian chạy một vòng T1, T2 của hai vận động viên.",
        "Dùng thuật toán Euclid tìm ước chung lớn nhất ucln của T1 và T2.",
        "Suy ra số vòng mỗi người đã chạy khi gặp lại nhau lần đầu là T2 // ucln và T1 // ucln rồi in kết quả.",
    ],
    "CK020": [
        "Đọc bóng đèn sáng ban đầu S và số giây T.",
        "Đếm số giây chẵn (T // 2) và số giây lẻ (T - số giây chẵn) để tính tổng số bước dịch chuyển là so_giay_le + so_giay_chan * 2.",
        "Tính số hiệu bóng đang sáng trên vòng 6 bóng bằng (S - 1 + tong_buoc) % 6 + 1 rồi in theo định dạng BONG X.",
    ],
    "CK021": [
        "Đọc cơ số A, số mũ B và khởi tạo kết quả bằng 1, cơ số rút gọn bằng A % 100.",
        "Áp dụng lũy thừa nhị phân chừng nào số mũ > 0: nếu số mũ lẻ thì nhân kết quả với cơ số rồi lấy dư 100, sau đó bình phương cơ số lấy dư 100 và chia đôi số mũ.",
        "In ra phần dư khi chia A^B cho 100.",
    ],
    "CK022": [
        "Đọc N, K và tính trước chữ số tận cùng của từng lũy thừa cs^K (với cs từ 1 đến 9) bằng lũy thừa nhị phân theo modulo 10.",
        "Cộng các giá trị trong bảng để có chữ số tận cùng của một chu kỳ trọn vẹn 10 số liên tiếp.",
        "Nhân số chu kỳ (N // 10) với tổng chu kỳ theo modulo 10, cộng thêm phần dư N % 10 số cuối từ bảng rồi in chữ số tận cùng.",
    ],
    "CK023": [
        "Đọc chu kỳ P, thời gian bơm A, tốc độ R và lượng nước cần bơm V, rồi tính lượng nước bơm được mỗi chu kỳ là A * R.",
        "Tính số chu kỳ trọn vẹn đã chạy bằng (V - 1) // luong_ck để xử lý chính xác cả khi V chia hết cho lượng một chu kỳ.",
        "Tính lượng nước còn thiếu, số phút cần bơm thêm bằng phép chia làm tròn lên (con_lai + R - 1) // R, rồi in số chu kỳ trọn vẹn và tổng số phút.",
    ],
    # ==================== batch_04b (25 bài) ====================
    "XK018": [
        "Đọc mật khẩu S và khởi tạo ba biến cờ đánh dấu sự xuất hiện của chữ hoa, chữ thường và chữ số đều bằng False.",
        "Duyệt từng ký tự trong S để bật các cờ tương ứng bằng isupper(), islower() và isdigit().",
        "Kiểm tra đồng thời độ dài S >= 8 và cả ba cờ đều True để in YES, ngược lại in NO.",
    ],
    "XK019": [
        "Đọc xâu ký tự S và tạo danh sách rỗng để lưu các ký tự sau chuyển đổi.",
        "Duyệt từng ký tự lấy mã ASCII: nếu thuộc chữ hoa (65..90) thì cộng 32 thành chữ thường, nếu thuộc chữ thường (97..122) thì trừ 32 thành chữ hoa, ký tự khác giữ nguyên.",
        "Ghép danh sách thành xâu kết quả rồi in ra màn hình.",
    ],
    "XK020": [
        "Đọc xâu chữ thường S và tính hằng số tổng mã ASCII của 'a' và 'z'.",
        "Duyệt ngược chỉ số từ cuối xâu về đầu xâu để đồng thời đảo ngược thứ tự ký tự.",
        "Với mỗi ký tự, đổi sang ký tự đối xứng Atbash bằng chr(tong_ma - ord(s[i])), thêm vào danh sách rồi ghép và in xâu kết quả.",
    ],
    "XK021": [
        "Đọc xâu S, độ dài K, chuẩn bị tập 5 nguyên âm và khởi tạo biến đếm đoạn nguyên âm liên tiếp cùng biến kết quả bằng 0.",
        "Duyệt từng ký tự trong S: nếu là nguyên âm thì tăng độ dài liên tiếp thêm 1 và cộng 1 vào kết quả mỗi khi độ dài liên tiếp >= K; nếu gặp phụ âm thì đặt lại độ dài liên tiếp về 0.",
        "In ra tổng số xâu con toàn nguyên âm độ dài K đếm được.",
    ],
    "XK022": [
        "Đọc xâu ngoặc S và khởi tạo danh sách làm ngăn xếp rỗng cùng biến cờ hợp lệ bằng True.",
        "Duyệt từng ký tự: gặp ngoặc mở '(' hoặc '[' thì đẩy vào ngăn xếp; gặp ngoặc đóng thì kiểm tra ngăn xếp không rỗng và phần tử đỉnh khớp đúng loại ngoặc, nếu sai thì đặt cờ False và dừng.",
        "Kiểm tra sau vòng lặp nếu cờ vẫn True và ngăn xếp rỗng thì in YES, ngược lại in NO.",
    ],
    "XK023": [
        "Đọc xâu S, tạo từ điển lưu vị trí xuất hiện gần nhất của mỗi ký tự và khởi tạo đầu trái cửa sổ cùng độ dài lớn nhất bằng 0.",
        "Duyệt đầu phải từ đầu đến cuối xâu: nếu ký tự đang xét đã xuất hiện bên trong cửa sổ hiện tại thì dời đầu trái sang ngay sau vị trí cũ của nó.",
        "Cập nhật vị trí gần nhất của ký tự, tính độ dài cửa sổ hiện tại để cập nhật kỷ lục lớn nhất rồi in kết quả.",
    ],
    "TG018": [
        "Đọc giờ H và phút M theo định dạng 24 giờ.",
        "Xác định buổi là SA nếu H < 12 và CH nếu H >= 12, đồng thời quy đổi giờ sang dạng 12 giờ bằng H % 12 (nếu bằng 0 thì đổi thành 12).",
        "In thời điểm theo định dạng đủ hai chữ số HH:MM kèm ký hiệu buổi.",
    ],
    "TG019": [
        "Đọc thời lượng gốc gồm H giờ, M phút, S giây và hệ số tốc độ X.",
        "Đổi toàn bộ thời lượng video sang tổng số giây bằng (H * 60 + M) * 60 + S.",
        "Chia nguyên tổng số giây cho hệ số tốc độ X rồi in kết quả.",
    ],
    "TG020": [
        "Đọc hai mốc tháng năm (m1, y1), (m2, y2) và tạo tập hợp 7 tháng có 31 ngày.",
        "Duyệt lần lượt từng tháng từ (m1, y1) đến (m2, y2); nếu tháng hiện tại thuộc tập 31 ngày thì tăng biến đếm thêm 1.",
        "Sau mỗi bước tăng tháng lên 1 (khi chạm 13 thì quay về tháng 1 và tăng năm thêm 1), cuối cùng in biến đếm.",
    ],
    "TG021": [
        "Đọc số thí sinh N và danh sách thời gian làm bài tính bằng giây.",
        "Tính tổng thời gian của cả N thí sinh rồi chia nguyên cho N để lấy thời gian trung bình theo giây.",
        "Đổi thời gian trung bình ra số phút nguyên (tb // 60) và số giây dư (tb % 60) rồi in ra.",
    ],
    "TG022": [
        "Đọc năm Y và thứ S của ngày 1 tháng 1, xác định số ngày tháng 2 theo quy tắc năm nhuận rồi lập mảng số ngày của 12 tháng.",
        "Quy đổi thứ ngày mùng 1 tháng 1 về hệ 0..6 (trong đó 4 ứng với Thứ Sáu) và khởi tạo biến đếm bằng 0.",
        "Duyệt qua 12 tháng: kiểm tra nếu (thu_m1 + 12) % 7 == 4 thì ngày 13 rơi vào Thứ Sáu nên tăng đếm, sau đó cập nhật thứ ngày mùng 1 tháng kế tiếp bằng (thu_m1 + ngay) % 7 và in kết quả.",
    ],
    "TG023": [
        "Đọc số giây đồng hồ chạy nhanh mỗi giờ A và số ngày K.",
        "Tính trực tiếp tổng số giây chạy nhanh bằng A * 24 * K.",
        "Đổi tổng số giây ra giờ nguyên (chia 3600), phút dư và giây dư rồi in giờ ở dòng một, phút và giây ở dòng hai.",
    ],
    "DL017": [
        "Đọc số phần tử N, dãy số a và khởi tạo biến đếm đỉnh núi bằng 0.",
        "Duyệt các chỉ số i từ 1 đến N - 2 (bỏ hai đầu mút) và kiểm tra điều kiện a[i] > a[i - 1] và a[i] > a[i + 1].",
        "Mỗi khi thỏa mãn thì tăng biến đếm thêm 1, sau đó in tổng số đỉnh núi.",
    ],
    "DL018": [
        "Đọc độ dài N, M và hai dãy không giảm a, b cùng hai con trỏ i = 0, j = 0 và danh sách kết quả rỗng.",
        "Lặp chừng nào cả hai dãy đều còn phần tử: so sánh a[i] và b[j], đưa phần tử nhỏ hơn hoặc bằng vào danh sách kết quả và tăng con trỏ tương ứng.",
        "Đưa toàn bộ các phần tử còn dư của dãy a hoặc dãy b vào cuối danh sách kết quả rồi in dãy đã trộn.",
    ],
    "DL019": [
        "Đọc N, dãy số a và khởi tạo giá trị nhỏ nhất đã gặp bằng a[0], hiệu tăng lớn nhất bằng 0.",
        "Duyệt từ phần tử thứ hai đến cuối dãy: nếu gặp phần tử nhỏ hơn mức nhỏ nhất hiện tại thì cập nhật mức nhỏ nhất.",
        "Ngược lại, tính hiệu giữa phần tử hiện tại với mức nhỏ nhất bên trái để cập nhật hiệu lớn nhất rồi in kết quả.",
    ],
    "DL020": [
        "Đọc N, dãy số a và sắp xếp tạo bản sao tăng dần b.",
        "Khởi tạo số giá trị phân biệt bằng 1 rồi duyệt từ vị trí 1 đến N - 1, tăng đếm mỗi khi b[i] khác b[i - 1].",
        "Tính trung vị bằng b[N // 2] nếu N lẻ hoặc (b[N // 2 - 1] + b[N // 2]) // 2 nếu N chẵn, rồi in hai kết quả trên hai dòng.",
    ],
    "DL021": [
        "Đọc N và dãy số a; nếu N < 3 thì không thể tạo thành dãy núi nên in ngay NO.",
        "Bắt đầu từ vị trí 0, leo lên chừng nào phần tử sau lớn hơn hẳn phần tử trước để tìm vị trí đỉnh i; nếu đỉnh nằm ở đầu hoặc cuối dãy thì in NO.",
        "Từ vị trí đỉnh tiếp tục đi xuống chừng nào phần tử sau nhỏ hơn hẳn phần tử trước; nếu đi tới đúng phần tử cuối cùng (N - 1) thì in YES, ngược lại in NO.",
    ],
    "DL022": [
        "Đọc N, tổng mục tiêu S, dãy số nguyên dương a và khởi tạo tập tổng tiền tố đã gặp gồm {0}, tổng hiện tại và biến đếm bằng 0.",
        "Duyệt từng phần tử của dãy, cộng dồn vào tổng tiền tố hiện tại; nếu (tong - S) đã có trong tập đã gặp thì tăng biến đếm thêm 1.",
        "Thêm tổng hiện tại vào tập đã gặp sau mỗi bước (mọi phần tử đều dương nên tổng tiền tố phân biệt), cuối cùng in biến đếm.",
    ],
    "DL023": [
        "Đọc N, dãy số a và khởi tạo mảng quy hoạch động dp gồm N phần tử bằng 1 (dp[i] là độ dài dãy con tăng chặt kết thúc tại i).",
        "Với mỗi vị trí i từ 0 đến N - 1, duyệt mọi chỉ số j đứng trước i: nếu a[j] < a[i] thì cập nhật độ dài tốt nhất tại i bằng max(tot, dp[j] + 1).",
        "Lưu giá trị tốt nhất vào dp[i], cập nhật kỷ lục lớn nhất toàn dãy rồi in ra kết quả.",
    ],
    "DT017": [
        "Đọc chu vi P và khởi tạo biến đếm tam giác cân bằng 0.",
        "Duyệt độ dài cạnh bên a từ 1 đến P // 2 và suy ra độ dài cạnh đáy b = P - 2 * a.",
        "Kiểm tra điều kiện tam giác hợp lệ b >= 1 và 2 * a > b để tăng biến đếm thêm 1, sau đó in kết quả.",
    ],
    "DT018": [
        "Đọc hai số có ba chữ số A, B và khởi tạo biến đếm bằng 0.",
        "Duyệt từng số trong đoạn từ A đến B, tách chữ số hàng trăm (so // 100), hàng chục ((so // 10) % 10) và hàng đơn vị (so % 10).",
        "Nếu chữ số hàng trăm đúng bằng tổng hàng chục và hàng đơn vị thì tăng biến đếm thêm 1, cuối cùng in kết quả.",
    ],
    "DT019": [
        "Đọc kích thước lưới M hàng, N cột và tạo bảng quy hoạch động kích thước M x N khởi tạo bằng 1 (hàng đầu và cột đầu có đúng 1 đường đi).",
        "Duyệt từng ô (i, j) từ hàng 1, cột 1 trở đi và tính số đường đi bằng tổng ô phía trên và ô bên trái: bang[i - 1][j] + bang[i][j - 1].",
        "In ra giá trị tại ô góc dưới phải bang[M - 1][N - 1].",
    ],
    "DT020": [
        "Đọc số bậc cầu thang N và tạo mảng quy hoạch động dp gồm N + 1 phần tử với các giá trị cơ sở dp[0] = 1, dp[1] = 1, dp[2] = 2.",
        "Duyệt i từ 3 đến N, mỗi bậc tính tổng số cách bước từ ba bậc liền trước: dp[i] = dp[i - 1] + dp[i - 2] + dp[i - 3].",
        "In ra tổng số cách bước lên bậc N là dp[N].",
    ],
    "DT021": [
        "Đọc số nguyên dương N và khởi tạo biến đếm bằng 0, giá trị a bằng 1.",
        "Lặp chừng nào a * a <= N: với mỗi a cố định, các giá trị b hợp lệ chạy từ a đến N // a nên cộng N // a - a + 1 vào biến đếm rồi tăng a thêm 1.",
        "In ra tổng số cặp (a, b) thỏa mãn sau khi kết thúc vòng lặp.",
    ],
    "DT022": [
        "Đọc số nguyên dương N và khởi tạo biến đếm bằng 0, mốc bắt đầu nhóm chữ số lẻ bằng 1.",
        "Lặp chừng nào mốc bắt đầu không vượt quá N: xác định mốc kết thúc nhóm là min(N, bat_dau * 10 - 1) rồi cộng số phần tử (ket_thuc - bat_dau + 1) vào biến đếm.",
        "Nhân mốc bắt đầu với 100 để nhảy sang nhóm có số chữ số lẻ kế tiếp (1, 3, 5, ...) và cuối cùng in kết quả.",
    ],
    # ==================== batch_04c (25 bài) ====================
    "MP018": [
        "Đọc số ô M, số lượt N, danh sách kết quả xúc xắc và khởi tạo vị trí quân cờ bằng 1, số lượt đứng yên bằng 0.",
        "Duyệt từng lượt gieo d: nếu vi_tri + d <= M thì tiến quân cờ thêm d ô, ngược lại giữ nguyên vị trí và tăng số lượt đứng yên thêm 1.",
        "In ra vị trí cuối cùng và số lượt bị đứng yên trên cùng một dòng.",
    ],
    "MP019": [
        "Đọc số cá ban đầu A, số cá tặng mỗi tuần B và số tuần K, gán số cá hiện tại bằng A.",
        "Lặp K lần tương ứng với K tuần, mỗi tuần cập nhật số cá bằng so_ca + so_ca // 2 - B.",
        "In ra số lượng cá còn lại trong bể sau K tuần.",
    ],
    "MP020": [
        "Đọc N, K, tạo mảng trạng thái N bóng đèn khởi tạo bằng 0 (tắt) và giới hạn số lượt cần xét bằng min(K, N).",
        "Duyệt từng lượt i từ 1 đến giới hạn, với mỗi bội j của i trong phạm vi 1..N thì đảo trạng thái đèn bằng 1 - den[j].",
        "Duyệt toàn bộ dãy đèn để đếm số bóng đang sáng và ghi nhận chỉ số lớn nhất của bóng đang sáng, rồi in hai kết quả trên hai dòng.",
    ],
    "MP021": [
        "Đọc bảng caro 3x3 thành danh sách 3 xâu và khởi tạo biến người thắng là xâu rỗng.",
        "Kiểm tra lần lượt 3 hàng ngang, 3 cột dọc và 2 đường chéo chính xem có đường nào chứa 3 ký tự giống nhau và khác dấu chấm hay không để ghi nhận người thắng.",
        "In X THANG nếu người thắng là X, O THANG nếu là O, ngược lại in CHUA AI THANG.",
    ],
    "MP022": [
        "Đọc số táo ban đầu N và khởi tạo số ngày bằng 0, số táo còn lại bằng N.",
        "Lặp chừng nào số táo còn lại lớn hơn 0: tính số táo bán trong ngày là (con_lai + 1) // 2, trừ khỏi số táo còn lại và tăng số ngày thêm 1.",
        "In ra tổng số ngày để bán hết táo.",
    ],
    "MP023": [
        "Đọc tọa độ ban đầu X1, X2 cùng bước tiến D1, D2 của hai robot.",
        "Tính khoảng cách ban đầu X2 - X1 và tổng quãng đường rút ngắn mỗi lượt D1 + D2, từ đó tính số lượt đầu tiên hai robot gặp hoặc vượt nhau bằng phép chia làm tròn lên.",
        "Tính tọa độ hai robot sau đúng số lượt đó, lấy hiệu tọa độ robot A trừ robot B làm khoảng cách rồi in số lượt và khoảng cách.",
    ],
    "LH017": [
        "Đọc kích thước (A, B) của khung ảnh và (C, D) của đáy hộp.",
        "Xác định cạnh ngắn và cạnh dài cho từng hình chữ nhật để tính đến khả năng xoay khung ảnh 90 độ.",
        "Kiểm tra nếu cạnh ngắn khung ảnh <= cạnh ngắn hộp và cạnh dài khung ảnh <= cạnh dài hộp thì in YES, ngược lại in NO.",
    ],
    "LH018": [
        "Đọc ba kích thước chiều dài A, chiều rộng B và chiều cao C của hình hộp chữ nhật.",
        "Tính diện tích toàn phần bằng 2 * (A * B + B * C + C * A) và thể tích bằng A * B * C.",
        "In ra diện tích toàn phần và thể tích trên cùng một dòng.",
    ],
    "LH019": [
        "Đọc kích thước lưới M, N, ma trận các ô đất/cây và khởi tạo tổng chu vi bằng 0.",
        "Duyệt từng ô (r, c): nếu là ô cây xanh (giá trị 1) thì cộng 4 cạnh vào chu vi.",
        "Nếu ô phía trên hoặc ô bên trái của nó cũng là cây xanh thì trừ đi 2 cho mỗi cạnh chung bị khử, cuối cùng in tổng chu vi.",
    ],
    "LH020": [
        "Đọc số ngôi nhà N, tọa độ trường học (xs, ys) và khởi tạo hai biến khoảng cách gần nhất, xa nhất bằng -1.",
        "Lặp qua từng ngôi nhà, tính khoảng cách Manhattan |x - xs| + |y - ys| rồi cập nhật giá trị nhỏ nhất và lớn nhất.",
        "In ra khoảng cách của ngôi nhà gần trường nhất và xa trường nhất.",
    ],
    "LH021": [
        "Đọc hai cạnh A, B của mảnh giấy và khởi tạo tổng số hình vuông cắt được bằng 0.",
        "Lặp theo kiểu thuật toán Euclid chừng nào B > 0: cộng số hình vuông cắt nhanh trong một bước là A // B vào tổng, rồi cập nhật cặp cạnh mới là (B, A % B).",
        "In ra tổng số hình vuông thu được khi không còn phần giấy dư.",
    ],
    "LH022": [
        "Đọc độ dài cạnh N của khối lập phương lớn và tính kích thước phần lõi bên trong là loi = N - 2.",
        "Tính số khối đơn vị sơn đúng 1 mặt trên 6 mặt ngoài là 6 * loi * loi và số khối nằm trong lõi không sơn mặt nào là loi^3.",
        "In số khối sơn 1 mặt ở dòng một và số khối không sơn mặt nào ở dòng hai.",
    ],
    "LH023": [
        "Đọc số hàng M và số cột N của bảng ô vuông.",
        "Dùng thuật toán Euclid tìm ước chung lớn nhất x của M và N.",
        "Áp dụng công thức số ô vuông bị đường chéo đi qua là M + N - x rồi in kết quả.",
    ],
    "TU017": [
        "Đọc N, số lượng chọn tối đa K, ngưỡng M và danh sách giá trị các vật phẩm.",
        "Lọc ra danh sách các vật phẩm có giá trị >= M rồi sắp xếp giảm dần theo giá trị.",
        "Cộng tối đa K phần tử đầu tiên của danh sách đã sắp xếp để đạt tổng giá trị lớn nhất rồi in kết quả.",
    ],
    "TU018": [
        "Đọc số lượng N, danh sách dung tích các hộp sữa và sức chứa các chiếc cốc.",
        "Sắp xếp cả hai danh sách theo thứ tự tăng dần để ghép từng hộp với chiếc cốc tương ứng vị trí.",
        "Kiểm tra từng cặp vị trí i: nếu có hộp nào lớn hơn sức chứa cốc tương ứng thì đặt cờ False và dừng; cuối cùng in YES hoặc NO.",
    ],
    "TU019": [
        "Đọc chiều dài đường L, tầm chạy tối đa D, số trạm N, danh sách vị trí các trạm và thêm đích L vào cuối danh sách.",
        "Bắt đầu từ vị trí 0, lặp chừng nào chưa thể đi thẳng tới đích (vi_tri + D < L): chọn trạm sạc xa nhất có thể vươn tới trong tầm pin hiện tại.",
        "Cập nhật vị trí xe đến trạm vừa chọn và tăng số lần sạc thêm 1 sau mỗi bước, cuối cùng in tổng số lần sạc ít nhất.",
    ],
    "TU020": [
        "Đọc số cặp N cùng hai danh sách chiều cao của các bạn nam và các bạn nữ.",
        "Sắp xếp cả hai danh sách theo thứ tự tăng dần để ghép đôi các bạn có thứ hạng chiều cao tương ứng nhằm tối thiểu tổng độ lệch.",
        "Cộng dồn hiệu tuyệt đối |nam[i] - nu[i]| qua tất cả N cặp rồi in tổng độ chênh lệch nhỏ nhất.",
    ],
    "TU021": [
        "Đọc số thanh gỗ N, số đoạn cần cắt K và danh sách độ dài các thanh gỗ.",
        "Tìm kiếm nhị phân độ dài D trên đoạn từ 1 đến độ dài thanh gỗ lớn nhất, khởi tạo đáp án bằng 0.",
        "Ở mỗi mốc giữa giua, tính tổng số đoạn cắt được từ mọi thanh là tổng (x // giua); nếu đủ K đoạn thì ghi nhận đáp án và thử tăng biên trái, ngược lại giảm biên phải rồi in đáp án.",
    ],
    "TU022": [
        "Đọc tổng số kẹo N và tính số dư của N khi chia cho 5.",
        "Xác định số hộp 3 viên tối thiểu hop3 (từ 0 đến 4 hộp) tùy theo số dư chia 5 sao cho phần kẹo còn lại chia hết cho 5 nhằm tối đa hóa số hộp 5 viên.",
        "Tính số hộp 5 viên bằng (N - 3 * hop3) // 5 rồi in tổng số hộp ít nhất là hop3 + hop5.",
    ],
    "TT018": [
        "Đọc tổng hóa đơn T và số bạn N.",
        "Tính phần đóng của mỗi bạn bình thường bằng phép chia nguyên T // N và phần lớp trưởng đóng bằng moi_ban + (T % N).",
        "In ra số tiền mỗi bạn đóng và số tiền lớp trưởng đóng trên cùng một dòng.",
    ],
    "TT019": [
        "Đọc quãng đường D (đơn vị trăm mét) cùng ba mức giá P1, P2, P3 và khởi tạo tiền cước bằng giá trọn gói bậc đầu P1.",
        "Tính số trăm mét thuộc bậc hai từ 11 đến 100 là min(D, 100) - 10; nếu dương thì nhân với P2 cộng vào tổng tiền.",
        "Tính số trăm mét thuộc bậc ba từ 101 trở đi là D - 100; nếu dương thì nhân với P3 cộng vào tổng tiền rồi in kết quả.",
    ],
    "TT020": [
        "Đọc thông số thuê bao cố định, dung lượng miễn phí và đơn giá vượt mức của hai gói A, B cùng mức dùng U.",
        "Tính lượng dữ liệu vượt gói của từng phương án (đặt bằng 0 nếu không vượt) để suy ra tổng cước mỗi gói.",
        "So sánh tổng cước của hai gói để in GOI A, GOI B hoặc BANG NHAU.",
    ],
    "TT021": [
        "Đọc số cuốn sách N, danh sách giá rồi sắp xếp giá giảm dần để gom mỗi nhóm 3 cuốn giá gần nhau và miễn phí cuốn rẻ nhất lớn có thể.",
        "Duyệt danh sách đã sắp xếp theo chỉ số i: bỏ qua các cuốn ở vị trí chia 3 dư 2 (cuốn thứ ba trong mỗi bộ ba được miễn phí) và cộng tiền các cuốn còn lại.",
        "In ra tổng số tiền ít nhất phải thanh toán.",
    ],
    "TT022": [
        "Đọc ngân sách B, giá một sản phẩm P và số tem cần đổi M, tính số sản phẩm mua ban đầu là mua = B // P.",
        "Nếu không mua được sản phẩm nào thì in 0.",
        "Ngược lại, áp dụng công thức đổi tem nhiều vòng (mỗi lần đổi thực tế tiêu hao M - 1 tem nên đổi thêm được (mua - 1) // (M - 1) sản phẩm) rồi in tổng mua + doi_them.",
    ],
    "TT023": [
        "Đọc mục tiêu M cùng mức tiết kiệm ngày thường D và cuối tuần E, tính tổng tiền tiết kiệm mỗi tuần là 5 * D + 2 * E.",
        "Chia M cho tiền một tuần để lấy số tuần trọn vẹn nhân 7 thành số ngày ban đầu và số tiền còn thiếu M % tien_tuan.",
        "Nếu vẫn còn thiếu tiền, duyệt thêm từng ngày trong tuần (5 ngày đầu trừ D, 2 ngày cuối trừ E) cho đến khi hết thiếu rồi in số tuần trọn vẹn (tong_ngay // 7) và tổng số ngày trên hai dòng.",
    ],
}

COMMENTED_SOLUTIONS = {
    # ==================== batch_03c (25 bài) ====================
    "MP011": (
        "# Đọc số lượt chơi và khởi tạo tổng điểm cho hai đội\n"
        "n = int(input())\n"
        "xanh = 0\n"
        "do = 0\n"
        "# Duyệt từng lượt, so sánh điểm thẻ để cộng điểm tương ứng\n"
        "for i in range(n):\n"
        "    a, b = map(int, input().split())\n"
        "    if a > b:\n"
        "        xanh = xanh + 3\n"
        "    elif a < b:\n"
        "        do = do + 3\n"
        "    else:\n"
        "        xanh = xanh + 1\n"
        "        do = do + 1\n"
        "# In tổng điểm của đội Xanh và đội Đỏ\n"
        "print(xanh, do)"
    ),
    "MP012": (
        "# Đọc số ván và khởi tạo bộ đếm số ván thắng của An và Bình\n"
        "n = int(input())\n"
        "thang_an = 0\n"
        "thang_binh = 0\n"
        "# Kiểm tra từng ván theo luật kéo - búa - giấy\n"
        "for i in range(n):\n"
        "    x, y = input().split()\n"
        "    if x == y:\n"
        "        continue\n"
        "    elif (x == 'K' and y == 'G') or (x == 'B' and y == 'K') or (x == 'G' and y == 'B'):\n"
        "        thang_an = thang_an + 1\n"
        "    else:\n"
        "        thang_binh = thang_binh + 1\n"
        "# So sánh tổng số ván thắng để in kết quả chung cuộc\n"
        "if thang_an > thang_binh:\n"
        "    print('AN')\n"
        "elif thang_binh > thang_an:\n"
        "    print('BINH')\n"
        "else:\n"
        "    print('HOA')"
    ),
    "MP013": (
        "# Đọc số học sinh và mệnh giá tiền mỗi bạn đưa\n"
        "n = int(input())\n"
        "tien = list(map(int, input().split()))\n"
        "# Theo dõi số tờ 5 nghìn hiện có và số bạn được phục vụ liên tiếp\n"
        "to5 = 0\n"
        "dem = 0\n"
        "for x in tien:\n"
        "    if x == 5:\n"
        "        to5 = to5 + 1\n"
        "        dem = dem + 1\n"
        "    else:\n"
        "        # Thu tờ 10 nghìn thì cần trả lại 1 tờ 5 nghìn; hết thì dừng ngay\n"
        "        if to5 > 0:\n"
        "            to5 = to5 - 1\n"
        "            dem = dem + 1\n"
        "        else:\n"
        "            break\n"
        "print(dem)"
    ),
    "MP014": (
        "# Đọc số yêu cầu và danh sách các tầng cần dừng\n"
        "n = int(input())\n"
        "yeu_cau = list(map(int, input().split()))\n"
        "# Thang máy bắt đầu tại tầng 1\n"
        "tang_hien_tai = 1\n"
        "tong_tang = 0\n"
        "tong_giay = 0\n"
        "# Tính quãng đường và thời gian cho từng chặng (lên 2s/tầng, xuống 1s/tầng, mở cửa 5s)\n"
        "for f in yeu_cau:\n"
        "    if f > tang_hien_tai:\n"
        "        buoc = f - tang_hien_tai\n"
        "        tong_tang = tong_tang + buoc\n"
        "        tong_giay = tong_giay + buoc * 2 + 5\n"
        "    else:\n"
        "        buoc = tang_hien_tai - f\n"
        "        tong_tang = tong_tang + buoc\n"
        "        tong_giay = tong_giay + buoc + 5\n"
        "    tang_hien_tai = f\n"
        "print(tong_tang, tong_giay)"
    ),
    "MP015": (
        "# Đọc độ dày ban đầu T và độ dày mục tiêu H\n"
        "t, h = map(int, input().split())\n"
        "lan = 0\n"
        "day = t\n"
        "# Gấp đôi liên tiếp cho đến khi độ dày đạt hoặc vượt H\n"
        "while day < h:\n"
        "    day = day * 2\n"
        "    lan = lan + 1\n"
        "print(lan)"
    ),
    "MP016": (
        "# Đọc số viên kẹo ban đầu ở hai hộp\n"
        "a, b = map(int, input().split())\n"
        "buoc = 0\n"
        "# Gộp nhiều phép trừ liên tiếp bằng phép chia nguyên và chia lấy dư cho tới khi bằng nhau\n"
        "while a != b:\n"
        "    if a > b:\n"
        "        if a % b == 0:\n"
        "            buoc = buoc + a // b - 1\n"
        "            a = b\n"
        "        else:\n"
        "            buoc = buoc + a // b\n"
        "            a = a % b\n"
        "    else:\n"
        "        if b % a == 0:\n"
        "            buoc = buoc + b // a - 1\n"
        "            b = a\n"
        "        else:\n"
        "            buoc = buoc + b // a\n"
        "            b = b % a\n"
        "print(buoc)"
    ),
    "MP017": (
        "# Đọc số sỏi N và số sỏi tối đa bốc mỗi lượt K\n"
        "n, k = map(int, input().split())\n"
        "# Xét phần dư khi chia N cho chu kỳ (K + 1) để xác định người thắng\n"
        "chu_ky = k + 1\n"
        "du = n % chu_ky\n"
        "if du != 0:\n"
        "    print('AN')\n"
        "else:\n"
        "    print('BINH')"
    ),
    "LH011": (
        "# Đọc ba độ dài đoạn thẳng và sắp xếp tăng dần\n"
        "a, b, c = map(int, input().split())\n"
        "canh = sorted([a, b, c])\n"
        "x = canh[0]\n"
        "y = canh[1]\n"
        "z = canh[2]\n"
        "# Kiểm tra điều kiện tạo thành tam giác rồi phân loại theo thứ tự ưu tiên\n"
        "if x + y <= z:\n"
        "    print('KHONG')\n"
        "elif x == y and y == z:\n"
        "    print('DEU')\n"
        "elif x * x + y * y == z * z:\n"
        "    print('VUONG')\n"
        "elif x == y or y == z:\n"
        "    print('CAN')\n"
        "else:\n"
        "    print('THUONG')"
    ),
    "LH012": (
        "# Đọc chiều dài, chiều rộng phòng và cạnh tấm thảm vuông\n"
        "a, b, c = map(int, input().split())\n"
        "# Tính số tấm cần dùng theo mỗi chiều bằng phép chia làm tròn lên\n"
        "so_doc = (a + c - 1) // c\n"
        "so_ngang = (b + c - 1) // c\n"
        "# Nhân hai chiều để ra tổng số tấm thảm tối thiểu\n"
        "tong_tam = so_doc * so_ngang\n"
        "print(tong_tam)"
    ),
    "LH013": (
        "# Đọc số điểm và tọa độ điểm đầu tiên để khởi tạo biên min/max\n"
        "n = int(input())\n"
        "x0, y0 = map(int, input().split())\n"
        "min_x = x0\n"
        "max_x = x0\n"
        "min_y = y0\n"
        "max_y = y0\n"
        "# Duyệt các điểm còn lại để mở rộng khung bao nhỏ nhất\n"
        "for i in range(n - 1):\n"
        "    x, y = map(int, input().split())\n"
        "    if x < min_x:\n"
        "        min_x = x\n"
        "    if x > max_x:\n"
        "        max_x = x\n"
        "    if y < min_y:\n"
        "        min_y = y\n"
        "    if y > max_y:\n"
        "        max_y = y\n"
        "# Tính và in diện tích hình chữ nhật bao quanh tất cả các điểm\n"
        "dien_tich = (max_x - min_x) * (max_y - min_y)\n"
        "print(dien_tich)"
    ),
    "LH014": (
        "# Đọc kích thước bảng (M, N) và tọa độ ô (R, C)\n"
        "m, n = map(int, input().split())\n"
        "r, c = map(int, input().split())\n"
        "# Xác định số nhỏ nhất và lớn nhất nằm trên hàng R\n"
        "dau = (r - 1) * n + 1\n"
        "cuoi = r * n\n"
        "# Hàng lẻ điền từ trái sang phải, hàng chẵn điền từ phải sang trái\n"
        "if r % 2 == 1:\n"
        "    gia_tri = dau + c - 1\n"
        "else:\n"
        "    gia_tri = cuoi - c + 1\n"
        "# Tính tổng tất cả các số trên hàng R theo công thức cấp số cộng\n"
        "tong_hang = (dau + cuoi) * n // 2\n"
        "print(gia_tri, tong_hang)"
    ),
    "LH015": (
        "# Đọc kích thước lưới N và hằng số modulo 10^9 + 7\n"
        "n = int(input())\n"
        "mod = 1000000007\n"
        "# Đếm số đoạn chọn theo một chiều rồi bình phương để ra số hình chữ nhật\n"
        "so_doan = (n * (n + 1) // 2) % mod\n"
        "ket_qua = (so_doan * so_doan) % mod\n"
        "print(ket_qua)"
    ),
    "LH016": (
        "# Đọc diện tích S và tính chính xác phần nguyên căn bậc hai của S\n"
        "s = int(input())\n"
        "r = int(s ** 0.5)\n"
        "while (r + 1) * (r + 1) <= s:\n"
        "    r = r + 1\n"
        "while r * r > s:\n"
        "    r = r - 1\n"
        "# Tìm ước lớn nhất không vượt quá căn S để hai cạnh gần nhau nhất (chu vi nhỏ nhất)\n"
        "d = r\n"
        "while d >= 1:\n"
        "    if s % d == 0:\n"
        "        print(2 * (d + s // d))\n"
        "        break\n"
        "    d = d - 1"
    ),
    "TU011": (
        "# Đọc số phòng học, công suất mỗi máy và nhu cầu từng phòng\n"
        "n, c = map(int, input().split())\n"
        "cong_suat = list(map(int, input().split()))\n"
        "# Cộng dồn số máy tối thiểu cho từng phòng bằng phép chia làm tròn lên\n"
        "tong_may = 0\n"
        "for p in cong_suat:\n"
        "    tong_may = tong_may + (p + c - 1) // c\n"
        "print(tong_may)"
    ),
    "TU012": (
        "# Đọc số cây bút và danh sách giá tiền\n"
        "n = int(input())\n"
        "gia = list(map(int, input().split()))\n"
        "# Tính tổng tiền ban đầu và tìm giá cây bút đắt nhất để áp phiếu giảm giá\n"
        "tong = 0\n"
        "lon_nhat = 0\n"
        "for x in gia:\n"
        "    tong = tong + x\n"
        "    if x > lon_nhat:\n"
        "        lon_nhat = x\n"
        "giam = lon_nhat // 2\n"
        "print(tong, tong - giam)"
    ),
    "TU013": (
        "# Đọc N tiết mục và lưu dạng (kết thúc, bắt đầu) để sắp xếp theo thời điểm kết thúc\n"
        "n = int(input())\n"
        "lich = []\n"
        "for i in range(n):\n"
        "    s, e = map(int, input().split())\n"
        "    lich.append((e, s))\n"
        "lich.sort()\n"
        "# Chọn tham lam các tiết mục kết thúc sớm nhất mà không chồng lịch\n"
        "chon = 0\n"
        "cuoi = 0\n"
        "for muc in lich:\n"
        "    e = muc[0]\n"
        "    s = muc[1]\n"
        "    if chon == 0 or s >= cuoi:\n"
        "        chon = chon + 1\n"
        "        cuoi = e\n"
        "print(chon)"
    ),
    "TU014": (
        "# Đọc số đoạn dây và danh sách độ dài\n"
        "n = int(input())\n"
        "day = list(map(int, input().split()))\n"
        "# Lặp nối hai đoạn ngắn nhất hiện có để tối thiểu hóa tổng chi phí\n"
        "tong_chi_phi = 0\n"
        "while len(day) > 1:\n"
        "    day.sort()\n"
        "    ghep = day[0] + day[1]\n"
        "    tong_chi_phi = tong_chi_phi + ghep\n"
        "    day = day[2:] + [ghep]\n"
        "print(tong_chi_phi)"
    ),
    "TU015": (
        "# Đọc số nguyên dương N và hằng số modulo 10^9 + 7\n"
        "n = int(input())\n"
        "mod = 1000000007\n"
        "# Xử lý các trường hợp nhỏ rồi tách tối đa các thừa số 3 theo số dư chia 3\n"
        "if n == 2:\n"
        "    ket_qua = 1\n"
        "elif n == 3:\n"
        "    ket_qua = 2\n"
        "else:\n"
        "    q = n // 3\n"
        "    r = n % 3\n"
        "    if r == 0:\n"
        "        ket_qua = pow(3, q, mod)\n"
        "    elif r == 1:\n"
        "        ket_qua = (pow(3, q - 1, mod) * 4) % mod\n"
        "    else:\n"
        "        ket_qua = (pow(3, q, mod) * 2) % mod\n"
        "print(ket_qua)"
    ),
    "TU016": (
        "# Đọc số bao gạo ở ba kho và giữ nguyên kho thứ ba lớn nhất\n"
        "a, b, c = map(int, input().split())\n"
        "# Giảm kho hai và kho một vừa đủ để đạt 1 <= A' < B' < C\n"
        "b_moi = min(b, c - 1)\n"
        "a_moi = min(a, b_moi - 1)\n"
        "bo_di = (a - a_moi) + (b - b_moi)\n"
        "print(bo_di)"
    ),
    "TT012": (
        "# Đọc điểm ba môn Toán, Tiếng Việt và Tin học\n"
        "a, b, c = map(int, input().split())\n"
        "# Tính tổng điểm có hệ số rồi nhân 10 chia nguyên cho 5\n"
        "tong_he_so = 2 * a + 2 * b + c\n"
        "diem_x10 = (tong_he_so * 10) // 5\n"
        "print(diem_x10)"
    ),
    "TT013": (
        "# Đọc điểm ba môn và số ngày nghỉ học\n"
        "a, b, c, d = map(int, input().split())\n"
        "# Kiểm tra đồng thời tất cả các tiêu chuẩn danh hiệu xuất sắc\n"
        "if a >= 9 and b >= 9 and c >= 9 and (a + b + c >= 28) and d <= 2:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "TT014": (
        "# Đọc số bộ cần mua và ba mức đơn giá theo bậc\n"
        "n = int(input())\n"
        "p1, p2, p3 = map(int, input().split())\n"
        "# So sánh mua đúng N bộ với phương án mua lên mốc 20 hoặc 50 bộ rẻ hơn\n"
        "if n < 20:\n"
        "    chi_phi = min(n * p1, 20 * p2, 50 * p3)\n"
        "elif n < 50:\n"
        "    chi_phi = min(n * p2, 50 * p3)\n"
        "else:\n"
        "    chi_phi = n * p3\n"
        "print(chi_phi)"
    ),
    "TT015": (
        "# Đọc số ngày và số sách ban đầu trong kho\n"
        "n, s = map(int, input().split())\n"
        "hien_tai = s\n"
        "cao_nhat = -1\n"
        "# Cập nhật lượng sách cuối mỗi ngày và theo dõi mức tồn kho cao nhất\n"
        "for i in range(n):\n"
        "    nhap, muon = map(int, input().split())\n"
        "    hien_tai = hien_tai + nhap - muon\n"
        "    if hien_tai > cao_nhat:\n"
        "        cao_nhat = hien_tai\n"
        "print(hien_tai)\n"
        "print(cao_nhat)"
    ),
    "TT016": (
        "# Đọc tổng số giờ gửi xe và các mức giá cùng trần ngày M\n"
        "t = int(input())\n"
        "p1, p2, p3, m = map(int, input().split())\n"
        "# Tách tổng giờ thành số ngày trọn vẹn và số giờ lẻ\n"
        "ngay = t // 24\n"
        "du = t % 24\n"
        "# Tính phí cho một ngày trọn vẹn không vượt quá trần M\n"
        "phi_ngay = p1 + 4 * p2 + 19 * p3\n"
        "if phi_ngay > m:\n"
        "    phi_ngay = m\n"
        "# Tính phí cho phần giờ lẻ theo đúng bậc giá và áp trần M\n"
        "if du == 0:\n"
        "    phi_du = 0\n"
        "elif du == 1:\n"
        "    phi_du = p1\n"
        "elif du <= 5:\n"
        "    phi_du = p1 + (du - 1) * p2\n"
        "else:\n"
        "    phi_du = p1 + 4 * p2 + (du - 5) * p3\n"
        "if phi_du > m:\n"
        "    phi_du = m\n"
        "print(ngay * phi_ngay + phi_du)"
    ),
    "TT017": (
        "# Đọc số trang cần in và tốc độ in một trang của hai máy\n"
        "n, x, y = map(int, input().split())\n"
        "# Tìm kiếm nhị phân thời gian nhỏ nhất để tổng số trang in được >= N\n"
        "lo = 1\n"
        "hi = n * min(x, y)\n"
        "while lo < hi:\n"
        "    mid = (lo + hi) // 2\n"
        "    if mid // x + mid // y >= n:\n"
        "        hi = mid\n"
        "    else:\n"
        "        lo = mid + 1\n"
        "print(lo)"
    ),
    # ==================== batch_04c (25 bài) ====================
    "MP018": (
        "# Đọc số ô của bảng, số lượt gieo và danh sách kết quả xúc xắc\n"
        "m, n = map(int, input().split())\n"
        "buoc = list(map(int, input().split()))\n"
        "# Bắt đầu từ ô số 1 và mô phỏng từng lượt di chuyển\n"
        "vi_tri = 1\n"
        "dung_yen = 0\n"
        "for d in buoc:\n"
        "    if vi_tri + d <= m:\n"
        "        vi_tri = vi_tri + d\n"
        "    else:\n"
        "        dung_yen = dung_yen + 1\n"
        "print(vi_tri, dung_yen)"
    ),
    "MP019": (
        "# Đọc số cá ban đầu, số cá tặng mỗi tuần và số tuần\n"
        "a, b, k = map(int, input().split())\n"
        "so_ca = a\n"
        "# Mỗi tuần cộng thêm phần nguyên một nửa số cá rồi trừ đi số cá tặng\n"
        "for tuan in range(k):\n"
        "    so_ca = so_ca + so_ca // 2 - b\n"
        "print(so_ca)"
    ),
    "MP020": (
        "# Đọc số bóng đèn N, số lượt bấm K và khởi tạo mọi đèn đều tắt (0)\n"
        "n, k = map(int, input().split())\n"
        "den = [0] * (n + 1)\n"
        "# Các lượt lớn hơn N không chạm tới bóng đèn nào nên chỉ duyệt đến min(K, N)\n"
        "gioi_han = k\n"
        "if gioi_han > n:\n"
        "    gioi_han = n\n"
        "# Đảo trạng thái các bóng đèn là bội của i ở lượt thứ i\n"
        "for i in range(1, gioi_han + 1):\n"
        "    for j in range(i, n + 1, i):\n"
        "        den[j] = 1 - den[j]\n"
        "# Đếm số bóng đang sáng và tìm số thứ tự lớn nhất trong chúng\n"
        "dem = 0\n"
        "lon_nhat = 0\n"
        "for idx in range(1, n + 1):\n"
        "    if den[idx] == 1:\n"
        "        dem = dem + 1\n"
        "        lon_nhat = idx\n"
        "print(dem)\n"
        "print(lon_nhat)"
    ),
    "MP021": (
        "# Đọc trạng thái bàn cờ caro 3x3\n"
        "bang = []\n"
        "for i in range(3):\n"
        "    bang.append(input().strip())\n"
        "nguoi_thang = ''\n"
        "# Kiểm tra 3 hàng ngang xem có hàng nào đủ ba ký tự giống nhau\n"
        "for r in range(3):\n"
        "    if bang[r][0] != '.' and bang[r][0] == bang[r][1] and bang[r][1] == bang[r][2]:\n"
        "        nguoi_thang = bang[r][0]\n"
        "# Kiểm tra 3 cột dọc\n"
        "for c in range(3):\n"
        "    if bang[0][c] != '.' and bang[0][c] == bang[1][c] and bang[1][c] == bang[2][c]:\n"
        "        nguoi_thang = bang[0][c]\n"
        "# Kiểm tra hai đường chéo chính\n"
        "if bang[0][0] != '.' and bang[0][0] == bang[1][1] and bang[1][1] == bang[2][2]:\n"
        "    nguoi_thang = bang[0][0]\n"
        "if bang[0][2] != '.' and bang[0][2] == bang[1][1] and bang[1][1] == bang[2][0]:\n"
        "    nguoi_thang = bang[0][2]\n"
        "# In kết quả người chiến thắng\n"
        "if nguoi_thang == 'X':\n"
        "    print('X THANG')\n"
        "elif nguoi_thang == 'O':\n"
        "    print('O THANG')\n"
        "else:\n"
        "    print('CHUA AI THANG')"
    ),
    "MP022": (
        "# Đọc số táo ban đầu và khởi tạo bộ đếm ngày\n"
        "n = int(input())\n"
        "ngay = 0\n"
        "con_lai = n\n"
        "# Mỗi ngày bán đi (con_lai + 1) // 2 quả cho đến khi hết sạch táo\n"
        "while con_lai > 0:\n"
        "    ban = (con_lai + 1) // 2\n"
        "    con_lai = con_lai - ban\n"
        "    ngay = ngay + 1\n"
        "print(ngay)"
    ),
    "MP023": (
        "# Đọc tọa độ xuất phát và bước tiến mỗi lượt của hai robot\n"
        "x1, x2, d1, d2 = map(int, input().split())\n"
        "# Tính số lượt đầu tiên để hai robot gặp hoặc vượt nhau bằng chia làm tròn lên\n"
        "khoang = x2 - x1\n"
        "tong_buoc = d1 + d2\n"
        "luot = (khoang + tong_buoc - 1) // tong_buoc\n"
        "# Tính tọa độ hai robot và khoảng cách tuyệt đối ngay sau lượt đó\n"
        "vt_a = x1 + luot * d1\n"
        "vt_b = x2 - luot * d2\n"
        "lech = vt_a - vt_b\n"
        "print(luot, lech)"
    ),
    "LH017": (
        "# Đọc kích thước khung ảnh (A, B) và đáy hộp (C, D)\n"
        "a, b, c, d = map(int, input().split())\n"
        "# Sắp xếp cạnh ngắn - cạnh dài cho cả khung ảnh và đáy hộp (cho phép xoay 90 độ)\n"
        "min_ab = a\n"
        "max_ab = b\n"
        "if a > b:\n"
        "    min_ab = b\n"
        "    max_ab = a\n"
        "min_cd = c\n"
        "max_cd = d\n"
        "if c > d:\n"
        "    min_cd = d\n"
        "    max_cd = c\n"
        "# So sánh từng cặp cạnh tương ứng để kết luận\n"
        "if min_ab <= min_cd and max_ab <= max_cd:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "LH018": (
        "# Đọc ba kích thước dài, rộng, cao của hình hộp chữ nhật\n"
        "a, b, c = map(int, input().split())\n"
        "# Tính diện tích toàn phần 6 mặt và thể tích của hình hộp\n"
        "dien_tich = 2 * (a * b + b * c + c * a)\n"
        "the_tich = a * b * c\n"
        "print(dien_tich, the_tich)"
    ),
    "LH019": (
        "# Đọc kích thước lưới và ma trận ô đất (0) / cây xanh (1)\n"
        "m, n = map(int, input().split())\n"
        "luoi = []\n"
        "for i in range(m):\n"
        "    hang = list(map(int, input().split()))\n"
        "    luoi.append(hang)\n"
        "# Mỗi ô cây góp 4 cạnh; nếu kề trên hoặc trái cũng là cây thì trừ 2 cạnh chung\n"
        "chu_vi = 0\n"
        "for r in range(m):\n"
        "    for c in range(n):\n"
        "        if luoi[r][c] == 1:\n"
        "            chu_vi = chu_vi + 4\n"
        "            if r > 0 and luoi[r - 1][c] == 1:\n"
        "                chu_vi = chu_vi - 2\n"
        "            if c > 0 and luoi[r][c - 1] == 1:\n"
        "                chu_vi = chu_vi - 2\n"
        "print(chu_vi)"
    ),
    "LH020": (
        "# Đọc số ngôi nhà và tọa độ trường học\n"
        "n, xs, ys = map(int, input().split())\n"
        "gan_nhat = -1\n"
        "xa_nhat = -1\n"
        "# Duyệt từng nhà, tính khoảng cách Manhattan và cập nhật nhỏ nhất / lớn nhất\n"
        "for i in range(n):\n"
        "    x, y = map(int, input().split())\n"
        "    kc = abs(x - xs) + abs(y - ys)\n"
        "    if gan_nhat == -1 or kc < gan_nhat:\n"
        "        gan_nhat = kc\n"
        "    if xa_nhat == -1 or kc > xa_nhat:\n"
        "        xa_nhat = kc\n"
        "print(gan_nhat, xa_nhat)"
    ),
    "LH021": (
        "# Đọc hai cạnh A, B của mảnh giấy hình chữ nhật\n"
        "a, b = map(int, input().split())\n"
        "tong_vuong = 0\n"
        "# Cắt nhanh từng đợt hình vuông theo thuật toán Euclid cho đến khi hết giấy\n"
        "while b > 0:\n"
        "    so_cat = a // b\n"
        "    tong_vuong = tong_vuong + so_cat\n"
        "    du = a % b\n"
        "    a = b\n"
        "    b = du\n"
        "print(tong_vuong)"
    ),
    "LH022": (
        "# Đọc cạnh N và tính kích thước phần lõi (N - 2) không chạm cạnh ngoài\n"
        "n = int(input())\n"
        "loi = n - 2\n"
        "# Khối sơn đúng 1 mặt nằm trên 6 mặt giữa; khối không sơn nằm trọn trong lõi\n"
        "mot_mat = 6 * loi * loi\n"
        "khong_mat = loi * loi * loi\n"
        "print(mot_mat)\n"
        "print(khong_mat)"
    ),
    "LH023": (
        "# Đọc số hàng M và số cột N của bảng ô vuông\n"
        "m, n = map(int, input().split())\n"
        "# Tìm ước chung lớn nhất của M và N bằng thuật toán Euclid\n"
        "x = m\n"
        "y = n\n"
        "while y != 0:\n"
        "    x, y = y, x % y\n"
        "# Số ô đường chéo đi qua bằng M + N - ƯCLN(M, N)\n"
        "ket_qua = m + n - x\n"
        "print(ket_qua)"
    ),
    "TU017": (
        "# Đọc số vật phẩm N, số lượng chọn tối đa K, ngưỡng M và danh sách giá trị\n"
        "n, k, m = map(int, input().split())\n"
        "gt = list(map(int, input().split()))\n"
        "# Lọc các vật phẩm đạt ngưỡng M rồi sắp xếp giảm dần theo giá trị\n"
        "dat = []\n"
        "for v in gt:\n"
        "    if v >= m:\n"
        "        dat.append(v)\n"
        "dat.sort(reverse=True)\n"
        "# Cộng tối đa K vật phẩm có giá trị lớn nhất\n"
        "tong = 0\n"
        "dem = 0\n"
        "for v in dat:\n"
        "    if dem == k:\n"
        "        break\n"
        "    tong = tong + v\n"
        "    dem = dem + 1\n"
        "print(tong)"
    ),
    "TU018": (
        "# Đọc số lượng N, dung tích các hộp sữa và sức chứa các chiếc cốc\n"
        "n = int(input())\n"
        "hop = list(map(int, input().split()))\n"
        "coc = list(map(int, input().split()))\n"
        "# Sắp xếp tăng dần cả hai dãy rồi đối chiếu từng cặp tương ứng\n"
        "hop.sort()\n"
        "coc.sort()\n"
        "duoc = True\n"
        "for i in range(n):\n"
        "    if hop[i] > coc[i]:\n"
        "        duoc = False\n"
        "        break\n"
        "if duoc:\n"
        "    print('YES')\n"
        "else:\n"
        "    print('NO')"
    ),
    "TU019": (
        "# Đọc chiều dài đường L, tầm chạy tối đa D, số trạm N và vị trí các trạm\n"
        "l, d, n = map(int, input().split())\n"
        "tram = list(map(int, input().split()))\n"
        "tram.append(l)\n"
        "# Chọn tham lam trạm sạc xa nhất còn đi tới được cho tới khi vươn thẳng được đến L\n"
        "vi_tri = 0\n"
        "so_lan = 0\n"
        "i = 0\n"
        "while vi_tri + d < l:\n"
        "    tot_nhat = vi_tri\n"
        "    while i < n and tram[i] <= vi_tri + d:\n"
        "        tot_nhat = tram[i]\n"
        "        i = i + 1\n"
        "    vi_tri = tot_nhat\n"
        "    so_lan = so_lan + 1\n"
        "print(so_lan)"
    ),
    "TU020": (
        "# Đọc số cặp và danh sách chiều cao của các bạn nam và các bạn nữ\n"
        "n = int(input())\n"
        "nam = list(map(int, input().split()))\n"
        "nu = list(map(int, input().split()))\n"
        "# Sắp xếp tăng dần cả hai dãy rồi ghép từng cặp cùng thứ hạng để tổng lệch nhỏ nhất\n"
        "nam.sort()\n"
        "nu.sort()\n"
        "tong_lech = 0\n"
        "for i in range(n):\n"
        "    tong_lech = tong_lech + abs(nam[i] - nu[i])\n"
        "print(tong_lech)"
    ),
    "TU021": (
        "# Đọc số thanh gỗ N, số đoạn cần cắt K và độ dài các thanh gỗ\n"
        "n, k = map(int, input().split())\n"
        "thanh = list(map(int, input().split()))\n"
        "# Tìm kiếm nhị phân độ dài D lớn nhất sao cho tổng số đoạn cắt được >= K\n"
        "trai = 1\n"
        "phai = max(thanh)\n"
        "dap_an = 0\n"
        "while trai <= phai:\n"
        "    giua = (trai + phai) // 2\n"
        "    so_doan = 0\n"
        "    for x in thanh:\n"
        "        so_doan = so_doan + x // giua\n"
        "    if so_doan >= k:\n"
        "        dap_an = giua\n"
        "        trai = giua + 1\n"
        "    else:\n"
        "        phai = giua - 1\n"
        "print(dap_an)"
    ),
    "TU022": (
        "# Đọc số kẹo N và xét số dư khi chia cho 5\n"
        "n = int(input())\n"
        "du = n % 5\n"
        "# Chọn ít hộp 3 viên nhất sao cho phần kẹo còn lại chia hết cho 5\n"
        "if du == 0:\n"
        "    hop3 = 0\n"
        "elif du == 3:\n"
        "    hop3 = 1\n"
        "elif du == 1:\n"
        "    hop3 = 2\n"
        "elif du == 4:\n"
        "    hop3 = 3\n"
        "else:\n"
        "    hop3 = 4\n"
        "hop5 = (n - 3 * hop3) // 5\n"
        "print(hop3 + hop5)"
    ),
    "TT018": (
        "# Đọc tổng hóa đơn T và số bạn N\n"
        "t, n = map(int, input().split())\n"
        "# Chia nguyên để lấy phần mỗi bạn, cộng thêm phần dư cho lớp trưởng\n"
        "moi_ban = t // n\n"
        "lop_truong = moi_ban + (t % n)\n"
        "print(moi_ban, lop_truong)"
    ),
    "TT019": (
        "# Đọc quãng đường D (trăm mét) và ba mức giá cước\n"
        "d, p1, p2, p3 = map(int, input().split())\n"
        "# Bậc 1 (1..10 trăm mét đầu) tính giá trọn gói P1\n"
        "tien = p1\n"
        "# Tính thêm cước bậc 2 (từ trăm mét 11 đến 100) nếu có\n"
        "bac2 = min(d, 100) - 10\n"
        "if bac2 > 0:\n"
        "    tien = tien + bac2 * p2\n"
        "# Tính thêm cước bậc 3 (từ trăm mét 101 trở đi) nếu có\n"
        "bac3 = d - 100\n"
        "if bac3 > 0:\n"
        "    tien = tien + bac3 * p3\n"
        "print(tien)"
    ),
    "TT020": (
        "# Đọc thông số gói A, gói B và dung lượng sử dụng U\n"
        "f1, g1, p1 = map(int, input().split())\n"
        "f2, g2, p2 = map(int, input().split())\n"
        "u = int(input())\n"
        "# Tính dung lượng vượt mức miễn phí (không âm) của từng gói\n"
        "vuot1 = u - g1\n"
        "if vuot1 < 0:\n"
        "    vuot1 = 0\n"
        "vuot2 = u - g2\n"
        "if vuot2 < 0:\n"
        "    vuot2 = 0\n"
        "# Tính tổng cước mỗi gói và so sánh để chọn phương án rẻ hơn\n"
        "cuoc1 = f1 + vuot1 * p1\n"
        "cuoc2 = f2 + vuot2 * p2\n"
        "if cuoc1 < cuoc2:\n"
        "    print('GOI A')\n"
        "elif cuoc2 < cuoc1:\n"
        "    print('GOI B')\n"
        "else:\n"
        "    print('BANG NHAU')"
    ),
    "TT021": (
        "# Đọc số cuốn sách và danh sách giá, sau đó sắp xếp giảm dần\n"
        "n = int(input())\n"
        "gia = list(map(int, input().split()))\n"
        "gia.sort(reverse=True)\n"
        "# Gom từng nhóm 3 cuốn liên tiếp: cuốn thứ 3 (i % 3 == 2) được miễn phí\n"
        "tong_tra = 0\n"
        "for i in range(n):\n"
        "    if i % 3 != 2:\n"
        "        tong_tra = tong_tra + gia[i]\n"
        "print(tong_tra)"
    ),
    "TT022": (
        "# Đọc ngân sách B, giá sản phẩm P và số tem đổi quà M\n"
        "b, p, m = map(int, input().split())\n"
        "mua = b // p\n"
        "# Mỗi lần đổi thực tế hao (M - 1) tem nên tính nhanh tổng số lần đổi\n"
        "if mua == 0:\n"
        "    print(0)\n"
        "else:\n"
        "    doi_them = (mua - 1) // (m - 1)\n"
        "    print(mua + doi_them)"
    ),
    "TT023": (
        "# Đọc mục tiêu M cùng mức tiết kiệm ngày thường D và cuối tuần E\n"
        "m, d, e = map(int, input().split())\n"
        "# Tính số tuần trọn vẹn và phần tiền còn thiếu sau các tuần đủ\n"
        "tien_tuan = 5 * d + 2 * e\n"
        "tuan_du = m // tien_tuan\n"
        "con_thieu = m % tien_tuan\n"
        "tong_ngay = tuan_du * 7\n"
        "# Nếu còn thiếu tiền thì cộng thêm từng ngày từ thứ Hai cho tới khi đủ\n"
        "if con_thieu > 0:\n"
        "    for thu in range(1, 8):\n"
        "        if thu <= 5:\n"
        "            con_thieu = con_thieu - d\n"
        "        else:\n"
        "            con_thieu = con_thieu - e\n"
        "        tong_ngay = tong_ngay + 1\n"
        "        if con_thieu <= 0:\n"
        "            break\n"
        "# In số tuần trọn vẹn và tổng số ngày cần tiết kiệm\n"
        "print(tong_ngay // 7)\n"
        "print(tong_ngay)"
    ),
}
