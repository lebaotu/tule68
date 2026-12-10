# -*- coding: utf-8 -*-
"""
Đợt 16a: 32 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: so-hoc (SH096–SH103), chu-so (CS096–CS103),
xau-ky-tu (XK096–XK103), danh-sach (DL096–DL103).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM SO-HOC (8 bài: SH096 - SH103)
    # ------------------------------------------------------------------

    # 1. SH096
    {
        "id": "SH096",
        "title": "Đếm ước chia hết cho 3 và ước không chia hết cho 3",
        "filename": "UOCCHIA3KHONG3.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại buổi thực hành toán học của Trường Tiểu học Huỳnh Ngọc Huệ, cô giáo phát cho "
            "nhóm Minh Khang một tấm thẻ mang số nguyên dương N. Nhóm bạn cần liệt kê tất cả các "
            "ước nguyên dương của N rồi chia chúng thành hai bảng màu: bảng xanh ghi những ước chia "
            "hết cho 3, còn bảng vàng ghi những ước không chia hết cho 3. Với N có thể lên tới một "
            "triệu, hai bảng xanh và vàng lần lượt có bao nhiêu số?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số lượng ước nguyên dương chia hết cho 3 và số lượng ước "
            "nguyên dương không chia hết cho 3 của N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số ước chia hết cho 3 và số ước không chia hết cho 3.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "18",
                "explanation": (
                    "Các ước nguyên dương của 18 gồm 1, 2, 3, 6, 9 và 18. "
                    "Trong đó có 4 ước chia hết cho 3 (3, 6, 9, 18) và 2 ước không chia hết cho 3 (1, 2), in 4 2."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Các ước của 20 là 1, 2, 4, 5, 10 và 20, không có ước nào chia hết cho 3. "
                    "Vì vậy số ước chia hết cho 3 là 0 và không chia hết cho 3 là 6, in 0 6."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo hai bộ đếm chia3 = 0, khong3 = 0.",
            "Duyệt ước thử u từ 1 đến căn bậc hai của N: nếu N % u == 0 thì xét u và ước đối ứng v = N // u (nếu v != u).",
            "Mỗi ước tìm được nếu chia hết cho 3 thì tăng chia3, ngược lại tăng khong3; cuối cùng in chia3 và khong3.",
        ],
        "solution": (
            "# Duyệt các ước của N trong O(sqrt(N)) và phân loại theo chia hết cho 3\n"
            "n = int(input())\n"
            "chia3 = 0\n"
            "khong3 = 0\n"
            "u = 1\n"
            "while u * u <= n:\n"
            "    if n % u == 0:\n"
            "        if u % 3 == 0:\n"
            "            chia3 += 1\n"
            "        else:\n"
            "            khong3 += 1\n"
            "        v = n // u\n"
            "        if v != u:\n"
            "            if v % 3 == 0:\n"
            "                chia3 += 1\n"
            "            else:\n"
            "                khong3 += 1\n"
            "    u += 1\n"
            "print(chia3, khong3)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("18", 1),
            ("20", 1),
            ("1", 1),
            ("27", 1),
            ("720", 2),
            ("720720", 2),
            ("999999", 2),
            ("1000000", 2),
            ("531441", 2),
            ("999983", 2),
        ],
    },

    # 2. SH097
    {
        "id": "SH097",
        "title": "Hai số nguyên tố gần nhất kẹp hai phía của N",
        "filename": "NGUYENTOCANBIEN.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên đường chạy ven biển phường Sơn Trà, các cột mốc số nguyên tố được sơn màu xanh "
            "nổi bật để vận động viên dễ nhận biết. Khi Bảo Châu dừng nghỉ chân đúng tại cột mốc "
            "ghi số nguyên dương N (N >= 4), bạn ấy muốn biết cột mốc số nguyên tố gần nhất nằm "
            "phía sau mình (nhỏ hơn hẳn N) và cột mốc số nguyên tố gần nhất nằm phía trước mình "
            "(lớn hơn hẳn N) mang hai số nào?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 4). Tìm số nguyên tố lớn nhất nhỏ hơn hẳn N và số nguyên "
            "tố nhỏ nhất lớn hơn hẳn N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên tố cách nhau một dấu cách lần lượt là số nhỏ hơn N và số lớn hơn N gần nhất.",
        "constraints": "4 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 4 <= N <= 1 000.",
            "Subtest 2 (60%): 4 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Giảm dần từ 9 xuống gặp số nguyên tố đầu tiên là 7; tăng dần từ 11 lên gặp ngay số nguyên tố 11. "
                    "Do đó hai số nguyên tố kẹp quanh 10 là 7 và 11, in 7 11."
                ),
            },
            {
                "input": "17",
                "explanation": (
                    "Mặc dù 17 là số nguyên tố nhưng đề yêu cầu lấy nhỏ hơn hẳn 17 và lớn hơn hẳn 17. "
                    "Hai số nguyên tố gần nhất ở hai phía của 17 là 13 và 19 nên in 13 19."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N; bắt đầu tìm số nguyên tố bên trái bằng cách giảm dần p = N - 1 cho tới khi p là số nguyên tố.",
            "Bắt đầu tìm số nguyên tố bên phải bằng cách tăng dần q = N + 1 cho tới khi q là số nguyên tố.",
            "Mỗi lần kiểm tra số nguyên tố cho x chỉ cần thử chia 2 và các số lẻ từ 3 đến căn bậc hai của x; cuối cùng in p và q.",
        ],
        "solution": (
            "# Dò lùi từ N - 1 và dò tiến từ N + 1 tìm hai số nguyên tố gần N nhất\n"
            "n = int(input())\n"
            "p = n - 1\n"
            "while True:\n"
            "    ok = p >= 2\n"
            "    if p > 2 and p % 2 == 0:\n"
            "        ok = False\n"
            "    else:\n"
            "        d = 3\n"
            "        while d * d <= p:\n"
            "            if p % d == 0:\n"
            "                ok = False\n"
            "                break\n"
            "            d += 2\n"
            "    if ok:\n"
            "        break\n"
            "    p -= 1\n"
            "q = n + 1\n"
            "while True:\n"
            "    ok = q >= 2\n"
            "    if q > 2 and q % 2 == 0:\n"
            "        ok = False\n"
            "    else:\n"
            "        d = 3\n"
            "        while d * d <= q:\n"
            "            if q % d == 0:\n"
            "                ok = False\n"
            "                break\n"
            "            d += 2\n"
            "    if ok:\n"
            "        break\n"
            "    q += 1\n"
            "print(p, q)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("17", 1),
            ("4", 1),
            ("100", 1),
            ("1000", 2),
            ("50000", 2),
            ("370262", 2),
            ("999983", 2),
            ("1000000", 2),
            ("777777", 2),
        ],
    },

    # 3. SH098
    {
        "id": "SH098",
        "title": "Kiểm tra bộ ba số đôi một nguyên tố cùng nhau",
        "filename": "BO3NGUYENTOCUNG.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong xưởng cơ khí nhỏ tại phường Hòa Khánh, chú kỹ sư lắp ba bánh răng ăn khớp có "
            "số răng lần lượt là A, B và C. Để các răng mòn đều tuyệt đối theo thời gian, bộ ba số "
            "răng này phải đôi một nguyên tố cùng nhau, nghĩa là ước chung lớn nhất của từng cặp "
            "(A, B), (B, C) và (A, C) đều phải bằng đúng 1. Chú nhờ em kiểm tra xem bộ ba bánh răng "
            "(A, B, C) hiện tại có đạt chuẩn hay không?"
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B, C. Kiểm tra xem gcd(A, B) == 1, gcd(B, C) == 1 và "
            "gcd(A, C) == 1 có đồng thời xảy ra hay không."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra YES nếu A, B, C đôi một nguyên tố cùng nhau, ngược lại in ra NO.",
        "constraints": "2 <= A, B, C <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A, B, C <= 1 000.",
            "Subtest 2 (60%): 2 <= A, B, C <= 10^6.",
        ],
        "examples": [
            {
                "input": "8 15 49",
                "explanation": (
                    "Ước chung lớn nhất của (8, 15), (15, 49) và (8, 49) đều bằng 1 vì tập thừa số nguyên tố lần lượt là {2}, {3, 5} và {7}. "
                    "Ba số đôi một nguyên tố cùng nhau nên in YES."
                ),
            },
            {
                "input": "6 10 15",
                "explanation": (
                    "Tuy ước chung lớn nhất của cả ba số bằng 1 nhưng cặp (6, 10) có ước chung là 2 > 1. "
                    "Do không đôi một nguyên tố cùng nhau nên kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương A, B, C.",
            "Lần lượt tính ba ước chung lớn nhất g1 = gcd(A, B), g2 = gcd(B, C), g3 = gcd(A, C) bằng thuật toán Euclid.",
            "Kiểm tra nếu g1 == 1 and g2 == 1 and g3 == 1 thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Kiểm tra từng cặp (A, B), (B, C), (A, C) đều có ƯCLN bằng 1\n"
            "a, b, c = map(int, input().split())\n"
            "cap = [(a, b), (b, c), (a, c)]\n"
            "ok = True\n"
            "for x, y in cap:\n"
            "    while y > 0:\n"
            "        x, y = y, x % y\n"
            "    if x != 1:\n"
            "        ok = False\n"
            "        break\n"
            "if ok:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 15 49", 1),
            ("6 10 15", 1),
            ("7 11 13", 1),
            ("9 16 25", 1),
            ("999983 999979 999961", 2),
            ("524288 531441 390625", 2),
            ("1000000 999999 999997", 2),
            ("999998 999999 1000000", 2),
            ("143 221 323", 2),
            ("35 77 143", 2),
        ],
    },

    # 4. SH099
    {
        "id": "SH099",
        "title": "Tổng bình phương các ước nguyên dương của N",
        "filename": "TONGBINHUOC.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong dự án thiết kế gạch men trang trí tại phường Cẩm Lệ, một tấm ván diện tích N "
            "được liệt kê tất cả các ước nguyên dương d của N, rồi với mỗi ước d người ta cắt thử "
            "một ô gạch hình vuông có cạnh đúng bằng d (diện tích d^2). Nhà thiết kế muốn tính tổng "
            "diện tích của tất cả các ô gạch hình vuông đó (tức tổng d^2 trên mọi ước d của N), lấy "
            "phần dư khi chia cho 10^9 + 7. Giá trị này bằng bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính tổng bình phương của mọi ước nguyên dương của N rồi lấy "
            "phần dư khi chia cho 1 000 000 007."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra phần dư của tổng bình phương các ước của N khi chia cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Số 6 có bốn ước nguyên dương là 1, 2, 3 và 6. "
                    "Tổng bình phương của chúng là 1 + 4 + 9 + 36 = 50."
                ),
            },
            {
                "input": "9",
                "explanation": (
                    "Các ước của 9 gồm 1, 3 và 9 (chú ý ước 3 chỉ tính một lần). "
                    "Tổng bình phương bằng 1 + 9 + 81 = 91."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và đặt biến tong = 0, mod = 10^9 + 7.",
            "Duyệt u từ 1 đến căn bậc hai của N: nếu N % u == 0 thì cộng u * u vào tong; nếu ước đối ứng v = N // u khác u thì cộng thêm v * v vào tong.",
            "Lấy tong % mod sau mỗi lần cộng và in ra kết quả cuối cùng.",
        ],
        "solution": (
            "# Duyệt từng cặp ước (u, N // u) trong O(sqrt(N)) và cộng bình phương theo modulo 10^9 + 7\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "tong = 0\n"
            "u = 1\n"
            "while u * u <= n:\n"
            "    if n % u == 0:\n"
            "        tong = (tong + u * u) % mod\n"
            "        v = n // u\n"
            "        if v != u:\n"
            "            tong = (tong + v * v) % mod\n"
            "    u += 1\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6", 1),
            ("9", 1),
            ("1", 1),
            ("12", 1),
            ("1000", 2),
            ("720720", 2),
            ("999983", 2),
            ("1000000", 2),
            ("998001", 2),
            ("831600", 2),
        ],
    },

    # 5. SH100
    {
        "id": "SH100",
        "title": "Đếm cách biểu diễn N thành tổng hai số chính phương dương",
        "filename": "PHANTICH2CP.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong trò chơi ghép hai mảnh vườn hình vuông ở phường An Hải, đội thiết kế muốn tạo "
            "tổng diện tích đúng bằng N mét vuông từ hai mảnh vuông có cạnh nguyên dương a và b "
            "(1 <= a <= b, tức a^2 + b^2 = N). Họ muốn biết có tất cả bao nhiêu cặp kích thước "
            "(a, b) thỏa mãn, đồng thời ghi lại độ dài cạnh a nhỏ nhất có thể (nếu không tách được "
            "cách nào thì ghi 0 0). Cặp số liệu thu được là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số cặp số nguyên dương (a, b) thỏa mãn 1 <= a <= b và "
            "a^2 + b^2 = N; in số cách đếm được và giá trị a nhỏ nhất (hoặc 0 0 nếu không có)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số cách biểu diễn và giá trị a nhỏ nhất (0 0 nếu không có).",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "50",
                "explanation": (
                    "Số 50 phân tích thành tổng hai bình phương dương theo 2 cách là 1^2 + 7^2 và 5^2 + 5^2. "
                    "Có 2 cách biểu diễn và cạnh a nhỏ nhất bằng 1 nên in 2 1."
                ),
            },
            {
                "input": "25",
                "explanation": (
                    "Duy nhất cặp số nguyên dương (3, 4) thỏa mãn 3^2 + 4^2 = 9 + 16 = 25 (không tính 0^2 + 5^2 vì cạnh phải dương). "
                    "Có 1 cách và giá trị a nhỏ nhất là 3, kết quả là 1 3."
                ),
            },
        ],
        "steps": [
            "Đọc N, khởi tạo biến đếm dem = 0 và min_a = 0.",
            "Duyệt a từ 1 sao cho 2 * a * a <= N (đảm bảo a <= b): tính phần còn lại rem = N - a * a và căn nguyên b = int(rem ** 0.5).",
            "Nếu b * b == rem thì tìm được một cặp (a, b): tăng dem lên 1 và gán min_a = a nếu đây là cặp đầu tiên; cuối cùng in dem và min_a.",
        ],
        "solution": (
            "# Duyệt cạnh nhỏ a sao cho 2 * a^2 <= N và kiểm tra N - a^2 có là số chính phương\n"
            "n = int(input())\n"
            "dem = 0\n"
            "min_a = 0\n"
            "a = 1\n"
            "while 2 * a * a <= n:\n"
            "    rem = n - a * a\n"
            "    b = int(rem ** 0.5)\n"
            "    if b * b == rem:\n"
            "        dem += 1\n"
            "        if min_a == 0:\n"
            "            min_a = a\n"
            "    a += 1\n"
            "print(dem, min_a)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("50", 1),
            ("25", 1),
            ("3", 1),
            ("65", 1),
            ("1105", 2),
            ("32045", 2),
            ("552500", 2),
            ("999999", 2),
            ("1000000", 2),
            ("650000", 2),
        ],
    },

    # 6. SH101
    {
        "id": "SH101",
        "title": "Số mũ của hai số nguyên tố trong tích đoạn liên tiếp",
        "filename": "BACPMU_DOANAB.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong bài tập số học nâng cao của đội tuyển Tin học phường Hải Châu, học sinh xét "
            "tích tất cả các số nguyên liên tiếp từ L đến R, ký hiệu T = L × (L + 1) × ... × R. "
            "Cho trước hai số nguyên tố phân biệt P và Q, hệ thống cần tính nhanh số mũ lớn nhất "
            "của P và số mũ lớn nhất của Q xuất hiện trong phân tích thừa số nguyên tố của T. Với "
            "L và R có thể lên tới 10^12, hãy tìm cặp hai số mũ này."
        ),
        "requirement": (
            "Cho L, R (1 <= L <= R <= 10^12) và hai số nguyên tố phân biệt P, Q. Tìm số mũ lớn nhất "
            "e_P sao cho P^{e_P} chia hết L*(L+1)*...*R và số mũ lớn nhất e_Q sao cho Q^{e_Q} chia hết tích đó."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương L, R, P, Q cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số mũ của P và số mũ của Q trong tích đoạn [L, R].",
        "constraints": "1 <= L <= R <= 10^12; 2 <= P, Q <= 10^6 (P, Q nguyên tố).",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^4; 2 <= P, Q <= 100.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12; 2 <= P, Q <= 10^6.",
        ],
        "examples": [
            {
                "input": "4 10 2 3",
                "explanation": (
                    "Tích 4×5×6×7×8×9×10 bằng thương của giai thừa 10 chia giai thừa 3; trong giai thừa 10 có 8 thừa số 2 và 4 thừa số 3, còn trong giai thừa 3 có 1 thừa số 2 và 1 thừa số 3. "
                    "Hiệu hai số mũ cho kết quả 7 thừa số 2 và 3 thừa số 3, in 7 3."
                ),
            },
            {
                "input": "5 12 5 7",
                "explanation": (
                    "Trong đoạn từ 5 đến 12, các bội của 5 là 5 và 10 đóng góp tổng cộng 2 thừa số 5. "
                    "Chỉ có duy nhất số 7 chia hết cho 7 nên số mũ của 7 bằng 1, kết quả là 2 1."
                ),
            },
        ],
        "steps": [
            "Nhận xét tích L × ... × R bằng R! // (L - 1)!, nên số mũ của số nguyên tố p trong tích bằng v_p(R!) - v_p((L - 1)!).",
            "Áp dụng công thức Legendre: v_p(X!) = X // p + X // p^2 + X // p^3 + ... cho đến khi lũy thừa vượt X.",
            "Tính cặp (v_P(R!) - v_P((L - 1)!)) và (v_Q(R!) - v_Q((L - 1)!)) trong O(log R) rồi in ra.",
        ],
        "solution": (
            "# Áp dụng công thức Legendre tính hiệu số mũ trong R! và (L - 1)! cho cả P và Q\n"
            "l, r, p, q = map(int, input().split())\n"
            "kq = []\n"
            "for prime in (p, q):\n"
            "    sr = 0\n"
            "    t = r\n"
            "    while t >= prime:\n"
            "        t //= prime\n"
            "        sr += t\n"
            "    sl = 0\n"
            "    t = l - 1\n"
            "    while t >= prime:\n"
            "        t //= prime\n"
            "        sl += t\n"
            "    kq.append(sr - sl)\n"
            "print(kq[0], kq[1])"
        ),
        "starterCode": (
            "l, r, p, q = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 10 2 3", 1),
            ("5 12 5 7", 1),
            ("1 100 2 5", 1),
            ("10 25 3 11", 1),
            ("1 1000000 2 3", 2),
            ("1 1000000000000 2 5", 2),
            ("500000000000 1000000000000 3 7", 2),
            ("123456789 987654321012 999983 2", 2),
            ("1000000000000 1000000000000 2 5", 2),
            ("999999000000 1000000000000 13 17", 2),
        ],
    },

    # 7. SH102
    {
        "id": "SH102",
        "title": "Đếm số có lượng ước lẻ và lượng ước chẵn trong đoạn lớn",
        "filename": "DEMUOCLECHAN.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trên dãy hành lang dài đánh số các tủ đồ từ L đến R (có thể lên tới 10^12), mỗi số tủ "
            "x được gán nhãn 'Lẻ' nếu tổng số lượng ước nguyên dương của x là một số lẻ, và gán nhãn "
            "'Chẵn' nếu tổng số lượng ước nguyên dương của x là một số chẵn. Nhóm học sinh Trường "
            "Tiểu học Huỳnh Ngọc Huệ phát hiện quy luật rất gọn để đếm ngay lập tức trong đoạn [L, R] "
            "có bao nhiêu tủ mang nhãn 'Lẻ' và bao nhiêu tủ mang nhãn 'Chẵn'. Hai con số đó là bao nhiêu?"
        ),
        "requirement": (
            "Cho đoạn [L, R]. Đếm số lượng số nguyên trong [L, R] có số ước nguyên dương là số lẻ "
            "và số lượng số nguyên trong [L, R] có số ước nguyên dương là số chẵn."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số lượng số có số ước lẻ và số có số ước chẵn.",
        "constraints": "1 <= L <= R <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^4.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12.",
        ],
        "examples": [
            {
                "input": "1 10",
                "explanation": (
                    "Một số có số lượng ước lẻ khi và chỉ khi nó là số chính phương; trong [1, 10] có 3 số chính phương là 1, 4 và 9. "
                    "Còn lại 10 - 3 = 7 số có số lượng ước chẵn nên in 3 7."
                ),
            },
            {
                "input": "5 20",
                "explanation": (
                    "Trong 16 số từ 5 đến 20 chỉ có 2 số chính phương là 9 và 16 nên có 2 số mang lượng ước lẻ. "
                    "14 số còn lại đều có lượng ước chẵn, kết quả là 2 14."
                ),
            },
        ],
        "steps": [
            "Nhận xét các ước của x luôn ghép thành từng cặp (u, x // u), chỉ trừ khi u == x // u (tức x là số chính phương) nên x có số ước lẻ khi và chỉ khi x là số chính phương.",
            "Tính căn nguyên chính xác a = ceil(sqrt(L)) và b = floor(sqrt(R)) (kiểm tra hiệu chỉnh ±1 bằng phép nhân nguyên để tránh sai số số thực với 10^12).",
            "Số lượng số có số ước lẻ là uoc_le = max(0, b - a + 1), còn số lượng số có số ước chẵn là (R - L + 1) - uoc_le.",
        ],
        "solution": (
            "# Số có lượng ước lẻ chính là số chính phương; đếm số chính phương trong [L, R] bằng O(1)\n"
            "l, r = map(int, input().split())\n"
            "a = int(l ** 0.5)\n"
            "while a * a < l:\n"
            "    a += 1\n"
            "while a > 0 and (a - 1) * (a - 1) >= l:\n"
            "    a -= 1\n"
            "b = int(r ** 0.5)\n"
            "while (b + 1) * (b + 1) <= r:\n"
            "    b += 1\n"
            "while b * b > r:\n"
            "    b -= 1\n"
            "le = b - a + 1 if b >= a else 0\n"
            "chan = (r - l + 1) - le\n"
            "print(le, chan)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 10", 1),
            ("5 20", 1),
            ("1 1", 1),
            ("2 3", 1),
            ("1 10000", 2),
            ("1 1000000000000", 2),
            ("999999999999 1000000000000", 2),
            ("100000000001 999999999999", 2),
            ("123456789012 987654321098", 2),
            ("999998000001 1000000000000", 2),
        ],
    },

    # 8. SH103
    {
        "id": "SH103",
        "title": "Rút lũy thừa của 2 và phần lẻ của ước chung lớn nhất",
        "filename": "RUTLUYTHUA2.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong thuật toán xử lý tín hiệu nhị phân tại phòng STEM phường Liên Chiểu, mỗi cặp "
            "số nguyên dương lớn (A, B) được phân tích bước đầu bằng cách rút sạch thừa số 2 khỏi "
            "mỗi số. Cụ thể, máy đếm số lần chia hết cho 2 liên tiếp của A (gọi là k), số lần chia "
            "hết cho 2 liên tiếp của B (gọi là m), rồi lấy phần lẻ còn lại của A và phần lẻ còn lại "
            "của B để tìm ước chung lớn nhất lẻ g. Hãy tính bộ ba giá trị (k, m, g)."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B. Tìm số mũ k lớn nhất sao cho 2^k | A, số mũ m lớn nhất "
            "sao cho 2^m | B, và ước chung lớn nhất g của (A // 2^k) và (B // 2^m)."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách lần lượt là k, m và g.",
        "constraints": "1 <= A, B <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B <= 10^12.",
        ],
        "examples": [
            {
                "input": "48 72",
                "explanation": (
                    "Số 48 = 2^4 × 3 nên k = 4 và phần lẻ là 3; số 72 = 2^3 × 9 nên m = 3 và phần lẻ là 9. "
                    "Ước chung lớn nhất của 3 và 9 bằng 3 nên kết quả là 4 3 3."
                ),
            },
            {
                "input": "40 35",
                "explanation": (
                    "Số 40 = 2^3 × 5 cho k = 3 và phần lẻ 5; số 35 là số lẻ nên m = 0 và phần lẻ 35. "
                    "Ước chung lớn nhất của 5 và 35 bằng 5 nên in 3 0 5."
                ),
            },
        ],
        "steps": [
            "Đọc A, B; dùng vòng lặp chia liên tục A cho 2 khi A chẵn để đếm số mũ k và thu được phần lẻ oa.",
            "Tương tự chia liên tục B cho 2 khi B chẵn để đếm số mũ m và thu được phần lẻ ob.",
            "Tính ước chung lớn nhất g của oa và ob bằng thuật toán Euclid rồi in k, m và g.",
        ],
        "solution": (
            "# Rút hết thừa số 2 ở A và B rồi tìm ƯCLN của hai phần lẻ còn lại\n"
            "a, b = map(int, input().split())\n"
            "k = 0\n"
            "while a % 2 == 0:\n"
            "    a //= 2\n"
            "    k += 1\n"
            "m = 0\n"
            "while b % 2 == 0:\n"
            "    b //= 2\n"
            "    m += 1\n"
            "x, y = a, b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "print(k, m, x)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("48 72", 1),
            ("40 35", 1),
            ("1 1", 1),
            ("64 128", 1),
            ("100000 50000", 2),
            ("1000000000000 750000000000", 2),
            ("549755813888 274877906944", 2),
            ("999999999999 333333333333", 2),
            ("879609302220 439804651110", 2),
            ("123456789012 987654321096", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM CHU-SO (8 bài: CS096 - CS103)
    # ------------------------------------------------------------------

    # 9. CS096
    {
        "id": "CS096",
        "title": "Ghép số nhỏ nhất và lớn nhất giữ nguyên số chữ số",
        "filename": "XEPCSNHOLON.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ toán tư duy tại phường Ngũ Hành Sơn, cô giáo viết một số nguyên dương N lên "
            "bảng và yêu cầu các bạn sắp xếp lại đúng các chữ số của N để tạo thành hai số mới có "
            "cùng số chữ số với N (không được đặt chữ số 0 ở vị trí đầu tiên bên trái): một số nhỏ "
            "nhất có thể và một số lớn nhất có thể. Với số N cho trước, hai số nhỏ nhất và lớn nhất "
            "ấy lần lượt là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 10). Sắp xếp lại các chữ số của N để tạo số nhỏ nhất (không "
            "bắt đầu bằng chữ số 0) và số lớn nhất có cùng số chữ số với N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số nhỏ nhất và số lớn nhất tạo được.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 10 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "3051",
                "explanation": (
                    "Bốn chữ số sắp tăng dần là 0, 1, 3, 5; để không có số 0 ở đầu ta đưa chữ số khác 0 nhỏ nhất là 1 lên đầu được 1035. "
                    "Xếp giảm dần thu được số lớn nhất là 5310, in 1035 5310."
                ),
            },
            {
                "input": "4200",
                "explanation": (
                    "Đưa chữ số khác 0 nhỏ nhất là 2 lên đầu rồi xếp hai số 0 và số 4 tạo ra số nhỏ nhất 2004. "
                    "Xếp giảm dần các chữ số cho số lớn nhất là 4200, kết quả là 2004 4200."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng danh sách các chữ số và sắp xếp tăng dần thành ds.",
            "Tạo số lớn nhất bằng cách ghép ngược danh sách ds từ cuối về đầu.",
            "Tạo số nhỏ nhất bằng cách tìm chỉ số đầu tiên pos có ds[pos] != '0', hoán đổi ds[0] với ds[pos] (nếu pos > 0) rồi ghép lại.",
        ],
        "solution": (
            "# Sắp xếp tăng dần các chữ số, đảo ngược để lấy số lớn nhất và đổi chữ số khác 0 đầu tiên lên đầu\n"
            "ds = sorted(list(input().strip()))\n"
            "lon = ''.join(reversed(ds))\n"
            "pos = 0\n"
            "while ds[pos] == '0':\n"
            "    pos += 1\n"
            "ds[0], ds[pos] = ds[pos], ds[0]\n"
            "nho = ''.join(ds)\n"
            "print(nho, lon)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3051", 1),
            ("4200", 1),
            ("10", 1),
            ("9876", 1),
            ("100000", 2),
            ("1000000", 2),
            ("908070", 2),
            ("555555", 2),
            ("314159", 2),
            ("700012", 2),
        ],
    },

    # 10. CS097
    {
        "id": "CS097",
        "title": "Đổi số thập phân sang hệ bát phân và thập lục phân",
        "filename": "DOICO8VA16.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong buổi làm quen với các hệ đếm máy tính của câu lạc bộ Tin học Trường Tiểu học "
            "Huỳnh Ngọc Huệ, thầy giáo viết số nguyên dương N ở hệ thập phân quen thuộc và hướng "
            "dẫn học sinh đổi N sang hai hệ đếm quan trọng khác là hệ bát phân (cơ số 8, dùng các "
            "chữ số 0..7) và hệ thập lục phân (cơ số 16, dùng 0..9 và A..F in hoa). Em hãy in ra "
            "biểu diễn của N trong hệ cơ số 8 và hệ cơ số 16."
        ),
        "requirement": (
            "Cho số nguyên dương N ở hệ thập phân. Chuyển N sang chuỗi biểu diễn ở hệ cơ số 8 và "
            "hệ cơ số 16 (chữ cái in hoa A..F), in cách nhau bởi một dấu cách."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra biểu diễn hệ 8 và hệ 16 (in hoa) của N, cách nhau bởi một dấu cách.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "255",
                "explanation": (
                    "Chia 255 liên tiếp cho 8 được các số dư 7, 7, 3 nên hệ 8 là 377. "
                    "Chia 255 liên tiếp cho 16 được hai số dư 15 ứng với chữ F nên hệ 16 là FF, in 377 FF."
                ),
            },
            {
                "input": "42",
                "explanation": (
                    "Vì 42 = 5 × 8 + 2 nên hệ 8 là 52, và 42 = 2 × 16 + 10 nên hệ 16 là 2A. "
                    "Chương trình in ra 52 2A."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và chuẩn bị bảng ký tự '0123456789ABCDEF'.",
            "Dùng vòng lặp chia nguyên cho 8 lấy dư liên tiếp để thu các chữ số hệ bát phân từ cuối về đầu rồi đảo ngược.",
            "Tương tự dùng vòng lặp chia nguyên cho 16 lấy dư liên tiếp và tra bảng ký tự để thu chuỗi hệ thập lục phân in hoa rồi in cả hai.",
        ],
        "solution": (
            "# Chuyển đổi thủ công bằng phép chia lấy dư cho 8 và cho 16\n"
            "n = int(input())\n"
            "bang = '0123456789ABCDEF'\n"
            "tam = n\n"
            "he8 = []\n"
            "while tam > 0:\n"
            "    he8.append(bang[tam % 8])\n"
            "    tam //= 8\n"
            "he8.reverse()\n"
            "tam = n\n"
            "he16 = []\n"
            "while tam > 0:\n"
            "    he16.append(bang[tam % 16])\n"
            "    tam //= 16\n"
            "he16.reverse()\n"
            "print(''.join(he8), ''.join(he16))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("255", 1),
            ("42", 1),
            ("1", 1),
            ("512", 1),
            ("1000", 2),
            ("4095", 2),
            ("65536", 2),
            ("999999", 2),
            ("1000000", 2),
            ("654321", 2),
        ],
    },

    # 11. CS098
    {
        "id": "CS098",
        "title": "Lặp cộng số đảo ngược cho tới khi đạt số đối xứng",
        "filename": "CONGDAODOIXUNG.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong trò chơi phép cộng gương ở phường Thanh Khê, người chơi bắt đầu từ một số nguyên "
            "dương N. Nếu số hiện tại chưa phải là số đối xứng (đọc xuôi khác đọc ngược), ta cộng "
            "số đó với số viết ngược các chữ số của chính nó để tạo số mới, rồi lặp lại cho tới khi "
            "thu được số đối xứng thì dừng. Biết mọi dữ liệu thử nghiệm đều dừng sau không quá 20 "
            "bước, hãy tính số bước thực hiện và số đối xứng cuối cùng thu được."
        ),
        "requirement": (
            "Cho số nguyên dương N. Lặp thao tác N = N + reverse(N) cho tới khi N là số đối xứng "
            "(nếu ban đầu đã đối xứng thì 0 bước). In số bước và số đối xứng đạt được."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số bước thực hiện và số đối xứng thu được.",
        "constraints": "10 <= N <= 10^5 (đảm bảo hội tụ trong tối đa 20 bước).",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "57",
                "explanation": (
                    "Bước 1: 57 + 75 = 132 (chưa đối xứng). Bước 2: 132 + 231 = 363 là số đối xứng nên dừng. "
                    "Mất 2 bước và thu được 363, in 2 363."
                ),
            },
            {
                "input": "121",
                "explanation": (
                    "Số 121 ngay từ đầu đã đọc xuôi ngược giống nhau nên không cần thực hiện bước cộng nào. "
                    "Kết quả là 0 121."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N, đặt x = N và biến đếm buoc = 0.",
            "Trong khi chuỗi str(x) khác chuỗi đảo ngược str(x)[::-1]: cập nhật x = x + int(str(x)[::-1]) và tăng buoc lên 1.",
            "Khi vòng lặp dừng, in ra buoc và x.",
        ],
        "solution": (
            "# Lặp cộng số đảo ngược cho tới khi chuỗi chữ số trùng với bản đảo ngược\n"
            "x = int(input())\n"
            "buoc = 0\n"
            "while True:\n"
            "    s = str(x)\n"
            "    rev = s[::-1]\n"
            "    if s == rev:\n"
            "        break\n"
            "    x += int(rev)\n"
            "    buoc += 1\n"
            "print(buoc, x)"
        ),
        "starterCode": (
            "x = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("57", 1),
            ("121", 1),
            ("87", 1),
            ("19", 1),
            ("78", 2),
            ("59", 2),
            ("1234", 2),
            ("9876", 2),
            ("10000", 2),
            ("54321", 2),
        ],
    },

    # 12. CS099
    {
        "id": "CS099",
        "title": "Đếm vị trí cắt xâu chữ số để hai nửa có tổng chia hết cho K",
        "filename": "CATTONGCSCHIAK.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên băng giấy dài ghi một dãy các chữ số S (độ dài tối đa 10 000 chữ số), cô giáo "
            "muốn cắt băng giấy bằng đúng một nhát kéo thành hai phần khác rỗng (phần trái gồm i "
            "chữ số đầu và phần phải gồm phần còn lại) sao cho tổng các chữ số ở phần trái và tổng "
            "các chữ số ở phần phải đều đồng thời chia hết cho số nguyên dương K. Hỏi có bao nhiêu "
            "vị trí cắt hợp lệ trên băng giấy S?"
        ),
        "requirement": (
            "Cho số nguyên dương K và xâu chữ số S. Đếm số chỉ số i (1 <= i <= |S| - 1) sao cho "
            "tổng chữ số của S[0..i-1] chia hết cho K và tổng chữ số của S[i..|S|-1] cũng chia hết cho K."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương K. Dòng thứ hai chứa xâu chữ số S.",
        "outputDesc": "In ra một số nguyên duy nhất là số vị trí cắt thỏa mãn.",
        "constraints": "2 <= K <= 100; 2 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 100.",
            "Subtest 2 (60%): 2 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "3\n12306",
                "explanation": (
                    "Tổng toàn bộ chữ số là 1 + 2 + 3 + 0 + 6 = 12 chia hết cho 3. "
                    "Các tiền tố có tổng chia hết cho 3 kết thúc ở vị trí 2 (12 -> tổng 3), vị trí 3 (123 -> 6) và vị trí 4 (1230 -> 6), tổng cộng 3 vị trí cắt."
                ),
            },
            {
                "input": "5\n23514",
                "explanation": (
                    "Tổng cả xâu là 15 chia hết cho 5; các tiền tố có tổng chia hết cho 5 dừng sau chữ số thứ 2 (tổng 5) và chữ số thứ 3 (tổng 10). "
                    "Có đúng 2 vị trí cắt hợp lệ."
                ),
            },
        ],
        "steps": [
            "Tính tổng toàn bộ chữ số của S là tong: nếu tong không chia hết cho K thì chắc chắn không tồn tại vị trí cắt nào (in 0 ngay).",
            "Khi tong chia hết cho K, chỉ cần tổng tiền tố bên trái chia hết cho K thì phần còn lại bên phải tự động chia hết cho K.",
            "Duyệt chỉ số i từ 0 đến len(S) - 2, cộng dồn chữ số vào tong_trai và đếm số lần tong_trai % K == 0.",
        ],
        "solution": (
            "# Kiểm tra tổng cả xâu chia hết cho K, rồi đếm các tiền tố thực sự có tổng chia hết cho K\n"
            "k = int(input())\n"
            "s = input().strip()\n"
            "tong = 0\n"
            "for ch in s:\n"
            "    tong += int(ch)\n"
            "if tong % k != 0:\n"
            "    print(0)\n"
            "else:\n"
            "    trai = 0\n"
            "    dem = 0\n"
            "    for i in range(len(s) - 1):\n"
            "        trai += int(s[i])\n"
            "        if trai % k == 0:\n"
            "            dem += 1\n"
            "    print(dem)"
        ),
        "starterCode": (
            "k = int(input())\n"
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n12306", 1),
            ("5\n23514", 1),
            ("4\n123", 1),
            ("2\n2468", 1),
            ("9\n" + "9" * 1000, 2),
            ("7\n" + "124" * 2000, 2),
            ("10\n" + "55" * 4000, 2),
            ("97\n" + "1" * 9700, 2),
            ("13\n" + "454" * 3000 + "1", 2),
            ("3\n" + "3069" * 2500, 2),
        ],
    },

    # 13. CS100
    {
        "id": "CS100",
        "title": "Xóa ít chữ số nhất để ghép được số lớn nhất chia hết cho 3",
        "filename": "XOAKCSMAX.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên bàn ghép số của Trường Tiểu học Huỳnh Ngọc Huệ có một xâu chữ số S chỉ gồm các "
            "chữ số từ 1 đến 9. Em được phép bỏ đi ít chữ số nhất có thể (0, 1 hoặc 2 chữ số) rồi "
            "sắp xếp lại toàn bộ các chữ số còn giữ lại để ghép thành một số nguyên dương lớn nhất "
            "chia hết cho 3 (đảm bảo luôn ghép được ít nhất một chữ số). Hãy tìm số lớn nhất chia "
            "hết cho 3 có thể tạo thành từ các chữ số của S."
        ),
        "requirement": (
            "Cho xâu chữ số S (chỉ gồm '1'..'9', đảm bảo tồn tại tập con khác rỗng có tổng chia hết "
            "cho 3). Chọn tập con các chữ số lớn nhất (nhiều chữ số nhất, rồi giá trị lớn nhất khi "
            "xếp giảm dần) có tổng chia hết cho 3 và in số tạo thành."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu chữ số S (chỉ gồm '1'..'9').",
        "outputDesc": "In ra số nguyên dương lớn nhất chia hết cho 3 ghép được từ tập con chữ số của S.",
        "constraints": "3 <= |S| <= 5 000.",
        "subtests": [
            "Subtest 1 (40%): 3 <= |S| <= 50.",
            "Subtest 2 (60%): 3 <= |S| <= 5 000.",
        ],
        "examples": [
            {
                "input": "8194",
                "explanation": (
                    "Tổng các chữ số là 8 + 1 + 9 + 4 = 22 chia 3 dư 1; chỉ cần bỏ một chữ số nhỏ nhất chia 3 dư 1 là chữ số 1. "
                    "Còn lại ba chữ số 8, 9, 4 sắp xếp giảm dần thành 984 (chia hết cho 3)."
                ),
            },
            {
                "input": "5582",
                "explanation": (
                    "Tổng bằng 20 chia 3 dư 2; chữ số nhỏ nhất chia 3 dư 2 là 2 nên chỉ bỏ chữ số 2. "
                    "Ba chữ số còn lại 5, 5, 8 xếp giảm dần thành số lớn nhất 855."
                ),
            },
        ],
        "steps": [
            "Đếm tần suất từng chữ số 1..9 trong xâu S và tính tổng chữ số tong cùng số dư du = tong % 3.",
            "Nếu du == 1: ưu tiên xóa 1 chữ số nhỏ nhất thuộc nhóm {1, 4, 7}; nếu không có thì xóa 2 chữ số nhỏ nhất thuộc nhóm {2, 5, 8}. Nếu du == 2 làm ngược lại (ưu tiên xóa 1 chữ số thuộc {2, 5, 8}, không có thì xóa 2 chữ số thuộc {1, 4, 7}).",
            "Ghép tất cả các chữ số còn lại theo thứ tự từ 9 giảm dần về 1 để thu được số lớn nhất.",
        ],
        "solution": (
            "# Đếm tần suất chữ số 1..9, bỏ 1 hoặc 2 chữ số nhỏ nhất theo số dư modulo 3 rồi xếp giảm dần\n"
            "s = input().strip()\n"
            "cnt = [0] * 10\n"
            "tong = 0\n"
            "for ch in s:\n"
            "    d = int(ch)\n"
            "    cnt[d] += 1\n"
            "    tong += d\n"
            "du = tong % 3\n"
            "if du == 1:\n"
            "    da_xoa = False\n"
            "    for d in (1, 4, 7):\n"
            "        if cnt[d] > 0:\n"
            "            cnt[d] -= 1\n"
            "            da_xoa = True\n"
            "            break\n"
            "    if not da_xoa:\n"
            "        can = 2\n"
            "        for d in (2, 5, 8):\n"
            "            while cnt[d] > 0 and can > 0:\n"
            "                cnt[d] -= 1\n"
            "                can -= 1\n"
            "elif du == 2:\n"
            "    da_xoa = False\n"
            "    for d in (2, 5, 8):\n"
            "        if cnt[d] > 0:\n"
            "            cnt[d] -= 1\n"
            "            da_xoa = True\n"
            "            break\n"
            "    if not da_xoa:\n"
            "        can = 2\n"
            "        for d in (1, 4, 7):\n"
            "            while cnt[d] > 0 and can > 0:\n"
            "                cnt[d] -= 1\n"
            "                can -= 1\n"
            "kq = []\n"
            "for d in range(9, 0, -1):\n"
            "    if cnt[d] > 0:\n"
            "        kq.append(str(d) * cnt[d])\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8194", 1),
            ("5582", 1),
            ("222", 1),
            ("5858", 1),
            ("1471471", 2),
            ("25825825", 2),
            ("123456789" * 200 + "1", 2),
            ("8888" * 1000 + "5", 2),
            ("741" * 1500 + "44", 2),
            ("963" * 1600 + "22", 2),
        ],
    },

    # 14. CS101
    {
        "id": "CS101",
        "title": "Tổng số chữ số 1 trong biểu diễn nhị phân từ 1 đến N",
        "filename": "TONGBIT1DOAN.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong hệ thống đèn LED báo hiệu mã nhị phân tại phòng thí nghiệm phường An Hải, mỗi "
            "số nguyên dương từ 1 đến N được biểu diễn bằng dãy đèn bật (chữ số 1) và tắt (chữ số "
            "0) trong hệ nhị phân. Để tính tổng điện năng tiêu thụ khi hiển thị lần lượt mọi số từ "
            "1 đến N, kỹ thuật viên cần đếm tổng cộng có bao nhiêu chữ số 1 xuất hiện trên toàn bộ "
            "các biểu diễn nhị phân đó. Với N lên tới 10^12, tổng số chữ số 1 là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính tổng số bit 1 trong biểu diễn nhị phân của tất cả các số "
            "nguyên từ 1 đến N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng số bit 1 từ 1 đến N.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Biểu diễn nhị phân của 1, 2, 3, 4, 5 lần lượt là 1, 10, 11, 100 và 101. "
                    "Số chữ số 1 tương ứng là 1 + 1 + 2 + 1 + 2 = 7."
                ),
            },
            {
                "input": "7",
                "explanation": (
                    "Bảy số đầu từ 1 đến 7 có số bit 1 lần lượt là 1, 1, 2, 1, 2, 2 và 3. "
                    "Cộng tất cả lại thu được 12 bit 1."
                ),
            },
        ],
        "steps": [
            "Xét từng cột bit ứng với lũy thừa p = 1, 2, 4, 8, ... <= N (xét đoạn [0, N] gồm m = N + 1 số).",
            "Ở cột bit có trọng số p, các giá trị bit lặp theo chu kỳ đầy đủ 2*p gồm đúng p số 0 tiếp theo là p số 1.",
            "Số bit 1 ở cột p bằng (m // (2 * p)) * p + max(0, (m % (2 * p)) - p); cộng dồn qua tất cả các cột p <= N trong O(log N).",
        ],
        "solution": (
            "# Đếm số bit 1 theo từng vị trí lũy thừa 2^k trong O(log N)\n"
            "n = int(input())\n"
            "m = n + 1\n"
            "tong = 0\n"
            "p = 1\n"
            "while p <= n:\n"
            "    chu_ky = p * 2\n"
            "    tong += (m // chu_ky) * p\n"
            "    du = m % chu_ky\n"
            "    if du > p:\n"
            "        tong += du - p\n"
            "    p *= 2\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("7", 1),
            ("1", 1),
            ("15", 1),
            ("1000", 2),
            ("65535", 2),
            ("1000000", 2),
            ("1000000000", 2),
            ("1000000000000", 2),
            ("549755813887", 2),
        ],
    },

    # 15. CS102
    {
        "id": "CS102",
        "title": "Tìm số nguyên dương thứ K không chứa chữ số 0",
        "filename": "SOKHONGCHUA0THUK.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hệ thống đánh số phòng triển lãm khoa học ở phường Hòa Xuân không sử dụng phím số 0 "
            "nên toàn bộ mã phòng đều là các số nguyên dương chỉ gồm các chữ số từ 1 đến 9, xếp "
            "tăng dần: 1, 2, ..., 9, 11, 12, ..., 19, 21, ..., 99, 111, ... Với thứ tự K có thể lên "
            "tới 10^12 trong mô hình thử nghiệm số học, hãy xác định mã phòng đứng ở vị trí thứ K."
        ),
        "requirement": (
            "Cho số nguyên dương K. Tìm số nguyên dương nhỏ thứ K mà biểu diễn thập phân không "
            "chứa chữ số 0 nào."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương K.",
        "outputDesc": "In ra số nguyên dương thứ K không chứa chữ số 0.",
        "constraints": "1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 10 000.",
            "Subtest 2 (60%): 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Chín số đầu tiên không chứa chữ số 0 là 1, 2, 3, 4, 5, 6, 7, 8 và 9. "
                    "Bỏ qua số 10 vì có chứa chữ số 0 nên số thứ 10 trong dãy chính là 11."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Có 9 số 1 chữ số và 9 số từ 11 đến 19, cộng lại được 18 số đầu tiên. "
                    "Hai số kế tiếp là 21 (thứ 19) và 22 (thứ 20) nên đáp án là 22."
                ),
            },
        ],
        "steps": [
            "Nhận xét dãy các số không chứa chữ số 0 tương ứng song ánh với hệ đếm cơ số 9 không dùng số 0 (chữ số từ 1 đến 9).",
            "Lặp trong khi K > 0: giảm K đi 1 (để đưa về 0..8), lấy chữ số cuoi = (K % 9) + 1 rồi cập nhật K //= 9.",
            "Đảo ngược danh sách các chữ số thu được và ghép lại thành kết quả trong O(log K).",
        ],
        "solution": (
            "# Đổi sang hệ cơ số 9 song ánh (các chữ số 1..9) trong O(log K)\n"
            "k = int(input())\n"
            "cs = []\n"
            "while k > 0:\n"
            "    k -= 1\n"
            "    cs.append(str(k % 9 + 1))\n"
            "    k //= 9\n"
            "cs.reverse()\n"
            "print(''.join(cs))"
        ),
        "starterCode": (
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("20", 1),
            ("1", 1),
            ("90", 1),
            ("91", 2),
            ("10000", 2),
            ("1000000", 2),
            ("999999999", 2),
            ("123456789012", 2),
            ("1000000000000", 2),
        ],
    },

    # 16. CS103
    {
        "id": "CS103",
        "title": "Số chữ số ít nhất và chữ số đầu của số nhỏ nhất có tổng chữ số S",
        "filename": "SONHOTONGCS_LON.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong đề toán đố vui ở phường Cẩm Lệ, ta cần tìm số nguyên dương X nhỏ nhất sao cho "
            "tổng các chữ số của X đúng bằng một số nguyên dương S rất lớn (S có thể lên tới 10^12). "
            "Vì số X có thể dài hàng trăm tỷ chữ số nên không thể in toàn bộ X ra màn hình; thay "
            "vào đó, ban tổ chức chỉ yêu cầu em xác định đúng hai đặc trưng của X: tổng số chữ số "
            "của X và chữ số đứng đầu tiên bên trái của X."
        ),
        "requirement": (
            "Cho tổng chữ số S (1 <= S <= 10^12). Xét số nguyên dương nhỏ nhất X có tổng các chữ "
            "số bằng S; in ra độ dài (số chữ số) của X và chữ số đầu tiên bên trái của X."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương S.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số chữ số của X và chữ số đầu tiên của X.",
        "constraints": "1 <= S <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 10^4.",
            "Subtest 2 (60%): 1 <= S <= 10^12.",
        ],
        "examples": [
            {
                "input": "20",
                "explanation": (
                    "Để số X nhỏ nhất có tổng chữ số 20, ta cần ít chữ số nhất bằng cách đặt tối đa các chữ số 9 ở cuối: X = 299. "
                    "Số 299 có 3 chữ số và chữ số đầu tiên là 2 nên in 3 2."
                ),
            },
            {
                "input": "27",
                "explanation": (
                    "Vì 27 = 9 + 9 + 9 nên số nhỏ nhất có tổng chữ số 27 là 999 gồm 3 chữ số. "
                    "Chữ số đứng đầu tiên là 9 nên kết quả là 3 9."
                ),
            },
        ],
        "steps": [
            "Để X nhỏ nhất trước hết X phải có ít chữ số nhất: mỗi chữ số tối đa bằng 9 nên số chữ số ít nhất là d = (S + 8) // 9.",
            "Khi cố định đúng d chữ số, muốn X nhỏ nhất ta đẩy tối đa (d - 1) chữ số 9 về phía bên phải, phần dư còn lại đặt ở chữ số đầu tiên bên trái.",
            "Do đó chữ số đầu tiên bằng S % 9 nếu S % 9 != 0, ngược lại bằng 9.",
        ],
        "solution": (
            "# Số nhỏ nhất có tổng chữ số S gồm (S + 8) // 9 chữ số, chữ số đầu là S % 9 (hoặc 9)\n"
            "s = int(input())\n"
            "so_cs = (s + 8) // 9\n"
            "dau = s % 9\n"
            "if dau == 0:\n"
            "    dau = 9\n"
            "print(so_cs, dau)"
        ),
        "starterCode": (
            "s = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("20", 1),
            ("27", 1),
            ("1", 1),
            ("9", 1),
            ("100", 2),
            ("9999", 2),
            ("1000000000", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
            ("123456789012", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM XAU-KY-TU (8 bài: XK096 - XK103)
    # ------------------------------------------------------------------

    # 17. XK096
    {
        "id": "XK096",
        "title": "Đếm nguyên âm, phụ âm và cặp nguyên âm đứng kề nhau",
        "filename": "DEMNGUYENAMKE.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ tiếng Anh lớp 5A Trường Tiểu học Huỳnh Ngọc Huệ, cô giáo đưa một chuỗi chữ "
            "cái thường S (không dấu, không khoảng trắng) để học sinh luyện nhận diện âm tiết. "
            "Năm chữ cái a, e, i, o, u được tính là nguyên âm, 21 chữ cái còn lại là phụ âm. Cô nhờ "
            "cả lớp đếm ba số liệu của xâu S: tổng số nguyên âm, tổng số phụ âm và số vị trí i mà "
            "cả ký tự thứ i lẫn ký tự thứ i + 1 đều là nguyên âm. Ba số liệu đó là bao nhiêu?"
        ),
        "requirement": (
            "Cho xâu S chỉ gồm chữ cái tiếng Anh thường. Đếm số nguyên âm ('a','e','i','o','u'), "
            "số phụ âm và số cặp hai ký tự liên tiếp cùng là nguyên âm."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách là số nguyên âm, số phụ âm và số cặp nguyên âm kề nhau.",
        "constraints": "1 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "beautiful",
                "explanation": (
                    "Trong beautiful có 5 nguyên âm (e, a, u, i, u) và 4 phụ âm (b, t, f, l). "
                    "Nhóm ba nguyên âm kề nhau eau tạo thành 2 cặp liên tiếp (ea và au), do đó in 5 4 2."
                ),
            },
            {
                "input": "danang",
                "explanation": (
                    "Từ danang có 2 nguyên âm (hai chữ a) và 4 phụ âm (d, n, n, g). "
                    "Không có hai nguyên âm nào đứng liền nhau nên kết quả là 2 4 0."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S, đặt tập nguyên âm na = 'aeiou' và khởi tạo ba biến đếm dem_na, dem_pa, cap_ke bằng 0.",
            "Duyệt chỉ số i từ 0 đến len(S) - 1: kiểm tra S[i] thuộc na hay không để tăng dem_na hoặc dem_pa.",
            "Nếu i > 0 và cả S[i] lẫn S[i - 1] cùng thuộc na thì tăng cap_ke thêm 1; cuối cùng in ba số liệu.",
        ],
        "solution": (
            "# Quét một lượt đếm nguyên âm, phụ âm và các cặp nguyên âm kề nhau\n"
            "s = input().strip()\n"
            "na = 'aeiou'\n"
            "dem_na = 0\n"
            "dem_pa = 0\n"
            "cap_ke = 0\n"
            "for i in range(len(s)):\n"
            "    if s[i] in na:\n"
            "        dem_na += 1\n"
            "        if i > 0 and s[i - 1] in na:\n"
            "            cap_ke += 1\n"
            "    else:\n"
            "        dem_pa += 1\n"
            "print(dem_na, dem_pa, cap_ke)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("beautiful", 1),
            ("danang", 1),
            ("aeiou", 1),
            ("bcdfg", 1),
            ("huynhngochue", 2),
            ("aei" * 2000, 2),
            ("bcd" * 3000, 2),
            ("abceiouxyz" * 900, 2),
            ("a" * 10000, 2),
            ("tinhoctre" * 1000, 2),
        ],
    },

    # 18. XK097
    {
        "id": "XK097",
        "title": "Tạo mã viết tắt in hoa kèm số lượng từ của câu",
        "filename": "MAVIETTATCAU.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Thư viện số hóa của Trường Tiểu học Huỳnh Ngọc Huệ đặt mã ngắn gọn cho mỗi nhan đề "
            "sách viết không dấu bằng quy tắc: ghép các chữ cái đầu tiên (chuyển thành chữ in hoa) "
            "của từng từ theo đúng thứ tự, rồi nối thêm dấu gạch ngang '-' và tổng số từ có trong "
            "nhan đề. Lưu ý nhan đề nhập vào có thể chứa nhiều dấu cách thừa ở đầu, cuối hoặc giữa "
            "các từ. Hãy tạo mã ngắn gọn chuẩn cho nhan đề đã cho."
        ),
        "requirement": (
            "Cho một dòng văn bản gồm các từ chữ cái thường (có thể có nhiều khoảng trắng thừa). "
            "Ghép chữ cái đầu in hoa của từng từ rồi thêm '-K' với K là số từ."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa dòng văn bản S (luôn có ít nhất một từ).",
        "outputDesc": "In ra chuỗi mã viết tắt theo định dạng <CHU_DAU_IN_HOA>-<SO_TU>.",
        "constraints": "1 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "  truong   tieu hoc huynh ngoc hue ",
                "explanation": (
                    "Bỏ khoảng trắng thừa ta tách được 6 từ: truong, tieu, hoc, huynh, ngoc và hue. "
                    "Ghép chữ cái đầu in hoa của 6 từ kèm '-6' cho kết quả TTHHNH-6."
                ),
            },
            {
                "input": "tin hoc tre da nang",
                "explanation": (
                    "Câu gồm 5 từ có các chữ cái đầu in hoa lần lượt là T, H, T, D và N. "
                    "Nối thêm dấu gạch ngang và số 5 thu được THTDN-5."
                ),
            },
        ],
        "steps": [
            "Đọc dòng xâu S và dùng phương thức split() không tham số để tự động loại mọi khoảng trắng thừa và tách thành danh sách các từ.",
            "Duyệt từng từ w, lấy ký tự đầu w[0].upper() và ghép vào danh sách chữ viết tắt.",
            "In chuỗi ghép nối kèm dấu '-' và độ dài danh sách từ len(tu).",
        ],
        "solution": (
            "# Tách các từ bằng split() để bỏ dấu cách thừa rồi lấy chữ cái đầu in hoa kèm số từ\n"
            "tu = input().split()\n"
            "dau = []\n"
            "for w in tu:\n"
            "    dau.append(w[0].upper())\n"
            "print(''.join(dau) + '-' + str(len(tu)))"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("  truong   tieu hoc huynh ngoc hue ", 1),
            ("tin hoc tre da nang", 1),
            ("python", 1),
            ("   mot    hai   ba  ", 1),
            (" ".join(["da", "nang", "xanh", "sach", "dep"] * 20), 2),
            ("   " + "  ".join(["an", "binh", "chi", "dung"] * 200) + "   ", 2),
            (" ".join(["a"] * 2000), 2),
            (" ".join(["laptrinh", "thuattoan", "tieuhoc"] * 300), 2),
            (" ".join(["son", "tra", "ngu", "hanh", "son"] * 350), 2),
            (" ".join(["hoa", "khanh", "cam", "le", "hai", "chau"] * 250), 2),
        ],
    },

    # 19. XK098
    {
        "id": "XK098",
        "title": "Kiểm tra xâu xoay vòng và tìm số bước xoay trái ít nhất",
        "filename": "XAUCONKHONGLIEN.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trên vòng tròn mã khóa của trạm trò chơi xã Bà Nà, hai mật mã cùng độ dài A và B chỉ "
            "gồm chữ cái thường. Mỗi thao tác xoay trái sẽ chuyển chữ cái đầu tiên của xâu A xuống "
            "vị trí cuối cùng. Đội trưởng cần kiểm tra xem có thể xoay trái xâu A một số bước (từ 0 "
            "đến |A| - 1) để biến thành đúng xâu B hay không; nếu được thì in số bước xoay trái ít "
            "nhất, ngược lại in KHONG."
        ),
        "requirement": (
            "Cho hai xâu chữ cái thường A và B cùng độ dài. Tìm số nguyên không âm nhỏ nhất k "
            "(0 <= k < |A|) sao cho xoay trái A đúng k bước thu được B; nếu không có thì in KHONG."
        ),
        "inputDesc": "Dòng đầu chứa xâu A. Dòng thứ hai chứa xâu B (cùng độ dài).",
        "outputDesc": "In ra số bước xoay trái ít nhất k, hoặc KHONG nếu không thể xoay A thành B.",
        "constraints": "2 <= |A| = |B| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |A| = |B| <= 200.",
            "Subtest 2 (60%): 2 <= |A| = |B| <= 10^4.",
        ],
        "examples": [
            {
                "input": "danang\nnangda",
                "explanation": (
                    "Xoay trái xâu danang đúng 2 bước chuyển hai chữ 'da' về cuối tạo thành nangda. "
                    "Số bước ít nhất là 2 nên chương trình in 2."
                ),
            },
            {
                "input": "abcde\nabced",
                "explanation": (
                    "Nhân đôi A thành abcdeabcde không chứa xâu con abced ở bất kỳ vị trí nào. "
                    "Do không thể xoay vòng A thành B nên đáp án là KHONG."
                ),
            },
        ],
        "steps": [
            "Đọc hai xâu A và B cùng độ dài; nối đôi xâu A thành xâu kep = A + A.",
            "Nhận xét mọi xâu xoay trái k bước của A (0 <= k < |A|) chính là xâu con độ dài |A| bắt đầu tại chỉ số k trong kep.",
            "Tìm vị trí xuất hiện đầu tiên pos = kep.find(B): nếu pos != -1 thì in pos, ngược lại in KHONG.",
        ],
        "solution": (
            "# Nhân đôi xâu A thành A + A rồi tìm vị trí xuất hiện đầu tiên của B\n"
            "a = input().strip()\n"
            "b = input().strip()\n"
            "pos = (a + a).find(b)\n"
            "if pos == -1:\n"
            "    print('KHONG')\n"
            "else:\n"
            "    print(pos)"
        ),
        "starterCode": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("danang\nnangda", 1),
            ("abcde\nabced", 1),
            ("aaaa\naaaa", 1),
            ("python\nnpytho", 1),
            ("huynhngochue\nngochuehuynh", 2),
            ("a" * 5000 + "b\n" + "b" + "a" * 5000, 2),
            ("abcde" * 2000 + "\n" + "cdeab" * 2000, 2),
            ("xyz" * 3000 + "w\n" + "xyz" * 3000 + "v", 2),
            ("tinhoctre" * 1000 + "\n" + "ctretinho" * 1000, 2),
            ("m" * 9999 + "n\n" + "m" * 5000 + "n" + "m" * 4999, 2),
        ],
    },

    # 20. XK099
    {
        "id": "XK099",
        "title": "Mã hóa bản tin bằng từ khóa dịch vòng tuần hoàn",
        "filename": "MAHOAVIGENERE.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Đội mật mã nhí phường Hải Châu dùng một từ khóa W để mã hóa thông điệp S (cả hai đều "
            "chỉ gồm chữ cái tiếng Anh thường từ 'a' đến 'z'). Quy ước mỗi chữ cái khóa tương ứng "
            "với một bước dịch từ 1 đến 26 (chữ 'a' dịch 1 bước, chữ 'b' dịch 2 bước, tăng dần đến 'z' dịch 26 bước). Khi mã hóa "
            "ký tự thứ i của S (tính từ 0), ta dịch vòng ký tự đó về phía sau trong bảng chữ cái 26 "
            "chữ theo đúng bước dịch của ký tự W[i % |W|]. Hãy tạo ra bản mã hoàn chỉnh."
        ),
        "requirement": (
            "Cho bản rõ S và từ khóa W (chữ cái thường 'a'..'z'). Dịch vòng ký tự S[i] tiến thêm "
            "(ord(W[i % |W|]) - ord('a') + 1) bước trong bảng chữ cái 26 chữ và in bản mã."
        ),
        "inputDesc": "Dòng đầu chứa bản rõ S. Dòng thứ hai chứa từ khóa W.",
        "outputDesc": "In ra bản mã sau khi dịch vòng từng ký tự theo từ khóa lặp lại.",
        "constraints": "1 <= |S| <= 10^4; 1 <= |W| <= 50.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100; 1 <= |W| <= 10.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4; 1 <= |W| <= 50.",
        ],
        "examples": [
            {
                "input": "abcd\nab",
                "explanation": (
                    "Khóa lặp là abab với bước dịch lần lượt 1, 2, 1, 2. "
                    "Dịch a+1=b, b+2=d, c+1=d và d+2=f nên bản mã là bddf."
                ),
            },
            {
                "input": "xyz\ncba",
                "explanation": (
                    "Ba bước dịch của khóa cba là 3, 2 và 1. "
                    "Dịch vòng x+3=a, y+2=a và z+1=a nên thu được aaa."
                ),
            },
        ],
        "steps": [
            "Đọc xâu bản rõ S, từ khóa W và tính độ dài khóa m = len(W), mã cơ sở base = ord('a').",
            "Duyệt chỉ số i từ 0 đến len(S) - 1: tính bước dịch shift = (ord(W[i % m]) - base) + 1.",
            "Tính mã mới ((ord(S[i]) - base) + shift) % 26 + base, đổi sang ký tự chr và ghép lại thành bản mã.",
        ],
        "solution": (
            "# Dịch vòng từng ký tự S[i] theo bước dịch tuần hoàn của từ khóa W\n"
            "s = input().strip()\n"
            "w = input().strip()\n"
            "m = len(w)\n"
            "base = ord('a')\n"
            "kq = []\n"
            "for i in range(len(s)):\n"
            "    shift = (ord(w[i % m]) - base) + 1\n"
            "    moi = ((ord(s[i]) - base) + shift) % 26\n"
            "    kq.append(chr(base + moi))\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "w = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abcd\nab", 1),
            ("xyz\ncba", 1),
            ("danang\nz", 1),
            ("huynhngochue\ntin", 1),
            ("a" * 500 + "\nabcdefghij", 2),
            ("danangxanh" * 200 + "\nhuynhngochue", 2),
            ("z" * 4000 + "\n" + "z" * 50, 2),
            ("abcdefghijklmnopqrstuvwxyz" * 300 + "\nqwertyuiop", 2),
            ("tinhoctre" * 1000 + "\nkeydanang", 2),
            ("m" * 10000 + "\nabcdefghijklmnopqrstuvwxyz", 2),
        ],
    },

    # 21. XK100
    {
        "id": "XK100",
        "title": "Đếm xâu mẫu xuất hiện không chồng lấp và có thể chồng lấp",
        "filename": "DEMXAUCONCHONG.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên một dải băng ký tự dài S, nhóm học sinh câu lạc bộ lập trình phường Thanh Khê "
            "muốn tìm mẫu ngắn P theo hai chế độ đếm khác nhau. Chế độ thứ nhất đếm số lần xuất "
            "hiện không chồng lấp tối đa từ trái sang phải (mỗi khi khớp một lần thì nhảy qua hẳn "
            "độ dài của P để tìm tiếp). Chế độ thứ hai đếm mọi vị trí bắt đầu xuất hiện của P trong "
            "S (cho phép các lần khớp đè chồng lên nhau). Hai kết quả đếm thu được là bao nhiêu?"
        ),
        "requirement": (
            "Cho xâu S và xâu mẫu P. Tính số lần xuất hiện không chồng lấp (quét tham lam từ trái "
            "sang phải) và tổng số lần xuất hiện (có thể chồng lấp) của P trong S."
        ),
        "inputDesc": "Dòng đầu chứa xâu S. Dòng thứ hai chứa xâu mẫu P.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số lần không chồng lấp và số lần có thể chồng lấp.",
        "constraints": "1 <= |P| <= 50; 2 <= |S| <= 5 000.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 5 000.",
        ],
        "examples": [
            {
                "input": "ababa\naba",
                "explanation": (
                    "Nếu không chồng lấp, khớp aba ở vị trí 1..3 rồi nhảy sang vị trí 4 chỉ còn ba nên chỉ được 1 lần. "
                    "Nếu cho phép chồng lấp thì có 2 lần khớp ở vị trí 1..3 và 3..5, in 1 2."
                ),
            },
            {
                "input": "aaaaa\naa",
                "explanation": (
                    "Không chồng lấp cắt được tối đa 2 đoạn aa (vị trí 1..2 và 3..4). "
                    "Cho phép chồng lấp thì có 4 vị trí bắt đầu (1, 2, 3 và 4), kết quả là 2 4."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S (độ dài n) và xâu mẫu P (độ dài m).",
            "Để đếm có thể chồng lấp, duyệt chỉ số i từ 0 đến n - m và tăng dem_chong khi S[i : i + m] == P.",
            "Để đếm không chồng lấp, dùng chỉ số pos = 0: hễ S[pos : pos + m] == P thì tăng dem_khong và nhảy pos += m, ngược lại tăng pos += 1.",
        ],
        "solution": (
            "# Tính cả hai chế độ đếm không chồng lấp (nhảy bước m) và có chồng lấp (nhảy bước 1)\n"
            "s = input().strip()\n"
            "p = input().strip()\n"
            "n = len(s)\n"
            "m = len(p)\n"
            "chong = 0\n"
            "for i in range(n - m + 1):\n"
            "    if s[i:i + m] == p:\n"
            "        chong += 1\n"
            "khong = 0\n"
            "pos = 0\n"
            "while pos <= n - m:\n"
            "    if s[pos:pos + m] == p:\n"
            "        khong += 1\n"
            "        pos += m\n"
            "    else:\n"
            "        pos += 1\n"
            "print(khong, chong)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "p = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("ababa\naba", 1),
            ("aaaaa\naa", 1),
            ("danang\nxyz", 1),
            ("abcabc\nabc", 1),
            ("ab" * 1000 + "a\naba", 2),
            ("a" * 5000 + "\naaa", 2),
            ("ababab" * 800 + "\nabab", 2),
            ("xyz" * 1500 + "\nxyzxyz", 2),
            ("p" * 4000 + "\n" + "p" * 50, 2),
            ("aabaa" * 1000 + "\naa", 2),
        ],
    },

    # 22. XK101
    {
        "id": "XK101",
        "title": "Độ sâu lồng ngoặc lớn nhất và số ngoặc cần bổ sung",
        "filename": "DOSAUNGOACDON.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong bài tập kiểm tra biểu thức toán học tại Trường Tiểu học Huỳnh Ngọc Huệ, em nhận "
            "được một xâu S chỉ gồm hai loại ký tự ngoặc mở '(' và ngoặc đóng ')'. Em hãy đo độ sâu "
            "lồng ngoặc tối đa xuất hiện dọc theo xâu (số ngoặc mở đang chưa được đóng cùng lúc lớn "
            "nhất khi quét từ trái sang phải, tính theo phần hợp lệ đang mở), đồng thời tính số dấu "
            "ngoặc ít nhất cần chèn thêm vào các vị trí bất kỳ để biến S thành một dãy ngoặc đúng."
        ),
        "requirement": (
            "Cho xâu S gồm '(' và ')'. Tính độ sâu đang mở lớn nhất đạt được trong quá trình quét "
            "và số dấu ngoặc ít nhất cần thêm vào để S trở thành dãy ngoặc cân bằng đúng."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S chỉ gồm '(' và ')'.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là độ sâu tối đa và số ngoặc tối thiểu cần thêm.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 1 000.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "((())()",
                "explanation": (
                    "Ba dấu '(' đầu tạo độ sâu tối đa bằng 3; sau đó đóng hai lần (còn 1), mở rồi đóng (vẫn còn 1 ngoặc mở dư ở cuối). "
                    "Chỉ cần thêm đúng 1 dấu ')' ở cuối là thành dãy đúng, in 3 1."
                ),
            },
            {
                "input": "))((",
                "explanation": (
                    "Hai dấu ')' đầu không có ngoặc mở tương ứng nên cần chèn thêm 2 dấu '(' phía trước; "
                    "hai dấu '(' sau tạo độ sâu 2 và cần chèn thêm 2 dấu ')' phía sau, tổng cần thêm 4 dấu ngoặc, in 2 4."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S, đặt biến mo = 0 (số ngoặc mở đang chờ đóng), max_sau = 0 và thieu_mo = 0 (số ngoặc đóng dư cần bù ngoặc mở).",
            "Duyệt từng ký tự ch trong S: nếu ch == '(' thì tăng mo và cập nhật max_sau = max(max_sau, mo); nếu ch == ')' thì giảm mo nếu mo > 0, ngược lại tăng thieu_mo thêm 1.",
            "Tổng số ngoặc tối thiểu cần thêm bằng thieu_mo + mo (bù các ngoặc đóng dư và các ngoặc mở chưa đóng); in max_sau và tổng cần thêm.",
        ],
        "solution": (
            "# Quét một lượt đếm số ngoặc mở đang chờ đóng, độ sâu lớn nhất và số ngoặc thiếu\n"
            "s = input().strip()\n"
            "mo = 0\n"
            "max_sau = 0\n"
            "thieu_mo = 0\n"
            "for ch in s:\n"
            "    if ch == '(':\n"
            "        mo += 1\n"
            "        if mo > max_sau:\n"
            "            max_sau = mo\n"
            "    else:\n"
            "        if mo > 0:\n"
            "            mo -= 1\n"
            "        else:\n"
            "            thieu_mo += 1\n"
            "print(max_sau, thieu_mo + mo)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("((())()", 1),
            ("))((", 1),
            ("()", 1),
            (")))", 1),
            ("(" * 1000 + ")" * 500, 2),
            ("()" * 50000, 2),
            ("(" * 50000 + ")" * 50000, 2),
            (")" * 30000 + "(" * 40000, 2),
            ("((())" * 20000, 2),
            ("()())(" * 15000, 2),
        ],
    },

    # 23. XK102
    {
        "id": "XK102",
        "title": "Độ dài xâu con liên tiếp đối xứng dài nhất",
        "filename": "DOIXUNGLIENTIEPMAX.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong bảo tàng cổ vật phường Hải Châu có một dải chữ cái khắc trên đá được chép lại "
            "thành xâu S chỉ gồm chữ cái thường. Các nhà nghiên cứu tin rằng mật mã quan trọng nhất "
            "nằm ở đoạn chữ liên tiếp đối xứng dài nhất bên trong S (đoạn đọc từ trái sang phải "
            "giống hệt đọc từ phải sang trái). Em hãy tìm độ dài của đoạn con liên tiếp đối xứng "
            "dài nhất trong xâu S."
        ),
        "requirement": (
            "Cho xâu S gồm chữ cái thường. Tìm độ dài lớn nhất của một xâu con liên tiếp (substring) "
            "trong S là xâu đối xứng."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S.",
        "outputDesc": "In ra một số nguyên duy nhất là độ dài đoạn con liên tiếp đối xứng dài nhất.",
        "constraints": "1 <= |S| <= 2 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 2 000.",
        ],
        "examples": [
            {
                "input": "bananax",
                "explanation": (
                    "Trong bananax có các đoạn đối xứng như ana (dài 3), nan (dài 3) và anana (dài 5). "
                    "Đoạn đối xứng liên tiếp dài nhất là anana có độ dài 5."
                ),
            },
            {
                "input": "abbac",
                "explanation": (
                    "Đoạn abba gồm 4 ký tự đầu đọc xuôi ngược đều là abba, dài hơn mọi đoạn đối xứng khác trong abbac. "
                    "Vì vậy kết quả là 4."
                ),
            },
        ],
        "steps": [
            "Nhận xét mọi xâu đối xứng đều phát triển đối xứng ra hai bên từ một tâm lẻ (1 ký tự tại vị trí i) hoặc một tâm chẵn (giữa vị trí i và i + 1).",
            "Duyệt từng vị trí tâm i từ 0 đến len(S) - 1: thử mở rộng hai con trỏ l, r ra hai phía chừng nào l >= 0, r < n và S[l] == S[r] cho cả trường hợp tâm lẻ (l=i, r=i) và tâm chẵn (l=i, r=i+1).",
            "Cập nhật độ dài lớn nhất r - l - 1 sau mỗi lần mở rộng rồi in kết quả.",
        ],
        "solution": (
            "# Mở rộng từ từng tâm lẻ và tâm chẵn trong O(N^2) để tìm đoạn đối xứng dài nhất\n"
            "s = input().strip()\n"
            "n = len(s)\n"
            "best = 1\n"
            "for i in range(n):\n"
            "    l = i\n"
            "    r = i\n"
            "    while l >= 0 and r < n and s[l] == s[r]:\n"
            "        if r - l + 1 > best:\n"
            "            best = r - l + 1\n"
            "        l -= 1\n"
            "        r += 1\n"
            "    l = i\n"
            "    r = i + 1\n"
            "    while l >= 0 and r < n and s[l] == s[r]:\n"
            "        if r - l + 1 > best:\n"
            "            best = r - l + 1\n"
            "        l -= 1\n"
            "        r += 1\n"
            "print(best)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("bananax", 1),
            ("abbac", 1),
            ("abcdef", 1),
            ("racecar", 1),
            ("xy" * 500 + "abccba" + "zw" * 400, 2),
            ("a" * 1500, 2),
            ("abcde" * 300, 2),
            ("p" * 300 + "q" + "p" * 400, 2),
            ("abacaba" * 200, 2),
            ("m" * 999 + "n" + "m" * 999, 2),
        ],
    },

    # 24. XK103
    {
        "id": "XK103",
        "title": "Tìm ký tự thứ K của xâu gấp đôi đảo ngược vô hạn",
        "filename": "KYTUGAPDOIDAO.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": True,
        "story": (
            "Từ một xâu gốc ngắn S gồm các chữ cái thường, máy chiếu nghệ thuật phường An Hải "
            "liên tục nhân đôi độ dài xâu theo quy tắc gương: mỗi bước lấy toàn bộ xâu hiện tại "
            "ghép thêm bản đảo ngược của chính nó vào phía sau (S_0 = S, S_1 = S_0 + dao(S_0), "
            "S_2 = S_1 + dao(S_1), ...). Ví dụ từ 'abc' ta có 'abccba', rồi 'abccbaabccba'... "
            "Hãy xác định ký tự đứng ở vị trí thứ K (đánh số từ 1) khi K có thể lên tới 10^12."
        ),
        "requirement": (
            "Cho xâu gốc S và vị trí nguyên dương K. Xét dãy xâu S_0 = S và S_{i+1} = S_i + reverse(S_i). "
            "Tìm ký tự ở vị trí thứ K (1-based) trong xâu đủ dài."
        ),
        "inputDesc": "Dòng đầu chứa xâu gốc S. Dòng thứ hai chứa số nguyên dương K.",
        "outputDesc": "In ra duy nhất một chữ cái nằm ở vị trí thứ K.",
        "constraints": "1 <= |S| <= 100; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "abc\n5",
                "explanation": (
                    "Sau 1 lần nhân đôi đảo ngược, 'abc' biến thành 'abccba'. "
                    "Đếm từ 1: vị trí 1 là a, 2 là b, 3 là c, 4 là c, 5 là b nên kết quả là b."
                ),
            },
            {
                "input": "dan\n10",
                "explanation": (
                    "Biến đổi lần lượt: 'dan' -> 'dannad' -> 'dannaddannad'. "
                    "Ký tự ở vị trí thứ 10 là chữ n."
                ),
            },
        ],
        "steps": [
            "Đọc xâu gốc S (độ dài m = len(S)) và vị trí K; tìm độ dài L = m * 2^t nhỏ nhất sao cho L >= K.",
            "Lặp thu nhỏ L đi một nửa trong khi L > m: nếu K > L // 2 (rơi vào nửa sau là bản đảo ngược của nửa đầu) thì phản chiếu lại vị trí K = L + 1 - K; sau đó gán L //= 2.",
            "Khi L == m, vị trí K đã nằm trong [1, m], chỉ việc in ký tự S[K - 1].",
        ],
        "solution": (
            "# Phản chiếu ngược vị trí K qua các tầng độ dài L = |S| * 2^t trong O(log K)\n"
            "s = input().strip()\n"
            "k = int(input())\n"
            "m = len(s)\n"
            "l = m\n"
            "while l < k:\n"
            "    l *= 2\n"
            "while l > m:\n"
            "    nua = l // 2\n"
            "    if k > nua:\n"
            "        k = l + 1 - k\n"
            "    l = nua\n"
            "print(s[k - 1])"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abc\n5", 1),
            ("dan\n10", 1),
            ("python\n1", 1),
            ("huynh\n100", 1),
            ("danang\n1000000", 2),
            ("tinhoctre\n1000000000000", 2),
            ("huynhngochue\n987654321012", 2),
            ("abcdefghij\n549755813888", 2),
            ("qwertyuiopasdfghjkl\n999999999999", 2),
            ("xyz\n123456789011", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM DANH-SACH (8 bài: DL096 - DL103)
    # ------------------------------------------------------------------

    # 25. DL096
    {
        "id": "DL096",
        "title": "Đếm số lần phá kỷ lục cao nhất và thấp nhất qua N lượt thi",
        "filename": "DINHDAYCUCBO.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong mùa giải thể thao học sinh phường Hòa Xuân, vận động viên Minh Đức ghi điểm "
            "của N lượt thi liên tiếp a_1, a_2, ..., a_N. Lượt đầu a_1 đặt mốc ban đầu cho kỷ lục "
            "cao nhất và thấp nhất. Từ lượt thứ 2 trở đi, mỗi khi điểm mới lớn hơn hẳn mọi điểm "
            "trước đó là một lần phá kỷ lục cao, còn nhỏ hơn hẳn mọi điểm trước đó là lập mốc thấp "
            "mới. Em hãy đếm số lần phá kỷ lục cao, số lần lập mốc thấp và chuỗi lượt liên tiếp dài "
            "nhất mà kỷ lục cao nhất không bị phá vỡ."
        ),
        "requirement": (
            "Cho dãy N điểm a_1..a_N. Từ vị trí 2..N, đếm số lần a_i > max trước đó, số lần a_i < min "
            "trước đó, và độ dài đoạn liên tiếp dài nhất không có lượt nào phá kỷ lục cao."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách: số lần phá kỷ lục cao, lập mốc thấp và chuỗi dài nhất không phá kỷ lục cao.",
        "constraints": "2 <= N <= 10^4; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "7\n10 5 20 20 4 25 2",
                "explanation": (
                    "Có 2 lần phá kỷ lục cao (20 và 25) và 3 lần lập mốc thấp (5, 4 và 2). "
                    "Chuỗi dài nhất không phá kỷ lục cao gồm hai lượt liên tiếp (20 và 4 ở vị trí 4 và 5) nên in 2 3 2."
                ),
            },
            {
                "input": "5\n8 9 10 11 12",
                "explanation": (
                    "Điểm tăng liên tục từ 8 lên 12 nên mọi lượt từ thứ 2 trở đi đều phá kỷ lục cao (4 lần cao, 0 lần thấp). "
                    "Không có lượt nào không phá kỷ lục cao nên chuỗi dài nhất bằng 0, in 4 0 0."
                ),
            },
        ],
        "steps": [
            "Khởi tạo hi = lo = A[0], cao = thap = 0, chuỗi không phá hiện tại cur_k = 0 và chuỗi dài nhất max_k = 0.",
            "Duyệt chỉ số i từ 1 đến N - 1: nếu A[i] > hi thì cập nhật hi, tăng cao và đặt lại cur_k = 0; ngược lại tăng cur_k và cập nhật max_k (đồng thời nếu A[i] < lo thì cập nhật lo và tăng thap).",
            "In ba giá trị cao, thap và max_k.",
        ],
        "solution": (
            "# Duy trì max/min tiền tố và chuỗi liên tiếp dài nhất không phá kỷ lục cao trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "hi = a[0]\n"
            "lo = a[0]\n"
            "cao = 0\n"
            "thap = 0\n"
            "cur_k = 0\n"
            "max_k = 0\n"
            "for i in range(1, n):\n"
            "    if a[i] > hi:\n"
            "        hi = a[i]\n"
            "        cao += 1\n"
            "        cur_k = 0\n"
            "    else:\n"
            "        cur_k += 1\n"
            "        if cur_k > max_k:\n"
            "            max_k = cur_k\n"
            "        if a[i] < lo:\n"
            "            lo = a[i]\n"
            "            thap += 1\n"
            "print(cao, thap, max_k)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7\n10 5 20 20 4 25 2", 1),
            ("5\n8 9 10 11 12", 1),
            ("4\n7 7 7 7", 1),
            ("5\n50 40 30 20 10", 1),
            ("500\n" + " ".join(["10", "20"] * 250), 2),
            ("2000\n" + " ".join(str((i * 19) % 100 + 1) for i in range(2000)), 2),
            ("5000\n" + " ".join(["50"] * 5000), 2),
            ("10000\n" + " ".join(str(5000 + (i // 2 + 1) * (1 if i % 2 == 0 else -1)) for i in range(10000)), 2),
            ("9999\n" + " ".join(str(i + 1) for i in range(9999)), 2),
            ("10000\n" + " ".join(str(10000 - i) for i in range(10000)), 2),
        ],
    },

    # 26. DL097
    {
        "id": "DL097",
        "title": "Gộp hai dãy đã sắp xếp và tìm nhỏ nhất, trung vị, lớn nhất",
        "filename": "GOPHAIDAYTANG.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Hai lớp 5A và 5B Trường Tiểu học Huỳnh Ngọc Huệ đều đã sắp xếp bảng điểm thi Tin học "
            "của lớp mình theo thứ tự không giảm (lớp 5A có N bạn, lớp 5B có M bạn). Cô giáo muốn "
            "gộp chung hai danh sách đó thành một bảng xếp hạng duy nhất theo thứ tự không giảm "
            "gồm K = N + M điểm số, rồi báo cáo ngay ba mốc tiêu biểu: điểm thấp nhất (vị trí 1), "
            "điểm trung vị (vị trí (K + 1) // 2) và điểm cao nhất (vị trí K). Ba con số đó là gì?"
        ),
        "requirement": (
            "Cho hai dãy không giảm A (N phần tử) và B (M phần tử). Trộn hai dãy thành một dãy "
            "không giảm C dài K = N + M rồi in C[0], C[(K - 1) // 2] và C[K - 1]."
        ),
        "inputDesc": "Dòng 1: N và M. Dòng 2: N số không giảm của dãy A. Dòng 3: M số không giảm của dãy B.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách là giá trị nhỏ nhất, trung vị và lớn nhất của dãy gộp.",
        "constraints": "1 <= N, M <= 5 000; 1 <= a_i, b_j <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M <= 100.",
            "Subtest 2 (60%): 1 <= N, M <= 5 000.",
        ],
        "examples": [
            {
                "input": "3 4\n2 5 9\n1 4 7 10",
                "explanation": (
                    "Gộp hai dãy thu được dãy tăng gồm 7 số là 1, 2, 4, 5, 7, 9 và 10. "
                    "Số nhỏ nhất là 1, số trung vị ở vị trí (7+1)//2 = 4 là 5 và số lớn nhất là 10, in 1 5 10."
                ),
            },
            {
                "input": "2 2\n3 8\n6 9",
                "explanation": (
                    "Dãy sau khi gộp gồm 4 số là 3, 6, 8 và 9. "
                    "Số nhỏ nhất là 3, vị trí trung vị (4+1)//2 = 2 là 6 và số lớn nhất là 9, kết quả là 3 6 9."
                ),
            },
        ],
        "steps": [
            "Đọc N, M và hai danh sách đã sắp xếp A, B.",
            "Dùng kỹ thuật hai con trỏ i = 0, j = 0 trộn A và B vào danh sách gop trong thời gian tuyến tính O(N + M).",
            "Tính K = N + M và in ra ba phần tử gop[0], gop[(K - 1) // 2] và gop[K - 1].",
        ],
        "solution": (
            "# Trộn hai dãy đã sắp xếp bằng kỹ thuật hai con trỏ trong O(N + M)\n"
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "gop = []\n"
            "i = 0\n"
            "j = 0\n"
            "while i < n and j < m:\n"
            "    if a[i] <= b[j]:\n"
            "        gop.append(a[i])\n"
            "        i += 1\n"
            "    else:\n"
            "        gop.append(b[j])\n"
            "        j += 1\n"
            "while i < n:\n"
            "    gop.append(a[i])\n"
            "    i += 1\n"
            "while j < m:\n"
            "    gop.append(b[j])\n"
            "    j += 1\n"
            "k = n + m\n"
            "print(gop[0], gop[(k - 1) // 2], gop[k - 1])"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 4\n2 5 9\n1 4 7 10", 1),
            ("2 2\n3 8\n6 9", 1),
            ("1 1\n5\n2", 1),
            ("3 3\n1 1 1\n9 9 9", 1),
            ("500 500\n" + " ".join(str(i * 2 + 1) for i in range(500)) + "\n" + " ".join(str(i * 2 + 2) for i in range(500)), 2),
            ("2000 3000\n" + " ".join(str(i * 3 + 1) for i in range(2000)) + "\n" + " ".join(str(i * 2 + 10) for i in range(3000)), 2),
            ("5000 5000\n" + " ".join(str(i + 1) for i in range(5000)) + "\n" + " ".join(str(i + 5001) for i in range(5000)), 2),
            ("5000 1\n" + " ".join(str(i * 10 + 10) for i in range(5000)) + "\n5", 2),
            ("4000 4000\n" + " ".join(["1000000"] * 4000) + "\n" + " ".join(["1000000"] * 4000), 2),
            ("4999 5000\n" + " ".join(str(i * 5 + 1) for i in range(4999)) + "\n" + " ".join(str(i * 5 + 3) for i in range(5000)), 2),
        ],
    },

    # 27. DL098
    {
        "id": "DL098",
        "title": "Đoạn con liên tiếp ngắn nhất có tổng đạt ít nhất S",
        "filename": "DOANNGANNHATTONGS.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trên tuyến đường gây quỹ sách ở phường Hòa Khánh, nhóm tình nguyện ghi lại số quyển "
            "sách thu gom được qua N ngày liên tiếp là a_1, a_2, ..., a_N. Nhóm muốn chọn một giai "
            "đoạn gồm ít ngày liên tiếp nhất sao cho tổng số sách thu gom trong giai đoạn đó đạt ít "
            "nhất S quyển (nếu có nhiều đoạn cùng độ dài ngắn nhất thì chọn đoạn bắt đầu sớm nhất; "
            "nếu tổng cả N ngày vẫn nhỏ hơn S thì in 0 0). Độ dài ngắn nhất và ngày bắt đầu là gì?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương và ngưỡng S. Tìm đoạn con liên tiếp [l, r] có độ dài nhỏ "
            "nhất sao cho a_l + ... + a_r >= S (hòa chọn l nhỏ nhất); in độ dài và l (hoặc 0 0 nếu vô nghiệm)."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và S. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là độ dài ngắn nhất và vị trí bắt đầu (1-based), hoặc 0 0.",
        "constraints": "1 <= N <= 10^5; 1 <= S <= 10^9; 1 <= a_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 1 <= S <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= S <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 11\n2 3 1 5 4 3",
                "explanation": (
                    "Đoạn [4, 6] gồm (5, 4, 3) có tổng 12 >= 11 với độ dài 3; mọi đoạn độ dài 2 đều có tổng tối đa 9 < 11. "
                    "Do đó độ dài ngắn nhất là 3 và bắt đầu từ vị trí 4, in 3 4."
                ),
            },
            {
                "input": "5 7\n1 4 3 2 5",
                "explanation": (
                    "Có hai đoạn độ dài 2 đạt tổng >= 7 là [2, 3] (4 + 3 = 7) và [4, 5] (2 + 5 = 7). "
                    "Ưu tiên vị trí bắt đầu sớm nhất nên chọn [2, 3], kết quả là 2 2."
                ),
            },
        ],
        "steps": [
            "Dùng kỹ thuật cửa sổ trượt hai con trỏ l = 0 và r duyệt từ 0 đến N - 1, duy trì tổng hiện tại tong của đoạn [l..r].",
            "Mỗi khi mở rộng r cộng A[r] vào tong, nếu tong >= S thì co dần l sang phải chừng nào tong >= S: ở mỗi bước co, cập nhật kết quả ngắn nhất (r - l + 1, l + 1) rồi trừ A[l] và tăng l.",
            "Nếu không từng cập nhật lần nào thì in 0 0, ngược lại in độ dài và vị trí bắt đầu tốt nhất.",
        ],
        "solution": (
            "# Cửa sổ trượt hai con trỏ O(N) tìm đoạn liên tiếp ngắn nhất có tổng >= S\n"
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "l = 0\n"
            "tong = 0\n"
            "best_len = n + 1\n"
            "best_pos = 0\n"
            "for r in range(n):\n"
            "    tong += a[r]\n"
            "    while tong >= s:\n"
            "        cur_len = r - l + 1\n"
            "        if cur_len < best_len:\n"
            "            best_len = cur_len\n"
            "            best_pos = l + 1\n"
            "        tong -= a[l]\n"
            "        l += 1\n"
            "if best_len > n:\n"
            "    print(0, 0)\n"
            "else:\n"
            "    print(best_len, best_pos)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 11\n2 3 1 5 4 3", 1),
            ("5 7\n1 4 3 2 5", 1),
            ("4 100\n5 10 15 20", 1),
            ("3 5\n1 8 2", 1),
            ("1000 5000\n" + " ".join(str((i % 20) + 1) for i in range(1000)), 2),
            ("10000 50000000\n" + " ".join(["5000"] * 10000), 2),
            ("50000 100000\n" + " ".join(str((i * 17) % 1000 + 1) for i in range(50000)), 2),
            ("100000 1000000000\n" + " ".join(["10000"] * 100000), 2),
            ("80000 999999999\n" + " ".join(["10000"] * 80000), 2),
            ("100000 500000\n" + " ".join(["1"] * 99900 + ["10000"] * 100), 2),
        ],
    },

    # 28. DL099
    {
        "id": "DL099",
        "title": "Dồn các ô trống về cuối hàng và tính tổng K ô đầu",
        "filename": "CHUYEN0VECUOI.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên kệ trưng bày dài N ô ở phòng truyền thống Trường Tiểu học Huỳnh Ngọc Huệ, mỗi "
            "ô đang đặt một số huy chương a_i (ô nào có a_i = 0 nghĩa là ô đang để trống). Cô giáo "
            "muốn dồn tất cả các ô có huy chương (a_i > 0) về phía đầu kệ nhưng giữ nguyên thứ tự "
            "trước sau của chúng, còn toàn bộ các ô trống (0) dồn hết về phía cuối kệ. Sau khi dồn "
            "xong, có bao nhiêu ô khác 0 và tổng số huy chương trong K ô đầu tiên là bao nhiêu?"
        ),
        "requirement": (
            "Cho N, K (K <= N) và dãy N số nguyên không âm. Dồn tất cả phần tử bằng 0 về cuối dãy "
            "(giữ nguyên thứ tự các phần tử khác 0), rồi in số phần tử khác 0 và tổng K phần tử đầu tiên."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và K. Dòng thứ hai chứa N số nguyên không âm a_1..a_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số phần tử khác 0 và tổng K phần tử đầu sau khi dồn.",
        "constraints": "2 <= N <= 10^4; 1 <= K <= N; 0 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "6 3\n0 4 0 7 2 5",
                "explanation": (
                    "Dồn các số 0 về cuối, dãy trở thành 4, 7, 2, 5, 0, 0 với 4 phần tử khác 0. "
                    "Tổng 3 phần tử đầu tiên là 4 + 7 + 2 = 13 nên in 4 13."
                ),
            },
            {
                "input": "5 4\n3 0 0 6 0",
                "explanation": (
                    "Sau khi dồn được 3, 6, 0, 0, 0 nên có 2 phần tử khác 0. "
                    "Tổng 4 phần tử đầu tiên là 3 + 6 + 0 + 0 = 9, kết quả là 2 9."
                ),
            },
        ],
        "steps": [
            "Đọc N, K và mảng A; lọc ra danh sách khac0 gồm các phần tử > 0 theo đúng thứ tự xuất hiện.",
            "Số lượng phần tử khác 0 chính là len(khac0).",
            "Vì phần sau đều là số 0 nên tổng K phần tử đầu sau khi dồn chính là tổng của min(K, len(khac0)) phần tử đầu tiên trong khac0.",
        ],
        "solution": (
            "# Lọc giữ nguyên thứ tự các phần tử khác 0 rồi lấy tổng tối đa K phần tử đầu\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "khac0 = []\n"
            "for x in a:\n"
            "    if x > 0:\n"
            "        khac0.append(x)\n"
            "sl = len(khac0)\n"
            "gioi = k if k < sl else sl\n"
            "tong = 0\n"
            "for i in range(gioi):\n"
            "    tong += khac0[i]\n"
            "print(sl, tong)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 3\n0 4 0 7 2 5", 1),
            ("5 4\n3 0 0 6 0", 1),
            ("4 2\n0 0 0 0", 1),
            ("5 5\n1 2 3 4 5", 1),
            ("500 100\n" + " ".join(str(0 if i % 3 == 0 else i + 1) for i in range(500)), 2),
            ("2000 1500\n" + " ".join(str(0 if i % 2 == 0 else 100) for i in range(2000)), 2),
            ("5000 2000\n" + " ".join(["0"] * 3000 + ["100000"] * 2000), 2),
            ("10000 5000\n" + " ".join(str(0 if i % 4 == 0 else (i % 50) + 1) for i in range(10000)), 2),
            ("10000 10000\n" + " ".join(["99999"] * 10000), 2),
            ("8000 1\n" + " ".join(["0"] * 7999 + ["77777"]), 2),
        ],
    },

    # 29. DL100
    {
        "id": "DL100",
        "title": "Thống kê các mã sản phẩm xuất hiện ít nhất K lần",
        "filename": "GIATRIXUATHIENK.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Siêu thị mini phường Sơn Trà lưu danh sách N mã mặt hàng bán chạy trong ngày (mỗi mã "
            "là một số nguyên dương). Quản lý gọi một mã mặt hàng là 'bán chạy nổi bật' nếu mã đó "
            "xuất hiện ít nhất K lần trong danh sách (biết rằng dữ liệu luôn có ít nhất một mã nổi "
            "bật). Hãy lập báo cáo hai dòng: dòng đầu ghi tổng số mã nổi bật khác nhau, dòng hai "
            "ghi mã nổi bật nhỏ nhất và mã nổi bật lớn nhất."
        ),
        "requirement": (
            "Cho N, K và dãy N số nguyên dương (đảm bảo có ít nhất 1 giá trị xuất hiện >= K lần). "
            "Dòng 1 in số lượng giá trị phân biệt có tần suất >= K; dòng 2 in giá trị nhỏ nhất và "
            "lớn nhất trong nhóm đó."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và K. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "Dòng 1 in số lượng giá trị xuất hiện >= K lần. Dòng 2 in giá trị nhỏ nhất và lớn nhất trong các giá trị đó.",
        "constraints": "1 <= K <= N <= 10^5; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "8 2\n5 2 8 2 5 9 5 3",
                "explanation": (
                    "Các giá trị xuất hiện từ 2 lần trở lên gồm số 2 (2 lần) và số 5 (3 lần), tổng cộng 2 giá trị. "
                    "Giá trị nhỏ nhất là 2 và lớn nhất là 5 nên dòng 1 in 2, dòng 2 in 2 5."
                ),
            },
            {
                "input": "6 3\n7 4 7 7 4 1",
                "explanation": (
                    "Chỉ có duy nhất giá trị 7 đạt tần suất 3 >= 3. "
                    "Vì vậy dòng 1 in 1 và dòng 2 in 7 7."
                ),
            },
        ],
        "steps": [
            "Đọc N, K và mảng A; dùng từ điển cnt đếm số lần xuất hiện của từng giá trị trong A.",
            "Duyệt các khóa v trong cnt: nếu cnt[v] >= K thì tăng biến đếm sl và cập nhật giá trị nhỏ nhất nho, lớn nhất lon.",
            "In sl ở dòng đầu và in nho, lon ở dòng thứ hai.",
        ],
        "solution": (
            "# Đếm tần suất bằng từ điển rồi tìm số lượng, min và max các khóa đạt tần suất >= K\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "cnt = {}\n"
            "for x in a:\n"
            "    cnt[x] = cnt.get(x, 0) + 1\n"
            "sl = 0\n"
            "nho = 0\n"
            "lon = 0\n"
            "for v in cnt:\n"
            "    if cnt[v] >= k:\n"
            "        sl += 1\n"
            "        if nho == 0 or v < nho:\n"
            "            nho = v\n"
            "        if v > lon:\n"
            "            lon = v\n"
            "print(sl)\n"
            "print(nho, lon)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 2\n5 2 8 2 5 9 5 3", 1),
            ("6 3\n7 4 7 7 4 1", 1),
            ("5 1\n10 20 30 40 50", 1),
            ("4 4\n9 9 9 9", 1),
            ("1000 10\n" + " ".join(str((i % 50) + 1) for i in range(1000)), 2),
            ("10000 50\n" + " ".join(str((i % 100) + 100) for i in range(10000)), 2),
            ("50000 1000\n" + " ".join(["1"] * 1000 + ["99999"] * 1000 + [str((i % 500) + 2) for i in range(48000)]), 2),
            ("100000 50000\n" + " ".join(["500"] * 50000 + ["600"] * 50000), 2),
            ("80000 100\n" + " ".join(str((i % 700) + 1) for i in range(80000)), 2),
            ("100000 1\n" + " ".join(str(i + 1) for i in range(100000)), 2),
        ],
    },

    # 30. DL101
    {
        "id": "DL101",
        "title": "Tổng lớn nhất và nhỏ nhất của mọi cửa sổ độ dài K",
        "filename": "CUASOKMAXMIN.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trạm thủy văn ven sông Hàn đo lượng nước chảy qua mỗi giờ suốt N giờ liên tiếp, ghi "
            "thành dãy a_1, a_2, ..., a_N mét khối. Để đánh giá biên độ dao động dòng chảy, kỹ sư "
            "xét mọi khoảng thời gian liên tiếp kéo dài đúng K giờ và tính tổng lưu lượng của từng "
            "khoảng K giờ đó. Hãy xác định tổng lưu lượng lớn nhất và tổng lưu lượng nhỏ nhất trong "
            "tất cả các khoảng K giờ liên tiếp."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương và số nguyên dương K (1 <= K <= N). Tìm tổng lớn nhất và "
            "tổng nhỏ nhất trong tất cả các đoạn con liên tiếp có độ dài đúng bằng K."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và K. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng cửa sổ K lớn nhất và nhỏ nhất.",
        "constraints": "2 <= N <= 10^5; 1 <= K <= N; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 3\n4 2 7 1 8 3",
                "explanation": (
                    "Bốn đoạn dài 3 liên tiếp có tổng lần lượt là 4+2+7 = 13, 2+7+1 = 10, 7+1+8 = 16 và 1+8+3 = 12. "
                    "Tổng lớn nhất bằng 16 và nhỏ nhất bằng 10 nên in 16 10."
                ),
            },
            {
                "input": "5 2\n9 5 2 6 4",
                "explanation": (
                    "Các cặp kề nhau có tổng là 14, 7, 8 và 10. "
                    "Tổng lớn nhất là 14 và nhỏ nhất là 7, kết quả là 14 7."
                ),
            },
        ],
        "steps": [
            "Đọc N, K và mảng A; tính tổng của cửa sổ đầu tiên gồm K phần tử đầu cur = sum(A[:K]).",
            "Khởi tạo max_s = cur và min_s = cur.",
            "Trượt cửa sổ với chỉ số r từ K đến N - 1: mỗi bước cập nhật cur = cur + A[r] - A[r - K] và cập nhật max_s, min_s trong tổng thời gian O(N).",
        ],
        "solution": (
            "# Kỹ thuật cửa sổ trượt độ dài cố định K trong O(N)\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "cur = 0\n"
            "for i in range(k):\n"
            "    cur += a[i]\n"
            "max_s = cur\n"
            "min_s = cur\n"
            "for r in range(k, n):\n"
            "    cur += a[r] - a[r - k]\n"
            "    if cur > max_s:\n"
            "        max_s = cur\n"
            "    if cur < min_s:\n"
            "        min_s = cur\n"
            "print(max_s, min_s)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 3\n4 2 7 1 8 3", 1),
            ("5 2\n9 5 2 6 4", 1),
            ("4 4\n3 5 7 9", 1),
            ("5 1\n8 2 9 4 6", 1),
            ("1000 50\n" + " ".join(str((i * 23) % 1000 + 1) for i in range(1000)), 2),
            ("10000 500\n" + " ".join(["1000000000"] * 10000), 2),
            ("50000 1000\n" + " ".join(str((i * 12345) % 1000000000 + 1) for i in range(50000)), 2),
            ("100000 50000\n" + " ".join(["1"] * 50000 + ["1000000000"] * 50000), 2),
            ("80000 100\n" + " ".join(str((i % 200) * 5000000 + 1) for i in range(80000)), 2),
            ("100000 1\n" + " ".join(str((i * 997) % 1000000000 + 1) for i in range(100000)), 2),
        ],
    },

    # 31. DL102
    {
        "id": "DL102",
        "title": "Trả lời nhanh nhiều truy vấn tổng đoạn bằng mảng cộng dồn",
        "filename": "TRUYVANTONGDOAN.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Hệ thống thống kê khách tham quan bảo tàng Đà Nẵng lưu lượng khách của N ngày liên "
            "tiếp là a_1, a_2, ..., a_N. Ban quản lý gửi Q câu hỏi liên tiếp, mỗi câu hỏi gồm hai "
            "mốc ngày (l, r) yêu cầu tính tổng số lượt khách từ ngày l đến hết ngày r. Nếu tính "
            "cộng lại từng ngày cho mỗi câu hỏi sẽ rất chậm khi N lớn; hãy dùng mảng tổng tiền tố "
            "để in nhanh đáp án của từng truy vấn trên một dòng riêng."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương và Q truy vấn (l, r) (1 <= l <= r <= N). Với mỗi truy vấn, "
            "in ra tổng a_l + a_{l+1} + ... + a_r trên một dòng."
        ),
        "inputDesc": "Dòng 1: N và Q. Dòng 2: N số a_1..a_N. Q dòng tiếp theo: mỗi dòng gồm hai số l và r.",
        "outputDesc": "Gồm Q dòng, dòng thứ j ghi tổng của đoạn [l_j, r_j].",
        "constraints": "1 <= N <= 10^5; 2 <= Q <= 100; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 2 <= Q <= 20; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 2 <= Q <= 100; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 3\n3 7 2 8 5\n1 3\n2 5\n4 4",
                "explanation": (
                    "Đoạn [1, 3] có tổng 3 + 7 + 2 = 12; đoạn [2, 5] có tổng 7 + 2 + 8 + 5 = 22; đoạn [4, 4] gồm một số là 8. "
                    "Ba dòng kết quả lần lượt là 12, 22 và 8."
                ),
            },
            {
                "input": "4 2\n10 20 30 40\n1 4\n2 3",
                "explanation": (
                    "Tổng toàn bộ đoạn [1, 4] bằng 100 và tổng đoạn giữa [2, 3] bằng 20 + 30 = 50. "
                    "Chương trình in 100 ở dòng đầu và 50 ở dòng sau."
                ),
            },
        ],
        "steps": [
            "Đọc N, Q và mảng A; xây dựng mảng cộng dồn pref gồm N + 1 phần tử với pref[0] = 0 và pref[i] = pref[i - 1] + A[i - 1].",
            "Nhận xét tổng đoạn từ vị trí l đến r (1-based) đúng bằng pref[r] - pref[l - 1] trong thời gian O(1).",
            "Lần lượt đọc từng cặp (l, r) trong Q truy vấn và in pref[r] - pref[l - 1].",
        ],
        "solution": (
            "# Tiền xử lý mảng cộng dồn O(N) để trả lời mỗi truy vấn tổng đoạn trong O(1)\n"
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "pref = [0] * (n + 1)\n"
            "for i in range(n):\n"
            "    pref[i + 1] = pref[i] + a[i]\n"
            "for _ in range(q):\n"
            "    l, r = map(int, input().split())\n"
            "    print(pref[r] - pref[l - 1])"
        ),
        "starterCode": (
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 3\n3 7 2 8 5\n1 3\n2 5\n4 4", 1),
            ("4 2\n10 20 30 40\n1 4\n2 3", 1),
            ("3 2\n5 5 5\n1 2\n2 3", 1),
            ("6 3\n1 2 3 4 5 6\n1 6\n3 5\n2 2", 1),
            ("1000 10\n" + " ".join(str(i + 1) for i in range(1000)) + "\n" + "\n".join(f"{i * 50 + 1} {i * 50 + 300}" for i in range(10)), 2),
            ("10000 20\n" + " ".join(["1000000000"] * 10000) + "\n" + "\n".join(f"{i * 100 + 1} {10000 - i * 100}" for i in range(20)), 2),
            ("50000 30\n" + " ".join(str((i * 37) % 1000000 + 1) for i in range(50000)) + "\n" + "\n".join(f"{i * 1000 + 1} {i * 1000 + 15000}" for i in range(30)), 2),
            ("100000 50\n" + " ".join(["999999999"] * 100000) + "\n" + "\n".join(f"{i * 500 + 1} {50000 + i * 500}" for i in range(50)), 2),
            ("80000 40\n" + " ".join(str((i % 100) * 10000000 + 5) for i in range(80000)) + "\n" + "\n".join(f"{i * 1000 + 1} {40000 + i * 1000}" for i in range(40)), 2),
            ("100000 100\n" + " ".join(str(i + 1) for i in range(100000)) + "\n" + "\n".join(f"{i * 500 + 1} {100000 - i * 200}" for i in range(100)), 2),
        ],
    },

    # 32. DL103
    {
        "id": "DL103",
        "title": "Lợi nhuận tối đa một lượt và nhiều lượt mua bán vật phẩm",
        "filename": "LOINHUANMUABAN.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong trò chơi mô phỏng kinh doanh nông sản tại câu lạc bộ kỹ năng phường Hòa Xuân, "
            "giá một giỏ trái cây qua N ngày liên tiếp lần lượt là a_1, a_2, ..., a_N đồng. Ban tổ "
            "chức đặt ra hai kịch bản so sánh (luôn chỉ giữ tối đa 1 giỏ tại một thời điểm): kịch "
            "bản 1 chỉ được mua 1 lần ở ngày i rồi bán 1 lần ở ngày j > i; kịch bản 2 được phép mua "
            "bán nhiều lần không chồng chéo (có thể bán rồi mua lại cùng ngày). Hãy tính lợi nhuận "
            "tối đa của cả hai kịch bản (nếu không có lãi thì bằng 0)."
        ),
        "requirement": (
            "Cho dãy giá N ngày a_1..a_N. Tính lợi nhuận lớn nhất khi thực hiện tối đa 1 giao dịch "
            "(mua i < bán j) và lợi nhuận lớn nhất khi thực hiện không giới hạn giao dịch không chồng chéo."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là lợi nhuận tối đa 1 lượt và nhiều lượt.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "6\n7 1 5 3 6 4",
                "explanation": (
                    "Nếu chỉ giao dịch 1 lần, mua ở giá 1 và bán ở giá 6 lãi tối đa 5 đồng. "
                    "Nếu được giao dịch nhiều lần, mua 1 bán 5 (lãi 4) rồi mua 3 bán 6 (lãi 3), tổng lãi 7 đồng, in 5 7."
                ),
            },
            {
                "input": "5\n2 4 6 8 10",
                "explanation": (
                    "Giá tăng liên tục từ 2 lên 10 nên cả hai kịch bản đều đạt cùng mức lãi tối đa 10 - 2 = 8 đồng. "
                    "Chương trình in ra 8 8."
                ),
            },
        ],
        "steps": [
            "Với kịch bản 1 giao dịch: theo dõi giá thấp nhất đã gặp min_gia = A[0] khi duyệt qua từng ngày và cập nhật lai1 = max(lai1, A[i] - min_gia).",
            "Với kịch bản nhiều giao dịch: mọi bước tăng giá giữa hai ngày kề nhau A[i] > A[i - 1] đều đóng góp phần lãi (A[i] - A[i - 1]) vào tổng lai_nhieu.",
            "Chạy một vòng lặp O(N) duy nhất tính đồng thời lai1 và lai_nhieu rồi in ra.",
        ],
        "solution": (
            "# Duyệt một lượt O(N) tính đồng thời lãi tối đa 1 giao dịch và nhiều giao dịch\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "min_gia = a[0]\n"
            "lai1 = 0\n"
            "lai_nhieu = 0\n"
            "for i in range(1, n):\n"
            "    if a[i] < min_gia:\n"
            "        min_gia = a[i]\n"
            "    elif a[i] - min_gia > lai1:\n"
            "        lai1 = a[i] - min_gia\n"
            "    if a[i] > a[i - 1]:\n"
            "        lai_nhieu += a[i] - a[i - 1]\n"
            "print(lai1, lai_nhieu)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n7 1 5 3 6 4", 1),
            ("5\n2 4 6 8 10", 1),
            ("4\n9 7 5 3", 1),
            ("5\n5 5 5 5 5", 1),
            ("1000\n" + " ".join(str((i * 17) % 500 + 1) for i in range(1000)), 2),
            ("10000\n" + " ".join(["1", "1000000000"] * 5000), 2),
            ("50000\n" + " ".join(str(50000 - i) for i in range(50000)), 2),
            ("100000\n" + " ".join(str((i * 123456) % 1000000000 + 1) for i in range(100000)), 2),
            ("80000\n" + " ".join(str(i * 10000 + 1) for i in range(80000)), 2),
            ("100000\n" + " ".join(["100", "500000000", "200", "1000000000"] * 25000), 2),
        ],
    },
]
