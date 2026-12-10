# -*- coding: utf-8 -*-
"""
Đợt 11a: 29 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: so-hoc (SH061–SH067), chu-so (CS061–CS067),
xau-ky-tu (XK060–XK067), danh-sach (DL060–DL066).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM SO-HOC (7 bài: SH061 - SH067)
    # ------------------------------------------------------------------

    # 1. SH061
    {
        "id": "SH061",
        "title": "Nhận diện lũy thừa của ba",
        "filename": "LUYTHUABA.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Giờ sinh hoạt câu lạc bộ Toán vui tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê "
            "mở màn bằng trò chơi xếp tháp khối gỗ theo quy tắc nhân ba. Tầng đầu tiên có đúng một "
            "khối gỗ, mỗi tầng kế tiếp có số khối gấp ba lần tầng trước tạo nên dãy 1, 3, 9 rồi 27. "
            "Cô giáo đưa cho bạn Bảo An một phiếu ghi số nguyên dương N là số khối gỗ trong hộp. "
            "Liệu hộp gỗ đó có vừa khít dựng đúng một tầng tháp hợp lệ hay không?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem N có phải là lũy thừa đúng của 3 "
            "(tức tồn tại số tự nhiên k >= 0 sao cho N = 3^k) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là lũy thừa đúng của 3, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "27",
                "explanation": (
                    "Số 27 chia hết cho 3 liên tiếp ba lần để thu về 9, 3 rồi 1, tức 27 = 3^3. "
                    "Vì tồn tại số mũ tự nhiên k = 3 nên màn hình in ra YES."
                ),
            },
            {
                "input": "45",
                "explanation": (
                    "Lần lượt chia 45 cho 3 hai lần ta nhận được 15 rồi 5, sau đó 5 không chia hết cho 3 nữa. "
                    "Do thương cuối cùng khác 1 nên 45 không phải lũy thừa của 3, ta in NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo giá trị lũy thừa hiện tại p = 1 (ứng với 3^0).",
            "Khi p vẫn nhỏ hơn N, lặp thao tác nhân p thêm 3 để duyệt qua các lũy thừa 3^1, 3^2, 3^3, ...",
            "Sau khi vòng lặp dừng, đối chiếu p với N: nếu p == N thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Nhân lũy thừa của 3 dần từ 1 cho đến khi đạt hoặc vượt N\n"
            "n = int(input())\n"
            "p = 1\n"
            "while p < n:\n"
            "    p *= 3\n"
            "if p == n:\n"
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
            ("27", 1),
            ("45", 1),
            ("729", 1),
            ("2187", 2),
            ("6560", 2),
            ("59049", 2),
            ("177147", 2),
            ("531441", 2),
            ("999999", 2),
        ],
    },

    # 2. SH062
    {
        "id": "SH062",
        "title": "Tổng ước chung lớn nhất theo cặp của ba số",
        "filename": "TONGUCLN3SO.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong xưởng thủ công của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, nhóm "
            "bạn nhỏ chuẩn bị ba cuộn dây ruy băng dài lần lượt A, B và C centimet để trang trí "
            "bảng tin cuối tuần. Thầy phụ trách đố cả nhóm tính hai chỉ số trước khi cắt dây: "
            "chỉ số thứ nhất là tổng độ dài đoạn cắt chung lớn nhất của từng cặp hai cuộn dây, "
            "còn chỉ số thứ hai là độ dài đoạn cắt chung lớn nhất cho cả ba cuộn cùng lúc. "
            "Bạn Gia Hân đang cần tìm nhanh hai con số ấy để ghi vào phiếu thiết kế."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B, C. Tính và in ra hai số nguyên trên cùng một dòng: "
            "tổng UCLN(A, B) + UCLN(B, C) + UCLN(C, A) và giá trị UCLN(A, B, C)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa ba số nguyên dương A, B, C cách nhau dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng ba UCLN theo cặp và UCLN của cả ba số.",
        "constraints": "1 <= A, B, C <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^6.",
        ],
        "examples": [
            {
                "input": "12 18 30",
                "explanation": (
                    "Ta có UCLN(12, 18) = 6, UCLN(18, 30) = 6 và UCLN(30, 12) = 6 nên tổng theo cặp bằng 6 + 6 + 6 = 18. "
                    "Ước chung lớn nhất của cả ba số 12, 18 và 30 là 6, vậy ta in 18 6."
                ),
            },
            {
                "input": "8 12 15",
                "explanation": (
                    "Ước chung lớn nhất của ba cặp lần lượt là UCLN(8, 12) = 4, UCLN(12, 15) = 3 và UCLN(15, 8) = 1, cho tổng bằng 8. "
                    "Cả ba số chỉ có ước chung duy nhất là 1 nên hai số cần xuất là 8 1."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương A, B, C từ một dòng dữ liệu.",
            "Dùng thuật toán Euclid (chia lấy dư liên tiếp) để lần lượt tính g_ab = UCLN(A, B), g_bc = UCLN(B, C) và g_ca = UCLN(C, A).",
            "Tiếp tục áp dụng thuật toán Euclid cho cặp (g_ab, C) để thu được g_abc = UCLN(A, B, C).",
            "In ra tổng g_ab + g_bc + g_ca cùng với g_abc cách nhau một dấu cách.",
        ],
        "solution": (
            "# Dùng thuật toán Euclid tính UCLN từng cặp và UCLN chung của cả ba số\n"
            "a, b, c = map(int, input().split())\n"
            "cap_so = [(a, b), (b, c), (c, a)]\n"
            "ds_ucln = []\n"
            "for x, y in cap_so:\n"
            "    while y != 0:\n"
            "        x, y = y, x % y\n"
            "    ds_ucln.append(x)\n"
            "tong_cap = ds_ucln[0] + ds_ucln[1] + ds_ucln[2]\n"
            "u = ds_ucln[0]\n"
            "v = c\n"
            "while v != 0:\n"
            "    u, v = v, u % v\n"
            "print(tong_cap, u)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12 18 30", 1),
            ("8 12 15", 1),
            ("1 1 1", 1),
            ("360 540 900", 1),
            ("100000 250000 750000", 2),
            ("999983 999979 999961", 2),
            ("512000 768000 384000", 2),
            ("720720 360360 180180", 2),
            ("600000 450000 350000", 2),
            ("1000000 999999 999998", 2),
        ],
    },

    # 3. SH063
    {
        "id": "SH063",
        "title": "Đếm số nguyên tố không sinh đôi",
        "filename": "NTKHONGSINHDOI.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Ở thư viện xanh của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, bạn Minh Triết đọc "
            "cuốn sách kể về những cặp số nguyên tố sinh đôi cách nhau hai đơn vị như 3 và 5 hay "
            "11 và 13. Cậu chợt nảy ra thắc mắc ngược lại: trong các số nguyên tố từ 2 đến N, có "
            "bao nhiêu số đứng lẻ loi, nghĩa là cả p - 2 lẫn p + 2 đều không phải số nguyên tố? "
            "Minh Triết muốn tìm kết quả chính xác khi N lên tới hàng trăm nghìn."
        ),
        "requirement": (
            "Cho số nguyên N. Đếm số lượng số nguyên tố p nằm trong đoạn [2, N] sao cho "
            "cả p - 2 và p + 2 đều không phải là số nguyên tố."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên N.",
        "outputDesc": "In ra một số nguyên là số lượng số nguyên tố không sinh đôi trong đoạn [2, N].",
        "constraints": "2 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "25",
                "explanation": (
                    "Các số nguyên tố từ 2 đến 25 là 2, 3, 5, 7, 11, 13, 17, 19 và 23. "
                    "Trong số đó chỉ có 2 (vì 0 và 4 không nguyên tố) và 23 (vì 21 và 25 không nguyên tố) không có bạn sinh đôi, nên đáp số là 2."
                ),
            },
            {
                "input": "40",
                "explanation": (
                    "Ngoài hai số 2 và 23 đã xét ở trên, các số nguyên tố tiếp theo đến 40 là 29, 31 và 37. "
                    "Cặp 29 và 31 là sinh đôi, còn 37 có 35 và 39 đều là hợp số nên tổng cộng có 3 số thỏa mãn."
                ),
            },
        ],
        "steps": [
            "Đọc N và khởi tạo mảng sàng Eratosthenes đánh dấu tính nguyên tố cho mọi số từ 0 đến N + 2.",
            "Thực hiện sàng Eratosthenes bằng cách loại bỏ bội số của từng số nguyên tố i từ 2 đến căn bậc hai của N + 2.",
            "Duyệt p từ 2 đến N: nếu sang[p] là nguyên tố đồng thời sang[p - 2] và sang[p + 2] đều không nguyên tố thì tăng biến đếm thêm 1.",
            "In ra tổng số lượng vừa đếm được.",
        ],
        "solution": (
            "# Sàng Eratosthenes tới N + 2 rồi đếm số nguyên tố p mà p - 2 và p + 2 đều không nguyên tố\n"
            "n = int(input())\n"
            "gioi_han = n + 2\n"
            "sang = [1] * (gioi_han + 1)\n"
            "sang[0] = 0\n"
            "sang[1] = 0\n"
            "i = 2\n"
            "while i * i <= gioi_han:\n"
            "    if sang[i]:\n"
            "        so_luong = (gioi_han - i * i) // i + 1\n"
            "        sang[i * i : gioi_han + 1 : i] = [0] * so_luong\n"
            "    i += 1\n"
            "dem = 0\n"
            "for p in range(2, n + 1):\n"
            "    if sang[p] and sang[p - 2] == 0 and sang[p + 2] == 0:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("25", 1),
            ("40", 1),
            ("500", 1),
            ("2000", 2),
            ("10000", 2),
            ("25000", 2),
            ("50000", 2),
            ("87654", 2),
            ("100000", 2),
        ],
    },

    # 4. SH064
    {
        "id": "SH064",
        "title": "Kiểm tra cặp số thân thiết",
        "filename": "CAPTHANTHIET.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Nhân ngày hội đôi bạn cùng tiến tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô phụ trách phát cho mỗi đôi bạn hai thẻ mang hai số nguyên dương phân biệt A và B. "
            "Hai số khác nhau gọi là cặp số thân thiết nếu tổng ước nguyên dương nhỏ hơn A của A "
            "bằng B, đồng thời tổng ước nguyên dương nhỏ hơn B của B cũng bằng A. Đôi bạn Thảo Nhi "
            "và Khánh Vy vừa bốc thẻ xong và háo hức kiểm chứng xem cặp số này có thân thiết không?"
        ),
        "requirement": (
            "Cho hai số nguyên dương phân biệt A và B. Kiểm tra xem (A, B) có phải là cặp số thân thiết "
            "hay không (tổng ước nguyên dương thực sự của A bằng B và tổng ước nguyên dương thực sự của B bằng A)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa hai số nguyên dương phân biệt A và B cách nhau dấu cách.",
        "outputDesc": "In ra YES nếu A và B là cặp số thân thiết, ngược lại in ra NO.",
        "constraints": "2 <= A, B <= 10^6; A khác B.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A, B <= 1 000.",
            "Subtest 2 (60%): 2 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "220 284",
                "explanation": (
                    "Các ước thực sự của 220 là 1, 2, 4, 5, 10, 11, 20, 22, 44, 55, 110 có tổng đúng bằng 284. "
                    "Ngược lại, các ước thực sự của 284 là 1, 2, 4, 71, 142 có tổng bằng 220 nên hai số thân thiết, ta in YES."
                ),
            },
            {
                "input": "100 120",
                "explanation": (
                    "Tổng các ước nguyên dương nhỏ hơn 100 là 1 + 2 + 4 + 5 + 10 + 20 + 25 + 50 = 117, không bằng 120. "
                    "Do không thỏa điều kiện cặp số thân thiết nên chương trình xuất NO."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương A và B từ dòng đầu vào.",
            "Tính tổng các ước thực sự tong_a của A bằng cách duyệt u từ 2 đến căn bậc hai của A, khởi tạo tong_a = 1 và cộng cả hai ước u, A // u khi A chia hết cho u.",
            "Tương tự tính tổng các ước thực sự tong_b của B trong O(sqrt(B)).",
            "Kiểm tra đồng thời A != B, tong_a == B và tong_b == A để in YES hoặc NO.",
        ],
        "solution": (
            "# Tính tổng ước thực sự của A và B trong O(sqrt(A) + sqrt(B)) rồi đối chiếu chéo\n"
            "a, b = map(int, input().split())\n"
            "kq = []\n"
            "for so in (a, b):\n"
            "    tong = 1\n"
            "    u = 2\n"
            "    while u * u <= so:\n"
            "        if so % u == 0:\n"
            "            tong += u\n"
            "            v = so // u\n"
            "            if v != u:\n"
            "                tong += v\n"
            "        u += 1\n"
            "    kq.append(tong)\n"
            "if a != b and kq[0] == b and kq[1] == a:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("220 284", 1),
            ("284 220", 1),
            ("100 120", 1),
            ("496 812", 1),
            ("1184 1210", 2),
            ("2620 2924", 2),
            ("5020 5564", 2),
            ("6232 6368", 2),
            ("66928 66992", 2),
            ("999900 999980", 2),
        ],
    },

    # 5. SH065
    {
        "id": "SH065",
        "title": "Cặp số nguyên tố Goldbach gần tâm nhất",
        "filename": "GOLDBACHGANTAM.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Buổi ôn luyện đội tuyển Tin học trẻ tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê "
            "thêm sôi nổi khi thầy giáo giới thiệu giả thuyết Goldbach: mọi số chẵn lớn hơn 4 đều "
            "viết được thành tổng hai số nguyên tố. Khi số chẵn N có nhiều cách tách, thầy yêu cầu "
            "chọn cặp nguyên tố p <= q có tổng bằng N sao cho hiệu q - p nhỏ nhất. Bạn Quang Huy "
            "muốn tìm thật nhanh cặp số nguyên tố gần tâm nhất ứng với số chẵn N."
        ),
        "requirement": (
            "Cho số nguyên dương chẵn N >= 6. Tìm cặp số nguyên tố (p, q) với p <= q và p + q = N "
            "sao cho hiệu q - p là nhỏ nhất có thể."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương chẵn N.",
        "outputDesc": "In ra hai số nguyên tố p và q (p <= q) cách nhau một dấu cách.",
        "constraints": "6 <= N <= 10^6; N là số chẵn.",
        "subtests": [
            "Subtest 1 (40%): 6 <= N <= 1 000.",
            "Subtest 2 (60%): 6 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "20",
                "explanation": (
                    "Số 20 có hai cách tách thành tổng hai số nguyên tố là 3 + 17 (hiệu 14) và 7 + 13 (hiệu 6). "
                    "Cặp 7 và 13 có hiệu nhỏ hơn nên ta in 7 13."
                ),
            },
            {
                "input": "14",
                "explanation": (
                    "Các cách tách 14 thành tổng hai số nguyên tố gồm 3 + 11 (hiệu 8) và 7 + 7 (hiệu 0). "
                    "Rõ ràng cặp 7 và 7 gần tâm nhất với hiệu bằng 0 nên câu trả lời là 7 7."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên chẵn N và đặt giá trị khởi đầu p = N // 2 vì cặp gần tâm nhất luôn sát N // 2 nhất.",
            "Lặp giảm p dần từ N // 2 xuống 2, tại mỗi bước tính q = N - p.",
            "Kiểm tra nhanh tính nguyên tố của p và q bằng vòng lặp thử chia từ 2 đến căn bậc hai.",
            "Ngay khi gặp cặp đầu tiên có cả p và q đều nguyên tố, in ra p và q rồi dừng vòng lặp.",
        ],
        "solution": (
            "# Duyệt p từ N // 2 giảm dần, cặp nguyên tố (p, N - p) đầu tiên tìm thấy có hiệu nhỏ nhất\n"
            "n = int(input())\n"
            "p = n // 2\n"
            "while p >= 2:\n"
            "    q = n - p\n"
            "    la_nt_p = p >= 2\n"
            "    d = 2\n"
            "    while la_nt_p and d * d <= p:\n"
            "        if p % d == 0:\n"
            "            la_nt_p = False\n"
            "        d += 1\n"
            "    if la_nt_p:\n"
            "        la_nt_q = q >= 2\n"
            "        d = 2\n"
            "        while la_nt_q and d * d <= q:\n"
            "            if q % d == 0:\n"
            "                la_nt_q = False\n"
            "            d += 1\n"
            "        if la_nt_q:\n"
            "            print(p, q)\n"
            "            break\n"
            "    p -= 1"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6", 1),
            ("14", 1),
            ("20", 1),
            ("1000", 1),
            ("10000", 2),
            ("54320", 2),
            ("123456", 2),
            ("500000", 2),
            ("999998", 2),
            ("1000000", 2),
        ],
    },

    # 6. SH066
    {
        "id": "SH066",
        "title": "Tổng hai lũy thừa theo modulo lớn",
        "filename": "TONGLUYTHUAMOD.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại câu lạc bộ lập trình nhí ở phường Liên Chiểu, các học sinh thử sức với bài toán "
            "mật mã thu gọn. Hai máy phát tín hiệu mang hệ số gốc A và B; sau N chu kỳ khuếch đại, "
            "tổng cường độ đạt A^N + B^N nhưng đồng hồ chỉ hiện phần dư khi chia cho M. Do số chu "
            "kỳ N có thể lên tới một nghìn tỷ nên nhân từng bước sẽ quá chậm. Bạn Đức Anh cần dùng "
            "lũy thừa nhị phân để tính phần dư của A^N + B^N khi chia cho M thật nhanh."
        ),
        "requirement": (
            "Cho bốn số nguyên dương A, B, N, M. Tính giá trị biểu thức (A^N + B^N) mod M "
            "(phần dư của A^N + B^N khi chia cho M)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa bốn số nguyên dương A, B, N, M cách nhau dấu cách.",
        "outputDesc": "In ra một số nguyên không âm duy nhất là giá trị (A^N + B^N) mod M.",
        "constraints": "1 <= A, B, N <= 10^12; 2 <= M <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, N <= 10^4; 2 <= M <= 10^6.",
            "Subtest 2 (60%): 1 <= A, B, N <= 10^12; 2 <= M <= 10^9.",
        ],
        "examples": [
            {
                "input": "2 3 4 100",
                "explanation": (
                    "Ta tính được 2^4 = 16 và 3^4 = 81 nên tổng hai lũy thừa bằng 16 + 81 = 97. "
                    "Chia 97 cho 100 được phần dư là 97."
                ),
            },
            {
                "input": "3 5 3 13",
                "explanation": (
                    "Với N = 3 ta có 3^3 = 27 chia 13 dư 1, còn 5^3 = 125 chia 13 dư 8. "
                    "Cộng hai phần dư lại được (1 + 8) mod 13 = 9."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên dương A, B, N và M trên cùng một dòng.",
            "Tính lần lượt A^N mod M và B^N mod M bằng thuật toán bình phương và nhân (lũy thừa nhị phân): khi số mũ lẻ thì nhân kết quả với cơ số rồi lấy dư cho M, sau đó bình phương cơ số theo mod M và chia đôi số mũ.",
            "Cộng hai phần dư thu được rồi tiếp tục lấy phần dư khi chia cho M.",
            "In kết quả cuối cùng ra màn hình.",
        ],
        "solution": (
            "# Áp dụng lũy thừa nhị phân O(log N) cho từng cơ số A và B theo modulo M\n"
            "a, b, n, m = map(int, input().split())\n"
            "tong = 0\n"
            "for goc in (a, b):\n"
            "    co_so = goc % m\n"
            "    mu = n\n"
            "    tich = 1 % m\n"
            "    while mu > 0:\n"
            "        if mu % 2 == 1:\n"
            "            tich = (tich * co_so) % m\n"
            "        co_so = (co_so * co_so) % m\n"
            "        mu //= 2\n"
            "    tong = (tong + tich) % m\n"
            "print(tong)"
        ),
        "starterCode": (
            "a, b, n, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 4 100", 1),
            ("3 5 3 13", 1),
            ("7 11 100 1000", 1),
            ("999 1001 9999 999983", 1),
            ("2 3 1000000000000 1000000007", 2),
            ("123456789012 987654321098 1000000000000 1000000000", 2),
            ("1000000000000 999999999999 999999999999 998244353", 2),
            ("555555555555 444444444444 12345678901 100000007", 2),
            ("10 20 100000000000 1000000000", 2),
            ("999999999989 999999999959 987654321012 999999937", 2),
        ],
    },

    # 7. SH067
    {
        "id": "SH067",
        "title": "Đếm số có đúng ba ước trong đoạn lớn",
        "filename": "SO3UOCDOAN.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong chuyên đề Số học nâng cao tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô giáo giao cho cả lớp một thử thách thú vị về số có đúng ba ước nguyên dương. "
            "Sau ít phút suy nghĩ, bạn Khánh Linh phát hiện ra chỉ những số dạng bình phương của "
            "một số nguyên tố như 4, 9 hay 25 mới sở hữu đúng ba ước là 1, p và p^2. Bây giờ cô "
            "cho hai mốc L và R có thể lên đến một nghìn tỷ. Có bao nhiêu số có đúng ba ước nằm "
            "trong đoạn từ L đến R?"
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R (L <= R). Đếm số lượng số tự nhiên x thỏa mãn "
            "L <= x <= R sao cho x có đúng 3 ước nguyên dương."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa hai số nguyên dương L và R cách nhau dấu cách.",
        "outputDesc": "In ra một số nguyên không âm là số lượng số có đúng 3 ước nguyên dương trong đoạn [L, R].",
        "constraints": "1 <= L <= R <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^5.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12.",
        ],
        "examples": [
            {
                "input": "1 30",
                "explanation": (
                    "Trong đoạn từ 1 đến 30, các số có đúng ba ước nguyên dương là 4 (= 2^2), 9 (= 3^2) và 25 (= 5^2). "
                    "Mọi số khác đều có ít hơn hoặc nhiều hơn ba ước nên kết quả là 3."
                ),
            },
            {
                "input": "10 100",
                "explanation": (
                    "Các bình phương của số nguyên tố nằm giữa 10 và 100 chỉ gồm 25 (= 5^2) và 49 (= 7^2), còn 121 (= 11^2) đã vượt 100. "
                    "Vì vậy tổng cộng có 2 số thỏa yêu cầu."
                ),
            },
        ],
        "steps": [
            "Nhận xét toán học: một số nguyên dương có đúng 3 ước khi và chỉ khi nó có dạng p^2 với p là số nguyên tố.",
            "Tìm phần nguyên căn bậc hai hi của R bằng tìm kiếm nhị phân để tránh sai số số thực khi R lên tới 10^12.",
            "Dùng sàng Eratosthenes đánh dấu mọi số nguyên tố từ 2 đến hi (hi tối đa là 10^6).",
            "Duyệt từng số nguyên tố p <= hi: nếu L <= p * p <= R thì tăng biến đếm, cuối cùng in biến đếm.",
        ],
        "solution": (
            "# Số có đúng 3 ước có dạng p^2 (p nguyên tố): tìm isqrt(R) bằng nhị phân và sàng đến isqrt(R)\n"
            "l, r = map(int, input().split())\n"
            "trai = 0\n"
            "phai = 1000001\n"
            "while trai < phai:\n"
            "    giua = (trai + phai + 1) // 2\n"
            "    if giua * giua <= r:\n"
            "        trai = giua\n"
            "    else:\n"
            "        phai = giua - 1\n"
            "hi = trai\n"
            "if hi < 2:\n"
            "    print(0)\n"
            "else:\n"
            "    sang = [1] * (hi + 1)\n"
            "    sang[0] = 0\n"
            "    sang[1] = 0\n"
            "    i = 2\n"
            "    while i * i <= hi:\n"
            "        if sang[i]:\n"
            "            sang[i * i : hi + 1 : i] = [0] * ((hi - i * i) // i + 1)\n"
            "        i += 1\n"
            "    dem = 0\n"
            "    for p in range(2, hi + 1):\n"
            "        if sang[p]:\n"
            "            bp = p * p\n"
            "            if l <= bp <= r:\n"
            "                dem += 1\n"
            "    print(dem)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 30", 1),
            ("10 100", 1),
            ("5 8", 1),
            ("1 100000", 1),
            ("1 100000000", 2),
            ("5000000 5000000000", 2),
            ("10000000000 100000000000", 2),
            ("999000000000 1000000000000", 2),
            ("1 1000000000000", 2),
            ("999966000289 999966000289", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM CHU-SO (7 bài: CS061 - CS067)
    # ------------------------------------------------------------------

    # 8. CS061
    {
        "id": "CS061",
        "title": "Tổng chữ số ở vị trí chia hết cho ba",
        "filename": "TONGCSVITRI3.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Ở góc sáng tạo của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, các bạn nhỏ thiết "
            "kế mã kiểm tra cho thẻ mượn sách thư viện. Mỗi thẻ ghi số nguyên dương N có từ ba chữ "
            "số trở lên, đánh vị trí từ trái sang phải bắt đầu từ 1. Thủ thư chỉ cộng những chữ số "
            "tại các vị trí chia hết cho 3 như vị trí 3 hay vị trí 6 để tạo mã rút gọn. Bạn Ngọc "
            "Trâm vừa nhận thẻ mới và muốn biết tổng mã rút gọn đó bằng bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N (có ít nhất 3 chữ số). Tính tổng các chữ số của N đứng tại "
            "những vị trí chia hết cho 3 khi đánh số từ trái sang phải (bắt đầu từ vị trí 1)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên không âm là tổng các chữ số tại vị trí chia hết cho 3.",
        "constraints": "100 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 100 <= N <= 1 000.",
            "Subtest 2 (60%): 100 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "125",
                "explanation": (
                    "Số 125 có ba chữ số nên chỉ có vị trí thứ 3 chia hết cho 3, đó là chữ số 5. "
                    "Tổng các chữ số tại vị trí chia hết cho 3 bằng 5."
                ),
            },
            {
                "input": "407218",
                "explanation": (
                    "Đếm từ trái sang phải, chữ số ở vị trí thứ 3 là 7 và chữ số ở vị trí thứ 6 là 8. "
                    "Cộng hai chữ số này lại ta thu được 7 + 8 = 15."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng xâu ký tự s để dễ truy cập từng chữ số theo thứ tự từ trái sang phải.",
            "Khởi tạo biến tổng tong = 0.",
            "Duyệt chỉ số idx từ 2 đến len(s) - 1 với bước nhảy 3 (tương ứng các vị trí 3, 6, ... theo cách đếm từ 1) rồi cộng int(s[idx]) vào tong.",
            "In giá trị tong ra màn hình.",
        ],
        "solution": (
            "# Đọc N thành xâu và cộng các chữ số ở chỉ số 2, 5, ... (vị trí chia hết cho 3)\n"
            "s = input().strip()\n"
            "tong = 0\n"
            "for idx in range(2, len(s), 3):\n"
            "    tong += int(s[idx])\n"
            "print(tong)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("125", 1),
            ("100", 1),
            ("989", 1),
            ("1000", 1),
            ("407218", 2),
            ("999999", 2),
            ("1000000", 2),
            ("35812", 2),
            ("764891", 2),
            ("205009", 2),
        ],
    },

    # 9. CS062
    {
        "id": "CS062",
        "title": "Số tự chia hết cho mọi chữ số",
        "filename": "SOCHIAHETCS.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Chiều thứ Sáu ở Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, câu lạc bộ Tin học tổ chức "
            "cuộc thi săn tìm những con số kỷ luật. Cô giáo định nghĩa một số nguyên dương N được "
            "gọi là số kỷ luật nếu nó không chứa chữ số 0 nào và bản thân N chia hết cho từng chữ "
            "số cấu tạo nên nó, chẳng hạn số 128 chia hết cho cả 1, 2 lẫn 8. Bạn Hoàng Nam vừa rút "
            "một lá thăm mang số N từ hộp bốc thăm. Số N trên lá thăm của Hoàng Nam có đạt chuẩn "
            "số kỷ luật hay không?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem N có không chứa chữ số 0 và đồng thời chia hết "
            "cho mọi chữ số của nó hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N tự chia hết cho mọi chữ số của nó, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "128",
                "explanation": (
                    "Số 128 gồm các chữ số 1, 2 và 8, không chứa chữ số 0. "
                    "Vì 128 chia hết cho 1, chia hết cho 2 và chia hết cho 8 nên ta in YES."
                ),
            },
            {
                "input": "105",
                "explanation": (
                    "Số 105 có chứa chữ số 0 nên không thể thực hiện phép chia cho chữ số này. "
                    "Do vi phạm điều kiện bài toán nên câu trả lời là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và tạo bản sao tam = N để tách từng chữ số.",
            "Khởi tạo cờ hop_le = True rồi lặp khi tam > 0: lấy chữ số cuối d = tam % 10.",
            "Nếu d == 0 hoặc N % d != 0 thì gán hop_le = False và dừng vòng lặp; ngược lại chia nguyên tam cho 10.",
            "Kết thúc vòng lặp, in YES nếu hop_le đúng, ngược lại in NO.",
        ],
        "solution": (
            "# Tách từng chữ số của N, kiểm tra khác 0 và là ước của N\n"
            "n = int(input())\n"
            "tam = n\n"
            "hop_le = True\n"
            "while tam > 0:\n"
            "    cs = tam % 10\n"
            "    if cs == 0 or n % cs != 0:\n"
            "        hop_le = False\n"
            "        break\n"
            "    tam //= 10\n"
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
            ("128", 1),
            ("105", 1),
            ("7", 1),
            ("888", 1),
            ("1224", 2),
            ("3696", 2),
            ("111111", 2),
            ("128832", 2),
            ("999999", 2),
            ("987654", 2),
        ],
    },

    # 10. CS063
    {
        "id": "CS063",
        "title": "Mã chữ cái từ số bù chín",
        "filename": "BUCHIN.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong trò chơi mật thư trại hè tại xã Hòa Tiến, anh phụ trách chỉ đội thiếu nhi cách "
            "mã hóa số hiệu trạm N thành dãy chữ cái in hoa. Trước hết, mỗi chữ số d của N được "
            "đổi thành số bù chín 9 - d và giữ đủ độ dài kể cả khi có số 0 ở đầu. Tiếp theo, từng "
            "chữ số từ 0 đến 9 sau khi lấy bù chín được thay bằng chữ cái tương ứng từ A đến J. "
            "Bạn Tường Vy muốn biết dãy chữ cái mật mã của trạm N là gì?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Với mỗi chữ số d của N từ trái sang phải, tính chữ số bù chín "
            "b = 9 - d rồi đổi b thành chữ cái in hoa tương ứng (0 -> A, 1 -> B, ..., 9 -> J) và in xâu thu được."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra xâu chữ cái in hoa sau khi biến đổi từng chữ số của N qua bù chín và bảng A..J.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "109",
                "explanation": (
                    "Các chữ số 1, 0, 9 khi lấy bù chín lần lượt trở thành 8, 9, 0. "
                    "Đổi theo quy tắc 0->A, ..., 8->I, 9->J ta ghép được xâu IJA."
                ),
            },
            {
                "input": "45",
                "explanation": (
                    "Chữ số 4 có bù chín là 5 ứng với chữ F, còn chữ số 5 có bù chín là 4 ứng với chữ E. "
                    "Ghép nối hai chữ cái lại ta thu được xâu FE."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N dưới dạng xâu ký tự s để giữ đúng thứ tự các chữ số.",
            "Chuẩn bị bảng chữ cái đối chiếu bang = 'ABCDEFGHIJ' ứng với các số từ 0 đến 9.",
            "Duyệt từng ký tự ch trong s: tính chỉ số bu = 9 - int(ch) và nối bang[bu] vào xâu kết quả.",
            "In xâu kết quả ra màn hình.",
        ],
        "solution": (
            "# Lấy bù chín 9 - d cho từng chữ số rồi ánh xạ sang chữ cái in hoa A..J\n"
            "s = input().strip()\n"
            "bang = 'ABCDEFGHIJ'\n"
            "ma = ''\n"
            "for ch in s:\n"
            "    bu = 9 - int(ch)\n"
            "    ma += bang[bu]\n"
            "print(ma)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("109", 1),
            ("45", 1),
            ("900", 1),
            ("9", 1),
            ("12345", 2),
            ("987654", 2),
            ("505050", 2),
            ("1000000", 2),
            ("809172", 2),
            ("999999", 2),
        ],
    },

    # 11. CS064
    {
        "id": "CS064",
        "title": "Hiệu chữ số nhỏ nhất và lớn nhất",
        "filename": "HIEUCSMINMAX.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên tuyến xe buýt đi tham quan vườn sinh thái tại xã Bà Nà, hai bạn nhỏ Đức Khang và "
            "Minh Châu rủ nhau chơi đố vui với các con số in trên vé xe. Mỗi tấm vé mang một số "
            "nguyên dương N có ít nhất hai chữ số. Hai bạn muốn chọn ra hai vị trí khác nhau trong "
            "N để đo độ chênh lệch tuyệt đối giữa hai chữ số tại đó, rồi tìm xem độ chênh lệch nhỏ "
            "nhất và độ chênh lệch lớn nhất có thể đạt được bằng bao nhiêu. Cả hai cần một cách làm "
            "nhanh gọn để so đáp án ngay trên xe."
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất hai chữ số. Tìm hiệu tuyệt đối nhỏ nhất và hiệu tuyệt đối "
            "lớn nhất giữa hai chữ số đứng ở hai vị trí khác nhau trong N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên không âm cách nhau một dấu cách là hiệu nhỏ nhất và hiệu lớn nhất.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "529",
                "explanation": (
                    "Sắp xếp ba chữ số của 529 theo thứ tự tăng dần ta được 2, 5 và 9. "
                    "Hiệu gần nhất giữa hai chữ số kề nhau là 5 - 2 = 3, còn hiệu xa nhất là 9 - 2 = 7 nên ta in 3 7."
                ),
            },
            {
                "input": "8146",
                "explanation": (
                    "Các chữ số sau khi sắp tăng dần là 1, 4, 6 và 8. "
                    "Khoảng cách nhỏ nhất giữa hai chữ số kề là 6 - 4 = 2 và khoảng cách lớn nhất là 8 - 1 = 7, cho ra 2 7."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng xâu rồi tách từng ký tự thành danh sách các chữ số nguyên.",
            "Sắp xếp danh sách chữ số theo thứ tự tăng dần.",
            "Hiệu lớn nhất chính là chữ số cuối trừ chữ số đầu; hiệu nhỏ nhất là giá trị nhỏ nhất của hiệu hai phần tử liên tiếp trong danh sách đã sắp xếp.",
            "In hiệu nhỏ nhất và hiệu lớn nhất cách nhau một dấu cách.",
        ],
        "solution": (
            "# Sắp xếp các chữ số tăng dần rồi lấy min hiệu hai phần tử kề và hiệu cuối trừ đầu\n"
            "s = input().strip()\n"
            "ds = []\n"
            "for ch in s:\n"
            "    ds.append(int(ch))\n"
            "ds.sort()\n"
            "hieu_min = 9\n"
            "for i in range(len(ds) - 1):\n"
            "    d = ds[i + 1] - ds[i]\n"
            "    if d < hieu_min:\n"
            "        hieu_min = d\n"
            "hieu_max = ds[-1] - ds[0]\n"
            "print(hieu_min, hieu_max)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("529", 1),
            ("19", 1),
            ("444", 1),
            ("1000", 1),
            ("8146", 2),
            ("20591", 2),
            ("135792", 2),
            ("900009", 2),
            ("73815", 2),
            ("1000000", 2),
        ],
    },

    # 12. CS065
    {
        "id": "CS065",
        "title": "Số toàn chữ số lẻ kế tiếp",
        "filename": "SIEULEKE.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại phòng máy Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, đồng hồ đếm số phiếu dự thi "
            "đang dừng tại số nguyên dương N có thể tới một nghìn tỷ. Quy định vòng chung kết yêu "
            "cầu mã số may mắn tiếp theo phải lớn hơn hoặc bằng N và chỉ gồm toàn chữ số lẻ "
            "1, 3, 5, 7, 9. Đếm tăng từng đơn vị sẽ quá chậm với số lớn. Bạn Bảo Châu cần tìm ngay "
            "số nhỏ nhất lớn hơn hoặc bằng N thỏa mãn chỉ chứa các chữ số lẻ."
        ),
        "requirement": (
            "Cho số nguyên dương N. Tìm số nguyên dương nhỏ nhất lớn hơn hoặc bằng N sao cho "
            "mọi chữ số trong biểu diễn thập phân của nó đều là chữ số lẻ (1, 3, 5, 7, 9)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số nguyên dương nhỏ nhất >= N chỉ gồm các chữ số lẻ.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "248",
                "explanation": (
                    "Chữ số đầu tiên từ trái sang là 2 bị chẵn nên chữ số hàng trăm phải tăng lên ít nhất là 3. "
                    "Để thu được số nhỏ nhất có toàn chữ số lẻ, hai chữ số phía sau đặt thành 1 và 1, kết quả là 311."
                ),
            },
            {
                "input": "705",
                "explanation": (
                    "Chữ số 7 ở hàng trăm đã lẻ nên giữ nguyên, chữ số chẵn đầu tiên gặp phải là 0 ở hàng chục. "
                    "Tăng 0 lên 1 rồi đặt chữ số cuối thành 1 ta nhận được 711."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng xâu chữ số s để xử lý trực tiếp từng hàng từ trái sang phải trong O(log N).",
            "Duyệt chỉ số i từ 0 đến len(s) - 1 để tìm vị trí đầu tiên mà chữ số int(s[i]) là số chẵn.",
            "Nếu không có chữ số chẵn nào thì chính s là đáp án; ngược lại thay chữ số chẵn đó bằng int(s[i]) + 1 (luôn là chữ số lẻ từ 1 đến 9, không sinh nhớ) và đổi tất cả chữ số sau vị trí i thành '1'.",
            "In xâu số kết quả ra màn hình.",
        ],
        "solution": (
            "# Tìm chữ số chẵn đầu tiên từ trái sang, tăng thêm 1 rồi đặt mọi chữ số phía sau bằng 1\n"
            "s = input().strip()\n"
            "vi_tri = -1\n"
            "for i in range(len(s)):\n"
            "    if int(s[i]) % 2 == 0:\n"
            "        vi_tri = i\n"
            "        break\n"
            "if vi_tri == -1:\n"
            "    print(s)\n"
            "else:\n"
            "    dau = s[:vi_tri]\n"
            "    giua = str(int(s[vi_tri]) + 1)\n"
            "    duoi = '1' * (len(s) - vi_tri - 1)\n"
            "    print(dau + giua + duoi)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("248", 1),
            ("705", 1),
            ("13579", 1),
            ("89999", 1),
            ("999999999998", 2),
            ("1000000000000", 2),
            ("753198642013", 2),
            ("975319753197", 2),
            ("800000000000", 2),
            ("135790999999", 2),
        ],
    },

    # 13. CS066
    {
        "id": "CS066",
        "title": "Tổng chữ số hàng đơn vị trên đoạn lớn",
        "filename": "TONGHANGDONVI.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi sinh hoạt ngoại khóa tại công viên biển thuộc phường Thanh Khê, ban tổ chức "
            "đánh số thứ tự liên tiếp các trạm thử thách từ L đến R. Để tính điểm thưởng nhanh cho "
            "trò chơi lớn, mỗi trạm đóng góp số điểm đúng bằng chữ số hàng đơn vị của số thứ tự trạm "
            "đó. Thầy giáo nâng độ khó khi cho L và R có thể lên tới một nghìn tỷ nên không thể "
            "dùng vòng lặp cộng từng số. Bạn Minh Quân muốn khai thác tính tuần hoàn theo chu kỳ "
            "mười số để tính tổng điểm thưởng chỉ trong vài phép toán."
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R (L <= R). Tính tổng chữ số hàng đơn vị của tất cả "
            "các số nguyên từ L đến R."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa hai số nguyên dương L và R cách nhau dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng các chữ số hàng đơn vị trong đoạn [L, R].",
        "constraints": "1 <= L <= R <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^5.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12.",
        ],
        "examples": [
            {
                "input": "8 12",
                "explanation": (
                    "Các số từ 8 đến 12 có chữ số hàng đơn vị lần lượt là 8, 9, 0, 1 và 2. "
                    "Cộng chúng lại ta được 8 + 9 + 0 + 1 + 2 = 20."
                ),
            },
            {
                "input": "15 21",
                "explanation": (
                    "Chữ số hàng đơn vị của các số 15, 16, 17, 18, 19, 20, 21 tương ứng là 5, 6, 7, 8, 9, 0 và 1. "
                    "Tổng của bảy chữ số này bằng 36."
                ),
            },
        ],
        "steps": [
            "Nhận xét: cứ mỗi 10 số nguyên liên tiếp thì chữ số hàng đơn vị lặp đủ bộ 0..9 với tổng bằng 45.",
            "Với một mốc X >= 0 bất kỳ, tổng chữ số hàng đơn vị từ 1 đến X bằng (X // 10) * 45 + r * (r + 1) // 2 với r = X % 10.",
            "Áp dụng công thức trên cho R và cho L - 1 để thu được hai tổng tiền tố tong_r và tong_l.",
            "Lấy tong_r - tong_l làm đáp án cuối cùng rồi in ra màn hình.",
        ],
        "solution": (
            "# Dùng công thức chu kỳ 10 số (tổng mỗi chu kỳ là 45) để tính O(1) tổng tiền tố\n"
            "l, r = map(int, input().split())\n"
            "du_r = r % 10\n"
            "tong_r = (r // 10) * 45 + du_r * (du_r + 1) // 2\n"
            "truoc = l - 1\n"
            "du_l = truoc % 10\n"
            "tong_l = (truoc // 10) * 45 + du_l * (du_l + 1) // 2\n"
            "print(tong_r - tong_l)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 12", 1),
            ("15 21", 1),
            ("10 10", 1),
            ("1 100000", 1),
            ("1 1000000000", 2),
            ("123456789 9876543210", 2),
            ("1 1000000000000", 2),
            ("999999999991 1000000000000", 2),
            ("500000000005 750000000009", 2),
            ("100000000000 999999999999", 2),
        ],
    },

    # 14. CS067
    {
        "id": "CS067",
        "title": "Ghép số lớn nhất và nhỏ nhất từ các chữ số",
        "filename": "XEPMAXMINCS.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Ở lớp bồi dưỡng Tin học của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, cô giáo đưa "
            "ra một hộp thẻ chữ số rất dài tạo thành số nguyên dương N có thể lên đến mười tám chữ "
            "số. Thử thách của buổi học là sắp xếp lại toàn bộ các tấm thẻ chữ số của N để ghép ra "
            "hai số nguyên mới: số lớn nhất có thể và số nhỏ nhất hợp lệ (không được đặt chữ số 0 "
            "ở đầu tiên). Bạn Gia Hưng muốn hoàn thành nhanh bài xếp thẻ này cho mọi số N cực lớn."
        ),
        "requirement": (
            "Cho số nguyên dương N (có ít nhất 2 chữ số và luôn có chữ số khác 0). "
            "Hãy sắp xếp lại tất cả các chữ số của N để tạo ra hai số: số lớn nhất và số nhỏ nhất "
            "hợp lệ (không bắt đầu bằng chữ số 0)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số lớn nhất và số nhỏ nhất hợp lệ ghép được.",
        "constraints": "10 <= N <= 10^18.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 10^6.",
            "Subtest 2 (60%): 10 <= N <= 10^18.",
        ],
        "examples": [
            {
                "input": "3051",
                "explanation": (
                    "Bốn chữ số 0, 1, 3, 5 xếp giảm dần cho số lớn nhất là 5310. "
                    "Để tạo số nhỏ nhất không mở đầu bằng 0, ta đặt chữ số khác 0 nhỏ nhất là 1 lên đầu rồi đến 0, 3, 5 nên được 1035."
                ),
            },
            {
                "input": "2007",
                "explanation": (
                    "Xếp giảm dần các chữ số 7, 2, 0, 0 ta thu được số lớn nhất là 7200. "
                    "Khi tìm số nhỏ nhất hợp lệ, chữ số 2 đứng đầu trước hai chữ số 0 và chữ số 7, tạo thành 2007."
                ),
            },
        ],
        "steps": [
            "Đọc N dưới dạng xâu ký tự rồi tách thành danh sách ký tự chữ số và sắp xếp tăng dần.",
            "Tạo số lớn nhất bằng cách đảo ngược danh sách đã sắp xếp rồi ghép các ký tự lại.",
            "Tạo số nhỏ nhất bằng cách tìm chữ số khác '0' đầu tiên trong danh sách tăng dần, đổi chỗ nó lên vị trí đầu tiên rồi ghép lại.",
            "In số lớn nhất và số nhỏ nhất cách nhau một dấu cách.",
        ],
        "solution": (
            "# Sắp xếp các chữ số: đảo ngược để lấy số lớn nhất, đưa chữ số khác 0 nhỏ nhất lên đầu để lấy số nhỏ nhất\n"
            "s = input().strip()\n"
            "tang = sorted(list(s))\n"
            "so_max = ''.join(reversed(tang))\n"
            "nho = list(tang)\n"
            "if nho[0] == '0':\n"
            "    for i in range(len(nho)):\n"
            "        if nho[i] != '0':\n"
            "            nho[0], nho[i] = nho[i], nho[0]\n"
            "            break\n"
            "so_min = ''.join(nho)\n"
            "print(so_max, so_min)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3051", 1),
            ("2007", 1),
            ("10", 1),
            ("980120", 1),
            ("1000000000000000000", 2),
            ("908070605040302010", 2),
            ("5555000011119999", 2),
            ("123456789987654321", 2),
            ("700000000000000002", 2),
            ("840291003756201948", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM XAU-KY-TU (8 bài: XK060 - XK067)
    # ------------------------------------------------------------------

    # 15. XK060
    {
        "id": "XK060",
        "title": "Lọc bỏ toàn bộ chữ số trong xâu",
        "filename": "XOACHUSO.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Khi sao chép danh sách tên sản phẩm thủ công tại hội chợ xuân của Trường Tiểu học "
            "Lý Công Uẩn ở phường Sơn Trà, máy quét mã vạch vô tình chèn lẫn rất nhiều chữ số vào "
            "giữa các chữ cái trong tên sản phẩm. Chuỗi ký tự thu được S chỉ gồm các chữ cái tiếng "
            "Anh in hoa hoặc in thường cùng các chữ số từ 0 đến 9, trong đó luôn có ít nhất một chữ "
            "cái. Bạn Thanh Trúc muốn lọc sạch mọi chữ số đi để khôi phục đúng phần chữ cái ban đầu "
            "của nhãn sản phẩm theo đúng thứ tự xuất hiện."
        ),
        "requirement": (
            "Cho xâu ký tự S chỉ gồm các chữ cái tiếng Anh và các chữ số từ '0' đến '9' "
            "(luôn có ít nhất 1 chữ cái). Xóa toàn bộ các chữ số khỏi S và in ra xâu chữ cái còn lại."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S (không chứa khoảng trắng).",
        "outputDesc": "In ra xâu thu được sau khi loại bỏ tất cả các chữ số khỏi S.",
        "constraints": "1 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "dn2026hoc",
                "explanation": (
                    "Trong xâu dn2026hoc có bốn chữ số 2, 0, 2, 6 nằm chen giữa. "
                    "Bỏ đi bốn chữ số đó và giữ nguyên thứ tự các chữ cái còn lại ta được dnhoc."
                ),
            },
            {
                "input": "A1b23C4",
                "explanation": (
                    "Loại bỏ lần lượt các chữ số 1, 2, 3 và 4 khỏi xâu A1b23C4. "
                    "Các chữ cái còn lại theo đúng thứ tự là A, b và C nên màn hình hiển thị AbC."
                ),
            },
        ],
        "steps": [
            "Đọc xâu ký tự S từ đầu vào.",
            "Khởi tạo danh sách rỗng ds để lưu giữ các ký tự không phải chữ số.",
            "Duyệt từng ký tự ch trong S: nếu ch không nằm trong đoạn từ '0' đến '9' thì thêm ch vào ds.",
            "Ghép danh sách ds thành một xâu hoàn chỉnh bằng ''.join(ds) rồi in ra màn hình.",
        ],
        "solution": (
            "# Duyệt từng ký tự của S, chỉ giữ lại những ký tự không phải chữ số '0'..'9'\n"
            "s = input().strip()\n"
            "ds = []\n"
            "for ch in s:\n"
            "    if not ('0' <= ch <= '9'):\n"
            "        ds.append(ch)\n"
            "print(''.join(ds))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("dn2026hoc", 1),
            ("A1b23C4", 1),
            ("999000X000999", 1),
            ("TinHocTre", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "a1b2c3d4e5", "c": 80}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "9876543210Z", "c": 100}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "DaNang2026", "c": 120}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "0123456789Py", "c": 110}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "AB98cd76EF", "c": 150}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "55555m44444N", "c": 125}]}, 2),
        ],
    },

    # 16. XK061
    {
        "id": "XK061",
        "title": "Đếm cặp ký tự giống nhau đứng kề",
        "filename": "CAPKYTUGIONG.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành gõ bàn phím tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, phím "
            "của bạn Gia Bảo bị kẹt nhẹ nên thỉnh thoảng một ký tự bị gõ lặp liền nhau. Cô giáo đo "
            "mức độ lỗi bằng cách đếm trong xâu S vừa nhập có bao nhiêu vị trí i mà ký tự tại i "
            "trùng khít với ký tự ở vị trí i + 1. Gia Bảo cần kiểm đếm chính xác số cặp ký tự liền "
            "kề giống nhau để báo thầy kỹ thuật bảo dưỡng máy."
        ),
        "requirement": (
            "Cho xâu ký tự S có độ dài ít nhất 2. Đếm số lượng chỉ số i (0 <= i < |S| - 1) "
            "sao cho S[i] == S[i + 1]."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu ký tự S (không chứa khoảng trắng).",
        "outputDesc": "In ra một số nguyên không âm là số cặp ký tự đứng kề nhau và giống nhau trong S.",
        "constraints": "2 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "aabbba",
                "explanation": (
                    "Xét từng cặp ký tự liền kề ta thấy có cặp aa ở vị trí (0, 1), cặp bb ở (2, 3) và cặp bb ở (3, 4) trùng nhau. "
                    "Tổng số cặp ký tự giống nhau đứng kề là 3."
                ),
            },
            {
                "input": "xxyyz",
                "explanation": (
                    "Chỉ có hai cặp kề nhau giống nhau là xx ở đầu xâu và yy ở giữa xâu, còn yz khác nhau. "
                    "Do đó số lượng cần tìm là 2."
                ),
            },
        ],
        "steps": [
            "Đọc xâu ký tự S từ bàn phím và khởi tạo biến đếm dem = 0.",
            "Duyệt chỉ số i chạy từ 0 đến len(S) - 2.",
            "Tại mỗi vị trí i, so sánh S[i] với S[i + 1]: nếu bằng nhau thì tăng dem thêm 1.",
            "In giá trị dem sau khi duyệt xong toàn bộ xâu.",
        ],
        "solution": (
            "# Duyệt một vòng lặp so sánh từng cặp ký tự liền kề S[i] và S[i + 1]\n"
            "s = input().strip()\n"
            "dem = 0\n"
            "for i in range(len(s) - 1):\n"
            "    if s[i] == s[i + 1]:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("aabbba", 1),
            ("xxyyz", 1),
            ("abcdef", 1),
            ("zzzzzz", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "aabccdde", "c": 100}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "k", "c": 1200}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "ab", "c": 700}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "mmnnnopqrr", "c": 140}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "xxxyyyzzz", "c": 150}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abba", "c": 350}]}, 2),
        ],
    },

    # 17. XK062
    {
        "id": "XK062",
        "title": "Kiểm tra từ không lặp chữ cái",
        "filename": "TUISOGRAM.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong trò chơi ghép chữ tiếng Anh không dấu tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường "
            "Cẩm Lệ, mỗi học sinh được phát đúng một bộ hai mươi sáu thẻ chữ cái thường từ a đến z, "
            "mỗi chữ cái chỉ có duy nhất một thẻ. Một từ S được gọi là từ không lặp chữ cái nếu "
            "người chơi có thể ghép đủ từ S bằng bộ thẻ đó, tức không có chữ cái nào xuất hiện từ "
            "hai lần trở lên. Bạn Phương Uyên vừa nghĩ ra một từ mới S và muốn biết ngay liệu bộ "
            "thẻ của mình có đủ ghép từ đó hay không?"
        ),
        "requirement": (
            "Cho xâu S chỉ gồm các chữ cái tiếng Anh in thường ('a'..'z'). Kiểm tra xem mọi chữ cái "
            "trong S có xuất hiện tối đa 1 lần hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu chữ cái thường S.",
        "outputDesc": "In ra YES nếu S không có chữ cái nào lặp lại, ngược lại in ra NO.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "sontra",
                "explanation": (
                    "Xâu sontra gồm sáu chữ cái s, o, n, t, r và a đều đôi một khác nhau. "
                    "Không có chữ cái nào xuất hiện quá một lần nên ta in YES."
                ),
            },
            {
                "input": "danang",
                "explanation": (
                    "Trong xâu danang, chữ cái a xuất hiện hai lần và chữ cái n cũng xuất hiện hai lần. "
                    "Do có ký tự bị lặp lại nên kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Đọc xâu chữ cái thường S và khởi tạo mảng đếm 26 phần tử bằng 0 tương ứng các chữ cái từ 'a' đến 'z'.",
            "Đặt cờ hop_le = True rồi duyệt từng ký tự ch trong S.",
            "Tính vị trí chi_so = ord(ch) - ord('a'): nếu đã đánh dấu rồi thì gán hop_le = False và dừng ngay vòng lặp, ngược lại đánh dấu đã xuất hiện.",
            "In YES nếu hop_le đúng, ngược lại in NO.",
        ],
        "solution": (
            "# Dùng mảng đánh dấu 26 chữ cái thường để phát hiện ký tự lặp trong O(N)\n"
            "s = input().strip()\n"
            "da_co = [0] * 26\n"
            "hop_le = True\n"
            "for ch in s:\n"
            "    idx = ord(ch) - 97\n"
            "    if da_co[idx] == 1:\n"
            "        hop_le = False\n"
            "        break\n"
            "    da_co[idx] = 1\n"
            "if hop_le:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("sontra", 1),
            ("danang", 1),
            ("camle", 1),
            ("hoavang", 1),
            ("abcdefghijklmnopqrstuvwxyz", 2),
            ("zyxwvutsrqponmlkjihgfedcba", 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abcdefghij", "c": 60}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "mnopqrstuvwxyz", "c": 80}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "danang", "c": 200}]}, 2),
            ("abcdefghijklmnopqrstuvwxyza", 2),
        ],
    },

    # 18. XK063
    {
        "id": "XK063",
        "title": "Đảo ngược thứ tự các nguyên âm",
        "filename": "DAONGUYENAM.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt câu lạc bộ Tiếng Anh kết hợp Tin học tại Trường Tiểu học Huỳnh Ngọc Huệ "
            "Văn Trỗi ở phường Ngũ Hành Sơn, cô giáo đưa ra trò chơi biến đổi từ vựng khá lạ mắt. "
            "Với mỗi xâu chữ cái thường S, học sinh phải giữ nguyên vị trí của mọi phụ âm, nhưng "
            "đảo ngược hoàn toàn thứ tự xuất hiện của năm nguyên âm a, e, i, o, u từ đầu xâu đến "
            "cuối xâu. Bạn Thiên Ân muốn áp dụng kỹ thuật hai con trỏ chạy từ hai đầu để biến đổi "
            "nhanh cả những xâu dài hàng trăm nghìn ký tự."
        ),
        "requirement": (
            "Cho xâu chữ cái thường S. Đảo ngược thứ tự xuất hiện của tất cả các nguyên âm "
            "('a', 'e', 'i', 'o', 'u') trong S và giữ nguyên vị trí mọi ký tự còn lại."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu chữ cái thường S.",
        "outputDesc": "In ra xâu thu được sau khi đảo ngược thứ tự các nguyên âm trong S.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "hocbai",
                "explanation": (
                    "Các nguyên âm theo thứ tự từ trái sang phải trong hocbai là o, a và i. "
                    "Đảo ngược chúng thành i, a, o rồi đặt lại vào đúng các vị trí nguyên âm cũ ta được hicbao."
                ),
            },
            {
                "input": "tinhoc",
                "explanation": (
                    "Xâu tinhoc chứa hai nguyên âm là i và o, còn các phụ âm t, n, h, c đứng yên. "
                    "Hoán đổi vị trí hai nguyên âm đó cho ta kết quả tonhic."
                ),
            },
        ],
        "steps": [
            "Chuyển xâu S thành danh sách ký tự ds để có thể đổi chỗ trực tiếp từng phần tử.",
            "Đặt hai con trỏ l = 0 ở đầu danh sách và r = len(ds) - 1 ở cuối danh sách.",
            "Trong khi l < r: dịch l sang phải cho đến khi gặp nguyên âm, dịch r sang trái cho đến khi gặp nguyên âm; nếu vẫn còn l < r thì hoán đổi ds[l] với ds[r] rồi tăng l, giảm r.",
            "Ghép danh sách ds thành xâu kết quả và in ra màn hình.",
        ],
        "solution": (
            "# Dùng kỹ thuật hai con trỏ từ hai đầu xâu để hoán đổi các nguyên âm a, e, i, o, u\n"
            "s = input().strip()\n"
            "ds = list(s)\n"
            "nguyen_am = 'aeiou'\n"
            "l = 0\n"
            "r = len(ds) - 1\n"
            "while l < r:\n"
            "    while l < r and ds[l] not in nguyen_am:\n"
            "        l += 1\n"
            "    while l < r and ds[r] not in nguyen_am:\n"
            "        r -= 1\n"
            "    if l < r:\n"
            "        ds[l], ds[r] = ds[r], ds[l]\n"
            "        l += 1\n"
            "        r -= 1\n"
            "print(''.join(ds))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("hocbai", 1),
            ("tinhoc", 1),
            ("bcdghk", 1),
            ("aeiou", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abecidofu", "c": 80}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "dananghoadep", "c": 100}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "xyzmn", "c": 200}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "uoiea", "c": 220}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "trungtamhoctap", "c": 90}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "aekmopiuz", "c": 140}]}, 2),
        ],
    },

    # 19. XK064
    {
        "id": "XK064",
        "title": "Vị trí đầu, cuối và tần suất ký tự",
        "filename": "VITRIKYTUC.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại câu lạc bộ lập trình Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, nhóm học "
            "sinh xây dựng công cụ tra cứu nhanh một ký tự mục tiêu C bên trong chuỗi văn bản dài S. "
            "Quy ước đánh số các ký tự trong S bắt đầu từ vị trí 1 ở ngoài cùng bên trái. Với mỗi "
            "yêu cầu tra cứu, dữ liệu luôn đảm bảo ký tự C xuất hiện ít nhất một lần trong S. "
            "Bạn Nhật Hào muốn tìm đồng thời ba thông số: vị trí đầu tiên, vị trí cuối cùng và "
            "tổng số lần xuất hiện của ký tự C."
        ),
        "requirement": (
            "Cho xâu ký tự S và một ký tự C (đảm bảo C xuất hiện ít nhất 1 lần trong S). "
            "Tìm vị trí xuất hiện đầu tiên (tính từ 1), vị trí xuất hiện cuối cùng (tính từ 1) "
            "và tổng số lần xuất hiện của C trong S."
        ),
        "inputDesc": (
            "Dòng 1 chứa xâu ký tự S (không chứa khoảng trắng). "
            "Dòng 2 chứa một ký tự duy nhất C."
        ),
        "outputDesc": "In ra ba số nguyên dương cách nhau một dấu cách lần lượt là vị trí đầu, vị trí cuối và số lần xuất hiện của C.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abacada\na",
                "explanation": (
                    "Ký tự a xuất hiện tại các vị trí 1, 3, 5 và 7 trong xâu abacada. "
                    "Do đó vị trí đầu tiên là 1, vị trí cuối cùng là 7 và tổng số lần xuất hiện là 4."
                ),
            },
            {
                "input": "tinhoctre\nt",
                "explanation": (
                    "Trong xâu tinhoctre, chữ t xuất hiện hai lần ở vị trí 1 và vị trí 7. "
                    "Ba giá trị cần in lần lượt là 1, 7 và 2."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S ở dòng 1 và ký tự cần tìm C ở dòng 2.",
            "Khởi tạo dau = 0, cuoi = 0 và dem = 0.",
            "Duyệt qua từng ký tự cùng chỉ số i (từ 1 đến |S|): mỗi khi ký tự bằng C thì tăng dem thêm 1, nếu dau == 0 thì gán dau = i, đồng thời luôn cập nhật cuoi = i.",
            "In ra ba giá trị dau, cuoi và dem cách nhau một dấu cách.",
        ],
        "solution": (
            "# Duyệt một lượt qua xâu S để ghi nhận vị trí đầu, vị trí cuối (1-based) và số lần xuất hiện của C\n"
            "s = input().strip()\n"
            "c = input().strip()\n"
            "dau = 0\n"
            "cuoi = 0\n"
            "dem = 0\n"
            "for i in range(len(s)):\n"
            "    if s[i] == c:\n"
            "        if dau == 0:\n"
            "            dau = i + 1\n"
            "        cuoi = i + 1\n"
            "        dem += 1\n"
            "print(dau, cuoi, dem)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "c = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abacada\na", 1),
            ("tinhoctre\nt", 1),
            ("z\nz", 1),
            ("hoaxuan2026\nx", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abcdefgh", "c": 100}, "c"]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "q", "c": 900}, "q"]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "mnopqrsm", "c": 150}, "m"]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "xyzabxyz", "c": 140}, "z"]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "danangcity", "c": 120}, "a"]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "12345k6789", "c": 130}, "k"]}, 2),
        ],
    },

    # 20. XK065
    {
        "id": "XK065",
        "title": "Tổng các số nguyên ẩn trong mật thư",
        "filename": "TONGSOTRONGXAU.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong hành trình giải mật thư của đội thiếu nhi xã Hòa Vang, mật mã mở rương kho báu "
            "được giấu bên trong một xâu ký tự S gồm chữ cái thường và chữ số viết liền nhau. "
            "Mỗi cụm chữ số đứng liên tiếp nhau tạo thành một số nguyên không âm, chẳng hạn trong "
            "xâu a12bc34d5 có ba số ẩn là 12, 34 và 5. Để mở được chiếc rương, cả đội phải cộng tất "
            "cả các số nguyên không âm tách ra từ xâu S. Bạn Gia Linh đang cần tính nhanh tổng mật mã "
            "này mà không bỏ sót số nào ở cuối xâu."
        ),
        "requirement": (
            "Cho xâu S gồm các chữ cái tiếng Anh in thường và chữ số '0'..'9'. "
            "Tách tất cả các dãy chữ số liên tiếp cực đại thành các số nguyên không âm rồi tính tổng của chúng."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S (không chứa khoảng trắng).",
        "outputDesc": "In ra một số nguyên không âm là tổng tất cả các số nguyên tách được từ xâu S.",
        "constraints": "1 <= |S| <= 10^5; mỗi số ẩn có giá trị không vượt quá 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "a12bc34d5",
                "explanation": (
                    "Ba cụm chữ số liên tiếp tách ra từ xâu là 12, 34 và 5. "
                    "Cộng chúng lại ta có 12 + 34 + 5 = 51."
                ),
            },
            {
                "input": "lop5a08b120",
                "explanation": (
                    "Các cụm chữ số xuất hiện trong xâu là 5, 08 (giá trị bằng 8) và 120. "
                    "Tổng của ba số này là 5 + 8 + 120 = 133."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S, khởi tạo biến tổng tong = 0 và số đang ghép hien_tai = 0.",
            "Duyệt lần lượt từng ký tự ch trong S: nếu ch là chữ số từ '0' đến '9' thì cập nhật hien_tai = hien_tai * 10 + int(ch).",
            "Ngược lại khi gặp chữ cái, cộng hien_tai vào tong rồi đặt lại hien_tai = 0.",
            "Sau khi duyệt hết xâu, nhớ cộng nốt hien_tai (nếu xâu kết thúc bằng chữ số) vào tong rồi in tong.",
        ],
        "solution": (
            "# Duyệt một lượt, tích lũy giá trị mỗi dãy chữ số liên tiếp và cộng vào tổng khi ngắt\n"
            "s = input().strip()\n"
            "tong = 0\n"
            "so = 0\n"
            "for ch in s:\n"
            "    if '0' <= ch <= '9':\n"
            "        so = so * 10 + (ord(ch) - 48)\n"
            "    else:\n"
            "        tong += so\n"
            "        so = 0\n"
            "tong += so\n"
            "print(tong)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("a12bc34d5", 1),
            ("lop5a08b120", 1),
            ("khongcosonao", 1),
            ("999", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "ab12cd345ef6", "c": 80}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "x100000y200000z", "c": 70}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "a007b000c999", "c": 100}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "k999999m", "c": 110}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "p1q2r3s4t5", "c": 130}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "m500n250p125", "c": 110}]}, 2),
        ],
    },

    # 21. XK066
    {
        "id": "XK066",
        "title": "Số dấu ngoặc ít nhất cần chèn để cân bằng",
        "filename": "THEMNGOACCANBANG.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành viết biểu thức số học tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường "
            "Hải Châu, bạn Hoàng Phúc gõ nhầm làm thiếu mất một số dấu ngoặc mở hoặc ngoặc đóng "
            "trong xâu S chỉ gồm hai ký tự '(' và ')'. Một dãy ngoặc được coi là cân bằng hợp lệ khi "
            "mỗi dấu mở ngoặc đều có một dấu đóng ngoặc tương ứng đứng sau nó và không bị chéo nhau. "
            "Hoàng Phúc muốn biết số lượng dấu ngoặc ít nhất cần chèn thêm vào các vị trí tùy ý trong "
            "S để thu được một dãy ngoặc cân bằng hợp lệ là bao nhiêu?"
        ),
        "requirement": (
            "Cho xâu S chỉ gồm các ký tự '(' và ')'. Tìm số lượng dấu ngoặc ít nhất cần thêm vào S "
            "(ở bất kỳ vị trí nào) để xâu trở thành dãy ngoặc cân bằng hợp lệ."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S chỉ gồm ký tự '(' và ')'.",
        "outputDesc": "In ra một số nguyên không âm là số dấu ngoặc ít nhất cần chèn thêm.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "())((",
                "explanation": (
                    "Cặp ngoặc đầu () đã tự khớp với nhau, sau đó còn dư một dấu ')' cần thêm một dấu '(' trước nó. "
                    "Cuối cùng hai dấu '((' ở cuối chưa đóng nên cần chèn thêm hai dấu ')', tổng cộng cần chèn ít nhất 1 + 2 = 3 dấu."
                ),
            },
            {
                "input": ")(()",
                "explanation": (
                    "Dấu ')' ở đầu không có ngoặc mở ghép cùng nên cần thêm 1 dấu '(', còn cặp () ở giữa đã khớp. "
                    "Dấu '(' còn dư ở vị trí thứ hai cần thêm 1 dấu ')', vậy tổng số dấu phải chèn là 2."
                ),
            },
        ],
        "steps": [
            "Đọc xâu ngoặc S và khởi tạo hai biến: mo = 0 (số ngoặc '(' đang chờ khớp) và can_them = 0 (số ngoặc '(' phải bổ sung cho các dấu ')' dư).",
            "Duyệt từng ký tự ch trong S: nếu ch == '(' thì tăng mo thêm 1.",
            "Nếu ch == ')': khi mo > 0 thì ghép cặp với một ngoặc mở sẵn có (giảm mo đi 1); khi mo == 0 thì dấu ')' này bị dư nên tăng can_them thêm 1.",
            "Kết thúc vòng lặp, tổng số dấu ngoặc ít nhất cần chèn chính là can_them + mo (cần thêm mo dấu ')' cho các ngoặc mở còn thừa).",
        ],
        "solution": (
            "# Duyệt O(N) đếm số ngoặc đóng dư không ghép được và số ngoặc mở còn lại cuối xâu\n"
            "s = input().strip()\n"
            "mo = 0\n"
            "can_them = 0\n"
            "for ch in s:\n"
            "    if ch == '(':\n"
            "        mo += 1\n"
            "    else:\n"
            "        if mo > 0:\n"
            "            mo -= 1\n"
            "        else:\n"
            "            can_them += 1\n"
            "print(can_them + mo)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("())((", 1),
            (")(()", 1),
            ("((()))", 1),
            (")))))", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "(((", "c": 400}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": ")))", "c": 350}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": ")(", "c": 600}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "(()))(", "c": 220}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "(())()", "c": 200}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": ")))(((", "c": 250}]}, 2),
        ],
    },

    # 22. XK067
    {
        "id": "XK067",
        "title": "Xâu giao chung dài nhất theo thứ tự từ điển",
        "filename": "GIAOHAIXAU.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tại góc trò chơi ngôn ngữ của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, hai "
            "bạn Bảo Ngọc và Anh Khoa mỗi người cầm một túi thẻ chữ cái thường biểu diễn bởi hai "
            "xâu A và B. Hai bạn muốn chọn ra tập chữ cái chung lớn nhất có ở cả hai túi, tính cả "
            "số lần lặp của mỗi chữ cái, rồi xếp theo thứ tự từ a đến z. Dữ liệu luôn đảm bảo có "
            "ít nhất một chữ cái chung. Xâu kết quả sau khi xếp là gì?"
        ),
        "requirement": (
            "Cho hai xâu chữ cái thường A và B (đảm bảo có ít nhất 1 chữ cái chung). "
            "Lập xâu dài nhất gồm các chữ cái chung của A và B (mỗi chữ cái c xuất hiện đúng "
            "min(số lần của c trong A, số lần của c trong B) lần) sắp theo thứ tự tăng dần từ 'a' đến 'z'."
        ),
        "inputDesc": (
            "Dòng 1 chứa xâu chữ cái thường A. "
            "Dòng 2 chứa xâu chữ cái thường B."
        ),
        "outputDesc": "In ra xâu các chữ cái chung sắp theo thứ tự từ điển tăng dần.",
        "constraints": "1 <= |A|, |B| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |A|, |B| <= 200.",
            "Subtest 2 (60%): 1 <= |A|, |B| <= 10^5.",
        ],
        "examples": [
            {
                "input": "banana\ncabana",
                "explanation": (
                    "Xâu banana có ba chữ a, một chữ b, hai chữ n; xâu cabana có ba chữ a, một chữ b, một chữ c và một chữ n. "
                    "Lấy số lần nhỏ hơn của từng chữ cái chung rồi xếp tăng dần ta được ba chữ a, một chữ b và một chữ n là aaabn."
                ),
            },
            {
                "input": "tinhoc\nhoctot",
                "explanation": (
                    "Hai xâu cùng có các chữ cái c, h, o và t với số lần chung nhỏ nhất đều bằng 1. "
                    "Sắp xếp bốn chữ cái này theo bảng chữ cái a..z ta nhận được chot."
                ),
            },
        ],
        "steps": [
            "Đọc hai xâu chữ cái thường A và B từ hai dòng đầu vào.",
            "Tạo hai mảng đếm tần suất dem_a và dem_b gồm 26 phần tử để đếm số lần xuất hiện từng chữ cái 'a'..'z' trong A và B.",
            "Duyệt mã chữ cái i từ 0 đến 25: lấy k = min(dem_a[i], dem_b[i]), nếu k > 0 thì nối chuỗi chr(97 + i) * k vào danh sách kết quả.",
            "Ghép các đoạn ký tự lại thành một xâu duy nhất rồi in ra màn hình.",
        ],
        "solution": (
            "# Đếm tần suất 26 chữ cái ở A và B rồi ghép theo thứ tự 'a'..'z' với số lần min(dem_a, dem_b)\n"
            "a = input().strip()\n"
            "b = input().strip()\n"
            "dem_a = [0] * 26\n"
            "dem_b = [0] * 26\n"
            "for ch in a:\n"
            "    dem_a[ord(ch) - 97] += 1\n"
            "for ch in b:\n"
            "    dem_b[ord(ch) - 97] += 1\n"
            "phan = []\n"
            "for i in range(26):\n"
            "    k = min(dem_a[i], dem_b[i])\n"
            "    if k > 0:\n"
            "        phan.append(chr(97 + i) * k)\n"
            "print(''.join(phan))"
        ),
        "starterCode": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("banana\ncabana", 1),
            ("tinhoc\nhoctot", 1),
            ("zzz\nazzb", 1),
            ("danang\nhoavang", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abcdefghij", "c": 80}, {"k": "rep", "u": "efghijklmn", "c": 70}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "aabbccdd", "c": 100}, {"k": "rep", "u": "bbccddaa", "c": 90}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "zyxwvut", "c": 120}, {"k": "rep", "u": "tuvwxy", "c": 110}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "mmmnno", "c": 150}, {"k": "rep", "u": "oonnmm", "c": 120}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "python", "c": 180}, {"k": "rep", "u": "tinhthong", "c": 130}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abcde", "c": 200}, {"k": "rep", "u": "edcba", "c": 160}]}, 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM DANH-SACH (7 bài: DL060 - DL066)
    # ------------------------------------------------------------------

    # 23. DL060
    {
        "id": "DL060",
        "title": "Tổng phần tử ở vị trí lẻ và vị trí chẵn",
        "filename": "TONGVITRILECHAN.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong ngày hội thu gom giấy vụn tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, N giỏ "
            "giấy của các tổ được xếp thành một hàng dài đánh số thứ tự từ 1 đến N. Đội sao đỏ chia "
            "công việc vận chuyển cho hai xe đẩy: xe thứ nhất gom toàn bộ các giỏ đứng ở vị trí lẻ "
            "1, 3, 5..., còn xe thứ hai gom những giỏ nằm tại vị trí chẵn 2, 4, 6.... Biết khối lượng "
            "từng giỏ giấy lần lượt là a_1, a_2, ..., a_N, bạn Quốc Bảo muốn tính nhanh tổng khối "
            "lượng mà mỗi xe đẩy sẽ chở."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N. Tính hai tổng: tổng các phần tử đứng ở "
            "vị trí lẻ (1, 3, 5, ...) và tổng các phần tử đứng ở vị trí chẵn (2, 4, 6, ...)."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là tổng vị trí lẻ và tổng vị trí chẵn.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n3 8 2 5 4",
                "explanation": (
                    "Các phần tử ở vị trí lẻ (1, 3, 5) là 3, 2 và 4 nên có tổng 3 + 2 + 4 = 9. "
                    "Các phần tử ở vị trí chẵn (2, 4) là 8 và 5 nên có tổng 8 + 5 = 13, ta in 9 13."
                ),
            },
            {
                "input": "4\n10 7 6 12",
                "explanation": (
                    "Hai phần tử tại vị trí 1 và 3 là 10 và 6 cho tổng 16. "
                    "Hai phần tử tại vị trí 2 và 4 là 7 và 12 cho tổng 19 nên màn hình xuất 16 19."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng phần tử N và danh sách a gồm N số nguyên dương.",
            "Khởi tạo hai biến tong_le = 0 và tong_chan = 0.",
            "Duyệt chỉ số i từ 0 đến N - 1: lưu ý chỉ số 0 tương ứng vị trí thứ 1 (lẻ), nên khi i chẵn thì cộng a[i] vào tong_le, ngược lại cộng a[i] vào tong_chan.",
            "In tong_le và tong_chan cách nhau một dấu cách.",
        ],
        "solution": (
            "# Duyệt dãy theo chỉ số 0-based: i chẵn là vị trí lẻ (1, 3, ...), i lẻ là vị trí chẵn (2, 4, ...)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong_le = 0\n"
            "tong_chan = 0\n"
            "for i in range(n):\n"
            "    if i % 2 == 0:\n"
            "        tong_le += a[i]\n"
            "    else:\n"
            "        tong_chan += a[i]\n"
            "print(tong_le, tong_chan)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n3 8 2 5 4", 1),
            ("4\n10 7 6 12", 1),
            ("2\n100 250", 1),
            ("7\n1 2 3 4 5 6 7", 1),
            ({"gen": "lines", "lines": ["500", {"k": "arith", "n": 500, "s": 1000, "d": 500}]}, 2),
            ({"gen": "lines", "lines": ["801", {"k": "cyc_num", "n": 801, "p": [1000000, 500000, 250000, 750000]}]}, 2),
            ({"gen": "lines", "lines": ["1000", {"k": "arith", "n": 1000, "s": 999999, "d": 0}]}, 2),
            ({"gen": "lines", "lines": ["1200", {"k": "mod", "n": 1200, "b": 17, "d": 131, "m": 500000, "o": 1000}]}, 2),
            ({"gen": "lcg", "n": 1400, "lo": 1, "hi": 1000000, "seed": 1101, "head": "1400\n"}, 2),
            ({"gen": "lcg", "n": 1500, "lo": 500000, "hi": 1000000, "seed": 1102, "head": "1500\n"}, 2),
        ],
    },

    # 24. DL061
    {
        "id": "DL061",
        "title": "Kiểm tra dãy có phần tử trùng lặp",
        "filename": "KTRATRUNGLAP.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trước giờ phát quà trung thu tại nhà văn hóa ở xã Hòa Tiến, anh phụ trách in ra N "
            "phiếu nhận quà có đánh mã số nguyên dương từ a_1 đến a_N. Để tránh xảy ra nhầm lẫn "
            "khi gọi tên, anh muốn rà soát nhanh xem trong toàn bộ danh sách N mã số vừa in có "
            "mã số nào vô tình bị in lặp lại từ hai lần trở lên hay không. Bạn Minh Khôi được giao "
            "kiểm tra tập mã phiếu này bằng máy tính. Liệu danh sách mã phiếu có chứa giá trị trùng "
            "lặp nào không?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N. Kiểm tra xem trong dãy có tồn tại ít nhất "
            "một giá trị xuất hiện từ 2 lần trở lên hay không."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra YES nếu dãy có ít nhất một giá trị xuất hiện từ 2 lần trở lên, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n4 9 2 9 7",
                "explanation": (
                    "Giá trị 9 xuất hiện hai lần tại vị trí thứ 2 và vị trí thứ 4 trong dãy. "
                    "Vì có phần tử bị trùng lặp nên màn hình in ra YES."
                ),
            },
            {
                "input": "4\n3 8 1 5",
                "explanation": (
                    "Bốn số 3, 8, 1 và 5 đều đôi một khác nhau, mỗi số chỉ xuất hiện đúng một lần. "
                    "Do đó dãy không có phần tử trùng lặp và kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và danh sách a gồm N phần tử.",
            "Khởi tạo tập hợp rỗng da_gap = set() và biến cờ trung = False.",
            "Duyệt từng phần tử x trong a: nếu x đã có trong da_gap thì gán trung = True và dừng vòng lặp; ngược lại thêm x vào da_gap.",
            "Sau vòng lặp, in YES nếu trung đúng, ngược lại in NO.",
        ],
        "solution": (
            "# Dùng tập hợp set để kiểm tra phần tử trùng lặp trong thời gian trung bình O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "da_gap = set()\n"
            "trung = False\n"
            "for x in a:\n"
            "    if x in da_gap:\n"
            "        trung = True\n"
            "        break\n"
            "    da_gap.add(x)\n"
            "if trung:\n"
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
            ("5\n4 9 2 9 7", 1),
            ("4\n3 8 1 5", 1),
            ("2\n500 500", 1),
            ("6\n11 22 33 44 55 66", 1),
            ({"gen": "lines", "lines": ["1000", {"k": "arith", "n": 1000, "s": 1, "d": 7}]}, 2),
            ({"gen": "lines", "lines": ["1200", {"k": "mod", "n": 1200, "b": 0, "d": 1, "m": 1199, "o": 1}]}, 2),
            ({"gen": "lines", "lines": ["1500", {"k": "arith", "n": 1500, "s": 999999, "d": -3}]}, 2),
            ({"gen": "lines", "lines": ["800", {"k": "cyc_num", "n": 800, "p": [100000, 200000, 300000]}]}, 2),
            ({"gen": "lcg", "n": 1000, "lo": 1, "hi": 1000000, "seed": 1103, "head": "1000\n"}, 2),
            ({"gen": "lcg", "n": 1500, "lo": 1, "hi": 1400, "seed": 1104, "head": "1500\n"}, 2),
        ],
    },

    # 25. DL062
    {
        "id": "DL062",
        "title": "Phần tử lớn hơn đầu tiên bên phải",
        "filename": "LONHONBENPHAI.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên triền đồi nhỏ gần trường học ở xã Bà Nà, N cột cờ có chiều cao nguyên dương "
            "a_1, a_2, ..., a_N được dựng thẳng hàng từ trái sang phải. Khi đứng tại mỗi cột cờ "
            "thứ i và nhìn về phía bên phải, bạn Gia Khánh muốn ghi lại chiều cao của cột cờ đầu "
            "tiên cao hơn hẳn cột cờ thứ i; nếu phía bên phải không có cột nào cao hơn thì ghi số 0. "
            "Vì số cột cờ có thể lên tới một trăm nghìn nên Gia Khánh muốn dùng ngăn xếp đơn điệu "
            "để tìm đủ N giá trị trong một lượt duyệt."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N. Với mỗi vị trí i từ 1 đến N, tìm giá trị "
            "của phần tử đầu tiên đứng bên phải i (j > i) thỏa mãn a_j > a_i; nếu không tồn tại thì ghi 0."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra N số nguyên trên một dòng cách nhau dấu cách là kết quả tương ứng cho từng vị trí từ 1 đến N.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n4 2 6 3 8",
                "explanation": (
                    "Bên phải số 4 có số 6 là số đầu tiên lớn hơn 4; bên phải số 2 cũng gặp 6 đầu tiên; bên phải 6 và 3 đều gặp 8. "
                    "Số 8 ở cuối không có phần tử nào đứng sau nên ghi 0, dãy kết quả là 6 6 8 8 0."
                ),
            },
            {
                "input": "4\n5 9 4 7",
                "explanation": (
                    "Số 5 gặp ngay 9 đứng kế bên lớn hơn nó, số 9 lớn nhất bên phải nên nhận 0, số 4 gặp số 7, còn số 7 đứng cuối nhận 0. "
                    "Kết quả in trên một dòng là 9 0 7 0."
                ),
            },
        ],
        "steps": [
            "Đọc N, danh sách a và khởi tạo mảng kết quả kq gồm N số 0 cùng ngăn xếp rỗng nx lưu các chỉ số đang chờ tìm số lớn hơn.",
            "Duyệt chỉ số i từ 0 đến N - 1: khi ngăn xếp còn phần tử và a[nx[-1]] < a[i] thì rút chỉ số đầu ngăn xếp idx ra và gán kq[idx] = a[i].",
            "Đẩy chỉ số i vào đỉnh ngăn xếp nx để chờ các phần tử phía sau xử lý.",
            "Sau khi duyệt hết dãy, in toàn bộ N giá trị trong mảng kq cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Dùng ngăn xếp đơn điệu giảm lưu các chỉ số chờ phần tử lớn hơn bên phải trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "kq = [0] * n\n"
            "nx = []\n"
            "for i in range(n):\n"
            "    while nx and a[nx[-1]] < a[i]:\n"
            "        idx = nx.pop()\n"
            "        kq[idx] = a[i]\n"
            "    nx.append(i)\n"
            "print(' '.join(map(str, kq)))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n4 2 6 3 8", 1),
            ("4\n5 9 4 7", 1),
            ("5\n9 7 5 3 1", 1),
            ("5\n4 4 4 4 9", 1),
            ({"gen": "lines", "lines": ["400", {"k": "arith", "n": 400, "s": 10, "d": 3}]}, 2),
            ({"gen": "lines", "lines": ["500", {"k": "arith", "n": 500, "s": 100000, "d": -100}]}, 2),
            ({"gen": "lines", "lines": ["600", {"k": "cyc_num", "n": 600, "p": [50, 30, 40, 20, 60, 10]}]}, 2),
            ({"gen": "lines", "lines": ["800", {"k": "mod", "n": 800, "b": 10, "d": 37, "m": 500, "o": 1000}]}, 2),
            ({"gen": "lcg", "n": 1000, "lo": 1, "hi": 1000000, "seed": 1105, "head": "1000\n"}, 2),
            ({"gen": "lcg", "n": 1200, "lo": 1, "hi": 100, "seed": 1106, "head": "1200\n"}, 2),
        ],
    },

    # 26. DL063
    {
        "id": "DL063",
        "title": "Đếm số lần lập kỷ lục mới",
        "filename": "KYLUCMOI.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong mùa giải chạy bộ học đường tại công viên ven sông thuộc phường An Hải, ban tổ "
            "chức ghi lại số bước chạy trong mỗi ngày tập luyện của đội điền kinh nhí suốt N ngày "
            "liên tiếp thành dãy a_1, a_2, ..., a_N. Ngày đầu tiên luôn được công nhận là kỷ lục mở "
            "màn; từ ngày thứ hai trở đi, một ngày lập kỷ lục mới nếu thành tích của ngày đó lớn hơn "
            "hẳn mọi ngày trước đó. Bạn Tấn Phát tò mò muốn biết cả đội đã tạo ra tổng cộng bao "
            "nhiêu kỷ lục suốt đợt tập luyện?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N. Đếm số lượng vị trí i (1 <= i <= N) "
            "sao cho a_i lớn hơn chặt tất cả các phần tử đứng trước nó (vị trí đầu tiên i = 1 luôn được tính)."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra một số nguyên dương là số lần lập kỷ lục mới trong dãy.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "6\n3 5 4 7 7 9",
                "explanation": (
                    "Ngày đầu đạt 3 là kỷ lục đầu tiên, sau đó các giá trị 5, 7 (ở vị trí thứ 4) và 9 đều vượt hẳn mức cao nhất trước đó. "
                    "Số 7 thứ hai chỉ bằng chứ không lớn hơn kỷ lục cũ nên tổng cộng có 4 kỷ lục."
                ),
            },
            {
                "input": "5\n8 6 9 2 10",
                "explanation": (
                    "Các mốc vượt trội so với mọi phần tử đứng trước là 8 (vị trí 1), 9 (vị trí 3) và 10 (vị trí 5). "
                    "Vì vậy số kỷ lục mới ghi nhận được là 3."
                ),
            },
        ],
        "steps": [
            "Đọc N và danh sách N số nguyên dương a.",
            "Khởi tạo kỷ lục hiện tại lon_nhat = a[0] và số kỷ lục dem = 1 (tính phần tử đầu tiên).",
            "Duyệt phần tử a[i] từ chỉ số 1 đến N - 1: nếu a[i] > lon_nhat thì cập nhật lon_nhat = a[i] và tăng dem thêm 1.",
            "In ra giá trị dem sau khi kết thúc vòng lặp.",
        ],
        "solution": (
            "# Theo dõi giá trị lớn nhất từ đầu dãy và đếm số lần gặp phần tử lớn hơn chặt\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "lon_nhat = a[0]\n"
            "dem = 1\n"
            "for i in range(1, n):\n"
            "    if a[i] > lon_nhat:\n"
            "        lon_nhat = a[i]\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n3 5 4 7 7 9", 1),
            ("5\n8 6 9 2 10", 1),
            ("1\n42", 1),
            ("5\n9 9 9 9 9", 1),
            ({"gen": "lines", "lines": ["500", {"k": "arith", "n": 500, "s": 100, "d": 5}]}, 2),
            ({"gen": "lines", "lines": ["700", {"k": "arith", "n": 700, "s": 900000, "d": -10}]}, 2),
            ({"gen": "lines", "lines": ["1000", {"k": "cyc_num", "n": 1000, "p": [10, 50, 30, 80, 20]}]}, 2),
            ({"gen": "lines", "lines": ["1200", {"k": "mod", "n": 1200, "b": 1, "d": 97, "m": 100000, "o": 10}]}, 2),
            ({"gen": "lcg", "n": 1400, "lo": 1, "hi": 1000000, "seed": 1107, "head": "1400\n"}, 2),
            ({"gen": "lcg", "n": 1500, "lo": 1, "hi": 50000, "seed": 1108, "head": "1500\n"}, 2),
        ],
    },

    # 27. DL064
    {
        "id": "DL064",
        "title": "Đếm đoạn con không vượt ngưỡng",
        "filename": "DOANNHONHONGUONG.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại trạm quan trắc thời tiết học đường ở phường Liên Chiểu, cảm biến đo lượng mưa trong "
            "N khung giờ liên tiếp và lưu thành dãy N số nguyên dương a_1, a_2, ..., a_N có thể lên "
            "tới một tỷ đơn vị nhỏ. Một khoảng thời gian liên tiếp từ khung giờ l đến r (1 <= l <= r <= N) "
            "được đánh giá là an toàn nếu lượng mưa ở mọi khung giờ trong đoạn đó đều không vượt quá "
            "ngưỡng cảnh báo T. Bạn Bảo Long cần đếm thật nhanh tổng số đoạn con liên tiếp an toàn "
            "trong cả đợt theo dõi."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N và ngưỡng nguyên dương T. "
            "Đếm tổng số đoạn con liên tiếp [l, r] (1 <= l <= r <= N) sao cho mọi phần tử a_i "
            "trong đoạn đều thỏa mãn a_i <= T."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và T cách nhau dấu cách. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là tổng số đoạn con liên tiếp có mọi phần tử <= T.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i, T <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= a_i, T <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i, T <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 4\n2 4 6 1 3",
                "explanation": (
                    "Giá trị 6 vượt ngưỡng 4 nên tách dãy thành hai cụm hợp lệ là [2, 4] dài 2 và [1, 3] dài 2. "
                    "Mỗi cụm dài 2 tạo ra 2 * 3 / 2 = 3 đoạn con nên tổng cộng có 3 + 3 = 6 đoạn con thỏa mãn."
                ),
            },
            {
                "input": "4 5\n5 2 8 3",
                "explanation": (
                    "Cụm hợp lệ đầu tiên là [5, 2] sinh ra 3 đoạn con là [5], [2] và [5, 2], còn cụm sau [3] sinh thêm 1 đoạn con. "
                    "Tổng số đoạn con an toàn thu được bằng 3 + 1 = 4."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, T ở dòng 1 và danh sách N số nguyên dương a ở dòng 2.",
            "Khởi tạo độ dài chuỗi hợp lệ hiện tại dai = 0 và tổng số đoạn con tong = 0.",
            "Duyệt từng phần tử x trong a: nếu x <= T thì tăng dai thêm 1 rồi cộng dai vào tong (vì có thêm đúng dai đoạn con mới kết thúc tại vị trí hiện tại); ngược lại đặt lại dai = 0.",
            "In giá trị tong sau khi duyệt xong toàn bộ dãy.",
        ],
        "solution": (
            "# Duyệt một lượt O(N): đếm độ dài dãy phần tử <= T liên tiếp và cộng dồn số đoạn con kết thúc tại mỗi vị trí\n"
            "n, t = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "dai = 0\n"
            "tong = 0\n"
            "for x in a:\n"
            "    if x <= t:\n"
            "        dai += 1\n"
            "        tong += dai\n"
            "    else:\n"
            "        dai = 0\n"
            "print(tong)"
        ),
        "starterCode": (
            "n, t = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 4\n2 4 6 1 3", 1),
            ("4 5\n5 2 8 3", 1),
            ("5 1\n2 3 4 5 6", 1),
            ("6 10\n10 10 10 10 10 10", 1),
            ({"gen": "lines", "lines": ["500 1000000000", {"k": "arith", "n": 500, "s": 1000000, "d": 1000000}]}, 2),
            ({"gen": "lines", "lines": ["800 500000000", {"k": "cyc_num", "n": 800, "p": [100000000, 500000000, 900000000, 200000000]}]}, 2),
            ({"gen": "lines", "lines": ["1000 700000000", {"k": "mod", "n": 1000, "b": 0, "d": 123456789, "m": 1000000000, "o": 1}]}, 2),
            ({"gen": "lines", "lines": ["1200 1000000000", {"k": "arith", "n": 1200, "s": 1000000000, "d": 0}]}, 2),
            ({"gen": "lcg", "n": 1400, "lo": 1, "hi": 1000000000, "seed": 1109, "head": "1400 800000000\n"}, 2),
            ({"gen": "lcg", "n": 1500, "lo": 1, "hi": 1000000000, "seed": 1110, "head": "1500 300000000\n"}, 2),
        ],
    },

    # 28. DL065
    {
        "id": "DL065",
        "title": "Đếm cặp phần tử có tổng chia hết cho K",
        "filename": "CAPTONGCHIAK_DS.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Ở câu lạc bộ Robot nhí tại phường Ngũ Hành Sơn, thầy giáo chuẩn bị N linh kiện mang "
            "trọng số năng lượng lớn a_1, a_2, ..., a_N để ghép thành bộ pin đôi cân bằng. Hai "
            "linh kiện khác vị trí (i < j) ghép thành bộ pin đạt chuẩn khi tổng a_i + a_j chia hết "
            "cho hằng số K. Vì N rất lớn nên thử từng cặp bằng hai vòng lặp sẽ quá chậm. Bạn Trọng "
            "Nhân muốn phân loại theo số dư chia K để đếm nhanh số bộ pin đạt chuẩn."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N và số nguyên dương K. "
            "Đếm số cặp chỉ số (i, j) với 1 <= i < j <= N sao cho tổng a_i + a_j chia hết cho K."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và K cách nhau dấu cách. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là số cặp chỉ số có tổng chia hết cho K.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^9; 2 <= K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i <= 10^4; 2 <= K <= 200.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^9; 2 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "5 4\n1 3 2 6 4",
                "explanation": (
                    "Các cặp chỉ số có tổng chia hết cho 4 gồm (1, 2) ứng với 1 + 3 = 4 và (3, 4) ứng với 2 + 6 = 8. "
                    "Mọi cặp khác đều không chia hết cho 4 nên tổng số cặp là 2."
                ),
            },
            {
                "input": "5 3\n3 6 9 1 2",
                "explanation": (
                    "Ba số 3, 6, 9 đều chia hết cho 3 nên ghép đôi với nhau tạo ra 3 cặp là (3, 6), (3, 9) và (6, 9). "
                    "Thêm cặp (1, 2) có tổng bằng 3 chia hết cho 3 nên tất cả có 4 cặp thỏa mãn."
                ),
            },
        ],
        "steps": [
            "Đọc N, K ở dòng 1 và danh sách N số nguyên dương a ở dòng 2.",
            "Tạo mảng dem gồm K phần tử bằng 0 để đếm số phần tử đã duyệt có từng số dư 0, 1, ..., K - 1 khi chia cho K.",
            "Duyệt từng phần tử x trong a: tính số dư r = x % K, số dư cần ghép cặp là can = (K - r) % K; cộng dem[can] vào kết quả rồi tăng dem[r] thêm 1.",
            "In tổng số cặp thu được sau khi duyệt hết dãy.",
        ],
        "solution": (
            "# Đếm đồng dư theo modulo K trong một lượt O(N + K) để ghép cặp có tổng chia hết cho K\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "dem = [0] * k\n"
            "so_cap = 0\n"
            "for x in a:\n"
            "    du = x % k\n"
            "    can = (k - du) % k\n"
            "    so_cap += dem[can]\n"
            "    dem[du] += 1\n"
            "print(so_cap)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 4\n1 3 2 6 4", 1),
            ("5 3\n3 6 9 1 2", 1),
            ("4 5\n1 1 2 2", 1),
            ("6 2\n10 20 30 40 50 60", 1),
            ({"gen": "lines", "lines": ["600 1000", {"k": "arith", "n": 600, "s": 500, "d": 1000}]}, 2),
            ({"gen": "lines", "lines": ["800 99991", {"k": "cyc_num", "n": 800, "p": [100000000, 99991000, 1, 99990]}]}, 2),
            ({"gen": "lines", "lines": ["1000 7", {"k": "arith", "n": 1000, "s": 100000000, "d": 1}]}, 2),
            ({"gen": "lines", "lines": ["1200 100000", {"k": "arith", "n": 1200, "s": 100000, "d": 100000}]}, 2),
            ({"gen": "lcg", "n": 1400, "lo": 1, "hi": 1000000000, "seed": 1111, "head": "1400 12\n"}, 2),
            ({"gen": "lcg", "n": 1500, "lo": 1, "hi": 1000000000, "seed": 1112, "head": "1500 97\n"}, 2),
        ],
    },

    # 29. DL066
    {
        "id": "DL066",
        "title": "Giá trị lớn nhất và nhỏ nhất sau cập nhật đoạn",
        "filename": "MANGHIEUMINMAX.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Tại vườn ươm cây xanh học đường thuộc phường Cẩm Lệ, có N luống hoa xếp thành hàng "
            "đánh số từ 1 đến N với lượng nước tưới ban đầu lần lượt là a_1, a_2, ..., a_N đơn vị. "
            "Trong tuần lễ chăm sóc cây, hệ thống tưới tự động thực hiện Q đợt bơm bổ sung; mỗi "
            "đợt tưới đều thêm v đơn vị nước vào toàn bộ các luống liên tiếp từ vị trí l đến r. "
            "Bạn Hải Đăng cần áp dụng mảng hiệu để xử lý nhanh cả trăm nghìn đợt tưới rồi báo cáo "
            "lượng nước ở luống nhiều nhất và luống ít nhất sau Q đợt."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N và Q thao tác cập nhật đoạn dạng (l, r, v): "
            "cộng thêm v vào mọi phần tử a_i với l <= i <= r. Sau khi thực hiện đủ Q thao tác, "
            "in giá trị lớn nhất của dãy ở dòng 1 và giá trị nhỏ nhất của dãy ở dòng 2."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và Q cách nhau dấu cách. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách. "
            "Q dòng tiếp theo, mỗi dòng ghi ba số nguyên dương l, r, v (1 <= l <= r <= N)."
        ),
        "outputDesc": (
            "Gồm 2 dòng: dòng 1 in giá trị lớn nhất của dãy sau Q thao tác, "
            "dòng 2 in giá trị nhỏ nhất của dãy sau Q thao tác."
        ),
        "constraints": "1 <= N, Q <= 10^5; 1 <= a_i, v <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, Q <= 200; 1 <= a_i, v <= 10^4.",
            "Subtest 2 (60%): 1 <= N, Q <= 10^5; 1 <= a_i, v <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 2\n2 4 1 3 5\n1 3 4\n2 5 2",
                "explanation": (
                    "Sau đợt 1 cộng 4 cho vị trí 1..3, dãy trở thành [6, 8, 5, 3, 5]. "
                    "Sau đợt 2 cộng 2 cho vị trí 2..5, dãy cuối cùng là [6, 10, 7, 5, 7] có giá trị lớn nhất là 10 và nhỏ nhất là 5."
                ),
            },
            {
                "input": "4 3\n10 8 6 12\n1 2 5\n3 4 3\n2 3 4",
                "explanation": (
                    "Cộng dồn ba đợt tưới ta thu được lượng nước từng luống lần lượt là 15, 17, 13 và 15. "
                    "Vậy dòng 1 in giá trị lớn nhất 17 và dòng 2 in giá trị nhỏ nhất 13."
                ),
            },
        ],
        "steps": [
            "Đọc N, Q ở dòng 1 và danh sách N số ban đầu a ở dòng 2.",
            "Khởi tạo mảng hiệu hieu gồm N + 2 số 0 để ghi nhận biến thiên cộng thêm trên từng đoạn.",
            "Với mỗi truy vấn (l, r, v) trong Q dòng kế tiếp, tăng hieu[l] thêm v và giảm hieu[r + 1] đi v trong O(1).",
            "Duyệt i từ 1 đến N tính tổng cộng dồn cong += hieu[i], tính giá trị mới val = a[i - 1] + cong rồi cập nhật giá trị lớn nhất và nhỏ nhất để in trên 2 dòng.",
        ],
        "solution": (
            "# Dùng mảng hiệu (difference array) xử lý mỗi cập nhật đoạn O(1) và cộng dồn O(N)\n"
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "hieu = [0] * (n + 2)\n"
            "for _ in range(q):\n"
            "    l, r, v = map(int, input().split())\n"
            "    hieu[l] += v\n"
            "    hieu[r + 1] -= v\n"
            "cong = 0\n"
            "lon_nhat = -1\n"
            "nho_nhat = -1\n"
            "for i in range(1, n + 1):\n"
            "    cong += hieu[i]\n"
            "    val = a[i - 1] + cong\n"
            "    if lon_nhat == -1 or val > lon_nhat:\n"
            "        lon_nhat = val\n"
            "    if nho_nhat == -1 or val < nho_nhat:\n"
            "        nho_nhat = val\n"
            "print(lon_nhat)\n"
            "print(nho_nhat)"
        ),
        "starterCode": (
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2\n2 4 1 3 5\n1 3 4\n2 5 2", 1),
            ("4 3\n10 8 6 12\n1 2 5\n3 4 3\n2 3 4", 1),
            ("1 2\n50\n1 1 25\n1 1 75", 1),
            ("6 3\n1 2 3 4 5 6\n1 6 10\n2 5 20\n3 4 30", 1),
            (
                {
                    "gen": "rows",
                    "head": "300 300\n" + " ".join(str(100000 + i * 1000) for i in range(300)),
                    "n": 300,
                    "cols": [
                        {"k": "mod", "n": 300, "b": 0, "d": 1, "m": 150, "o": 1},
                        {"k": "mod", "n": 300, "b": 0, "d": 1, "m": 150, "o": 151},
                        {"k": "arith", "n": 300, "s": 1000000, "d": 50000},
                    ],
                },
                2,
            ),
            (
                {
                    "gen": "rows",
                    "head": "400 400\n" + " ".join(str(500000000) for i in range(400)),
                    "n": 400,
                    "cols": [
                        {"k": "arith", "n": 400, "s": 1, "d": 0},
                        {"k": "arith", "n": 400, "s": 400, "d": 0},
                        {"k": "arith", "n": 400, "s": 1000000000, "d": 0},
                    ],
                },
                2,
            ),
            (
                {
                    "gen": "rows",
                    "head": "500 500\n" + " ".join(str(1 + (i * 37) % 1000000) for i in range(500)),
                    "n": 500,
                    "cols": [
                        {"k": "mod", "n": 500, "b": 0, "d": 7, "m": 250, "o": 1},
                        {"k": "mod", "n": 500, "b": 0, "d": 11, "m": 250, "o": 251},
                        {"k": "mod", "n": 500, "b": 0, "d": 1234567, "m": 900000000, "o": 1000000},
                    ],
                },
                2,
            ),
            (
                {
                    "gen": "rows",
                    "head": "600 400\n" + " ".join(str(1000000000 - i * 100000) for i in range(600)),
                    "n": 400,
                    "cols": [
                        {"k": "arith", "n": 400, "s": 1, "d": 1},
                        {"k": "arith", "n": 400, "s": 201, "d": 1},
                        {"k": "cyc_num", "n": 400, "p": [100000000, 200000000, 300000000, 400000000]},
                    ],
                },
                2,
            ),
            (
                {
                    "gen": "rows",
                    "head": "800 600\n" + " ".join(str(1000 + (i % 10) * 100000000) for i in range(800)),
                    "n": 600,
                    "cols": [
                        {"k": "mod", "n": 600, "b": 0, "d": 3, "m": 400, "o": 1},
                        {"k": "mod", "n": 600, "b": 0, "d": 5, "m": 400, "o": 401},
                        {"k": "cyc_num", "n": 600, "p": [500000000, 999999999, 123456789]},
                    ],
                },
                2,
            ),
            (
                {
                    "gen": "rows",
                    "head": "1000 800\n" + " ".join(str(1 + (i * 997) % 1000000000) for i in range(1000)),
                    "n": 800,
                    "cols": [
                        {"k": "mod", "n": 800, "b": 0, "d": 13, "m": 500, "o": 1},
                        {"k": "mod", "n": 800, "b": 0, "d": 17, "m": 500, "o": 501},
                        {"k": "mod", "n": 800, "b": 0, "d": 9876543, "m": 1000000000, "o": 1},
                    ],
                },
                2,
            ),
        ],
    },
]
