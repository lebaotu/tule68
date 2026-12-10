# -*- coding: utf-8 -*-
"""
Đợt 15a: 28 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: so-hoc (SH089–SH095), chu-so (CS089–CS095),
xau-ky-tu (XK089–XK095), danh-sach (DL089–DL095).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM SO-HOC (7 bài: SH089 - SH095)
    # ------------------------------------------------------------------

    # 1. SH089
    {
        "id": "SH089",
        "title": "Số có đúng ba ước nguyên tố khác nhau",
        "filename": "SOUOCNGUYENTO3.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy, câu lạc bộ Tin học Trường Tiểu học Huỳnh Ngọc Huệ tổ chức buổi ôn luyện "
            "phân tích số tại phòng máy tầng hai. Cô giáo treo lên bảng quy tắc chọn mã thẻ thưởng: "
            "một số nguyên dương N được gọi là mã tam nguyên nếu trong phân tích thừa số nguyên tố "
            "của N có xuất hiện đúng ba số nguyên tố khác nhau, không kể số mũ lặp lại. Ví dụ số 30 "
            "bằng 2 × 3 × 5 hay số 60 bằng 2 × 2 × 3 × 5 đều hợp lệ. Gia Hưng vừa nhận tấm thẻ ghi "
            "số N, liệu tấm thẻ ấy có phải mã tam nguyên hay không?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem N có đúng 3 ước nguyên tố phân biệt hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N có đúng 3 ước nguyên tố khác nhau, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "60",
                "explanation": (
                    "Phân tích 60 ra thừa số nguyên tố thu được 2 × 2 × 3 × 5. "
                    "Các ước nguyên tố phân biệt của 60 gồm 2, 3 và 5, có đúng 3 số nên đáp án là YES."
                ),
            },
            {
                "input": "36",
                "explanation": (
                    "Số 36 phân tích thành 2 × 2 × 3 × 3. "
                    "Tập ước nguyên tố phân biệt chỉ gồm hai số 2 và 3, khác 3 nên chương trình in NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo biến đếm số ước nguyên tố phân biệt bằng 0.",
            "Duyệt ước thử d từ 2 đến căn bậc hai của phần còn lại: nếu chia hết thì tăng biến đếm lên 1 và chia liên tục cho d đến khi hết chia hết.",
            "Sau vòng lặp, nếu phần còn lại lớn hơn 1 thì đó là thêm một ước nguyên tố nữa; kiểm tra biến đếm có bằng 3 hay không để in YES hoặc NO.",
        ],
        "solution": (
            "# Đếm số lượng ước nguyên tố phân biệt của N bằng phép thử chia\n"
            "n = int(input())\n"
            "dem = 0\n"
            "d = 2\n"
            "tam = n\n"
            "while d * d <= tam:\n"
            "    if tam % d == 0:\n"
            "        dem += 1\n"
            "        while tam % d == 0:\n"
            "            tam //= d\n"
            "    d += 1\n"
            "if tam > 1:\n"
            "    dem += 1\n"
            "if dem == 3:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("60", 1),
            ("36", 1),
            ("30", 1),
            ("210", 1),
            ("999", 2),
            ("1000000", 2),
            ("510510", 2),
            ("999990", 2),
            ("876540", 2),
            ("999983", 2),
        ],
    },

    # 2. SH090
    {
        "id": "SH090",
        "title": "Đếm ước chung chẵn và ước chung lẻ",
        "filename": "UOCCHUNGCHANLE.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Để chuẩn bị phần quà cho ngày hội sách tại phường An Hải, thầy phụ trách giao cho "
            "Khánh Vy A quyển truyện tranh và B chiếc kẹp sách hình cầu Rồng. Khánh Vy muốn chia "
            "đều cả hai loại quà vào các túi giống hệt nhau sao cho không thừa món nào, tức là số "
            "túi phải là ước chung nguyên dương của A và B. Cô bé băn khoăn không biết có bao nhiêu "
            "cách chọn số túi là số chẵn và bao nhiêu cách chọn số túi là số lẻ. Hai con số Khánh "
            "Vy cần tìm lần lượt là bao nhiêu?"
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B. Đếm số lượng ước chung nguyên dương chẵn và số lượng "
            "ước chung nguyên dương lẻ của A và B."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi một dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số ước chung chẵn và số ước chung lẻ của A và B.",
        "constraints": "1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "24 36",
                "explanation": (
                    "Ước chung lớn nhất của 24 và 36 là 12 nên các ước chung gồm 1, 2, 3, 4, 6 và 12. "
                    "Trong nhóm này có 4 số chẵn (2, 4, 6, 12) và 2 số lẻ (1, 3), do đó kết quả là 4 2."
                ),
            },
            {
                "input": "15 45",
                "explanation": (
                    "Hai số 15 và 45 có ước chung lớn nhất bằng 15, sinh ra bốn ước chung là 1, 3, 5 và 15. "
                    "Không có ước chung chẵn nào và có đủ 4 ước chung lẻ nên in 0 4."
                ),
            },
        ],
        "steps": [
            "Đọc hai số A, B và tìm ước chung lớn nhất G của A và B bằng thuật toán Euclid.",
            "Mọi ước chung của A và B đều chính là ước nguyên dương của G.",
            "Duyệt các ước u của G từ 1 đến căn bậc hai của G, kiểm tra tính chẵn lẻ của u và G // u (tránh đếm trùng khi u * u == G) để cộng vào hai bộ đếm chẵn và lẻ rồi in ra.",
        ],
        "solution": (
            "# Tìm ƯCLN rồi đếm số ước chẵn và ước lẻ của ƯCLN đó\n"
            "a, b = map(int, input().split())\n"
            "x = a\n"
            "y = b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "g = x\n"
            "chan = 0\n"
            "le = 0\n"
            "u = 1\n"
            "while u * u <= g:\n"
            "    if g % u == 0:\n"
            "        if u % 2 == 0:\n"
            "            chan += 1\n"
            "        else:\n"
            "            le += 1\n"
            "        v = g // u\n"
            "        if v != u:\n"
            "            if v % 2 == 0:\n"
            "                chan += 1\n"
            "            else:\n"
            "                le += 1\n"
            "    u += 1\n"
            "print(chan, le)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("24 36", 1),
            ("15 45", 1),
            ("1 1", 1),
            ("100 250", 1),
            ("720720 360360", 2),
            ("999983 999979", 2),
            ("524288 786432", 2),
            ("999999 666666", 2),
            ("1000000 500000", 2),
            ("831600 554400", 2),
        ],
    },

    # 3. SH091
    {
        "id": "SH091",
        "title": "Số có độ dư ước lớn nhất",
        "filename": "SODUDATMAX.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ ngoại khóa Toán học ở phường Sơn Trà, cô giáo giới thiệu khái niệm độ hào "
            "phóng của một số nguyên dương X: ta tính tổng mọi ước nguyên dương thực sự nhỏ hơn X "
            "rồi trừ đi chính X. Chẳng hạn số 12 có các ước nhỏ hơn nó là 1, 2, 3, 4, 6 với tổng 16, "
            "nên độ hào phóng bằng 16 - 12 = 4. Với giới hạn nguyên dương N cho trước, đội của Nhật "
            "Minh cần tìm số X từ 1 đến N đạt độ hào phóng cao nhất (nếu hòa chọn X nhỏ nhất). Đội "
            "bạn ấy sẽ chọn số X nào và đạt độ hào phóng bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 12). Tìm số nguyên X trong đoạn [1, N] có hiệu "
            "(tổng các ước nguyên dương nhỏ hơn X) - X đạt giá trị lớn nhất; nếu nhiều số cùng đạt "
            "giá trị lớn nhất thì chọn X nhỏ nhất."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số X tìm được và giá trị độ hào phóng lớn nhất đó.",
        "constraints": "12 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 12 <= N <= 1 000.",
            "Subtest 2 (60%): 12 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "20",
                "explanation": (
                    "Trong đoạn từ 1 đến 20, các số có tổng ước nhỏ hơn nó vượt chính nó gồm 12 (tổng 16, dư 4), "
                    "18 (tổng 21, dư 3) và 20 (tổng 22, dư 2). "
                    "Số 12 đạt độ dư lớn nhất bằng 4 nên in ra 12 4."
                ),
            },
            {
                "input": "30",
                "explanation": (
                    "Kiểm tra từ 12 đến 30 thấy số 24 có các ước thực sự 1, 2, 3, 4, 6, 8, 12 với tổng 36, "
                    "tạo ra độ dư 36 - 24 = 12, trong khi số 30 có tổng ước thực sự 42 và độ dư cũng bằng 12. "
                    "Do cần lấy X nhỏ nhất khi bằng nhau, đáp án là 24 12."
                ),
            },
        ],
        "steps": [
            "Đọc N và tạo mảng tong_uoc gồm N + 1 phần tử khởi tạo bằng 0 để lưu tổng các ước nhỏ hơn mỗi số.",
            "Dùng sàng bội: với mỗi ước d từ 1 đến N // 2, cộng d vào tong_uoc[m] cho mọi bội m = 2*d, 3*d, ... <= N.",
            "Duyệt x từ 1 đến N, tính hiệu tong_uoc[x] - x và cập nhật kết quả tốt nhất khi hiệu lớn hơn hẳn mức tối đa hiện có.",
        ],
        "solution": (
            "# Dùng sàng bội để tính tổng các ước thực sự cho mọi số từ 1 đến N\n"
            "n = int(input())\n"
            "tong_uoc = [0] * (n + 1)\n"
            "for d in range(1, n // 2 + 1):\n"
            "    for m in range(d * 2, n + 1, d):\n"
            "        tong_uoc[m] += d\n"
            "best_x = 12\n"
            "best_du = -1\n"
            "for x in range(1, n + 1):\n"
            "    du = tong_uoc[x] - x\n"
            "    if du > best_du:\n"
            "        best_du = du\n"
            "        best_x = x\n"
            "print(best_x, best_du)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("20", 1),
            ("30", 1),
            ("12", 1),
            ("100", 1),
            ("500", 2),
            ("2000", 2),
            ("10000", 2),
            ("50000", 2),
            ("83160", 2),
            ("100000", 2),
        ],
    },

    # 4. SH092
    {
        "id": "SH092",
        "title": "Đếm số chia hết cho đúng một trong ba số",
        "filename": "CHIAHETDUNG1.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại sân vận động nhỏ của phường Hòa Khánh, huấn luyện viên xếp N chiếc cọc tập chạy "
            "đánh số liên tiếp từ 1 đến N. Ông gắn cờ đỏ lên các cọc chia hết cho A, gắn cờ xanh "
            "lên các cọc chia hết cho B và gắn cờ vàng lên các cọc chia hết cho C. Những chiếc cọc "
            "chỉ được cắm duy nhất một lá cờ (không bị hai hay ba màu cờ cùng chọn) sẽ được dùng "
            "làm điểm đặt chai nước tiếp sức. Hãy tính xem trên sân có bao nhiêu chiếc cọc đặt nước?"
        ),
        "requirement": (
            "Cho bốn số nguyên dương N, A, B, C. Đếm số lượng số nguyên từ 1 đến N chia hết cho "
            "đúng 1 trong 3 số A, B, C."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương N, A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số lượng cọc chỉ có đúng một lá cờ.",
        "constraints": "1 <= N <= 10^6; 2 <= A, B, C <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 2 <= A, B, C <= 50.",
            "Subtest 2 (60%): 1 <= N <= 10^6; 2 <= A, B, C <= 100.",
        ],
        "examples": [
            {
                "input": "12 2 3 5",
                "explanation": (
                    "Trong các số từ 1 đến 12, các bội của 2 là 2, 4, 6, 8, 10, 12; bội của 3 là 3, 6, 9, 12; bội của 5 là 5, 10. "
                    "Bỏ đi những số trùng 6, 10, 12 thì còn đúng 6 số chia hết cho duy nhất một số là 2, 3, 4, 5, 8 và 9."
                ),
            },
            {
                "input": "20 4 6 8",
                "explanation": (
                    "Bội của 4 gồm 4, 8, 12, 16, 20; bội của 6 gồm 6, 12, 18; bội của 8 gồm 8, 16. "
                    "Các số 8, 12, 16 đều xuất hiện từ hai tập trở lên nên chỉ còn 4, 6, 18 và 20, tổng cộng 4 số."
                ),
            },
        ],
        "steps": [
            "Đọc N, A, B, C và tính bội chung nhỏ nhất của từng cặp (A, B), (B, C), (C, A) và cả bộ ba (A, B, C).",
            "Gọi cA = N // A, cB = N // B, cC = N // C, cùng các số lượng bội chung đôi cAB, cBC, cCA và bội chung ba cABC.",
            "Áp dụng công thức bù trừ cho đúng 1 tập: kết quả = cA + cB + cC - 2 * (cAB + cBC + cCA) + 3 * cABC.",
        ],
        "solution": (
            "# Áp dụng nguyên lý bù trừ để đếm số chia hết cho đúng 1 trong 3 số A, B, C\n"
            "n, a, b, c = map(int, input().split())\n"
            "x, y = a, b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "ab = (a // x) * b\n"
            "x, y = b, c\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "bc = (b // x) * c\n"
            "x, y = a, c\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "ac = (a // x) * c\n"
            "x, y = ab, c\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "abc = (ab // x) * c\n"
            "kq = (n // a) + (n // b) + (n // c) - 2 * ((n // ab) + (n // bc) + (n // ac)) + 3 * (n // abc)\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12 2 3 5", 1),
            ("20 4 6 8", 1),
            ("100 3 5 7", 1),
            ("1000 10 15 20", 1),
            ("50000 6 10 14", 2),
            ("123456 7 11 13", 2),
            ("500000 12 18 24", 2),
            ("999999 17 19 23", 2),
            ("1000000 97 98 99", 2),
            ("1000000 2 2 2", 2),
        ],
    },

    # 5. SH093
    {
        "id": "SH093",
        "title": "Tổng thừa số nguyên tố và số mũ cao nhất",
        "filename": "TONGTHUASODUYNHAT.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong phòng thí nghiệm mã hóa học sinh tại phường Hải Châu, mỗi bộ dữ liệu mật được "
            "gắn một khóa số nguyên dương N rất lớn. Để kiểm tra độ bền của khóa, hệ thống phân "
            "tích N thành tích các lũy thừa của những số nguyên tố phân biệt rồi ghi nhận hai chỉ "
            "số: tổng của tất cả các cơ số nguyên tố khác nhau (mỗi thừa số nguyên tố chỉ cộng một "
            "lần) và số mũ lớn nhất xuất hiện trong phân tích. Em hãy xác định hai chỉ số bảo mật "
            "này cho khóa N."
        ),
        "requirement": (
            "Cho số nguyên dương N. Phân tích N ra thừa số nguyên tố, tính tổng các thừa số nguyên "
            "tố phân biệt và tìm số mũ lớn nhất trong phân tích đó."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng các ước nguyên tố phân biệt và số mũ lớn nhất.",
        "constraints": "2 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "72",
                "explanation": (
                    "Số 72 phân tích thành 2^3 × 3^2 nên các thừa số nguyên tố phân biệt là 2 và 3 với tổng bằng 5. "
                    "Giữa hai số mũ 3 và 2, số mũ lớn nhất là 3 nên chương trình in 5 3."
                ),
            },
            {
                "input": "250",
                "explanation": (
                    "Số 250 phân tích thành 2 × 5^3 nên các thừa số nguyên tố phân biệt là 2 và 5 với tổng bằng 7. "
                    "Số mũ lớn nhất là 3, cho ra cặp kết quả 7 3."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và xử lý riêng thừa số 2 (nếu chia hết) để các bước sau chỉ cần duyệt số lẻ d = 3, 5, 7, ... đến căn bậc hai của phần còn lại.",
            "Với mỗi thừa số nguyên tố d chia hết phần còn lại, cộng d vào tổng cơ số và đếm số lần chia hết để cập nhật số mũ lớn nhất.",
            "Sau vòng lặp, nếu phần còn lại lớn hơn 1 thì cộng thêm nó vào tổng cơ số và cập nhật số mũ lớn nhất với 1.",
        ],
        "solution": (
            "# Phân tích N <= 10^12 ra thừa số nguyên tố để lấy tổng cơ số và số mũ lớn nhất\n"
            "n = int(input())\n"
            "tong_p = 0\n"
            "max_mu = 0\n"
            "tam = n\n"
            "if tam % 2 == 0:\n"
            "    tong_p += 2\n"
            "    mu = 0\n"
            "    while tam % 2 == 0:\n"
            "        tam //= 2\n"
            "        mu += 1\n"
            "    if mu > max_mu:\n"
            "        max_mu = mu\n"
            "d = 3\n"
            "while d * d <= tam:\n"
            "    if tam % d == 0:\n"
            "        tong_p += d\n"
            "        mu = 0\n"
            "        while tam % d == 0:\n"
            "            tam //= d\n"
            "            mu += 1\n"
            "        if mu > max_mu:\n"
            "            max_mu = mu\n"
            "    d += 2\n"
            "if tam > 1:\n"
            "    tong_p += tam\n"
            "    if max_mu < 1:\n"
            "        max_mu = 1\n"
            "print(tong_p, max_mu)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("72", 1),
            ("250", 1),
            ("17", 1),
            ("1024", 1),
            ("999999937", 2),
            ("1000000000000", 2),
            ("999999999989", 2),
            ("68719476736", 2),
            ("999999990000", 2),
            ("897612484786", 2),
        ],
    },

    # 6. SH094
    {
        "id": "SH094",
        "title": "Đếm số chính phương chia hết cho K",
        "filename": "CHINHPHUONGCHIAK.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Kiến trúc sư quy hoạch khu vườn hình vuông tại xã Hòa Vang dự định lát gạch thành một "
            "sân vuông có diện tích là một số chính phương nằm trong khoảng từ L đến R mét vuông. "
            "Ngoài ra, để hệ thống ống tưới chia khu được đồng đều, tổng diện tích sân còn phải "
            "chia hết cho số nguyên dương K. Nhóm thiết kế muốn thống kê xem có bao nhiêu phương án "
            "diện tích sân vuông thỏa mãn cả hai điều kiện trên. Con số phương án hợp lệ là bao nhiêu?"
        ),
        "requirement": (
            "Cho ba số nguyên dương L, R và K. Đếm số lượng số chính phương x thỏa mãn L <= x <= R "
            "và x chia hết cho K."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương L, R, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số lượng số chính phương chia hết cho K trong đoạn [L, R].",
        "constraints": "1 <= L <= R <= 10^12; 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^6; 1 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12; 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "1 100 12",
                "explanation": (
                    "Để m^2 chia hết cho 12 = 2^2 × 3 thì m phải chia hết cho 2 × 3 = 6. "
                    "Trong đoạn từ 1 đến 100 có duy nhất một bội của 6 có bình phương nằm trong đoạn là 6^2 = 36, nên đáp án là 1."
                ),
            },
            {
                "input": "10 500 8",
                "explanation": (
                    "Vì 8 = 2^3 nên m^2 chia hết cho 8 khi và chỉ khi m chia hết cho 2^2 = 4. "
                    "Các giá trị m chia hết cho 4 có bình phương thuộc [10, 500] gồm 4 (16), 8 (64), 12 (144), 16 (256) và 20 (400), tổng cộng 5 số."
                ),
            },
        ],
        "steps": [
            "Phân tích K ra thừa số nguyên tố p^e để tìm số nguyên dương m nhỏ nhất sao cho m^2 chia hết cho K: với mỗi p^e, nhân m thêm p^((e + 1) // 2).",
            "Tìm hai cận nguyên trái a = ceil(sqrt(L)) và phải b = floor(sqrt(R)) bằng tính căn nguyên chính xác (điều chỉnh ±1 bằng phép nhân).",
            "Nếu a > b thì kết quả bằng 0; ngược lại đếm số bội của m trong đoạn [a, b] theo công thức b // m - (a - 1) // m.",
        ],
        "solution": (
            "# Tìm m nhỏ nhất sao cho K | m^2 rồi đếm bội của m trong [ceil(sqrt(L)), floor(sqrt(R))]\n"
            "l, r, k = map(int, input().split())\n"
            "m = 1\n"
            "tam = k\n"
            "d = 2\n"
            "while d * d <= tam:\n"
            "    if tam % d == 0:\n"
            "        e = 0\n"
            "        while tam % d == 0:\n"
            "            tam //= d\n"
            "            e += 1\n"
            "        m *= d ** ((e + 1) // 2)\n"
            "    d += 1\n"
            "if tam > 1:\n"
            "    m *= tam\n"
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
            "if a > b:\n"
            "    print(0)\n"
            "else:\n"
            "    print(b // m - (a - 1) // m)"
        ),
        "starterCode": (
            "l, r, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 100 12", 1),
            ("10 500 8", 1),
            ("1 1000 1", 1),
            ("50 90 100", 1),
            ("1 1000000 72", 2),
            ("100 1000000000000 360", 2),
            ("10000000000 1000000000000 999983", 2),
            ("1 1000000000000 500000", 2),
            ("123456789 987654321000 144", 2),
            ("999999999999 1000000000000 1000000", 2),
        ],
    },

    # 7. SH095
    {
        "id": "SH095",
        "title": "Đếm ước chung và tìm ước chung nhỏ thứ K",
        "filename": "UOCCHUNGTHUK.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Tại xưởng đóng tàu gỗ truyền thống ở phường Liên Chiểu, bác thợ cả có hai thanh gỗ dài "
            "A milimét và B milimét. Bác liệt kê toàn bộ các độ dài nguyên dương có thể cắt đều cả "
            "hai thanh mà không dư mẩu nào, rồi sắp xếp danh sách độ dài ấy theo thứ tự tăng dần "
            "từ nhỏ đến lớn. Bác muốn biết danh sách có tất cả bao nhiêu độ dài và độ dài đứng ở "
            "vị trí thứ K là bao nhiêu (nếu danh sách ít hơn K phần tử thì ghi 0). Kết quả bác thợ "
            "cần là cặp số nào?"
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B và K. Tìm tổng số ước chung nguyên dương của A và B, đồng "
            "thời tìm ước chung nhỏ thứ K (theo thứ tự tăng dần; nếu có ít hơn K ước chung thì in 0)."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số lượng ước chung và ước chung nhỏ thứ K (hoặc 0 nếu không tồn tại).",
        "constraints": "1 <= A, B <= 10^12; 1 <= K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 10^6; 1 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^12; 1 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "36 60 4",
                "explanation": (
                    "Ước chung lớn nhất của 36 và 60 là 12 nên các ước chung xếp tăng dần gồm 1, 2, 3, 4, 6 và 12. "
                    "Danh sách có tất cả 6 ước chung và phần tử đứng thứ 4 là số 4, cho kết quả 6 4."
                ),
            },
            {
                "input": "18 27 5",
                "explanation": (
                    "Ước chung lớn nhất của 18 và 27 bằng 9 nên chỉ có 3 ước chung là 1, 3 và 9. "
                    "Do 3 nhỏ hơn vị trí yêu cầu K = 5 nên không tồn tại ước chung thứ 5, kết quả là 3 0."
                ),
            },
        ],
        "steps": [
            "Đọc A, B, K và tính ước chung lớn nhất G của A và B bằng thuật toán Euclid.",
            "Duyệt u từ 1 đến căn bậc hai của G để gom các ước nhỏ vào danh sách nho và các ước đối ứng G // u vào danh sách lon.",
            "Đảo ngược danh sách lon rồi nối vào sau danh sách nho để có toàn bộ ước chung theo thứ tự tăng dần, sau đó lấy tổng độ dài và phần tử thứ K (hoặc 0 nếu K vượt độ dài).",
        ],
        "solution": (
            "# Tìm ƯCLN(A, B), liệt kê có thứ tự các ước của ƯCLN trong O(sqrt(G))\n"
            "a, b, k = map(int, input().split())\n"
            "x, y = a, b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "g = x\n"
            "nho = []\n"
            "lon = []\n"
            "u = 1\n"
            "while u * u <= g:\n"
            "    if g % u == 0:\n"
            "        nho.append(u)\n"
            "        if u * u != g:\n"
            "            lon.append(g // u)\n"
            "    u += 1\n"
            "lon.reverse()\n"
            "ds = nho + lon\n"
            "tong = len(ds)\n"
            "if k <= tong:\n"
            "    print(tong, ds[k - 1])\n"
            "else:\n"
            "    print(tong, 0)"
        ),
        "starterCode": (
            "a, b, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("36 60 4", 1),
            ("18 27 5", 1),
            ("100 100 1", 1),
            ("720 480 12", 1),
            ("1000000000000 500000000000 50", 2),
            ("999999999989 999999999989 2", 2),
            ("864864000000 432432000000 100", 2),
            ("123456789012 987654321096 3", 2),
            ("720720000000 360360000000 5000", 2),
            ("1000000000000 1000000000000 169", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM CHU-SO (7 bài: CS089 - CS095)
    # ------------------------------------------------------------------

    # 8. CS089
    {
        "id": "CS089",
        "title": "Kiểm tra số răng cưa",
        "filename": "SORANGCUA.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trên chuyến xe buýt dọc bờ biển phường Ngũ Hành Sơn, Minh Anh nghĩ ra trò chơi quan "
            "sát số vé xe có từ ba chữ số trở lên. Bạn ấy gọi một số nguyên dương N là số răng cưa "
            "nếu các chữ số liên tiếp luôn khác nhau và luân phiên lên xuống đều đặn: cứ tăng rồi "
            "giảm rồi tăng, hoặc giảm rồi tăng rồi giảm. Chẳng hạn 15283 và 94726 là số răng cưa, "
            "còn 1232 hay 4425 thì không. Chiếc vé mang số N của Minh Anh có đạt tiêu chuẩn số răng "
            "cưa không?"
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất 3 chữ số. Kiểm tra xem các chữ số liên tiếp của N có "
            "luôn khác nhau và đổi chiều tăng - giảm luân phiên hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số răng cưa, ngược lại in ra NO.",
        "constraints": "100 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 100 <= N <= 100 000.",
            "Subtest 2 (60%): 100 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "15283",
                "explanation": (
                    "Xét hiệu giữa các cặp chữ số kề nhau của 15283: 1 < 5 (tăng), 5 > 2 (giảm), 2 < 8 (tăng) và 8 > 3 (giảm). "
                    "Mọi cặp liên tiếp đều đổi chiều đúng quy luật răng cưa nên in ra YES."
                ),
            },
            {
                "input": "73284",
                "explanation": (
                    "Ở ba chữ số đầu là 7, 3, 2, ta thấy 7 > 3 rồi lại tiếp tục 3 > 2 là hai bước giảm liền nhau. "
                    "Vì không luân phiên đổi chiều nên số này không phải số răng cưa, đáp án là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng xâu chữ số s và kiểm tra cặp đầu tiên s[0] với s[1]: nếu bằng nhau thì kết luận NO ngay.",
            "Lưu dấu chiều đầu tiên (+1 nếu tăng, -1 nếu giảm), rồi duyệt các cặp kề nhau tiếp theo từ vị trí 1 đến len(s) - 2.",
            "Mỗi bước nếu hai chữ số bằng nhau hoặc chiều mới trùng với chiều ngay trước đó thì gán cờ sai; cuối cùng in YES nếu hợp lệ, ngược lại in NO.",
        ],
        "solution": (
            "# Kiểm tra các chữ số kề nhau luôn khác nhau và luân phiên đổi chiều tăng/giảm\n"
            "s = input().strip()\n"
            "ok = True\n"
            "if s[0] == s[1]:\n"
            "    ok = False\n"
            "else:\n"
            "    if s[1] > s[0]:\n"
            "        chieu = 1\n"
            "    else:\n"
            "        chieu = -1\n"
            "    for i in range(1, len(s) - 1):\n"
            "        if s[i + 1] == s[i]:\n"
            "            ok = False\n"
            "            break\n"
            "        if s[i + 1] > s[i]:\n"
            "            moi = 1\n"
            "        else:\n"
            "            moi = -1\n"
            "        if moi == chieu:\n"
            "            ok = False\n"
            "            break\n"
            "        chieu = moi\n"
            "if ok:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("15283", 1),
            ("73284", 1),
            ("909", 1),
            ("4425", 1),
            ("947261", 2),
            ("192837", 2),
            ("1000000", 2),
            ("817263", 2),
            ("526162", 2),
            ("381929", 2),
        ],
    },

    # 9. CS090
    {
        "id": "CS090",
        "title": "Tách chữ số chẵn lẻ ghép thành hai số",
        "filename": "TACHCHANLEGHEP.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Giờ ra chơi tại Trường Tiểu học Huỳnh Ngọc Huệ, nhóm bạn lớp 5B chơi trò tách mã thẻ "
            "thư viện. Từ một số nguyên dương N, người chơi giữ nguyên thứ tự từ trái sang phải rồi "
            "nhặt riêng tất cả chữ số chẵn ghép thành số thứ nhất, nhặt riêng tất cả chữ số lẻ ghép "
            "thành số thứ hai (bỏ các chữ số 0 thừa ở đầu, nếu không có chữ số thuộc nhóm nào thì "
            "số đó bằng 0). Sau đó cộng hai số vừa tạo để lấy tổng kiểm tra. Ba số thu được lần lượt "
            "là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Tách các chữ số chẵn thành số C và các chữ số lẻ thành số L "
            "(giữ thứ tự từ trái sang phải, bằng 0 nếu rỗng), rồi in ra C, L và C + L."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách lần lượt là số ghép từ chữ số chẵn, số ghép từ chữ số lẻ và tổng của chúng.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 10 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "4172",
                "explanation": (
                    "Lấy các chữ số chẵn theo thứ tự trái sang phải được 4 và 2 tạo thành số 42. "
                    "Lấy các chữ số lẻ được 1 và 7 tạo thành số 17, có tổng 42 + 17 = 59 nên in 42 17 59."
                ),
            },
            {
                "input": "1035",
                "explanation": (
                    "Chữ số chẵn duy nhất là 0 nên số chẵn bằng 0, còn các chữ số lẻ ghép lại thành 135. "
                    "Tổng của hai số là 0 + 135 = 135, do đó chương trình xuất 0 135 135."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng xâu chữ số và khởi tạo hai số nguyên so_chan = 0, so_le = 0.",
            "Duyệt từng ký tự chữ số trong xâu từ trái sang phải, đổi sang giá trị nguyên d.",
            "Nếu d chẵn thì cập nhật so_chan = so_chan * 10 + d, ngược lại cập nhật so_le = so_le * 10 + d; cuối cùng in so_chan, so_le và so_chan + so_le.",
        ],
        "solution": (
            "# Duyệt từng chữ số từ trái sang phải để ghép số chẵn và số lẻ\n"
            "s = input().strip()\n"
            "so_chan = 0\n"
            "so_le = 0\n"
            "for ch in s:\n"
            "    d = int(ch)\n"
            "    if d % 2 == 0:\n"
            "        so_chan = so_chan * 10 + d\n"
            "    else:\n"
            "        so_le = so_le * 10 + d\n"
            "print(so_chan, so_le, so_chan + so_le)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4172", 1),
            ("1035", 1),
            ("246", 1),
            ("97", 1),
            ("80204", 2),
            ("901050", 2),
            ("1000000", 2),
            ("987654", 2),
            ("135791", 2),
            ("246802", 2),
        ],
    },

    # 10. CS091
    {
        "id": "CS091",
        "title": "Đổi chỗ đúng một cặp chữ số để đạt số lớn nhất",
        "filename": "DOICHO1LONNHAT.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên bảng điện tử khu trò chơi trí tuệ phường Thanh Khê đang hiện một số nguyên dương N "
            "có ít nhất hai chữ số. Luật chơi bắt buộc thí sinh phải chọn đúng hai vị trí khác nhau "
            "(đánh số từ 1 ở bên trái) để hoán đổi hai chữ số tại đó đúng một lần duy nhất. Phương "
            "Thảo muốn số nhận được sau lượt đổi phải lớn nhất có thể; nếu có nhiều cặp vị trí cùng "
            "tạo số lớn nhất ấy, bạn ưu tiên cặp có vị trí đầu nhỏ nhất rồi đến vị trí sau lớn nhất. "
            "Hãy tìm số lớn nhất và cặp vị trí mà Phương Thảo cần bấm."
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 10). Bắt buộc hoán đổi đúng 1 cặp chữ số tại hai vị trí "
            "1 <= i < j <= số chữ số của N để thu được số lớn nhất có thể; in số mới cùng hai vị trí i, j."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách là số lớn nhất sau khi đổi chỗ và hai vị trí i, j (1-based).",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 10 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2736",
                "explanation": (
                    "Hoán đổi chữ số 2 ở vị trí 1 với chữ số 7 ở vị trí 2 biến 2736 thành 7236. "
                    "Mọi cách đổi hai vị trí khác đều cho số nhỏ hơn 7236 nên kết quả là 7236 1 2."
                ),
            },
            {
                "input": "9871",
                "explanation": (
                    "Các chữ số của 9871 đã giảm dần hoàn toàn và không có hai chữ số nào giống nhau. "
                    "Vì bắt buộc phải đổi đúng một lần, ta đổi hai chữ số cuối ở vị trí 3 và 4 để giảm ít nhất, được 9817 3 4."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng danh sách các chữ số có độ dài k (k <= 7).",
            "Thử tất cả các cặp chỉ số 0 <= i < j < k: hoán đổi hai chữ số ở i và j, tạo thành giá trị nguyên mới rồi đổi lại vị trí cũ.",
            "Cập nhật kết quả tối ưu nhất (giá trị lớn nhất; nếu bằng nhau ưu tiên i nhỏ hơn, rồi đến j lớn hơn) và in ra số mới cùng i + 1, j + 1.",
        ],
        "solution": (
            "# Duyệt toàn bộ các cặp vị trí (i, j) có thể đổi để tìm số lớn nhất\n"
            "s = list(input().strip())\n"
            "k = len(s)\n"
            "best_val = -1\n"
            "best_i = 0\n"
            "best_j = 1\n"
            "for i in range(k):\n"
            "    for j in range(i + 1, k):\n"
            "        s[i], s[j] = s[j], s[i]\n"
            "        val = int(''.join(s))\n"
            "        if val > best_val or (val == best_val and (i < best_i or (i == best_i and j > best_j))):\n"
            "            best_val = val\n"
            "            best_i = i\n"
            "            best_j = j\n"
            "        s[i], s[j] = s[j], s[i]\n"
            "print(best_val, best_i + 1, best_j + 1)"
        ),
        "starterCode": (
            "s = list(input().strip())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2736", 1),
            ("9871", 1),
            ("991", 1),
            ("10", 1),
            ("9973", 2),
            ("19939", 2),
            ("987654", 2),
            ("1000000", 2),
            ("543219", 2),
            ("887655", 2),
        ],
    },

    # 11. CS092
    {
        "id": "CS092",
        "title": "Đếm số bậc thang liền kề trong đoạn",
        "filename": "SOBACTHANGDOAN.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Dọc lối đi lên đỉnh Ngũ Hành Sơn, các bậc đá được đánh số thứ tự liên tiếp từ A đến B. "
            "Khi nghỉ chân, Hoàng Nam chú ý đến những số bậc đá có ít nhất hai chữ số mà hai chữ số "
            "đứng kề nhau bất kỳ luôn hơn kém nhau đúng 1 đơn vị, ví dụ 12, 21, 121 hay 3454. Bạn gọi "
            "đó là các bậc đá nhịp bước đều. Trong đoạn bậc đá từ A đến B, có tất cả bao nhiêu bậc "
            "đá nhịp bước đều như vậy?"
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B (A >= 10). Đếm số lượng số nguyên x thuộc đoạn [A, B] "
            "sao cho hiệu tuyệt đối giữa mọi cặp chữ số đứng kề nhau của x đều bằng đúng 1."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số lượng số bậc thang liền kề trong đoạn [A, B].",
        "constraints": "10 <= A <= B <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 10 <= A <= B <= 1 000.",
            "Subtest 2 (60%): 10 <= A <= B <= 10^5.",
        ],
        "examples": [
            {
                "input": "10 30",
                "explanation": (
                    "Các số từ 10 đến 30 có hai chữ số hơn kém nhau đúng 1 gồm 10, 12, 21 và 23. "
                    "Có tất cả 4 số thỏa mãn điều kiện nên kết quả in ra là 4."
                ),
            },
            {
                "input": "100 130",
                "explanation": (
                    "Kiểm tra các số ba chữ số từ 100 đến 130, ta tìm được đúng 3 số hợp lệ là 101, 121 và 123. "
                    "Những số khác đều có cặp chữ số kề nhau chênh khác 1, vì vậy đáp án là 3."
                ),
            },
        ],
        "steps": [
            "Đọc hai cận A và B rồi dùng phương pháp sinh theo chiều rộng (BFS) bắt đầu từ các chữ số đầu 1..9.",
            "Từ mỗi số x đang xét, nếu x >= A và x <= B thì tăng biến đếm lên 1; nếu x * 10 <= B thì thử ghép thêm chữ số cuối d - 1 (khi d > 0) và d + 1 (khi d < 9).",
            "Khi hàng đợi sinh hết các số không vượt quá B, in tổng số đếm tìm được.",
        ],
        "solution": (
            "# Sinh trực tiếp các số bậc thang liền kề bằng hàng đợi thay vì duyệt từng số\n"
            "a, b = map(int, input().split())\n"
            "hang = [1, 2, 3, 4, 5, 6, 7, 8, 9]\n"
            "dem = 0\n"
            "idx = 0\n"
            "while idx < len(hang):\n"
            "    x = hang[idx]\n"
            "    idx += 1\n"
            "    if x >= a and x <= b:\n"
            "        dem += 1\n"
            "    if x * 10 <= b:\n"
            "        cuoi = x % 10\n"
            "        if cuoi > 0:\n"
            "            nx = x * 10 + (cuoi - 1)\n"
            "            if nx <= b:\n"
            "                hang.append(nx)\n"
            "        if cuoi < 9:\n"
            "            nx = x * 10 + (cuoi + 1)\n"
            "            if nx <= b:\n"
            "                hang.append(nx)\n"
            "print(dem)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 30", 1),
            ("100 130", 1),
            ("10 99", 1),
            ("500 900", 1),
            ("10 1000", 2),
            ("1000 9999", 2),
            ("10 100000", 2),
            ("54321 98765", 2),
            ("10000 50000", 2),
            ("99900 100000", 2),
        ],
    },

    # 12. CS093
    {
        "id": "CS093",
        "title": "Nén các đoạn chữ số giống nhau liên tiếp",
        "filename": "NENDOANCS.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trong xưởng in nhãn mã vạch ở phường Cẩm Lệ, máy quét đọc ra một số nguyên dương N gồm "
            "nhiều chữ số lặp liên tiếp. Để lưu trữ gọn hơn trên phiếu kiểm kho, nhân viên tách chuỗi "
            "chữ số của N thành các đoạn tối đại gồm các chữ số giống hệt nhau đứng sát nhau theo "
            "thứ tự từ trái sang phải. Dòng đầu của phiếu ghi tổng số đoạn tách được, mỗi dòng tiếp "
            "theo ghi chữ số đại diện và số lần lặp của đoạn đó. Hãy in ra toàn bộ phiếu kiểm kho."
        ),
        "requirement": (
            "Cho số nguyên dương N. Nhóm các chữ số giống nhau đứng liên tiếp thành từng đoạn: dòng "
            "đầu in số đoạn, mỗi dòng sau in chữ số và độ dài của đoạn đó."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "Dòng đầu in số đoạn K. K dòng tiếp theo, mỗi dòng gồm hai số cách nhau dấu cách là chữ số và độ dài đoạn tương ứng.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 10 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2251",
                "explanation": (
                    "Tách 2251 thành các đoạn liên tiếp giống nhau gồm 22 (hai chữ số 2), 5 (một chữ số 5) và 1 (một chữ số 1). "
                    "Do đó dòng đầu in 3 đoạn, ba dòng tiếp theo lần lượt là 2 2, 5 1 và 1 1."
                ),
            },
            {
                "input": "7777",
                "explanation": (
                    "Cả bốn chữ số của 7777 đều giống nhau nên chỉ tạo thành đúng 1 đoạn duy nhất gồm bốn chữ số 7. "
                    "Chương trình in dòng đầu là 1 và dòng thứ hai là 7 4."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng xâu chữ số s và tạo danh sách kết quả để lưu từng cặp (chữ số, độ dài).",
            "Duyệt xâu từ trái sang phải: nếu ký tự hiện tại trùng ký tự của đoạn đang mở thì tăng độ dài đoạn thêm 1, ngược lại đóng đoạn cũ và mở đoạn mới.",
            "In độ dài danh sách các đoạn ở dòng đầu, rồi lần lượt in từng cặp chữ số và độ dài trên từng dòng riêng.",
        ],
        "solution": (
            "# Tách chuỗi chữ số thành các đoạn liên tiếp giống nhau (Run-Length Encoding)\n"
            "s = input().strip()\n"
            "doan = []\n"
            "cur = s[0]\n"
            "cnt = 1\n"
            "for i in range(1, len(s)):\n"
            "    if s[i] == cur:\n"
            "        cnt += 1\n"
            "    else:\n"
            "        doan.append((cur, cnt))\n"
            "        cur = s[i]\n"
            "        cnt = 1\n"
            "doan.append((cur, cnt))\n"
            "print(len(doan))\n"
            "for ch, sl in doan:\n"
            "    print(ch, sl)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2251", 1),
            ("7777", 1),
            ("10", 1),
            ("909", 1),
            ("112233", 2),
            ("1000000", 2),
            ("555555", 2),
            ("123456", 2),
            ("998887", 2),
            ("400404", 2),
        ],
    },

    # 13. CS094
    {
        "id": "CS094",
        "title": "Tìm số đối xứng dương nhỏ thứ K",
        "filename": "DOIXUNGTHUK.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Thư viện điện tử của phường Hòa Xuân cấp mã số đặc biệt cho độc giả nhí bằng dãy "
            "các số nguyên dương đối xứng xếp tăng dần: 1, 2, 3, ..., 9, 11, 22, ..., 99, 101, 111, "
            "121, ... Một số được gọi là đối xứng nếu viết ngược thứ tự các chữ số của nó vẫn cho "
            "ra đúng số ban đầu. Khi lượng độc giả đăng ký lên tới hàng nghìn tỷ lượt mô phỏng, hệ "
            "thống cần tìm nhanh mã số đối xứng đứng ở vị trí thứ K. Mã số thứ K là số nào?"
        ),
        "requirement": (
            "Cho số nguyên dương K. Tìm số nguyên dương đối xứng nhỏ thứ K (bắt đầu tính từ số 1 "
            "là số đối xứng thứ 1)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương K.",
        "outputDesc": "In ra số nguyên dương đối xứng nhỏ thứ K.",
        "constraints": "1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 10 000.",
            "Subtest 2 (60%): 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Chín số đối xứng đầu tiên có 1 chữ số là 1, 2, 3, 4, 5, 6, 7, 8, 9. "
                    "Ba số tiếp theo có 2 chữ số là 11 (thứ 10), 22 (thứ 11) và 33 (thứ 12), nên đáp án là 33."
                ),
            },
            {
                "input": "25",
                "explanation": (
                    "Có 9 số đối xứng 1 chữ số và 9 số đối xứng 2 chữ số, tổng cộng 18 số đầu tiên. "
                    "Số thứ 25 là số thứ 7 trong nhóm 3 chữ số (bắt đầu từ 101, 111, 121, 131, 141, 151, 161), kết quả là 161."
                ),
            },
        ],
        "steps": [
            "Nhận xét nhóm số đối xứng có độ dài d chữ số gồm đúng 9 * 10^((d - 1) // 2) số, tương ứng với phần nửa đầu có (d + 1) // 2 chữ số.",
            "Tăng dần độ dài d = 1, 2, 3, ..., trừ số lượng của mỗi nhóm khỏi K cho đến khi K nằm gọn trong nhóm độ dài d.",
            "Tính nửa đầu = 10^((d - 1) // 2) + K - 1, chuyển sang chuỗi rồi ghép với phần đảo ngược (bỏ ký tự cuối nếu d lẻ) để in kết quả.",
        ],
        "solution": (
            "# Xác định độ dài d của số đối xứng thứ K rồi dựng trực tiếp từ nửa đầu\n"
            "k = int(input())\n"
            "d = 1\n"
            "while True:\n"
            "    so_luong = 9 * (10 ** ((d - 1) // 2))\n"
            "    if k <= so_luong:\n"
            "        break\n"
            "    k -= so_luong\n"
            "    d += 1\n"
            "nua_dau = 10 ** ((d - 1) // 2) + k - 1\n"
            "s = str(nua_dau)\n"
            "if d % 2 == 1:\n"
            "    kq = s + s[:-1][::-1]\n"
            "else:\n"
            "    kq = s + s[::-1]\n"
            "print(kq)"
        ),
        "starterCode": (
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12", 1),
            ("25", 1),
            ("1", 1),
            ("1000", 1),
            ("19", 2),
            ("109", 2),
            ("1000000", 2),
            ("999999999", 2),
            ("123456789012", 2),
            ("1000000000000", 2),
        ],
    },

    # 14. CS095
    {
        "id": "CS095",
        "title": "Tổng tất cả chữ số và số lần xuất hiện chữ số 9",
        "filename": "TONGCS_DEM9.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Nhà in số thứ tự vé gửi xe tại bãi biển Mỹ Khê vừa xuất một lô vé đánh số liên tiếp "
            "từ L đến R. Quản lý xưởng cần ước lượng lượng mực in tổng thể bằng cách tính tổng tất "
            "cả các chữ số xuất hiện trên toàn bộ lô vé từ L đến R, đồng thời đếm riêng xem chữ số "
            "9 xuất hiện bao nhiêu lần vì khuôn chữ số 9 rất dễ mòn. Với hai cận L và R có thể lên "
            "tới hàng nghìn tỷ, hãy tính hai chỉ số này giúp xưởng in."
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R. Tính tổng tất cả các chữ số của mọi số nguyên trong "
            "đoạn [L, R] và tổng số lần chữ số 9 xuất hiện trong đoạn đó."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng tất cả chữ số và số lần chữ số 9 xuất hiện trong [L, R].",
        "constraints": "1 <= L <= R <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^4.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12.",
        ],
        "examples": [
            {
                "input": "8 12",
                "explanation": (
                    "Các số trong đoạn gồm 8, 9, 10, 11, 12 có tổng các chữ số lần lượt là 8, 9, 1, 2, 3, cộng lại bằng 23. "
                    "Chữ số 9 xuất hiện duy nhất một lần ở số 9 nên chương trình in 23 1."
                ),
            },
            {
                "input": "19 29",
                "explanation": (
                    "Tổng chữ số các số từ 19 đến 29 là 10 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10 + 11 = 75. "
                    "Chữ số 9 xuất hiện ở số 19 và số 29, tất cả 2 lần nên kết quả là 75 2."
                ),
            },
        ],
        "steps": [
            "Áp dụng phép trừ tiền tố: kết quả trên [L, R] bằng kết quả trên [1, R] trừ đi kết quả trên [1, L - 1].",
            "Để tính trên [1, X], xét từng hàng thập phân p = 1, 10, 100, ... <= X với phần cao hi = X // (p * 10), chữ số hiện tại cur = (X // p) % 10 và phần thấp lo = X % p.",
            "Ở mỗi hàng p: tổng chữ số đóng góp hi * 45 * p + (cur * (cur - 1) // 2) * p + cur * (lo + 1); số lần xuất hiện chữ số 9 đóng góp hi * p + (lo + 1 nếu cur == 9, ngược lại 0).",
        ],
        "solution": (
            "# Đếm theo từng hàng thập phân p = 1, 10, 100... trên [1, R] trừ [1, L - 1]\n"
            "l, r = map(int, input().split())\n"
            "kq_tong = []\n"
            "kq_9 = []\n"
            "for x in (r, l - 1):\n"
            "    tong = 0\n"
            "    dem9 = 0\n"
            "    p = 1\n"
            "    while p <= x:\n"
            "        hi = x // (p * 10)\n"
            "        cur = (x // p) % 10\n"
            "        lo = x % p\n"
            "        tong += hi * 45 * p + (cur * (cur - 1) // 2) * p + cur * (lo + 1)\n"
            "        dem9 += hi * p\n"
            "        if cur == 9:\n"
            "            dem9 += lo + 1\n"
            "        p *= 10\n"
            "    kq_tong.append(tong)\n"
            "    kq_9.append(dem9)\n"
            "print(kq_tong[0] - kq_tong[1], kq_9[0] - kq_9[1])"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 12", 1),
            ("19 29", 1),
            ("1 100", 1),
            ("90 99", 1),
            ("1 1000000", 2),
            ("999999 1000000", 2),
            ("1 1000000000000", 2),
            ("123456789 9876543210", 2),
            ("999999999900 999999999999", 2),
            ("500000000000 1000000000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM XAU-KY-TU (7 bài: XK089 - XK095)
    # ------------------------------------------------------------------

    # 15. XK089
    {
        "id": "XK089",
        "title": "Đảo ngược từng từ trong câu mật thư",
        "filename": "DAOTUNGKHOITU.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong trò chơi lớn tại trại hè xã Bà Nà, anh phụ trách gửi cho đội Sao Mai một mảnh "
            "giấy ghi mật thư gồm nhiều từ tiếng Việt không dấu viết bằng chữ cái thường, cách nhau "
            "bởi đúng một dấu cách. Quy tắc mã hóa rất thú vị: thứ tự các từ trong câu vẫn giữ "
            "nguyên, nhưng các chữ cái bên trong mỗi từ đều bị viết ngược từ cuối về đầu. Để đọc "
            "được lời nhắn của anh phụ trách, đội Sao Mai cần đảo ngược lại từng từ. Câu thông điệp "
            "gốc là gì?"
        ),
        "requirement": (
            "Cho một dòng văn bản gồm các từ chữ cái thường cách nhau bởi một dấu cách. Đảo ngược "
            "thứ tự ký tự trong từng từ và giữ nguyên thứ tự các từ."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa câu mật thư S (chỉ gồm chữ cái thường và dấu cách đơn giữa các từ).",
        "outputDesc": "In ra câu đã đảo ngược từng từ, các từ cách nhau bởi một dấu cách.",
        "constraints": "1 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "ad gnan ped",
                "explanation": (
                    "Câu gồm ba từ lần lượt là ad, gnan và ped. "
                    "Đảo ngược từng từ ta thu được da, nang và dep, ghép lại bằng dấu cách thành da nang dep."
                ),
            },
            {
                "input": "cah nihc ohc",
                "explanation": (
                    "Đảo ngược ba từ cah, nihc và ohc lần lượt cho ra hac, chin và cho. "
                    "Giữ nguyên vị trí các từ, chuỗi kết quả là hac chin cho."
                ),
            },
        ],
        "steps": [
            "Đọc dòng xâu S và tách thành danh sách các từ bằng phương thức split().",
            "Khởi tạo danh sách rỗng rồi duyệt từng từ w, đảo ngược w bằng cú pháp w[::-1] và thêm vào danh sách mới.",
            "Nối các từ đã đảo bằng một dấu cách duy nhất và in kết quả ra màn hình.",
        ],
        "solution": (
            "# Tách các từ, đảo ngược ký tự bên trong mỗi từ rồi ghép lại\n"
            "tu = input().split()\n"
            "kq = []\n"
            "for w in tu:\n"
            "    kq.append(w[::-1])\n"
            "print(' '.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("ad gnan ped", 1),
            ("cah nihc ohc", 1),
            ("a", 1),
            ("hnuyh cogn euh", 1),
            ("nohtyp ueit coh gnab a", 2),
            (" ".join(["abcdef"] * 400), 2),
            (" ".join(["da", "nang", "xanh", "sach", "dep"] * 300), 2),
            ("z" * 5000 + " " + "abcde" * 800, 2),
            (" ".join(["laptrinh", "tinhoctre", "huynhngochue"] * 250), 2),
            (" ".join(["x", "yz", "wvu", "tsrq"] * 450), 2),
        ],
    },

    # 16. XK090
    {
        "id": "XK090",
        "title": "Khôi phục văn bản có phím xóa lùi",
        "filename": "CHUANHOAMATHU.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Khi tập gõ bàn phím mười ngón ở phòng Tin học Trường Tiểu học Huỳnh Ngọc Huệ, phần "
            "mềm ghi lại toàn bộ lịch sử phím bấm của Gia Bảo thành một xâu ký tự S. Mỗi chữ cái "
            "thường biểu thị một ký tự gõ vào, còn dấu thăng '#' biểu thị thao tác nhấn phím xóa "
            "lùi Backspace để xóa đi một ký tự ngay trước đó (nếu màn hình đang trống thì nhấn '#' "
            "không có tác dụng). Cuối buổi tập, chuỗi chữ cái thật sự còn lại trên màn hình là gì "
            "(nếu trống hoàn toàn thì in RONG)?"
        ),
        "requirement": (
            "Cho xâu S chỉ gồm chữ cái thường và ký tự '#'. Mỗi dấu '#' xóa ký tự gần nhất còn lại "
            "bên trái nó (nếu có). In ra xâu kết quả cuối cùng, hoặc RONG nếu xâu kết quả rỗng."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S.",
        "outputDesc": "In ra xâu ký tự sau khi thực hiện hết các phím xóa lùi, hoặc RONG nếu không còn ký tự nào.",
        "constraints": "1 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "ab#c##d#ef",
                "explanation": (
                    "Gõ a, b rồi gặp '#' xóa b còn a; gõ c rồi gặp hai dấu '#' liên tiếp xóa c và a thành rỗng. "
                    "Tiếp theo gõ d rồi xóa d, sau đó gõ e và f nên trên màn hình còn lại ef."
                ),
            },
            {
                "input": "###xy##",
                "explanation": (
                    "Ba dấu '#' ở đầu bấm lúc màn hình trống nên không đổi gì. "
                    "Sau đó gõ x, y rồi bị hai dấu '#' ở cuối xóa sạch cả hai ký tự, kết quả là RONG."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và tạo một danh sách rỗng ngan_xep đóng vai trò ngăn xếp lưu các ký tự hiện có trên màn hình.",
            "Duyệt từng ký tự ch trong S: nếu ch == '#' thì xóa phần tử cuối của ngan_xep khi danh sách không rỗng; ngược lại thêm ch vào cuối ngan_xep.",
            "Nếu ngan_xep rỗng thì in RONG, ngược lại ghép các ký tự trong ngan_xep và in ra.",
        ],
        "solution": (
            "# Mô phỏng phím xóa lùi '#' bằng danh sách dùng như ngăn xếp\n"
            "s = input().strip()\n"
            "ngan_xep = []\n"
            "for ch in s:\n"
            "    if ch == '#':\n"
            "        if len(ngan_xep) > 0:\n"
            "            ngan_xep.pop()\n"
            "    else:\n"
            "        ngan_xep.append(ch)\n"
            "if len(ngan_xep) == 0:\n"
            "    print('RONG')\n"
            "else:\n"
            "    print(''.join(ngan_xep))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("ab#c##d#ef", 1),
            ("###xy##", 1),
            ("python", 1),
            ("a#b#c#d#", 1),
            ("danang###ng#dep", 2),
            ("a" * 3000 + "#" * 2995 + "ok", 2),
            ("ab#" * 2500, 2),
            ("#" * 4000 + "tinhoc" + "#" * 2 + "tre", 2),
            ("xyz##" * 1800, 2),
            ("a" * 4500 + "#" * 4500, 2),
        ],
    },

    # 17. XK091
    {
        "id": "XK091",
        "title": "Đoạn liên tiếp dài nhất không lặp ký tự kề",
        "filename": "DOANCONKHACNHAU.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Để trang trí dãy đèn cờ màu chạy dọc cổng lễ hội phường Hải Châu, cô tổng phụ trách "
            "mô tả chuỗi màu cờ bằng xâu S gồm các chữ cái thường (mỗi chữ cái là một màu). Một "
            "đoạn cờ liên tiếp được khen là hài hòa nếu không có hai lá cờ đứng sát nhau nào mang "
            "cùng một màu. Cô muốn tìm đoạn cờ hài hòa dài nhất để treo ở chính giữa cổng; nếu có "
            "nhiều đoạn dài bằng nhau thì chọn đoạn xuất hiện sớm nhất từ bên trái. Đoạn đó dài "
            "bao nhiêu lá cờ và bắt đầu ở vị trí thứ mấy?"
        ),
        "requirement": (
            "Cho xâu S gồm các chữ cái thường. Tìm đoạn con liên tiếp dài nhất không chứa hai ký "
            "tự kề nhau giống nhau; in độ dài và vị trí bắt đầu (đánh số từ 1) sớm nhất."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S chỉ gồm chữ cái thường.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là độ dài lớn nhất và vị trí bắt đầu đầu tiên (1-based).",
        "constraints": "2 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 100.",
            "Subtest 2 (60%): 2 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "aabcbccde",
                "explanation": (
                    "Tách tại những chỗ hai ký tự giống nhau đứng kề (aa và cc) thu được các đoạn a, abcbc và cde. "
                    "Đoạn abcbc dài nhất với 5 ký tự và bắt đầu ở vị trí 2 nên kết quả là 5 2."
                ),
            },
            {
                "input": "zzzz",
                "explanation": (
                    "Mọi cặp ký tự liên tiếp trong zzzz đều trùng nhau nên mỗi đoạn hợp lệ chỉ gồm đúng 1 ký tự. "
                    "Đoạn dài nhất đầu tiên có độ dài 1 tại vị trí 1, vì vậy in ra 1 1."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S, đặt độ dài hiện tại cur_len = 1, vị trí bắt đầu hiện tại cur_start = 0, và ghi nhận best_len = 1, best_start = 0.",
            "Duyệt chỉ số i từ 1 đến len(S) - 1: nếu S[i] != S[i - 1] thì tăng cur_len thêm 1, ngược lại đặt lại cur_len = 1 và cur_start = i.",
            "Mỗi khi cur_len lớn hơn hẳn best_len thì cập nhật best_len và best_start; cuối cùng in best_len và best_start + 1.",
        ],
        "solution": (
            "# Quét một lượt theo dõi đoạn liên tiếp dài nhất không có 2 ký tự kề trùng nhau\n"
            "s = input().strip()\n"
            "cur_len = 1\n"
            "cur_start = 0\n"
            "best_len = 1\n"
            "best_start = 0\n"
            "for i in range(1, len(s)):\n"
            "    if s[i] != s[i - 1]:\n"
            "        cur_len += 1\n"
            "        if cur_len > best_len:\n"
            "            best_len = cur_len\n"
            "            best_start = cur_start\n"
            "    else:\n"
            "        cur_len = 1\n"
            "        cur_start = i\n"
            "print(best_len, best_start + 1)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("aabcbccde", 1),
            ("zzzz", 1),
            ("ab", 1),
            ("abccba", 1),
            ("aa" + "abcde" * 200 + "ee" + "xy" * 400, 2),
            ("ab" * 4000, 2),
            ("m" * 5000, 2),
            ("aabbcc" * 1000 + "abcdefg", 2),
            ("xyz" * 1000 + "zz" + "abcd" * 1000, 2),
            ("p" * 2000 + "qrstuvwx" + "x" * 2000, 2),
        ],
    },

    # 18. XK092
    {
        "id": "XK092",
        "title": "Kiểm tra biến đổi xâu bằng đúng một phép đổi chỗ",
        "filename": "HOANVI1CAP.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành gõ tiếng Anh tại phường Sơn Trà, Thảo Nhi gõ xong từ A nhưng lại "
            "cần biến nó thành từ mục tiêu B có cùng độ dài. Cô giáo đặt thử thách: chỉ được chọn "
            "đúng hai vị trí khác nhau trong xâu A rồi đổi chỗ hai ký tự ở hai vị trí đó một lần "
            "duy nhất (bắt buộc phải thực hiện đúng 1 lần đổi). Liệu Thảo Nhi có thể biến A thành "
            "đúng B sau đúng một lần đổi chỗ hay không?"
        ),
        "requirement": (
            "Cho hai xâu chữ cái thường A và B có cùng độ dài. Kiểm tra xem có tồn tại hai chỉ số "
            "khác nhau i < j sao cho khi hoán đổi A[i] và A[j] thì xâu A trở thành đúng xâu B."
        ),
        "inputDesc": "Gồm hai dòng: dòng đầu chứa xâu A, dòng thứ hai chứa xâu B (cùng độ dài).",
        "outputDesc": "In ra YES nếu có thể biến A thành B bằng đúng một phép đổi chỗ hai vị trí khác nhau, ngược lại in ra NO.",
        "constraints": "2 <= |A| = |B| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |A| = |B| <= 1 000.",
            "Subtest 2 (60%): 2 <= |A| = |B| <= 10^5.",
        ],
        "examples": [
            {
                "input": "danang\ndangna",
                "explanation": (
                    "Hai xâu chỉ khác nhau tại vị trí 4 và vị trí 6: ở xâu đầu là chữ a và chữ g, còn ở xâu sau là chữ g và chữ a. "
                    "Hoán đổi hai vị trí này biến danang thành đúng dangna nên kết quả là YES."
                ),
            },
            {
                "input": "ab\nab",
                "explanation": (
                    "Hai xâu giống hệt nhau nhưng mọi chữ cái trong ab đều đôi một phân biệt. "
                    "Bắt buộc đổi chỗ hai vị trí duy nhất sẽ biến ab thành ba khác ab, nên đáp án là NO."
                ),
            },
        ],
        "steps": [
            "Đọc hai xâu A và B rồi liệt kê danh sách các vị trí i mà A[i] != B[i].",
            "Nếu có đúng 2 vị trí khác nhau p, q thì hợp lệ khi và chỉ khi A[p] == B[q] và A[q] == B[p].",
            "Nếu có 0 vị trí khác nhau (A == B) thì hợp lệ khi và chỉ khi A có ít nhất một ký tự xuất hiện từ 2 lần trở lên (tức len(set(A)) < len(A)); mọi trường hợp khác đều là NO.",
        ],
        "solution": (
            "# Xét số vị trí khác nhau giữa A và B: đúng 2 vị trí chéo khớp hoặc 0 vị trí kèm ký tự lặp\n"
            "a = input().strip()\n"
            "b = input().strip()\n"
            "khac = []\n"
            "for i in range(len(a)):\n"
            "    if a[i] != b[i]:\n"
            "        khac.append(i)\n"
            "if len(khac) == 2:\n"
            "    p = khac[0]\n"
            "    q = khac[1]\n"
            "    if a[p] == b[q] and a[q] == b[p]:\n"
            "        print('YES')\n"
            "    else:\n"
            "        print('NO')\n"
            "elif len(khac) == 0:\n"
            "    if len(set(a)) < len(a):\n"
            "        print('YES')\n"
            "    else:\n"
            "        print('NO')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("danang\ndangna", 1),
            ("ab\nab", 1),
            ("aa\naa", 1),
            ("abcd\nabdc", 1),
            ("abcdef\nabcdef", 2),
            ("a" * 30000 + "b" + "c" * 30000 + "\n" + "a" * 30000 + "c" + "b" + "c" * 29999, 2),
            ("ab" * 40000 + "\n" + "ab" * 40000, 2),
            ("x" + "a" * 50000 + "y\ny" + "a" * 50000 + "x", 2),
            ("abcde" * 10000 + "\n" + "abced" + "abcde" * 9999, 2),
            ("pqrst" * 10000 + "\n" + "qprts" + "pqrst" * 9999, 2),
        ],
    },

    # 19. XK093
    {
        "id": "XK093",
        "title": "Giải mã mật thư đảo khối xen kẽ",
        "filename": "GIAIMAHOANVI2.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Đội nghi thức Trường Tiểu học Huỳnh Ngọc Huệ mã hóa khẩu hiệu cổ vũ thành xâu S theo "
            "quy tắc chia khối độ dài K ký tự liên tiếp từ trái sang phải (khối cuối có thể ngắn hơn "
            "K). Các khối mang số thứ tự lẻ (khối 1, 3, 5, ...) được giữ nguyên, còn các khối mang "
            "số thứ tự chẵn (khối 2, 4, 6, ...) bị viết ngược từ phải sang trái. Nhận được xâu S đã "
            "mã hóa cùng độ dài khối K, hãy giúp đội trưởng khôi phục lại khẩu hiệu ban đầu."
        ),
        "requirement": (
            "Cho số nguyên dương K và xâu S. Chia S thành các khối liên tiếp độ dài K (khối cuối có "
            "thể ngắn hơn K); giữ nguyên các khối thứ 1, 3, 5, ... và đảo ngược các khối thứ 2, 4, 6, ...."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương K. Dòng thứ hai chứa xâu S chỉ gồm chữ cái thường.",
        "outputDesc": "In ra xâu gốc sau khi giải mã.",
        "constraints": "2 <= K <= 50; 2 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= K <= 10; 2 <= |S| <= 100.",
            "Subtest 2 (60%): 2 <= K <= 50; 2 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "3\nabcfedghilk",
                "explanation": (
                    "Chia xâu thành các khối dài 3 gồm abc (khối 1), fed (khối 2), ghi (khối 3) và lk (khối 4). "
                    "Đảo ngược khối chẵn số 2 (fed thành def) và khối số 4 (lk thành kl), ghép lại thành abcdefghikl."
                ),
            },
            {
                "input": "4\ntinhertcohc",
                "explanation": (
                    "Với K = 4, ba khối lần lượt là tinh (khối 1), ertc (khối 2) và ohc (khối 3). "
                    "Chỉ đảo khối thứ 2 thành ctre, giữ nguyên khối 1 và 3 nên kết quả là tinhctreohc."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên K và xâu S, đặt chỉ số khối so_khoi = 1 và khởi tạo danh sách các mảnh kết quả.",
            "Duyệt chỉ số bắt đầu i = 0, K, 2*K, ... nhỏ hơn len(S) để cắt mảnh s[i : i + K].",
            "Nếu so_khoi là số chẵn thì đảo ngược mảnh cắt trước khi thêm vào danh sách, rồi tăng so_khoi thêm 1; cuối cùng ghép toàn bộ danh sách thành xâu kết quả.",
        ],
        "solution": (
            "# Cắt xâu thành các khối độ dài K và đảo ngược những khối có thứ tự chẵn\n"
            "k = int(input())\n"
            "s = input().strip()\n"
            "kq = []\n"
            "so_khoi = 1\n"
            "for i in range(0, len(s), k):\n"
            "    manh = s[i:i + k]\n"
            "    if so_khoi % 2 == 0:\n"
            "        manh = manh[::-1]\n"
            "    kq.append(manh)\n"
            "    so_khoi += 1\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "k = int(input())\n"
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\nabcfedghilk", 1),
            ("4\ntinhertcohc", 1),
            ("2\nabdc", 1),
            ("5\nhellonow", 1),
            ("7\n" + "abcdefg" * 200 + "xyz", 2),
            ("12\n" + "huynhngochue" * 500, 2),
            ("50\n" + "danangxanh" * 999 + "ab", 2),
            ("3\n" + "abc" * 3000 + "de", 2),
            ("19\n" + "qwertyuiopasdfghjkl" * 400 + "mno", 2),
            ("25\n" + "z" * 25 + "abcde" * 1000, 2),
        ],
    },

    # 20. XK094
    {
        "id": "XK094",
        "title": "Xếp hạng tần suất chữ cái trong văn bản",
        "filename": "THONGKECHUCAI.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Nhóm biên tập báo tường điện tử phường Hòa Khánh muốn phân tích bài viết dài S gồm "
            "toàn chữ cái tiếng Anh thường để thiết kế bảng chữ nghệ thuật. Các bạn cần thống kê "
            "số lần xuất hiện của mọi chữ cái có mặt trong xâu S rồi sắp xếp bảng xếp hạng theo "
            "thứ tự số lần xuất hiện giảm dần; nếu hai chữ cái có số lần xuất hiện bằng nhau thì "
            "xếp theo thứ tự bảng chữ cái a đến z. Hãy lập bảng xếp hạng chữ cái cho nhóm biên tập."
        ),
        "requirement": (
            "Cho xâu S chỉ gồm chữ cái thường 'a'..'z'. Đếm tần suất của từng chữ cái có xuất hiện "
            "và in theo thứ tự tần suất giảm dần (bằng nhau thì chữ cái nhỏ hơn đứng trước)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S chỉ gồm chữ cái thường.",
        "outputDesc": "Mỗi dòng gồm một chữ cái có xuất hiện và số lần xuất hiện của nó, cách nhau một dấu cách.",
        "constraints": "1 <= |S| <= 200 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 1 000.",
            "Subtest 2 (60%): 1 <= |S| <= 200 000.",
        ],
        "examples": [
            {
                "input": "danang",
                "explanation": (
                    "Trong từ danang, chữ a và chữ n cùng xuất hiện 2 lần, còn chữ d và chữ g cùng xuất hiện 1 lần. "
                    "Xếp giảm dần theo tần suất rồi tăng dần theo chữ cái ta được bốn dòng: a 2, n 2, d 1 và g 1."
                ),
            },
            {
                "input": "baabcc",
                "explanation": (
                    "Ba chữ cái a, b và c đều xuất hiện đúng 2 lần trong xâu baabcc. "
                    "Do cùng tần suất nên chúng được liệt kê theo thứ tự bảng chữ cái: a 2, b 2 và c 2."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và dùng mảng dem gồm 26 phần tử (ứng với 'a'..'z') để đếm tần suất từng chữ cái trong O(|S|).",
            "Tạo danh sách các bộ (-dem[i], i) cho mọi chữ cái có dem[i] > 0 để khi sắp xếp tăng dần sẽ tự động giảm dần theo tần suất và tăng dần theo thứ tự chữ cái.",
            "Sắp xếp danh sách rồi lần lượt in ký tự chr(ord('a') + i) cùng tần suất -neg_cnt trên từng dòng.",
        ],
        "solution": (
            "# Đếm tần suất 26 chữ cái thường và sắp xếp theo (-tần_suất, mã_ký_tự)\n"
            "s = input().strip()\n"
            "dem = [0] * 26\n"
            "base = ord('a')\n"
            "for ch in s:\n"
            "    dem[ord(ch) - base] += 1\n"
            "ds = []\n"
            "for i in range(26):\n"
            "    if dem[i] > 0:\n"
            "        ds.append((-dem[i], i))\n"
            "ds.sort()\n"
            "for neg_cnt, i in ds:\n"
            "    print(chr(base + i), -neg_cnt)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("danang", 1),
            ("baabcc", 1),
            ("zzzz", 1),
            ("huynhngochue", 1),
            ("abacabadabacaba" * 500, 2),
            ("abcdefghijklmnopqrstuvwxyz" * 2000, 2),
            ("a" * 50000 + "b" * 50000 + "c" * 30000, 2),
            ("zzzyyxxw" * 15000, 2),
            ("tinhoctre" * 20000, 2),
            ("m" * 120000 + "a" * 80000, 2),
        ],
    },

    # 21. XK095
    {
        "id": "XK095",
        "title": "Kiểm tra số lần xuất hiện ký tự trên băng chữ vô hạn",
        "filename": "XAULAPKIEMTRA.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": True,
        "story": (
            "Màn hình LED chạy chữ quanh quảng trường phường An Hải hiển thị lặp đi lặp lại vô "
            "hạn một xâu mẫu S gồm các chữ cái thường (đánh số vị trí từ 1 trở đi). Kỹ thuật viên "
            "muốn kiểm tra đoạn hiển thị từ vị trí L đến vị trí R (có thể lên tới 10^12) xem ký tự "
            "đặc biệt C có xuất hiện ít nhất K lần hay không để bảo đảm độ sáng đồng đều. Hãy giúp "
            "kỹ thuật viên trả lời nhanh câu hỏi này."
        ),
        "requirement": (
            "Cho xâu mẫu S, một ký tự C và ba số nguyên dương L, R, K. Xét xâu vô hạn tạo bằng cách "
            "lặp lại S liên tiếp; kiểm tra xem ký tự C có xuất hiện ít nhất K lần trong đoạn vị trí [L, R] hay không."
        ),
        "inputDesc": "Dòng đầu chứa xâu S. Dòng thứ hai chứa ký tự C. Dòng thứ ba chứa ba số nguyên dương L, R, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra YES nếu ký tự C xuất hiện ít nhất K lần trong đoạn [L, R], ngược lại in ra NO.",
        "constraints": "1 <= |S| <= 1 000; 1 <= L <= R <= 10^12; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100; 1 <= L <= R <= 10^4; 1 <= K <= 10^4.",
            "Subtest 2 (60%): 1 <= |S| <= 1 000; 1 <= L <= R <= 10^12; 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "abac\na\n3 10 4",
                "explanation": (
                    "Băng chữ vô hạn bắt đầu là a b a c a b a c a b a c ..., nên đoạn vị trí từ 3 đến 10 gồm ac ab ac ab. "
                    "Trong đoạn này chữ a xuất hiện ở các vị trí 3, 5, 7 và 9, đủ 4 lần so với ngưỡng K = 4 nên in YES."
                ),
            },
            {
                "input": "danang\nn\n2 7 3",
                "explanation": (
                    "Đoạn vị trí từ 2 đến 7 của băng lặp vô hạn tạo từ danang chính là xâu anangd. "
                    "Chữ n chỉ xuất hiện 2 lần (ở vị trí 3 và 5), ít hơn K = 3 nên chương trình in NO."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S có độ dài m, ký tự C và ba số L, R, K; xây mảng cộng dồn pref[0..m] đếm số lần xuất hiện của C trong các tiền tố của S.",
            "Số lần xuất hiện của C trong X vị trí đầu tiên bằng (X // m) * pref[m] + pref[X % m].",
            "Tính số lần xuất hiện trên [L, R] bằng hiệu giữa R vị trí đầu và (L - 1) vị trí đầu, rồi so sánh với K để in YES hoặc NO.",
        ],
        "solution": (
            "# Dùng mảng cộng dồn trên 1 chu kỳ S để đếm ký tự C trong đoạn [L, R] với O(|S|)\n"
            "s = input().strip()\n"
            "c = input().strip()\n"
            "l, r, k = map(int, input().split())\n"
            "m = len(s)\n"
            "pref = [0] * (m + 1)\n"
            "for i in range(m):\n"
            "    pref[i + 1] = pref[i] + (1 if s[i] == c else 0)\n"
            "dem_r = (r // m) * pref[m] + pref[r % m]\n"
            "l1 = l - 1\n"
            "dem_l = (l1 // m) * pref[m] + pref[l1 % m]\n"
            "if dem_r - dem_l >= k:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "c = input().strip()\n"
            "l, r, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abac\na\n3 10 4", 1),
            ("danang\nn\n2 7 3", 1),
            ("xyz\na\n1 100 1", 1),
            ("aaa\na\n5 14 10", 1),
            ("huynhngochue\nh\n1 1000000000000 250000000000", 2),
            ("huynhngochue\nh\n1 1000000000000 250000000001", 2),
            ("abcde" * 150 + "\nc\n123456789 987654321000 197506173000", 2),
            ("tinhoctredanang\nt\n500000000000 1000000000000 66666666667", 2),
            ("pqrs\np\n1000000000000 1000000000000 1", 2),
            ("abacadaeaf\na\n7 999999999999 499999999996", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM DANH-SACH (7 bài: DL089 - DL095)
    # ------------------------------------------------------------------

    # 22. DL089
    {
        "id": "DL089",
        "title": "Đếm phần tử lớn hơn và nhỏ hơn trung bình cộng",
        "filename": "SOSANHTRUNGBINH.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sau buổi thi chạy tiếp sức tại sân trường phường Cẩm Lệ, thầy thể dục ghi lại điểm "
            "rèn luyện của N học sinh trong tổ. Thầy muốn đánh giá mức độ đồng đều của cả tổ bằng "
            "cách so sánh từng điểm số với điểm trung bình cộng của cả N bạn (không làm tròn). "
            "Thầy cần biết có bao nhiêu bạn đạt điểm cao hơn hẳn mức trung bình cộng và bao nhiêu "
            "bạn có điểm thấp hơn hẳn mức trung bình cộng đó. Hai số liệu thầy cần là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương. Đếm số phần tử lớn hơn hẳn trung bình cộng của dãy và số "
            "phần tử nhỏ hơn hẳn trung bình cộng của dãy."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số phần tử lớn hơn hẳn và nhỏ hơn hẳn trung bình cộng.",
        "constraints": "1 <= N <= 10^4; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= a_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n4 8 6 10 2",
                "explanation": (
                    "Tổng năm số bằng 30 nên trung bình cộng đúng bằng 6. "
                    "Có 2 số lớn hơn hẳn 6 (là 8 và 10) và 2 số nhỏ hơn hẳn 6 (là 4 và 2), nên kết quả là 2 2."
                ),
            },
            {
                "input": "4\n10 1 1 1",
                "explanation": (
                    "Tổng bốn số là 13 nên trung bình cộng bằng 3.25. "
                    "Chỉ có duy nhất số 10 lớn hơn 3.25 và có ba số 1 nhỏ hơn 3.25, cho ra đáp án 1 3."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng N, danh sách A và tính tổng tất cả phần tử tong = sum(A).",
            "Để so sánh chính xác mà không bị sai số dấu phẩy động, thay vì tính tong / N ta so sánh x * N với tong.",
            "Duyệt từng phần tử x trong A: nếu x * N > tong thì tăng đếm lon, nếu x * N < tong thì tăng đếm nho, rồi in hai kết quả.",
        ],
        "solution": (
            "# So sánh x * N với tổng dãy để tránh sai số số thực khi tính trung bình\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = sum(a)\n"
            "lon = 0\n"
            "nho = 0\n"
            "for x in a:\n"
            "    v = x * n\n"
            "    if v > tong:\n"
            "        lon += 1\n"
            "    elif v < tong:\n"
            "        nho += 1\n"
            "print(lon, nho)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n4 8 6 10 2", 1),
            ("4\n10 1 1 1", 1),
            ("3\n7 7 7", 1),
            ("6\n1 2 3 4 5 100", 1),
            ("500\n" + " ".join(str((i * 17) % 100 + 1) for i in range(500)), 2),
            ("2000\n" + " ".join(str(i + 1) for i in range(2000)), 2),
            ("5000\n" + " ".join(["50000"] * 4999 + ["100000"]), 2),
            ("8000\n" + " ".join(str((i * 37) % 99991 + 1) for i in range(8000)), 2),
            ("10000\n" + " ".join(["100000"] * 10000), 2),
            ("9999\n" + " ".join(str((i % 3) * 1000 + 5) for i in range(9999)), 2),
        ],
    },

    # 23. DL090
    {
        "id": "DL090",
        "title": "Kiểm tra dãy độ cao hình ngọn núi",
        "filename": "DAYLEODOC.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong chuyến dã ngoại tìm hiểu thiên nhiên ở xã Hòa Tiến, đội hướng dẫn đo độ cao tại "
            "N điểm dọc theo một con đường mòn. Con đường được gọi là cung đường một đỉnh núi chuẩn "
            "nếu tồn tại đúng một điểm đỉnh ở giữa (không phải điểm đầu cũng không phải điểm cuối) "
            "sao cho từ đầu đến đỉnh độ cao luôn tăng nghiêm ngặt, rồi từ đỉnh đến cuối độ cao luôn "
            "giảm nghiêm ngặt. Dãy số đo của đoàn có tạo thành cung đường một đỉnh núi chuẩn không?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương. Kiểm tra xem có tồn tại vị trí p (1 < p < N) sao cho dãy "
            "tăng nghiêm ngặt từ vị trí 1 đến p và giảm nghiêm ngặt từ vị trí p đến N hay không."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách.",
        "outputDesc": "In ra YES nếu dãy tạo thành hình một ngọn núi chuẩn, ngược lại in ra NO.",
        "constraints": "3 <= N <= 10^4; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 3 <= N <= 10^4; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "6\n2 5 9 14 10 3",
                "explanation": (
                    "Độ cao tăng đều từ 2 lên 5, 9, 14 rồi giảm đều xuống 10 và 3. "
                    "Đỉnh 14 nằm ở vị trí 4 (khác đầu và cuối) nên đây là cung đường một đỉnh núi chuẩn, in YES."
                ),
            },
            {
                "input": "5\n1 4 4 3 2",
                "explanation": (
                    "Tại vị trí thứ 2 và thứ 3 có hai điểm bằng nhau cùng là 4 nên không tăng nghiêm ngặt cũng không giảm nghiêm ngặt. "
                    "Do đó dãy không thỏa mãn điều kiện ngọn núi chuẩn, kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số N và dãy độ cao A; đặt chỉ số i = 0 và đi lên chừng nào i + 1 < N và A[i] < A[i + 1].",
            "Kiểm tra điểm dừng i: nếu i == 0 (không hề leo lên) hoặc i == N - 1 (chỉ leo lên, không xuống dốc) thì kết luận NO.",
            "Từ đỉnh i tiếp tục đi xuống chừng nào i + 1 < N và A[i] > A[i + 1]; nếu đi tới đúng vị trí cuối N - 1 thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Quét một lượt leo lên đỉnh rồi đi xuống chân dốc để kiểm tra hình ngọn núi\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "i = 0\n"
            "while i + 1 < n and a[i] < a[i + 1]:\n"
            "    i += 1\n"
            "if i == 0 or i == n - 1:\n"
            "    print('NO')\n"
            "else:\n"
            "    while i + 1 < n and a[i] > a[i + 1]:\n"
            "        i += 1\n"
            "    if i == n - 1:\n"
            "        print('YES')\n"
            "    else:\n"
            "        print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n2 5 9 14 10 3", 1),
            ("5\n1 4 4 3 2", 1),
            ("3\n1 5 2", 1),
            ("4\n1 2 3 4", 1),
            ("5\n9 7 5 3 1", 2),
            ("1001\n" + " ".join(str(i + 1) for i in range(501)) + " " + " ".join(str(500 - i) for i in range(500)), 2),
            ("5000\n" + " ".join(str(i * 2 + 1) for i in range(2500)) + " " + " ".join(str(5000 - i * 2) for i in range(2500)), 2),
            ("4000\n" + " ".join(str(i + 1) for i in range(2000)) + " 2000 " + " ".join(str(1999 - i) for i in range(1999)), 2),
            ("10000\n" + " ".join(str(i + 10) for i in range(9999)) + " 5", 2),
            ("6000\n" + " ".join(str(i + 1) for i in range(3000)) + " " + " ".join(str(2999 - i) for i in range(2998)) + " 5 1", 2),
        ],
    },

    # 24. DL091
    {
        "id": "DL091",
        "title": "Chia dãy thành hai phần chênh lệch tổng nhỏ nhất",
        "filename": "CATDOICANKHOI.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên băng chuyền nhà kho nông sản xã Hòa Vang xếp sẵn N thùng trái cây có cân nặng "
            "lần lượt là a_1, a_2, ..., a_N. Bác quản kho cần chọn đúng một vách ngăn đặt ngay sau "
            "thùng thứ k (1 <= k < N) để tách băng chuyền thành hai chuyến xe: chuyến đầu chở k "
            "thùng bên trái và chuyến sau chở N - k thùng bên phải. Để hai xe cân bằng nhất, bác "
            "muốn hiệu tuyệt đối giữa tổng khối lượng hai chuyến nhỏ nhất (nếu hòa chọn k nhỏ nhất). "
            "Vách ngăn cần đặt ở vị trí k nào và độ chênh lệch là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương. Tìm vị trí cắt k (1 <= k <= N - 1) sao cho "
            "|(a_1 + ... + a_k) - (a_{k+1} + ... + a_N)| nhỏ nhất (nếu bằng nhau chọn k nhỏ nhất)."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là vị trí k tối ưu và độ chênh lệch nhỏ nhất.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n3 1 4 2 6",
                "explanation": (
                    "Tổng toàn bộ năm thùng bằng 16; nếu cắt sau thùng thứ 3, bên trái có 3 + 1 + 4 = 8 và bên phải có 2 + 6 = 8. "
                    "Độ chênh lệch đạt 0 là nhỏ nhất có thể nên kết quả là 3 0."
                ),
            },
            {
                "input": "4\n2 5 1 3",
                "explanation": (
                    "Tổng bốn số là 11; cắt tại k = 1 được chênh |2 - 9| = 7, cắt tại k = 2 được |7 - 4| = 3, cắt tại k = 3 được |8 - 3| = 5. "
                    "Mức chênh nhỏ nhất bằng 3 đạt tại vị trí k = 2, vì vậy in ra 2 3."
                ),
            },
        ],
        "steps": [
            "Đọc N, mảng A và tính tổng toàn mảng tong = sum(A).",
            "Duyệt k từ 1 đến N - 1, cộng dồn tong_trai += A[k - 1], suy ra tong_phai = tong - tong_trai và độ chênh chenh = abs(tong_trai - tong_phai).",
            "Cập nhật vị trí tốt nhất mỗi khi chenh nhỏ hơn hẳn best_chenh (đảm bảo giữ k nhỏ nhất khi bằng nhau) rồi in k và best_chenh.",
        ],
        "solution": (
            "# Dùng tổng tiền tố quét một lượt O(N) để tìm vị trí cắt cân bằng nhất\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = sum(a)\n"
            "trai = 0\n"
            "best_k = 1\n"
            "best_chenh = tong + 1\n"
            "for k in range(1, n):\n"
            "    trai += a[k - 1]\n"
            "    chenh = abs(trai - (tong - trai))\n"
            "    if chenh < best_chenh:\n"
            "        best_chenh = chenh\n"
            "        best_k = k\n"
            "print(best_k, best_chenh)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n3 1 4 2 6", 1),
            ("4\n2 5 1 3", 1),
            ("2\n10 10", 1),
            ("6\n1 1 1 1 1 10", 1),
            ("1000\n" + " ".join(str(i + 1) for i in range(1000)), 2),
            ("5000\n" + " ".join(["100000"] * 5000), 2),
            ("20000\n" + " ".join(str((i * 23) % 500 + 1) for i in range(20000)), 2),
            ("50000\n" + " ".join(str((i % 7) + 1) for i in range(50000)), 2),
            ("100000\n" + " ".join(["50000"] * 99999 + ["100000"]), 2),
            ("80000\n" + " ".join(str((i * 97) % 10000 + 1) for i in range(80000)), 2),
        ],
    },

    # 25. DL092
    {
        "id": "DL092",
        "title": "Dãy số sau nhiều lượt xoay vòng sang trái",
        "filename": "XOAYTRAIMANG.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên vòng quay may mắn của hội trại phường Thanh Khê gắn N ô số nguyên dương theo thứ "
            "tự từ trái sang phải. Ban tổ chức thực hiện liên tiếp Q lượt xoay vòng sang trái: ở lượt "
            "thứ j, họ dịch chuyển dãy sang trái đúng k_j vị trí (phần tử đầu tràn ra ngoài sẽ vòng "
            "về cuối dãy). Thay vì phải quay tay từng bước rất lâu, ban tổ chức nhờ em tính nhanh "
            "trạng thái của cả N ô số sau khi hoàn tất đủ Q lượt xoay."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương và Q số nguyên dương k_1, ..., k_Q. Mỗi thao tác dịch vòng "
            "dãy sang trái k_j bước; in ra dãy cuối cùng sau cả Q thao tác."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và Q. Dòng thứ hai chứa N số của dãy ban đầu. Dòng thứ ba chứa Q số bước xoay k_j.",
        "outputDesc": "In ra N số của dãy sau Q lượt xoay trái, cách nhau bởi một dấu cách.",
        "constraints": "2 <= N <= 2 000; 1 <= Q <= 10^4; 1 <= a_i, k_j <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= Q <= 100; 1 <= a_i, k_j <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 2 000; 1 <= Q <= 10^4; 1 <= a_i, k_j <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 2\n10 20 30 40 50\n2 4",
                "explanation": (
                    "Tổng số bước xoay trái qua 2 lượt là 2 + 4 = 6 bước; chia lấy dư cho 5 còn 1 bước. "
                    "Dịch dãy ban đầu sang trái 1 bước đưa số 10 về cuối, thu được 20 30 40 50 10."
                ),
            },
            {
                "input": "4 3\n7 8 9 6\n1 2 1",
                "explanation": (
                    "Tổng số bước xoay bằng 1 + 2 + 1 = 4, đúng bằng độ dài dãy 4 nên số dư là 0. "
                    "Vòng quay trở về nguyên trạng thái ban đầu là 7 8 9 6."
                ),
            },
        ],
        "steps": [
            "Đọc N, Q, dãy ban đầu A và dãy các bước xoay K.",
            "Cộng dồn tất cả các bước xoay rồi lấy phần dư shift = sum(K) % N vì xoay N bước sẽ quay về dãy ban đầu.",
            "Ghép hai lát cắt A[shift:] + A[:shift] và in các phần tử cách nhau bằng một dấu cách.",
        ],
        "solution": (
            "# Gộp toàn bộ Q lượt xoay trái thành một phép dịch duy nhất theo modulo N\n"
            "n, q = map(int, input().split())\n"
            "a = input().split()\n"
            "buoc = list(map(int, input().split()))\n"
            "shift = sum(buoc) % n\n"
            "kq = a[shift:] + a[:shift]\n"
            "print(' '.join(kq))"
        ),
        "starterCode": (
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "buoc = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2\n10 20 30 40 50\n2 4", 1),
            ("4 3\n7 8 9 6\n1 2 1", 1),
            ("3 1\n5 9 1\n100", 1),
            ("6 4\n1 2 3 4 5 6\n3 3 3 2", 1),
            ("50 200\n" + " ".join(str(i + 1) for i in range(50)) + "\n" + " ".join(["1000000"] * 200), 2),
            ("200 1000\n" + " ".join(str((i * 7) % 500 + 1) for i in range(200)) + "\n" + " ".join(str(i + 1) for i in range(1000)), 2),
            ("1000 5000\n" + " ".join(str(i + 10) for i in range(1000)) + "\n" + " ".join(["999999"] * 5000), 2),
            ("2000 10000\n" + " ".join(str(2000 - i) for i in range(2000)) + "\n" + " ".join(str((i * 13) % 1000 + 1) for i in range(10000)), 2),
            ("1500 8000\n" + " ".join(str(i * 3 + 1) for i in range(1500)) + "\n" + " ".join(["1500"] * 8000), 2),
            ("1999 9999\n" + " ".join(str(i + 1) for i in range(1999)) + "\n" + " ".join(["1000000"] * 9999), 2),
        ],
    },

    # 26. DL093
    {
        "id": "DL093",
        "title": "Thống kê mã thẻ bị thất lạc nhỏ nhất và lớn nhất",
        "filename": "MATHIEUNHOLON.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Thư viện Trường Tiểu học Huỳnh Ngọc Huệ phát hành bộ thẻ đọc sách đánh số từ 1 đến M. "
            "Cuối học kỳ, cô thủ thư quét mã của N lượt thẻ trả về (một số thẻ có thể bị quét lặp "
            "lại nhiều lần). Biết rằng luôn có ít nhất một mã thẻ trong đoạn 1 đến M chưa được quét "
            "lần nào. Cô cần biết tổng số mã thẻ còn thiếu, đồng thời ghi ra mã thẻ thiếu nhỏ nhất "
            "và mã thẻ thiếu lớn nhất để thông báo cho các lớp. Hãy lập bảng thống kê hai dòng này."
        ),
        "requirement": (
            "Cho hai số nguyên dương N, M và dãy N số nguyên trong đoạn [1, M] (đảm bảo còn ít nhất "
            "1 số trong [1, M] không xuất hiện). Dòng 1 in số lượng số bị thiếu, dòng 2 in số thiếu "
            "nhỏ nhất và số thiếu lớn nhất."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và M. Dòng thứ hai chứa N số nguyên thuộc đoạn [1, M].",
        "outputDesc": "Dòng đầu in số lượng mã thẻ bị thiếu. Dòng thứ hai in hai số là mã thiếu nhỏ nhất và lớn nhất.",
        "constraints": "1 <= N <= 10^5; 2 <= M <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; 2 <= M <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 2 <= M <= 10^4.",
        ],
        "examples": [
            {
                "input": "6 8\n1 3 3 5 8 1",
                "explanation": (
                    "Trong các mã từ 1 đến 8, các mã đã xuất hiện là 1, 3, 5 và 8. "
                    "Còn thiếu 4 mã là 2, 4, 6 và 7, với mã nhỏ nhất là 2 và lớn nhất là 7, nên dòng đầu in 4 và dòng hai in 2 7."
                ),
            },
            {
                "input": "4 5\n1 2 4 5",
                "explanation": (
                    "Giữa các số từ 1 đến 5, chỉ duy nhất số 3 không xuất hiện trong dãy đã quét. "
                    "Do đó có 1 mã thiếu và cả mã thiếu nhỏ nhất lẫn lớn nhất đều là 3, in 1 ở dòng đầu và 3 3 ở dòng sau."
                ),
            },
        ],
        "steps": [
            "Đọc N, M và dãy N mã thẻ đã quét, tạo mảng đánh dấu co gồm M + 1 giá trị False.",
            "Duyệt từng mã x trong dãy và đánh dấu co[x] = True.",
            "Duyệt v từ 1 đến M để đếm các vị trí có co[v] == False, đồng thời ghi nhận vị trí đầu tiên (nhỏ nhất) và vị trí cuối cùng (lớn nhất) rồi in ra hai dòng.",
        ],
        "solution": (
            "# Đánh dấu các mã đã xuất hiện bằng mảng kích thước M + 1 rồi quét tìm mã thiếu\n"
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "co = [False] * (m + 1)\n"
            "for x in a:\n"
            "    co[x] = True\n"
            "dem = 0\n"
            "nho = 0\n"
            "lon = 0\n"
            "for v in range(1, m + 1):\n"
            "    if not co[v]:\n"
            "        dem += 1\n"
            "        if nho == 0:\n"
            "            nho = v\n"
            "        lon = v\n"
            "print(dem)\n"
            "print(nho, lon)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 8\n1 3 3 5 8 1", 1),
            ("4 5\n1 2 4 5", 1),
            ("3 10\n5 5 5", 1),
            ("5 6\n2 3 4 5 6", 1),
            ("1000 500\n" + " ".join(str((i % 490) + 5) for i in range(1000)), 2),
            ("5000 3000\n" + " ".join(str((i * 2) % 3000 + 1) for i in range(5000)), 2),
            ("20000 10000\n" + " ".join(str((i % 9998) + 2) for i in range(20000)), 2),
            ("50000 10000\n" + " ".join(str((i % 5000) + 1) for i in range(50000)), 2),
            ("100000 10000\n" + " ".join(["1"] * 50000 + ["10000"] * 50000), 2),
            ("9999 10000\n" + " ".join(str(i + 1) for i in range(9999)), 2),
        ],
    },

    # 27. DL094
    {
        "id": "DL094",
        "title": "Đếm đoạn con liên tiếp có tổng chia hết cho K",
        "filename": "DOANCONCHIAHETK.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Một dây chuyền đóng gói bánh dừa nướng ở phường Ngũ Hành Sơn có N khay bánh xếp thành "
            "hàng, khay thứ i chứa a_i chiếc bánh. Công nhân chỉ được gom một dãy các khay đứng liên "
            "tiếp nhau từ khay l đến khay r sao cho tổng số bánh trong đoạn khay đó chia hết cho "
            "đúng quy cách K chiếc một hộp để không dư chiếc nào. Hãy tính xem có tất cả bao nhiêu "
            "cách chọn đoạn khay liên tiếp [l, r] thỏa mãn điều kiện đóng hộp."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương và số nguyên dương K. Đếm số lượng cặp chỉ số (l, r) với "
            "1 <= l <= r <= N sao cho tổng a_l + a_{l+1} + ... + a_r chia hết cho K."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và K. Dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số đoạn con liên tiếp có tổng chia hết cho K.",
        "constraints": "1 <= N <= 10^5; 2 <= K <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; 2 <= K <= 1 000; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 2 <= K <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 5\n4 5 1 4 5",
                "explanation": (
                    "Các đoạn con có tổng chia hết cho 5 gồm [1, 3] (tổng 10), [2, 2] (5), [2, 4] (10), [2, 5] (15), [3, 4] (5), [3, 5] (10) và [5, 5] (5). "
                    "Tổng cộng có 7 đoạn thỏa mãn nên đáp án là 7."
                ),
            },
            {
                "input": "4 3\n1 2 3 3",
                "explanation": (
                    "Các đoạn con có tổng chia hết cho 3 gồm [1, 2] (tổng 3), [1, 3] (6), [1, 4] (9), [3, 3] (3), [3, 4] (6) và [4, 4] (3). "
                    "Tất cả có đúng 6 đoạn thỏa mãn nên chương trình in 6."
                ),
            },
        ],
        "steps": [
            "Nhận xét tổng đoạn [l, r] chia hết cho K khi và chỉ khi hai tổng tiền tố P[r] và P[l - 1] có cùng số dư khi chia cho K.",
            "Khởi tạo mảng dem gồm K phần tử bằng 0 với dem[0] = 1 (ứng với tổng tiền tố rỗng P[0] = 0) và biến tổng dư du = 0.",
            "Duyệt từng phần tử x: cập nhật du = (du + x) % K, cộng dem[du] vào kết quả rồi tăng dem[du] lên 1.",
        ],
        "solution": (
            "# Đếm cặp tổng tiền tố đồng dư theo modulo K trong thời gian O(N)\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "dem = [0] * k\n"
            "dem[0] = 1\n"
            "du = 0\n"
            "kq = 0\n"
            "for x in a:\n"
            "    du = (du + x) % k\n"
            "    kq += dem[du]\n"
            "    dem[du] += 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 5\n4 5 1 4 5", 1),
            ("4 3\n1 2 3 3", 1),
            ("3 4\n1 1 1", 1),
            ("6 2\n2 4 6 8 10 12", 1),
            ("1000 7\n" + " ".join(str((i * 13) % 1000 + 1) for i in range(1000)), 2),
            ("10000 100\n" + " ".join(["1000000000"] * 10000), 2),
            ("50000 97\n" + " ".join(str((i * 31) % 1000000 + 1) for i in range(50000)), 2),
            ("100000 2\n" + " ".join(["999999999"] * 100000), 2),
            ("80000 100000\n" + " ".join(str((i % 50) * 100000 + 100000) for i in range(80000)), 2),
            ("100000 100000\n" + " ".join(str(i + 1) for i in range(100000)), 2),
        ],
    },

    # 28. DL095
    {
        "id": "DL095",
        "title": "Chọn bộ ba theo thứ tự đạt điểm hệ số tối đa",
        "filename": "BOBAHESOMAX.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong trò chơi xây tháp năng lượng ở ngày hội STEM phường Liên Chiểu, trên bàn xếp "
            "thẳng hàng N viên pin có năng lượng lần lượt là a_1, a_2, ..., a_N. Người chơi phải "
            "chọn đúng ba viên pin ở các vị trí tăng dần i < j < k để lắp vào ba tầng tháp: tầng "
            "đáy nhân hệ số 1, tầng giữa nhân hệ số 2 và tầng đỉnh nhân hệ số 3, tạo tổng điểm "
            "a_i + 2*a_j + 3*a_k. Hãy tìm tổng điểm lớn nhất có thể đạt được."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương (N >= 3). Tìm giá trị lớn nhất của biểu thức "
            "a_i + 2 * a_j + 3 * a_k với 1 <= i < j < k <= N."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là giá trị lớn nhất của a_i + 2 * a_j + 3 * a_k.",
        "constraints": "3 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5\n4 2 8 3 5",
                "explanation": (
                    "Chọn ba vị trí i = 1 (giá trị 4), j = 3 (giá trị 8) và k = 5 (giá trị 5). "
                    "Tổng điểm thu được là 4 + 2 × 8 + 3 × 5 = 4 + 16 + 15 = 35, lớn hơn mọi cách chọn ba vị trí khác."
                ),
            },
            {
                "input": "4\n10 9 8 7",
                "explanation": (
                    "Với dãy giảm dần 10, 9, 8, 7, cách chọn tối ưu là lấy ba phần tử đầu 10, 9 và 8. "
                    "Tổng điểm bằng 10 + 2 × 9 + 3 × 8 = 10 + 18 + 24 = 52."
                ),
            },
        ],
        "steps": [
            "Đọc N và dãy A; dùng ba biến trạng thái m1 (max a_i), m2 (max a_i + 2*a_j) và m3 (max a_i + 2*a_j + 3*a_k).",
            "Khởi tạo m1 = A[0], m2 = A[0] + 2 * A[1], m3 = A[0] + 2 * A[1] + 3 * A[2].",
            "Duyệt vị trí t từ 2 đến N - 1: cập nhật lần lượt m3 = max(m3, m2 + 3*A[t]), m2 = max(m2, m1 + 2*A[t]) và m1 = max(m1, A[t]) để bảo đảm đúng thứ tự i < j < k.",
        ],
        "solution": (
            "# Quy hoạch động 3 biến giữ thứ tự chặt i < j < k trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "m1 = a[0]\n"
            "m2 = a[0] + 2 * a[1]\n"
            "m3 = 0\n"
            "if a[1] > m1:\n"
            "    m1 = a[1]\n"
            "for t in range(2, n):\n"
            "    x = a[t]\n"
            "    v3 = m2 + 3 * x\n"
            "    if v3 > m3:\n"
            "        m3 = v3\n"
            "    v2 = m1 + 2 * x\n"
            "    if v2 > m2:\n"
            "        m2 = v2\n"
            "    if x > m1:\n"
            "        m1 = x\n"
            "print(m3)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n4 2 8 3 5", 1),
            ("4\n10 9 8 7", 1),
            ("3\n1 2 3", 1),
            ("6\n5 100 1 1 1 2", 1),
            ("1000\n" + " ".join(str((i * 19) % 5000 + 1) for i in range(1000)), 2),
            ("5000\n" + " ".join(str(1000000000 - i) for i in range(5000)), 2),
            ("20000\n" + " ".join(str(i + 1) for i in range(20000)), 2),
            ("50000\n" + " ".join(["1000000000"] * 50000), 2),
            ("80000\n" + " ".join(str((i * 12345) % 1000000000 + 1) for i in range(80000)), 2),
            ("100000\n" + " ".join(str((i % 10) * 100000000 + 7) for i in range(100000)), 2),
        ],
    },
]
