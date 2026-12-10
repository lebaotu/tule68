# -*- coding: utf-8 -*-
"""
Đợt 16b: 30 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: day-so (DS096–DS103), chu-ky (CK096–CK103),
thoi-gian (TG096–TG102), dem-to-hop (DT096–DT102).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM DAY-SO (8 bài: DS096 - DS103)
    # ------------------------------------------------------------------

    # 1. DS096
    {
        "id": "DS096",
        "title": "Đếm số Fibonacci không vượt quá N và tổng các số chẵn",
        "filename": "FIBOCHAN_TONG.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong góc câu lạc bộ Toán học Trường Tiểu học Huỳnh Ngọc Huệ, cô giáo giới thiệu dãy "
            "Fibonacci khởi đầu bởi hai số hạng 1 và 1, mỗi số hạng tiếp theo bằng tổng hai số hạng "
            "liền trước (1, 1, 2, 3, 5, 8, 13, 21, 34, ...). Với giới hạn nguyên dương N cho trước, "
            "nhóm học sinh cần đếm xem có tất cả bao nhiêu số hạng trong dãy Fibonacci không vượt "
            "quá N (kể cả hai số 1 đầu tiên), đồng thời tính tổng của tất cả các số hạng chẵn trong "
            "nhóm đó. Hai con số thu được là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 2). Xét dãy Fibonacci F_1 = 1, F_2 = 1, F_i = F_{i-1} + F_{i-2}. "
            "Đếm số lượng chỉ số i có F_i <= N và tính tổng các giá trị F_i chẵn không vượt quá N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số lượng số Fibonacci <= N và tổng các số Fibonacci chẵn <= N.",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Các số Fibonacci không vượt quá 10 là 1, 1, 2, 3, 5 và 8, gồm đúng 6 số hạng. "
                    "Trong nhóm này các số chẵn là 2 và 8 có tổng bằng 10 nên in 6 10."
                ),
            },
            {
                "input": "35",
                "explanation": (
                    "Dãy Fibonacci nhỏ hơn hoặc bằng 35 gồm 9 số: 1, 1, 2, 3, 5, 8, 13, 21 và 34. "
                    "Tổng ba số chẵn 2 + 8 + 34 bằng 44 nên kết quả là 9 44."
                ),
            },
        ],
        "steps": [
            "Đọc N, khởi tạo hai số hạng đầu a = 1, b = 1, biến đếm dem = 2 và tổng số chẵn tong_chan = 0.",
            "Lặp sinh số hạng kế tiếp c = a + b chừng nào c <= N: tăng dem lên 1, nếu c chẵn thì cộng c vào tong_chan, rồi dịch a, b = b, c.",
            "Khi c > N thì dừng vòng lặp và in dem cùng tong_chan.",
        ],
        "solution": (
            "# Sinh lần lượt các số Fibonacci <= N, đếm tổng số lượng và cộng dồn số chẵn\n"
            "n = int(input())\n"
            "a = 1\n"
            "b = 1\n"
            "dem = 2\n"
            "tong_chan = 0\n"
            "while a + b <= n:\n"
            "    c = a + b\n"
            "    dem += 1\n"
            "    if c % 2 == 0:\n"
            "        tong_chan += c\n"
            "    a = b\n"
            "    b = c\n"
            "print(dem, tong_chan)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("35", 1),
            ("2", 1),
            ("100", 1),
            ("1000", 2),
            ("10000", 2),
            ("100000", 2),
            ("514229", 2),
            ("832040", 2),
            ("1000000", 2),
        ],
    },

    # 2. DS097
    {
        "id": "DS097",
        "title": "Kiểm tra dãy số có lập thành cấp số nhân",
        "filename": "KIEMTRACAPSONHAN.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành thí nghiệm tăng trưởng vi sinh vật ở phường Hải Châu, nhóm học "
            "sinh ghi chép một dãy gồm N số nguyên dương đo được ở N mốc thời gian cách đều nhau. "
            "Cô giáo hướng dẫn cách nhận biết quy luật cấp số nhân (kể cả khi công bội là phân số): "
            "ba số liên tiếp bất kỳ a_{i-1}, a_i, a_{i+1} luôn phải thỏa mãn tích hai số ngoài bằng "
            "bình phương số ở giữa. Dãy số đo của nhóm có lập thành một cấp số nhân hay không?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương (N >= 3). Kiểm tra xem a[i] * a[i] == a[i - 1] * a[i + 1] "
            "có đúng với mọi chỉ số i từ 1 đến N - 2 hay không."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra YES nếu dãy lập thành cấp số nhân, ngược lại in ra NO.",
        "constraints": "3 <= N <= 10^4; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100.",
            "Subtest 2 (60%): 3 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "4\n8 12 18 27",
                "explanation": (
                    "Kiểm tra tích chéo: 12 × 12 = 144 bằng 8 × 18 = 144, và 18 × 18 = 324 bằng 12 × 27 = 324. "
                    "Dãy có công bội không đổi là 3/2 nên lập thành cấp số nhân, in YES."
                ),
            },
            {
                "input": "4\n2 4 8 12",
                "explanation": (
                    "Ở ba số cuối là 4, 8 và 12, bình phương số giữa là 64 khác với tích hai số ngoài 4 × 12 = 48. "
                    "Do đó dãy không phải cấp số nhân, kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Đọc N và mảng các số nguyên dương A.",
            "Duyệt chỉ số i từ 1 đến N - 2, dùng phép nhân số nguyên chính xác để kiểm tra A[i] * A[i] == A[i - 1] * A[i + 1] (tránh sai số chia số thực).",
            "Nếu có bất kỳ vị trí nào không thỏa thì đánh dấu sai và thoát vòng lặp; cuối cùng in YES hoặc NO.",
        ],
        "solution": (
            "# Dùng phép nhân nguyên chéo A[i]^2 == A[i-1]*A[i+1] để tránh sai số số thực\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "ok = True\n"
            "for i in range(1, n - 1):\n"
            "    if a[i] * a[i] != a[i - 1] * a[i + 1]:\n"
            "        ok = False\n"
            "        break\n"
            "if ok:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n8 12 18 27", 1),
            ("4\n2 4 8 12", 1),
            ("3\n5 5 5", 1),
            ("5\n16 8 4 2 1", 1),
            ("20\n" + " ".join(str(2 ** i) for i in range(20)), 2),
            ("500\n" + " ".join(["7"] * 500), 2),
            ("2000\n" + " ".join(["1000000"] * 1999 + ["999999"]), 2),
            ("5000\n" + " ".join(["123456"] * 5000), 2),
            ("10000\n" + " ".join(["999983"] * 10000), 2),
            ("1000\n" + " ".join(["3", "6"] * 500), 2),
        ],
    },

    # 3. DS098
    {
        "id": "DS098",
        "title": "Tổng các số hạng không chia hết cho 5 của cấp số cộng",
        "filename": "TONGCSCKHONGCHIA5.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại buổi tập viết dãy số ở phường An Hải, thầy giáo viết N số hạng đầu tiên của một "
            "cấp số cộng bắt đầu từ số hạng đầu A và tăng đều mỗi bước thêm công sai D (A, A + D, "
            "A + 2D, ...). Sau đó thầy gạch bỏ toàn bộ những số hạng chia hết cho 5 rồi yêu cầu cả "
            "lớp tính tổng của tất cả các số hạng còn lại. Tổng những số hạng được giữ lại bằng bao nhiêu?"
        ),
        "requirement": (
            "Cho ba số nguyên dương A, D và N. Xét N số hạng u_i = A + i * D (0 <= i <= N - 1); "
            "tính tổng các số hạng không chia hết cho 5."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, D, N cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng các số hạng không chia hết cho 5.",
        "constraints": "1 <= A, D <= 100; 1 <= N <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "2 3 6",
                "explanation": (
                    "Sáu số hạng đầu của cấp số cộng là 2, 5, 8, 11, 14 và 17. "
                    "Bỏ đi số 5 chia hết cho 5, tổng năm số còn lại là 2 + 8 + 11 + 14 + 17 = 52."
                ),
            },
            {
                "input": "1 5 4",
                "explanation": (
                    "Bốn số hạng gồm 1, 6, 11 và 16 đều chia cho 5 dư 1 nên không có số nào bị loại. "
                    "Tổng của bốn số là 1 + 6 + 11 + 16 = 34."
                ),
            },
        ],
        "steps": [
            "Đọc A, D, N và khởi tạo biến tong = 0, giá trị hiện tại cur = A.",
            "Lặp N lần: nếu cur % 5 != 0 thì cộng cur vào tong, sau đó tăng cur thêm D.",
            "Kết thúc vòng lặp, in ra tổng tong.",
        ],
        "solution": (
            "# Duyệt N số hạng của cấp số cộng và cộng dồn những số không chia hết cho 5\n"
            "a, d, n = map(int, input().split())\n"
            "cur = a\n"
            "tong = 0\n"
            "for _ in range(n):\n"
            "    if cur % 5 != 0:\n"
            "        tong += cur\n"
            "    cur += d\n"
            "print(tong)"
        ),
        "starterCode": (
            "a, d, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 6", 1),
            ("1 5 4", 1),
            ("5 5 4", 1),
            ("3 7 10", 1),
            ("1 1 1000", 2),
            ("10 25 500", 2),
            ("17 33 5000", 2),
            ("99 99 10000", 2),
            ("100 100 10000", 2),
            ("7 13 9999", 2),
        ],
    },

    # 4. DS099
    {
        "id": "DS099",
        "title": "Tìm chữ số thứ K trong dãy viết liền các số lẻ",
        "filename": "CHUSOTHUKDAYLE.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên một cuộn băng dài, thầy giáo viết nối liền nhau tất cả các số nguyên dương lẻ "
            "theo thứ tự tăng dần mà không có dấu cách: 135791113151719212325... Các chữ số trên "
            "cuộn băng được đánh số vị trí bắt đầu từ 1 ở bên trái (vị trí 1 là chữ số 1, vị trí 6 "
            "là chữ số 1 của số 11). Cho vị trí nguyên dương K, chữ số đứng tại vị trí thứ K là chữ số mấy?"
        ),
        "requirement": (
            "Xét xâu vô hạn tạo bằng cách viết liền các số nguyên dương lẻ 1, 3, 5, 7, 9, 11, 13, ... "
            "Cho vị trí K (1-based), in ra chữ số nằm ở vị trí thứ K."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương K.",
        "outputDesc": "In ra một chữ số duy nhất (0..9) đứng ở vị trí thứ K.",
        "constraints": "1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "8",
                "explanation": (
                    "Bắt đầu băng chữ số là 13579111315... Năm vị trí đầu thuộc các số 1, 3, 5, 7, 9; "
                    "vị trí 6 và 7 là số 11; vị trí 8 là chữ số đầu của số 13 nên đáp án là 1."
                ),
            },
            {
                "input": "11",
                "explanation": (
                    "Sau năm chữ số của 1..9 là các số 11 (vị trí 6..7), 13 (vị trí 8..9) và 15 (vị trí 10..11). "
                    "Vị trí 11 rơi đúng vào chữ số hàng đơn vị của số 15 là chữ số 5."
                ),
            },
        ],
        "steps": [
            "Phân nhóm các số lẻ theo độ dài chữ số d: nhóm d = 1 có 5 số lẻ (1..9), nhóm d >= 2 có 45 * 10^(d - 2) số lẻ (từ 10^(d - 1) + 1 đến 10^d - 1).",
            "Trừ dần tổng số chữ số (so_luong * d) của từng nhóm khỏi K cho đến khi K nằm gọn trong nhóm độ dài d.",
            "Xác định số lẻ thứ (K - 1) // d trong nhóm là val = start + 2 * ((K - 1) // d) rồi lấy chữ số tại chỉ số (K - 1) % d của str(val).",
        ],
        "solution": (
            "# Xác định nhóm độ dài d chữ số của dãy số lẻ rồi tra trực tiếp chữ số thứ K\n"
            "k = int(input())\n"
            "d = 1\n"
            "sl = 5\n"
            "bd = 1\n"
            "while k > sl * d:\n"
            "    k -= sl * d\n"
            "    d += 1\n"
            "    bd = 10 ** (d - 1) + 1\n"
            "    sl = 45 * (10 ** (d - 2))\n"
            "so = bd + 2 * ((k - 1) // d)\n"
            "print(str(so)[(k - 1) % d])"
        ),
        "starterCode": (
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8", 1),
            ("11", 1),
            ("1", 1),
            ("5", 1),
            ("95", 2),
            ("96", 2),
            ("10000", 2),
            ("500000", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 5. DS100
    {
        "id": "DS100",
        "title": "Đoạn con liên tiếp tăng nghiêm ngặt có tổng lớn nhất",
        "filename": "DOANTANGTONGMAX.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Một chiếc xe đạp điện đo quãng đường đi được qua N chặng liên tiếp là a_1, a_2, ..., "
            "a_N mét trên tuyến đường ven biển phường Sơn Trà. Huấn luyện viên gọi một đoạn gồm các "
            "chặng đứng liên tiếp là 'đoạn tăng tốc' nếu chặng sau luôn dài hơn hẳn chặng ngay "
            "trước nó (một chặng đơn lẻ cũng tính là đoạn tăng tốc dài 1). Hãy tìm tổng quãng đường "
            "lớn nhất của một đoạn tăng tốc và độ dài (số chặng) của đoạn đầu tiên đạt tổng lớn nhất đó."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương. Xét mọi đoạn con liên tiếp tăng nghiêm ngặt (a_l < a_{l+1} "
            "< ... < a_r); tìm tổng lớn nhất đạt được và độ dài của đoạn tăng tốc đầu tiên đạt tổng đó."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng lớn nhất và độ dài đoạn đạt tổng đó.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "7\n5 2 4 9 3 6 7",
                "explanation": (
                    "Các đoạn tăng nghiêm ngặt cực đại là [5] (tổng 5), [2, 4, 9] (tổng 15, dài 3) và [3, 6, 7] (tổng 16, dài 3). "
                    "Đoạn có tổng lớn nhất là [3, 6, 7] với tổng 16 và độ dài 3 nên in 16 3."
                ),
            },
            {
                "input": "5\n20 15 10 5 1",
                "explanation": (
                    "Dãy giảm dần nên mỗi đoạn tăng nghiêm ngặt chỉ có đúng 1 phần tử. "
                    "Phần tử lớn nhất là 20 với độ dài 1, kết quả là 20 1."
                ),
            },
        ],
        "steps": [
            "Đọc N và mảng A; khởi tạo đoạn tăng hiện tại cur_sum = A[0], cur_len = 1 và kỷ lục best_sum = A[0], best_len = 1.",
            "Duyệt chỉ số i từ 1 đến N - 1: nếu A[i] > A[i - 1] thì mở rộng đoạn hiện tại (cur_sum += A[i], cur_len += 1), ngược lại bắt đầu đoạn mới (cur_sum = A[i], cur_len = 1).",
            "Mỗi khi cur_sum > best_sum thì cập nhật best_sum và best_len; cuối cùng in best_sum và best_len.",
        ],
        "solution": (
            "# Quét một lượt O(N) duy trì tổng và độ dài đoạn con liên tiếp tăng nghiêm ngặt\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "cur_sum = a[0]\n"
            "cur_len = 1\n"
            "best_sum = a[0]\n"
            "best_len = 1\n"
            "for i in range(1, n):\n"
            "    if a[i] > a[i - 1]:\n"
            "        cur_sum += a[i]\n"
            "        cur_len += 1\n"
            "    else:\n"
            "        cur_sum = a[i]\n"
            "        cur_len = 1\n"
            "    if cur_sum > best_sum:\n"
            "        best_sum = cur_sum\n"
            "        best_len = cur_len\n"
            "print(best_sum, best_len)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7\n5 2 4 9 3 6 7", 1),
            ("5\n20 15 10 5 1", 1),
            ("4\n10 10 10 10", 1),
            ("5\n1 2 3 4 5", 1),
            ("1000\n" + " ".join(str((i % 25) + 1) for i in range(1000)), 2),
            ("10000\n" + " ".join(str(i + 1) for i in range(10000)), 2),
            ("50000\n" + " ".join(str(1000000 - i) for i in range(50000)), 2),
            ("100000\n" + " ".join(str((i % 500) * 1000 + 1) for i in range(100000)), 2),
            ("80000\n" + " ".join(str((i * 19) % 10000 + 1) for i in range(80000)), 2),
            ("100000\n" + " ".join(["500000"] * 99998 + ["1", "1000000"]), 2),
        ],
    },

    # 6. DS101
    {
        "id": "DS101",
        "title": "Phân tích N thành tổng lũy thừa phân biệt của 2",
        "filename": "PHANTICHLUYTHUA2.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Tại xưởng cân điện tử phường Hòa Khánh, bộ quả cân chuẩn chỉ gồm các quả cân có khối "
            "lượng là lũy thừa của 2 như 1g, 2g, 4g, 8g, 16g và các lũy thừa lớn hơn (mỗi loại chỉ "
            "có duy nhất một quả cân). Mọi khối lượng nguyên dương N đều cân được theo đúng một cách "
            "số quả cân phân biệt trong bộ. Với khối lượng N có thể lên tới 10^12, cần dùng bao "
            "nhiêu quả cân, quả cân nhẹ nhất và quả cân nặng nhất trong nhóm đó nặng bao nhiêu gam?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Biểu diễn N thành tổng các lũy thừa phân biệt của 2; in số "
            "lượng số hạng, số hạng nhỏ nhất và số hạng lớn nhất trong phân tích đó."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách là số lượng quả cân, quả nhẹ nhất và quả nặng nhất.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "26",
                "explanation": (
                    "Phân tích 26 thành tổng các lũy thừa của 2 được 26 = 2 + 8 + 16 gồm 3 quả cân. "
                    "Quả nhẹ nhất là 2 và quả nặng nhất là 16 nên in 3 2 16."
                ),
            },
            {
                "input": "16",
                "explanation": (
                    "Vì 16 là lũy thừa đúng của 2 nên chỉ cần dùng đúng 1 quả cân là 16. "
                    "Cả quả nhẹ nhất lẫn nặng nhất đều bằng 16, kết quả là 1 16 16."
                ),
            },
        ],
        "steps": [
            "Đọc N, khởi tạo lũy thừa p = 1, biến đếm dem = 0, nho = 0, lon = 0 và bản sao tam = N.",
            "Trong khi tam > 0: nếu tam % 2 == 1 thì lũy thừa p xuất hiện trong phân tích (tăng dem, gán nho = p nếu nho == 0 và luôn cập nhật lon = p).",
            "Chia đôi tam //= 2 và nhân đôi p *= 2 ở mỗi bước cho đến khi tam == 0 rồi in dem, nho, lon.",
        ],
        "solution": (
            "# Tách các bit 1 của N bằng phép chia 2 lấy dư trong O(log N)\n"
            "n = int(input())\n"
            "tam = n\n"
            "p = 1\n"
            "dem = 0\n"
            "nho = 0\n"
            "lon = 0\n"
            "while tam > 0:\n"
            "    if tam % 2 == 1:\n"
            "        dem += 1\n"
            "        if nho == 0:\n"
            "            nho = p\n"
            "        lon = p\n"
            "    tam //= 2\n"
            "    p *= 2\n"
            "print(dem, nho, lon)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("26", 1),
            ("16", 1),
            ("1", 1),
            ("1023", 1),
            ("100000", 2),
            ("549755813888", 2),
            ("549755813887", 2),
            ("1000000000000", 2),
            ("999999999999", 2),
            ("123456789012", 2),
        ],
    },

    # 7. DS102
    {
        "id": "DS102",
        "title": "Tổng tích ba số nguyên liên tiếp trên đoạn lớn",
        "filename": "TONGTICH3SOLIEN.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhóm nghiên cứu dãy số tại câu lạc bộ Tin học phường Cẩm Lệ xét dãy u_k = k × (k + 1) "
            "× (k + 2) với mỗi số nguyên dương k (ví dụ u_1 = 6, u_2 = 24, u_3 = 60). Cho hai mốc "
            "L và R có thể lên tới 10^9, nhóm cần tính tổng tất cả các số hạng u_L + u_{L+1} + ... "
            "+ u_R rồi lấy phần dư khi chia cho 1 000 000 007. Em hãy dùng công thức đóng để tính "
            "nhanh giá trị này."
        ),
        "requirement": (
            "Cho hai số nguyên dương L <= R. Tính tổng sum_{k=L..R} k*(k+1)*(k+2) chia lấy dư cho "
            "1 000 000 007."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là kết quả sau khi chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= L <= R <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^9.",
        ],
        "examples": [
            {
                "input": "1 3",
                "explanation": (
                    "Ba số hạng đầu tiên là 1×2×3 = 6, 2×3×4 = 24 và 3×4×5 = 60. "
                    "Tổng của chúng là 6 + 24 + 60 = 90."
                ),
            },
            {
                "input": "2 4",
                "explanation": (
                    "Các số hạng ứng với k = 2, 3, 4 là 24, 60 và 4×5×6 = 120. "
                    "Cộng lại thu được 24 + 60 + 120 = 204."
                ),
            },
        ],
        "steps": [
            "Áp dụng đẳng thức sai phân nổi tiếng: sum_{k=1..M} k*(k+1)*(k+2) = M * (M + 1) * (M + 2) * (M + 3) // 4.",
            "Tính F(R) và F(L - 1) bằng phép nhân chia nguyên chính xác trong Python rồi lấy phần dư theo 10^9 + 7.",
            "In ra hiệu (F(R) - F(L - 1)) % (10^9 + 7) trong thời gian O(1).",
        ],
        "solution": (
            "# Áp dụng công thức đóng sum_{k=1..M} k(k+1)(k+2) = M(M+1)(M+2)(M+3)//4\n"
            "l, r = map(int, input().split())\n"
            "mod = 1000000007\n"
            "fr = r * (r + 1) * (r + 2) * (r + 3) // 4\n"
            "a = l - 1\n"
            "fl = a * (a + 1) * (a + 2) * (a + 3) // 4\n"
            "print((fr - fl) % mod)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 3", 1),
            ("2 4", 1),
            ("1 1", 1),
            ("5 10", 1),
            ("1 1000", 2),
            ("100 100000", 2),
            ("1 1000000000", 2),
            ("500000000 1000000000", 2),
            ("999999999 1000000000", 2),
            ("123456789 987654321", 2),
        ],
    },

    # 8. DS103
    {
        "id": "DS103",
        "title": "Tổng chữ số tận cùng của dãy Fibonacci trên đoạn lớn",
        "filename": "TONGCHUSOCUOIFIBO.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Khi khám phá dãy Fibonacci (F_1 = 1, F_2 = 1, F_3 = 2, F_4 = 3, F_5 = 5, F_6 = 8, "
            "F_7 = 13, ...), Minh Thư phát hiện một điều kỳ diệu: chữ số tận cùng của F_k lặp lại "
            "hoàn toàn theo chu kỳ đúng 60 số hạng! Dựa vào tính chất này, với hai chỉ số A và B "
            "có thể lên tới 10^12, hãy tính tổng các chữ số tận cùng của F_A, F_{A+1}, ..., F_B và "
            "đếm xem trong đoạn đó có bao nhiêu số Fibonacci tận cùng bằng chữ số 0."
        ),
        "requirement": (
            "Cho hai chỉ số nguyên dương A <= B. Xét chữ số tận cùng d_k = F_k % 10 của dãy Fibonacci "
            "(F_1 = 1, F_2 = 1). Tính tổng d_A + ... + d_B và số lượng k trong [A, B] có d_k == 0."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng các chữ số tận cùng và số lượng số tận cùng bằng 0.",
        "constraints": "1 <= A <= B <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= B <= 1 000.",
            "Subtest 2 (60%): 1 <= A <= B <= 10^12.",
        ],
        "examples": [
            {
                "input": "1 10",
                "explanation": (
                    "Chữ số tận cùng của 10 số Fibonacci đầu là 1, 1, 2, 3, 5, 8, 3, 1, 4 và 5, có tổng bằng 33. "
                    "Chưa có số nào tận cùng bằng 0 trong 10 số đầu nên in 33 0."
                ),
            },
            {
                "input": "11 20",
                "explanation": (
                    "Từ F_11 đến F_20 các chữ số tận cùng là 9, 4, 3, 7, 0, 7, 7, 4, 1 và 5, cộng lại được 47. "
                    "Có đúng 1 số tận cùng bằng 0 là F_15 = 610 nên kết quả là 47 1."
                ),
            },
        ],
        "steps": [
            "Tạo trước bảng 60 chữ số tận cùng của 60 số Fibonacci đầu tiên (chu kỳ Pisano theo modulo 10 luôn bằng 60) cùng mảng cộng dồn tổng chữ số và số chữ số 0 trong chu kỳ.",
            "Với mọi mốc X, tổng trên [1, X] tính trong O(1) bằng (X // 60) * tong_60 + pref[X % 60], và tương tự cho số lượng chữ số 0.",
            "Lấy kết quả tại B trừ đi kết quả tại A - 1 để thu được đáp án trên đoạn [A, B].",
        ],
        "solution": (
            "# Dựa vào chu kỳ Pisano độ dài 60 của F_k % 10 để tính O(1) trên [A, B]\n"
            "a, b = map(int, input().split())\n"
            "f = [0] * 61\n"
            "f[1] = 1\n"
            "f[2] = 1\n"
            "for i in range(3, 61):\n"
            "    f[i] = (f[i - 1] + f[i - 2]) % 10\n"
            "pref_s = [0] * 61\n"
            "pref_z = [0] * 61\n"
            "for i in range(1, 61):\n"
            "    pref_s[i] = pref_s[i - 1] + f[i]\n"
            "    pref_z[i] = pref_z[i - 1] + (1 if f[i] == 0 else 0)\n"
            "sb = (b // 60) * pref_s[60] + pref_s[b % 60]\n"
            "zb = (b // 60) * pref_z[60] + pref_z[b % 60]\n"
            "a1 = a - 1\n"
            "sa = (a1 // 60) * pref_s[60] + pref_s[a1 % 60]\n"
            "za = (a1 // 60) * pref_z[60] + pref_z[a1 % 60]\n"
            "print(sb - sa, zb - za)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 10", 1),
            ("11 20", 1),
            ("1 15", 1),
            ("1 60", 1),
            ("1 1000", 2),
            ("100 1000000", 2),
            ("1 1000000000000", 2),
            ("500000000000 1000000000000", 2),
            ("123456789012 987654321098", 2),
            ("999999999960 1000000000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM CHU-KY (8 bài: CK096 - CK103)
    # ------------------------------------------------------------------

    # 9. CK096
    {
        "id": "CK096",
        "title": "Chuyền bóng tăng bước trên vòng tròn N bạn",
        "filename": "CHUYENBONGVONGTRON.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ thể dục ở sân Trường Tiểu học Huỳnh Ngọc Huệ, có N bạn đứng thành vòng tròn "
            "đánh số theo chiều kim đồng hồ từ 1 đến N. Ban đầu bạn số 1 cầm quả bóng. Trò chơi gồm "
            "M lượt chuyền: lượt 1 chuyền tiến 1 vị trí, lượt 2 chuyền tiến 2 vị trí, lượt 3 chuyền "
            "tiến 3 vị trí, cứ thế lượt k chuyền tiến đúng k vị trí theo chiều kim đồng hồ (sau bạn "
            "N quay lại bạn 1). Sau đủ M lượt, quả bóng đang ở tay bạn số mấy và đã vượt qua ranh "
            "giới từ N sang 1 bao nhiêu lần?"
        ),
        "requirement": (
            "Trên vòng tròn N vị trí (1..N), bắt đầu từ 1, thực hiện M bước tiến lần lượt 1, 2, ..., M "
            "vị trí. Tìm vị trí dừng cuối cùng và tổng số vòng vượt vạch N -> 1."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và M cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số thứ tự bạn giữ bóng cuối cùng và số vòng vượt vạch.",
        "constraints": "3 <= N <= 10^4; 1 <= M <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 1 <= M <= 100.",
            "Subtest 2 (60%): 3 <= N <= 10^4; 1 <= M <= 10^5.",
        ],
        "examples": [
            {
                "input": "5 4",
                "explanation": (
                    "Tổng số bước chuyền sau 4 lượt là 1 + 2 + 3 + 4 = 10 bước, đi từ chỉ số 0-based là 0 lên 10. "
                    "Chia 10 cho 5 được đúng 2 vòng và dư 0 (vị trí bạn số 1), in 1 2."
                ),
            },
            {
                "input": "6 5",
                "explanation": (
                    "Tổng bước chuyền bằng 1 + 2 + 3 + 4 + 5 = 15 bước. "
                    "Chia 15 cho 6 được 2 vòng trọn và dư 3, ứng với bạn thứ 3 + 1 = 4 nên in 4 2."
                ),
            },
        ],
        "steps": [
            "Nhận xét tất cả M lượt đều tiến cùng chiều kim đồng hồ nên tổng quãng đường di chuyển bằng S = M * (M + 1) // 2.",
            "Do xuất phát ở bạn số 1 (chỉ số 0-based là 0), số lần đi qua vạch N -> 1 đúng bằng S // N.",
            "Vị trí bạn giữ bóng sau cùng là (S % N) + 1; in hai kết quả trong O(1).",
        ],
        "solution": (
            "# Tính tổng bước chuyền M*(M+1)//2 rồi chia nguyên và chia dư cho N\n"
            "n, m = map(int, input().split())\n"
            "tong = m * (m + 1) // 2\n"
            "print((tong % n) + 1, tong // n)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 4", 1),
            ("6 5", 1),
            ("3 1", 1),
            ("10 3", 1),
            ("100 100", 2),
            ("500 2000", 2),
            ("10000 100000", 2),
            ("9973 99999", 2),
            ("3 100000", 2),
            ("7777 54321", 2),
        ],
    },

    # 10. CK097
    {
        "id": "CK097",
        "title": "Trích đoạn nhịp trống chiêng từ chu kỳ biểu diễn",
        "filename": "DOANNHIPTRONGHOI.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong lễ hội đình làng tại phường Hải Châu, đội nhạc công gõ trống và chiêng lặp đi "
            "lặp lại mãi một hồi nhịp mẫu S gồm các ký tự 'T' (tiếng trống) và 'C' (tiếng chiêng), "
            "đánh số các nhịp từ 1 trở đi. Minh Anh ghi âm một đoạn dài đúng K nhịp bắt đầu từ nhịp "
            "thứ A (có thể chạy vắt qua nhiều hồi lặp liên tiếp). Hãy in chính xác chuỗi K ký tự mà "
            "Minh Anh thu được."
        ),
        "requirement": (
            "Cho xâu nhịp mẫu S và hai số nguyên dương A, K. Xét xâu vô hạn tạo bởi việc lặp lại S "
            "liên tiếp (đánh số từ 1); in ra đoạn con dài K bắt đầu tại vị trí A."
        ),
        "inputDesc": "Dòng đầu chứa xâu S. Dòng thứ hai chứa hai số nguyên dương A và K.",
        "outputDesc": "In ra xâu độ dài K biểu diễn đoạn nhịp từ vị trí A đến A + K - 1.",
        "constraints": "2 <= |S| <= 100; 1 <= A <= 10^6; 1 <= K <= 200.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= 100; 1 <= K <= 20.",
            "Subtest 2 (60%): 1 <= A <= 10^6; 1 <= K <= 200.",
        ],
        "examples": [
            {
                "input": "TTCTC\n4 7",
                "explanation": (
                    "Băng nhịp lặp là TTCTCTTCTCTTCTC... Bắt đầu từ vị trí 4 lấy 7 ký tự lần lượt ở vị trí 4, 5, 6, 7, 8, 9, 10. "
                    "Chuỗi thu được là TCTTCTC."
                ),
            },
            {
                "input": "TC\n5 5",
                "explanation": (
                    "Chu kỳ dài 2 là TC nên các vị trí lẻ là T và các vị trí chẵn là C. "
                    "Năm nhịp bắt đầu từ vị trí 5 (lẻ) là TCT C T, ghép liền thành TCTCT."
                ),
            },
        ],
        "steps": [
            "Đọc xâu mẫu S (độ dài L = len(S)) và hai số A, K.",
            "Với mỗi chỉ số j từ 0 đến K - 1, vị trí tương ứng trong xâu mẫu S là (A - 1 + j) % L.",
            "Ghép đủ K ký tự lấy được theo công thức trên và in ra màn hình.",
        ],
        "solution": (
            "# Tra trực tiếp từng ký tự thứ (A - 1 + j) % len(S) cho j từ 0 đến K - 1\n"
            "s = input().strip()\n"
            "a, k = map(int, input().split())\n"
            "l = len(s)\n"
            "kq = []\n"
            "for j in range(k):\n"
            "    kq.append(s[(a - 1 + j) % l])\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "a, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("TTCTC\n4 7", 1),
            ("TC\n5 5", 1),
            ("TCCC\n1 8", 1),
            ("CTT\n9 6", 1),
            ("TTCTCTCC\n1000 50", 2),
            ("TCTTCCT\n999999 100", 2),
            ("TC" * 45 + "TT\n1000000 200", 2),
            ("CCCTT\n543210 150", 2),
            ("T" * 99 + "C\n100 200", 2),
            ("CTCTTCC\n888888 199", 2),
        ],
    },

    # 11. CK098
    {
        "id": "CK098",
        "title": "Chữ số tận cùng của tổng lũy thừa 1^K + 2^K + ... + N^K",
        "filename": "CHUSOCUOITONGMU.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cô giáo ra một bài toán vui về chu kỳ chữ số tận cùng cho đội tuyển lớp 5 phường Ngũ "
            "Hành Sơn: cho hai số nguyên dương N và K, hãy tìm chữ số hàng đơn vị (chữ số tận cùng) "
            "của tổng S = 1^K + 2^K + 3^K + ... + N^K. Vì N và K đều có thể lên tới một triệu nên "
            "không thể tính thẳng từng lũy thừa khổng lồ, nhưng tận dụng chu kỳ 10 chữ số tận cùng "
            "sẽ ra kết quả ngay lập tức!"
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. Tính chữ số tận cùng của tổng 1^K + 2^K + ... + N^K."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một chữ số duy nhất (0..9) là chữ số tận cùng của tổng.",
        "constraints": "1 <= N <= 10^6; 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, K <= 100.",
            "Subtest 2 (60%): 1 <= N, K <= 10^6.",
        ],
        "examples": [
            {
                "input": "3 2",
                "explanation": (
                    "Tổng bình phương 1^2 + 2^2 + 3^2 bằng 1 + 4 + 9 = 14. "
                    "Chữ số hàng đơn vị của 14 là 4 nên đáp án là 4."
                ),
            },
            {
                "input": "5 3",
                "explanation": (
                    "Các lập phương từ 1 đến 5 có chữ số tận cùng lần lượt là 1, 8, 7, 4 và 5. "
                    "Cộng lại được 25 nên chữ số tận cùng là 5."
                ),
            },
        ],
        "steps": [
            "Nhận xét chữ số tận cùng của x^K chỉ phụ thuộc vào r = x % 10, nên giá trị x^K % 10 lặp tuần hoàn theo chu kỳ 10 trên x.",
            "Tính sẵn mảng c[r] = pow(r, K, 10) cho r = 0..9 và tổng cả chu kỳ 10 số là tong10 = sum(c).",
            "Chia N thành q = N // 10 chu kỳ đầy đủ cộng phần dư d = N % 10: đáp án là (q * tong10 + sum(c[1..d])) % 10.",
        ],
        "solution": (
            "# Chữ số tận cùng của x^K lặp theo chu kỳ 10 trên x; tính O(1) bằng pow(r, K, 10)\n"
            "n, k = map(int, input().split())\n"
            "c = [0] * 10\n"
            "for r in range(10):\n"
            "    c[r] = pow(r, k, 10)\n"
            "tong10 = sum(c)\n"
            "q = n // 10\n"
            "rem = n % 10\n"
            "kq = (q * tong10) % 10\n"
            "for r in range(1, rem + 1):\n"
            "    kq = (kq + c[r]) % 10\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 2", 1),
            ("5 3", 1),
            ("1 100", 1),
            ("10 1", 1),
            ("99 99", 2),
            ("1000 4", 2),
            ("1000000 1000000", 2),
            ("999999 999999", 2),
            ("123456 654321", 2),
            ("777777 3", 2),
        ],
    },

    # 12. CK099
    {
        "id": "CK099",
        "title": "Độ dài phần bất thường và chu kỳ của phân số thập phân",
        "filename": "CHUKYPHANSOTHAP.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Khi học đổi phân số A / B (0 < A < B) sang số thập phân ở Trường Tiểu học Huỳnh Ngọc Huệ "
            "Huệ, nhiều bạn rất thích thú thấy phần thập phân sau dấu phẩy gồm hai đoạn: một đoạn đầu "
            "không lặp lại (có độ dài P >= 0) và tiếp theo là một chu kỳ lặp vô hạn (có độ dài L >= 0; "
            "nếu phân số chia hết hữu hạn thì L = 0). Ví dụ 1 / 6 = 0.1(6) có P = 1 và L = 1. Hãy tìm "
            "hai độ dài P và L của phân số A / B."
        ),
        "requirement": (
            "Cho phân số A / B (1 <= A < B <= 5 000). Xác định độ dài phần thập phân đứng trước chu "
            "kỳ và độ dài chu kỳ lặp của A / B (nếu là số thập phân hữu hạn thì chu kỳ bằng 0)."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách (A < B).",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là độ dài phần không lặp và độ dài chu kỳ lặp.",
        "constraints": "1 <= A < B <= 5 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A < B <= 100.",
            "Subtest 2 (60%): 1 <= A < B <= 5 000.",
        ],
        "examples": [
            {
                "input": "1 6",
                "explanation": (
                    "Thực hiện phép chia 1 / 6 = 0.1(6) gồm 1 chữ số 1 đứng trước chu kỳ và chu kỳ (6) dài 1 chữ số. "
                    "Kết quả in ra là 1 1."
                ),
            },
            {
                "input": "1 7",
                "explanation": (
                    "Phân số 1 / 7 = 0.(142857) lặp ngay sau dấu phẩy nên phần không lặp dài 0 và chu kỳ dài 6. "
                    "Chương trình in 0 6."
                ),
            },
        ],
        "steps": [
            "Đọc A, B và mô phỏng phép chia dài: đặt số dư hiện tại rem = A % B, vị trí pos = 0 và mảng da_thay gồm B phần tử bằng -1.",
            "Trong khi rem != 0 và da_thay[rem] == -1: đánh dấu da_thay[rem] = pos, nhân rem = (rem * 10) % B và tăng pos thêm 1.",
            "Nếu dừng vì rem == 0 thì số thập phân hữu hạn với P = pos, L = 0; ngược lại chu kỳ bắt đầu tại P = da_thay[rem] với độ dài L = pos - da_thay[rem].",
        ],
        "solution": (
            "# Mô phỏng phép chia dài ghi nhớ vị trí xuất hiện đầu tiên của từng số dư\n"
            "a, b = map(int, input().split())\n"
            "rem = a % b\n"
            "da_thay = [-1] * b\n"
            "pos = 0\n"
            "while rem != 0 and da_thay[rem] == -1:\n"
            "    da_thay[rem] = pos\n"
            "    rem = (rem * 10) % b\n"
            "    pos += 1\n"
            "if rem == 0:\n"
            "    print(pos, 0)\n"
            "else:\n"
            "    print(da_thay[rem], pos - da_thay[rem])"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 6", 1),
            ("1 7", 1),
            ("3 8", 1),
            ("5 12", 1),
            ("1 97", 2),
            ("7 600", 2),
            ("1 4999", 2),
            ("123 4000", 2),
            ("25 4998", 2),
            ("1 3500", 2),
        ],
    },

    # 13. CK100
    {
        "id": "CK100",
        "title": "Khoảng cách và hướng của robot lặp K lần chuỗi lệnh",
        "filename": "ROBOT4HUONGLAP.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Một chú robot lập trình đặt tại gốc tọa độ (0, 0) hướng về phía Bắc (mã hướng 0; quay "
            "phải lần lượt sang Đông = 1, Nam = 2, Tây = 3). Robot nhận một chuỗi lệnh mẫu S gồm "
            "'F' (đi thẳng 1 bước theo hướng hiện tại), 'L' (quay trái 90 độ) và 'R' (quay phải 90 độ), "
            "rồi thực hiện lặp lại trọn vẹn chuỗi lệnh S đúng K lần liên tiếp. Sau cả K lần, khoảng "
            "cách Manhattan |x| + |y| từ gốc đến robot và mã hướng cuối cùng của robot là bao nhiêu?"
        ),
        "requirement": (
            "Cho chuỗi lệnh S ('F','L','R') và số lần lặp K. Robot bắt đầu tại (0, 0) hướng 0 (Bắc). "
            "Sau khi chạy S đúng K lần, in ra khoảng cách |x| + |y| và hướng cuối (0..3)."
        ),
        "inputDesc": "Dòng đầu chứa chuỗi lệnh S. Dòng thứ hai chứa số nguyên dương K.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là |x| + |y| và mã hướng cuối cùng (0..3).",
        "constraints": "1 <= |S| <= 1 000; 1 <= K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100; 1 <= K <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 1 000; 1 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "FR\n3",
                "explanation": (
                    "Lần 1 đi Bắc đến (0, 1) quay Đông (1); lần 2 đi Đông đến (1, 1) quay Nam (2); lần 3 đi Nam đến (1, 0) quay Tây (3). "
                    "Khoảng cách Manhattan là |1| + |0| = 1 và hướng cuối là 3, in 1 3."
                ),
            },
            {
                "input": "FFLFFR\n2",
                "explanation": (
                    "Mỗi lần thực hiện đưa robot sang (-2, 2) và hướng quay về lại Bắc (0) như ban đầu. "
                    "Sau 2 lần robot ở (-4, 4) với khoảng cách 8 và hướng 0, kết quả là 8 0."
                ),
            },
        ],
        "steps": [
            "Nhận xét hướng của robot chỉ có 4 trạng thái (0..3), nên sau tối đa 4 lần chạy liên tiếp chuỗi S thì hướng luôn quay trở về đúng hướng Bắc (0) ban đầu.",
            "Mô phỏng trọn vẹn 4 lần chạy S để ghi lại tọa độ và hướng sau 1, 2, 3, 4 lần là (x4, y4) ứng với mỗi chu kỳ 4 lần.",
            "Với K bất kỳ, đặt q = K // 4 và r = K % 4: tọa độ cuối bằng (q * x4 + xr, q * y4 + yr) và hướng cuối bằng hướng sau r lần; tính |x| + |y| rồi in ra.",
        ],
        "solution": (
            "# Mỗi 4 lần chạy S hướng luôn quay về Bắc; tính sẵn 4 bước rồi nhân K // 4\n"
            "s = input().strip()\n"
            "k = int(input())\n"
            "dx = [0, 1, 0, -1]\n"
            "dy = [1, 0, -1, 0]\n"
            "x = 0\n"
            "y = 0\n"
            "h = 0\n"
            "luu_x = [0]\n"
            "luu_y = [0]\n"
            "luu_h = [0]\n"
            "for _ in range(4):\n"
            "    for ch in s:\n"
            "        if ch == 'F':\n"
            "            x += dx[h]\n"
            "            y += dy[h]\n"
            "        elif ch == 'R':\n"
            "            h = (h + 1) % 4\n"
            "        else:\n"
            "            h = (h + 3) % 4\n"
            "    luu_x.append(x)\n"
            "    luu_y.append(y)\n"
            "    luu_h.append(h)\n"
            "q = k // 4\n"
            "r = k % 4\n"
            "fx = q * luu_x[4] + luu_x[r]\n"
            "fy = q * luu_y[4] + luu_y[r]\n"
            "print(abs(fx) + abs(fy), luu_h[r])"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("FR\n3", 1),
            ("FFLFFR\n2", 1),
            ("FL\n4", 1),
            ("FFF\n5", 1),
            ("FFRFLLF\n1000", 2),
            ("F" * 500 + "R\n99999", 2),
            ("FFLR" * 200 + "\n100000", 2),
            ("FRFLLFFR\n54321", 2),
            ("LFRFFRFL\n100000", 2),
            ("F" * 1000 + "\n100000", 2),
        ],
    },

    # 14. CK101
    {
        "id": "CK101",
        "title": "Thời điểm đầu tiên hai đèn nhấp nháy lệch pha cùng bật",
        "filename": "HAIDENLECHPHA.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Cổng chào lễ hội ánh sáng ở phường An Hải lắp hai dải đèn nhấp nháy lệch pha nhau. "
            "Dải đèn thứ nhất bật sáng vào giây R1 rồi lặp lại đều đặn sau mỗi A giây (R1, R1 + A, "
            "R1 + 2A, ...). Dải đèn thứ hai bật sáng vào giây R2 rồi lặp lại đều đặn sau mỗi B giây "
            "(R2, R2 + B, R2 + 2B, ...). Hãy tìm thời điểm t >= 0 nhỏ nhất mà cả hai dải đèn cùng "
            "bật sáng một lúc; nếu chúng không bao giờ cùng bật thì in KHONG."
        ),
        "requirement": (
            "Cho bốn số nguyên A, R1, B, R2 (0 <= R1 < A, 0 <= R2 < B). Tìm số nguyên t >= 0 nhỏ "
            "nhất thỏa mãn t % A == R1 và t % B == R2; nếu không tồn tại thì in KHONG."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên A, R1, B, R2 cách nhau bởi dấu cách.",
        "outputDesc": "In ra số nguyên t nhỏ nhất thỏa mãn, hoặc KHONG nếu vô nghiệm.",
        "constraints": "1 <= A, B <= 10^4; 0 <= R1 < A; 0 <= R2 < B.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 200.",
            "Subtest 2 (60%): 1 <= A, B <= 10^4.",
        ],
        "examples": [
            {
                "input": "6 2 8 6",
                "explanation": (
                    "Đèn 1 bật tại các giây 2, 8, 14, 20 và tiếp tục cộng 6, còn đèn 2 bật tại 6, 14, 22 và tiếp tục cộng 8. "
                    "Thời điểm đầu tiên hai dãy trùng nhau là giây 14 nên in 14."
                ),
            },
            {
                "input": "6 1 4 2",
                "explanation": (
                    "Đèn 1 luôn bật vào giây lẻ (6k + 1) còn đèn 2 luôn bật vào giây chẵn (4m + 2). "
                    "Vì chẵn lẻ khác nhau nên hai đèn không bao giờ cùng bật, in KHONG."
                ),
            },
        ],
        "steps": [
            "Đặt t = R1 + k * A và kiểm tra điều kiện cần: tồn tại nghiệm khi và chỉ khi |R1 - R2| chia hết cho g = gcd(A, B).",
            "Nếu |R1 - R2| % g != 0 thì kết luận vô nghiệm và in KHONG ngay.",
            "Nếu có nghiệm thì nghiệm nhỏ nhất luôn nằm trong đoạn k từ 0 đến (B // g) - 1; duyệt k trong phạm vi đó (tối đa 10^4 bước) đến khi (R1 + k * A) % B == R2 rồi in t.",
        ],
        "solution": (
            "# Kiểm tra điều kiện gcd(A, B) | (R1 - R2) rồi duyệt k trong [0, B // g - 1]\n"
            "a, r1, b, r2 = map(int, input().split())\n"
            "x, y = a, b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "if abs(r1 - r2) % x != 0:\n"
            "    print('KHONG')\n"
            "else:\n"
            "    gioi = b // x\n"
            "    for k in range(gioi):\n"
            "        t = r1 + k * a\n"
            "        if t % b == r2:\n"
            "            print(t)\n"
            "            break"
        ),
        "starterCode": (
            "a, r1, b, r2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 2 8 6", 1),
            ("6 1 4 2", 1),
            ("5 0 7 0", 1),
            ("12 5 18 11", 1),
            ("97 50 101 30", 2),
            ("9973 1234 9967 5678", 2),
            ("10000 9999 9998 9997", 2),
            ("10000 1 10000 2", 2),
            ("7200 15 4800 15", 2),
            ("8192 3 6144 5", 2),
        ],
    },

    # 15. CK102
    {
        "id": "CK102",
        "title": "Tổng đoạn lớn [P, Q] và số lần đạt đỉnh trên dãy chu kỳ L",
        "filename": "TONGDOANDAYCHUKY.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trạm điện mặt trời tại phường Liên Chiểu phát công suất theo một lịch mẫu tuần hoàn "
            "gồm L khung giờ: a_1, a_2, ..., a_L (đơn vị watt) rồi cứ lặp lại chu kỳ L khung giờ ấy "
            "mãi mãi (đánh số khung giờ từ 1 trở đi). Gọi M là công suất cao nhất trong L khung giờ "
            "mẫu đó. Kỹ sư muốn biết trong khoảng từ khung giờ P đến khung giờ Q (lên tới 10^12), "
            "tổng điện năng phát ra là bao nhiêu và có bao nhiêu khung giờ đạt mức đỉnh M?"
        ),
        "requirement": (
            "Cho dãy chu kỳ độ dài L gồm a_1..a_L lặp vô hạn (đánh số từ 1) và đoạn [P, Q]. Đặt "
            "M = max(a_1..a_L); tính tổng các phần tử trên [P, Q] và số lần giá trị M xuất hiện trên [P, Q]."
        ),
        "inputDesc": "Dòng đầu chứa ba số nguyên dương L, P, Q. Dòng thứ hai chứa L số nguyên dương a_1..a_L.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng đoạn [P, Q] và số lần đạt đỉnh M trong [P, Q].",
        "constraints": "1 <= L <= 10^5; 1 <= P <= Q <= 10^12; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= 1 000; 1 <= P <= Q <= 10^4.",
            "Subtest 2 (60%): 1 <= L <= 10^5; 1 <= P <= Q <= 10^12.",
        ],
        "examples": [
            {
                "input": "4 3 10\n2 5 3 5",
                "explanation": (
                    "Mức đỉnh trong chu kỳ là M = 5; đoạn từ vị trí 3 đến 10 gồm 3, 5, 2, 5, 3, 5, 2, 5 có tổng bằng 30. "
                    "Trong 8 phần tử đó giá trị 5 xuất hiện 4 lần nên in 30 4."
                ),
            },
            {
                "input": "3 5 8\n10 20 30",
                "explanation": (
                    "Các phần tử ở vị trí 5, 6, 7 và 8 tương ứng với 20, 30, 10 và 20, có tổng bằng 80. "
                    "Mức đỉnh 30 xuất hiện đúng 1 lần tại vị trí 6 nên kết quả là 80 1."
                ),
            },
        ],
        "steps": [
            "Tìm đỉnh M = max(A) và dựng hai mảng cộng dồn trên 1 chu kỳ L: pref_s[i] lưu tổng i phần tử đầu và pref_m[i] lưu số lần M xuất hiện trong i phần tử đầu.",
            "Với mọi mốc X, tổng X phần tử đầu là (X // L) * pref_s[L] + pref_s[X % L], và số lần đạt đỉnh M là (X // L) * pref_m[L] + pref_m[X % L].",
            "Trừ kết quả tại Q cho kết quả tại P - 1 để nhận cặp đáp án trên [P, Q] trong O(L).",
        ],
        "solution": (
            "# Dựng hai mảng cộng dồn tổng và số lần đạt đỉnh M trên 1 chu kỳ mẫu L\n"
            "l, p, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "mx = max(a)\n"
            "ps = [0] * (l + 1)\n"
            "pm = [0] * (l + 1)\n"
            "for i in range(l):\n"
            "    ps[i + 1] = ps[i] + a[i]\n"
            "    pm[i + 1] = pm[i] + (1 if a[i] == mx else 0)\n"
            "p1 = p - 1\n"
            "tong = ((q // l) * ps[l] + ps[q % l]) - ((p1 // l) * ps[l] + ps[p1 % l])\n"
            "dem = ((q // l) * pm[l] + pm[q % l]) - ((p1 // l) * pm[l] + pm[p1 % l])\n"
            "print(tong, dem)"
        ),
        "starterCode": (
            "l, p, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 3 10\n2 5 3 5", 1),
            ("3 5 8\n10 20 30", 1),
            ("1 1 100\n7", 1),
            ("5 2 4\n1 2 3 4 5", 1),
            ("100 1 1000000000000\n" + " ".join(str(i + 1) for i in range(100)), 2),
            ("1000 12345 987654321012\n" + " ".join(["1000000000"] * 1000), 2),
            ("10000 500000000000 1000000000000\n" + " ".join(str((i * 17) % 1000 + 1) for i in range(10000)), 2),
            ("50000 999999900000 1000000000000\n" + " ".join(str((i % 50) * 1000000 + 1) for i in range(50000)), 2),
            ("100000 1 1000000000000\n" + " ".join(["999999999"] * 100000), 2),
            ("100000 123456789 987654321098\n" + " ".join(str(i + 1) for i in range(100000)), 2),
        ],
    },

    # 16. CK103
    {
        "id": "CK103",
        "title": "Chữ số tận cùng của A^N và tổng chữ số tận cùng từ A^1 đến A^N",
        "filename": "TONGCHUSOCUOIMUK.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong buổi học về tính tuần hoàn của phép lũy thừa tại phường Hòa Xuân, học sinh khảo "
            "sát chữ số tận cùng của các lũy thừa liên tiếp A^1, A^2, A^3, ..., A^N với A và N đều "
            "rất lớn (lên tới 10^12). Các em cần tìm đồng thời hai giá trị: chữ số tận cùng của A^N "
            "và tổng tất cả các chữ số tận cùng của A^1, A^2, ..., A^N. Hãy tìm nhanh cặp số này."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và N. Tính d_N = (A^N) % 10 và tổng S = sum_{k=1..N} ((A^k) % 10)."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là chữ số tận cùng của A^N và tổng các chữ số tận cùng từ A^1 đến A^N.",
        "constraints": "2 <= A <= 10^12; 1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A <= 1 000; 1 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= A <= 10^12; 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "2 6",
                "explanation": (
                    "Chữ số tận cùng của 2^1..2^6 lần lượt là 2, 4, 8, 6, 2 và 4. "
                    "Số cuối cùng là 4 và tổng 6 chữ số tận cùng bằng 2 + 4 + 8 + 6 + 2 + 4 = 26, in 4 26."
                ),
            },
            {
                "input": "3 5",
                "explanation": (
                    "Chữ số tận cùng của 3^1..3^5 là 3, 9, 7, 1 và 3. "
                    "Chữ số tận cùng của 3^5 là 3 và tổng bằng 3 + 9 + 7 + 1 + 3 = 23 nên in 3 23."
                ),
            },
        ],
        "steps": [
            "Đặt d = A % 10; xây danh sách chu kỳ cyc các chữ số tận cùng bằng cách nhân lặp cur = (cur * d) % 10 cho tới khi quay lại chữ số đầu d (độ dài L của cyc luôn là 1, 2 hoặc 4).",
            "Chữ số tận cùng của A^N nằm tại vị trí (N - 1) % L trong danh sách cyc.",
            "Tổng N chữ số tận cùng đầu tiên bằng (N // L) * sum(cyc) + sum(cyc[:N % L]) tính trong O(1).",
        ],
        "solution": (
            "# Dựng chu kỳ chữ số tận cùng của A^k (độ dài tối đa 4) rồi tính tổng trong O(1)\n"
            "a, n = map(int, input().split())\n"
            "d = a % 10\n"
            "cyc = [d]\n"
            "cur = (d * d) % 10\n"
            "while cur != d:\n"
            "    cyc.append(cur)\n"
            "    cur = (cur * d) % 10\n"
            "l = len(cyc)\n"
            "cuoi = cyc[(n - 1) % l]\n"
            "tong = (n // l) * sum(cyc) + sum(cyc[:n % l])\n"
            "print(cuoi, tong)"
        ),
        "starterCode": (
            "a, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 6", 1),
            ("3 5", 1),
            ("5 10", 1),
            ("10 7", 1),
            ("7 1000", 2),
            ("999999999999 1000000000000", 2),
            ("123456789017 987654321013", 2),
            ("1000000000000 1000000000000", 2),
            ("888888888888 777777777777", 2),
            ("444444444444 999999999999", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM THOI-GIAN (7 bài: TG096 - TG102)
    # ------------------------------------------------------------------

    # 17. TG096
    {
        "id": "TG096",
        "title": "Tính tuổi tròn và số ngày còn lại tới sinh nhật kế tiếp",
        "filename": "TUOIVASINHNHAT.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Phần mềm quản lý học sinh Trường Tiểu học Huỳnh Ngọc Huệ lưu ngày sinh (d1, m1, y1) "
            "của mỗi bạn nhỏ (không có bạn nào sinh ngày 29/2). Tại ngày hiện tại (d2, m2, y2) với "
            "y2 > y1, chương trình cần hiển thị tuổi tròn hiện tại của bạn (chỉ cộng đủ tuổi khi đã "
            "đến hoặc qua ngày sinh nhật trong năm y2) và số ngày còn phải chờ từ hôm nay đến đúng "
            "ngày sinh nhật gần nhất tiếp theo (nếu đúng hôm nay là sinh nhật thì chờ 0 ngày)."
        ),
        "requirement": (
            "Cho ngày sinh (d1, m1, y1) (không phải 29/2) và ngày hiện tại (d2, m2, y2) với y1 < y2. "
            "Tính tuổi tròn hiện tại và số ngày từ hiện tại tới sinh nhật gần nhất (>= 0)."
        ),
        "inputDesc": "Dòng đầu chứa d1, m1, y1. Dòng thứ hai chứa d2, m2, y2.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tuổi tròn và số ngày còn lại đến sinh nhật.",
        "constraints": "1950 <= y1 < y2 <= 2050; cả hai ngày đều hợp lệ và (d1, m1) != (29, 2).",
        "subtests": [
            "Subtest 1 (40%): Năm hiện tại không phải năm nhuận.",
            "Subtest 2 (60%): 1950 <= y1 < y2 <= 2050 bất kỳ (có tính năm nhuận).",
        ],
        "examples": [
            {
                "input": "15 5 2016\n10 5 2026",
                "explanation": (
                    "Ngày 10/5/2026 chưa đến sinh nhật 15/5 nên tuổi tròn là 2026 - 2016 - 1 = 9 tuổi. "
                    "Còn đúng 5 ngày nữa là tới sinh nhật 15/5/2026, in 9 5."
                ),
            },
            {
                "input": "20 1 2015\n25 12 2026",
                "explanation": (
                    "Đã qua sinh nhật trong năm 2026 nên bạn tròn 11 tuổi. "
                    "Từ 25/12/2026 đến 20/1/2027 còn 6 ngày cuối tháng 12 cộng 20 ngày tháng 1 bằng 26 ngày, in 11 26."
                ),
            },
        ],
        "steps": [
            "Tính tuổi tròn: nếu (m2, d2) >= (m1, d1) thì tuổi = y2 - y1, ngược lại tuổi = y2 - y1 - 1.",
            "Xác định ngày sinh nhật gần nhất: nếu (m2, d2) <= (m1, d1) thì đích là (d1, m1, y2), ngược lại đích là (d1, m1, y2 + 1).",
            "Đếm số ngày bước từ (d2, m2, y2) sang ngày đích bằng cách tăng từng ngày (hoặc tính thứ tự ngày trong năm có xét năm nhuận) rồi in tuổi và số ngày chờ.",
        ],
        "solution": (
            "# Xác định tuổi tròn rồi đếm số ngày từ hiện tại tới sinh nhật kế tiếp\n"
            "d1, m1, y1 = map(int, input().split())\n"
            "d2, m2, y2 = map(int, input().split())\n"
            "if (m2, d2) >= (m1, d1):\n"
            "    tuoi = y2 - y1\n"
            "else:\n"
            "    tuoi = y2 - y1 - 1\n"
            "if (m2, d2) <= (m1, d1):\n"
            "    ty = y2\n"
            "else:\n"
            "    ty = y2 + 1\n"
            "cd, cm, cy = d2, m2, y2\n"
            "cho = 0\n"
            "while (cd, cm, cy) != (d1, m1, ty):\n"
            "    cho += 1\n"
            "    nhuan = (cy % 400 == 0) or (cy % 4 == 0 and cy % 100 != 0)\n"
            "    if cm == 2:\n"
            "        mx = 29 if nhuan else 28\n"
            "    elif cm in (4, 6, 9, 11):\n"
            "        mx = 30\n"
            "    else:\n"
            "        mx = 31\n"
            "    cd += 1\n"
            "    if cd > mx:\n"
            "        cd = 1\n"
            "        cm += 1\n"
            "        if cm > 12:\n"
            "            cm = 1\n"
            "            cy += 1\n"
            "print(tuoi, cho)"
        ),
        "starterCode": (
            "d1, m1, y1 = map(int, input().split())\n"
            "d2, m2, y2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("15 5 2016\n10 5 2026", 1),
            ("20 1 2015\n25 12 2026", 1),
            ("1 6 2017\n1 6 2026", 1),
            ("30 11 2018\n1 1 2025", 1),
            ("1 3 2016\n28 2 2024", 2),
            ("1 3 2016\n28 2 2025", 2),
            ("28 2 2010\n1 3 2023", 2),
            ("15 8 1950\n14 8 2050", 2),
            ("31 12 2000\n1 1 2024", 2),
            ("2 1 2015\n29 2 2024", 2),
        ],
    },

    # 18. TG097
    {
        "id": "TG097",
        "title": "Lịch học cố định Thứ Hai, Thứ Tư, Thứ Sáu cho buổi thứ K",
        "filename": "LICHHOCHAI46.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Câu lạc bộ lập trình Python tại phường Thanh Khê mở khóa ôn luyện kéo dài K buổi học, "
            "lịch cố định 3 buổi mỗi tuần vào Thứ Hai, Thứ Tư và Thứ Sáu. Khóa học khai giảng buổi "
            "đầu tiên đúng vào Thứ Hai (gọi là ngày thứ 1 của lịch trình). Em hãy cho biết buổi học "
            "thứ K diễn ra vào ngày thứ mấy kể từ ngày khai giảng và rơi vào thứ mấy trong tuần "
            "(ghi số 2 cho Thứ Hai, 4 cho Thứ Tư và 6 cho Thứ Sáu)?"
        ),
        "requirement": (
            "Khóa học gồm K buổi học vào Thứ Hai, Thứ Tư, Thứ Sáu hàng tuần, buổi 1 là ngày thứ 1 "
            "(Thứ Hai). Tìm ngày thứ mấy của buổi K và thứ tương ứng (2, 4 hoặc 6)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương K.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số thứ tự ngày của buổi K và thứ trong tuần (2, 4 hoặc 6).",
        "constraints": "1 <= K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 100.",
            "Subtest 2 (60%): 1 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Tuần 1 học ngày 1 (Thứ 2), ngày 3 (Thứ 4), ngày 5 (Thứ 6). "
                    "Tuần 2 học buổi 4 vào ngày 8 (Thứ 2) và buổi 5 vào ngày 10 (Thứ 4), in 10 4."
                ),
            },
            {
                "input": "3",
                "explanation": (
                    "Buổi thứ 3 chính là buổi Thứ Sáu của tuần đầu tiên, tức ngày thứ 5. "
                    "Chương trình in 5 6."
                ),
            },
        ],
        "steps": [
            "Mỗi tuần 7 ngày có đúng 3 buổi học ở độ lệch ngày (0, 2, 4) ứng với các thứ (2, 4, 6).",
            "Tính số tuần trọn vẹn trước buổi K là tuan = (K - 1) // 3 và vị trí buổi trong tuần r = (K - 1) % 3.",
            "Ngày của buổi K bằng tuan * 7 + 1 + 2 * r, và thứ tương ứng là 2 + 2 * r.",
        ],
        "solution": (
            "# Mỗi chu kỳ tuần 7 ngày chứa đúng 3 buổi ở Thứ 2 (+0), Thứ 4 (+2), Thứ 6 (+4)\n"
            "k = int(input())\n"
            "tuan = (k - 1) // 3\n"
            "r = (k - 1) % 3\n"
            "ngay = tuan * 7 + 1 + 2 * r\n"
            "thu = 2 + 2 * r\n"
            "print(ngay, thu)"
        ),
        "starterCode": (
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("3", 1),
            ("1", 1),
            ("4", 1),
            ("100", 2),
            ("300", 2),
            ("1000", 2),
            ("50000", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },

    # 19. TG098
    {
        "id": "TG098",
        "title": "Thời gian trùng nhau và tổng thời gian sử dụng hai khung giờ",
        "filename": "GIAOHOPKHUNGGIO.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Hai câu lạc bộ Tin học và Robotics tại Trường Tiểu học Huỳnh Ngọc Huệ cùng đăng ký "
            "lịch dùng phòng máy trong cùng một ngày: câu lạc bộ thứ nhất đăng ký từ h1:m1 đến h2:m2, "
            "câu lạc bộ thứ hai đăng ký từ h3:m3 đến h4:m4 (giờ kết thúc luôn muộn hơn giờ bắt đầu). "
            "Thầy phụ trách phòng máy cần biết hai khung giờ này bị trùng nhau bao nhiêu phút và "
            "tổng số phút phòng máy được sử dụng bởi ít nhất một câu lạc bộ là bao nhiêu?"
        ),
        "requirement": (
            "Cho hai khung giờ [h1:m1, h2:m2] và [h3:m3, h4:m4] trong cùng một ngày. Tính độ dài "
            "phần giao (phút trùng) và độ dài phần hợp (tổng số phút được sử dụng)."
        ),
        "inputDesc": "Dòng 1: bốn số h1, m1, h2, m2. Dòng 2: bốn số h3, m3, h4, m4.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số phút trùng nhau và tổng số phút sử dụng.",
        "constraints": "0 <= h <= 23; 0 <= m <= 59; mốc kết thúc > mốc bắt đầu của từng khung giờ.",
        "subtests": [
            "Subtest 1 (40%): Hai khung giờ luôn giao nhau.",
            "Subtest 2 (60%): Hai khung giờ bất kỳ (có thể tách rời, chạm biên hoặc lồng nhau).",
        ],
        "examples": [
            {
                "input": "8 0 10 30\n9 15 11 0",
                "explanation": (
                    "Khung 1 dài 150 phút (480..630) và khung 2 dài 105 phút (555..660). "
                    "Phần trùng từ 09:15 đến 10:30 dài 75 phút nên tổng sử dụng là 150 + 105 - 75 = 180 phút, in 75 180."
                ),
            },
            {
                "input": "7 30 9 0\n9 30 11 15",
                "explanation": (
                    "Khung 1 kết thúc lúc 09:00 trước khi khung 2 bắt đầu lúc 09:30 nên phần trùng là 0 phút. "
                    "Tổng thời gian sử dụng bằng 90 + 105 = 195 phút, kết quả là 0 195."
                ),
            },
        ],
        "steps": [
            "Quy đổi cả bốn mốc thời gian sang phút tính từ 00:00: s1, e1 và s2, e2.",
            "Tính độ dài phần giao giao = max(0, min(e1, e2) - max(s1, s2)).",
            "Tính độ dài phần hợp hop = (e1 - s1) + (e2 - s2) - giao rồi in giao và hop.",
        ],
        "solution": (
            "# Đổi các mốc giờ sang số phút rồi tính giao và hợp của hai đoạn thời gian\n"
            "h1, m1, h2, m2 = map(int, input().split())\n"
            "h3, m3, h4, m4 = map(int, input().split())\n"
            "s1 = h1 * 60 + m1\n"
            "e1 = h2 * 60 + m2\n"
            "s2 = h3 * 60 + m3\n"
            "e2 = h4 * 60 + m4\n"
            "giao = min(e1, e2) - max(s1, s2)\n"
            "if giao < 0:\n"
            "    giao = 0\n"
            "hop = (e1 - s1) + (e2 - s2) - giao\n"
            "print(giao, hop)"
        ),
        "starterCode": (
            "h1, m1, h2, m2 = map(int, input().split())\n"
            "h3, m3, h4, m4 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 0 10 30\n9 15 11 0", 1),
            ("7 0 12 0\n8 0 10 0", 1),
            ("14 0 16 0\n14 0 16 0", 1),
            ("13 10 15 45\n15 0 17 20", 1),
            ("7 30 9 0\n9 30 11 15", 2),
            ("8 0 10 0\n10 0 12 0", 2),
            ("0 0 23 59\n12 0 13 0", 2),
            ("18 0 20 0\n6 0 8 0", 2),
            ("9 5 9 55\n9 50 10 10", 2),
            ("0 1 12 0\n11 59 23 59", 2),
        ],
    },

    # 20. TG099
    {
        "id": "TG099",
        "title": "Tìm ngày thứ T lần thứ K trong tháng của lịch dương",
        "filename": "NGAYTHUKTRONGTHANG.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhiều ngày lễ và sự kiện lớn được quy định theo thứ trong tuần của một tháng, chẳng "
            "hạn 'Chủ Nhật thứ 2 của tháng 5' hay 'Thứ Bảy thứ 3 của tháng 11'. Cho biết năm Y, "
            "tháng M, thứ W của ngày mùng 1 tháng đó (2 là Thứ Hai, tăng dần đến 7 là Thứ Bảy và 8 là Chủ Nhật), cùng "
            "thứ mục tiêu T (2..8) và số lần K (1..5). Hãy tìm ngày trong tháng ứng với ngày thứ T "
            "lần thứ K đó (nếu tháng không có đủ K lần thì in 0)."
        ),
        "requirement": (
            "Cho Y, M, W (thứ của ngày 1/M/Y), thứ T (2..8) và K (1..5). Tìm ngày trong tháng M năm "
            "Y là ngày thứ T xuất hiện lần thứ K; nếu vượt quá số ngày trong tháng thì in 0."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên dương Y, M, W, T, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra ngày trong tháng tìm được, hoặc 0 nếu không tồn tại.",
        "constraints": "1900 <= Y <= 2500; 1 <= M <= 12; 2 <= W, T <= 8; 1 <= K <= 5.",
        "subtests": [
            "Subtest 1 (40%): Tháng có 31 ngày (M in {1,3,5,7,8,10,12}).",
            "Subtest 2 (60%): Mọi tháng 1..12 (có xét tháng 2 năm nhuận/không nhuận).",
        ],
        "examples": [
            {
                "input": "2026 5 6 8 2",
                "explanation": (
                    "Ngày 1/5/2026 là Thứ Sáu (W = 6) nên Chủ Nhật (T = 8) đầu tiên là ngày 3/5. "
                    "Cộng thêm 7 ngày ta được Chủ Nhật thứ 2 là ngày 10/5, in 10."
                ),
            },
            {
                "input": "2026 7 4 2 4",
                "explanation": (
                    "Ngày 1/7/2026 là Thứ Tư (W = 4) nên Thứ Hai (T = 2) đầu tiên rơi vào ngày 1 + 5 = 6/7. "
                    "Thứ Hai lần thứ 4 là ngày 6 + 3 × 7 = 27/7 nên kết quả là 27."
                ),
            },
        ],
        "steps": [
            "Xác định số ngày tối đa max_d của tháng M trong năm Y (có kiểm tra năm nhuận cho tháng 2).",
            "Tính khoảng cách từ thứ W của ngày 1 đến ngày thứ T đầu tiên trong tháng: chenh = (T - W) % 7, nên lần thứ 1 là ngày 1 + chenh.",
            "Lần thứ K là ngày ngay = 1 + chenh + (K - 1) * 7; nếu ngay <= max_d thì in ngay, ngược lại in 0.",
        ],
        "solution": (
            "# Tính ngày thứ T đầu tiên trong tháng rồi cộng (K - 1) * 7 và kiểm tra biên tháng\n"
            "y, m, w, t, k = map(int, input().split())\n"
            "nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "if m == 2:\n"
            "    max_d = 29 if nhuan else 28\n"
            "elif m in (4, 6, 9, 11):\n"
            "    max_d = 30\n"
            "else:\n"
            "    max_d = 31\n"
            "dau = 1 + (t - w) % 7\n"
            "ngay = dau + (k - 1) * 7\n"
            "if ngay <= max_d:\n"
            "    print(ngay)\n"
            "else:\n"
            "    print(0)"
        ),
        "starterCode": (
            "y, m, w, t, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2026 5 6 8 2", 1),
            ("2026 7 4 2 4", 1),
            ("2026 1 5 5 5", 1),
            ("2026 3 8 7 5", 1),
            ("2024 2 5 5 5", 2),
            ("2025 2 7 7 5", 2),
            ("1900 2 5 5 5", 2),
            ("2000 2 3 3 5", 2),
            ("2026 4 4 6 5", 2),
            ("2400 2 3 4 5", 2),
        ],
    },

    # 21. TG100
    {
        "id": "TG100",
        "title": "Thời điểm đồng hồ đối xứng gần nhất tiếp theo",
        "filename": "THOIDIEMDOIXUNGSAP.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Chiếc đồng hồ điện tử 24 giờ trên bàn học của Bảo Ngọc hiển thị theo dạng HH:MM "
            "(từ 00:00 đến 23:59). Cô bé rất thích săn những 'khoảnh khắc đối xứng', tức khi đọc "
            "bốn chữ số HHMM từ trái sang phải giống hệt từ phải sang trái như 02:20, 13:31 hay "
            "23:32. Biết hiện tại đồng hồ đang chỉ H giờ M phút, hỏi sau ít nhất bao nhiêu phút "
            "(tối thiểu 1 phút) sẽ xuất hiện khoảnh khắc đối xứng tiếp theo và đó là mấy giờ?"
        ),
        "requirement": (
            "Cho giờ H và phút M (0 <= H <= 23, 0 <= M <= 59). Tìm thời điểm đối xứng HH:MM gần "
            "nhất xảy ra sau ít nhất 1 phút (có thể qua 00:00 sang hôm sau) và số phút phải chờ, in 'HH:MM X'."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên H và M cách nhau bởi dấu cách.",
        "outputDesc": "In ra chuỗi 'HH:MM X' gồm thời điểm đối xứng tiếp theo và số phút chờ X.",
        "constraints": "0 <= H <= 23; 0 <= M <= 59.",
        "subtests": [
            "Subtest 1 (40%): Thời điểm đối xứng tiếp theo nằm trong cùng ngày.",
            "Subtest 2 (60%): Mọi thời điểm 00:00..23:59 (bao gồm vượt qua nửa đêm).",
        ],
        "examples": [
            {
                "input": "12 21",
                "explanation": (
                    "Mặc dù 12:21 đang đối xứng nhưng cần tìm thời điểm tiếp theo sau ít nhất 1 phút. "
                    "Thời điểm đối xứng kế tiếp là 13:31, cách 12:21 đúng 70 phút nên in 13:31 70."
                ),
            },
            {
                "input": "23 40",
                "explanation": (
                    "Sau 23:40 không còn mốc đối xứng nào trong ngày (23:32 đã qua) nên mốc gần nhất là 00:00 hôm sau. "
                    "Số phút phải chờ là 20 phút, kết quả là 00:00 20."
                ),
            },
        ],
        "steps": [
            "Đổi thời điểm hiện tại sang số phút trong ngày t = H * 60 + M.",
            "Lặp tăng cho = 1, 2, ...: tính thời điểm thử cur = (t + cho) % 1440, tách hh = cur // 60 và mm = cur % 60.",
            "Kiểm tra điều kiện đối xứng hh // 10 == mm % 10 và hh % 10 == mm // 10; ngay khi khớp thì in f'{hh:02d}:{mm:02d} {cho}' và dừng.",
        ],
        "solution": (
            "# Tiến từng phút theo modulo 1440 cho tới khi gặp thời điểm đối xứng HH:MM\n"
            "h, m = map(int, input().split())\n"
            "t = h * 60 + m\n"
            "cho = 0\n"
            "while True:\n"
            "    cho += 1\n"
            "    cur = (t + cho) % 1440\n"
            "    hh = cur // 60\n"
            "    mm = cur % 60\n"
            "    if hh // 10 == mm % 10 and hh % 10 == mm // 10:\n"
            "        print(f'{hh:02d}:{mm:02d} {cho}')\n"
            "        break"
        ),
        "starterCode": (
            "h, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12 21", 1),
            ("0 0", 1),
            ("5 50", 1),
            ("15 51", 1),
            ("23 40", 2),
            ("23 32", 2),
            ("19 59", 2),
            ("6 0", 2),
            ("23 59", 2),
            ("10 0", 2),
        ],
    },

    # 22. TG101
    {
        "id": "TG101",
        "title": "Đếm số ngày làm việc trong dự án kéo dài N ngày",
        "filename": "SONGAYLAMVIECLON.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Một chương trình bảo vệ môi trường biển kéo dài đúng N ngày liên tiếp, bắt đầu từ ngày "
            "đầu tiên rơi vào thứ W (quy ước 2 là Thứ Hai, tăng dần đến 7 là Thứ Bảy và 8 là Chủ Nhật). "
            "Đội tình nguyện làm việc đều đặn từ Thứ Hai đến Thứ Sáu hàng tuần và nghỉ hai ngày cuối "
            "tuần (Thứ Bảy, Chủ Nhật). Với N có thể lên tới 10^12 trong mô hình tính toán dài hạn, "
            "có tất cả bao nhiêu ngày làm việc trong suốt N ngày đó?"
        ),
        "requirement": (
            "Cho số ngày N và thứ W (2..8) của ngày đầu tiên. Đếm số ngày rơi vào Thứ Hai..Thứ Sáu "
            "(2..6) trong N ngày liên tiếp."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và W cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng số ngày làm việc.",
        "constraints": "1 <= N <= 10^12; 2 <= W <= 8.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "10 6",
                "explanation": (
                    "Bắt đầu từ Thứ Sáu (W = 6), 10 ngày gồm 1 tuần đầy đủ (5 ngày làm) cộng thêm 3 ngày đầu của tuần mới: Thứ Sáu (làm), Thứ Bảy (nghỉ), Chủ Nhật (nghỉ). "
                    "Tổng cộng có 5 + 1 = 6 ngày làm việc."
                ),
            },
            {
                "input": "9 7",
                "explanation": (
                    "Bắt đầu từ Thứ Bảy (W = 7), 9 ngày gồm 1 tuần đầy đủ (5 ngày làm) cộng thêm 2 ngày cuối là Thứ Bảy và Chủ Nhật (đều nghỉ). "
                    "Tổng số ngày làm việc là 5."
                ),
            },
        ],
        "steps": [
            "Mỗi tuần 7 ngày liên tiếp bất kỳ luôn có chính xác 5 ngày làm việc và 2 ngày nghỉ.",
            "Chia N thành q = N // 7 tuần trọn vẹn (đóng góp q * 5 ngày làm việc) và r = N % 7 ngày dư.",
            "Duyệt r ngày dư bắt đầu từ thứ W (xoay vòng 2..8): nếu thứ <= 6 thì cộng thêm 1 ngày làm việc.",
        ],
        "solution": (
            "# Cộng 5 ngày cho mỗi tuần trọn vẹn và duyệt tối đa 6 ngày dư trong O(1)\n"
            "n, w = map(int, input().split())\n"
            "lam = (n // 7) * 5\n"
            "r = n % 7\n"
            "thu = w\n"
            "for _ in range(r):\n"
            "    if thu <= 6:\n"
            "        lam += 1\n"
            "    thu += 1\n"
            "    if thu > 8:\n"
            "        thu = 2\n"
            "print(lam)"
        ),
        "starterCode": (
            "n, w = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 6", 1),
            ("9 7", 1),
            ("1 8", 1),
            ("7 2", 1),
            ("100 5", 2),
            ("10000 3", 2),
            ("1000000000000 2", 2),
            ("1000000000000 7", 2),
            ("987654321012 8", 2),
            ("999999999999 4", 2),
        ],
    },

    # 23. TG102
    {
        "id": "TG102",
        "title": "Tổng số giây hoạt động và nghỉ bảo trì theo chu kỳ",
        "filename": "GIAYCHAYNGHIMAY.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Hệ thống máy bơm tưới tự động tại công viên phường Cẩm Lệ hoạt động theo lịch tuần "
            "hoàn bắt đầu từ giây thứ 1: máy chạy liên tục trong A giây, sau đó tự ngắt để nghỉ "
            "làm mát trong B giây, rồi lại tiếp tục chạy A giây và nghỉ B giây. Trong khoảng thời "
            "gian từ giây 1 đến hết giây T (có thể lên tới 10^12), ban quản lý muốn biết máy bơm "
            "đã chạy tổng cộng bao nhiêu giây và nghỉ làm mát bao nhiêu giây?"
        ),
        "requirement": (
            "Cho A, B và T. Trong chu kỳ lặp (A giây chạy, B giây nghỉ), tính tổng số giây chạy và "
            "tổng số giây nghỉ trong T giây đầu tiên."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, T cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng số giây chạy và tổng số giây nghỉ.",
        "constraints": "1 <= A, B <= 10^9; 1 <= T <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1 000; 1 <= T <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B <= 10^9; 1 <= T <= 10^12.",
        ],
        "examples": [
            {
                "input": "10 5 38",
                "explanation": (
                    "Một chu kỳ dài 15 giây (10 chạy, 5 nghỉ); trong 38 giây có 2 chu kỳ trọn vẹn (20 chạy, 10 nghỉ) và dư 8 giây. "
                    "Vì 8 <= 10 nên cả 8 giây dư máy đều chạy, tổng cộng 28 giây chạy và 10 giây nghỉ, in 28 10."
                ),
            },
            {
                "input": "6 4 28",
                "explanation": (
                    "Chu kỳ dài 10 giây; trong 28 giây có 2 chu kỳ trọn (12 chạy, 8 nghỉ) và dư 8 giây gồm 6 giây chạy, 2 giây nghỉ. "
                    "Tổng cộng 18 giây chạy và 10 giây nghỉ, kết quả là 18 10."
                ),
            },
        ],
        "steps": [
            "Tính độ dài một chu kỳ C = A + B, số chu kỳ trọn vẹn q = T // C và phần dư r = T % C.",
            "Số giây chạy trong phần dư là min(r, A), nên tổng giây chạy = q * A + min(r, A).",
            "Tổng giây nghỉ chính bằng T - tổng giây chạy; in cả hai kết quả trong O(1).",
        ],
        "solution": (
            "# Chia T cho chu kỳ A + B rồi phân bổ phần dư vào chạy (tối đa A) và nghỉ\n"
            "a, b, t = map(int, input().split())\n"
            "c = a + b\n"
            "q = t // c\n"
            "r = t % c\n"
            "chay = q * a + (r if r < a else a)\n"
            "nghi = t - chay\n"
            "print(chay, nghi)"
        ),
        "starterCode": (
            "a, b, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 5 38", 1),
            ("6 4 28", 1),
            ("20 10 5", 1),
            ("7 3 10", 1),
            ("100 50 100000", 2),
            ("1 1 1000000000000", 2),
            ("1000000000 1000000000 1000000000000", 2),
            ("999999999 1 1000000000000", 2),
            ("123456789 987654321 999999999999", 2),
            ("500000000 300000000 700000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM DEM-TO-HOP (7 bài: DT096 - DT102)
    # ------------------------------------------------------------------

    # 24. DT096
    {
        "id": "DT096",
        "title": "Đếm số thực đơn hợp lệ sau khi loại K cặp không hợp vị",
        "filename": "CHONSUATANLOAI.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Bếp ăn bán trú Trường Tiểu học Huỳnh Ngọc Huệ chuẩn bị A món mặn chính, B món canh "
            "và C loại nước tráng miệng. Mỗi thực đơn tiêu chuẩn gồm đúng 1 món mặn, 1 món canh và "
            "1 loại nước tráng miệng. Tuy nhiên, chuyên gia dinh dưỡng khuyến cáo có đúng K cặp "
            "(món mặn, nước tráng miệng) đôi một khác nhau không nên dùng chung trong cùng bữa. "
            "Hỏi bếp ăn có tất cả bao nhiêu cách ghép thực đơn hợp lệ?"
        ),
        "requirement": (
            "Cho A, B, C và K (0 <= K <= A * C). Tính số bộ ba (món chính, món canh, nước uống) "
            "không chứa bất kỳ cặp nào trong K cặp (món chính, nước uống) bị loại."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên A, B, C, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số thực đơn hợp lệ.",
        "constraints": "1 <= A, B, C <= 1 000; 0 <= K <= 1 000 000 (và K <= A * C).",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 30; 0 <= K <= 900.",
            "Subtest 2 (60%): 1 <= A, B, C <= 1 000; 0 <= K <= 1 000 000.",
        ],
        "examples": [
            {
                "input": "3 2 4 2",
                "explanation": (
                    "Tổng số cặp (món chính, nước) là 3 × 4 = 12 cặp; loại đi 2 cặp kỵ nhau còn 10 cặp hợp lệ. "
                    "Mỗi cặp kết hợp với 2 món canh tạo thành 10 × 2 = 20 thực đơn."
                ),
            },
            {
                "input": "5 4 3 0",
                "explanation": (
                    "Không có cặp nào bị loại (K = 0) nên áp dụng quy tắc nhân: 5 × 4 × 3 = 60 thực đơn."
                ),
            },
        ],
        "steps": [
            "Tính số cặp (món chính, nước tráng miệng) hợp lệ bằng A * C - K.",
            "Do việc chọn món canh độc lập với quy định loại trừ, mỗi cặp hợp lệ có B cách chọn món canh.",
            "Nhân (A * C - K) với B và in kết quả.",
        ],
        "solution": (
            "# Áp dụng quy tắc nhân sau khi trừ đi K cặp (món chính, nước uống) bị loại\n"
            "a, b, c, k = map(int, input().split())\n"
            "print((a * c - k) * b)"
        ),
        "starterCode": (
            "a, b, c, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 2 4 2", 1),
            ("5 4 3 0", 1),
            ("2 5 2 4", 1),
            ("10 10 10 25", 1),
            ("100 100 100 500", 2),
            ("500 500 500 12345", 2),
            ("1000 1000 1000 0", 2),
            ("1000 1000 1000 999999", 2),
            ("999 888 777 100000", 2),
            ("1000 1 1000 500000", 2),
        ],
    },

    # 25. DT097
    {
        "id": "DT097",
        "title": "Số đường chéo và số tam giác của đa giác lồi N đỉnh",
        "filename": "DUONGCHEOTAMGIAC.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong bài tập hình học tổ hợp của câu lạc bộ phường Hòa Khánh, cô giáo vẽ một đa giác "
            "lồi có đúng N đỉnh (N >= 4). Hai đỉnh không kề nhau nối lại tạo thành một đường chéo "
            "của đa giác; ba đỉnh bất kỳ trong N đỉnh luôn không thẳng hàng nên tạo thành một tam "
            "giác. Cô yêu cầu học sinh tính đồng thời tổng số đường chéo và tổng số tam giác có thể "
            "tạo ra từ N đỉnh của đa giác lồi này."
        ),
        "requirement": (
            "Cho số đỉnh N của một đa giác lồi (N >= 4). Tính số đường chéo N*(N-3)//2 và số tam "
            "giác tạo từ 3 đỉnh bất kỳ N*(N-1)*(N-2)//6."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số đường chéo và số tam giác.",
        "constraints": "4 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 4 <= N <= 100.",
            "Subtest 2 (60%): 4 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Ngũ giác lồi có 5 × 2 / 2 = 5 đường chéo tạo thành hình ngôi sao. "
                    "Số cách chọn 3 đỉnh từ 5 đỉnh là 5 × 4 × 3 / 6 = 10 tam giác, in 5 10."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Lục giác lồi có 6 × 3 / 2 = 9 đường chéo và 6 × 5 × 4 / 6 = 20 tam giác. "
                    "Kết quả là 9 20."
                ),
            },
        ],
        "steps": [
            "Đọc số đỉnh N của đa giác lồi.",
            "Tính số đường chéo theo công thức cheo = N * (N - 3) // 2 (tổng số đoạn nối 2 đỉnh trừ đi N cạnh viền).",
            "Tính số tam giác theo tổ hợp chập 3 của N: tam_giac = N * (N - 1) * (N - 2) // 6 rồi in ra.",
        ],
        "solution": (
            "# Áp dụng công thức tổ hợp cho số đường chéo và số tam giác của đa giác lồi N đỉnh\n"
            "n = int(input())\n"
            "cheo = n * (n - 3) // 2\n"
            "tam_giac = n * (n - 1) * (n - 2) // 6\n"
            "print(cheo, tam_giac)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("6", 1),
            ("4", 1),
            ("10", 1),
            ("100", 2),
            ("1000", 2),
            ("10000", 2),
            ("50000", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },

    # 26. DT098
    {
        "id": "DT098",
        "title": "Đếm cặp số trong dãy có tích chia hết cho 12",
        "filename": "CAPTICHCHIAHET6.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong hội thi trò chơi toán học phường Liên Chiểu, trên màn hình hiện ra một dãy N số "
            "nguyên dương a_1, a_2, ..., a_N. Người chơi được thưởng điểm cho mỗi cặp hai vị trí "
            "khác nhau (i, j) với 1 <= i < j <= N sao cho tích a_i × a_j chia hết cho 12 (tức đồng "
            "thời có ít nhất hai thừa số 2 và ít nhất một thừa số 3). Với N lên tới 10^5, em hãy "
            "phân nhóm các phần tử theo số mũ của 2 và 3 để đếm nhanh tổng số cặp hợp lệ."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương. Đếm số cặp chỉ số (i, j) với 1 <= i < j <= N sao cho "
            "(a_i * a_j) % 12 == 0."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra một số nguyên duy nhất là số cặp có tích chia hết cho 12.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n4 3 6 2 12",
                "explanation": (
                    "Các cặp có tích chia hết cho 12 gồm (4, 3), (4, 6), (4, 12), (3, 12), (6, 2), (6, 12) và (2, 12). "
                    "Tất cả có đúng 7 cặp hợp lệ."
                ),
            },
            {
                "input": "4\n2 6 6 5",
                "explanation": (
                    "Mỗi số 6 góp một thừa số 2 và một thừa số 3 nên ghép hai số 6 với nhau được 36 chia hết 12, "
                    "còn ghép số 2 với từng số 6 cũng được 12 chia hết 12, tổng cộng 3 cặp."
                ),
            },
        ],
        "steps": [
            "Với mỗi số x trong mảng, xác định hai chỉ số đặc trưng: v2 = số thừa số 2 tối đa là 2 (0, 1 hoặc 2) và v3 = số thừa số 3 tối đa là 1 (0 hoặc 1).",
            "Đếm tần suất 6 trạng thái trong mảng g gồm 6 phần tử ứng với mã trạng thái code = v2 * 2 + v3 (0..5).",
            "Duyệt mọi cặp trạng thái (u, w) với 0 <= u <= w <= 5: nếu tổng v2 >= 2 và tổng v3 >= 1 thì cộng g[u]*(g[u]-1)//2 (khi u == w) hoặc g[u]*g[w] (khi u < w).",
        ],
        "solution": (
            "# Phân 6 trạng thái theo (min(2, v_2(x)), min(1, v_3(x))) rồi ghép cặp trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "g = [0] * 6\n"
            "for x in a:\n"
            "    v2 = 0\n"
            "    if x % 4 == 0:\n"
            "        v2 = 2\n"
            "    elif x % 2 == 0:\n"
            "        v2 = 1\n"
            "    v3 = 1 if x % 3 == 0 else 0\n"
            "    g[v2 * 2 + v3] += 1\n"
            "kq = 0\n"
            "for u in range(6):\n"
            "    u2, u3 = u // 2, u % 2\n"
            "    for w in range(u, 6):\n"
            "        w2, w3 = w // 2, w % 2\n"
            "        if u2 + w2 >= 2 and u3 + w3 >= 1:\n"
            "            if u == w:\n"
            "                kq += g[u] * (g[u] - 1) // 2\n"
            "            else:\n"
            "                kq += g[u] * g[w]\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n4 3 6 2 12", 1),
            ("4\n2 6 6 5", 1),
            ("4\n1 5 7 11", 1),
            ("3\n12 24 36", 1),
            ("1000\n" + " ".join(str(i + 1) for i in range(1000)), 2),
            ("10000\n" + " ".join(["6"] * 10000), 2),
            ("50000\n" + " ".join(["4"] * 25000 + ["3"] * 25000), 2),
            ("100000\n" + " ".join(str((i % 12) + 1) for i in range(100000)), 2),
            ("80000\n" + " ".join(["5"] * 79999 + ["12"]), 2),
            ("100000\n" + " ".join(["12"] * 50000 + ["1"] * 50000), 2),
        ],
    },

    # 27. DT099
    {
        "id": "DT099",
        "title": "Đếm xâu nhị phân độ dài N không có hai số 1 đứng kề",
        "filename": "XAUNHIPHANKHONG11.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Để tránh chói mắt khi thiết kế dãy N bóng đèn trang trí trên sân khấu trường học, "
            "nhóm kỹ thuật quy định không được bật sáng hai bóng đèn đứng liền kề nhau cùng một "
            "lúc (bóng tắt ký hiệu 0, bóng bật ký hiệu 1). Chẳng hạn với N = 3 bóng, các trạng thái "
            "hợp lệ là 000, 001, 010, 100 và 101. Hãy đếm tổng số cách bật tắt hợp lệ cho N bóng "
            "đèn, lấy phần dư khi chia cho 1 000 000 007."
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số xâu nhị phân độ dài N không chứa chuỗi con '11', lấy "
            "phần dư khi chia cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số lượng xâu nhị phân hợp lệ sau khi chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 30.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Với 3 bóng đèn, có đúng 5 cấu hình không có hai bóng sáng liền nhau là 000, 001, 010, 100 và 101. "
                    "Do đó kết quả là 5."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Số cấu hình kết thúc bằng 0 là 5 (nối 0 vào 5 cấu hình dài 3) và kết thúc bằng 1 là 3 (nối 01 vào 3 cấu hình dài 2). "
                    "Tổng cộng có 5 + 3 = 8 cấu hình hợp lệ."
                ),
            },
        ],
        "steps": [
            "Gọi end0 là số cấu hình dài i kết thúc bằng 0 và end1 là số cấu hình dài i kết thúc bằng 1 (khởi tạo cho i = 1: end0 = 1, end1 = 1).",
            "Khi nối thêm bóng thứ i + 1: bóng mới là 0 nối được sau cả 0 lẫn 1 nên new0 = (end0 + end1) % MOD; bóng mới là 1 chỉ nối được sau 0 nên new1 = end0.",
            "Lặp N - 1 bước rồi in (end0 + end1) % (10^9 + 7).",
        ],
        "solution": (
            "# Quy hoạch động hai trạng thái (kết thúc bằng 0 và kết thúc bằng 1) trong O(N)\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "e0 = 1\n"
            "e1 = 1\n"
            "for _ in range(n - 1):\n"
            "    e0, e1 = (e0 + e1) % mod, e0\n"
            "print((e0 + e1) % mod)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("4", 1),
            ("1", 1),
            ("10", 1),
            ("30", 2),
            ("100", 2),
            ("1000", 2),
            ("10000", 2),
            ("50000", 2),
            ("100000", 2),
        ],
    },

    # 28. DT100
    {
        "id": "DT100",
        "title": "Đếm bộ ba phần tử trong dãy có tổng chia hết cho 3",
        "filename": "BOBATONGCHIAHET3.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi thi ghép đội ở hội trại phường Sơn Trà, có N chiếc thẻ mang các số nguyên "
            "dương lớn a_1, a_2, ..., a_N (lên tới 10^9). Một nhóm gồm ba chiếc thẻ ở ba vị trí "
            "1 <= i < j < k <= N được chọn làm bộ thẻ thưởng nếu tổng ba số ghi trên đó chia hết "
            "cho 3. Với N lên tới 10^5, em hãy đếm nhanh tổng số bộ ba thẻ thưởng có thể tạo ra."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương. Đếm số bộ ba chỉ số (i, j, k) thỏa mãn 1 <= i < j < k <= N "
            "và (a_i + a_j + a_k) % 3 == 0."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra một số nguyên duy nhất là số bộ ba có tổng chia hết cho 3.",
        "constraints": "3 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5\n1 2 3 4 6",
                "explanation": (
                    "Phân theo số dư chia 3: dư 0 có {3, 6} (2 số), dư 1 có {1, 4} (2 số), dư 2 có {2} (1 số). "
                    "Chỉ ghép được bộ (dư 0, dư 1, dư 2) với số cách 2 × 2 × 1 = 4 bộ."
                ),
            },
            {
                "input": "6\n3 6 9 1 4 7",
                "explanation": (
                    "Có 3 số chia hết cho 3 (3, 6, 9) tạo C(3, 3) = 1 bộ, và 3 số dư 1 (1, 4, 7) tạo C(3, 3) = 1 bộ. "
                    "Không có số nào dư 2 nên tổng cộng có 1 + 1 = 2 bộ ba."
                ),
            },
        ],
        "steps": [
            "Đếm số phần tử của mảng A rơi vào ba nhóm số dư khi chia cho 3 là c0 (dư 0), c1 (dư 1) và c2 (dư 2).",
            "Tổng ba số chia hết cho 3 chỉ xảy ra theo đúng 4 tổ hợp số dư: (0, 0, 0), (1, 1, 1), (2, 2, 2) và (0, 1, 2).",
            "Áp dụng công thức tổ hợp C(c0, 3) + C(c1, 3) + C(c2, 3) + c0 * c1 * c2 trong O(N).",
        ],
        "solution": (
            "# Đếm số lượng mỗi số dư modulo 3 rồi cộng 4 trường hợp tổ hợp trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "c0 = 0\n"
            "c1 = 0\n"
            "c2 = 0\n"
            "for x in a:\n"
            "    r = x % 3\n"
            "    if r == 0:\n"
            "        c0 += 1\n"
            "    elif r == 1:\n"
            "        c1 += 1\n"
            "    else:\n"
            "        c2 += 1\n"
            "kq = c0 * (c0 - 1) * (c0 - 2) // 6 + c1 * (c1 - 1) * (c1 - 2) // 6 + c2 * (c2 - 1) * (c2 - 2) // 6 + c0 * c1 * c2\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n1 2 3 4 6", 1),
            ("6\n3 6 9 1 4 7", 1),
            ("3\n1 1 2", 1),
            ("4\n3 3 3 3", 1),
            ("500\n" + " ".join(str(i + 1) for i in range(500)), 2),
            ("10000\n" + " ".join(["999999999"] * 10000), 2),
            ("50000\n" + " ".join(str((i * 12345) % 1000000000 + 1) for i in range(50000)), 2),
            ("100000\n" + " ".join(["1000000000", "999999999", "999999998"] * 33333 + ["3"]), 2),
            ("80000\n" + " ".join(["1"] * 40000 + ["2"] * 40000), 2),
            ("100000\n" + " ".join(["3"] * 100000), 2),
        ],
    },

    # 29. DT101
    {
        "id": "DT101",
        "title": "Đếm bộ ba số tăng dần trong 1..N lập thành cấp số cộng",
        "filename": "BOBACAPSOCONGN.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên một đường kẻ đánh số các mốc từ 1 đến N (N có thể lên tới 10^9), nhóm học sinh "
            "Trường Tiểu học Huỳnh Ngọc Huệ chọn ba mốc khác nhau theo thứ tự tăng dần a < b < c "
            "sao cho mốc ở giữa b nằm chính giữa hai mốc a và c, tức là ba số (a, b, c) lập thành "
            "một cấp số cộng (b - a = c - b). Hỏi trên đoạn từ 1 đến N có tất cả bao nhiêu bộ ba "
            "cấp số cộng như vậy?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 3). Đếm số bộ ba số nguyên (a, b, c) thỏa mãn "
            "1 <= a < b < c <= N và a + c = 2 * b."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên duy nhất là số bộ ba cấp số cộng trong 1..N.",
        "constraints": "3 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 1 000.",
            "Subtest 2 (60%): 3 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Các bộ ba tăng dần lập thành cấp số cộng trong 1..5 gồm (1, 2, 3), (2, 3, 4), (3, 4, 5) và (1, 3, 5). "
                    "Có tất cả 4 bộ ba thỏa mãn."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Ngoài 4 bộ trong 1..5 còn có thêm (4, 5, 6) và (2, 4, 6). "
                    "Tổng cộng có 6 bộ ba hợp lệ."
                ),
            },
        ],
        "steps": [
            "Nhận xét từ a + c = 2 * b suy ra (a + c) phải là số chẵn (tức a và c cùng chẵn hoặc cùng lẻ), và mỗi cặp (a, c) như vậy xác định duy nhất một số nguyên b = (a + c) // 2 nằm giữa a và c.",
            "Đếm số lượng số chẵn trong 1..N là chan = N // 2 và số lượng số lẻ là le = (N + 1) // 2.",
            "Kết quả chính là số cách chọn 2 số cùng chẵn cộng số cách chọn 2 số cùng lẻ: chan * (chan - 1) // 2 + le * (le - 1) // 2 trong O(1).",
        ],
        "solution": (
            "# Mỗi cặp (a, c) cùng tính chẵn lẻ trong 1..N xác định duy nhất b = (a + c) // 2\n"
            "n = int(input())\n"
            "chan = n // 2\n"
            "le = (n + 1) // 2\n"
            "print(chan * (chan - 1) // 2 + le * (le - 1) // 2)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("6", 1),
            ("3", 1),
            ("10", 1),
            ("100", 2),
            ("1000", 2),
            ("1000000", 2),
            ("999999999", 2),
            ("1000000000", 2),
            ("123456789", 2),
        ],
    },

    # 30. DT102
    {
        "id": "DT102",
        "title": "Đếm cặp tọa độ trong lưới vuông N×N có tổng không vượt quá K",
        "filename": "CAPTONGKHONGVUOTK.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên một bảng ô vuông khổng lồ gồm N hàng và N cột (đánh số hàng và cột từ 1 đến N, "
            "với N lên tới 10^9), mỗi ô tại hàng x cột y có mức năng lượng bằng x + y. Robot chỉ "
            "được phép đi vào những ô có mức năng lượng không vượt quá ngưỡng K. Với N và K đều rất "
            "lớn, hãy tính nhanh trong O(1) xem trên cả bảng N × N có bao nhiêu ô thỏa mãn x + y <= K."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. Đếm số cặp số nguyên có thứ tự (x, y) thỏa mãn "
            "1 <= x <= N, 1 <= y <= N và x + y <= K."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số cặp (x, y) thỏa mãn điều kiện.",
        "constraints": "1 <= N <= 10^9; 2 <= K <= 2 * 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 2 <= K <= 2 000.",
            "Subtest 2 (60%): 1 <= N <= 10^9; 2 <= K <= 2 * 10^9.",
        ],
        "examples": [
            {
                "input": "4 5",
                "explanation": (
                    "Với tổng x + y <= 5 trên lưới 4×4: hàng x = 1 có 4 ô (y = 1..4), x = 2 có 3 ô, x = 3 có 2 ô và x = 4 có 1 ô. "
                    "Tổng cộng có 4 + 3 + 2 + 1 = 10 ô."
                ),
            },
            {
                "input": "4 6",
                "explanation": (
                    "Toàn bộ lưới 4×4 có 16 ô, chỉ có 3 ô ở góc dưới-phải vượt quá 6 là (3, 4), (4, 3) và (4, 4). "
                    "Vì vậy số ô thỏa mãn là 16 - 3 = 13 ô."
                ),
            },
        ],
        "steps": [
            "Xét ba trường hợp vị trí của ngưỡng K so với lưới N × N:",
            "Nếu K >= 2 * N thì toàn bộ N * N ô đều thỏa mãn; nếu K <= N + 1 thì vùng thỏa mãn là một tam giác vuông góc trên-trái có kích thước t = K - 1 với số ô t * (t + 1) // 2.",
            "Nếu N + 1 < K < 2 * N thì phần không thỏa mãn ở góc dưới-phải là tam giác kích thước d = 2 * N - K, nên đáp án bằng N * N - d * (d + 1) // 2.",
        ],
        "solution": (
            "# Tính O(1) theo diện tích tam giác góc trên-trái hoặc phần bù góc dưới-phải\n"
            "n, k = map(int, input().split())\n"
            "if k >= 2 * n:\n"
            "    print(n * n)\n"
            "elif k <= n + 1:\n"
            "    t = k - 1\n"
            "    print(t * (t + 1) // 2)\n"
            "else:\n"
            "    d = 2 * n - k\n"
            "    print(n * n - d * (d + 1) // 2)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 5", 1),
            ("4 6", 1),
            ("5 2", 1),
            ("5 12", 1),
            ("1000 1500", 2),
            ("1000000 1000001", 2),
            ("1000000000 1000000000", 2),
            ("1000000000 1500000000", 2),
            ("1000000000 2000000000", 2),
            ("987654321 1234567890", 2),
        ],
    },
]
