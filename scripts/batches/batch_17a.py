# -*- coding: utf-8 -*-
"""
Đợt 17a: 28 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: so-hoc (SH104–SH110), chu-so (CS104–CS110),
xau-ky-tu (XK104–XK110), danh-sach (DL104–DL110).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM SO-HOC (7 bài: SH104 - SH110)
    # ------------------------------------------------------------------

    # 1. SH104
    {
        "id": "SH104",
        "title": "Kiểm tra số siêu nguyên tố cắt phải liên tiếp",
        "filename": "SIEUNGUYENTOKT.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Tại câu lạc bộ Toán học Trường Tiểu học Huỳnh Ngọc Huệ, cô giáo giới thiệu khái niệm "
            "số siêu nguyên tố: một số nguyên dương N được gọi là số siêu nguyên tố nếu bản thân N "
            "là số nguyên tố, và khi lần lượt cắt bỏ từng chữ số ở bên phải (N // 10, N // 100 cho "
            "tới khi chỉ còn một chữ số) thì mọi số thu được đều là số nguyên tố. Ví dụ 2393 tạo ra "
            "2393, 239, 23 và 2 đều nguyên tố. Số N trên tấm thẻ của em có phải số siêu nguyên tố không?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem N và toàn bộ các tiền tố khi liên tiếp chia nguyên "
            "cho 10 (N, N // 10, N // 100, ...) có đều là số nguyên tố hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số siêu nguyên tố, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2393",
                "explanation": (
                    "Cắt dần từ phải sang trái thu được các số 2393, 239, 23 và 2. "
                    "Cả bốn số này đều là số nguyên tố nên chương trình in YES."
                ),
            },
            {
                "input": "193",
                "explanation": (
                    "Cắt dần từ phải sang trái tạo ra 193, 19 và 1. "
                    "Mặc dù 193 và 19 đều là số nguyên tố nhưng chữ số đầu tiên 1 không phải số nguyên tố nên in NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và đặt biến cờ ok = True, bản sao x = N.",
            "Lặp trong khi x > 0: kiểm tra x có là số nguyên tố hay không (nếu x < 2 hoặc có ước từ 2 đến căn bậc hai của x thì gán ok = False và dừng).",
            "Chia nguyên x //= 10 để kiểm tra tiếp tiền tố ngắn hơn; cuối cùng in YES nếu ok vẫn đúng, ngược lại in NO.",
        ],
        "solution": (
            "# Lần lượt cắt chữ số bên phải và kiểm tra tính nguyên tố cho mọi tiền tố\n"
            "x = int(input())\n"
            "ok = True\n"
            "while x > 0:\n"
            "    if x < 2:\n"
            "        ok = False\n"
            "        break\n"
            "    if x > 2 and x % 2 == 0:\n"
            "        ok = False\n"
            "        break\n"
            "    d = 3\n"
            "    while d * d <= x:\n"
            "        if x % d == 0:\n"
            "            ok = False\n"
            "            break\n"
            "        d += 2\n"
            "    if not ok:\n"
            "        break\n"
            "    x //= 10\n"
            "if ok:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "x = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2393", 1),
            ("193", 1),
            ("73", 1),
            ("29", 1),
            ("739391", 2),
            ("739393", 2),
            ("233993", 2),
            ("373379", 2),
            ("999983", 2),
            ("23333", 2),
        ],
    },

    # 2. SH105
    {
        "id": "SH105",
        "title": "Bội chung nhỏ nhất không nhỏ hơn ngưỡng M",
        "filename": "BOICHUNGTU_M.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Xưởng đóng gói bánh kẹo phường Hải Châu muốn in một lô hộp mới có số lượng ít nhất là "
            "M chiếc để kịp giao cho các trường tiểu học. Để thuận tiện xếp vào cả hai loại thùng "
            "lớn (mỗi thùng xếp đúng A hộp) lẫn thùng nhỏ (mỗi thùng xếp đúng B hộp) mà không dư "
            "hộp nào, tổng số lượng sản xuất X phải vừa chia hết cho A, vừa chia hết cho B và thỏa "
            "mãn X >= M. Số lượng X nhỏ nhất xưởng cần sản xuất là bao nhiêu?"
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B và M. Tìm số nguyên dương X nhỏ nhất sao cho X >= M và X "
            "chia hết cho cả A lẫn B."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, M cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là giá trị X nhỏ nhất thỏa mãn.",
        "constraints": "2 <= A, B <= 10^4; 1 <= M <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A, B <= 100; 1 <= M <= 1 000.",
            "Subtest 2 (60%): 2 <= A, B <= 10^4; 1 <= M <= 10^6.",
        ],
        "examples": [
            {
                "input": "6 8 50",
                "explanation": (
                    "Bội chung nhỏ nhất của 6 và 8 là 24 nên các bội chung là 24, 48, 72, 96... "
                    "Bội chung nhỏ nhất lớn hơn hoặc bằng 50 chính là 72."
                ),
            },
            {
                "input": "12 15 60",
                "explanation": (
                    "Bội chung nhỏ nhất của 12 và 15 bằng 60. "
                    "Vì 60 vừa đúng bằng ngưỡng M = 60 nên kết quả là 60."
                ),
            },
        ],
        "steps": [
            "Tìm ước chung lớn nhất g của A và B bằng thuật toán Euclid, rồi suy ra bội chung nhỏ nhất L = (A // g) * B.",
            "Mọi số chia hết cho cả A và B đều là bội của L.",
            "Làm tròn lên M đến bội gần nhất của L theo công thức ((M + L - 1) // L) * L trong O(log max(A, B)).",
        ],
        "solution": (
            "# Tìm BCNN L của A và B rồi làm tròn lên M đến bội nhỏ nhất của L\n"
            "a, b, m = map(int, input().split())\n"
            "x, y = a, b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "l = (a // x) * b\n"
            "print(((m + l - 1) // l) * l)"
        ),
        "starterCode": (
            "a, b, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 8 50", 1),
            ("12 15 60", 1),
            ("4 9 1", 1),
            ("10 25 101", 1),
            ("997 991 500000", 2),
            ("10000 9999 1000000", 2),
            ("120 180 999999", 2),
            ("720 480 1000000", 2),
            ("3500 2800 50000", 2),
            ("9973 9967 1", 2),
        ],
    },

    # 3. SH106
    {
        "id": "SH106",
        "title": "Đếm cách tách số chẵn thành tổng hai số nguyên tố (Goldbach)",
        "filename": "GOLDBACHDEM.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong buổi chuyên đề số học tại phường Thanh Khê, thầy giáo giới thiệu giả thuyết nổi "
            "tiếng Goldbach: mọi số nguyên chẵn N lớn hơn hoặc bằng 4 đều có thể viết thành tổng "
            "của hai số nguyên tố p + q (với 2 <= p <= q). Với một số chẵn N cho trước, đội tuyển "
            "cần đếm xem có tất cả bao nhiêu cặp số nguyên tố (p, q) như vậy, đồng thời tìm giá trị "
            "số nguyên tố p nhỏ nhất xuất hiện trong các cặp đó. Hai con số này là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên chẵn N (N >= 4). Đếm số cặp số nguyên tố (p, q) thỏa mãn 2 <= p <= q và "
            "p + q = N, đồng thời tìm p nhỏ nhất."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên chẵn N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số cách tách và số nguyên tố p nhỏ nhất.",
        "constraints": "4 <= N <= 200 000 (N chẵn).",
        "subtests": [
            "Subtest 1 (40%): 4 <= N <= 2 000.",
            "Subtest 2 (60%): 4 <= N <= 200 000.",
        ],
        "examples": [
            {
                "input": "20",
                "explanation": (
                    "Số 20 tách thành tổng hai số nguyên tố theo hai cách là 3 + 17 và 7 + 13. "
                    "Có 2 cách tách và số nguyên tố p nhỏ nhất bằng 3 nên in 2 3."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Duy nhất cặp số nguyên tố (5, 7) có tổng bằng 12 (vì 1 không phải số nguyên tố). "
                    "Có 1 cách tách và số nguyên tố nhỏ hơn là 5 nên in 1 5."
                ),
            },
        ],
        "steps": [
            "Dùng sàng Eratosthenes tạo mảng nguyên tố nt[0..N] để kiểm tra số nguyên tố trong O(1).",
            "Duyệt p từ 2 đến N // 2: nếu cả nt[p] và nt[N - p] đều đúng thì tăng biến đếm dem lên 1 và ghi lại min_p = p nếu đây là cặp đầu tiên.",
            "In ra dem và min_p cách nhau bởi một dấu cách.",
        ],
        "solution": (
            "# Sàng Eratosthenes đến N rồi duyệt p <= N // 2 đếm cặp (p, N - p) cùng nguyên tố\n"
            "n = int(input())\n"
            "nt = [True] * (n + 1)\n"
            "nt[0] = False\n"
            "nt[1] = False\n"
            "i = 2\n"
            "while i * i <= n:\n"
            "    if nt[i]:\n"
            "        for j in range(i * i, n + 1, i):\n"
            "            nt[j] = False\n"
            "    i += 1\n"
            "dem = 0\n"
            "min_p = 0\n"
            "for p in range(2, n // 2 + 1):\n"
            "    if nt[p] and nt[n - p]:\n"
            "        dem += 1\n"
            "        if min_p == 0:\n"
            "            min_p = p\n"
            "print(dem, min_p)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("20", 1),
            ("12", 1),
            ("4", 1),
            ("100", 1),
            ("2000", 2),
            ("10000", 2),
            ("50000", 2),
            ("100000", 2),
            ("199998", 2),
            ("200000", 2),
        ],
    },

    # 4. SH107
    {
        "id": "SH107",
        "title": "Tổng các ước nguyên tố lớn nhất từ 2 đến N",
        "filename": "TONGUOCNGTOMAX.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Mỗi con số nguyên x lớn hơn hoặc bằng 2 đều có một 'hạt nhân chủ lực' là ước nguyên tố "
            "lớn nhất của x, ký hiệu P(x) (ví dụ P(12) = 3, P(15) = 5, P(7) = 7). Trong bài thực "
            "hành tối ưu tốc độ ở phường Hòa Khánh, nhóm học sinh cần tính tổng P(2) + P(3) + ... "
            "+ P(N) với N lên tới 100 000. Dùng sàng bội sẽ tính được toàn bộ bảng P(x) chỉ trong "
            "chớp mắt. Tổng các ước nguyên tố lớn nhất từ 2 đến N bằng bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 2). Với mỗi x từ 2 đến N, gọi P(x) là ước nguyên tố lớn "
            "nhất của x; tính tổng P(2) + P(3) + ... + P(N)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng các ước nguyên tố lớn nhất từ 2 đến N.",
        "constraints": "2 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Ước nguyên tố lớn nhất của 2, 3, 4, 5, 6 lần lượt là 2, 3, 2, 5 và 3. "
                    "Tổng của năm số này bằng 2 + 3 + 2 + 5 + 3 = 15."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Từ 2 đến 10 ta có P(2..10) = 2, 3, 2, 5, 3, 7, 2, 3 và 5. "
                    "Cộng chín giá trị này lại thu được 32."
                ),
            },
        ],
        "steps": [
            "Khởi tạo mảng lpf gồm N + 1 phần tử bằng 0 để lưu ước nguyên tố lớn nhất của từng số.",
            "Duyệt p từ 2 đến N: nếu lpf[p] == 0 thì p là số nguyên tố, ta gán lpf[m] = p cho mọi bội m = p, 2*p, 3*p, ... <= N (do duyệt p tăng dần nên giá trị gán sau cùng cho m chính là ước nguyên tố lớn nhất).",
            "Cộng tất cả các phần tử lpf[2..N] và in ra kết quả.",
        ],
        "solution": (
            "# Dùng sàng ước nguyên tố: duyệt p tăng dần và ghi đè lpf[m] = p cho mọi bội m của p\n"
            "n = int(input())\n"
            "lpf = [0] * (n + 1)\n"
            "for p in range(2, n + 1):\n"
            "    if lpf[p] == 0:\n"
            "        for m in range(p, n + 1, p):\n"
            "            lpf[m] = p\n"
            "print(sum(lpf))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6", 1),
            ("10", 1),
            ("2", 1),
            ("100", 1),
            ("1000", 2),
            ("5000", 2),
            ("20000", 2),
            ("50000", 2),
            ("99991", 2),
            ("100000", 2),
        ],
    },

    # 5. SH108
    {
        "id": "SH108",
        "title": "Tổng các số trong đoạn [L, R] chia hết cho A nhưng không chia hết cho B",
        "filename": "TONGCHIAAKHONGB.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong hệ thống phân luồng mã vé điện tử tại cảng Đà Nẵng, các mã số hợp lệ nằm trong "
            "đoạn từ L đến R (có thể lên tới 10^9). Một đợt kiểm toán cần tính tổng tất cả các mã "
            "số trong đoạn [L, R] thỏa mãn hai điều kiện: chia hết cho A nhưng không chia hết cho B. "
            "Vì đoạn [L, R] rất rộng nên không thể duyệt từng số; hãy tính tổng chính xác bằng công "
            "thức tổng cấp số cộng."
        ),
        "requirement": (
            "Cho bốn số nguyên dương L, R, A, B (L <= R). Tính tổng mọi số nguyên x trong [L, R] "
            "thỏa mãn x % A == 0 và x % B != 0."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương L, R, A, B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng các số thỏa mãn điều kiện.",
        "constraints": "1 <= L <= R <= 10^9; 2 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^4; 2 <= A, B <= 100.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^9; 2 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "1 20 3 4",
                "explanation": (
                    "Các bội của 3 trong [1, 20] là 3, 6, 9, 12, 15 và 18 (tổng 63). "
                    "Loại bỏ số 12 chia hết cho cả 3 và 4 nên còn lại 63 - 12 = 51."
                ),
            },
            {
                "input": "10 30 5 2",
                "explanation": (
                    "Các bội của 5 trong [10, 30] gồm 10, 15, 20, 25 và 30; bỏ đi các số chẵn 10, 20, 30. "
                    "Chỉ còn 15 và 25 với tổng bằng 40."
                ),
            },
        ],
        "steps": [
            "Tính bội chung nhỏ nhất M = lcm(A, B) thông qua ước chung lớn nhất gcd(A, B).",
            "Nhận xét tổng các bội của một số d trong đoạn [L, R]: đặt k1 = (L + d - 1) // d và k2 = R // d; nếu k1 <= k2 thì tổng bằng d * (k2 - k1 + 1) * (k1 + k2) // 2, ngược lại bằng 0.",
            "Lấy tổng các bội của A trong [L, R] trừ đi tổng các bội của M = lcm(A, B) trong [L, R] trong O(log max(A, B)).",
        ],
        "solution": (
            "# Lấy tổng các bội của A trong [L, R] trừ tổng các bội của BCNN(A, B) trong O(1)\n"
            "l, r, a, b = map(int, input().split())\n"
            "x, y = a, b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "m = (a // x) * b\n"
            "kq = []\n"
            "for d in (a, m):\n"
            "    k1 = (l + d - 1) // d\n"
            "    k2 = r // d\n"
            "    if k1 <= k2:\n"
            "        kq.append(d * (k2 - k1 + 1) * (k1 + k2) // 2)\n"
            "    else:\n"
            "        kq.append(0)\n"
            "print(kq[0] - kq[1])"
        ),
        "starterCode": (
            "l, r, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 20 3 4", 1),
            ("10 30 5 2", 1),
            ("1 100 6 3", 1),
            ("5 50 7 5", 1),
            ("1 10000 12 18", 2),
            ("1 1000000000 3 5", 2),
            ("500000000 1000000000 7 11", 2),
            ("123456789 987654321 999983 999979", 2),
            ("1 1000000000 1000000 500000", 2),
            ("100 1000000000 15 25", 2),
        ],
    },

    # 6. SH109
    {
        "id": "SH109",
        "title": "Đếm số nguyên dương không vượt quá N nguyên tố cùng nhau với N",
        "filename": "PHIHAMEULER.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong xưởng dệt thủ công ở phường An Hải, khung cửi có đúng N sợi dọc đánh số từ 1 đến "
            "N. Khi dệt hoa văn bước nhảy x (1 <= x <= N), hoa văn sẽ đi qua trọn vẹn tất cả N sợi "
            "mà không bị bỏ sót sợi nào khi và chỉ khi x và N nguyên tố cùng nhau (ước chung lớn "
            "nhất bằng 1). Với N có thể lớn tới 10^12 trong mô phỏng thiết kế, hãy tính số lượng "
            "bước nhảy x hợp lệ (hàm phi Euler)."
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 2). Đếm số lượng số nguyên dương x thỏa mãn 1 <= x <= N "
            "và gcd(x, N) == 1."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên duy nhất là giá trị hàm phi Euler của N.",
        "constraints": "2 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10^5.",
            "Subtest 2 (60%): 2 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Trong các số từ 1 đến 12, những số nguyên tố cùng nhau với 12 là 1, 5, 7 và 11. "
                    "Có đúng 4 số thỏa mãn (khớp công thức 12 × (1 - 1/2) × (1 - 1/3) = 4)."
                ),
            },
            {
                "input": "9",
                "explanation": (
                    "Số 9 = 3^2 chỉ có ước nguyên tố 3 nên bỏ đi 3, 6, 9, còn lại 1, 2, 4, 5, 7 và 8. "
                    "Tổng cộng có 6 số nguyên tố cùng nhau với 9."
                ),
            },
        ],
        "steps": [
            "Áp dụng công thức Euler: khởi tạo kq = N và phân tích N ra các thừa số nguyên tố phân biệt p.",
            "Mỗi khi gặp một ước nguyên tố d của phần còn lại tam (duyệt d = 2, 3, ... đến căn bậc hai của tam), chia sạch d khỏi tam và cập nhật kq = (kq // d) * (d - 1).",
            "Sau vòng lặp, nếu tam > 1 thì tam là thừa số nguyên tố cuối cùng, cập nhật thêm kq = (kq // tam) * (tam - 1) rồi in kq.",
        ],
        "solution": (
            "# Tính hàm phi Euler trong O(sqrt(N)) bằng công thức N * tích (1 - 1/p)\n"
            "n = int(input())\n"
            "kq = n\n"
            "tam = n\n"
            "d = 2\n"
            "while d * d <= tam:\n"
            "    if tam % d == 0:\n"
            "        while tam % d == 0:\n"
            "            tam //= d\n"
            "        kq = (kq // d) * (d - 1)\n"
            "    d += 1\n"
            "if tam > 1:\n"
            "    kq = (kq // tam) * (tam - 1)\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12", 1),
            ("9", 1),
            ("2", 1),
            ("100", 1),
            ("99991", 2),
            ("1000000000000", 2),
            ("999999999989", 2),
            ("720720000000", 2),
            ("549755813888", 2),
            ("123456789012", 2),
        ],
    },

    # 7. SH110
    {
        "id": "SH110",
        "title": "Tổng các ước lẻ lớn nhất của mọi số từ 1 đến N",
        "filename": "TONGUOCLEMAX1N.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Với mỗi số nguyên dương x, ta gọi f(x) là ước nguyên dương lẻ lớn nhất của x (chẳng "
            "hạn f(7) = 7, f(12) = 3, f(8) = 1). Trong đề thi thử đội tuyển Tin học phường Ngũ Hành "
            "Sơn, các bạn cần tính tổng S = f(1) + f(2) + f(3) + ... + f(N) khi N có thể lên tới "
            "10^12. Bí quyết thật gọn đẹp: tách riêng nhóm số lẻ và nhóm số chẵn để rút gọn bài toán "
            "về N // 2 sau mỗi bước!"
        ),
        "requirement": (
            "Cho số nguyên dương N. Gọi f(x) là ước nguyên dương lẻ lớn nhất của x; tính tổng "
            "f(1) + f(2) + ... + f(N)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng các ước lẻ lớn nhất từ 1 đến N.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Ước lẻ lớn nhất của 1, 2, 3, 4, 5 và 6 lần lượt là 1, 1, 3, 1, 5 và 3. "
                    "Tổng của sáu giá trị này bằng 1 + 1 + 3 + 1 + 5 + 3 = 14."
                ),
            },
            {
                "input": "7",
                "explanation": (
                    "Bảy giá trị f(1..7) lần lượt là 1, 1, 3, 1, 5, 3 và 7. "
                    "Cộng lại thu được 14 + 7 = 21."
                ),
            },
        ],
        "steps": [
            "Trong các số từ 1 đến N, có đúng k = (N + 1) // 2 số lẻ (1, 3, 5, ..., 2k - 1), và mỗi số lẻ x có f(x) = x nên tổng nhóm số lẻ đúng bằng k * k.",
            "Với mọi số chẵn 2*m (m từ 1 đến N // 2), ta luôn có f(2*m) = f(m), tức tổng nhóm số chẵn chính là bài toán tương tự cho N // 2.",
            "Lặp trong khi N > 0: tính k = (N + 1) // 2, cộng k * k vào tổng rồi gán N //= 2 trong O(log N).",
        ],
        "solution": (
            "# Tách tổng k số lẻ bằng k^2 và quy nhóm chẵn 2*m về N // 2 trong O(log N)\n"
            "n = int(input())\n"
            "tong = 0\n"
            "while n > 0:\n"
            "    k = (n + 1) // 2\n"
            "    tong += k * k\n"
            "    n //= 2\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6", 1),
            ("7", 1),
            ("1", 1),
            ("10", 1),
            ("1000", 2),
            ("1000000", 2),
            ("1000000000", 2),
            ("1000000000000", 2),
            ("999999999999", 2),
            ("123456789012", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM CHU-SO (7 bài: CS104 - CS110)
    # ------------------------------------------------------------------

    # 8. CS104
    {
        "id": "CS104",
        "title": "Kiểm tra số tự đẳng hình có bình phương kết thúc bằng chính nó",
        "filename": "SOTUDANGHINH.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong sổ tay Toán vui ở Trường Tiểu học Huỳnh Ngọc Huệ, cô giáo giới thiệu những con "
            "số 'tự soi bóng' rất kỳ lạ: khi đem số nguyên dương N bình phương lên (N × N), các chữ "
            "số tận cùng của N^2 lại trùng khớp hoàn toàn với chính số N! Ví dụ 25^2 = 625 kết thúc "
            "bằng 25, hay 76^2 = 5776 kết thúc bằng 76. Em hãy kiểm tra xem số nguyên dương N cho "
            "trước có phải số tự soi bóng hay không?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem biểu diễn thập phân của N * N có kết thúc bằng "
            "biểu diễn thập phân của N hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N^2 kết thúc bằng N, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "76",
                "explanation": (
                    "Bình phương của 76 bằng 5776, có hai chữ số tận cùng là 76 trùng hệt với số ban đầu. "
                    "Do đó chương trình in YES."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Tính 15^2 = 225, hai chữ số cuối là 25 khác với 15 nên không phải số tự đẳng hình. "
                    "Đáp án là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và chuyển N thành chuỗi s, tính bình phương sq = N * N và chuỗi sq_s = str(sq).",
            "Kiểm tra xem chuỗi sq_s có kết thúc bằng s hay không bằng phương thức sq_s.endswith(s) (hoặc so sánh sq % (10 ** len(s)) == N).",
            "In YES nếu đúng, ngược lại in NO.",
        ],
        "solution": (
            "# Kiểm tra phần đuôi của N^2 theo modulo 10^(số chữ số của N)\n"
            "n = int(input())\n"
            "mod = 10 ** len(str(n))\n"
            "if (n * n) % mod == n:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("76", 1),
            ("15", 1),
            ("5", 1),
            ("376", 1),
            ("625", 2),
            ("9376", 2),
            ("90625", 2),
            ("109376", 2),
            ("890625", 2),
            ("999999", 2),
        ],
    },

    # 9. CS105
    {
        "id": "CS105",
        "title": "Đổi chuỗi nhị phân sang thập phân và đếm bit 1, bit 0",
        "filename": "NHIPHANSANG10.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên bảng điều khiển robot lớp 5C Trường Tiểu học Huỳnh Ngọc Huệ hiển thị một chuỗi "
            "mã nhị phân S gồm các ký tự '0' và '1' (luôn bắt đầu bằng '1'). Để kiểm tra tín hiệu "
            "cảm biến, các bạn cần đổi chuỗi S sang giá trị số thập phân tương ứng, đồng thời thống "
            "kê xem trong chuỗi S có bao nhiêu chữ số '1' (đèn bật) và bao nhiêu chữ số '0' (đèn tắt). "
            "Ba giá trị cần báo cáo là bao nhiêu?"
        ),
        "requirement": (
            "Cho chuỗi nhị phân S (1 <= |S| <= 30, bắt đầu bằng '1'). Đổi S sang hệ thập phân và "
            "đếm số ký tự '1', số ký tự '0' trong S."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu nhị phân S.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách lần lượt là giá trị thập phân, số bit 1 và số bit 0.",
        "constraints": "1 <= |S| <= 30; S chỉ gồm '0' và '1' và bắt đầu bằng '1'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 10.",
            "Subtest 2 (60%): 1 <= |S| <= 30.",
        ],
        "examples": [
            {
                "input": "10110",
                "explanation": (
                    "Đổi 10110 sang hệ 10 được 16 + 0 + 4 + 2 + 0 = 22. "
                    "Trong chuỗi có 3 chữ số '1' và 2 chữ số '0' nên in 22 3 2."
                ),
            },
            {
                "input": "1111",
                "explanation": (
                    "Chuỗi 1111 ứng với 8 + 4 + 2 + 1 = 15, gồm 4 bit 1 và 0 bit 0. "
                    "Kết quả là 15 4 0."
                ),
            },
        ],
        "steps": [
            "Đọc chuỗi nhị phân S, khởi tạo val = 0, dem1 = 0 và dem0 = 0.",
            "Duyệt từng ký tự ch trong S từ trái sang phải: cập nhật val = val * 2 + (1 nếu ch == '1' ngược lại 0).",
            "Tăng dem1 nếu ch == '1' hoặc tăng dem0 nếu ch == '0'; cuối cùng in val, dem1 và dem0.",
        ],
        "solution": (
            "# Duyệt từng bit từ trái sang phải tính val = val * 2 + bit và đếm số bit 1, bit 0\n"
            "s = input().strip()\n"
            "val = 0\n"
            "b1 = 0\n"
            "b0 = 0\n"
            "for ch in s:\n"
            "    if ch == '1':\n"
            "        val = val * 2 + 1\n"
            "        b1 += 1\n"
            "    else:\n"
            "        val = val * 2\n"
            "        b0 += 1\n"
            "print(val, b1, b0)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10110", 1),
            ("1111", 1),
            ("1", 1),
            ("100000", 1),
            ("101010101010", 2),
            ("1" + "0" * 29, 2),
            ("1" * 30, 2),
            ("11001100110011001100", 2),
            ("100000000000000000000000000001", 2),
            ("1110100110101110010110101", 2),
        ],
    },

    # 10. CS106
    {
        "id": "CS106",
        "title": "Tìm chữ số xuất hiện nhiều lần nhất trong N",
        "filename": "CHUSONHIEUNHAT.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Khi kiểm tra các số hóa đơn bán hàng tại nhà sách phường Sơn Trà, Minh Thư muốn biết "
            "trong một số nguyên dương N thì chữ số nào (từ 0 đến 9) xuất hiện nhiều lần nhất và "
            "xuất hiện chính xác bao nhiêu lần. Nếu có nhiều chữ số cùng đạt số lần xuất hiện lớn "
            "nhất thì ưu tiên chọn chữ số có giá trị lớn hơn (ví dụ hòa giữa 3 và 7 thì chọn 7). "
            "Cặp kết quả chữ số và tần suất là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Tìm chữ số d (0..9) có tần suất xuất hiện lớn nhất trong N "
            "(hòa chọn d lớn hơn) và số lần xuất hiện của d."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là chữ số xuất hiện nhiều nhất và số lần xuất hiện.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 10 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "25352",
                "explanation": (
                    "Chữ số 2 xuất hiện 2 lần, chữ số 5 xuất hiện 2 lần và chữ số 3 xuất hiện 1 lần. "
                    "Do 2 và 5 hòa cùng tần suất lớn nhất bằng 2 nên chọn chữ số lớn hơn là 5, in 5 2."
                ),
            },
            {
                "input": "40040",
                "explanation": (
                    "Chữ số 0 xuất hiện 3 lần còn chữ số 4 xuất hiện 2 lần. "
                    "Chữ số xuất hiện nhiều nhất là 0 với 3 lần nên in 0 3."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng xâu chữ số s và tạo mảng dem gồm 10 phần tử bằng 0 để đếm số lần xuất hiện của mỗi chữ số 0..9.",
            "Duyệt từng ký tự ch trong s và tăng dem[int(ch)] thêm 1.",
            "Duyệt d từ 0 đến 9: cập nhật kết quả mỗi khi dem[d] >= max_cnt (dấu >= giúp tự động ưu tiên chữ số d lớn hơn khi bằng tần suất) rồi in best_d và max_cnt.",
        ],
        "solution": (
            "# Đếm tần suất 10 chữ số 0..9 rồi chọn chữ số lớn nhất có tần suất cực đại\n"
            "s = input().strip()\n"
            "dem = [0] * 10\n"
            "for ch in s:\n"
            "    dem[int(ch)] += 1\n"
            "best_d = 0\n"
            "best_c = 0\n"
            "for d in range(10):\n"
            "    if dem[d] >= best_c:\n"
            "        best_c = dem[d]\n"
            "        best_d = d\n"
            "print(best_d, best_c)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2535", 1),
            ("4004", 1),
            ("1234", 1),
            ("9999", 1),
            ("25352", 2),
            ("40040", 2),
            ("1000000", 2),
            ("987654", 2),
            ("777888", 2),
            ("515253", 2),
        ],
    },

    # 11. CS107
    {
        "id": "CS107",
        "title": "Lặp nhân các chữ số khác 0 cho đến khi còn một chữ số",
        "filename": "TICHCSCON1CS.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong trò chơi thu gọn mật mã số tại phường Cẩm Lệ, người chơi bắt đầu từ số nguyên "
            "dương N. Ở mỗi bước biến đổi (khi số hiện tại còn từ hai chữ số trở lên, tức >= 10), "
            "ta thay số đó bằng tích của tất cả các chữ số KHÁC 0 trong nó. Quá trình dừng lại ngay "
            "khi số chỉ còn đúng một chữ số (từ 1 đến 9). Em hãy tính số bước biến đổi cần thực hiện "
            "và chữ số cuối cùng thu được."
        ),
        "requirement": (
            "Cho số nguyên dương N. Khi N >= 10, lặp phép thay N bằng tích các chữ số khác 0 của N "
            "cho tới khi N < 10. In số bước lặp và chữ số cuối cùng."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số bước thực hiện và chữ số cuối cùng.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "309",
                "explanation": (
                    "Bước 1: bỏ số 0, lấy 3 × 9 = 27. Bước 2: 2 × 7 = 14. Bước 3: 1 × 4 = 4 (còn 1 chữ số). "
                    "Mất 3 bước và chữ số cuối cùng là 4 nên in 3 4."
                ),
            },
            {
                "input": "77",
                "explanation": (
                    "Bước 1: 7 × 7 = 49; bước 2: 4 × 9 = 36; bước 3: 3 × 6 = 18; bước 4: 1 × 8 = 8. "
                    "Tổng cộng mất 4 bước và thu được chữ số 8, in 4 8."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo biến đếm buoc = 0.",
            "Trong khi N >= 10: tính tich = 1, duyệt từng chữ số của N bằng phép chia lấy dư cho 10 và chỉ nhân chữ số vào tich khi chữ số đó khác 0; gán N = tich và tăng buoc thêm 1.",
            "Khi N < 10 thì dừng và in buoc cùng N.",
        ],
        "solution": (
            "# Lặp tính tích các chữ số khác 0 cho tới khi số hiện tại nhỏ hơn 10\n"
            "n = int(input())\n"
            "buoc = 0\n"
            "while n >= 10:\n"
            "    tich = 1\n"
            "    tam = n\n"
            "    while tam > 0:\n"
            "        d = tam % 10\n"
            "        if d > 0:\n"
            "            tich *= d\n"
            "        tam //= 10\n"
            "    n = tich\n"
            "    buoc += 1\n"
            "print(buoc, n)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("309", 1),
            ("77", 1),
            ("8", 1),
            ("1000", 1),
            ("999", 2),
            ("6788", 2),
            ("68889", 2),
            ("267789", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 12. CS108
    {
        "id": "CS108",
        "title": "Tìm số đối xứng khác N có khoảng cách gần N nhất",
        "filename": "DOIXUNGGANNHAT.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Mỗi tấm vé triển lãm khoa học ở phường Hải Châu đều mang một số nguyên dương N. Để "
            "tạo mã dự phòng cho tấm vé, hệ thống sẽ tìm một số nguyên dương đối xứng X (đọc xuôi "
            "ngược giống nhau) KHÁC với N sao cho độ lệch |X - N| là nhỏ nhất có thể. Nếu có hai "
            "số đối xứng cùng cách đều N thì hệ thống ưu tiên chọn số nhỏ hơn. Mã dự phòng của vé "
            "mang số N là số nào?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 10). Tìm số nguyên dương đối xứng X != N có |X - N| nhỏ "
            "nhất (nếu hòa chọn X nhỏ hơn)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương duy nhất là số đối xứng gần N nhất (khác N).",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 10 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "123",
                "explanation": (
                    "Hai số đối xứng bao quanh 123 là 121 (cách 2) và 131 (cách 8). "
                    "Số đối xứng gần 123 nhất là 121."
                ),
            },
            {
                "input": "100",
                "explanation": (
                    "Hai số đối xứng gần 100 nhất là 99 (cách 1) và 101 (cách 1). "
                    "Vì hai số cách đều 100 nên ưu tiên chọn số nhỏ hơn là 99."
                ),
            },
        ],
        "steps": [
            "Nhận xét số đối xứng gần N nhất luôn thuộc một trong 5 ứng viên: ghép đối xứng từ nửa đầu p - 1, p, p + 1 (với p là nửa đầu của N), cùng hai mốc chuyển độ dài 10^(d - 1) - 1 (như 99) và 10^d + 1 (như 1001).",
            "Tạo danh sách cả 5 ứng viên (bỏ qua ứng viên nào bằng N hoặc <= 0).",
            "So sánh |x - N| của từng ứng viên để chọn số có khoảng cách nhỏ nhất (hòa chọn số nhỏ hơn).",
        ],
        "solution": (
            "# Dựng 5 ứng viên đối xứng từ nửa đầu (p-1, p, p+1) và hai mốc biên 10^(d-1)-1, 10^d+1\n"
            "s = input().strip()\n"
            "n = int(s)\n"
            "d = len(s)\n"
            "nua = int(s[:(d + 1) // 2])\n"
            "ung_vien = [10 ** (d - 1) - 1, 10 ** d + 1]\n"
            "for p in (nua - 1, nua, nua + 1):\n"
            "    if p > 0:\n"
            "        ps = str(p)\n"
            "        if d % 2 == 1:\n"
            "            cand = int(ps + ps[:-1][::-1])\n"
            "        else:\n"
            "            cand = int(ps + ps[::-1])\n"
            "        ung_vien.append(cand)\n"
            "best = -1\n"
            "best_dist = -1\n"
            "for x in ung_vien:\n"
            "    if x == n or x <= 0:\n"
            "        continue\n"
            "    dist = abs(x - n)\n"
            "    if best == -1 or dist < best_dist or (dist == best_dist and x < best):\n"
            "        best = x\n"
            "        best_dist = dist\n"
            "print(best)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("123", 1),
            ("100", 1),
            ("10", 1),
            ("99", 1),
            ("1221", 2),
            ("10000", 2),
            ("99999", 2),
            ("543210", 2),
            ("1000000", 2),
            ("999999", 2),
        ],
    },

    # 13. CS109
    {
        "id": "CS109",
        "title": "Đếm và tính tổng các số đồng nhất chữ số trong đoạn lớn",
        "filename": "SODONGNHATDOAN.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Một số nguyên dương được gọi là số đồng nhất nếu mọi chữ số trong biểu diễn thập phân "
            "của nó đều giống hệt nhau, chẳng hạn 7, 22, 555 hay 88888. Khi rà soát dải số seri "
            "cực lớn từ L đến R (lên tới 10^12) tại nhà máy in thẻ, kỹ thuật viên muốn biết có tất "
            "cả bao nhiêu số đồng nhất nằm trong đoạn [L, R] và tổng tất cả các số đồng nhất đó "
            "bằng bao nhiêu?"
        ),
        "requirement": (
            "Cho hai số nguyên dương L <= R. Đếm số lượng và tính tổng của tất cả các số nguyên "
            "trong đoạn [L, R] mà mọi chữ số của nó đều giống nhau."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số lượng và tổng các số đồng nhất trong [L, R].",
        "constraints": "1 <= L <= R <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^4.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12.",
        ],
        "examples": [
            {
                "input": "10 100",
                "explanation": (
                    "Các số đồng nhất trong đoạn từ 10 đến 100 là 11, 22, 33, 44, 55, 66, 77, 88 và 99. "
                    "Có đúng 9 số với tổng 11 × (1 + 2 + ... + 9) = 495 nên in 9 495."
                ),
            },
            {
                "input": "50 300",
                "explanation": (
                    "Các số đồng nhất trong [50, 300] gồm 55, 66, 77, 88, 99, 111 và 222 (tổng cộng 7 số). "
                    "Tổng của bảy số này là 385 + 333 = 718, in 7 718."
                ),
            },
        ],
        "steps": [
            "Nhận xét trong đoạn [1, 10^12] chỉ có tối đa 9 * 13 = 117 số đồng nhất (9 chữ số từ 1 đến 9, mỗi chữ số lặp từ 1 đến 13 lần).",
            "Dùng hai vòng lặp ngắn: với mỗi chữ số d từ 1 đến 9, khởi tạo val = d và nhân 10 cộng d liên tiếp chừng nào val <= R.",
            "Mỗi khi val >= L thì tăng biến đếm thêm 1 và cộng val vào tổng; cuối cùng in dem và tong.",
        ],
        "solution": (
            "# Sinh trực tiếp toàn bộ các số đồng nhất <= R (tối đa ~117 số) trong O(log R)\n"
            "l, r = map(int, input().split())\n"
            "dem = 0\n"
            "tong = 0\n"
            "for d in range(1, 10):\n"
            "    val = d\n"
            "    while val <= r:\n"
            "        if val >= l:\n"
            "            dem += 1\n"
            "            tong += val\n"
            "        val = val * 10 + d\n"
            "print(dem, tong)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 100", 1),
            ("50 300", 1),
            ("1 9", 1),
            ("12 20", 1),
            ("1 10000", 2),
            ("1 1000000000000", 2),
            ("111111 999999", 2),
            ("100000000000 999999999999", 2),
            ("123456789 987654321012", 2),
            ("888888888888 888888888888", 2),
        ],
    },

    # 14. CS110
    {
        "id": "CS110",
        "title": "Tổng căn số và đếm căn số bằng K trong đoạn lớn [L, R]",
        "filename": "TONGCANSODOAN.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong toán học vui, căn số của một số nguyên dương x là chữ số duy nhất thu được "
            "khi ta cộng liên tiếp các chữ số của x cho đến khi chỉ còn đúng một chữ số (ví dụ số "
            "98 có 9 + 8 = 17, rồi 1 + 7 = 8 nên căn số của 98 là 8). Với đoạn số lớn [L, R] lên "
            "tới 10^12 và một chữ số mục tiêu K từ 1 đến 9, cô giáo đố các bạn tính đồng thời "
            "tổng căn số của mọi số từ L đến R và đếm xem có bao nhiêu số trong đoạn có căn số đúng bằng K."
        ),
        "requirement": (
            "Cho ba số nguyên dương L, R và K (L <= R, 1 <= K <= 9). Tính tổng dr(x) và đếm số lượng "
            "x trong đoạn [L, R] thỏa mãn dr(x) = K, với dr(x) = (x - 1) % 9 + 1."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương L, R và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách: tổng căn số và số lượng số có căn số bằng K trong [L, R].",
        "constraints": "1 <= L <= R <= 10^12; 1 <= K <= 9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^4; 1 <= K <= 9.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12; 1 <= K <= 9.",
        ],
        "examples": [
            {
                "input": "8 12 2",
                "explanation": (
                    "Căn số của 8, 9, 10, 11 và 12 lần lượt là 8, 9, 1, 2 và 3, có tổng bằng 23. "
                    "Trong năm số này chỉ có số 11 có căn số bằng 2 nên kết quả là 23 1."
                ),
            },
            {
                "input": "1 20 1",
                "explanation": (
                    "Hai chu kỳ đủ 1..18 có tổng căn số là 90, cộng thêm căn số của 19 (1) và 20 (2) được 93. "
                    "Các số có căn số bằng 1 là 1, 10 và 19 nên có đúng 3 số."
                ),
            },
        ],
        "steps": [
            "Nhận xét căn số của các số liên tiếp lặp lại tuần hoàn theo chu kỳ 9 là (1, 2, ..., 9) với tổng mỗi chu kỳ bằng 45 và mỗi giá trị K xuất hiện đúng 1 lần trong chu kỳ.",
            "Với tiền tố từ 1 đến X, tổng căn số là (X // 9) * 45 + (X % 9) * (X % 9 + 1) // 2, còn số lượng số có căn số bằng K là X // 9 + (1 nếu X % 9 >= K ngược lại 0).",
            "Áp dụng công thức cho R và L - 1 rồi lấy hiệu để thu được cả hai kết quả trong O(1).",
        ],
        "solution": (
            "# Căn số lặp theo chu kỳ 9: tính đồng thời tổng căn số và số lượng căn số bằng K trên [L, R]\n"
            "l, r, k = map(int, input().split())\n"
            "qr = r // 9\n"
            "rr = r % 9\n"
            "sum_r = qr * 45 + rr * (rr + 1) // 2\n"
            "cnt_r = qr + (1 if rr >= k else 0)\n"
            "a = l - 1\n"
            "qa = a // 9\n"
            "ra = a % 9\n"
            "sum_a = qa * 45 + ra * (ra + 1) // 2\n"
            "cnt_a = qa + (1 if ra >= k else 0)\n"
            "print(sum_r - sum_a, cnt_r - cnt_a)"
        ),
        "starterCode": (
            "l, r, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 12 2", 1),
            ("1 20 1", 1),
            ("9 9 9", 1),
            ("15 25 7", 1),
            ("1 10000 5", 2),
            ("1 1000000000000 9", 2),
            ("500000000000 1000000000000 4", 2),
            ("123456789012 987654321098 3", 2),
            ("999999999990 1000000000000 8", 2),
            ("7 777777777777 6", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM XAU-KY-TU (7 bài: XK104 - XK110)
    # ------------------------------------------------------------------

    # 15. XK104
    {
        "id": "XK104",
        "title": "Thống kê số từ, từ đầu cuối giống nhau và độ dài từ dài nhất",
        "filename": "THONGKETUDAUCUOI.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành soạn thảo văn bản ở Trường Tiểu học Huỳnh Ngọc Huệ, cô giáo giao "
            "một câu văn không dấu viết bằng chữ cái thường gồm nhiều từ cách nhau bởi khoảng trắng. "
            "Các em cần phân tích nhanh ba chỉ số của câu: tổng số từ trong câu, số lượng từ có chữ "
            "cái đầu tiên trùng với chữ cái cuối cùng (những từ chỉ có 1 chữ cái cũng được tính), "
            "và độ dài của từ dài nhất trong câu. Ba con số đó là bao nhiêu?"
        ),
        "requirement": (
            "Cho một dòng văn bản gồm các từ chữ cái thường. In ra tổng số từ, số từ có w[0] == w[-1] "
            "và độ dài lớn nhất trong các từ."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa câu văn bản S (luôn có ít nhất 1 từ).",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách: số từ, số từ có đầu trùng cuối và độ dài lớn nhất.",
        "constraints": "1 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "an aba level da nang a",
                "explanation": (
                    "Câu có 6 từ; ba từ có chữ cái đầu trùng chữ cái cuối là aba, level và a. "
                    "Từ dài nhất là level gồm 5 ký tự nên in 6 3 5."
                ),
            },
            {
                "input": "tin hoc tre",
                "explanation": (
                    "Câu gồm 3 từ đều dài 3 ký tự và không có từ nào trùng chữ cái đầu cuối. "
                    "Kết quả là 3 0 3."
                ),
            },
        ],
        "steps": [
            "Đọc câu S và tách thành danh sách từ bằng split().",
            "Khởi tạo dem_trung = 0 và max_len = 0.",
            "Duyệt từng từ w: tăng dem_trung nếu w[0] == w[-1] và cập nhật max_len nếu len(w) > max_len; cuối cùng in len(tu), dem_trung và max_len.",
        ],
        "solution": (
            "# Tách các từ trong câu rồi đếm từ có chữ đầu trùng chữ cuối và tìm độ dài lớn nhất\n"
            "tu = input().split()\n"
            "trung = 0\n"
            "max_len = 0\n"
            "for w in tu:\n"
            "    if w[0] == w[-1]:\n"
            "        trung += 1\n"
            "    if len(w) > max_len:\n"
            "        max_len = len(w)\n"
            "print(len(tu), trung, max_len)"
        ),
        "starterCode": (
            "tu = input().split()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("an aba level da nang a", 1),
            ("tin hoc tre", 1),
            ("radar", 1),
            ("  mot  hai  ba  ", 1),
            (" ".join(["abcba", "danang", "radar", "x"] * 200), 2),
            (" ".join(["a" * 50, "bc" * 30, "m" * 100] * 30), 2),
            (" ".join(["huynh", "ngoc", "hue", "tinhoc"] * 300), 2),
            (" ".join(["z"] * 4000), 2),
            (" ".join(["ab", "cd", "ef", "gh"] * 800), 2),
            (" ".join(["level", "noon", "civic", "deed", "python"] * 300), 2),
        ],
    },

    # 16. XK105
    {
        "id": "XK105",
        "title": "Xóa liên tiếp nhóm K ký tự giống nhau liền kề",
        "filename": "XOACAPKEGIONG.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong trò chơi xếp gạch chữ cái phiên bản nâng cấp ở phường An Hải, mỗi khi xuất hiện đúng "
            "K chữ cái giống hệt nhau đứng liền kề thì cả nhóm K chữ cái đó lập tức biến mất, khiến hai "
            "phần còn lại xích sát vào nhau và có thể tiếp tục tạo thành nhóm K chữ cái giống nhau mới. "
            "Ví dụ với K = 3, xâu 'aabbbac' xóa nhóm 'bbb' còn 'aaac', rồi xóa tiếp 'aaa' còn lại 'c'. "
            "Sau khi rút gọn tối đa, chuỗi còn lại là gì (nếu xóa sạch thì in RONG)?"
        ),
        "requirement": (
            "Cho số nguyên K và xâu S gồm chữ cái thường. Lặp xóa mọi đoạn gồm đúng K ký tự liên tiếp "
            "giống nhau cho tới khi không xóa được nữa; in xâu còn lại hoặc RONG nếu rỗng."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên K. Dòng thứ hai chứa xâu S chỉ gồm chữ cái thường.",
        "outputDesc": "In ra xâu còn lại sau khi rút gọn tối đa, hoặc RONG nếu không còn ký tự nào.",
        "constraints": "2 <= K <= 10; 1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 500.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "3\naabbbac",
                "explanation": (
                    "Nhóm bbb dài 3 bị xóa trước làm xâu còn aaac. "
                    "Ba chữ a lúc này đứng liền kề nhau nên bị xóa tiếp, để lại duy nhất chữ c."
                ),
            },
            {
                "input": "3\nabbbcccaa",
                "explanation": (
                    "Xóa bbb và ccc làm xâu còn aaa. "
                    "Tiếp tục xóa nhóm aaa khiến xâu rỗng hoàn toàn nên chương trình in RONG."
                ),
            },
        ],
        "steps": [
            "Dùng ngăn xếp lưu từng cặp [ký_tự, số_lần_liên_tiếp] để theo dõi các đoạn ký tự giống nhau.",
            "Duyệt từng ký tự ch trong S: nếu đỉnh ngăn xếp cùng ký tự ch thì tăng bộ đếm lên 1, ngược lại đẩy [ch, 1] mới vào ngăn xếp.",
            "Ngay khi bộ đếm ở đỉnh đạt đúng K thì rút bỏ phần tử đỉnh đó ra khỏi ngăn xếp.",
            "Cuối cùng ghép lại mỗi cặp thành ký_tự * số_lần (hoặc in RONG nếu ngăn xếp rỗng).",
        ],
        "solution": (
            "# Dùng ngăn xếp lưu cặp [ký tự, số lần liên tiếp] để triệt tiêu mọi nhóm K ký tự trong O(|S|)\n"
            "k = int(input())\n"
            "s = input().strip()\n"
            "st = []\n"
            "for ch in s:\n"
            "    if len(st) > 0 and st[-1][0] == ch:\n"
            "        st[-1][1] += 1\n"
            "        if st[-1][1] == k:\n"
            "            st.pop()\n"
            "    else:\n"
            "        st.append([ch, 1])\n"
            "if len(st) == 0:\n"
            "    print('RONG')\n"
            "else:\n"
            "    out = []\n"
            "    for item in st:\n"
            "        out.append(item[0] * item[1])\n"
            "    print(''.join(out))"
        ),
        "starterCode": (
            "k = int(input())\n"
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\naabbbac", 1),
            ("3\nabbbcccaa", 1),
            ("2\nabbaca", 1),
            ("4\npython", 1),
            ("3\n" + "aabbb" * 1000 + "a", 2),
            ("4\n" + "abbbbaaa" * 1000, 2),
            ("5\n" + "a" * 5000 + "b" * 5000, 2),
            ("3\n" + "deeedbbcccbdaa" * 500, 2),
            ("2\n" + "x" + "abba" * 2500 + "y", 2),
            ("6\n" + "zzzzzz" * 1500 + "abc", 2),
        ],
    },

    # 17. XK106
    {
        "id": "XK106",
        "title": "Tách các số nguyên trong xâu tìm số lượng, lớn nhất và tổng",
        "filename": "TACHSONGUYENMAX.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Hệ thống quét biên lai ở thư viện phường Hòa Khánh đọc ra một chuỗi ký tự S lẫn lộn "
            "giữa chữ cái thường và chữ số (đảm bảo luôn có ít nhất một chữ số). Mỗi đoạn liên tiếp "
            "tối đại gồm toàn chữ số đại diện cho một số nguyên không âm (bỏ qua các chữ số 0 vô "
            "nghĩa ở đầu, ví dụ '007' là số 7 và '00' là số 0). Em hãy tách tất cả các số trong S "
            "rồi in ra số lượng số tách được, giá trị lớn nhất và tổng tất cả các số đó."
        ),
        "requirement": (
            "Cho xâu S gồm chữ cái thường và chữ số (có ít nhất 1 chữ số). Tách mọi số nguyên không "
            "âm liên tiếp tối đại; in số lượng số, số lớn nhất và tổng các số."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách là số lượng số, số lớn nhất và tổng các số.",
        "constraints": "1 <= |S| <= 10^4 (mỗi số tách ra không quá 9 chữ số).",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "ab12cd005e30",
                "explanation": (
                    "Tách được ba số nguyên là 12, 5 và 30. "
                    "Số lớn nhất là 30 và tổng bằng 12 + 5 + 30 = 47 nên in 3 30 47."
                ),
            },
            {
                "input": "x0y99z1",
                "explanation": (
                    "Ba đoạn chữ số tạo ra các giá trị 0, 99 và 1. "
                    "Có 3 số, giá trị lớn nhất là 99 và tổng bằng 100, in 3 99 100."
                ),
            },
        ],
        "steps": [
            "Khởi tạo các biến dem = 0, max_v = -1, tong = 0, cờ dang_so = False và giá trị đang ghép cur = 0.",
            "Duyệt từng ký tự ch trong S (thêm một ký tự chữ cái ảo ở cuối để tự động chốt số cuối cùng): nếu ch là chữ số thì cập nhật cur = cur * 10 + int(ch) và dang_so = True.",
            "Nếu ch không phải chữ số mà dang_so đang True thì chốt số cur (tăng dem, cập nhật max_v, cộng vào tong) rồi đặt lại dang_so = False, cur = 0.",
        ],
        "solution": (
            "# Duyệt một lượt với ký tự chốt cuối để tách mọi số nguyên tối đại trong xâu\n"
            "s = input().strip() + 'a'\n"
            "dem = 0\n"
            "max_v = -1\n"
            "tong = 0\n"
            "dang = False\n"
            "cur = 0\n"
            "for ch in s:\n"
            "    if '0' <= ch <= '9':\n"
            "        cur = cur * 10 + (ord(ch) - ord('0'))\n"
            "        dang = True\n"
            "    elif dang:\n"
            "        dem += 1\n"
            "        if cur > max_v:\n"
            "            max_v = cur\n"
            "        tong += cur\n"
            "        cur = 0\n"
            "        dang = False\n"
            "print(dem, max_v, tong)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("ab12cd005e30", 1),
            ("x0y99z1", 1),
            ("2026", 1),
            ("a000b00c", 1),
            ("a1b2c3d4e5" * 500, 2),
            ("x999999999y1z100000000", 2),
            ("abc000123def456ghi" * 400, 2),
            ("m" * 3000 + "777777" + "n" * 3000 + "888888", 2),
            ("1a22b333c4444d" * 600, 2),
            ("99999999a" * 1000, 2),
        ],
    },

    # 18. XK107
    {
        "id": "XK107",
        "title": "Liệt kê các chữ cái còn thiếu để hoàn thành bộ chữ Pangram",
        "filename": "THIEUCHUCAIPANG.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong giờ tập gõ bàn phím tại Trường Tiểu học Huỳnh Ngọc Huệ, một đoạn văn bản viết "
            "bằng chữ cái tiếng Anh thường được gọi là câu Pangram nếu nó chứa đủ tất cả 26 chữ cái "
            "từ 'a' đến 'z' ít nhất một lần. Sau khi học sinh gõ xong xâu S (chỉ gồm chữ cái thường), "
            "phần mềm kiểm tra xem xâu đã đủ cả 26 chữ cái chưa: nếu đủ thì báo 'DU 26', ngược lại "
            "in ra tất cả các chữ cái còn thiếu ghép liền theo thứ tự bảng chữ cái."
        ),
        "requirement": (
            "Cho xâu S chỉ gồm chữ cái thường 'a'..'z'. Nếu S chứa đủ cả 26 chữ cái thì in 'DU 26', "
            "ngược lại in xâu gồm các chữ cái còn thiếu theo thứ tự từ 'a' đến 'z'."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S.",
        "outputDesc": "In ra 'DU 26' nếu đủ cả 26 chữ cái, ngược lại in chuỗi các chữ cái còn thiếu tăng dần.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 500.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abcdefghijklmnopqrstuvwxy",
                "explanation": (
                    "Xâu đã có đủ 25 chữ cái từ a đến y, chỉ thiếu duy nhất chữ cái cuối cùng là z. "
                    "Do đó chương trình in z."
                ),
            },
            {
                "input": "thequickbrownfoxjumpsoverthelazydog",
                "explanation": (
                    "Câu mẫu nổi tiếng này chứa đầy đủ tất cả 26 chữ cái từ a đến z. "
                    "Chương trình in ra DU 26."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và tạo mảng đánh dấu co gồm 26 giá trị False tương ứng 'a'..'z'.",
            "Duyệt từng ký tự ch trong S và bật co[ord(ch) - ord('a')] = True.",
            "Gom tất cả các chữ cái i có co[i] == False vào danh sách thieu: nếu thieu rỗng thì in 'DU 26', ngược lại in ''.join(thieu).",
        ],
        "solution": (
            "# Đánh dấu 26 chữ cái đã xuất hiện rồi liệt kê các chữ cái còn thiếu\n"
            "s = input().strip()\n"
            "co = [False] * 26\n"
            "base = ord('a')\n"
            "for ch in s:\n"
            "    co[ord(ch) - base] = True\n"
            "thieu = []\n"
            "for i in range(26):\n"
            "    if not co[i]:\n"
            "        thieu.append(chr(base + i))\n"
            "if len(thieu) == 0:\n"
            "    print('DU 26')\n"
            "else:\n"
            "    print(''.join(thieu))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abcdefghijklmnopqrstuvwxy", 1),
            ("thequickbrownfoxjumpsoverthelazydog", 1),
            ("huynhngochue", 1),
            ("aaaa", 1),
            ("abcdefghijklmnopqrstuvwxyz" * 3000, 2),
            ("bcdefghijklmnopqrstuvwxy" * 4000, 2),
            ("aeiou" * 20000, 2),
            ("qwertyuiopasdfghjklzxcvbn" * 3500, 2),
            ("a" * 50000 + "bcdefghijklmnopqrstuvwxyz", 2),
            ("zyxwvutsrqponmlkjihgfedcb" * 2000, 2),
        ],
    },

    # 19. XK108
    {
        "id": "XK108",
        "title": "Đoạn con liên tiếp dài nhất có tất cả ký tự đôi một khác nhau",
        "filename": "DOANKHONGLAPKT.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên băng mã hóa màu sắc của khu vui chơi phường Ngũ Hành Sơn hiển thị một chuỗi chữ "
            "cái thường S (mỗi chữ cái biểu thị một loại bóng màu). Một đoạn bóng liên tiếp được "
            "khen là 'đoạn đa sắc thuần khiết' nếu không có bất kỳ màu nào xuất hiện quá một lần "
            "trong đoạn đó (tất cả ký tự đều đôi một phân biệt). Em hãy tìm độ dài lớn nhất của một "
            "đoạn đa sắc thuần khiết trong xâu S."
        ),
        "requirement": (
            "Cho xâu S chỉ gồm chữ cái thường 'a'..'z'. Tìm độ dài lớn nhất của một xâu con liên "
            "tiếp mà mọi ký tự trong đó đều đôi một khác nhau."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S.",
        "outputDesc": "In ra một số nguyên duy nhất là độ dài lớn nhất tìm được.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 500.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abcabcbb",
                "explanation": (
                    "Các đoạn con liên tiếp không lặp ký tự dài nhất gồm abc, bca và cab đều có độ dài 3. "
                    "Mọi đoạn dài 4 đều chắc chắn có ít nhất một chữ cái lặp lại nên đáp án là 3."
                ),
            },
            {
                "input": "danangdep",
                "explanation": (
                    "Đoạn ngdep gồm 5 chữ cái n, g, d, e, p hoàn toàn đôi một khác nhau. "
                    "Độ dài lớn nhất đạt được là 5."
                ),
            },
        ],
        "steps": [
            "Dùng kỹ thuật cửa sổ trượt với mảng last gồm 26 phần tử khởi tạo bằng -1 để lưu vị trí xuất hiện gần nhất của từng chữ cái 'a'..'z'.",
            "Đặt biên trái cửa sổ l = 0; khi duyệt vị trí r từ 0 đến len(S) - 1, lấy mã c = ord(S[r]) - ord('a').",
            "Nếu last[c] >= l (chữ cái này đã có trong cửa sổ hiện tại) thì đẩy l = last[c] + 1; cập nhật last[c] = r và best = max(best, r - l + 1) trong O(|S|).",
        ],
        "solution": (
            "# Cửa sổ trượt với mảng vị trí xuất hiện gần nhất last[26] trong O(|S|)\n"
            "s = input().strip()\n"
            "last = [-1] * 26\n"
            "base = ord('a')\n"
            "l = 0\n"
            "best = 0\n"
            "for r in range(len(s)):\n"
            "    c = ord(s[r]) - base\n"
            "    if last[c] >= l:\n"
            "        l = last[c] + 1\n"
            "    last[c] = r\n"
            "    cur = r - l + 1\n"
            "    if cur > best:\n"
            "        best = cur\n"
            "print(best)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abcabcbb", 1),
            ("danangdep", 1),
            ("zzzzz", 1),
            ("abcdef", 1),
            ("abcdefghijklmnopqrstuvwxyz" * 2000, 2),
            ("a" * 50000 + "bcdefghij" + "j" * 40000, 2),
            ("abacabadabacaba" * 5000, 2),
            ("huynhngochue" * 8000, 2),
            ("qwertyuiopasdfghjkl" * 4000, 2),
            ("m" * 100000, 2),
        ],
    },

    # 20. XK109
    {
        "id": "XK109",
        "title": "Xóa ít ký tự nhất để hai xâu trở thành hoán vị của nhau",
        "filename": "BIENTHANHANAGRAM.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Hai đội thi ghép chữ tại phường Liên Chiểu đang giữ hai xâu chữ cái thường A và B. "
            "Trọng tài yêu cầu hai đội cùng xóa bỏ một số ký tự ở các vị trí bất kỳ trên hai xâu "
            "sao cho hai phần còn lại có thể sắp xếp lại thành giống hệt nhau (gọi là hai xâu hoán "
            "vị hay anagram). Để giữ lại nhiều chữ cái nhất có thể, hai đội cần xóa tổng cộng ít "
            "nhất bao nhiêu ký tự và mỗi xâu sau khi xóa sẽ còn lại tối đa bao nhiêu ký tự?"
        ),
        "requirement": (
            "Cho hai xâu chữ cái thường A và B. Tính số ký tự ít nhất cần xóa (từ cả A và B) để hai "
            "xâu còn lại là hoán vị của nhau, và độ dài lớn nhất của mỗi xâu sau khi xóa."
        ),
        "inputDesc": "Dòng đầu chứa xâu A. Dòng thứ hai chứa xâu B.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số ký tự cần xóa ít nhất và độ dài giữ lại của mỗi xâu.",
        "constraints": "1 <= |A|, |B| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |A|, |B| <= 1 000.",
            "Subtest 2 (60%): 1 <= |A|, |B| <= 10^5.",
        ],
        "examples": [
            {
                "input": "danang\nquangnam",
                "explanation": (
                    "Các chữ cái chung (tính theo tần suất nhỏ hơn ở mỗi bên) gồm 2 chữ a, 2 chữ n và 1 chữ g, tổng 5 chữ cái giữ lại được ở mỗi xâu. "
                    "Số ký tự cần xóa là (6 - 5) + (8 - 5) = 4 nên in 4 5."
                ),
            },
            {
                "input": "abcde\ncdefg",
                "explanation": (
                    "Hai xâu có chung 3 chữ cái c, d và e nên mỗi xâu giữ lại được 3 ký tự. "
                    "Cần xóa a, b ở xâu đầu và f, g ở xâu sau, tổng xóa 4 ký tự, in 4 3."
                ),
            },
        ],
        "steps": [
            "Đếm tần suất xuất hiện của 26 chữ cái 'a'..'z' trong xâu A vào mảng ca và trong xâu B vào mảng cb.",
            "Với mỗi chữ cái i từ 0 đến 25: số lần giữ lại được cho mỗi xâu là min(ca[i], cb[i]) và số lần chênh lệch phải xóa là |ca[i] - cb[i]|.",
            "Cộng dồn giu_lai và can_xoa qua 26 chữ cái rồi in can_xoa và giu_lai trong O(|A| + |B|).",
        ],
        "solution": (
            "# Đếm tần suất 26 chữ cái ở A và B: cộng |ca - cb| làm số xóa và min(ca, cb) làm phần giữ lại\n"
            "a = input().strip()\n"
            "b = input().strip()\n"
            "ca = [0] * 26\n"
            "cb = [0] * 26\n"
            "base = ord('a')\n"
            "for ch in a:\n"
            "    ca[ord(ch) - base] += 1\n"
            "for ch in b:\n"
            "    cb[ord(ch) - base] += 1\n"
            "xoa = 0\n"
            "giu = 0\n"
            "for i in range(26):\n"
            "    xoa += abs(ca[i] - cb[i])\n"
            "    giu += ca[i] if ca[i] < cb[i] else cb[i]\n"
            "print(xoa, giu)"
        ),
        "starterCode": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("danang\nquangnam", 1),
            ("abcde\ncdefg", 1),
            ("listen\nsilent", 1),
            ("aaa\nbbb", 1),
            ("huynhngochue\ntinhoctredanang", 2),
            ("a" * 50000 + "b" * 30000 + "\n" + "b" * 50000 + "a" * 30000, 2),
            ("abcdefghijklmnopqrstuvwxyz" * 3000 + "\n" + "zyxwvutsrqponmlkjihgfedcba" * 3000, 2),
            ("x" * 100000 + "\n" + "y" * 100000, 2),
            ("abac" * 20000 + "\n" + "baca" * 25000, 2),
            ("danang" * 15000 + "\n" + "nganda" * 10000, 2),
        ],
    },

    # 21. XK110
    {
        "id": "XK110",
        "title": "Tìm ký tự thứ K trong xâu nén độ dài cực lớn",
        "filename": "GIAIMAVITRIKLON.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": True,
        "story": (
            "Một tệp dữ liệu khổng lồ được nén bằng phương pháp lặp ký tự thành xâu S gồm nhiều "
            "cặp liên tiếp có dạng <chữ cái thường><số lần lặp>, chẳng hạn 'a5b12c3' biểu diễn "
            "5 chữ a rồi 12 chữ b rồi 3 chữ c. Vì mỗi số lần lặp có thể lên tới hàng tỷ, xâu sau "
            "khi giải nén dài hàng nghìn tỷ ký tự nên không thể bung ra bộ nhớ. Cho vị trí nguyên "
            "dương K (1-based, luôn không vượt tổng độ dài), hãy xác định chữ cái đứng ở vị trí thứ K."
        ),
        "requirement": (
            "Cho xâu nén S dạng <chữ cái><số nguyên dương> nối liền nhau và vị trí K (1 <= K <= tổng "
            "độ dài giải nén). Tìm chữ cái ở vị trí thứ K sau khi giải nén."
        ),
        "inputDesc": "Dòng đầu chứa xâu nén S. Dòng thứ hai chứa số nguyên dương K.",
        "outputDesc": "In ra duy nhất một chữ cái nằm tại vị trí thứ K.",
        "constraints": "2 <= |S| <= 2 000; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "a5b12c3\n10",
                "explanation": (
                    "Khối đầu 'a5' chiếm vị trí 1..5; khối thứ hai 'b12' chiếm vị trí 6..17. "
                    "Vị trí thứ 10 nằm trọn trong khối 'b12' nên ký tự cần tìm là b."
                ),
            },
            {
                "input": "x100y50z20\n151",
                "explanation": (
                    "Khối 'x100' chiếm 1..100 và khối 'y50' chiếm 101..150. "
                    "Vị trí 151 bước sang đầu khối 'z20' nên kết quả là z."
                ),
            },
        ],
        "steps": [
            "Đọc xâu nén S và vị trí K; duyệt chỉ số i từ 0 đến len(S) - 1 để tách từng khối gồm ký tự ch = S[i] và số lần lặp num ghép từ các chữ số liền sau ch.",
            "Cộng dồn num vào biến tong_dai hoặc trừ trực tiếp num khỏi K: ngay khi K <= num thì ký tự tại vị trí K chính là ch.",
            "In ch và dừng vòng lặp ngay mà không cần giải nén toàn bộ xâu.",
        ],
        "solution": (
            "# Đọc lần lượt từng khối (ký tự, số lần lặp) và trừ dần K cho đến khi K <= số lần lặp\n"
            "s = input().strip()\n"
            "k = int(input())\n"
            "n = len(s)\n"
            "i = 0\n"
            "while i < n:\n"
            "    ch = s[i]\n"
            "    i += 1\n"
            "    num = 0\n"
            "    while i < n and '0' <= s[i] <= '9':\n"
            "        num = num * 10 + (ord(s[i]) - ord('0'))\n"
            "        i += 1\n"
            "    if k <= num:\n"
            "        print(ch)\n"
            "        break\n"
            "    k -= num"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("a5b12c3\n10", 1),
            ("x100y50z20\n151", 1),
            ("m1n1p1\n2", 1),
            ("d500a500\n500", 1),
            ("a1000000000b2000000000c3000000000\n3000000001", 2),
            ("h500000000000n500000000000\n500000000000", 2),
            ("h500000000000n500000000000\n500000000001", 2),
            ("".join(f"{chr(97 + i % 26)}10000000000" for i in range(100)) + "\n999999999999", 2),
            ("p999999999999q1\n1000000000000", 2),
            ("".join(f"{chr(97 + i % 26)}{1000000000 * (i + 1)}" for i in range(40)) + "\n500000000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM DANH-SACH (7 bài: DL104 - DL110)
    # ------------------------------------------------------------------

    # 22. DL104
    {
        "id": "DL104",
        "title": "Thống kê phần tử chia hết cho 2, 3, 5 và không chia hết số nào",
        "filename": "DEMCHIA235KHONG.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ phân loại thẻ số tại Trường Tiểu học Huỳnh Ngọc Huệ, cô giáo phát cho nhóm "
            "bạn một danh sách gồm N số nguyên dương. Nhóm cần ghi bốn số liệu vào phiếu báo cáo: "
            "số lượng phần tử chia hết cho 2, số lượng phần tử chia hết cho 3, số lượng phần tử "
            "chia hết cho 5 (một số có thể được đếm ở nhiều mục nếu chia hết cho nhiều ước) và số "
            "lượng phần tử không chia hết cho cả 2, 3 lẫn 5. Bốn con số đó lần lượt là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương. Đếm số phần tử chia hết cho 2, chia hết cho 3, chia hết cho "
            "5 và số phần tử không chia hết cho bất kỳ số nào trong {2, 3, 5}."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra bốn số nguyên cách nhau một dấu cách lần lượt là bốn số liệu thống kê.",
        "constraints": "1 <= N <= 10^4; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "6\n6 10 15 7 30 11",
                "explanation": (
                    "Chia hết cho 2 có {6, 10, 30} (3 số); chia hết cho 3 có {6, 15, 30} (3 số); chia hết cho 5 có {10, 15, 30} (3 số). "
                    "Hai số 7 và 11 không chia hết cho cả 2, 3 lẫn 5 nên in 3 3 3 2."
                ),
            },
            {
                "input": "4\n1 7 13 17",
                "explanation": (
                    "Cả bốn số đều không chia hết cho 2, 3 hay 5. "
                    "Do đó ba bộ đếm đầu bằng 0 và bộ đếm cuối bằng 4, in 0 0 0 4."
                ),
            },
        ],
        "steps": [
            "Đọc N và danh sách số A; khởi tạo bốn biến đếm c2, c3, c5 và khong bằng 0.",
            "Duyệt từng số x trong A: kiểm tra độc lập x % 2 == 0, x % 3 == 0, x % 5 == 0 để cộng vào c2, c3, c5.",
            "Nếu cả ba phép chia dư đều khác 0 thì tăng khong thêm 1; cuối cùng in đủ bốn số.",
        ],
        "solution": (
            "# Duyệt từng phần tử đếm độc lập chia hết cho 2, 3, 5 và trường hợp không chia hết số nào\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "c2 = 0\n"
            "c3 = 0\n"
            "c5 = 0\n"
            "khong = 0\n"
            "for x in a:\n"
            "    r2 = (x % 2 == 0)\n"
            "    r3 = (x % 3 == 0)\n"
            "    r5 = (x % 5 == 0)\n"
            "    if r2:\n"
            "        c2 += 1\n"
            "    if r3:\n"
            "        c3 += 1\n"
            "    if r5:\n"
            "        c5 += 1\n"
            "    if not r2 and not r3 and not r5:\n"
            "        khong += 1\n"
            "print(c2, c3, c5, khong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n6 10 15 7 30 11", 1),
            ("4\n1 7 13 17", 1),
            ("3\n30 60 90", 1),
            ("5\n2 3 5 4 9", 1),
            ("500\n" + " ".join(str(i + 1) for i in range(500)), 2),
            ("2000\n" + " ".join(["30"] * 2000), 2),
            ("5000\n" + " ".join(str((i * 7) + 1) for i in range(5000)), 2),
            ("10000\n" + " ".join(str(i + 1) for i in range(10000)), 2),
            ("8000\n" + " ".join(["999983"] * 8000), 2),
            ("10000\n" + " ".join(str((i % 30) + 1) for i in range(10000)), 2),
        ],
    },

    # 23. DL105
    {
        "id": "DL105",
        "title": "Tìm giá trị lớn thứ hai và nhỏ thứ hai phân biệt trong dãy",
        "filename": "LONNHINHONHI.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sau vòng loại cuộc thi vẽ tranh thiếu nhi phường Thanh Khê, ban giám khảo tổng hợp "
            "điểm số của N bức tranh (đảm bảo trong danh sách luôn có ít nhất hai mức điểm khác "
            "nhau). Để chuẩn bị giải Nhì và mức điểm khuyến khích áp chót, cô phụ trách muốn tìm "
            "nhanh hai con số: mức điểm lớn thứ hai (nhỏ hơn hẳn mức cao nhất) và mức điểm nhỏ "
            "thứ hai (lớn hơn hẳn mức thấp nhất). Hai mức điểm đó là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương có ít nhất 2 giá trị phân biệt. Tìm giá trị lớn nhất nhỏ "
            "hơn hẳn max(A) và giá trị nhỏ nhất lớn hơn hẳn min(A)."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là giá trị lớn thứ hai và nhỏ thứ hai phân biệt.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6\n8 5 9 9 3 5",
                "explanation": (
                    "Tập các giá trị phân biệt xếp tăng dần là 3, 5, 8 và 9. "
                    "Giá trị lớn thứ hai là 8 và giá trị nhỏ thứ hai là 5 nên in 8 5."
                ),
            },
            {
                "input": "4\n7 7 2 2",
                "explanation": (
                    "Chỉ có hai mức điểm phân biệt là 2 và 7. "
                    "Mức lớn thứ hai (nhỏ hơn hẳn 7) là 2 và mức nhỏ thứ hai (lớn hơn hẳn 2) là 7, in 2 7."
                ),
            },
        ],
        "steps": [
            "Đọc N và mảng A; tìm giá trị lớn nhất mx = max(A) và nhỏ nhất mn = min(A).",
            "Duyệt qua toàn bộ mảng A để tìm giá trị lớn nhất lon2 trong những phần tử < mx, và giá trị nhỏ nhất nho2 trong những phần tử > mn.",
            "In ra lon2 và nho2 cách nhau một dấu cách trong O(N).",
        ],
        "solution": (
            "# Tìm max và min trước, sau đó quét một lượt lấy giá trị lớn nhất < max và nhỏ nhất > min\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "mx = max(a)\n"
            "mn = min(a)\n"
            "lon2 = mn\n"
            "nho2 = mx\n"
            "for x in a:\n"
            "    if x < mx and x > lon2:\n"
            "        lon2 = x\n"
            "    if x > mn and x < nho2:\n"
            "        nho2 = x\n"
            "print(lon2, nho2)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n8 5 9 9 3 5", 1),
            ("4\n7 7 2 2", 1),
            ("3\n1 2 3", 1),
            ("5\n10 10 10 5 10", 1),
            ("1000\n" + " ".join(str((i * 17) % 500 + 1) for i in range(1000)), 2),
            ("10000\n" + " ".join(str(i + 1) for i in range(10000)), 2),
            ("50000\n" + " ".join(["1"] * 49999 + ["1000000"]), 2),
            ("100000\n" + " ".join(str((i % 100) * 1000 + 5) for i in range(100000)), 2),
            ("80000\n" + " ".join(["500", "999", "100"] * 26666 + ["500", "999"]), 2),
            ("100000\n" + " ".join(str(1000000 - (i % 5000)) for i in range(100000)), 2),
        ],
    },

    # 24. DL106
    {
        "id": "DL106",
        "title": "Đếm số cặp nghịch thế và số cặp thuận thế trong dãy",
        "filename": "NGHICHTHETHUANTHE.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Để đo mức độ xáo trộn của hàng N học sinh xếp hàng theo chiều cao a_1, a_2, ..., a_N "
            "tại sân trường phường Cẩm Lệ, thầy thể dục định nghĩa hai chỉ số trên mọi cặp vị trí "
            "(i, j) với 1 <= i < j <= N: cặp được gọi là 'nghịch thế' nếu bạn đứng trước cao hơn "
            "hẳn bạn đứng sau (a_i > a_j), và gọi là 'thuận thế' nếu bạn đứng trước thấp hơn hẳn "
            "bạn đứng sau (a_i < a_j). Hãy đếm số cặp nghịch thế và số cặp thuận thế của hàng."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương. Đếm số cặp chỉ số (i, j) với 1 <= i < j <= N sao cho "
            "a_i > a_j (nghịch thế) và số cặp sao cho a_i < a_j (thuận thế)."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số cặp nghịch thế và số cặp thuận thế.",
        "constraints": "2 <= N <= 600; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50.",
            "Subtest 2 (60%): 2 <= N <= 600.",
        ],
        "examples": [
            {
                "input": "4\n3 1 4 2",
                "explanation": (
                    "Trong 6 cặp chỉ số, ba cặp nghịch thế là (3, 1), (3, 2) và (4, 2). "
                    "Ba cặp thuận thế là (3, 4), (1, 4) và (1, 2) nên in 3 3."
                ),
            },
            {
                "input": "4\n5 5 2 8",
                "explanation": (
                    "Cặp (5, 5) bằng nhau nên không tính vào loại nào. "
                    "Có 2 cặp nghịch thế là (5, 2), (5, 2) và 3 cặp thuận thế là (5, 8), (5, 8), (2, 8), in 2 3."
                ),
            },
        ],
        "steps": [
            "Đọc N và mảng A; khởi tạo hai bộ đếm nghich = 0 và thuan = 0.",
            "Dùng hai vòng lặp lồng nhau duyệt i từ 0 đến N - 2 và j từ i + 1 đến N - 1.",
            "Nếu A[i] > A[j] thì tăng nghich, nếu A[i] < A[j] thì tăng thuan; cuối cùng in nghich và thuan.",
        ],
        "solution": (
            "# Duyệt toàn bộ các cặp (i, j) với i < j để đếm cặp nghịch thế và thuận thế\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "nghich = 0\n"
            "thuan = 0\n"
            "for i in range(n):\n"
            "    ai = a[i]\n"
            "    for j in range(i + 1, n):\n"
            "        if ai > a[j]:\n"
            "            nghich += 1\n"
            "        elif ai < a[j]:\n"
            "            thuan += 1\n"
            "print(nghich, thuan)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n3 1 4 2", 1),
            ("4\n5 5 2 8", 1),
            ("5\n1 2 3 4 5", 1),
            ("5\n5 4 3 2 1", 1),
            ("100\n" + " ".join(str((i * 19) % 50 + 1) for i in range(100)), 2),
            ("200\n" + " ".join(str(200 - i) for i in range(200)), 2),
            ("400\n" + " ".join(["100"] * 400), 2),
            ("500\n" + " ".join(str((i * 37) % 1000 + 1) for i in range(500)), 2),
            ("600\n" + " ".join(str(i + 1) for i in range(600)), 2),
            ("600\n" + " ".join(str((i * 53) % 500 + 1) for i in range(600)), 2),
        ],
    },

    # 25. DL107
    {
        "id": "DL107",
        "title": "Đoạn con liên tiếp có tổng lớn nhất trong dãy có số âm",
        "filename": "KADANEDOANMAX.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong trò chơi thu thập sao năng lượng tại câu lạc bộ Tin học phường Hải Châu, bản đồ "
            "thẳng gồm N ô liên tiếp, ô thứ i cộng thêm a_i điểm nếu a_i dương hoặc trừ bớt |a_i| "
            "điểm nếu a_i âm (đảm bảo luôn có ít nhất một ô mang điểm dương). Người chơi được chọn "
            "đi qua đúng một đoạn các ô liên tiếp từ l đến r sao cho tổng điểm thu được lớn nhất có "
            "thể (nếu nhiều đoạn cùng đạt tổng lớn nhất thì chọn đoạn ngắn nhất). Tổng điểm lớn nhất "
            "và độ dài đoạn ngắn nhất đạt tổng đó là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy N số nguyên a_1..a_N (có ít nhất một số dương). Tìm tổng lớn nhất của một đoạn "
            "con liên tiếp khác rỗng và độ dài ngắn nhất trong các đoạn đạt tổng lớn nhất đó."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên a_1..a_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng lớn nhất và độ dài ngắn nhất đạt tổng đó.",
        "constraints": "1 <= N <= 10^5; -10^4 <= a_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "7\n-2 4 -1 5 -6 8 -3",
                "explanation": (
                    "Đoạn [2, 4] gồm (4, -1, 5) có tổng 8 (dài 3), còn đoạn [6, 6] chỉ gồm (8) cũng đạt tổng 8 với độ dài 1. "
                    "Do chọn đoạn ngắn nhất khi bằng tổng, kết quả là 8 1."
                ),
            },
            {
                "input": "6\n3 -2 5 -1 4 -5",
                "explanation": (
                    "Đoạn [1, 5] gồm (3, -2, 5, -1, 4) đạt tổng lớn nhất bằng 9 với độ dài 5. "
                    "Chương trình in ra 9 5."
                ),
            },
        ],
        "steps": [
            "Áp dụng thuật toán Kadane: duy trì tổng đoạn đang mở cur_sum và độ dài đoạn đang mở cur_len kết thúc tại vị trí i.",
            "Tại phần tử x = A[i]: nếu cur_sum > 0 thì nối tiếp x vào đoạn cũ (cur_sum += x, cur_len += 1); ngược lại nếu cur_sum <= 0 thì mở đoạn mới chỉ gồm x (cur_sum = x, cur_len = 1) để đoạn càng ngắn càng tốt.",
            "Cập nhật kỷ lục (best_sum, best_len) khi cur_sum > best_sum hoặc (cur_sum == best_sum và cur_len < best_len).",
        ],
        "solution": (
            "# Thuật toán Kadane O(N) ưu tiên đoạn ngắn hơn khi cùng đạt tổng lớn nhất\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "cur_sum = a[0]\n"
            "cur_len = 1\n"
            "best_sum = a[0]\n"
            "best_len = 1\n"
            "for i in range(1, n):\n"
            "    x = a[i]\n"
            "    if cur_sum > 0:\n"
            "        cur_sum += x\n"
            "        cur_len += 1\n"
            "    else:\n"
            "        cur_sum = x\n"
            "        cur_len = 1\n"
            "    if cur_sum > best_sum or (cur_sum == best_sum and cur_len < best_len):\n"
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
            ("7\n-2 4 -1 5 -6 8 -3", 1),
            ("6\n3 -2 5 -1 4 -5", 1),
            ("5\n-5 -2 7 -1 -3", 1),
            ("4\n0 5 0 -1", 1),
            ("1000\n" + " ".join(str((i * 19) % 41 - 20) for i in range(1000)), 2),
            ("10000\n" + " ".join(["10000"] * 10000), 2),
            ("50000\n" + " ".join(["-5", "10", "-4", "8", "-20"] * 10000), 2),
            ("100000\n" + " ".join(["-1"] * 99999 + ["10000"]), 2),
            ("80000\n" + " ".join(str((i * 37) % 201 - 100) for i in range(80000)), 2),
            ("100000\n" + " ".join(["500", "-499"] * 50000), 2),
        ],
    },

    # 26. DL108
    {
        "id": "DL108",
        "title": "Đếm phần tử chung và phần tử riêng của hai danh sách câu lạc bộ",
        "filename": "GIAOVACHI2TAP.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trường Tiểu học Huỳnh Ngọc Huệ nhận hai danh sách đăng ký tham gia câu lạc bộ Tin học "
            "(danh sách A gồm N lượt ghi mã số học sinh) và câu lạc bộ Cờ vua (danh sách B gồm M lượt "
            "ghi mã số học sinh); do học sinh có thể nộp phiếu hai lần nên trong cùng một danh sách "
            "có thể có mã bị trùng. Cô tổng phụ trách cần đếm ba số lượng học sinh phân biệt: số bạn "
            "tham gia cả hai câu lạc bộ, số bạn chỉ tham gia Tin học và số bạn chỉ tham gia Cờ vua."
        ),
        "requirement": (
            "Cho hai dãy số nguyên dương A (N phần tử) và B (M phần tử). Đặt S_A = set(A) và "
            "S_B = set(B); in ra |S_A ∩ S_B|, |S_A \\ S_B| và |S_B \\ S_A|."
        ),
        "inputDesc": "Dòng 1: N và M. Dòng 2: N số của danh sách A. Dòng 3: M số của danh sách B.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách: số mã chung, số mã chỉ ở A và số mã chỉ ở B.",
        "constraints": "1 <= N, M <= 10^5; 1 <= a_i, b_j <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M <= 1 000.",
            "Subtest 2 (60%): 1 <= N, M <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 5\n1 2 3 2 5 7\n3 4 5 5 8",
                "explanation": (
                    "Tập phân biệt của A là {1, 2, 3, 5, 7} (5 bạn) và của B là {3, 4, 5, 8} (4 bạn). "
                    "Có 2 bạn chung (3, 5), 3 bạn chỉ ở A (1, 2, 7) và 2 bạn chỉ ở B (4, 8), in 2 3 2."
                ),
            },
            {
                "input": "3 3\n10 10 20\n20 10 10",
                "explanation": (
                    "Cả hai danh sách đều lọc ra cùng tập {10, 20} nên có 2 bạn tham gia cả hai và 0 bạn chỉ ở một bên. "
                    "Chương trình in 2 0 0."
                ),
            },
        ],
        "steps": [
            "Đọc hai danh sách A và B rồi chuyển chúng thành hai tập hợp không trùng lặp sa = set(A) và sb = set(B).",
            "Tính số phần tử chung chung = len(sa & sb) (giao hai tập hợp).",
            "Suy ra chỉ ở A bằng len(sa) - chung và chỉ ở B bằng len(sb) - chung rồi in đủ ba số.",
        ],
        "solution": (
            "# Chuyển hai danh sách sang tập hợp set để tính giao và hiệu trong O(N + M)\n"
            "n, m = map(int, input().split())\n"
            "sa = set(map(int, input().split()))\n"
            "sb = set(map(int, input().split()))\n"
            "chung = len(sa & sb)\n"
            "print(chung, len(sa) - chung, len(sb) - chung)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 5\n1 2 3 2 5 7\n3 4 5 5 8", 1),
            ("3 3\n10 10 20\n20 10 10", 1),
            ("2 2\n1 2\n3 4", 1),
            ("4 1\n5 6 7 8\n6", 1),
            ("1000 1000\n" + " ".join(str((i % 600) + 1) for i in range(1000)) + "\n" + " ".join(str((i % 600) + 301) for i in range(1000)), 2),
            ("10000 10000\n" + " ".join(str(i + 1) for i in range(10000)) + "\n" + " ".join(str(i + 5001) for i in range(10000)), 2),
            ("50000 50000\n" + " ".join(["1000000"] * 50000) + "\n" + " ".join(["999999"] * 50000), 2),
            ("100000 100000\n" + " ".join(str((i % 25000) + 1) for i in range(100000)) + "\n" + " ".join(str((i % 25000) + 10001) for i in range(100000)), 2),
            ("80000 60000\n" + " ".join(str((i * 13) % 50000 + 1) for i in range(80000)) + "\n" + " ".join(str((i * 17) % 50000 + 1) for i in range(60000)), 2),
            ("100000 100000\n" + " ".join(str(i + 1) for i in range(100000)) + "\n" + " ".join(str(100000 - i) for i in range(100000)), 2),
        ],
    },

    # 27. DL109
    {
        "id": "DL109",
        "title": "Đếm số phần tử nằm trong đoạn giá trị [L, R] cho nhiều truy vấn",
        "filename": "DEMTRONGDOANLR.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Kho dữ liệu khí tượng thành phố Đà Nẵng lưu trữ N chỉ số đo chất lượng không khí trong "
            "năm là a_1, a_2, ..., a_N (các giá trị lên tới 10^9). Chuyên viên phân tích gửi Q câu "
            "hỏi, mỗi câu hỏi gồm hai ngưỡng L và R (L <= R) yêu cầu đếm xem trong toàn bộ N chỉ số "
            "đo có bao nhiêu giá trị nằm trong đoạn [L, R]. Hãy dùng sắp xếp và tìm kiếm nhị phân "
            "để trả lời thật nhanh từng câu hỏi trên một dòng riêng."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương và Q truy vấn (L, R). Với mỗi truy vấn, đếm số chỉ số i "
            "(1 <= i <= N) thỏa mãn L <= a_i <= R."
        ),
        "inputDesc": "Dòng 1: N và Q. Dòng 2: N số a_1..a_N. Q dòng tiếp theo: mỗi dòng chứa L và R.",
        "outputDesc": "Gồm Q dòng, mỗi dòng ghi số lượng phần tử nằm trong đoạn [L, R] tương ứng.",
        "constraints": "1 <= N <= 10^5; 2 <= Q <= 100; 1 <= a_i, L, R <= 10^9 (L <= R).",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 2 <= Q <= 20; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 2 <= Q <= 100; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 3\n15 4 9 20 9 12\n5 15\n9 9\n1 3",
                "explanation": (
                    "Trong [5, 15] có bốn giá trị (9, 9, 12, 15); trong [9, 9] có hai giá trị bằng 9; trong [1, 3] không có giá trị nào (0). "
                    "Ba dòng kết quả lần lượt là 4, 2 và 0."
                ),
            },
            {
                "input": "5 2\n10 20 30 40 50\n15 45\n10 50",
                "explanation": (
                    "Đoạn [15, 45] chứa 3 giá trị (20, 30, 40) và đoạn [10, 50] chứa đủ cả 5 giá trị. "
                    "In 3 ở dòng đầu và 5 ở dòng thứ hai."
                ),
            },
        ],
        "steps": [
            "Sắp xếp mảng A theo thứ tự tăng dần trong O(N log N).",
            "Với mỗi truy vấn [L, R]: tìm kiếm nhị phân vị trí đầu tiên trái (idx1) có A[idx1] >= L, và vị trí đầu tiên phải (idx2) có A[idx2] > R.",
            "Số phần tử nằm trong đoạn [L, R] chính là idx2 - idx1 trong O(log N) cho mỗi truy vấn.",
        ],
        "solution": (
            "# Sắp xếp mảng A rồi dùng hai lượt tìm kiếm nhị phân (lower_bound và upper_bound) cho mỗi truy vấn\n"
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "for _ in range(q):\n"
            "    l, r = map(int, input().split())\n"
            "    lo = 0\n"
            "    hi = n\n"
            "    while lo < hi:\n"
            "        mid = (lo + hi) // 2\n"
            "        if a[mid] < l:\n"
            "            lo = mid + 1\n"
            "        else:\n"
            "            hi = mid\n"
            "    trai = lo\n"
            "    lo = 0\n"
            "    hi = n\n"
            "    while lo < hi:\n"
            "        mid = (lo + hi) // 2\n"
            "        if a[mid] <= r:\n"
            "            lo = mid + 1\n"
            "        else:\n"
            "            hi = mid\n"
            "    phai = lo\n"
            "    print(phai - trai)"
        ),
        "starterCode": (
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 3\n15 4 9 20 9 12\n5 15\n9 9\n1 3", 1),
            ("5 2\n10 20 30 40 50\n15 45\n10 50", 1),
            ("4 2\n7 7 7 7\n7 7\n8 10", 1),
            ("3 2\n100 50 200\n1 100\n101 200", 1),
            ("1000 10\n" + " ".join(str((i * 19) % 5000 + 1) for i in range(1000)) + "\n" + "\n".join(f"{i * 400 + 1} {i * 400 + 1000}" for i in range(10)), 2),
            ("2000 20\n" + " ".join(["500000000"] * 1000 + ["1000000000"] * 1000) + "\n" + "\n".join(f"{i * 25000000 + 1} {i * 25000000 + 500000000}" for i in range(20)), 2),
            ("3000 30\n" + " ".join(str((i * 12345) % 1000000000 + 1) for i in range(3000)) + "\n" + "\n".join(f"{i * 20000000 + 1} {i * 20000000 + 200000000}" for i in range(30)), 2),
            ("4000 40\n" + " ".join(str(i * 200000 + 1) for i in range(4000)) + "\n" + "\n".join(f"{i * 10000000 + 1} {i * 10000000 + 300000000}" for i in range(40)), 2),
            ("4000 40\n" + " ".join(str((i % 100) * 10000000 + 5) for i in range(4000)) + "\n" + "\n".join(f"{i * 10000000 + 1} {i * 10000000 + 50000000}" for i in range(40)), 2),
            ("5000 50\n" + " ".join(str((i * 9973) % 1000000000 + 1) for i in range(5000)) + "\n" + "\n".join(f"{i * 5000000 + 1} {i * 5000000 + 100000000}" for i in range(50)), 2),
        ],
    },

    # 28. DL110
    {
        "id": "DL110",
        "title": "Tổng khoảng cách tuyệt đối giữa mọi cặp điểm trên đường thẳng",
        "filename": "TONGHIEUMOICAP.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dọc theo đại lộ thẳng ven biển phường Sơn Trà có N trạm dừng xe buýt đặt tại các tọa "
            "độ nguyên dương a_1, a_2, ..., a_N (các tọa độ có thể lên tới 10^9 và chưa theo thứ tự). "
            "Để đánh giá tổng quãng đường kết nối mạng lưới, kỹ sư giao thông cần tính tổng khoảng "
            "cách tuyệt đối |a_i - a_j| trên tất cả các cặp hai trạm bất kỳ (1 <= i < j <= N). Với "
            "N lên tới 10^5, tổng khoảng cách này bằng bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1..a_N. Tính tổng sum_{1 <= i < j <= N} |a_i - a_j|."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng khoảng cách giữa tất cả các cặp phần tử.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "4\n2 8 5 1",
                "explanation": (
                    "Sắp xếp thành 1, 2, 5, 8; các khoảng cách từng cặp là (2-1)=1, (5-1)=4, (8-1)=7, (5-2)=3, (8-2)=6 và (8-5)=3. "
                    "Tổng của sáu khoảng cách này là 1 + 4 + 7 + 3 + 6 + 3 = 24."
                ),
            },
            {
                "input": "3\n10 10 25",
                "explanation": (
                    "Ba cặp có khoảng cách lần lượt là |10 - 10| = 0, |25 - 10| = 15 và |25 - 10| = 15. "
                    "Tổng khoảng cách bằng 30."
                ),
            },
        ],
        "steps": [
            "Sắp xếp mảng tọa độ A theo thứ tự tăng dần: khi đó mọi cặp i < j đều có |A[j] - A[i]| = A[j] - A[i].",
            "Nhận xét phần tử A[i] (0-based) lớn hơn đúng i phần tử đứng trước nó (được cộng +A[i] đúng i lần) và nhỏ hơn đúng (N - 1 - i) phần tử đứng sau nó (bị trừ -A[i] đúng N - 1 - i lần).",
            "Tổng cần tìm chính là sum(A[i] * (2 * i - N + 1)) cho i từ 0 đến N - 1 trong thời gian O(N log N).",
        ],
        "solution": (
            "# Sắp xếp tăng dần rồi cộng đóng góp A[i] * (2 * i - N + 1) trong O(N log N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "tong = 0\n"
            "for i in range(n):\n"
            "    tong += a[i] * (2 * i - n + 1)\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n2 8 5 1", 1),
            ("3\n10 10 25", 1),
            ("2\n100 100", 1),
            ("5\n1 2 3 4 5", 1),
            ("500\n" + " ".join(str((i * 19) % 5000 + 1) for i in range(500)), 2),
            ("10000\n" + " ".join(["1"] * 5000 + ["1000000000"] * 5000), 2),
            ("50000\n" + " ".join(str((i * 12345) % 1000000000 + 1) for i in range(50000)), 2),
            ("100000\n" + " ".join(["1000000000"] * 100000), 2),
            ("80000\n" + " ".join(str(i * 10000 + 1) for i in range(80000)), 2),
            ("100000\n" + " ".join(str((i % 2) * 999999999 + 1) for i in range(100000)), 2),
        ],
    },
]
