# -*- coding: utf-8 -*-
"""
Đợt 13a: 28 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: so-hoc (SH075–SH081), chu-so (CS075–CS081),
xau-ky-tu (XK075–XK081), danh-sach (DL075–DL081).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM SO-HOC (7 bài: SH075 - SH081)
    # ------------------------------------------------------------------

    # 1. SH075
    {
        "id": "SH075",
        "title": "Kiểm tra số siêu nguyên tố bậc hai",
        "filename": "SIEUNTBAC2.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy, nhóm học sinh lớp Năm tại phường Hải Châu tham gia trò chơi "
            "giải mật mã số học ở nhà văn hóa thiếu nhi bên bờ sông Hàn. Cô phụ trách giới thiệu "
            "số siêu nguyên tố bậc hai dành cho các số từ 10 trở lên: bản thân số đó là số "
            "nguyên tố và khi bỏ chữ số hàng đơn vị thì phần nguyên còn lại cũng là số nguyên tố, "
            "như 23, 37 hay 733. Minh Khôi vừa mở phong bì chứa số N. Mật mã của Minh Khôi có "
            "đạt chuẩn nguyên tố kép này không?"
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất hai chữ số. Kiểm tra xem cả N và thương nguyên "
            "N // 10 có đồng thời là số nguyên tố hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số siêu nguyên tố bậc hai, ngược lại in ra NO.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "23",
                "explanation": (
                    "Số 23 chỉ chia hết cho 1 và chính nó nên là số nguyên tố. "
                    "Bỏ chữ số cuối thu được 23 // 10 = 2 cũng là số nguyên tố, vì vậy đáp án là YES."
                ),
            },
            {
                "input": "19",
                "explanation": (
                    "Tuy 19 là số nguyên tố nhưng khi bỏ chữ số hàng đơn vị ta được 19 // 10 = 1. "
                    "Do 1 không phải số nguyên tố nên màn hình in NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và tách phần nguyên sau khi bỏ chữ số cuối là M = N // 10.",
            "Kiểm tra tính nguyên tố của M: nếu M nhỏ hơn 2 thì kết luận sai, ngược lại thử chia cho các số từ 2 đến căn bậc hai của M.",
            "Nếu M là số nguyên tố, tiếp tục kiểm tra tính nguyên tố của N bằng cách thử các ước từ 2 đến căn bậc hai của N.",
            "In YES khi cả M và N đều là số nguyên tố, trái lại in NO.",
        ],
        "solution": (
            "# Kiểm tra đồng thời N // 10 và N có đều là số nguyên tố hay không\n"
            "n = int(input())\n"
            "m = n // 10\n"
            "hop_le = (m >= 2)\n"
            "if hop_le:\n"
            "    u = 2\n"
            "    while u * u <= m:\n"
            "        if m % u == 0:\n"
            "            hop_le = False\n"
            "            break\n"
            "        u += 1\n"
            "if hop_le:\n"
            "    u = 2\n"
            "    while u * u <= n:\n"
            "        if n % u == 0:\n"
            "            hop_le = False\n"
            "            break\n"
            "        u += 1\n"
            "if hop_le:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("19", 1),
            ("23", 1),
            ("37", 1),
            ("733", 1),
            ("2333", 2),
            ("7393", 2),
            ("10007", 2),
            ("23333", 2),
            ("739397", 2),
            ("999983", 2),
        ],
    },

    # 2. SH076
    {
        "id": "SH076",
        "title": "Tổng các ước trong đoạn cho trước",
        "filename": "TONGUOCTRONGDOAN.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong ngày hội khoa học Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, các bạn nhỏ "
            "chuẩn bị N viên bi thủy tinh để chia đều vào các hộp quà lưu niệm. Vì mỗi hộp chỉ "
            "chứa được từ L đến R viên bi nên ban tổ chức chỉ chọn những cách chia mà số bi mỗi "
            "hộp là một ước nguyên dương của N thuộc đoạn [L, R]. Bạn Bảo Trâm muốn tính tổng "
            "mọi số lượng bi hợp lệ như vậy để ghi vào bảng thống kê. Tổng giá trị Bảo Trâm cần "
            "tìm là bao nhiêu?"
        ),
        "requirement": (
            "Cho ba số nguyên dương N, L, R. Tính tổng tất cả các ước nguyên dương d của N "
            "thỏa mãn điều kiện L <= d <= R."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương N, L, R cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng các ước của N nằm trong đoạn [L, R].",
        "constraints": "1 <= L <= R <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "12 2 6",
                "explanation": (
                    "Số 12 có các ước nguyên dương là 1, 2, 3, 4, 6 và 12. "
                    "Những ước nằm trong đoạn từ 2 đến 6 gồm 2, 3, 4, 6 nên tổng bằng 2 + 3 + 4 + 6 = 15."
                ),
            },
            {
                "input": "36 4 12",
                "explanation": (
                    "Tập ước của 36 gồm 1, 2, 3, 4, 6, 9, 12, 18 và 36. "
                    "Lọc các ước thuộc đoạn [4, 12] ta có 4, 6, 9, 12 (ước 6 chỉ tính một lần) với tổng 4 + 6 + 9 + 12 = 31."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương N, L, R và khởi tạo biến tong = 0.",
            "Duyệt các số nguyên d từ 1 đến phần nguyên căn bậc hai của N.",
            "Khi N chia hết cho d, nếu d thuộc [L, R] thì cộng d vào tong; tính ước đối xứng q = N // d, nếu q khác d và q thuộc [L, R] thì cộng tiếp q vào tong.",
            "Sau khi kết thúc vòng lặp, in ra giá trị biến tong.",
        ],
        "solution": (
            "# Duyệt ước đến căn bậc hai của N và cộng những ước thuộc đoạn [L, R]\n"
            "n, l, r = map(int, input().split())\n"
            "tong = 0\n"
            "d = 1\n"
            "while d * d <= n:\n"
            "    if n % d == 0:\n"
            "        if l <= d <= r:\n"
            "            tong += d\n"
            "        q = n // d\n"
            "        if q != d and l <= q <= r:\n"
            "            tong += q\n"
            "    d += 1\n"
            "print(tong)"
        ),
        "starterCode": (
            "n, l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12 2 6", 1),
            ("36 4 12", 1),
            ("97 2 50", 1),
            ("1000 10 250", 1),
            ("10000 20 500", 2),
            ("65536 16 4096", 2),
            ("360360 100 5000", 2),
            ("720720 1 720720", 2),
            ("999983 1 999983", 2),
            ("1000000 500 500000", 2),
        ],
    },

    # 3. SH077
    {
        "id": "SH077",
        "title": "Tách tổng hai số nguyên tố cùng nhau tích lớn nhất",
        "filename": "TACHNTCLONNHAT.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Cuối tuần qua, hai anh em Quốc Huy và Gia Hân ở phường Hòa Xuân cùng thiết kế "
            "một mảnh vườn hoa hình chữ nhật từ cuộn dây rào dài đúng 2N mét, nên nửa chu vi "
            "của mảnh vườn bằng N mét. Bố gợi ý chọn chiều rộng a và chiều dài b là hai số "
            "nguyên dương thỏa mãn a <= b, a + b = N, đồng thời a và b nguyên tố cùng nhau "
            "để hệ thống tưới nước chia vạch thật đẹp. Hai anh em muốn diện tích mảnh vườn "
            "lớn nhất có thể. Vậy hai kích thước a và b tối ưu là cặp số nào?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 4). Tìm cặp số nguyên dương (a, b) thỏa mãn "
            "a <= b, a + b = N, ước chung lớn nhất của a và b bằng 1 sao cho tích a * b lớn nhất."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên dương a và b cách nhau một dấu cách.",
        "constraints": "4 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 4 <= N <= 1 000.",
            "Subtest 2 (60%): 4 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Với N = 10, các cặp (a, b) có tổng bằng 10 và a <= b là (5, 5), (4, 6), (3, 7), (2, 8), (1, 9). "
                    "Hai cặp (5, 5) và (4, 6) có ước chung lớn hơn 1 nên bị loại; cặp (3, 7) nguyên tố cùng nhau cho tích lớn nhất là 21."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Thử từ a = 6 giảm dần: cặp (6, 6) có ước chung lớn nhất bằng 6 nên không thỏa mãn. "
                    "Cặp kế tiếp là (5, 7) có ước chung lớn nhất bằng 1 và đạt tích lớn nhất 5 x 7 = 35."
                ),
            },
        ],
        "steps": [
            "Nhận xét với tổng a + b = N không đổi và a <= N // 2, tích a * (N - a) càng lớn khi a càng gần N // 2.",
            "Duyệt a giảm dần từ N // 2 về 1, đặt b = N - a.",
            "Dùng thuật toán Euclid tìm ước chung lớn nhất của a và b; ngay khi gặp ước chung lớn nhất bằng 1 thì dừng vòng lặp.",
            "In ra cặp số a và b tìm được.",
        ],
        "solution": (
            "# Duyệt a từ N // 2 giảm dần để tìm cặp nguyên tố cùng nhau đầu tiên có tích lớn nhất\n"
            "n = int(input())\n"
            "for a in range(n // 2, 0, -1):\n"
            "    b = n - a\n"
            "    x = a\n"
            "    y = b\n"
            "    while y > 0:\n"
            "        x, y = y, x % y\n"
            "    if x == 1:\n"
            "        print(a, b)\n"
            "        break"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4", 1),
            ("10", 1),
            ("12", 1),
            ("999", 1),
            ("1002", 2),
            ("50000", 2),
            ("123456", 2),
            ("555555", 2),
            ("999998", 2),
            ("1000000", 2),
        ],
    },

    # 4. SH078
    {
        "id": "SH078",
        "title": "Đếm số tích hai nguyên tố phân biệt",
        "filename": "DEMBANTPHANBIET.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Thư viện Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê vừa sắp xếp lại "
            "dãy tủ sách khoa học được đánh số liên tiếp từ 1 đến N. Thầy thủ thư giới thiệu "
            "những mã tủ rất đặc biệt gọi là số bán nguyên tố phân biệt: mỗi mã số đó viết được "
            "dưới dạng tích của đúng hai số nguyên tố khác nhau p và q. Nhóm bạn lớp Bốn tò mò "
            "muốn biết trong toàn bộ N tủ sách hiện có bao nhiêu tủ mang mã số thú vị này. "
            "Con số thống kê chính xác của cả dãy tủ là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số lượng số nguyên dương không vượt quá N có thể biểu diễn "
            "dưới dạng p * q với p < q là hai số nguyên tố phân biệt."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng số bán nguyên tố phân biệt không vượt quá N.",
        "constraints": "6 <= N <= 50 000.",
        "subtests": [
            "Subtest 1 (40%): 6 <= N <= 200.",
            "Subtest 2 (60%): 6 <= N <= 50 000.",
        ],
        "examples": [
            {
                "input": "15",
                "explanation": (
                    "Không vượt quá 15 có bốn số là tích của hai số nguyên tố khác nhau: "
                    "6 = 2 x 3, 10 = 2 x 5, 14 = 2 x 7 và 15 = 3 x 5. Số 4 và số 9 bị loại vì hai thừa số giống nhau, nên đáp án là 4."
                ),
            },
            {
                "input": "30",
                "explanation": (
                    "Ngoài bốn số nhỏ hơn hoặc bằng 15 kể trên, từ 16 đến 30 có thêm ba số là 21 = 3 x 7, 22 = 2 x 11 và 26 = 2 x 13. "
                    "Tổng cộng có 7 số thỏa mãn yêu cầu."
                ),
            },
        ],
        "steps": [
            "Đọc số N và đặt giới hạn sàng M = N // 2 vì mọi thừa số nguyên tố q trong tích p * q <= N đều không vượt quá N // 2.",
            "Dùng sàng Eratosthenes đánh dấu các số nguyên tố từ 2 đến M rồi gom chúng vào danh sách nt theo thứ tự tăng dần.",
            "Duyệt chỉ số i của thừa số nhỏ p = nt[i]; dừng ngay khi p * p >= N. Với mỗi i, duyệt j từ i + 1 trở đi, tăng biến đếm chừng nào p * nt[j] <= N rồi dừng vòng trong.",
            "In ra tổng số cặp tìm được.",
        ],
        "solution": (
            "# Sàng Eratosthenes đến N // 2 rồi đếm số cặp nguyên tố phân biệt p < q thỏa p * q <= N\n"
            "n = int(input())\n"
            "gioi_han = n // 2\n"
            "la_nt = [True] * (gioi_han + 1)\n"
            "if gioi_han >= 0:\n"
            "    la_nt[0] = False\n"
            "if gioi_han >= 1:\n"
            "    la_nt[1] = False\n"
            "p = 2\n"
            "while p * p <= gioi_han:\n"
            "    if la_nt[p]:\n"
            "        for boi in range(p * p, gioi_han + 1, p):\n"
            "            la_nt[boi] = False\n"
            "    p += 1\n"
            "nt = []\n"
            "for x in range(2, gioi_han + 1):\n"
            "    if la_nt[x]:\n"
            "        nt.append(x)\n"
            "dem = 0\n"
            "so_nt = len(nt)\n"
            "for i in range(so_nt):\n"
            "    pi = nt[i]\n"
            "    if pi * pi >= n:\n"
            "        break\n"
            "    for j in range(i + 1, so_nt):\n"
            "        if pi * nt[j] <= n:\n"
            "            dem += 1\n"
            "        else:\n"
            "            break\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6", 1),
            ("15", 1),
            ("30", 1),
            ("200", 1),
            ("1000", 2),
            ("5000", 2),
            ("12345", 2),
            ("25000", 2),
            ("40000", 2),
            ("50000", 2),
        ],
    },

    # 5. SH079
    {
        "id": "SH079",
        "title": "Bội chung ba số gần nhất từ mốc N",
        "filename": "BOICHUNG3SOKEN.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại công viên nhạc nước gần bán đảo ở phường Sơn Trà, ba dàn đèn màu lập trình "
            "phát sáng đồng loạt theo các chu kỳ riêng biệt: dàn đỏ sáng sau mỗi A giây, dàn vàng "
            "sau mỗi B giây và dàn xanh sau mỗi C giây kể từ mốc 0. Đoàn học sinh dã ngoại của "
            "lớp Năm A đến xem trình diễn đúng vào giây thứ N và muốn chờ khoảnh khắc đầu tiên "
            "từ giây N trở đi mà cả ba dàn đèn cùng bừng sáng một lúc. Khoảnh khắc rực rỡ ấy "
            "rơi vào đúng giây thứ bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N và ba số nguyên dương A, B, C. Tìm số nguyên dương nhỏ nhất "
            "lớn hơn hoặc bằng N chia hết đồng thời cho cả A, B và C."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N.\n"
            "Dòng 2 chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên duy nhất là bội chung nhỏ nhất của A, B, C không nhỏ hơn N.",
        "constraints": "1 <= N <= 10^12; 1 <= A, B, C <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 1 <= A, B, C <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= A, B, C <= 10^4.",
        ],
        "examples": [
            {
                "input": "20\n2 3 4",
                "explanation": (
                    "Bội chung nhỏ nhất của 2, 3 và 4 là 12. "
                    "Các bội dương của 12 lần lượt là 12, 24, 36 nên số nhỏ nhất từ 20 trở lên là 24."
                ),
            },
            {
                "input": "50\n4 6 15",
                "explanation": (
                    "Bội chung nhỏ nhất của 4 và 6 là 12, kết hợp tiếp với 15 cho bội chung nhỏ nhất cả ba số bằng 60. "
                    "Vì 60 >= 50 và là bội nhỏ nhất đạt mốc này nên đáp án là 60."
                ),
            },
        ],
        "steps": [
            "Đọc số N ở dòng đầu và ba số A, B, C ở dòng thứ hai.",
            "Dùng thuật toán Euclid tìm ước chung lớn nhất của A và B, từ đó tính bội chung nhỏ nhất tam = A // ucln * B.",
            "Tiếp tục tìm ước chung lớn nhất của tam và C để suy ra bội chung nhỏ nhất cả ba số là L = tam // ucln * C.",
            "Làm tròn lên bội gần nhất của L không nhỏ hơn N theo công thức ((N + L - 1) // L) * L rồi in kết quả.",
        ],
        "solution": (
            "# Tính BCNN(A, B, C) bằng thuật toán Euclid rồi làm tròn N lên bội gần nhất của BCNN\n"
            "n = int(input())\n"
            "a, b, c = map(int, input().split())\n"
            "x, y = a, b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "bc_ab = (a // x) * b\n"
            "x, y = bc_ab, c\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "bcnn = (bc_ab // x) * c\n"
            "so_lan = (n + bcnn - 1) // bcnn\n"
            "print(so_lan * bcnn)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("20\n2 3 4", 1),
            ("50\n4 6 15", 1),
            ("120\n6 8 10", 1),
            ("99999\n12 18 25", 1),
            ("1000000000\n97 101 103", 2),
            ("1000000000000\n1000 1200 1500", 2),
            ("987654321012\n9973 9967 9949", 2),
            ("123456789012\n3600 4500 5400", 2),
            ("500000000000\n9999 9998 9997", 2),
            ("1\n9999 9998 9995", 2),
        ],
    },

    # 6. SH080
    {
        "id": "SH080",
        "title": "Ước nguyên tố lớn nhất và số mũ",
        "filename": "UOCNTMAXVAMU.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong buổi sinh hoạt ngoại khóa tại xã Hòa Vang, câu lạc bộ Toán vui bày ra "
            "những tấm bảng phân tích mật mã nguyên tố cho học sinh khối Năm tranh tài. "
            "Mỗi đội nhận một số nguyên dương rất lớn N và cần phân tích N thành tích các "
            "thừa số nguyên tố để tìm ra thừa số nguyên tố lớn nhất p cùng số lần lặp lại e "
            "của thừa số ấy trong phép nhân. Đội của bạn Minh Anh vừa bốc được một con số có "
            "đến hàng chục chữ số. Cặp giá trị (p, e) mà đội Minh Anh cần ghi lên bảng là gì?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 2). Tìm ước nguyên tố lớn nhất p của N và số mũ e "
            "của p trong phân tích thừa số nguyên tố của N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên dương p và e cách nhau một dấu cách.",
        "constraints": "2 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10^5.",
            "Subtest 2 (60%): 2 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "72",
                "explanation": (
                    "Phân tích thừa số nguyên tố của 72 là 2^3 x 3^2. "
                    "Ước nguyên tố lớn nhất là 3 và xuất hiện với số mũ 2 nên kết quả là 3 2."
                ),
            },
            {
                "input": "250",
                "explanation": (
                    "Số 250 phân tích thành 2^1 x 5^3. "
                    "Thừa số nguyên tố lớn nhất là 5 có số mũ 3, do đó màn hình in 5 3."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N, gán m = N cùng hai biến p_max = 0 và e_max = 0.",
            "Tách riêng thừa số 2 bằng cách chia liên tiếp m cho 2 và đếm số lần chia để cập nhật p_max = 2 cùng e_max nếu có.",
            "Duyệt các ước lẻ d = 3, 5, 7, ... chừng nào d * d <= m; mỗi khi m chia hết cho d thì chia triệt để d, đếm số mũ rồi cập nhật p_max = d và e_max bằng số mũ vừa đếm.",
            "Sau vòng lặp, nếu phần dư m vẫn lớn hơn 1 thì chính m là ước nguyên tố lớn nhất với số mũ 1; in ra p_max và e_max.",
        ],
        "solution": (
            "# Phân tích thừa số nguyên tố O(sqrt(N)) để tìm ước nguyên tố lớn nhất và số mũ\n"
            "n = int(input())\n"
            "m = n\n"
            "p_max = 0\n"
            "e_max = 0\n"
            "if m % 2 == 0:\n"
            "    dem = 0\n"
            "    while m % 2 == 0:\n"
            "        m //= 2\n"
            "        dem += 1\n"
            "    p_max = 2\n"
            "    e_max = dem\n"
            "d = 3\n"
            "while d * d <= m:\n"
            "    if m % d == 0:\n"
            "        dem = 0\n"
            "        while m % d == 0:\n"
            "            m //= d\n"
            "            dem += 1\n"
            "        p_max = d\n"
            "        e_max = dem\n"
            "    d += 2\n"
            "if m > 1:\n"
            "    p_max = m\n"
            "    e_max = 1\n"
            "print(p_max, e_max)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("72", 1),
            ("250", 1),
            ("65536", 1),
            ("99991", 1),
            ("1000000000000", 2),
            ("999983000000", 2),
            ("999966000289", 2),
            ("125000000000", 2),
            ("999999999989", 2),
            ("343000000000", 2),
        ],
    },

    # 7. SH081
    {
        "id": "SH081",
        "title": "Tổng các số lập phương trong đoạn",
        "filename": "TONGLAPPHUONGDOAN.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chiều chủ nhật, câu lạc bộ Robotics ở phường Cẩm Lệ tổ chức thử thách xếp các khối "
            "rubik hình lập phương đặc ruột cỡ k x k x k mang tổng thể tích đúng bằng k^3 khối "
            "đơn vị. Kho mô hình lưu danh sách các mẫu có thể tích nằm trong đoạn từ L đến R. "
            "Để ước lượng lượng nhựa mô phỏng, cả nhóm cần cộng toàn bộ các số lập phương đúng "
            "thuộc đoạn [L, R] rồi lấy số dư khi chia cho 10^9 + 7. Kết quả phép tính lớn ấy "
            "là bao nhiêu?"
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R. Tính tổng tất cả các số lập phương đúng (dạng k^3 "
            "với k nguyên dương) nằm trong đoạn [L, R], sau đó in ra phần dư khi chia tổng đó cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là phần dư của tổng tìm được khi chia cho 10^9 + 7.",
        "constraints": "1 <= L <= R <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^5.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^15.",
        ],
        "examples": [
            {
                "input": "1 30",
                "explanation": (
                    "Trong đoạn từ 1 đến 30 có ba số lập phương đúng là 1^3 = 1, 2^3 = 8 và 3^3 = 27. "
                    "Cộng lại được 1 + 8 + 27 = 36, chia lấy dư cho 10^9 + 7 vẫn bằng 36."
                ),
            },
            {
                "input": "10 130",
                "explanation": (
                    "Các số lập phương nằm trong đoạn [10, 130] gồm 3^3 = 27, 4^3 = 64 và 5^3 = 125. "
                    "Tổng của chúng là 27 + 64 + 125 = 216."
                ),
            },
        ],
        "steps": [
            "Đọc hai số L, R và đặt hằng số chia dư MOD = 10^9 + 7.",
            "Dùng tìm kiếm nhị phân trên đoạn [1, 100001] để tìm số nguyên nhỏ nhất a thỏa mãn a^3 >= L, và tìm số nguyên lớn nhất b trên đoạn [0, 100001] thỏa mãn b^3 <= R.",
            "Nếu a > b thì không có số lập phương nào trong đoạn nên kết quả bằng 0.",
            "Ngược lại áp dụng hằng đẳng thức 1^3 + ... + m^3 = (m * (m + 1) // 2)^2 để tính hiệu giữa m = b và m = a - 1 theo modulo 10^9 + 7.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân tìm biên căn bậc ba a, b rồi dùng công thức tổng lập phương theo modulo 10^9 + 7\n"
            "l, r = map(int, input().split())\n"
            "mod = 1000000007\n"
            "lo = 1\n"
            "hi = 100001\n"
            "while lo < hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    if mid * mid * mid >= l:\n"
            "        hi = mid\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "a = lo\n"
            "lo = 0\n"
            "hi = 100001\n"
            "while lo < hi:\n"
            "    mid = (lo + hi + 1) // 2\n"
            "    if mid * mid * mid <= r:\n"
            "        lo = mid\n"
            "    else:\n"
            "        hi = mid - 1\n"
            "b = lo\n"
            "if a > b:\n"
            "    print(0)\n"
            "else:\n"
            "    sb = (b * (b + 1) // 2) % mod\n"
            "    sa = ((a - 1) * a // 2) % mod\n"
            "    print((sb * sb - sa * sa) % mod)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 30", 1),
            ("10 130", 1),
            ("2 7", 1),
            ("1 100000", 1),
            ("1000000 1000000000", 2),
            ("1 1000000000000", 2),
            ("999999999999 1000000000000", 2),
            ("123456789 987654321012345", 2),
            ("1 1000000000000000", 2),
            ("1000000000000000 1000000000000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM CHU-SO (7 bài: CS075 - CS081)
    # ------------------------------------------------------------------

    # 8. CS075
    {
        "id": "CS075",
        "title": "Mã hóa xu hướng cặp chữ số liền kề",
        "filename": "MAMUITENCS.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành đo mực nước sông Cu Đê cùng thầy cô ở xã Hòa Tiến, "
            "bạn Nhật Minh ghi lại dãy chữ số biểu thị độ cao từng chặng thành một số "
            "nguyên dương N có ít nhất hai chữ số. Để báo cáo nhanh sự lên xuống giữa hai "
            "mốc kế tiếp nhau từ trái sang phải, Minh quy ước ghi chữ T khi chữ số đứng sau "
            "lớn hơn chữ số đứng trước, chữ G khi nhỏ hơn và chữ B nếu hai chữ số bằng nhau. "
            "Xâu ký hiệu xu hướng mà Nhật Minh nhận được từ số N là gì?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 10). Xét lần lượt từng cặp chữ số liền kề từ trái sang phải: "
            "ghi 'T' nếu tăng, 'G' nếu giảm và 'B' nếu bằng nhau. In ra xâu ký tự thu được."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra xâu gồm các chữ cái in hoa T, G, B mô tả xu hướng các cặp chữ số liền kề.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "1332",
                "explanation": (
                    "Xét ba cặp chữ số liên tiếp của 1332: 1 < 3 ghi T, 3 = 3 ghi B và 3 > 2 ghi G. "
                    "Ghép lần lượt các ký hiệu lại ta thu được xâu TBG."
                ),
            },
            {
                "input": "54266",
                "explanation": (
                    "So sánh bốn cặp liền kề: 5 > 4 ghi G, 4 > 2 ghi G, 2 < 6 ghi T và 6 = 6 ghi B. "
                    "Chuỗi mã hóa hoàn chỉnh là GGTB."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N dưới dạng xâu ký tự s.",
            "Khởi tạo danh sách rỗng kq để chứa từng chữ cái kết quả.",
            "Duyệt chỉ số i từ 0 đến len(s) - 2: so sánh s[i] với s[i + 1] để thêm 'T', 'G' hoặc 'B' vào kq.",
            "Ghép các phần tử trong kq thành một xâu rồi in ra màn hình.",
        ],
        "solution": (
            "# So sánh từng cặp chữ số liền kề trong biểu diễn xâu của N\n"
            "s = input().strip()\n"
            "kq = []\n"
            "for i in range(len(s) - 1):\n"
            "    if s[i] < s[i + 1]:\n"
            "        kq.append('T')\n"
            "    elif s[i] > s[i + 1]:\n"
            "        kq.append('G')\n"
            "    else:\n"
            "        kq.append('B')\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("552", 1),
            ("777", 1),
            ("1000", 1),
            ("1332", 2),
            ("54266", 2),
            ("123456", 2),
            ("987654", 2),
            ("192837", 2),
            ("1000000", 2),
        ],
    },

    # 9. CS076
    {
        "id": "CS076",
        "title": "Tổng chữ số là số tam giác",
        "filename": "TONGCSTAMGIAC.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Tại buổi giao lưu mỹ thuật và toán học của Trường Tiểu học Huỳnh Ngọc Huệ ở phường "
            "An Hải, cô giáo mang đến hộp hạt cườm để các em xếp thành những hình tam giác đều "
            "có số hạt bằng 1, 3, 6, 10, 15, 21, 28, ... Mỗi học sinh rút một thẻ mang số báo danh N "
            "rồi cộng tất cả các chữ số của N lại để biết số hạt cườm mình nhận được. "
            "Bạn Thảo Vy vừa nhận thẻ số N của riêng mình. Số hạt cườm của Thảo Vy có xếp vừa khít "
            "thành một hình tam giác hoàn chỉnh hay không?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem tổng các chữ số của N có phải là một số tam giác "
            "(có dạng k * (k + 1) // 2 với k nguyên dương) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu tổng chữ số của N là số tam giác, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "456",
                "explanation": (
                    "Tổng các chữ số của 456 bằng 4 + 5 + 6 = 15. "
                    "Vì 15 = 5 x 6 // 2 là số tam giác thứ 5 nên đáp án là YES."
                ),
            },
            {
                "input": "247",
                "explanation": (
                    "Tổng các chữ số của 247 bằng 2 + 4 + 7 = 13. "
                    "Số 13 nằm giữa hai số tam giác liên tiếp là 10 và 15 nên không phải số tam giác, in ra NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và tính tổng các chữ số tong bằng cách chia lấy dư liên tiếp cho 10.",
            "Khởi tạo k = 1 và tăng k từng bước chừng nào số tam giác k * (k + 1) // 2 còn nhỏ hơn tong.",
            "So sánh k * (k + 1) // 2 với tong: nếu bằng nhau thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Tính tổng chữ số của N rồi kiểm tra có thuộc dãy số tam giác k*(k+1)//2 hay không\n"
            "n = int(input())\n"
            "tong = 0\n"
            "m = n\n"
            "while m > 0:\n"
            "    tong += m % 10\n"
            "    m //= 10\n"
            "k = 1\n"
            "while k * (k + 1) // 2 < tong:\n"
            "    k += 1\n"
            "if k * (k + 1) // 2 == tong:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("247", 1),
            ("456", 1),
            ("993", 1),
            ("100000", 2),
            ("999990", 2),
            ("999999", 2),
            ("786430", 2),
            ("555553", 2),
            ("1000000", 2),
        ],
    },

    # 10. CS077
    {
        "id": "CS077",
        "title": "Tổng các số tạo thành khi xóa một chữ số",
        "filename": "TONGXOAMOTCS.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên chuyến xe tham quan khu du lịch sinh thái xã Bà Nà, các bạn lớp Năm B chơi "
            "trò đố nhẩm trên những tấm vé ghi số nguyên dương N. Từ số N ban đầu, người chơi "
            "lần lượt che đúng một chữ số tại từng vị trí để tạo ra các số mới (bỏ chữ số 0 "
            "đứng đầu nếu có), rồi cộng tất cả các số mới đó lại. Vé của Gia Bảo mang số N "
            "có nhiều chữ số. Tổng điểm Gia Bảo thu được sau toàn bộ lượt che chữ số là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất hai chữ số. Với mỗi vị trí chữ số của N, xóa bỏ "
            "chữ số tại vị trí đó để thu được một số nguyên không âm mới rồi tính tổng tất cả các số mới tạo thành."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng các số mới thu được sau khi lần lượt xóa từng chữ số.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "123",
                "explanation": (
                    "Lần lượt xóa chữ số 1, chữ số 2 và chữ số 3 khỏi 123 ta thu được ba số là 23, 13 và 12. "
                    "Tổng của chúng bằng 23 + 13 + 12 = 48."
                ),
            },
            {
                "input": "205",
                "explanation": (
                    "Xóa chữ số 2 tạo ra 05 có giá trị là 5; xóa chữ số 0 được 25 và xóa chữ số 5 được 20. "
                    "Cộng ba giá trị 5 + 25 + 20 thu được 50."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N dưới dạng xâu s để dễ cắt bỏ từng vị trí chữ số.",
            "Khởi tạo biến tong = 0 và duyệt chỉ số i từ 0 đến len(s) - 1.",
            "Tại mỗi vị trí i, ghép hai phần s[:i] và s[i + 1:], chuyển sang số nguyên bằng hàm int() rồi cộng vào tong.",
            "Sau vòng lặp, in ra tổng tong tìm được.",
        ],
        "solution": (
            "# Lần lượt cắt bỏ từng chữ số tại vị trí i, chuyển sang số nguyên và cộng dồn\n"
            "s = input().strip()\n"
            "tong = 0\n"
            "for i in range(len(s)):\n"
            "    so_moi = int(s[:i] + s[i + 1:])\n"
            "    tong += so_moi\n"
            "print(tong)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("123", 1),
            ("205", 1),
            ("1000", 1),
            ("40506", 2),
            ("123456", 2),
            ("500005", 2),
            ("888888", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 11. CS078
    {
        "id": "CS078",
        "title": "Đếm bit 1 và chuỗi bit 1 dài nhất",
        "filename": "BIT1LIENNHIEU.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ học lập trình đèn LED ở câu lạc bộ STEM tại phường Thanh Khê, mỗi mã "
            "hiệu ứng số nguyên dương N được bảng mạch đổi sang dãy đèn nhị phân gồm các chữ số "
            "0 và 1, trong đó chữ số 1 biểu thị bóng đèn bật sáng. Để kiểm tra độ sáng tổng thể "
            "cũng như độ dài dải đèn sáng liền mạch nhất trên thanh mạch, bạn Đức Anh muốn biết "
            "hai thông số của mã N: tổng số bit 1 và số bit 1 đứng liên tiếp nhiều nhất. "
            "Hai con số hiển thị trên màn hình đo của Đức Anh sẽ là gì?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Đổi N sang biểu diễn nhị phân (cơ số 2), sau đó tìm tổng số "
            "chữ số 1 và độ dài chuỗi chữ số 1 liên tiếp dài nhất."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách: tổng số bit 1 và độ dài đoạn bit 1 liên tiếp dài nhất.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "29",
                "explanation": (
                    "Số 29 viết trong hệ nhị phân là 11101. "
                    "Biểu diễn này có tất cả 4 chữ số 1 và đoạn chữ số 1 liên tiếp dài nhất gồm 3 chữ số ở đầu, nên kết quả là 4 3."
                ),
            },
            {
                "input": "43",
                "explanation": (
                    "Số 43 đổi sang hệ nhị phân được 101011. "
                    "Dãy nhị phân này chứa tổng cộng 4 chữ số 1 và chuỗi chữ số 1 liền nhau dài nhất có độ dài 2, do đó in 4 2."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo các biến tong_1 = 0, hien_tai = 0, max_lien = 0.",
            "Lặp chừng nào N > 0: lấy bit cuối bằng phép N % 2 rồi giảm N bằng N //= 2.",
            "Nếu bit bằng 1 thì tăng tong_1 và hien_tai thêm 1, đồng thời cập nhật max_lien nếu hien_tai lớn hơn; nếu bit bằng 0 thì đặt lại hien_tai = 0.",
            "Sau khi đổi xong toàn bộ các bit, in ra tong_1 và max_lien.",
        ],
        "solution": (
            "# Đổi N sang hệ nhị phân bằng phép chia 2, đồng thời đếm tổng bit 1 và đoạn bit 1 liên tiếp dài nhất\n"
            "n = int(input())\n"
            "tong_1 = 0\n"
            "hien_tai = 0\n"
            "max_lien = 0\n"
            "while n > 0:\n"
            "    if n % 2 == 1:\n"
            "        tong_1 += 1\n"
            "        hien_tai += 1\n"
            "        if hien_tai > max_lien:\n"
            "            max_lien = hien_tai\n"
            "    else:\n"
            "        hien_tai = 0\n"
            "    n //= 2\n"
            "print(tong_1, max_lien)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("29", 1),
            ("43", 1),
            ("1000", 1),
            ("1023", 2),
            ("1024", 2),
            ("43690", 2),
            ("131071", 2),
            ("524287", 2),
            ("999999", 2),
        ],
    },

    # 12. CS079
    {
        "id": "CS079",
        "title": "Số kế tiếp có cùng tổng chữ số",
        "filename": "CUNGTONGCSKE.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hội thao học sinh tiểu học phường Hải Châu phát cho mỗi vận động viên một số "
            "báo danh nguyên dương in trên áo đấu. Ban tổ chức xếp các vận động viên có cùng "
            "tổng các chữ số vào chung một đội cổ vũ thân thiết. Bạn Tuấn Kiệt mang áo số N "
            "rất muốn tìm gặp người đồng đội mang số áo nhỏ nhất trong số những bạn có số áo "
            "lớn hơn hẳn số của mình. Số báo danh trên chiếc áo của người đồng đội kế tiếp "
            "ấy là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Tìm số nguyên dương nhỏ nhất lớn hơn chặt N sao cho "
            "tổng các chữ số của số đó bằng đúng tổng các chữ số của N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là số nhỏ nhất lớn hơn N có cùng tổng chữ số với N.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "19",
                "explanation": (
                    "Số 19 có tổng chữ số bằng 1 + 9 = 10. "
                    "Kiểm tra các số lớn hơn 19 lần lượt là 20, 21, ..., 27 đều có tổng nhỏ hơn 10; số đầu tiên đạt tổng 10 là 28."
                ),
            },
            {
                "input": "290",
                "explanation": (
                    "Tổng các chữ số của 290 bằng 2 + 9 + 0 = 11. "
                    "Không thể tăng hàng chục 9 nên ta tăng hàng trăm 2 thành 3 và dồn phần tổng còn lại 8 về hàng đơn vị, thu được 308."
                ),
            },
        ],
        "steps": [
            "Đọc N dưới dạng xâu rồi thêm một chữ số 0 vào đầu danh sách chữ số ds để đề phòng trường hợp số mới tăng thêm một hàng.",
            "Duyệt ngược từ phải sang trái để tìm vị trí i phải nhất có ds[i] < 9 và tổng các chữ số nằm bên phải i (biến rem) lớn hơn hoặc bằng 1.",
            "Tăng ds[i] thêm 1 đơn vị, đặt phần tổng cần phân bổ lại là con = rem - 1 rồi lần lượt điền chữ số lớn nhất có thể (tối đa 9) từ cuối dãy ngược về vị trí i + 1.",
            "Loại bỏ chữ số 0 đứng đầu nếu không dùng tới rồi ghép thành số nguyên kết quả và in ra.",
        ],
        "solution": (
            "# Thêm số 0 ở đầu, tìm vị trí phải nhất tăng được 1 đơn vị rồi dồn tổng còn lại về sát bên phải\n"
            "s = input().strip()\n"
            "ds = [0]\n"
            "for ch in s:\n"
            "    ds.append(int(ch))\n"
            "k = len(ds)\n"
            "rem = 0\n"
            "vi_tri = -1\n"
            "for i in range(k - 1, -1, -1):\n"
            "    if ds[i] < 9 and rem >= 1:\n"
            "        vi_tri = i\n"
            "        break\n"
            "    rem += ds[i]\n"
            "ds[vi_tri] += 1\n"
            "con = rem - 1\n"
            "for j in range(k - 1, vi_tri, -1):\n"
            "    if con >= 9:\n"
            "        ds[j] = 9\n"
            "        con -= 9\n"
            "    else:\n"
            "        ds[j] = con\n"
            "        con = 0\n"
            "bat_dau = 1 if ds[0] == 0 else 0\n"
            "kq = []\n"
            "for j in range(bat_dau, k):\n"
            "    kq.append(str(ds[j]))\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("9", 1),
            ("19", 1),
            ("290", 1),
            ("9900", 1),
            ("100000", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
            ("459900000000", 2),
            ("123456789000", 2),
            ("899999999990", 2),
        ],
    },

    # 13. CS080
    {
        "id": "CS080",
        "title": "Tổng chữ số hàng chục trong đoạn",
        "filename": "TONGHANGCHUC.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong xưởng gốm mỹ nghệ truyền thống tại phường Ngũ Hành Sơn, nghệ nhân đóng dấu "
            "số thứ tự liên tiếp từ L đến R lên các chiếc bình lưu niệm để gửi đi triển lãm. "
            "Chữ số hàng chục trên mỗi con dấu quy định số cánh hoa vẽ trang trí ở cổ bình "
            "(nếu chữ số hàng chục bằng 0 thì để trơn). Bạn Phương Linh được chú thợ đố tính "
            "thật nhanh tổng số cánh hoa cần vẽ trên toàn bộ lô bình từ L đến R khi số lượng "
            "lên tới hàng nghìn tỷ. Đáp án chính xác của bài toán thú vị này là bao nhiêu?"
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R (L >= 10). Tính tổng chữ số hàng chục của tất cả "
            "các số nguyên nằm trong đoạn [L, R]."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng chữ số hàng chục của mọi số từ L đến R.",
        "constraints": "10 <= L <= R <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 10 <= L <= R <= 10^5.",
            "Subtest 2 (60%): 10 <= L <= R <= 10^12.",
        ],
        "examples": [
            {
                "input": "18 23",
                "explanation": (
                    "Các số trong đoạn gồm 18, 19, 20, 21, 22 và 23 có chữ số hàng chục lần lượt là 1, 1, 2, 2, 2, 2. "
                    "Cộng sáu chữ số này lại thu được 1 + 1 + 2 + 2 + 2 + 2 = 10."
                ),
            },
            {
                "input": "95 112",
                "explanation": (
                    "Từ 95 đến 99 có năm số mang hàng chục 9 đóng góp 45; từ 100 đến 109 có hàng chục bằng 0; "
                    "từ 110 đến 112 có ba số mang hàng chục 1 đóng góp 3. Tổng cộng bằng 45 + 0 + 3 = 48."
                ),
            },
        ],
        "steps": [
            "Nhận xét chữ số hàng chục lặp lại theo chu kỳ 100 số liên tiếp: mỗi chu kỳ trọn vẹn gồm 10 nhóm từ 0 đến 9, mỗi chữ số xuất hiện đúng 10 lần nên có tổng bằng 10 x 45 = 450.",
            "Với một mốc nguyên dương M, tính tổng chữ số hàng chục từ 0 đến M dựa vào số lượng phần tử cnt = M + 1: tách số chu kỳ đủ cnt // 100 và phần dư rem = cnt % 100.",
            "Trong phần dư rem, tách tiếp số nhóm chục đủ t = rem // 10 (đóng góp 5 * t * (t - 1)) và phần lẻ rem % 10 mang chữ số hàng chục t.",
            "Áp dụng công thức cho mốc R (cnt = R + 1) trừ đi mốc L - 1 (cnt = L) để thu kết quả trong O(1).",
        ],
        "solution": (
            "# Dùng chu kỳ 100 (mỗi chu kỳ có tổng hàng chục bằng 450) để tính F(R) - F(L - 1) trong O(1)\n"
            "l, r = map(int, input().split())\n"
            "cnt_r = r + 1\n"
            "du_r = cnt_r % 100\n"
            "tr_r = du_r // 10\n"
            "tong_r = (cnt_r // 100) * 450 + 5 * tr_r * (tr_r - 1) + tr_r * (du_r % 10)\n"
            "cnt_l = l\n"
            "du_l = cnt_l % 100\n"
            "tr_l = du_l // 10\n"
            "tong_l = (cnt_l // 100) * 450 + 5 * tr_l * (tr_l - 1) + tr_l * (du_l % 10)\n"
            "print(tong_r - tong_l)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("18 23", 1),
            ("95 112", 1),
            ("10 99", 1),
            ("1234 98765", 1),
            ("100 1000000", 2),
            ("54321 987654321", 2),
            ("10 1000000000000", 2),
            ("999999999900 1000000000000", 2),
            ("123456789012 987654321098", 2),
            ("777777777777 777777777777", 2),
        ],
    },

    # 14. CS081
    {
        "id": "CS081",
        "title": "Độ dài và tổng chữ số nhị phân, tam phân",
        "filename": "NHIPHANTAMPHAN.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Ở phòng máy tính Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, các bạn đội "
            "tuyển Tin học trẻ đang tìm hiểu cách biểu diễn một số nguyên dương rất lớn N trong "
            "nhiều hệ đếm khác nhau. Thầy giáo hướng dẫn hai hệ đếm quen thuộc là hệ nhị phân "
            "(cơ số 2) và hệ tam phân (cơ số 3), đồng thời yêu cầu học sinh so sánh độ dài "
            "cùng tổng các chữ số của N ở cả hai hệ này. Khi N lớn tới 10^15, bốn thông số "
            "cần báo cáo lần lượt là những số nào?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Biểu diễn N trong hệ nhị phân (cơ số 2) và hệ tam phân (cơ số 3), "
            "rồi in ra bốn số: độ dài nhị phân, tổng chữ số nhị phân, độ dài tam phân và tổng chữ số tam phân."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra bốn số nguyên cách nhau bởi dấu cách theo đúng thứ tự yêu cầu.",
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "13",
                "explanation": (
                    "Số 13 trong hệ nhị phân là 1101 nên có độ dài 4 và tổng chữ số 1 + 1 + 0 + 1 = 3. "
                    "Trong hệ tam phân, 13 viết là 111 với độ dài 3 và tổng chữ số bằng 3, do đó in 4 3 3 3."
                ),
            },
            {
                "input": "25",
                "explanation": (
                    "Biểu diễn nhị phân của 25 là 11001 gồm 5 chữ số với tổng bằng 3. "
                    "Biểu diễn tam phân của 25 là 221 gồm 3 chữ số với tổng 2 + 2 + 1 = 5, nên kết quả là 5 3 3 5."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N.",
            "Gán m = N rồi lặp chia m cho 2 chừng nào m > 0: mỗi bước cộng m % 2 vào tổng chữ số nhị phân và tăng độ dài nhị phân thêm 1.",
            "Tiếp tục gán lại m = N và lặp chia m cho 3 chừng nào m > 0 để tính độ dài cùng tổng chữ số trong hệ tam phân.",
            "In bốn giá trị thu được trên cùng một dòng cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Đổi N sang cơ số 2 và cơ số 3 bằng vòng lặp chia lấy dư O(log N)\n"
            "n = int(input())\n"
            "m = n\n"
            "dai2 = 0\n"
            "tong2 = 0\n"
            "while m > 0:\n"
            "    tong2 += m % 2\n"
            "    dai2 += 1\n"
            "    m //= 2\n"
            "m = n\n"
            "dai3 = 0\n"
            "tong3 = 0\n"
            "while m > 0:\n"
            "    tong3 += m % 3\n"
            "    dai3 += 1\n"
            "    m //= 3\n"
            "print(dai2, tong2, dai3, tong3)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("13", 1),
            ("25", 1),
            ("10000", 1),
            ("1000000", 2),
            ("1048575", 2),
            ("4782969", 2),
            ("1000000000000", 2),
            ("562949953421311", 2),
            ("1000000000000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM XAU-KY-TU (7 bài: XK075 - XK081)
    # ------------------------------------------------------------------

    # 15. XK075
    {
        "id": "XK075",
        "title": "Đổi chỗ từng cặp ký tự liền kề",
        "filename": "DOICHOCAPKT.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Chiều thứ năm, nhóm bạn thân ở phường An Hải bày trò viết thư mật trong buổi sinh "
            "hoạt lớp. Từ một xâu ký tự S không dấu cách, các bạn đổi chỗ từng cặp ký tự đứng "
            "cạnh nhau theo thứ tự cặp (0, 1), cặp (2, 3), cặp (4, 5) cho đến hết; nếu xâu dài "
            "lẻ thì ký tự cuối cùng đứng yên tại chỗ. Mật thư bạn Khánh Linh vừa nhận được là "
            "xâu S. Sau khi hoán đổi từng cặp, xâu mới nhận được trông như thế nào?"
        ),
        "requirement": (
            "Cho xâu ký tự S không chứa dấu cách. Đổi chỗ từng cặp ký tự liền kề ở các vị trí "
            "(0, 1), (2, 3), (4, 5), ...; nếu độ dài của S là số lẻ thì giữ nguyên ký tự cuối cùng."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu ký tự S.",
        "outputDesc": "In ra xâu ký tự sau khi đổi chỗ từng cặp liền kề.",
        "constraints": "2 <= |S| <= 10^4; S chỉ gồm các chữ cái tiếng Anh viết thường.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "danang",
                "explanation": (
                    "Xâu danang có 6 ký tự chia thành ba cặp là da, na và ng. "
                    "Đổi chỗ mỗi cặp thành ad, an, gn rồi ghép lại thu được adangn."
                ),
            },
            {
                "input": "haichau",
                "explanation": (
                    "Xâu haichau gồm ba cặp đầu ha, ic, ha đổi thành ah, ci, ah và còn lẻ chữ cái u ở cuối giữ nguyên. "
                    "Xâu kết quả sau khi ghép là ahciahu."
                ),
            },
        ],
        "steps": [
            "Đọc xâu ký tự S và chuyển thành danh sách ký tự ds = list(S) để dễ hoán đổi vị trí.",
            "Duyệt chỉ số i từ 0 đến len(ds) - 2 với bước nhảy 2.",
            "Tại mỗi bước, hoán đổi hai phần tử ds[i] và ds[i + 1].",
            "Ghép danh sách ds thành xâu hoàn chỉnh rồi in ra màn hình.",
        ],
        "solution": (
            "# Chuyển xâu thành danh sách ký tự rồi hoán đổi từng cặp (i, i + 1) với bước nhảy 2\n"
            "s = input().strip()\n"
            "ds = list(s)\n"
            "for i in range(0, len(ds) - 1, 2):\n"
            "    ds[i], ds[i + 1] = ds[i + 1], ds[i]\n"
            "print(''.join(ds))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("ab", 1),
            ("danang", 1),
            ("haichau", 1),
            ("sontrahoaxuancamle", 1),
            ("abcdefghijklmnopqrstuvwxyz" * 10, 2),
            ("python" * 50 + "a", 2),
            ("tinhoctredanang" * 40, 2),
            ("abcdefg" * 100, 2),
            ("zyxwvutsrqponmlkjihgfedcba" * 35 + "k", 2),
            ("abcde" * 200, 2),
        ],
    },

    # 16. XK076
    {
        "id": "XK076",
        "title": "Đếm từ có chữ cái đầu và cuối giống nhau",
        "filename": "TUDAUCUOIGIONG.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tiết Tiếng Việt ngoại khóa tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê trở nên "
            "rộn ràng hơn khi cô giáo tổ chức trò chơi săn tìm các từ đối đầu đuôi trong đoạn "
            "văn không dấu. Một từ được chấm điểm nếu chữ cái đầu tiên và chữ cái cuối cùng của "
            "từ đó giống hệt nhau, không phân biệt chữ in hoa hay chữ in thường (những từ chỉ có "
            "một chữ cái cũng được tính). Bạn Ngọc Hân vừa chép xong một câu khá dài lên bảng. "
            "Có bao nhiêu từ trong câu của Ngọc Hân đạt tiêu chuẩn nhận sao thưởng?"
        ),
        "requirement": (
            "Cho một câu gồm các từ chỉ chứa chữ cái tiếng Anh (hoa hoặc thường), cách nhau bởi "
            "dấu cách. Đếm số lượng từ có chữ cái đầu tiên và chữ cái cuối cùng giống nhau khi "
            "không phân biệt chữ hoa và chữ thường."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa câu văn S.",
        "outputDesc": "In ra một số nguyên là số lượng từ thỏa mãn điều kiện.",
        "constraints": "1 <= |S| <= 10^5; các từ chỉ gồm chữ cái tiếng Anh a-z và A-Z.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "Oto cho cuc mam di cho",
                "explanation": (
                    "Đưa các từ về chữ thường ta thấy oto bắt đầu và kết thúc bằng o, cuc cùng chữ c và mam cùng chữ m. "
                    "Ba từ còn lại không khớp đầu cuối nên tổng số từ thỏa mãn là 3."
                ),
            },
            {
                "input": "Em gap tat ca cac ban",
                "explanation": (
                    "Trong sáu từ của câu chỉ có hai từ tat (đều có chữ t ở hai đầu) và cac (đều có chữ c ở hai đầu) hợp lệ. "
                    "Bốn từ còn lại khác chữ cái đầu và cuối nên tổng cộng có 2 từ đạt chuẩn."
                ),
            },
        ],
        "steps": [
            "Đọc câu S và tách thành danh sách các từ bằng phương thức split().",
            "Khởi tạo biến đếm dem = 0.",
            "Duyệt từng từ w trong danh sách: chuyển w về chữ thường rồi kiểm tra w[0] == w[-1]; nếu đúng thì tăng dem thêm 1.",
            "In ra giá trị dem sau khi duyệt hết tất cả các từ.",
        ],
        "solution": (
            "# Tách câu thành các từ rồi đếm số từ có ký tự đầu và cuối trùng nhau (không phân biệt hoa thường)\n"
            "cac_tu = input().split()\n"
            "dem = 0\n"
            "for tu in cac_tu:\n"
            "    t = tu.lower()\n"
            "    if t[0] == t[-1]:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("Oto cho cuc mam di cho", 1),
            ("Em gap tat ca cac ban", 1),
            ("A o E u I", 1),
            ("Ha Noi Da Nang Hue", 1),
            (" ".join(["Anna", "hoc", "toan", "cuc", "vui", "o", "truong"] * 40), 2),
            (" ".join(["Radar", "Level", "Noon", "Python", "Code"] * 60), 2),
            (" ".join(["Mam", "Tat", "Cac", "Non", "Xanh", "Do", "Tim"] * 80), 2),
            (" ".join(["a", "Bb", "cDc", "ab", "cd", "ef"] * 100), 2),
            (" ".join(["DaNang", "HaiChau", "SonTra", "OTo", "Cuc"] * 120), 2),
            (" ".join(["Xa", "Gan", "Tren", "Duoi", "Pop", "Dad", "Mom"] * 150), 2),
        ],
    },

    # 17. XK077
    {
        "id": "XK077",
        "title": "Kiểm tra xâu ghép đôi hai nửa giống nhau",
        "filename": "XAUDOI_TT.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho hội trại thiếu nhi bên bãi biển Mỹ Khê thuộc phường Sơn Trà, "
            "chi đội lớp Năm C in băng rôn cổ động gồm các họa tiết chữ cái thường nối dài "
            "thành một xâu S. Để băng rôn treo cân xứng từ giữa cổng trại sang hai bên cột, "
            "bạn đội trưởng muốn kiểm tra xem S có phải được tạo bằng cách lặp lại nguyên vẹn "
            "một mẫu xâu T đúng hai lần liên tiếp hay không (nghĩa là S bằng T ghép với T). "
            "Xâu họa tiết S trên bản thiết kế có đạt tiêu chuẩn ghép đôi này không?"
        ),
        "requirement": (
            "Cho xâu ký tự S gồm các chữ cái tiếng Anh viết thường. Kiểm tra xem có tồn tại "
            "xâu T sao cho S = T + T hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S.",
        "outputDesc": "In ra YES nếu S là xâu ghép đôi của hai nửa giống hệt nhau, ngược lại in ra NO.",
        "constraints": "2 <= |S| <= 10^5; S chỉ gồm các chữ cái thường a-z.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abcabc",
                "explanation": (
                    "Xâu abcabc có độ dài 6 là số chẵn; nửa đầu là abc và nửa sau cũng là abc. "
                    "Hai nửa giống hệt nhau nên đáp án là YES."
                ),
            },
            {
                "input": "ababa",
                "explanation": (
                    "Xâu ababa có độ dài 5 là số lẻ nên không thể chia đôi thành hai phần bằng nhau. "
                    "Do đó màn hình in NO."
                ),
            },
        ],
        "steps": [
            "Đọc xâu ký tự S và lấy độ dài n = len(S).",
            "Kiểm tra n có chia hết cho 2 không; nếu n lẻ thì chắc chắn không thể viết thành T + T.",
            "Nếu n chẵn, cắt nửa đầu S[:n // 2] và so sánh trực tiếp với nửa sau S[n // 2:].",
            "In YES nếu hai nửa trùng khớp hoàn toàn, ngược lại in NO.",
        ],
        "solution": (
            "# Xâu S có dạng T + T khi độ dài chẵn và nửa đầu bằng đúng nửa sau\n"
            "s = input().strip()\n"
            "n = len(s)\n"
            "if n % 2 == 0 and s[:n // 2] == s[n // 2:]:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("aa", 1),
            ("abcabc", 1),
            ("ababa", 1),
            ("danangdananh", 1),
            ("tinhoctre" * 100, 2),
            ("abcdefghij" * 50 + "abcdefghik" * 50, 2),
            ("xyzw" * 150 + "xyzw" * 150, 2),
            ("a" * 1001, 2),
            ("qwertyuiop" * 80 + "qwertyuiop" * 80, 2),
            ("mnbvcxz" * 70 + "a" + "mnbvcxz" * 70 + "b", 2),
        ],
    },

    # 18. XK078
    {
        "id": "XK078",
        "title": "Giải mã từ dịch vòng theo độ dài",
        "filename": "GIAIMADOTUVONG.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Nhân dịp kỷ niệm ngày thành lập Đội ở phường Cẩm Lệ, liên đội tổ chức trò chơi "
            "truy tìm kho báu với một tờ giấy mật thư gồm nhiều từ chữ cái thường cách nhau "
            "bởi dấu cách. Theo gợi ý của anh tổng phụ trách, người viết đã mã hóa mỗi từ có "
            "độ dài L bằng cách đẩy từng chữ cái trong từ đó tiến lên L bước trên vòng tròn "
            "bảng chữ cái a đến z. Để đọc lại thông điệp gốc, các đội phải dịch lùi mỗi chữ cái "
            "trong từng từ đúng L % 26 bước. Thông điệp gốc sau khi giải mã là câu gì?"
        ),
        "requirement": (
            "Cho câu gồm các từ chỉ chứa chữ cái thường a-z cách nhau bởi một dấu cách. "
            "Giải mã từng từ có độ dài L bằng cách dịch lùi mỗi chữ cái trong từ đó đi L % 26 "
            "bước theo vòng tròn bảng chữ cái tiếng Anh."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa câu đã mã hóa S.",
        "outputDesc": "In ra câu gốc sau khi giải mã, các từ cách nhau một dấu cách.",
        "constraints": "1 <= |S| <= 10^4; S chỉ gồm các chữ cái thường a-z và dấu cách đơn.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "krf wrw",
                "explanation": (
                    "Từ krf có độ dài 3 nên dịch lùi mỗi chữ cái 3 bước được hoc; từ wrw cũng dài 3 dịch lùi 3 bước thành tot. "
                    "Ghép hai từ lại thu được câu giải mã hoc tot."
                ),
            },
            {
                "input": "cp bhq",
                "explanation": (
                    "Từ cp dài 2 nên dịch lùi 2 bước ra an. "
                    "Từ bhq dài 3 dịch lùi 3 bước theo vòng tròn (chữ b lùi 3 bước vòng về y) thành yen, nên đáp án là an yen."
                ),
            },
        ],
        "steps": [
            "Đọc câu S và tách thành danh sách các từ bằng split().",
            "Với mỗi từ, tính độ dịch lùi buoc = len(tu) % 26.",
            "Duyệt từng chữ cái ch trong từ, đổi sang chỉ số 0..25 bằng ord(ch) - 97, trừ buoc rồi lấy phần dư chia 26 và đổi ngược về ký tự bằng chr().",
            "Ghép các từ đã giải mã bằng dấu cách đơn rồi in ra màn hình.",
        ],
        "solution": (
            "# Giải mã từng từ bằng cách dịch lùi mỗi chữ cái đi (độ dài từ % 26) bước trên vòng a..z\n"
            "cac_tu = input().split()\n"
            "kq_tu = []\n"
            "for tu in cac_tu:\n"
            "    buoc = len(tu) % 26\n"
            "    moi = []\n"
            "    for ch in tu:\n"
            "        vi_tri = (ord(ch) - 97 - buoc) % 26\n"
            "        moi.append(chr(vi_tri + 97))\n"
            "    kq_tu.append(''.join(moi))\n"
            "print(' '.join(kq_tu))"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("krf wrw", 1),
            ("cp bhq", 1),
            ("a", 1),
            ("fc rerk", 1),
            (" ".join(["krf", "wrw", "cp", "bhq"] * 40), 2),
            ("abcdefghijklmnopqrstuvwxyz" + " " + "bcdefghijklmnopqrstuvwxyza", 2),
            (" ".join(["aaaa", "bbbbbb", "ccccccccc", "z"] * 60), 2),
            ("a" * 27 + " " + "z" * 53 + " " + "m" * 26, 2),
            (" ".join(["xinchao", "danang", "tinhoctre", "vuive"] * 50), 2),
            (" ".join(["abc", "defg", "hijkl", "mnopqr"] * 80), 2),
        ],
    },

    # 19. XK079
    {
        "id": "XK079",
        "title": "Thống kê độ dài từ phổ biến nhất",
        "filename": "THONGKEDODAITU.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Nhóm biên tập báo tường của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê "
            "muốn phân tích độ ngắn dài các từ trong bài cảm nghĩ về thành phố bên sông Hàn. "
            "Cô giáo hướng dẫn các em đếm xem trong bài viết có bao nhiêu loại độ dài từ khác "
            "nhau và tìm xem độ dài từ nào xuất hiện nhiều lần nhất (nếu nhiều độ dài có cùng "
            "số lần xuất hiện cao nhất thì ưu tiên chọn độ dài nhỏ hơn). Bảng thống kê hai dòng "
            "của nhóm biên tập sẽ cho ra các số liệu nào?"
        ),
        "requirement": (
            "Cho một câu gồm N từ cách nhau bởi dấu cách. Dòng 1 in số lượng độ dài từ phân biệt "
            "xuất hiện trong câu; dòng 2 in độ dài xuất hiện nhiều nhất (bằng nhau chọn độ dài nhỏ hơn) "
            "và số lượng từ có độ dài đó."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa câu gồm N từ cách nhau bởi dấu cách.",
        "outputDesc": (
            "Dòng 1 in số lượng độ dài từ phân biệt.\n"
            "Dòng 2 in hai số nguyên: độ dài phổ biến nhất và số từ có độ dài đó."
        ),
        "constraints": "2 <= N <= 10^4; các từ chỉ gồm chữ cái tiếng Anh không dấu.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50.",
            "Subtest 2 (60%): 2 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "em yeu thanh pho da nang",
                "explanation": (
                    "Sáu từ có độ dài lần lượt là 2, 3, 5, 3, 2, 4 nên có 4 độ dài phân biệt là 2, 3, 4 và 5. "
                    "Độ dài 2 và 3 cùng xuất hiện nhiều nhất 2 lần; chọn độ dài nhỏ hơn là 2 nên dòng hai in 2 2."
                ),
            },
            {
                "input": "cau rong phun lua vao toi thu bay",
                "explanation": (
                    "Các từ trong câu chỉ có hai độ dài phân biệt là 3 và 4, vì vậy dòng đầu in 2. "
                    "Độ dài 3 xuất hiện 6 lần còn độ dài 4 xuất hiện 2 lần nên dòng hai in 3 6."
                ),
            },
        ],
        "steps": [
            "Đọc câu đầu vào và tách thành danh sách các từ bằng split().",
            "Dùng từ điển dem lưu tần suất xuất hiện của từng độ dài từ len(tu).",
            "Số lượng độ dài từ phân biệt chính là len(dem).",
            "Duyệt các cặp (do_dai, so_luong) trong dem để tìm độ dài có so_luong lớn nhất (nếu bằng nhau chọn do_dai nhỏ hơn), rồi in hai dòng kết quả.",
        ],
        "solution": (
            "# Đếm tần suất độ dài từ bằng từ điển rồi chọn độ dài phổ biến nhất (ưu tiên nhỏ hơn khi hòa)\n"
            "cac_tu = input().split()\n"
            "dem = {}\n"
            "for tu in cac_tu:\n"
            "    d = len(tu)\n"
            "    dem[d] = dem.get(d, 0) + 1\n"
            "best_dai = -1\n"
            "best_so = -1\n"
            "for d in dem:\n"
            "    so = dem[d]\n"
            "    if so > best_so or (so == best_so and d < best_dai):\n"
            "        best_so = so\n"
            "        best_dai = d\n"
            "print(len(dem))\n"
            "print(best_dai, best_so)"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("em yeu thanh pho da nang", 1),
            ("cau rong phun lua vao toi thu bay", 1),
            ("mot hai ba bon nam", 1),
            ("a bb ccc dddd ee fff", 1),
            (" ".join(["song", "han", "xanh", "biec", "em", "yeu", "da", "nang"] * 30), 2),
            (" ".join(["a", "ab", "abc", "abcd", "abcde"] * 60), 2),
            (" ".join(["python", "code", "vui", "hoc", "hay", "toan"] * 80), 2),
            (" ".join(["bb", "aa", "ccc", "ddd", "eeee"] * 100), 2),
            (" ".join(["tinhoctre", "banga", "danang", "hocsinh", "tieuhoc"] * 120), 2),
            (" ".join(["x", "yy", "zzz", "wwww", "yy", "zzz", "wwww"] * 140), 2),
        ],
    },

    # 20. XK080
    {
        "id": "XK080",
        "title": "Đoạn ký tự không giảm dài nhất",
        "filename": "DOANKTTANGDAN.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại thư viện thiếu nhi gần cầu Rồng ở phường Hải Châu, bạn Minh Quân luyện "
            "gõ phím bằng cách nhập nhanh một xâu S toàn chữ cái tiếng Anh viết thường. "
            "Quân muốn kiểm tra độ mượt của dãy phím mình gõ bằng cách tìm đoạn ký tự liên tiếp "
            "dài nhất trong S mà các chữ cái sắp theo thứ tự không giảm trong bảng chữ cái "
            "(ký tự đứng sau lớn hơn hoặc bằng ký tự ngay trước nó). Với xâu S có thể dài đến "
            "trăm nghìn chữ cái, độ dài đoạn không giảm lớn nhất là bao nhiêu?"
        ),
        "requirement": (
            "Cho xâu ký tự S gồm các chữ cái tiếng Anh viết thường. Tìm độ dài đoạn con liên tiếp "
            "dài nhất trong S thỏa mãn mọi ký tự đứng sau đều lớn hơn hoặc bằng ký tự đứng liền trước."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu ký tự S.",
        "outputDesc": "In ra một số nguyên là độ dài đoạn ký tự không giảm liên tiếp dài nhất.",
        "constraints": "2 <= |S| <= 10^5; S chỉ gồm các chữ cái thường a-z.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abczdefgh",
                "explanation": (
                    "Xâu tách thành hai đoạn không giảm liên tiếp là abcz dài 4 và defgh dài 5. "
                    "Đoạn dài nhất là defgh nên đáp án là 5."
                ),
            },
            {
                "input": "zyxabbc",
                "explanation": (
                    "Ba ký tự đầu z, y, x giảm dần liên tiếp nên mỗi đoạn chỉ dài 1. "
                    "Bốn ký tự cuối abbc thỏa mãn a <= b <= b <= c tạo thành đoạn không giảm dài nhất có độ dài bằng 4."
                ),
            },
        ],
        "steps": [
            "Đọc xâu ký tự S và khởi tạo độ dài đoạn hiện tại hien_tai = 1, kết quả tốt nhất kq = 1.",
            "Duyệt chỉ số i từ 1 đến len(S) - 1: nếu S[i] >= S[i - 1] thì tăng hien_tai thêm 1, ngược lại đặt lại hien_tai = 1.",
            "Ở mỗi bước, nếu hien_tai lớn hơn kq thì cập nhật kq = hien_tai.",
            "Kết thúc vòng lặp, in ra giá trị kq.",
        ],
        "solution": (
            "# Duyệt một lượt O(N) để đo độ dài đoạn con liên tiếp không giảm dài nhất\n"
            "s = input().strip()\n"
            "hien_tai = 1\n"
            "kq = 1\n"
            "for i in range(1, len(s)):\n"
            "    if s[i] >= s[i - 1]:\n"
            "        hien_tai += 1\n"
            "        if hien_tai > kq:\n"
            "            kq = hien_tai\n"
            "    else:\n"
            "        hien_tai = 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abczdefgh", 1),
            ("zyxabbc", 1),
            ("fedcba", 1),
            ("aaaaabbbbbccccc", 1),
            ("zyxwvutsrqponmlkjihgfedcba" * 20, 2),
            ("abcdefghijklmnopqrstuvwxyz" * 25, 2),
            ("z" * 100 + "a" * 300 + "b" * 200 + "a" * 150, 2),
            ("abcde" * 80 + "aabbccddeeffgg" + "dcba" * 50, 2),
            ("m" * 1200, 2),
            ("cba" * 200 + "aaabbbcccdddeeefffggghhh" + "zyx" * 200, 2),
        ],
    },

    # 21. XK081
    {
        "id": "XK081",
        "title": "Xóa K ký tự để được xâu nhỏ nhất",
        "filename": "XOAKKYTUMIN.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong vòng chung kết trò chơi xếp chữ của các trường tiểu học tại phường Hòa Xuân, "
            "mỗi đội nhận một bảng chữ cái ghép sẵn thành xâu S dài và được phép rút bỏ đúng K "
            "ô chữ cái bất kỳ mà không làm xáo trộn thứ tự các ô còn lại. Ban giám khảo sẽ chấm "
            "giải nhất cho đội tạo ra xâu kết quả đứng sớm nhất theo thứ tự từ điển. "
            "Đội của bạn Gia Khánh đang nắm xâu S cùng số lượt xóa K. Xâu nhỏ nhất theo thứ tự "
            "từ điển mà đội Gia Khánh có thể tạo thành là xâu nào?"
        ),
        "requirement": (
            "Cho xâu ký tự S gồm các chữ cái tiếng Anh viết thường và số nguyên dương K (K < |S|). "
            "Xóa đúng K ký tự khỏi S (giữ nguyên thứ tự các ký tự còn lại) để thu được xâu có thứ tự "
            "từ điển nhỏ nhất."
        ),
        "inputDesc": (
            "Dòng 1 chứa xâu ký tự S.\n"
            "Dòng 2 chứa số nguyên dương K."
        ),
        "outputDesc": "In ra xâu ký tự nhỏ nhất theo thứ tự từ điển sau khi xóa đúng K ký tự.",
        "constraints": "1 <= K < |S| <= 10^5; S chỉ gồm các chữ cái thường a-z.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K < |S| <= 200.",
            "Subtest 2 (60%): 1 <= K < |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "dcabef\n2",
                "explanation": (
                    "Để ký tự đứng đầu nhỏ nhất có thể, ta xóa hai chữ cái d và c ở đầu xâu dcabef. "
                    "Bốn ký tự giữ nguyên thứ tự còn lại tạo thành xâu abef là nhỏ nhất theo thứ tự từ điển."
                ),
            },
            {
                "input": "cbacda\n3",
                "explanation": (
                    "Lần lượt bỏ chữ c và b đứng trước chữ a đầu tiên, rồi bỏ tiếp chữ d đứng trước chữ a cuối cùng. "
                    "Ba ký tự còn lại ghép thành aca là kết quả nhỏ nhất có thể."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và số nguyên K; khởi tạo ngăn xếp rỗng st cùng biến con = K lưu số lượt xóa còn lại.",
            "Duyệt từng ký tự ch trong S: chừng nào con > 0, ngăn xếp không rỗng và ký tự đỉnh st[-1] lớn hơn ch thì lấy st[-1] ra khỏi ngăn xếp và giảm con đi 1.",
            "Đẩy ch vào đỉnh ngăn xếp st.",
            "Sau khi duyệt hết S, nếu con vẫn lớn hơn 0 thì cắt bỏ đúng con ký tự ở cuối st, rồi ghép các phần tử trong st để in kết quả.",
        ],
        "solution": (
            "# Dùng ngăn xếp đơn điệu tăng O(N) để xóa K ký tự sao cho xâu còn lại nhỏ nhất từ điển\n"
            "s = input().strip()\n"
            "k = int(input())\n"
            "st = []\n"
            "con = k\n"
            "for ch in s:\n"
            "    while con > 0 and st and st[-1] > ch:\n"
            "        st.pop()\n"
            "        con -= 1\n"
            "    st.append(ch)\n"
            "if con > 0:\n"
            "    st = st[:-con]\n"
            "print(''.join(st))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("dcabef\n2", 1),
            ("cbacda\n3", 1),
            ("abcde\n2", 1),
            ("bbba\n2", 1),
            ("zyxwvutsrqponmlkjihgfedcba" * 20 + "\n250", 2),
            ("abcdefghijklmnopqrstuvwxyz" * 20 + "\n100", 2),
            ("dacb" * 150 + "\n300", 2),
            ("z" * 400 + "a" + "z" * 400 + "\n400", 2),
            ("bcdefg" * 100 + "a" + "bcdefg" * 50 + "\n600", 2),
            ("edcba" * 200 + "\n999", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM DANH-SACH (7 bài: DL075 - DL081)
    # ------------------------------------------------------------------

    # 22. DL075
    {
        "id": "DL075",
        "title": "Đếm phần tử lớn hơn trung bình hai phần tử kề",
        "filename": "VUOTTRUNGBINHKE.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Suốt N ngày mùa hè vừa qua, câu lạc bộ Khí tượng nhỏ tại xã Hòa Vang đo lượng "
            "mưa mỗi ngày (tính bằng mi-li-mét) và ghi thành một dãy N số nguyên dương. "
            "Thầy phụ trách gọi một ngày nằm ở giữa dãy (không phải ngày đầu và ngày cuối) là "
            "ngày mưa nổi bật nếu lượng mưa hôm đó lớn hơn hẳn trung bình cộng lượng mưa của "
            "ngày ngay trước và ngày ngay sau nó. Nhóm bạn muốn thống kê lại toàn bộ sổ ghi chép. "
            "Trong N ngày theo dõi có tất cả bao nhiêu ngày mưa nổi bật?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Đếm số vị trí ở giữa "
            "(2 <= i <= N - 1) thỏa mãn a_i lớn hơn chặt trung bình cộng của a_{i-1} và a_{i+1}, "
            "tức là 2 * a_i > a_{i-1} + a_{i+1}."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N.\n"
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số phần tử ở giữa lớn hơn trung bình cộng hai phần tử kề nó.",
        "constraints": "3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n2 6 4 9 5",
                "explanation": (
                    "Xét ba vị trí ở giữa: số 6 có trung bình hai số kề là (2 + 4) / 2 = 3 (thỏa mãn); "
                    "số 4 nhỏ hơn (6 + 9) / 2 = 7.5; số 9 lớn hơn (4 + 5) / 2 = 4.5 (thỏa mãn). Có 2 phần tử đạt yêu cầu."
                ),
            },
            {
                "input": "7\n1 5 2 8 3 9 2",
                "explanation": (
                    "Các phần tử 5 (với hai số kề 1, 2), 8 (với 2, 3) và 9 (với 3, 2) đều lớn hơn hẳn trung bình cộng hai bên. "
                    "Hai phần tử còn lại là 2 và 3 đều nhỏ hơn trung bình hai bên, nên tổng cộng có 3 vị trí."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và danh sách N phần tử a.",
            "Khởi tạo biến đếm dem = 0 và duyệt chỉ số i từ 1 đến N - 2.",
            "Dùng phép so sánh nguyên 2 * a[i] > a[i - 1] + a[i + 1] để tránh sai số số thực; nếu đúng thì tăng dem thêm 1.",
            "Sau vòng lặp, in ra giá trị dem.",
        ],
        "solution": (
            "# Kiểm tra từng phần tử ở giữa bằng bất đẳng thức nguyên 2 * a[i] > a[i-1] + a[i+1]\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = 0\n"
            "for i in range(1, n - 1):\n"
            "    if 2 * a[i] > a[i - 1] + a[i + 1]:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n2 6 4 9 5", 1),
            ("7\n1 5 2 8 3 9 2", 1),
            ("4\n10 20 30 40", 1),
            ("6\n5 5 5 5 5 5", 1),
            ("300\n" + " ".join(str(100000 if i % 2 == 1 else 1) for i in range(300)), 2),
            ("400\n" + " ".join(str((i * 37) % 1000 + 1) for i in range(400)), 2),
            ("500\n" + " ".join(str(1000000 - (i % 5) * 10000) for i in range(500)), 2),
            ("600\n" + " ".join(str(i + 1) for i in range(600)), 2),
            ("800\n" + " ".join(str((i * i) % 999983 + 1) for i in range(800)), 2),
            ("1000\n" + " ".join(str(999999 if i % 3 == 1 else 500000) for i in range(1000)), 2),
        ],
    },

    # 23. DL076
    {
        "id": "DL076",
        "title": "Đếm phần tử chia hết cho 2, cho 3 và cho 6",
        "filename": "DEMCHIA236.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, hợp tác xã nông sản sạch tại xã Hòa Tiến đóng gói N khay dâu tây "
            "với số quả trên mỗi khay lần lượt là a_1, a_2, ..., a_N. Để phân phối vào các hộp "
            "quà mini, cô phụ trách cần đếm xem có bao nhiêu khay chia đều được thành các cặp "
            "2 quả, bao nhiêu khay chia đều được thành từng bộ 3 quả và bao nhiêu khay chia đều "
            "được cho cả 2 lẫn 3 quả (tức chia hết cho 6). Ba con số thống kê mà cô phụ trách "
            "nhận được là những giá trị nào?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương. Đếm và in ra ba số: số phần tử chia hết cho 2, "
            "số phần tử chia hết cho 3 và số phần tử chia hết cho cả 2 và 3."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N.\n"
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra ba số nguyên cách nhau bởi dấu cách tương ứng với ba lượng đếm cần tìm.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "6\n2 3 6 9 12 7",
                "explanation": (
                    "Trong sáu số đã cho có 3 số chia hết cho 2 (2, 6, 12), 4 số chia hết cho 3 (3, 6, 9, 12) "
                    "và 2 số chia hết cho cả 2 và 3 là 6, 12. Do đó màn hình in 3 4 2."
                ),
            },
            {
                "input": "5\n4 6 10 15 18",
                "explanation": (
                    "Các số chia hết cho 2 gồm 4, 6, 10, 18 (4 số) và các số chia hết cho 3 gồm 6, 15, 18 (3 số). "
                    "Riêng 6 và 18 chia hết cho cả 2 lẫn 3 (2 số), tạo thành bộ đáp án 4 3 2."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và danh sách N số a.",
            "Khởi tạo ba biến đếm d2 = 0, d3 = 0, d6 = 0.",
            "Duyệt từng phần tử x trong a: nếu x % 2 == 0 thì tăng d2; nếu x % 3 == 0 thì tăng d3; nếu x % 6 == 0 thì tăng d6.",
            "In ba số d2, d3, d6 trên cùng một dòng cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Duyệt một lượt dãy số để đếm các phần tử chia hết cho 2, cho 3 và cho 6\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "d2 = 0\n"
            "d3 = 0\n"
            "d6 = 0\n"
            "for x in a:\n"
            "    if x % 2 == 0:\n"
            "        d2 += 1\n"
            "    if x % 3 == 0:\n"
            "        d3 += 1\n"
            "    if x % 6 == 0:\n"
            "        d6 += 1\n"
            "print(d2, d3, d6)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n2 3 6 9 12 7", 1),
            ("5\n4 6 10 15 18", 1),
            ("4\n1 5 7 11", 1),
            ("6\n6 12 18 24 30 36", 1),
            ("300\n" + " ".join(str(i + 1) for i in range(300)), 2),
            ("400\n" + " ".join(str(6 * (i + 1)) for i in range(400)), 2),
            ("500\n" + " ".join(str(2 * i + 1) for i in range(500)), 2),
            ("600\n" + " ".join(str(999000 + i) for i in range(600)), 2),
            ("800\n" + " ".join(str((i * 7 + 3) % 1000000 + 1) for i in range(800)), 2),
            ("1000\n" + " ".join(str(1000000 - i) for i in range(1000)), 2),
        ],
    },

    # 24. DL077
    {
        "id": "DL077",
        "title": "Phần tử gần nhất bên trái nhỏ hơn",
        "filename": "NHOHONBENTRAI.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong tiết Thể dục tại sân trường ở phường Ngũ Hành Sơn, N học sinh đứng thành "
            "một hàng ngang từ trái sang phải với chiều cao đo được lần lượt là a_1, a_2, ..., a_N. "
            "Khi cả hàng cùng quay mặt sang trái, mỗi bạn muốn tìm bạn đứng gần mình nhất ở phía "
            "bên trái nhưng có chiều cao thấp hơn hẳn mình (nếu phía bên trái không có ai thấp hơn "
            "thì ghi số 0). Danh sách chiều cao tương ứng mà N bạn học sinh ghi nhận được là gì?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Với mỗi vị trí i từ 1 đến N, tìm "
            "giá trị của phần tử gần nhất đứng bên trái i và nhỏ hơn chặt a_i; nếu không có thì ghi 0."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N.\n"
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra N số nguyên cách nhau bởi dấu cách là kết quả tương ứng với từng vị trí.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n4 5 2 10 8",
                "explanation": (
                    "Bên trái số 4 không có phần tử nào nên ghi 0; bên trái số 5 có số 4 nhỏ hơn; "
                    "bên trái số 2 không có số nào nhỏ hơn nên ghi 0; cả hai số 10 và 8 đều có số 2 là phần tử nhỏ hơn gần nhất bên trái. "
                    "Dãy kết quả là 0 4 0 2 2."
                ),
            },
            {
                "input": "6\n3 7 7 5 1 6",
                "explanation": (
                    "Số 3 đầu dãy và số 1 ở vị trí năm đều không có số nhỏ hơn bên trái nên ghi 0. "
                    "Ba số 7, 7, 5 cùng gặp số 3 nhỏ hơn gần nhất bên trái, còn số 6 gặp ngay số 1, tạo thành dãy 0 3 3 3 0 1."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và danh sách a; khởi tạo ngăn xếp đơn điệu tăng st rỗng cùng danh sách kq.",
            "Duyệt từng giá trị x trong a từ trái sang phải.",
            "Chừng nào ngăn xếp st còn phần tử và đỉnh st[-1] >= x thì loại bỏ st[-1] vì nó không thể nhỏ hơn chặt x hay các phần tử lớn hơn sau này.",
            "Nếu st không rỗng thì ghi nhận st[-1], ngược lại ghi '0', sau đó đẩy x vào st; cuối cùng in các kết quả cách nhau dấu cách.",
        ],
        "solution": (
            "# Dùng ngăn xếp đơn điệu tăng O(N) tìm phần tử gần nhất bên trái nhỏ hơn chặt a[i]\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "st = []\n"
            "kq = []\n"
            "for x in a:\n"
            "    while st and st[-1] >= x:\n"
            "        st.pop()\n"
            "    if st:\n"
            "        kq.append(str(st[-1]))\n"
            "    else:\n"
            "        kq.append('0')\n"
            "    st.append(x)\n"
            "print(' '.join(kq))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n4 5 2 10 8", 1),
            ("6\n3 7 7 5 1 6", 1),
            ("5\n9 8 7 6 5", 1),
            ("5\n1 2 3 4 5", 1),
            ("250\n" + " ".join(str((i * 19 + 5) % 500 + 1) for i in range(250)), 2),
            ("350\n" + " ".join(str(1000000 - i * 10) for i in range(350)), 2),
            ("450\n" + " ".join(str(i * 100 + 1) for i in range(450)), 2),
            ("550\n" + " ".join(str(1000000 if i % 2 == 0 else 500000 - i) for i in range(550)), 2),
            ("700\n" + " ".join(str((i * i * 3 + 7) % 1000000 + 1) for i in range(700)), 2),
            ("900\n" + " ".join(str((i % 15) * 1000 + 10) for i in range(900)), 2),
        ],
    },

    # 25. DL078
    {
        "id": "DL078",
        "title": "Đoạn con xen kẽ chẵn lẻ dài nhất",
        "filename": "DOANXENKECL.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên con đường ven biển đẹp mắt thuộc phường Sơn Trà, ban tổ chức lễ hội treo "
            "một hàng dài gồm N chiếc đèn lồng ghi số nguyên dương a_1, a_2, ..., a_N. Đèn mang "
            "số chẵn tỏa ánh sáng xanh dịu còn đèn mang số lẻ rực sắc vàng ấm. Bạn Thanh Trúc "
            "rất thích ngắm những dãy đèn liên tiếp đổi màu xanh vàng xen kẽ đều đặn mà không có "
            "hai chiếc đèn kề nhau nào trùng màu. Đoạn đèn lồng xen kẽ chẵn lẻ dài nhất trên "
            "hàng đèn đó gồm bao nhiêu chiếc?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Tìm độ dài đoạn con liên tiếp "
            "dài nhất sao cho hai phần tử kề nhau bất kỳ trong đoạn luôn có tính chẵn lẻ khác nhau."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N.\n"
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là độ dài đoạn con liên tiếp xen kẽ chẵn lẻ dài nhất.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "6\n2 5 8 7 3 4",
                "explanation": (
                    "Bốn số đầu 2, 5, 8, 7 có tính chẵn lẻ lần lượt là chẵn, lẻ, chẵn, lẻ tạo đoạn xen kẽ dài 4. "
                    "Sau đó 7 và 3 đều lẻ nên đoạn mới chỉ dài 2 gồm 3, 4; do đó kết quả là 4."
                ),
            },
            {
                "input": "7\n1 3 4 7 2 9 6",
                "explanation": (
                    "Hai số đầu 1 và 3 cùng lẻ nên đoạn xen kẽ bắt đầu từ số 3 trở đi gồm 3, 4, 7, 2, 9, 6. "
                    "Đoạn này có độ dài 6 và là đoạn xen kẽ chẵn lẻ dài nhất."
                ),
            },
        ],
        "steps": [
            "Đọc số N và danh sách a; khởi tạo độ dài đoạn xen kẽ hiện tại dai = 1 và kết quả kq = 1.",
            "Duyệt chỉ số i từ 1 đến N - 1 và so sánh tính chẵn lẻ a[i] % 2 với a[i - 1] % 2.",
            "Nếu hai số khác tính chẵn lẻ thì tăng dai thêm 1 và cập nhật kq; ngược lại đặt lại dai = 1.",
            "Sau khi duyệt hết mảng, in ra giá trị kq.",
        ],
        "solution": (
            "# Duyệt một lượt O(N) đo độ dài đoạn con liên tiếp có các phần tử liền kề khác tính chẵn lẻ\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dai = 1\n"
            "kq = 1\n"
            "for i in range(1, n):\n"
            "    if (a[i] + a[i - 1]) % 2 == 1:\n"
            "        dai += 1\n"
            "        if dai > kq:\n"
            "            kq = dai\n"
            "    else:\n"
            "        dai = 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n2 5 8 7 3 4", 1),
            ("7\n1 3 4 7 2 9 6", 1),
            ("5\n2 4 6 8 10", 1),
            ("6\n1 2 3 4 5 6", 1),
            ("300\n" + " ".join(str(i + 1) for i in range(300)), 2),
            ("400\n" + " ".join(str(2 * (i + 1)) for i in range(400)), 2),
            ("500\n" + " ".join(str(100000 + i if i < 250 else 200000 + 2 * i) for i in range(500)), 2),
            ("600\n" + " ".join(str((i // 10) % 2 + i) for i in range(600)), 2),
            ("800\n" + " ".join(str(999999 - (i % 2) if i % 40 != 0 else 888888) for i in range(800)), 2),
            ("1000\n" + " ".join(str(500000 + i + (i // 125)) for i in range(1000)), 2),
        ],
    },

    # 26. DL079
    {
        "id": "DL079",
        "title": "Đếm đoạn con toàn số chẵn độ dài từ K",
        "filename": "DOANCHANDAIK.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hội khuyến học xã Bà Nà ghi lại số lượt đọc sách trong N ngày liên tiếp tại "
            "thư viện cộng đồng thành dãy N số nguyên dương rất lớn. Ban quản lý gọi một chuỗi "
            "ngày liên tiếp là đợt đọc đều đẹp nếu chuỗi đó kéo dài ít nhất K ngày và số lượt "
            "đọc của mỗi ngày trong chuỗi đều là số chẵn. Cô thủ thư muốn đếm tất cả các chuỗi "
            "ngày liên tiếp thỏa mãn tiêu chuẩn này để đưa vào báo cáo tổng kết năm. "
            "Tổng số đợt đọc đều đẹp trong bảng số liệu N ngày là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương và số nguyên dương K. Đếm số lượng đoạn con liên tiếp "
            "có độ dài lớn hơn hoặc bằng K sao cho mọi phần tử trong đoạn đều là số chẵn."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương N và K cách nhau bởi dấu cách.\n"
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số đoạn con liên tiếp toàn số chẵn có độ dài từ K trở lên.",
        "constraints": "1 <= K <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "7 2\n2 4 6 5 8 10 3",
                "explanation": (
                    "Dãy có hai cụm toàn số chẵn là [2, 4, 6] và [8, 10]. "
                    "Cụm [2, 4, 6] tạo ra 3 đoạn dài từ 2 trở lên là [2, 4], [4, 6], [2, 4, 6], còn [8, 10] tạo thêm 1 đoạn nên tổng cộng có 4 đoạn."
                ),
            },
            {
                "input": "6 3\n4 8 2 6 1 12",
                "explanation": (
                    "Cụm chẵn đầu tiên [4, 8, 2, 6] dài 4 cho hai đoạn độ dài 3 và một đoạn độ dài 4 là 3 đoạn hợp lệ. "
                    "Phần tử chẵn cuối cùng [12] chỉ dài 1 nhỏ hơn 3 nên không đóng góp thêm, kết quả bằng 3."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, K và danh sách N số nguyên dương a.",
            "Khởi tạo độ dài chuỗi số chẵn liên tiếp hiện tại chuoi = 0 và tổng số đoạn dem = 0.",
            "Duyệt từng số x trong a: nếu x chẵn thì tăng chuoi thêm 1; khi chuoi >= K, có đúng (chuoi - K + 1) đoạn chẵn độ dài từ K kết thúc tại vị trí hiện tại nên cộng thêm vào dem.",
            "Nếu gặp số lẻ thì đặt lại chuoi = 0; kết thúc vòng lặp in ra biến dem.",
        ],
        "solution": (
            "# Theo dõi độ dài chuỗi chẵn liên tiếp hiện tại để cộng dồn số đoạn dài >= K trong O(N)\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "chuoi = 0\n"
            "dem = 0\n"
            "for x in a:\n"
            "    if x % 2 == 0:\n"
            "        chuoi += 1\n"
            "        if chuoi >= k:\n"
            "            dem += chuoi - k + 1\n"
            "    else:\n"
            "        chuoi = 0\n"
            "print(dem)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7 2\n2 4 6 5 8 10 3", 1),
            ("6 3\n4 8 2 6 1 12", 1),
            ("5 2\n1 3 5 7 9", 1),
            ("5 1\n2 4 6 8 10", 1),
            ("300 5\n" + " ".join(str(1000000000 - 2 * i) for i in range(300)), 2),
            ("400 3\n" + " ".join(str(100000000 if i % 7 != 0 else 99999999) for i in range(400)), 2),
            ("500 10\n" + " ".join(str(200000000 + 2 * i if i % 25 != 0 else 333333333) for i in range(500)), 2),
            ("600 1\n" + " ".join(str(888888888 if i % 4 != 3 else 777777777) for i in range(600)), 2),
            ("800 50\n" + " ".join(str(1000000000 if i < 400 else 999999998) for i in range(800)), 2),
            ("1000 100\n" + " ".join(str(666666666 if i % 120 < 105 else 555555555) for i in range(1000)), 2),
        ],
    },

    # 27. DL080
    {
        "id": "DL080",
        "title": "Đoạn con dài nhất gồm các phần tử khác nhau",
        "filename": "DOANDUYNHAU.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại triển lãm tranh thiếu nhi ven biển ở phường An Hải, ban tổ chức treo liên tiếp "
            "N bức ảnh mang mã chủ đề a_1, a_2, ..., a_N có thể lên tới hàng tỷ. Bạn Bảo Ngọc "
            "muốn chọn một dãy khung ảnh treo liền kề nhau dài nhất để quay đoạn phim giới thiệu "
            "sao cho không có hai bức ảnh nào trong dãy mang trùng mã chủ đề. Với số lượng ảnh "
            "rất lớn, độ dài dãy khung ảnh liên tiếp đôi một khác nhau dài nhất mà Bảo Ngọc chọn "
            "được là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Tìm độ dài đoạn con liên tiếp "
            "dài nhất sao cho tất cả các phần tử trong đoạn đều đôi một khác nhau."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N.\n"
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là độ dài đoạn con liên tiếp dài nhất không có phần tử trùng lặp.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "7\n1 2 3 2 4 5 1",
                "explanation": (
                    "Đoạn liên tiếp [3, 2, 4, 5, 1] gồm năm phần tử hoàn toàn khác nhau. "
                    "Mọi đoạn dài từ 6 trở lên đều có ít nhất hai phần tử trùng nhau nên đáp án là 5."
                ),
            },
            {
                "input": "6\n5 5 2 8 2 7",
                "explanation": (
                    "Hai đoạn không trùng lặp dài nhất trong dãy là [5, 2, 8] và [8, 2, 7], đều có độ dài bằng 3. "
                    "Do đó kết quả cần tìm là 3."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và danh sách a; khởi tạo từ điển vi_tri lưu chỉ số xuất hiện gần nhất của từng giá trị, biến đầu cửa sổ trai = 0 và kết quả kq = 0.",
            "Duyệt chỉ số cuối cửa sổ phai từ 0 đến N - 1 với phần tử x = a[phai].",
            "Nếu x đã xuất hiện tại vị trí lớn hơn hoặc bằng trai thì đẩy trai lên vi_tri[x] + 1 để loại bỏ phần tử trùng.",
            "Cập nhật vi_tri[x] = phai và ghi nhận độ dài phai - trai + 1 lớn nhất vào kq rồi in ra màn hình.",
        ],
        "solution": (
            "# Kỹ thuật cửa sổ trượt kết hợp từ điển vị trí xuất hiện gần nhất trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "vi_tri = {}\n"
            "trai = 0\n"
            "kq = 0\n"
            "for phai in range(n):\n"
            "    x = a[phai]\n"
            "    if x in vi_tri and vi_tri[x] >= trai:\n"
            "        trai = vi_tri[x] + 1\n"
            "    vi_tri[x] = phai\n"
            "    do_dai = phai - trai + 1\n"
            "    if do_dai > kq:\n"
            "        kq = do_dai\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7\n1 2 3 2 4 5 1", 1),
            ("6\n5 5 2 8 2 7", 1),
            ("1\n99", 1),
            ("5\n7 7 7 7 7", 1),
            ("300\n" + " ".join(str(1000000000 - i) for i in range(300)), 2),
            ("400\n" + " ".join(str((i % 37) * 10000000 + 5) for i in range(400)), 2),
            ("500\n" + " ".join(str((i * 17 + 11) % 103 + 100000000) for i in range(500)), 2),
            ("600\n" + " ".join(str(999999999 if i % 50 == 0 else 100000000 + i) for i in range(600)), 2),
            ("800\n" + " ".join(str((i % 120) * 8000000 + 1) for i in range(800)), 2),
            ("1000\n" + " ".join(str(500000000 + (i % 250)) for i in range(1000)), 2),
        ],
    },

    # 28. DL081
    {
        "id": "DL081",
        "title": "Truy vấn số lượng và tổng phần tử lẻ trên đoạn",
        "filename": "TRUYVANLEDOAN.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trung tâm thể thao cộng đồng tại phường Cẩm Lệ lắp đặt N trụ đếm bước chạy dọc "
            "theo cung đường công viên, trụ thứ i ghi nhận a_i bước chạy trong tuần lễ thể thao. "
            "Đội huấn luyện muốn kiểm tra nhanh Q khoảng đường khác nhau từ trụ l đến trụ r, mỗi "
            "lần hỏi đều cần biết trong đoạn trụ ấy có bao nhiêu trụ mang số bước lẻ và tổng số "
            "bước trên những trụ lẻ đó bằng bao nhiêu. Với Q câu hỏi liên tiếp, kết quả trả lời "
            "cho từng truy vấn là cặp số nào?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N và Q truy vấn dạng (l, r). "
            "Với mỗi truy vấn, in trên một dòng hai số: số lượng phần tử lẻ và tổng giá trị "
            "các phần tử lẻ trong đoạn từ vị trí l đến vị trí r (đánh số từ 1)."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương N và Q cách nhau bởi dấu cách.\n"
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách.\n"
            "Q dòng tiếp theo, mỗi dòng chứa hai số nguyên dương l và r (1 <= l <= r <= N)."
        ),
        "outputDesc": "Gồm Q dòng, mỗi dòng in hai số nguyên cách nhau một dấu cách là số phần tử lẻ và tổng phần tử lẻ của truy vấn tương ứng.",
        "constraints": "1 <= N, Q <= 10^5; 1 <= a_i <= 10^9; 1 <= l <= r <= N.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, Q <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N, Q <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 2\n3 4 7 2 5\n1 3\n2 5",
                "explanation": (
                    "Đoạn từ vị trí 1 đến 3 gồm 3, 4, 7 có 2 số lẻ là 3 và 7 với tổng 10 nên dòng đầu in 2 10. "
                    "Đoạn từ 2 đến 5 gồm 4, 7, 2, 5 có 2 số lẻ là 7 và 5 với tổng 12 nên dòng hai in 2 12."
                ),
            },
            {
                "input": "6 3\n1 2 9 4 11 6\n1 4\n3 6\n2 2",
                "explanation": (
                    "Đoạn [1, 4] có hai số lẻ 1 và 9 tổng 10; đoạn [3, 6] có hai số lẻ 9 và 11 tổng 20. "
                    "Đoạn [2, 2] chỉ chứa số chẵn 2 nên có 0 số lẻ và tổng bằng 0, in 0 0 ở dòng cuối."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, Q và danh sách N số nguyên dương a.",
            "Xây dựng hai mảng cộng dồn tiền tố dem_le và tong_le có độ dài N + 1: tại vị trí i, nếu a[i - 1] lẻ thì cộng thêm 1 vào dem_le và cộng a[i - 1] vào tong_le.",
            "Với mỗi truy vấn (l, r), tính nhanh số lượng phần tử lẻ bằng dem_le[r] - dem_le[l - 1] và tổng phần tử lẻ bằng tong_le[r] - tong_le[l - 1].",
            "Gom các dòng kết quả rồi in toàn bộ ra màn hình.",
        ],
        "solution": (
            "# Dùng hai mảng cộng dồn tiền tố cho số lượng và tổng phần tử lẻ để trả lời mỗi truy vấn trong O(1)\n"
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "dem_le = [0] * (n + 1)\n"
            "tong_le = [0] * (n + 1)\n"
            "for i in range(1, n + 1):\n"
            "    x = a[i - 1]\n"
            "    if x % 2 == 1:\n"
            "        dem_le[i] = dem_le[i - 1] + 1\n"
            "        tong_le[i] = tong_le[i - 1] + x\n"
            "    else:\n"
            "        dem_le[i] = dem_le[i - 1]\n"
            "        tong_le[i] = tong_le[i - 1]\n"
            "kq = []\n"
            "for _ in range(q):\n"
            "    l, r = map(int, input().split())\n"
            "    sl = dem_le[r] - dem_le[l - 1]\n"
            "    tg = tong_le[r] - tong_le[l - 1]\n"
            "    kq.append(str(sl) + ' ' + str(tg))\n"
            "print('\\n'.join(kq))"
        ),
        "starterCode": (
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2\n3 4 7 2 5\n1 3\n2 5", 1),
            ("6 3\n1 2 9 4 11 6\n1 4\n3 6\n2 2", 1),
            ("4 2\n2 4 6 8\n1 4\n2 3", 1),
            ("5 3\n1 3 5 7 9\n1 5\n2 4\n5 5", 1),
            (
                "300 50\n"
                + " ".join(str(1000000000 - i) for i in range(300))
                + "\n"
                + "\n".join(f"{(i * 5) % 250 + 1} {min(300, (i * 5) % 250 + 40)}" for i in range(50)),
                2,
            ),
            (
                "400 80\n"
                + " ".join(str(999999999 if i % 2 == 0 else 888888888) for i in range(400))
                + "\n"
                + "\n".join(f"{i + 1} {400 - i}" for i in range(80)),
                2,
            ),
            (
                "500 100\n"
                + " ".join(str(100000001 + i * 3) for i in range(500))
                + "\n"
                + "\n".join(f"{(i * 4) % 400 + 1} {(i * 4) % 400 + 100}" for i in range(100)),
                2,
            ),
            (
                "600 120\n"
                + " ".join(str(2 * i + 2) for i in range(600))
                + "\n"
                + "\n".join(f"{i + 1} {i + 200}" for i in range(120)),
                2,
            ),
            (
                "800 150\n"
                + " ".join(str(999999997 - 2 * i) for i in range(800))
                + "\n"
                + "\n".join(f"{(i * 3) % 600 + 1} {(i * 3) % 600 + 180}" for i in range(150)),
                2,
            ),
            (
                "1000 200\n"
                + " ".join(str((i * 1234567 + 9) % 1000000000 + 1) for i in range(1000))
                + "\n"
                + "\n".join(f"{(i * 4) % 700 + 1} {(i * 4) % 700 + 250}" for i in range(200)),
                2,
            ),
        ],
    },
]
