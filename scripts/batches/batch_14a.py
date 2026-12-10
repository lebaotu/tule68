# -*- coding: utf-8 -*-
"""
Đợt 14a: 28 bài gốc mới của ngân hàng Tin học trẻ Bảng A1 (Python)
Phủ 4 nhóm: so-hoc (SH082–SH088), chu-so (CS082–CS088),
xau-ky-tu (XK082–XK088), danh-sach (DL082–DL088).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM SO-HOC (7 bài: SH082 - SH088)
    # ------------------------------------------------------------------

    # 1. SH082
    {
        "id": "SH082",
        "title": "Số có tổng chữ số bằng số lượng ước",
        "filename": "TONGCSBANGSOUOC.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Chiều thứ năm, câu lạc bộ Toán vui của trường tiểu học tại phường Hải Châu tổ chức "
            "trò chơi bốc thăm thẻ số may mắn trên sân trường rợp bóng phượng. Ban tổ chức quy "
            "định một thẻ mang số nguyên dương N được gọi là thẻ cân bằng khi tổng các chữ số "
            "của N đúng bằng tổng số lượng ước nguyên dương của nó, chẳng hạn số 2, số 11 hay "
            "số 36. Bảo Ngọc vừa rút được tấm thẻ ghi số N từ chiếc hộp gỗ. Tấm thẻ Bảo Ngọc "
            "đang cầm có phải là thẻ cân bằng hay không?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem tổng các chữ số trong biểu diễn thập phân của N "
            "có bằng đúng tổng số lượng ước nguyên dương của N hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu tổng chữ số của N bằng số lượng ước nguyên dương của N, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "36",
                "explanation": (
                    "Số 36 có tổng các chữ số là 3 + 6 = 9. "
                    "Tập các ước nguyên dương của 36 gồm 1, 2, 3, 4, 6, 9, 12, 18 và 36, tất cả có đúng 9 ước. "
                    "Vì hai giá trị cùng bằng 9 nên chương trình in YES."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Tổng các chữ số của 12 bằng 1 + 2 = 3. "
                    "Trong khi đó, 12 có 6 ước nguyên dương là 1, 2, 3, 4, 6 và 12 nên khác với 3, dẫn đến đáp án là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và tính tổng các chữ số bằng cách chia lấy dư cho 10 lặp đi lặp lại.",
            "Đếm số lượng ước nguyên dương của N bằng vòng lặp duyệt u từ 1 đến căn bậc hai của N: mỗi ước u đóng góp thêm 1 (nếu u * u == N) hoặc 2 (nếu u và N // u khác nhau).",
            "So sánh tổng chữ số vừa tính với tổng số lượng ước để in ra YES hoặc NO.",
        ],
        "solution": (
            "# Tính tổng các chữ số và đếm số lượng ước nguyên dương của N rồi so sánh\n"
            "n = int(input())\n"
            "tong_cs = 0\n"
            "tam = n\n"
            "while tam > 0:\n"
            "    tong_cs += tam % 10\n"
            "    tam //= 10\n"
            "so_uoc = 0\n"
            "u = 1\n"
            "while u * u <= n:\n"
            "    if n % u == 0:\n"
            "        if u * u == n:\n"
            "            so_uoc += 1\n"
            "        else:\n"
            "            so_uoc += 2\n"
            "    u += 1\n"
            "if tong_cs == so_uoc:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("36", 1),
            ("12", 1),
            ("1", 1),
            ("11", 1),
            ("12345", 2),
            ("720720", 2),
            ("990114", 2),
            ("990374", 2),
            ("990468", 2),
            ("999983", 2),
        ],
    },

    # 2. SH083
    {
        "id": "SH083",
        "title": "Tổng các ước chẵn và tổng các ước lẻ",
        "filename": "TONGUOCCHANLE.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành phân loại đồ dùng học tập tại thư viện phường Thanh Khê, "
            "cô thư viện giao cho Minh Quân N chiếc nhãn sách giống hệt nhau. Minh Quân liệt "
            "kê mọi cách chia đều N chiếc nhãn thành các xấp bằng nhau sao cho số nhãn mỗi xấp "
            "là một ước nguyên dương của N. Sau đó, cậu tách các ước tìm được làm hai giỏ: "
            "giỏ xanh gom toàn bộ ước chẵn và giỏ vàng gom toàn bộ ước lẻ để tính tổng riêng "
            "từng giỏ. Hai tổng mà Minh Quân ghi vào sổ là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính hai giá trị: tổng tất cả các ước nguyên dương chẵn "
            "của N và tổng tất cả các ước nguyên dương lẻ của N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là tổng các ước chẵn và tổng các ước lẻ của N.",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Các ước nguyên dương của 12 gồm 1, 2, 3, 4, 6 và 12. "
                    "Tổng các ước chẵn là 2 + 4 + 6 + 12 = 24, còn tổng các ước lẻ là 1 + 3 = 4 nên kết quả là 24 4."
                ),
            },
            {
                "input": "18",
                "explanation": (
                    "Số 18 chia hết cho các số 1, 2, 3, 6, 9 và 18. "
                    "Cộng riêng hai nhóm ta thu được tổng ước chẵn 2 + 6 + 18 = 26 và tổng ước lẻ 1 + 3 + 9 = 13."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo hai biến tổng tong_chan = 0, tong_le = 0.",
            "Duyệt biến d từ 1 đến căn bậc hai của N: mỗi khi N chia hết cho d, ta xét ước d và ước đôi k = N // d.",
            "Kiểm tra tính chẵn lẻ của d để cộng vào tong_chan hoặc tong_le; nếu k khác d thì tiếp tục cộng k vào đúng nhóm tương ứng.",
            "In hai giá trị tong_chan và tong_le cách nhau bởi một khoảng trắng.",
        ],
        "solution": (
            "# Duyệt các cặp ước tới căn bậc hai của N và cộng dồn riêng tổng ước chẵn, ước lẻ\n"
            "n = int(input())\n"
            "tong_chan = 0\n"
            "tong_le = 0\n"
            "d = 1\n"
            "while d * d <= n:\n"
            "    if n % d == 0:\n"
            "        if d % 2 == 0:\n"
            "            tong_chan += d\n"
            "        else:\n"
            "            tong_le += d\n"
            "        k = n // d\n"
            "        if k != d:\n"
            "            if k % 2 == 0:\n"
            "                tong_chan += k\n"
            "            else:\n"
            "                tong_le += k\n"
            "    d += 1\n"
            "print(tong_chan, tong_le)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12", 1),
            ("18", 1),
            ("25", 1),
            ("1000", 1),
            ("65536", 2),
            ("123456", 2),
            ("360360", 2),
            ("720720", 2),
            ("999983", 2),
            ("1000000", 2),
        ],
    },

    # 3. SH084
    {
        "id": "SH084",
        "title": "Số có nhiều ước nhất trong đoạn",
        "filename": "SONHIEUUOCNHAT.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật ở nhà sinh hoạt cộng đồng phường Sơn Trà, các bạn học sinh lớp Năm "
            "tham gia thử thách xếp mô hình thuyền buồm từ các thanh gỗ được đánh mã liên tiếp "
            "từ L đến R. Với mỗi mã số x trong đoạn này, số cách chia đều thanh gỗ thành các "
            "khúc bằng nhau chính là số ước nguyên dương của x. Gia Hân muốn chọn ra mã số có "
            "nhiều ước nguyên dương nhất để làm mô hình trung tâm, và nếu nhiều mã hòa nhau "
            "thì ưu tiên mã nhỏ nhất. Mã số Gia Hân chọn là số nào?"
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R. Tìm số nguyên dương x nằm trong đoạn [L, R] có "
            "số lượng ước nguyên dương lớn nhất; nếu có nhiều số đạt cùng số ước lớn nhất "
            "thì chọn số nhỏ nhất."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi một dấu cách.",
        "outputDesc": "In ra một số nguyên dương là số có nhiều ước nhất trong đoạn [L, R] theo quy tắc đề bài.",
        "constraints": "1 <= L <= R <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 500.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^5.",
        ],
        "examples": [
            {
                "input": "10 15",
                "explanation": (
                    "Số lượng ước của từng số từ 10 đến 15 lần lượt là 4 (số 10), 2 (số 11), "
                    "6 (số 12), 2 (số 13), 4 (số 14) và 4 (số 15). "
                    "Do số 12 đạt nhiều ước nhất với 6 ước nên đáp án là 12."
                ),
            },
            {
                "input": "6 10",
                "explanation": (
                    "Trong đoạn từ 6 đến 10, các số 6, 8 và 10 cùng có 4 ước nguyên dương, nhiều hơn 7 (2 ước) và 9 (3 ước). "
                    "Vì ưu tiên số nhỏ nhất khi hòa nên màn hình in ra 6."
                ),
            },
        ],
        "steps": [
            "Đọc hai cận L, R và tạo mảng dem gồm R + 1 phần tử khởi tạo bằng 0 để lưu số ước của từng số.",
            "Dùng sàng đếm ước theo căn bậc hai: với mỗi i từ 1 đến căn bậc hai của R, cộng 1 vào dem[i * i] rồi cộng 2 vào dem[j] với mọi bội j = i * i + i, i * i + 2*i, ... <= R.",
            "Duyệt x từ L đến R và chỉ cập nhật đáp án khi dem[x] lớn hơn hẳn kỷ lục hiện tại để tự động giữ lại số nhỏ nhất nếu bằng nhau.",
            "In số nguyên dương tìm được ra màn hình.",
        ],
        "solution": (
            "# Dùng sàng đếm số ước theo từng cặp ước trong O(R log R) rồi tìm số tốt nhất trên [L, R]\n"
            "l, r = map(int, input().split())\n"
            "dem = [0] * (r + 1)\n"
            "i = 1\n"
            "while i * i <= r:\n"
            "    dem[i * i] += 1\n"
            "    for j in range(i * i + i, r + 1, i):\n"
            "        dem[j] += 2\n"
            "    i += 1\n"
            "best_x = l\n"
            "best_d = dem[l]\n"
            "for x in range(l + 1, r + 1):\n"
            "    if dem[x] > best_d:\n"
            "        best_d = dem[x]\n"
            "        best_x = x\n"
            "print(best_x)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 15", 1),
            ("6 10", 1),
            ("1 100", 1),
            ("200 500", 1),
            ("1 10000", 2),
            ("10000 30000", 2),
            ("50000 60000", 2),
            ("70000 90000", 2),
            ("99900 100000", 2),
            ("1 100000", 2),
        ],
    },

    # 4. SH085
    {
        "id": "SH085",
        "title": "Kiểm tra số mạnh mẽ",
        "filename": "SOMANHME.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Tại buổi sinh hoạt STEM cuối tuần ở phường An Hải, thầy hướng dẫn giới thiệu một "
            "khái niệm thú vị gọi là số mạnh mẽ: số nguyên dương N lớn hơn 1 thỏa mãn hễ có "
            "ước nguyên tố p nào chia hết N thì bình phương p nhân p cũng phải là ước của N, "
            "như 4, 8, 9, 36 hay 72. Nhóm của Hoàng Anh đang thiết kế khóa mật mã cho mô hình "
            "hộp tiết kiệm thông minh bằng một số nguyên dương N. Liệu mã số N của nhóm có đạt "
            "tiêu chuẩn số mạnh mẽ hay không?"
        ),
        "requirement": (
            "Cho số nguyên dương N lớn hơn 1. Kiểm tra xem N có phải là số mạnh mẽ hay không "
            "(với mọi ước nguyên tố p của N, p^2 cũng chia hết N)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số mạnh mẽ, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "72",
                "explanation": (
                    "Phân tích thừa số nguyên tố ta có 72 = 2^3 * 3^2. "
                    "Mọi ước nguyên tố của 72 là 2 và 3 đều xuất hiện với số mũ từ 2 trở lên nên 72 là số mạnh mẽ, in YES."
                ),
            },
            {
                "input": "60",
                "explanation": (
                    "Ta phân tích được 60 = 2^2 * 3^1 * 5^1. "
                    "Do ước nguyên tố 3 chỉ có số mũ bằng 1 nên 3^2 = 9 không chia hết 60, vì vậy đáp án là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N, đặt biến phụ m = N và cờ hop_le = True.",
            "Duyệt các ước thử p từ 2 đến căn bậc hai của m: khi m chia hết cho p, đếm số mũ e của p bằng cách chia liên tiếp m cho p.",
            "Nếu tìm thấy một ước nguyên tố có số mũ e nhỏ hơn 2 thì gán hop_le = False và dừng vòng lặp ngay.",
            "Sau vòng lặp, nếu phần dư m vẫn lớn hơn 1 thì đó là một thừa số nguyên tố có số mũ đúng bằng 1 nên cũng gán hop_le = False; cuối cùng in YES hoặc NO.",
        ],
        "solution": (
            "# Phân tích thừa số nguyên tố của N và kiểm tra mọi số mũ đều >= 2\n"
            "n = int(input())\n"
            "m = n\n"
            "hop_le = True\n"
            "p = 2\n"
            "while p * p <= m:\n"
            "    if m % p == 0:\n"
            "        mu = 0\n"
            "        while m % p == 0:\n"
            "            m //= p\n"
            "            mu += 1\n"
            "        if mu < 2:\n"
            "            hop_le = False\n"
            "            break\n"
            "    p += 1\n"
            "if m > 1:\n"
            "    hop_le = False\n"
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
            ("72", 1),
            ("60", 1),
            ("108", 1),
            ("999", 1),
            ("10000", 2),
            ("125000", 2),
            ("950625", 2),
            ("954529", 2),
            ("999983", 2),
            ("1000000", 2),
        ],
    },

    # 5. SH086
    {
        "id": "SH086",
        "title": "Liệt kê các số Emirp trong đoạn",
        "filename": "SOEMIRPDOAN.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trong tuần lễ đọc sách ở trường tiểu học phường Cẩm Lệ, cô giáo tổ chức góc đố vui "
            "về số Emirp - cách viết ngược của từ nguyên tố trong tiếng Anh. Một số nguyên dương "
            "là số Emirp khi bản thân nó là số nguyên tố, đồng thời sau khi đảo ngược thứ tự các "
            "chữ số ta thu được một số nguyên tố mới khác hẳn số ban đầu, chẳng hạn 13 đảo thành "
            "31. Khánh Linh cần lọc hết các số Emirp thuộc đoạn mã phòng từ L đến R. Có bao nhiêu "
            "số như vậy và đó là những số nào?"
        ),
        "requirement": (
            "Cho đoạn [L, R] đảm bảo chứa ít nhất một số Emirp. Đếm và liệt kê theo thứ tự tăng "
            "dần tất cả các số Emirp trong đoạn [L, R]."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau một dấu cách.",
        "outputDesc": (
            "Dòng thứ nhất in số lượng số Emirp tìm được. "
            "Dòng thứ hai in các số Emirp đó theo thứ tự tăng dần, cách nhau bởi một dấu cách."
        ),
        "constraints": "10 <= L <= R <= 10^5; R - L <= 500; đoạn [L, R] luôn có ít nhất một số Emirp.",
        "subtests": [
            "Subtest 1 (40%): 10 <= L <= R <= 200.",
            "Subtest 2 (60%): 10 <= L <= R <= 10^5; R - L <= 500.",
        ],
        "examples": [
            {
                "input": "10 40",
                "explanation": (
                    "Các số nguyên tố từ 10 đến 40 là 11, 13, 17, 19, 23, 29, 31 và 37. "
                    "Bỏ số 11 vì đảo ngược vẫn là chính nó, bỏ 19, 23, 29 vì số đảo ngược (91, 32, 92) không nguyên tố, "
                    "còn lại 4 số Emirp là 13, 17, 31 và 37."
                ),
            },
            {
                "input": "70 90",
                "explanation": (
                    "Trong đoạn từ 70 đến 90 có năm số nguyên tố là 71, 73, 79, 83 và 89. "
                    "Khi đảo chữ số chỉ có 71 thành 17, 73 thành 37 và 79 thành 97 đều là số nguyên tố khác số gốc, nên có 3 số là 71 73 79."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương L và R, chuẩn bị danh sách rỗng ds để chứa các số Emirp tìm được.",
            "Với mỗi số x từ L đến R, kiểm tra xem x có phải số nguyên tố hay không bằng cách thử chia cho các ước từ 2 đến căn bậc hai của x.",
            "Nếu x là số nguyên tố, tạo số đảo ngược dao = int(str(x)[::-1]); nếu dao khác x thì tiếp tục kiểm tra tính nguyên tố của dao.",
            "Khi cả x và dao đều nguyên tố và khác nhau, đưa x vào ds; cuối cùng in len(ds) ở dòng đầu và toàn bộ ds ở dòng hai.",
        ],
        "solution": (
            "# Kiểm tra từng số trong đoạn [L, R] xem bản thân nó và số đảo ngược khác nó có đều nguyên tố không\n"
            "l, r = map(int, input().split())\n"
            "ds = []\n"
            "for x in range(l, r + 1):\n"
            "    if x < 2 or (x > 2 and x % 2 == 0):\n"
            "        continue\n"
            "    nt = True\n"
            "    d = 3\n"
            "    while d * d <= x:\n"
            "        if x % d == 0:\n"
            "            nt = False\n"
            "            break\n"
            "        d += 2\n"
            "    if not nt:\n"
            "        continue\n"
            "    dao = int(str(x)[::-1])\n"
            "    if dao == x or dao < 2 or (dao > 2 and dao % 2 == 0):\n"
            "        continue\n"
            "    nt2 = True\n"
            "    d = 3\n"
            "    while d * d <= dao:\n"
            "        if dao % d == 0:\n"
            "            nt2 = False\n"
            "            break\n"
            "        d += 2\n"
            "    if nt2:\n"
            "        ds.append(str(x))\n"
            "print(len(ds))\n"
            "print(' '.join(ds))"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 40", 1),
            ("70 90", 1),
            ("10 100", 1),
            ("100 200", 1),
            ("1000 1200", 2),
            ("3000 3500", 2),
            ("10000 10500", 2),
            ("35000 35500", 2),
            ("70000 70500", 2),
            ("99500 100000", 2),
        ],
    },

    # 6. SH087
    {
        "id": "SH087",
        "title": "Tổng các số nguyên tố cùng nhau với N",
        "filename": "TONGNTCUNGNHAU.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Câu lạc bộ Lập trình nhí ở phường Liên Chiểu đang thiết kế hệ thống bánh răng đồng "
            "hồ gồm N răng đánh số từ 1 đến N. Để kim quay quét qua hết toàn bộ mặt số trước khi "
            "trở về vạch ban đầu, bước nhảy k phải là số nguyên dương trong đoạn từ 1 đến N và "
            "nguyên tố cùng nhau với N. Thầy giáo muốn biết tổng tất cả các bước nhảy hợp lệ "
            "như vậy, lấy phần dư khi chia cho 10^9 + 7 vì giá trị có thể rất lớn. Kết quả sau "
            "khi chia lấy dư là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N lớn hơn hoặc bằng 2. Tính tổng tất cả các số nguyên dương k "
            "thuộc đoạn [1, N] sao cho ước chung lớn nhất của k và N bằng 1, rồi in phần dư của "
            "tổng đó khi chia cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là phần dư khi chia tổng tìm được cho 10^9 + 7.",
        "constraints": "2 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Trong đoạn từ 1 đến 6 chỉ có hai số nguyên tố cùng nhau với 6 là 1 và 5. "
                    "Tổng của chúng bằng 1 + 5 = 6, chia lấy dư cho 10^9 + 7 vẫn là 6."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Các số nguyên dương không vượt quá 10 và nguyên tố cùng nhau với 10 là 1, 3, 7 và 9. "
                    "Cộng bốn số này lại ta nhận được 1 + 3 + 7 + 9 = 20."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và đặt MOD = 1000000007.",
            "Tính giá trị phi hàm Euler phi(N) (số lượng số nguyên tố cùng nhau với N trong đoạn [1, N]) bằng cách phân tích các ước nguyên tố p của N trong O(căn N): ban đầu phi = N, mỗi khi gặp ước nguyên tố p thì cập nhật phi = phi // p * (p - 1).",
            "Áp dụng tính chất đối xứng: với mọi N >= 2, tổng các số trong [1, N] nguyên tố cùng nhau với N luôn bằng đúng N * phi(N) // 2.",
            "In giá trị (N * phi // 2) % MOD ra màn hình.",
        ],
        "solution": (
            "# Tính phi hàm Euler phi(N) trong O(sqrt N) rồi dùng công thức tổng = N * phi(N) // 2\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "phi = n\n"
            "tam = n\n"
            "if tam % 2 == 0:\n"
            "    while tam % 2 == 0:\n"
            "        tam //= 2\n"
            "    phi = phi // 2\n"
            "p = 3\n"
            "while p * p <= tam:\n"
            "    if tam % p == 0:\n"
            "        while tam % p == 0:\n"
            "            tam //= p\n"
            "        phi = phi // p * (p - 1)\n"
            "    p += 2\n"
            "if tam > 1:\n"
            "    phi = phi // tam * (tam - 1)\n"
            "kq = (n * phi // 2) % mod\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6", 1),
            ("10", 1),
            ("2", 1),
            ("9973", 1),
            ("1000000", 2),
            ("1000000007", 2),
            ("123456789012", 2),
            ("720720000000", 2),
            ("999999999989", 2),
            ("1000000000000", 2),
        ],
    },

    # 7. SH088
    {
        "id": "SH088",
        "title": "Đếm ước chung của ba số lớn",
        "filename": "UOCCHUNG3SO.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị cho lễ hội đèn lồng truyền thống gần danh thắng phường Ngũ Hành Sơn, "
            "xưởng thủ công nhận ba đơn hàng lớn gồm A chiếc đèn tròn, B chiếc đèn sao và C "
            "chiếc đèn kéo quân. Người quản lý muốn đóng gói tất cả vào các thùng có kích cỡ "
            "giống nhau sao cho mỗi thùng chỉ chứa một loại đèn và cả ba lô hàng đều chia vừa "
            "khít không thừa chiếc nào. Hỏi có tất cả bao nhiêu lựa chọn số lượng đèn trong mỗi "
            "thùng thỏa mãn yêu cầu đó?"
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B, C. Đếm tổng số lượng ước chung nguyên dương của cả "
            "ba số A, B và C."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên dương là số lượng ước chung của A, B và C.",
        "constraints": "1 <= A, B, C <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^12.",
        ],
        "examples": [
            {
                "input": "12 18 24",
                "explanation": (
                    "Ước chung lớn nhất của ba số 12, 18 và 24 là 6. "
                    "Mọi ước chung của cả ba số đều là ước của 6, gồm 1, 2, 3 và 6, nên có tất cả 4 ước chung."
                ),
            },
            {
                "input": "24 36 60",
                "explanation": (
                    "Ba số 24, 36 và 60 có ước chung lớn nhất bằng 12. "
                    "Số 12 có 6 ước nguyên dương là 1, 2, 3, 4, 6 và 12 nên màn hình in ra 6."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương A, B, C.",
            "Áp dụng thuật toán Euclid hai lần liên tiếp để tìm ước chung lớn nhất g = UCLN(UCLN(A, B), C).",
            "Vì ước chung của A, B, C chính là ước của g, ta phân tích g thành thừa số nguyên tố trong O(căn g) và nhân dần (số mũ + 1) cho từng thừa số nguyên tố.",
            "In tổng số ước vừa tính được ra màn hình.",
        ],
        "solution": (
            "# Tìm g = UCLN(A, B, C) bằng thuật toán Euclid rồi đếm số ước của g qua phân tích thừa số\n"
            "a, b, c = map(int, input().split())\n"
            "x, y = a, b\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "g, y = x, c\n"
            "while y != 0:\n"
            "    g, y = y, g % y\n"
            "so_uoc = 1\n"
            "if g % 2 == 0:\n"
            "    mu = 0\n"
            "    while g % 2 == 0:\n"
            "        g //= 2\n"
            "        mu += 1\n"
            "    so_uoc *= (mu + 1)\n"
            "p = 3\n"
            "while p * p <= g:\n"
            "    if g % p == 0:\n"
            "        mu = 0\n"
            "        while g % p == 0:\n"
            "            g //= p\n"
            "            mu += 1\n"
            "        so_uoc *= (mu + 1)\n"
            "    p += 2\n"
            "if g > 1:\n"
            "    so_uoc *= 2\n"
            "print(so_uoc)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12 18 24", 1),
            ("24 36 60", 1),
            ("17 29 31", 1),
            ("72000 96000 48000", 1),
            ("1000000000000 500000000000 250000000000", 2),
            ("720720000000 360360000000 180180000000", 2),
            ("999999999989 999999999989 999999999989", 2),
            ("864000000000 432000000000 648000000000", 2),
            ("999999999999 666666666666 333333333333", 2),
            ("987654321000 123456789000 246913578000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM CHU-SO (7 bài: CS082 - CS088)
    # ------------------------------------------------------------------

    # 8. CS082
    {
        "id": "CS082",
        "title": "Tích chữ số lớn nhất và nhỏ nhất khác không",
        "filename": "TICHCSMAXMIN.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Ở khu thể thao thiếu nhi phường Hòa Xuân, mỗi vận động viên nhí tham gia giải chạy "
            "việt dã được phát một số báo danh nguyên dương N. Để chia đội tiếp sức, trọng tài "
            "lấy chữ số lớn nhất trong số báo danh nhân với chữ số nhỏ nhất khác 0 của chính số "
            "đó nhằm tạo ra mã điểm xuất phát. Nếu số báo danh chỉ có một chữ số khác 0 thì hai "
            "chữ số đó trùng nhau. Tường Vy vừa nhận áo mang số N, vậy mã điểm xuất phát của bạn "
            "ấy là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Tìm tích giữa chữ số lớn nhất và chữ số nhỏ nhất khác 0 "
            "trong biểu diễn thập phân của N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là tích cần tìm.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "308",
                "explanation": (
                    "Số 308 có hai chữ số khác 0 là 3 và 8. "
                    "Chữ số lớn nhất là 8 và chữ số nhỏ nhất khác 0 là 3 nên tích thu được bằng 8 * 3 = 24."
                ),
            },
            {
                "input": "702",
                "explanation": (
                    "Bỏ qua chữ số 0, các chữ số còn lại của 702 là 7 và 2. "
                    "Ta lấy chữ số lớn nhất 7 nhân với chữ số nhỏ nhất khác 0 là 2 để được 14."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N dưới dạng xâu ký tự (hoặc số nguyên để tách từng chữ số).",
            "Khởi tạo lon_nhat = 0 và nho_nhat = 9.",
            "Duyệt qua từng chữ số d của N: nếu d lớn hơn 0 thì cập nhật lon_nhat = max(lon_nhat, d) và nho_nhat = min(nho_nhat, d).",
            "In tích lon_nhat * nho_nhat ra màn hình.",
        ],
        "solution": (
            "# Duyệt từng chữ số khác 0 của N để tìm giá trị lớn nhất và nhỏ nhất rồi nhân lại\n"
            "s = input().strip()\n"
            "lon_nhat = 0\n"
            "nho_nhat = 9\n"
            "for ch in s:\n"
            "    d = int(ch)\n"
            "    if d > 0:\n"
            "        if d > lon_nhat:\n"
            "            lon_nhat = d\n"
            "        if d < nho_nhat:\n"
            "            nho_nhat = d\n"
            "print(lon_nhat * nho_nhat)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("308", 1),
            ("702", 1),
            ("5", 1),
            ("1000", 1),
            ("3085", 2),
            ("900010", 2),
            ("777777", 2),
            ("590304", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 9. CS083
    {
        "id": "CS083",
        "title": "Chuỗi hiệu tuyệt đối các chữ số liền kề",
        "filename": "HIEUCSLIENTIEP.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Sáng thứ tư tại trạm khí tượng học sinh ở xã Hòa Vang, nhóm của Phúc Khang ghi nhận "
            "một mã đo độ cao gồm nhiều chữ số ghép thành số nguyên dương N. Để kiểm tra độ dốc "
            "giữa các mốc kế tiếp, cô phụ trách hướng dẫn các bạn tính hiệu tuyệt đối giữa từng "
            "cặp chữ số đứng cạnh nhau từ trái sang phải rồi nối chúng bằng dấu gạch ngang. Chẳng "
            "hạn từ mã 2749 sẽ sinh ra dãy 5-3-5. Chuỗi hiệu tuyệt đối ứng với số N là gì?"
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất hai chữ số. Tính hiệu tuyệt đối của từng cặp chữ số "
            "liền kề từ trái sang phải và ghép thành một chuỗi ngăn cách bởi dấu gạch ngang '-'."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra chuỗi gồm các hiệu tuyệt đối ngăn cách nhau bằng dấu '-'.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2749",
                "explanation": (
                    "Ba cặp chữ số kề nhau của 2749 cho các hiệu tuyệt đối là |2 - 7| = 5, |7 - 4| = 3 và |4 - 9| = 5. "
                    "Ghép các số này bằng dấu gạch ngang ta được chuỗi 5-3-5."
                ),
            },
            {
                "input": "8163",
                "explanation": (
                    "Lần lượt tính hiệu tuyệt đối từng cặp liền kề: |8 - 1| = 7, |1 - 6| = 5 và |6 - 3| = 3. "
                    "Nối ba giá trị vừa tìm được bằng dấu '-' cho ra kết quả 7-5-3."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N dưới dạng chuỗi ký tự s để dễ truy cập từng chữ số theo chỉ số.",
            "Khởi tạo danh sách rỗng phan_tu để lưu hiệu tuyệt đối của các cặp chữ số kề nhau.",
            "Duyệt chỉ số i từ 0 đến len(s) - 2, tính abs(int(s[i]) - int(s[i + 1])) rồi chuyển sang chuỗi và thêm vào phan_tu.",
            "Dùng '-'.join(phan_tu) để ghép thành chuỗi kết quả và in ra màn hình.",
        ],
        "solution": (
            "# Tính hiệu tuyệt đối giữa từng cặp chữ số liền kề và ghép bằng dấu gạch ngang\n"
            "s = input().strip()\n"
            "phan_tu = []\n"
            "for i in range(len(s) - 1):\n"
            "    hieu = abs(int(s[i]) - int(s[i + 1]))\n"
            "    phan_tu.append(str(hieu))\n"
            "print('-'.join(phan_tu))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("274", 1),
            ("816", 1),
            ("55", 1),
            ("1000", 1),
            ("2749", 2),
            ("8163", 2),
            ("909090", 2),
            ("123456", 2),
            ("981427", 2),
            ("1000000", 2),
        ],
    },

    # 10. CS084
    {
        "id": "CS084",
        "title": "Kiểm tra số tự hình",
        "filename": "SOTUHINH.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong giờ sinh hoạt ngoại khóa tại trường tiểu học xã Hòa Tiến, thầy Tin học kể "
            "chuyện về những con số tự hình kỳ diệu: khi đem số N nhân với chính nó, các chữ "
            "số tận cùng của bình phương N^2 lại hiện ra đúng nguyên vẹn số N ban đầu, ví dụ "
            "25 bình phương thành 625 hay 76 bình phương thành 5776. Thanh Thảo muốn kiểm tra "
            "nhanh xem mã số tủ sách N của lớp mình có mang tính chất thú vị này không. Đáp "
            "án cho số N của Thanh Thảo là gì?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem N có phải là số tự hình (automorphic) hay không, "
            "tức là các chữ số cuối của N^2 trùng khớp hoàn toàn với N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số tự hình, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "76",
                "explanation": (
                    "Bình phương của 76 là 76 * 76 = 5776. "
                    "Hai chữ số cuối cùng của 5776 chính là 76 nên 76 là số tự hình và màn hình in YES."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Ta tính được 12 * 12 = 144. "
                    "Hai chữ số tận cùng của 144 là 44, không trùng với 12 nên chương trình in NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và xác định số chữ số k của N để tính mốc chia muoi = 10 ** k.",
            "Tính bình phương bp = N * N.",
            "Lấy phần dư bp % muoi để tách đúng k chữ số tận cùng của N^2 rồi so sánh với N.",
            "In YES nếu phần dư bằng N, trái lại in NO.",
        ],
        "solution": (
            "# So sánh k chữ số tận cùng của N^2 với chính N bằng phép chia lấy dư cho 10^k\n"
            "n = int(input())\n"
            "muoi = 1\n"
            "tam = n\n"
            "while tam > 0:\n"
            "    muoi *= 10\n"
            "    tam //= 10\n"
            "if (n * n) % muoi == n:\n"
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
            ("12", 1),
            ("1", 1),
            ("625", 1),
            ("9376", 2),
            ("90625", 2),
            ("109376", 2),
            ("890625", 2),
            ("123456", 2),
            ("1000000", 2),
        ],
    },

    # 11. CS085
    {
        "id": "CS085",
        "title": "Tổng các chữ số của lũy thừa hai",
        "filename": "TONGCS2MUN.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong chuyến tham quan trải nghiệm vườn ươm sinh học tại xã Bà Nà, các bạn nhỏ nghe "
            "cô hướng dẫn viên giới thiệu mô hình nhân đôi tế bào qua từng chu kỳ: sau mỗi chu kỳ, "
            "số lượng tế bào tăng gấp đôi, nên sau N chu kỳ sẽ có đúng 2^N tế bào. Để tạo mật mã "
            "cho nhật ký thí nghiệm mà không phải chép lại hàng trăm chữ số, Anh Khoa cộng toàn bộ "
            "các chữ số của 2^N lại thành một số gọn gàng. Tổng các chữ số mà Anh Khoa nhận được "
            "bằng bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính tổng tất cả các chữ số trong biểu diễn thập phân của "
            "lũy thừa 2^N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là tổng các chữ số của 2^N.",
        "constraints": "1 <= N <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 30.",
            "Subtest 2 (60%): 1 <= N <= 1 000.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Giá trị lũy thừa 2^5 bằng 32. "
                    "Cộng hai chữ số 3 và 2 lại ta thu được tổng bằng 5."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Ta có 2^10 = 1024. "
                    "Tổng các chữ số của 1024 là 1 + 0 + 2 + 4 = 7 nên chương trình in 7."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N.",
            "Tính giá trị chính xác của 2^N bằng phép nhân đôi lặp lại N lần (hoặc dùng toán tử lũy thừa 2 ** N hỗ trợ số nguyên lớn trong Python).",
            "Chuyển kết quả 2^N thành chuỗi chữ số, duyệt từng ký tự để cộng giá trị số tương ứng vào biến tong.",
            "In biến tong ra màn hình.",
        ],
        "solution": (
            "# Tính lũy thừa 2^N bằng số nguyên lớn của Python rồi cộng toàn bộ các chữ số\n"
            "n = int(input())\n"
            "gia_tri = 1\n"
            "for _ in range(n):\n"
            "    gia_tri *= 2\n"
            "chuoi = str(gia_tri)\n"
            "tong = 0\n"
            "for ch in chuoi:\n"
            "    tong += int(ch)\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("10", 1),
            ("1", 1),
            ("30", 1),
            ("50", 2),
            ("100", 2),
            ("250", 2),
            ("500", 2),
            ("777", 2),
            ("1000", 2),
        ],
    },

    # 12. CS086
    {
        "id": "CS086",
        "title": "Xoay vòng chữ số đạt giá trị lớn nhất",
        "filename": "XOAYCSLONNHAT.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại góc trò chơi điện tử giáo dục ở phường Hải Châu, màn hình hiển thị một vòng "
            "quay gồm các chữ số của số nguyên dương N. Mỗi lần bấm nút xoay trái, chữ số đứng "
            "đầu tiên sẽ nhảy xuống cuối cùng để tạo thành một giá trị nguyên mới (nếu có chữ "
            "số 0 ở đầu thì bỏ đi khi đọc giá trị số). Đức Anh muốn xoay sao cho đạt được số "
            "nguyên lớn nhất có thể, đồng thời tốn ít lần bấm nút nhất. Giá trị lớn nhất và số "
            "bước xoay ít nhất của Đức Anh là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất hai chữ số. Mỗi bước xoay trái chuyển chữ số đầu "
            "của xâu chữ số xuống cuối. Tìm giá trị nguyên lớn nhất đạt được và số bước xoay "
            "ít nhất k (0 <= k < số chữ số) để thu được giá trị đó."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là giá trị lớn nhất và số bước xoay ít nhất k.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "192",
                "explanation": (
                    "Các trạng thái xoay trái của 192 là 192 (0 bước), 921 (1 bước) và 219 (2 bước). "
                    "Giá trị lớn nhất là 921 đạt được sau ít nhất 1 bước xoay, nên đáp án là 921 1."
                ),
            },
            {
                "input": "348",
                "explanation": (
                    "Xoay lần lượt ta thu được 348 (0 bước), 483 (1 bước) và 834 (2 bước). "
                    "Số lớn nhất là 834 với số bước xoay ít nhất bằng 2 nên màn hình in 834 2."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N dưới dạng xâu chữ số s và lưu độ dài m = len(s).",
            "Khởi tạo max_val = int(s) và min_buoc = 0 ứng với trạng thái ban đầu chưa xoay.",
            "Lặp k từ 1 đến m - 1: ở mỗi bước xoay trái, cập nhật s = s[1:] + s[0] rồi tính gia_tri = int(s); nếu gia_tri lớn hơn hẳn max_val thì cập nhật max_val và min_buoc = k.",
            "In max_val và min_buoc cách nhau một dấu cách.",
        ],
        "solution": (
            "# Thử lần lượt tất cả các bước xoay trái k từ 0 đến len(s) - 1 và giữ lại bước nhỏ nhất đạt max\n"
            "s = input().strip()\n"
            "m = len(s)\n"
            "max_val = int(s)\n"
            "min_buoc = 0\n"
            "hien_tai = s\n"
            "for k in range(1, m):\n"
            "    hien_tai = hien_tai[1:] + hien_tai[0]\n"
            "    val = int(hien_tai)\n"
            "    if val > max_val:\n"
            "        max_val = val\n"
            "        min_buoc = k\n"
            "print(max_val, min_buoc)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("192", 1),
            ("348", 1),
            ("980", 1),
            ("252", 1),
            ("3485", 2),
            ("1050", 2),
            ("2525", 2),
            ("987654", 2),
            ("479479", 2),
            ("1000000", 2),
        ],
    },

    # 13. CS087
    {
        "id": "CS087",
        "title": "Chữ số thứ K của dãy số chẵn viết liền",
        "filename": "CHUSOTHUKCHAN.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên bảng điện tử chạy chữ ở hội thi Tin học trẻ phường Thanh Khê, người ta ghép "
            "liền tất cả các số nguyên chẵn dương thành một dải chữ số kéo dài vô tận bắt đầu "
            "bằng 2468101214161820 và cứ thế nối tiếp mãi. Các vị trí trên dải chữ số được đánh "
            "số từ 1 trở đi theo chiều từ trái sang phải. Khi người dẫn chương trình đọc một vị "
            "trí K có thể lên tới 10^15, chữ số nằm đúng tại vị trí thứ K là chữ số nào?"
        ),
        "requirement": (
            "Viết liền toàn bộ các số chẵn dương 2, 4, 6, 8, 10, 12, ... thành một băng chữ số vô hạn. "
            "Tìm chữ số đứng ở vị trí thứ K (đánh số từ 1)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương K.",
        "outputDesc": "In ra một chữ số duy nhất đứng tại vị trí thứ K trên băng chữ số.",
        "constraints": "1 <= K <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 10^4.",
            "Subtest 2 (60%): 1 <= K <= 10^15.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Mười chữ số đầu tiên của băng là 2, 4, 6, 8, 1, 0, 1, 2, 1, 4 (tạo từ 2, 4, 6, 8, 10, 12, 14). "
                    "Quan sát trực tiếp thấy chữ số ở vị trí thứ 10 là chữ số 4."
                ),
            },
            {
                "input": "14",
                "explanation": (
                    "Viết tiếp băng số chẵn ta được 24681012141618 gồm đúng 14 chữ số. "
                    "Chữ số đứng cuối cùng tại vị trí thứ 14 thuộc về số 18 nên đó là chữ số 8."
                ),
            },
        ],
        "steps": [
            "Đọc vị trí K và chia băng chữ số theo từng nhóm số chẵn có cùng độ dài d chữ số.",
            "Nhóm d = 1 gồm 4 số chẵn (2, 4, 6, 8) với số bắt đầu bat_dau = 2; từ nhóm d >= 2 trở đi có so_luong = 45 * 10^(d - 2) số chẵn, bắt đầu từ bat_dau = 10^(d - 1).",
            "Trừ dần tổng số chữ số so_luong * d của từng nhóm khỏi K cho tới khi K nằm gọn trong nhóm có độ dài d.",
            "Tính vị trí 0-based trong nhóm là lech = K - 1, xác định số chẵn chứa chữ số cần tìm là so = bat_dau + (lech // d) * 2 và lấy ký tự tại chỉ số lech % d.",
        ],
        "solution": (
            "# Nhảy qua từng nhóm số chẵn có d chữ số để tìm trực tiếp chữ số thứ K trong O(log K)\n"
            "k = int(input())\n"
            "d = 1\n"
            "so_luong = 4\n"
            "bat_dau = 2\n"
            "while k > so_luong * d:\n"
            "    k -= so_luong * d\n"
            "    d += 1\n"
            "    if d == 2:\n"
            "        bat_dau = 10\n"
            "        so_luong = 45\n"
            "    else:\n"
            "        bat_dau *= 10\n"
            "        so_luong *= 10\n"
            "lech = k - 1\n"
            "so = bat_dau + (lech // d) * 2\n"
            "print(str(so)[lech % d])"
        ),
        "starterCode": (
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("14", 1),
            ("1", 1),
            ("9999", 1),
            ("100000", 2),
            ("123456789", 2),
            ("98765432101", 2),
            ("1000000000000", 2),
            ("555555555555555", 2),
            ("1000000000000000", 2),
        ],
    },

    # 14. CS088
    {
        "id": "CS088",
        "title": "Đếm số chỉ gồm các chữ số một, hai, ba",
        "filename": "DEMSO123.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Phòng thí nghiệm rô-bốt thiếu nhi tại phường Sơn Trà dùng bộ bàn phím thu gọn chỉ "
            "gồm ba phím số là 1, 2 và 3 để gán mã lệnh cho xe tự hành. Nhờ vậy, mọi mã lệnh "
            "hợp lệ đều là số nguyên dương tạo hoàn toàn từ ba chữ số 1, 2, 3 như 1, 2, 3, 11, "
            "12, 13 hay 231. Bộ nhớ hiện tại chỉ chấp nhận các mã lệnh không vượt quá ngưỡng N "
            "cho trước. Có tất cả bao nhiêu mã lệnh hợp lệ nhỏ hơn hoặc bằng N?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số lượng số nguyên dương không vượt quá N mà tất cả các "
            "chữ số trong biểu diễn thập phân đều thuộc tập {1, 2, 3}."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là số lượng các số thỏa mãn.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "25",
                "explanation": (
                    "Các số có 1 chữ số hợp lệ là 1, 2, 3 (3 số). "
                    "Các số có 2 chữ số không vượt quá 25 là 11, 12, 13, 21, 22 và 23 (6 số), nên tổng cộng có 9 số."
                ),
            },
            {
                "input": "123",
                "explanation": (
                    "Có 3 số một chữ số và 9 số hai chữ số chỉ gồm các chữ số 1, 2, 3. "
                    "Với 3 chữ số không vượt quá 123 ta có thêm 6 số là 111, 112, 113, 121, 122 và 123, nâng tổng lên 18."
                ),
            },
        ],
        "steps": [
            "Đọc N dưới dạng chuỗi s có độ dài m và lập trước mảng p3 lưu các lũy thừa của 3 từ 3^0 đến 3^m.",
            "Cộng trước toàn bộ các số hợp lệ có ít hơn m chữ số: với mỗi độ dài d từ 1 đến m - 1 có đúng 3^d số.",
            "Duyệt từng vị trí i từ 0 đến m - 1 để đếm các số có đúng m chữ số nhỏ hơn hoặc bằng N: đếm xem có bao nhiêu chữ số trong {1, 2, 3} nhỏ hơn hẳn chữ số s[i], nhân với 3^(m - 1 - i) rồi cộng vào đáp án; nếu s[i] không nằm trong {1, 2, 3} thì dừng ngay.",
            "Nếu duyệt hết cả m vị trí mà mọi chữ số của N đều thuộc {1, 2, 3}, cộng thêm 1 cho chính N rồi in kết quả.",
        ],
        "solution": (
            "# Đếm theo độ dài ngắn hơn và duyệt từng chữ số của N theo lũy thừa của 3 trong O(log N)\n"
            "s = input().strip()\n"
            "m = len(s)\n"
            "p3 = [1] * (m + 1)\n"
            "for i in range(1, m + 1):\n"
            "    p3[i] = p3[i - 1] * 3\n"
            "kq = 0\n"
            "for d in range(1, m):\n"
            "    kq += p3[d]\n"
            "hop_le = True\n"
            "for i in range(m):\n"
            "    ch = s[i]\n"
            "    nho_hon = 0\n"
            "    for mau in ('1', '2', '3'):\n"
            "        if mau < ch:\n"
            "            nho_hon += 1\n"
            "    kq += nho_hon * p3[m - 1 - i]\n"
            "    if ch not in ('1', '2', '3'):\n"
            "        hop_le = False\n"
            "        break\n"
            "if hop_le:\n"
            "    kq += 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("25", 1),
            ("123", 1),
            ("3", 1),
            ("4000", 1),
            ("33333", 2),
            ("1000000", 2),
            ("231201321", 2),
            ("321321321321", 2),
            ("987654321012", 2),
            ("1000000000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM XAU-KY-TU (7 bài: XK082 - XK088)
    # ------------------------------------------------------------------

    # 15. XK082
    {
        "id": "XK082",
        "title": "Che nguyên âm bằng dấu sao",
        "filename": "CHENGUYENAM.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong trò chơi đoán từ tiếng Anh của lớp Năm ở phường An Hải, cô giáo viết sẵn "
            "một chuỗi gợi ý S không chứa khoảng trắng lên bảng rồi dùng bông phấn che kín "
            "mọi chữ cái nguyên âm (gồm a, e, i, o, u cả dạng chữ thường lẫn chữ hoa) bằng "
            "ký tự dấu sao *, còn các phụ âm và chữ số thì giữ nguyên để học sinh tự đoán. "
            "Quốc Bảo muốn kiểm tra trước đáp án đề đố sau khi che nguyên âm. Chuỗi mới thu "
            "được trông như thế nào?"
        ),
        "requirement": (
            "Cho xâu ký tự S không chứa khoảng trắng. Thay thế mọi chữ cái nguyên âm "
            "(a, e, i, o, u, A, E, I, O, U) bằng ký tự '*' và giữ nguyên tất cả các ký tự khác."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S (chỉ gồm chữ cái Latinh, chữ số và dấu gạch dưới).",
        "outputDesc": "In ra xâu S sau khi đã thay mọi nguyên âm bằng ký tự '*'.",
        "constraints": "1 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "DaNang2026",
                "explanation": (
                    "Trong xâu DaNang2026 có hai nguyên âm đều là chữ 'a' ở vị trí thứ hai và thứ năm. "
                    "Sau khi thay hai chữ cái này bằng dấu '*', các ký tự còn lại giữ nguyên thành D*N*ng2026."
                ),
            },
            {
                "input": "TinHocTre",
                "explanation": (
                    "Ba nguyên âm xuất hiện trong xâu là 'i', 'o' và 'e'. "
                    "Đổi từng nguyên âm thành '*' cho ra xâu kết quả T*nH*cTr*."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và khởi tạo xâu kết quả rỗng kq = ''.",
            "Duyệt từng ký tự ch trong S, chuyển ch sang chữ thường để kiểm tra xem có thuộc 5 nguyên âm a, e, i, o, u hay không.",
            "Nếu đúng là nguyên âm thì nối ký tự '*' vào kq, ngược lại nối nguyên ký tự ch ban đầu.",
            "In xâu kq thu được ra màn hình.",
        ],
        "solution": (
            "# Duyệt từng ký tự của xâu S, kiểm tra nguyên âm không phân biệt hoa thường rồi thay bằng '*'\n"
            "s = input().strip()\n"
            "kq = ''\n"
            "for ch in s:\n"
            "    if ch.lower() in ('a', 'e', 'i', 'o', 'u'):\n"
            "        kq += '*'\n"
            "    else:\n"
            "        kq += ch\n"
            "print(kq)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("DaNang2026", 1),
            ("TinHocTre", 1),
            ("AEIOUaeiou", 1),
            ("Rhythm_2026", 1),
            ("SongHan_CauRong_" * 40, 2),
            ("AbCdEfGhIjKlMnOpQrStUvWxYz" * 50, 2),
            ("UOEIAuoeia12345" * 80, 2),
            ("BcDfGhJkLmNpQrStVwXyZ" * 60, 2),
            ("AnHai_SonTra_CamLe_2026" * 60, 2),
            ("PythonBangA1DaNang" * 80, 2),
        ],
    },

    # 16. XK083
    {
        "id": "XK083",
        "title": "Đếm chữ cái ở hai nửa bảng chữ cái",
        "filename": "HAINUACHUCAI.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong hội trại thiếu nhi ở phường Cẩm Lệ, ban tổ chức chia 26 chữ cái Latinh thành "
            "hai đội cân bằng: đội Bắc gồm 13 chữ cái đầu từ a đến m, còn đội Nam gồm 13 chữ cái "
            "sau từ n đến z, không phân biệt chữ hoa hay chữ thường. Mỗi trại sinh nhập khẩu hiệu "
            "riêng là xâu S chỉ chứa chữ cái Latinh để hệ thống đếm số chữ thuộc đội Bắc và đội "
            "Nam. Với khẩu hiệu S cho trước, hai con số thống kê tương ứng là bao nhiêu?"
        ),
        "requirement": (
            "Cho xâu S chỉ gồm các chữ cái Latinh (hoa hoặc thường). Đếm số ký tự thuộc nửa đầu "
            "bảng chữ cái ('a'..'m') và số ký tự thuộc nửa sau ('n'..'z'), không phân biệt hoa thường."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S chỉ gồm các chữ cái Latinh.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số chữ cái thuộc nửa đầu và nửa sau bảng chữ cái.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "DaNang",
                "explanation": (
                    "Đổi về chữ thường ta có xâu danang gồm bốn chữ ở nửa đầu a..m là d, a, a, g. "
                    "Hai chữ cái còn lại là n và n thuộc nửa sau n..z, nên kết quả là 4 2."
                ),
            },
            {
                "input": "Python",
                "explanation": (
                    "Trong sáu chữ cái của từ Python chỉ có duy nhất chữ h nằm trong khoảng a..m. "
                    "Năm chữ cái p, y, t, o, n đều thuộc khoảng n..z nên chương trình in 1 5."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và chuyển toàn bộ về chữ thường bằng s.lower() để không phải phân biệt hoa thường.",
            "Khởi tạo hai biến đếm nua_dau = 0 và nua_sau = 0.",
            "Duyệt từng ký tự ch trong xâu: nếu 'a' <= ch <= 'm' thì tăng nua_dau thêm 1, ngược lại tăng nua_sau thêm 1.",
            "In hai giá trị nua_dau và nua_sau cách nhau bởi một dấu cách.",
        ],
        "solution": (
            "# Chuyển xâu về chữ thường rồi phân loại từng chữ cái vào nửa đầu (a..m) hoặc nửa sau (n..z)\n"
            "s = input().strip().lower()\n"
            "nua_dau = 0\n"
            "nua_sau = 0\n"
            "for ch in s:\n"
            "    if ch <= 'm':\n"
            "        nua_dau += 1\n"
            "    else:\n"
            "        nua_sau += 1\n"
            "print(nua_dau, nua_sau)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("DaNang", 1),
            ("Python", 1),
            ("AaMmNnZz", 1),
            ("CamLeHoaXuan", 1),
            ("ABCDEFGHIJKLM" * 50, 2),
            ("nopqrstuvwxyz" * 60, 2),
            ("AbCdEfGhIjKlMnOpQrStUvWxYz" * 40, 2),
            ("DaNangThanhPhoDangSong" * 50, 2),
            ("MmmNnnAaaZzz" * 100, 2),
            ("TinHocTreVietNam" * 80, 2),
        ],
    },

    # 17. XK084
    {
        "id": "XK084",
        "title": "Xâu đối xứng sau khi bỏ tối đa một ký tự",
        "filename": "DOIXUNGBO1KT.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Khi trang trí băng rôn chào mừng ngày hội đọc sách ở phường Liên Chiểu, nhóm của "
            "Thu Phương muốn dòng chữ in trên băng rôn đọc xuôi hay đọc ngược đều giống hệt nhau. "
            "Tuy nhiên lúc dán chữ lên vải, các bạn lỡ tay dán dư nhiều nhất một chữ cái ở vị "
            "trí bất kỳ trong xâu chữ thường S. Vì thời gian sắp hết nên nhóm chỉ kịp bóc bỏ "
            "tối đa một chữ cái mà thôi. Băng rôn S có thể trở thành đối xứng theo cách này không?"
        ),
        "requirement": (
            "Cho xâu S chỉ gồm các chữ cái Latinh thường. Kiểm tra xem có thể xóa tối đa một "
            "ký tự khỏi S để phần còn lại là một xâu đối xứng hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu chữ cái thường S.",
        "outputDesc": "In ra YES nếu S có thể thành xâu đối xứng sau khi bỏ tối đa một ký tự, ngược lại in ra NO.",
        "constraints": "2 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abca",
                "explanation": (
                    "So sánh hai đầu thấy chữ cái 'a' giống nhau, còn cặp kế tiếp là 'b' và 'c' khác nhau. "
                    "Nếu bỏ 'b' ta được xâu 'aca' đối xứng (hoặc bỏ 'c' được 'aba') nên đáp án là YES."
                ),
            },
            {
                "input": "abcda",
                "explanation": (
                    "Cặp ngoài cùng là 'a' khớp nhau, nhưng vào trong gặp 'b' khác 'd'. "
                    "Dù bỏ 'b' thành 'acda' hay bỏ 'd' thành 'abca' thì xâu còn lại đều không đối xứng, nên in NO."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và đặt hai con trỏ l = 0, r = len(S) - 1 chạy từ hai đầu vào giữa.",
            "Chừng nào l < r và S[l] == S[r], tăng l thêm 1 và giảm r đi 1.",
            "Nếu l >= r thì S vốn đã đối xứng nên kết luận YES; ngược lại ta chỉ còn hai khả năng hợp lệ là bỏ ký tự tại l (kiểm tra đoạn S[l+1..r]) hoặc bỏ ký tự tại r (kiểm tra đoạn S[l..r-1]).",
            "Kiểm tra tính đối xứng của hai đoạn ứng viên bằng hai con trỏ; nếu có ít nhất một đoạn đối xứng thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Dùng hai con trỏ tìm vị trí lệch đầu tiên rồi thử bỏ ký tự bên trái hoặc bên phải\n"
            "s = input().strip()\n"
            "l = 0\n"
            "r = len(s) - 1\n"
            "while l < r and s[l] == s[r]:\n"
            "    l += 1\n"
            "    r -= 1\n"
            "if l >= r:\n"
            "    print('YES')\n"
            "else:\n"
            "    ok1 = True\n"
            "    i, j = l + 1, r\n"
            "    while i < j:\n"
            "        if s[i] != s[j]:\n"
            "            ok1 = False\n"
            "            break\n"
            "        i += 1\n"
            "        j -= 1\n"
            "    ok2 = True\n"
            "    i, j = l, r - 1\n"
            "    while i < j:\n"
            "        if s[i] != s[j]:\n"
            "            ok2 = False\n"
            "            break\n"
            "        i += 1\n"
            "        j -= 1\n"
            "    if ok1 or ok2:\n"
            "        print('YES')\n"
            "    else:\n"
            "        print('NO')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abca", 1),
            ("abcda", 1),
            ("racecar", 1),
            ("deeee", 1),
            ("a" * 600 + "b" + "a" * 600, 2),
            ("abcde" * 100 + "z" + "edcba" * 100, 2),
            ("abcde" * 100 + "xy" + "edcba" * 100, 2),
            ("ab" * 400 + "a", 2),
            ("a" * 500 + "bc" + "a" * 500, 2),
            ("x" + "abcd" * 200 + "dcba" * 200, 2),
        ],
    },

    # 18. XK085
    {
        "id": "XK085",
        "title": "Mã hóa xâu kiểu đường ray hai hàng",
        "filename": "MAHOADUONGRAY2.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt đội thiếu niên ở phường Ngũ Hành Sơn, anh tổng phụ trách giới "
            "thiệu kiểu mật thư đường ray hai hàng rất dễ thực hành. Khi viết một thông điệp S "
            "theo hình zíc-zắc lên xuống trên hai dòng, các ký tự ở vị trí chẵn (0, 2, 4, ...) "
            "nằm trọn ở hàng trên, còn các ký tự ở vị trí lẻ (1, 3, 5, ...) nằm ở hàng dưới. "
            "Sau đó ta đọc hết hàng trên rồi nối ngay hàng dưới để gửi đi. Bản mã của thông điệp "
            "S là xâu nào?"
        ),
        "requirement": (
            "Cho xâu S không chứa khoảng trắng. Mã hóa S theo kiểu đường ray 2 hàng bằng cách "
            "viết toàn bộ ký tự ở chỉ số chẵn (0, 2, 4, ...) trước rồi nối tiếp toàn bộ ký tự "
            "ở chỉ số lẻ (1, 3, 5, ...)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S (gồm chữ cái Latinh và chữ số, không có khoảng trắng).",
        "outputDesc": "In ra xâu S sau khi đã mã hóa theo kiểu đường ray hai hàng.",
        "constraints": "2 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "DANANG",
                "explanation": (
                    "Các ký tự ở chỉ số chẵn 0, 2, 4 của DANANG lần lượt là D, N, N tạo thành hàng trên DNN. "
                    "Các ký tự ở chỉ số lẻ 1, 3, 5 là A, A, G tạo thành hàng dưới AAG, ghép lại thu được DNNAAG."
                ),
            },
            {
                "input": "PYTHON26",
                "explanation": (
                    "Hàng trên gom các ký tự ở vị trí 0, 2, 4, 6 là P, T, O, 2 thành PTO2. "
                    "Hàng dưới gom các vị trí 1, 3, 5, 7 là Y, H, N, 6 thành YHN6, nối liền cho kết quả PTO2YHN6."
                ),
            },
        ],
        "steps": [
            "Đọc xâu ký tự S.",
            "Tạo hai danh sách hang_tren và hang_duoi để gom ký tự theo tính chẵn lẻ của chỉ số.",
            "Duyệt chỉ số i từ 0 đến len(S) - 1: nếu i chia hết cho 2 thì đưa S[i] vào hang_tren, ngược lại đưa vào hang_duoi.",
            "Nối chuỗi hàng trên với chuỗi hàng dưới rồi in ra màn hình.",
        ],
        "solution": (
            "# Gom các ký tự ở chỉ số chẵn vào hàng trên, chỉ số lẻ vào hàng dưới rồi nối lại\n"
            "s = input().strip()\n"
            "hang_tren = []\n"
            "hang_duoi = []\n"
            "for i in range(len(s)):\n"
            "    if i % 2 == 0:\n"
            "        hang_tren.append(s[i])\n"
            "    else:\n"
            "        hang_duoi.append(s[i])\n"
            "print(''.join(hang_tren) + ''.join(hang_duoi))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("DANANG", 1),
            ("PYTHON26", 1),
            ("AB", 1),
            ("NguHanhSon2026", 1),
            ("0123456789" * 60, 2),
            ("AbCdEfGh" * 100, 2),
            ("TinHocTreDaNang" * 70, 2),
            ("XYZ1234" * 150, 2),
            ("A" * 500 + "B" * 501, 2),
            ("SongHanCauRong2026" * 80, 2),
        ],
    },

    # 19. XK086
    {
        "id": "XK086",
        "title": "Đổi ít nhất để thành xâu nhị phân xen kẽ",
        "filename": "BIENDOIXENKE01.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Dọc theo lối đi công viên phường Hòa Xuân có một dãy đèn LED thông minh gồm hai "
            "trạng thái tắt (0) và bật (1), biểu diễn bằng xâu nhị phân S. Để ánh sáng nhấp "
            "nháy đẹp mắt trong đêm giao lưu thiếu nhi, ban kỹ thuật muốn dãy đèn sắp xếp xen "
            "kẽ hoàn hảo bắt đầu bằng 0101 hay 1010 mà không có hai bóng cùng trạng thái đứng "
            "cạnh nhau. Mỗi thao tác cho phép đảo trạng thái đúng một bóng đèn từ 0 sang 1 "
            "hoặc ngược lại. Cần ít nhất bao nhiêu thao tác đảo đèn?"
        ),
        "requirement": (
            "Cho xâu nhị phân S chỉ gồm các ký tự '0' và '1'. Tìm số ký tự ít nhất cần đảo "
            "('0' thành '1' hoặc '1' thành '0') để S trở thành xâu xen kẽ (không có hai ký tự "
            "giống nhau đứng liền kề)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu nhị phân S.",
        "outputDesc": "In ra một số nguyên không âm là số lần đảo ký tự ít nhất.",
        "constraints": "2 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "0010",
                "explanation": (
                    "Nếu biến thành mẫu 0101 thì phải đảo 3 vị trí (chỉ số 1, 2 và 3). "
                    "Nếu biến thành mẫu 1010 thì chỉ cần đảo duy nhất ký tự đầu tiên từ 0 thành 1, nên đáp án là 1."
                ),
            },
            {
                "input": "11001",
                "explanation": (
                    "So với mẫu 10101, xâu 11001 chỉ lệch tại hai vị trí giữa (chỉ số 1 và 2). "
                    "Trong khi đó so với mẫu 01010 bị lệch tới 3 vị trí nên số lần đảo ít nhất bằng 2."
                ),
            },
        ],
        "steps": [
            "Đọc xâu nhị phân S có độ dài n.",
            "Đếm biến sai_01 là số vị trí mà S khác với mẫu chuẩn 010101... (tại chỉ số chẵn mong đợi '0', tại chỉ số lẻ mong đợi '1').",
            "Nhận xét rằng mọi vị trí khớp với mẫu 010101... sẽ lệch với mẫu 101010..., nên số vị trí cần đổi cho mẫu 101010... chính là sai_10 = n - sai_01.",
            "In giá trị nhỏ hơn giữa sai_01 và sai_10.",
        ],
        "solution": (
            "# So sánh S với mẫu 010101... và mẫu 101010... rồi chọn số phép đảo nhỏ hơn\n"
            "s = input().strip()\n"
            "n = len(s)\n"
            "sai_01 = 0\n"
            "for i in range(n):\n"
            "    mong_doi = '0' if i % 2 == 0 else '1'\n"
            "    if s[i] != mong_doi:\n"
            "        sai_01 += 1\n"
            "sai_10 = n - sai_01\n"
            "if sai_01 < sai_10:\n"
            "    print(sai_01)\n"
            "else:\n"
            "    print(sai_10)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0010", 1),
            ("11001", 1),
            ("010101", 1),
            ("1111111", 1),
            ("0" * 1000, 2),
            ("01" * 500, 2),
            ("0011" * 250, 2),
            ("10110" * 200, 2),
            ("1" * 600 + "0" * 600, 2),
            ("01011010" * 150, 2),
        ],
    },

    # 20. XK087
    {
        "id": "XK087",
        "title": "Đếm tổng số xâu con liên tiếp đối xứng",
        "filename": "DEMXAUCONDOIXUNG.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Ở lớp bồi dưỡng Tin học trường tiểu học xã Hòa Vang, cô giáo cho học sinh nghiên "
            "cứu tính đối xứng bên trong một chuỗi mật mã chữ thường S. Mọi đoạn ký tự liên tiếp "
            "từ vị trí l đến vị trí r (kể cả đoạn chỉ dài 1 ký tự) nếu đọc xuôi và đọc ngược "
            "giống nhau đều được tính là một xâu con đối xứng; hai đoạn khác vị trí vẫn tính "
            "riêng dù chữ giống nhau. Tổng cộng xâu S chứa bao nhiêu xâu con đối xứng?"
        ),
        "requirement": (
            "Cho xâu chữ cái thường S. Đếm tổng số cặp vị trí (l, r) với 0 <= l <= r < |S| sao "
            "cho xâu con liên tiếp S[l..r] là một xâu đối xứng."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu chữ cái thường S.",
        "outputDesc": "In ra một số nguyên dương là tổng số xâu con liên tiếp đối xứng của S.",
        "constraints": "1 <= |S| <= 2 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 2 000.",
        ],
        "examples": [
            {
                "input": "aba",
                "explanation": (
                    "Xâu aba có ba xâu con độ dài 1 là 'a', 'b', 'a' đều tự đối xứng. "
                    "Ngoài ra toàn bộ xâu 'aba' cũng đối xứng nên tổng cộng có 4 xâu con đối xứng."
                ),
            },
            {
                "input": "abba",
                "explanation": (
                    "Ngoài bốn ký tự đơn 'a', 'b', 'b', 'a', xâu còn có đoạn giữa 'bb' và cả xâu 'abba' đều đối xứng. "
                    "Cộng cả sáu đoạn phân biệt lại ta thu được đáp án là 6."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S có độ dài n và khởi tạo biến đếm tong = 0.",
            "Duyệt từng vị trí tâm tam từ 0 đến n - 1 để mở rộng hai loại tâm đối xứng.",
            "Mở rộng tâm lẻ xuất phát từ (l = tam, r = tam): hễ l >= 0, r < n và S[l] == S[r] thì tăng tong lên 1 rồi lùi l, tiến r.",
            "Mở rộng tương tự cho tâm chẵn xuất phát từ (l = tam, r = tam + 1); sau khi duyệt hết các tâm thì in tong.",
        ],
        "solution": (
            "# Mở rộng từ từng tâm lẻ và tâm chẵn để đếm mọi xâu con đối xứng trong O(N^2)\n"
            "s = input().strip()\n"
            "n = len(s)\n"
            "tong = 0\n"
            "for tam in range(n):\n"
            "    l = tam\n"
            "    r = tam\n"
            "    while l >= 0 and r < n and s[l] == s[r]:\n"
            "        tong += 1\n"
            "        l -= 1\n"
            "        r += 1\n"
            "    l = tam\n"
            "    r = tam + 1\n"
            "    while l >= 0 and r < n and s[l] == s[r]:\n"
            "        tong += 1\n"
            "        l -= 1\n"
            "        r += 1\n"
            "print(tong)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("aba", 1),
            ("abba", 1),
            ("aaaa", 1),
            ("abacaba", 1),
            ("a" * 300, 2),
            ("abba" * 200, 2),
            ("abcba" * 250, 2),
            ("abcdefghij" * 150, 2),
            ("abacabadabacaba" * 80, 2),
            ("xyzzzyx" * 200, 2),
        ],
    },

    # 21. XK088
    {
        "id": "XK088",
        "title": "Chữ cái xuất hiện nhiều nhất và ít nhất",
        "filename": "CHUCAIMAXMIN.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Sau buổi giao lưu viết cảm nghĩ tại nhà văn hóa xã Hòa Tiến, nhóm biên tập báo tường "
            "gom các chữ cái thường trong một đoạn mã hóa dài thành xâu S để phân tích tần suất "
            "dùng chữ. Thầy phụ trách yêu cầu xác định chữ cái xuất hiện nhiều lần nhất và chữ "
            "cái xuất hiện ít lần nhất trong số những chữ có mặt trong xâu; nếu có nhiều chữ cùng "
            "số lần thì ưu tiên chữ đứng trước theo bảng chữ cái a đến z. Hai dòng thống kê sẽ "
            "hiển thị những thông tin nào?"
        ),
        "requirement": (
            "Cho xâu S chỉ gồm chữ cái Latinh thường có ít nhất hai chữ cái khác nhau. "
            "Tìm chữ cái xuất hiện nhiều nhất và chữ cái xuất hiện ít nhất (nhưng có mặt ít nhất "
            "1 lần); nếu cùng số lần xuất hiện thì chọn chữ cái đứng trước theo thứ tự từ điển."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu chữ cái thường S.",
        "outputDesc": (
            "Dòng 1 in chữ cái xuất hiện nhiều nhất và số lần xuất hiện của nó cách nhau một dấu cách. "
            "Dòng 2 in chữ cái xuất hiện ít nhất (tối thiểu 1 lần) và số lần xuất hiện của nó."
        ),
        "constraints": "2 <= |S| <= 10^5; xâu S đảm bảo có ít nhất 2 chữ cái khác nhau.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "banana",
                "explanation": (
                    "Tần suất các chữ cái có mặt trong banana là a xuất hiện 3 lần, n xuất hiện 2 lần và b xuất hiện 1 lần. "
                    "Do đó dòng đầu in a 3 và dòng hai in b 1."
                ),
            },
            {
                "input": "danang",
                "explanation": (
                    "Trong xâu danang, hai chữ a và n cùng đạt nhiều nhất với 2 lần, còn hai chữ d và g cùng ít nhất với 1 lần. "
                    "Theo quy tắc ưu tiên chữ đứng trước trong bảng chữ cái, ta chọn a 2 ở dòng đầu và d 1 ở dòng hai."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và tạo mảng tần suất dem gồm 26 phần tử bằng 0 ứng với 26 chữ cái từ 'a' đến 'z'.",
            "Duyệt từng ký tự ch trong S và tăng dem[ord(ch) - 97] thêm 1.",
            "Duyệt chỉ số i từ 0 đến 25 (đúng thứ tự a..z): bỏ qua các chữ có dem[i] == 0, cập nhật chữ nhiều nhất khi dem[i] > max_sl và chữ ít nhất khi dem[i] < min_sl để tự động giữ chữ đứng trước khi hòa.",
            "In dòng 1 gồm chữ nhiều nhất cùng max_sl, dòng 2 gồm chữ ít nhất cùng min_sl.",
        ],
        "solution": (
            "# Đếm tần suất 26 chữ cái thường rồi quét theo thứ tự a..z để tìm cực đại và cực tiểu\n"
            "s = input().strip()\n"
            "dem = [0] * 26\n"
            "for ch in s:\n"
            "    dem[ord(ch) - 97] += 1\n"
            "max_sl = -1\n"
            "max_ch = ''\n"
            "min_sl = len(s) + 1\n"
            "min_ch = ''\n"
            "for i in range(26):\n"
            "    if dem[i] > 0:\n"
            "        if dem[i] > max_sl:\n"
            "            max_sl = dem[i]\n"
            "            max_ch = chr(97 + i)\n"
            "        if dem[i] < min_sl:\n"
            "            min_sl = dem[i]\n"
            "            min_ch = chr(97 + i)\n"
            "print(max_ch, max_sl)\n"
            "print(min_ch, min_sl)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("banana", 1),
            ("danang", 1),
            ("zzzaa", 1),
            ("hoatienhoavang", 1),
            ("abcdefghijklmnopqrstuvwxyz" * 50, 2),
            ("a" * 500 + "b" * 300 + "z", 2),
            ("zyxwvutsrqponmlkjihgfedcba" * 40 + "mm", 2),
            ("eeedddcccbbbaaa" * 60 + "k", 2),
            ("pythonprogramming" * 70, 2),
            ("danangcity" * 100 + "q", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM DANH-SACH (7 bài: DL082 - DL088)
    # ------------------------------------------------------------------

    # 22. DL082
    {
        "id": "DL082",
        "title": "Tổng bình phương hiệu hai phần tử liền kề",
        "filename": "TONGBPHIEUKE.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên đường dạo bộ ven suối ở xã Bà Nà, nhóm khảo sát thiên nhiên của lớp Năm đặt "
            "N cột mốc đo độ cao theo đúng thứ tự từ chân dốc lên đỉnh, ghi lại thành dãy số "
            "a_1, a_2, ..., a_N. Để đánh giá độ gập ghềnh của cả cung đường, thầy địa lý tính "
            "tổng bình phương độ chênh lệch độ cao giữa mọi cặp cột mốc đứng kề nhau: "
            "(a_2 - a_1)^2 + (a_3 - a_2)^2 + ... + (a_N - a_{N-1})^2. Chỉ số gập ghềnh của "
            "cung đường là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Tính tổng bình phương hiệu giữa "
            "tất cả các cặp phần tử liền kề trong dãy."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là tổng bình phương hiệu các cặp kề nhau.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "4\n2 5 3 7",
                "explanation": (
                    "Ba cặp phần tử liền kề cho các hiệu bình phương lần lượt là (5 - 2)^2 = 9, "
                    "(3 - 5)^2 = 4 và (7 - 3)^2 = 16. "
                    "Cộng ba giá trị này ta thu được 9 + 4 + 16 = 29."
                ),
            },
            {
                "input": "5\n1 4 4 9 6",
                "explanation": (
                    "Các bình phương hiệu liên tiếp gồm (4 - 1)^2 = 9, (4 - 4)^2 = 0, (9 - 4)^2 = 25 và (6 - 9)^2 = 9. "
                    "Tổng của bốn số hạng là 9 + 0 + 25 + 9 = 43."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và danh sách N phần tử a.",
            "Khởi tạo biến tích lũy tong = 0.",
            "Duyệt chỉ số i từ 1 đến N - 1, tính độ lệch h = a[i] - a[i - 1] rồi cộng h * h vào tong.",
            "In giá trị tong ra màn hình.",
        ],
        "solution": (
            "# Duyệt từng cặp phần tử kề nhau và cộng dồn bình phương hiệu của chúng\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = 0\n"
            "for i in range(1, n):\n"
            "    h = a[i] - a[i - 1]\n"
            "    tong += h * h\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n2 5 3 7", 1),
            ("5\n1 4 4 9 6", 1),
            ("3\n10 10 10", 1),
            ("6\n1 10000 1 10000 1 10000", 1),
            ("300\n" + " ".join(str((i * 37) % 10000 + 1) for i in range(300)), 2),
            ("500\n" + " ".join(str(10000 if i % 2 == 0 else 1) for i in range(500)), 2),
            ("600\n" + " ".join(str(i + 1) for i in range(600)), 2),
            ("800\n" + " ".join(str(5000 + (i % 7) * 400) for i in range(800)), 2),
            ("1000\n" + " ".join(str((i * 173 + 19) % 10000 + 1) for i in range(1000)), 2),
            ("1200\n" + " ".join(str(10000 - (i * 7) % 9999) for i in range(1200)), 2),
        ],
    },

    # 23. DL083
    {
        "id": "DL083",
        "title": "Kiểm tra dãy cấp số nhân nguyên tăng chặt",
        "filename": "KTRACAPSONHAN.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành Toán tại trường tiểu học phường Hải Châu, cô giáo xếp N chồng "
            "khối lập phương đồ chơi thành một hàng ngang và ghi lại số khối của từng chồng là "
            "a_1, a_2, ..., a_N. Một cách xếp được gọi là tháp nhân chuẩn nếu từ chồng thứ hai "
            "trở đi, số khối mỗi chồng luôn bằng đúng số khối chồng liền trước nhân với cùng một "
            "công bội nguyên q từ 2 trở lên. Hàng khối lập phương đã cho có đạt chuẩn tháp nhân "
            "hay không?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N. Kiểm tra xem dãy có lập thành một "
            "cấp số nhân tăng chặt với công bội nguyên q >= 2 hay không."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra YES nếu dãy là cấp số nhân tăng chặt với công bội nguyên q >= 2, ngược lại in ra NO.",
        "constraints": "3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 50; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n3 6 12 24",
                "explanation": (
                    "Thương giữa hai số đầu là 6 // 3 = 2 >= 2 và chia hết hoàn toàn. "
                    "Kiểm tra tiếp thấy 6 * 2 = 12 và 12 * 2 = 24 đều khớp nên dãy là cấp số nhân tăng chặt, in YES."
                ),
            },
            {
                "input": "4\n4 6 9 12",
                "explanation": (
                    "Số thứ hai là 6 không chia hết cho số đầu tiên là 4 nên không tồn tại công bội nguyên q. "
                    "Vì vậy dãy không thỏa mãn điều kiện và màn hình in NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và danh sách N phần tử a.",
            "Kiểm tra hai phần tử đầu tiên: nếu a[1] không chia hết cho a[0] hoặc công bội q = a[1] // a[0] nhỏ hơn 2 thì kết luận ngay là NO.",
            "Ngược lại, duyệt i từ 2 đến N - 1 kiểm tra điều kiện a[i] == a[i - 1] * q; chỉ cần một vị trí sai thì đánh dấu không hợp lệ và dừng.",
            "In YES nếu mọi vị trí đều thỏa mãn, ngược lại in NO.",
        ],
        "solution": (
            "# Xác định công bội nguyên q >= 2 từ hai phần tử đầu rồi kiểm tra toàn bộ dãy\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "hop_le = True\n"
            "if a[1] % a[0] != 0:\n"
            "    hop_le = False\n"
            "else:\n"
            "    q = a[1] // a[0]\n"
            "    if q < 2:\n"
            "        hop_le = False\n"
            "    else:\n"
            "        for i in range(2, n):\n"
            "            if a[i] != a[i - 1] * q:\n"
            "                hop_le = False\n"
            "                break\n"
            "if hop_le:\n"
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
            ("4\n3 6 12 24", 1),
            ("4\n4 6 9 12", 1),
            ("5\n5 5 5 5 5", 1),
            ("10\n1 2 4 8 16 32 64 128 256 512", 1),
            ("20\n" + " ".join(str(2 ** i) for i in range(20)), 2),
            ("12\n" + " ".join(str(3 ** i) for i in range(12)), 2),
            ("7\n1 10 100 1000 10000 100000 1000000", 2),
            ("500\n" + " ".join("7" for _ in range(500)), 2),
            ("600\n" + " ".join(str(2 * i + 2) for i in range(600)), 2),
            ("800\n1 2 4 8 16 " + " ".join(str(100 + i) for i in range(795)), 2),
        ],
    },

    # 24. DL084
    {
        "id": "DL084",
        "title": "Tích mọi phần tử ngoại trừ vị trí hiện tại",
        "filename": "TICHNGOAITRUI.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Ở câu lạc bộ khoa học phường Thanh Khê, các bạn học sinh chuẩn bị N bộ linh kiện "
            "xếp thành hàng với hệ số khuếch đại lần lượt là a_1, a_2, ..., a_N. Khi tháo tạm "
            "bộ linh kiện thứ i ra để bảo dưỡng, độ khuếch đại của hệ thống còn lại bằng tích "
            "của tất cả N - 1 hệ số khác. Do tích có thể lớn rất nhanh, thầy giáo yêu cầu lấy "
            "phần dư khi chia cho 10^9 + 7 cho từng trường hợp từ 1 đến N. Dãy N giá trị phần "
            "dư nhận được là gì?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N. Với mỗi vị trí i từ 1 đến N, tính "
            "tích của tất cả N - 1 phần tử còn lại (trừ a_i) chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra N số nguyên cách nhau một dấu cách là kết quả tương ứng cho từng vị trí i.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n2 3 4 5",
                "explanation": (
                    "Bỏ lần lượt từng phần tử khỏi dãy 2, 3, 4, 5 ta có các tích: 3 * 4 * 5 = 60, "
                    "2 * 4 * 5 = 40, 2 * 3 * 5 = 30 và 2 * 3 * 4 = 24. "
                    "Mọi tích đều nhỏ hơn 10^9 + 7 nên kết quả là 60 40 30 24."
                ),
            },
            {
                "input": "3\n5 2 7",
                "explanation": (
                    "Tích ngoại trừ vị trí 1 là 2 * 7 = 14, ngoại trừ vị trí 2 là 5 * 7 = 35 "
                    "và ngoại trừ vị trí 3 là 5 * 2 = 10. "
                    "Do đó màn hình in ra 14 35 10."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N, danh sách a và đặt hằng số MOD = 1000000007.",
            "Tính mảng tích tiền tố kq độ dài N: kq[0] = 1, với mỗi i từ 1 đến N - 1 gán kq[i] = (kq[i - 1] * a[i - 1]) % MOD (lưu tích mọi phần tử bên trái i).",
            "Duyệt ngược i từ N - 1 về 0 với biến tích hậu tố phai = 1: nhân dồn kq[i] = (kq[i] * phai) % MOD rồi cập nhật phai = (phai * a[i]) % MOD.",
            "Chuyển mảng kq thành chuỗi cách nhau bằng dấu cách và in ra màn hình.",
        ],
        "solution": (
            "# Dùng tích tiền tố bên trái và tích hậu tố bên phải theo modulo 10^9 + 7 trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "mod = 1000000007\n"
            "kq = [1] * n\n"
            "for i in range(1, n):\n"
            "    kq[i] = (kq[i - 1] * a[i - 1]) % mod\n"
            "phai = 1\n"
            "for i in range(n - 1, -1, -1):\n"
            "    kq[i] = (kq[i] * phai) % mod\n"
            "    phai = (phai * a[i]) % mod\n"
            "out = []\n"
            "for x in kq:\n"
            "    out.append(str(x))\n"
            "print(' '.join(out))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n2 3 4 5", 1),
            ("3\n5 2 7", 1),
            ("2\n999999 1000000", 1),
            ("5\n1000 2000 3000 4000 5000", 1),
            ("250\n" + " ".join(str(i + 2) for i in range(250)), 2),
            ("400\n" + " ".join(str((i * 12345 + 7) % 1000000 + 1) for i in range(400)), 2),
            ("500\n" + " ".join(str(1000000 - i) for i in range(500)), 2),
            ("600\n" + " ".join(str(999983 if i % 3 == 0 else 500000) for i in range(600)), 2),
            ("800\n" + " ".join(str((i * 7919 + 13) % 1000000 + 1) for i in range(800)), 2),
            ("1000\n" + " ".join(str((i * 997 + 1) % 1000000 + 1) for i in range(1000)), 2),
        ],
    },

    # 25. DL085
    {
        "id": "DL085",
        "title": "Đoạn con dài nhất có số không bằng số một",
        "filename": "DOAN0BANG1.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giải giao hữu bóng bàn thiếu nhi phường Sơn Trà, trọng tài ghi lại kết quả "
            "của N ván đấu liên tiếp thành dãy chỉ gồm số 0 (đội Xanh thắng) và số 1 (đội Đỏ "
            "thắng). Bình luận viên muốn tìm chuỗi ván đấu liên tiếp dài nhất mà hai đội hòa "
            "nhau hoàn toàn, tức số lượng số 0 bằng đúng số lượng số 1. Đề bài đảm bảo luôn có "
            "ít nhất một đoạn cân bằng như vậy. Độ dài lớn nhất của chuỗi ván đấu đó là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy gồm N phần tử chỉ nhận giá trị 0 hoặc 1 (đảm bảo có ít nhất một đoạn con "
            "hợp lệ). Tìm độ dài lớn nhất của một đoạn con liên tiếp có số lượng số 0 bằng đúng "
            "số lượng số 1."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên (0 hoặc 1) cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên dương là độ dài lớn nhất của đoạn con cân bằng.",
        "constraints": "2 <= N <= 10^5; a_i thuộc {0, 1}; luôn tồn tại ít nhất một đoạn con hợp lệ.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6\n0 1 0 0 1 1",
                "explanation": (
                    "Toàn bộ dãy 6 phần tử gồm ba số 0 và ba số 1 nên chính cả dãy là một đoạn cân bằng. "
                    "Vì không thể dài hơn 6 nên đáp án là 6."
                ),
            },
            {
                "input": "7\n1 1 0 1 0 1 1",
                "explanation": (
                    "Đoạn liên tiếp gồm 4 phần tử 1, 0, 1, 0 (từ vị trí 2 đến vị trí 5) có hai số 0 và hai số 1. "
                    "Mọi đoạn dài 6 phần tử đều có nhiều số 1 hơn số 0 nên độ dài lớn nhất là 4."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và dãy nhị phân a.",
            "Quy ước cộng +1 khi gặp số 1 và trừ -1 khi gặp số 0; khi đó một đoạn con có số lượng 0 bằng số lượng 1 tương đương với tổng cộng dồn ở hai đầu đoạn bằng nhau.",
            "Dùng từ điển vi_tri_dau lưu vị trí xuất hiện đầu tiên của mỗi tổng tiền tố, khởi tạo vi_tri_dau = {0: -1}, tong = 0, max_dai = 0.",
            "Duyệt chỉ số i từ 0 đến N - 1: cập nhật tong; nếu tong đã có trong vi_tri_dau thì cập nhật max_dai = max(max_dai, i - vi_tri_dau[tong]), ngược lại ghi nhận vi_tri_dau[tong] = i; cuối cùng in max_dai.",
        ],
        "solution": (
            "# Đổi 0 thành -1 rồi dùng tổng tiền tố kết hợp từ điển lưu vị trí đầu tiên trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "vi_tri_dau = {0: -1}\n"
            "tong = 0\n"
            "max_dai = 0\n"
            "for i in range(n):\n"
            "    if a[i] == 1:\n"
            "        tong += 1\n"
            "    else:\n"
            "        tong -= 1\n"
            "    if tong in vi_tri_dau:\n"
            "        dai = i - vi_tri_dau[tong]\n"
            "        if dai > max_dai:\n"
            "            max_dai = dai\n"
            "    else:\n"
            "        vi_tri_dau[tong] = i\n"
            "print(max_dai)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n0 1 0 0 1 1", 1),
            ("7\n1 1 0 1 0 1 1", 1),
            ("2\n1 0", 1),
            ("10\n0 0 0 1 1 0 1 1 1 1", 1),
            ("300\n" + " ".join("0" if i < 120 else "1" for i in range(300)), 2),
            ("500\n" + " ".join(str(i % 2) for i in range(500)), 2),
            ("600\n" + " ".join("1" if (i * 7 + 3) % 5 < 2 else "0" for i in range(600)), 2),
            ("800\n" + " ".join("0" if (i // 4) % 2 == 0 else "1" for i in range(800)), 2),
            ("1000\n" + " ".join("1" if i < 100 or i >= 700 else str((i * 3) % 2) for i in range(1000)), 2),
            ("1200\n" + " ".join(str(((i * 13 + 5) // 3) % 2) for i in range(1200)), 2),
        ],
    },

    # 26. DL086
    {
        "id": "DL086",
        "title": "Đếm đoạn con có tổng không vượt quá S",
        "filename": "DEMDOANTONGKHOQUAS.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhân hội chợ mùa xuân ở phường An Hải, có N gian hàng thủ công nằm liên tiếp dọc "
            "một tuyến phố với giá vé tham quan lần lượt là a_1, a_2, ..., a_N đồng. Nhóm học "
            "sinh của Gia Bảo mang theo tổng ngân sách S đồng và muốn chọn một dãy gian hàng "
            "đứng kề nhau bất kỳ để ghé thăm sao cho tổng tiền vé không vượt quá S. Hỏi nhóm "
            "của Gia Bảo có tất cả bao nhiêu cách chọn đoạn gian hàng thỏa mãn?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N và số nguyên dương S. Đếm tổng số đoạn "
            "con liên tiếp (l, r) với 1 <= l <= r <= N có tổng các phần tử không vượt quá S."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên dương N và S cách nhau một dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là số lượng đoạn con liên tiếp có tổng không vượt quá S.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9; 1 <= S <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= a_i <= 10^4; 1 <= S <= 10^7.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^9; 1 <= S <= 10^14.",
        ],
        "examples": [
            {
                "input": "4 6\n2 1 3 4",
                "explanation": (
                    "Các đoạn đơn lẻ [2], [1], [3], [4] đều có tổng không quá 6 (4 đoạn). "
                    "Thêm các đoạn dài hơn là [2, 1] tổng 3, [1, 3] tổng 4 và [2, 1, 3] tổng 6, tất cả có 7 đoạn hợp lệ."
                ),
            },
            {
                "input": "5 5\n3 2 1 4 2",
                "explanation": (
                    "Cả năm đoạn gồm 1 phần tử đều nhỏ hơn hoặc bằng 5. "
                    "Ngoài ra có thêm ba đoạn độ dài 2 là [3, 2], [2, 1] và [1, 4] có tổng không vượt quá 5, nên kết quả là 8."
                ),
            },
        ],
        "steps": [
            "Đọc N, S và danh sách N số nguyên dương a.",
            "Vì mọi phần tử đều dương, tổng đoạn con tăng khi mở rộng sang phải và giảm khi thu hẹp từ bên trái; dùng kỹ thuật hai con trỏ trượt cửa sổ với trai = 0, tong = 0, dem = 0.",
            "Duyệt đầu phải phai từ 0 đến N - 1: cộng a[phai] vào tong, rồi lặp thu hẹp trai (trừ a[trai] và tăng trai) chừng nào tong > S.",
            "Khi cửa sổ [trai..phai] hợp lệ, mọi đoạn kết thúc tại phai và bắt đầu từ trai đến phai đều hợp lệ nên cộng (phai - trai + 1) vào dem; cuối cùng in dem.",
        ],
        "solution": (
            "# Dùng hai con trỏ trượt cửa sổ trên dãy số dương để đếm mọi đoạn có tổng <= S trong O(N)\n"
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "trai = 0\n"
            "tong = 0\n"
            "dem = 0\n"
            "for phai in range(n):\n"
            "    tong += a[phai]\n"
            "    while tong > s:\n"
            "        tong -= a[trai]\n"
            "        trai += 1\n"
            "    dem += phai - trai + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 6\n2 1 3 4", 1),
            ("5 5\n3 2 1 4 2", 1),
            ("4 2\n5 6 7 8", 1),
            ("6 100\n10 20 30 15 10 5", 1),
            ("300 5000000000\n" + " ".join(str(100000000 + (i * 37) % 900000000) for i in range(300)), 2),
            ("500 100000000000000\n" + " ".join(str(1000000000 - i * 1000) for i in range(500)), 2),
            ("600 2500000000\n" + " ".join(str(500000000 + (i * 1234567) % 500000000) for i in range(600)), 2),
            ("800 1000000000\n" + " ".join(str(200000000 + (i % 9) * 100000000) for i in range(800)), 2),
            ("1000 15000000000\n" + " ".join(str((i * 9876543 + 11) % 1000000000 + 1) for i in range(1000)), 2),
            ("1200 30000000000\n" + " ".join(str(1000000000 if i % 20 == 0 else 50000000) for i in range(1200)), 2),
        ],
    },

    # 27. DL087
    {
        "id": "DL087",
        "title": "Đếm cặp phần tử chênh lệch không quá D",
        "filename": "CAPHIEUKHOQUAD.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Giải cờ vua tiểu học mở rộng tại phường Cẩm Lệ quy tụ N kỳ thủ nhí với điểm xếp "
            "hạng tương ứng là a_1, a_2, ..., a_N. Để các trận đấu tập diễn ra cân tài cân sức, "
            "ban chuyên môn chỉ ghép hai kỳ thủ khác nhau vào một cặp nếu độ chênh lệch điểm "
            "xếp hạng giữa họ không vượt quá ngưỡng D. Hai cặp chỉ khác thứ tự đứng được tính "
            "là một cặp. Tổng cộng có bao nhiêu cặp kỳ thủ hợp lệ?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N và số nguyên không âm D. Đếm số lượng "
            "cặp chỉ số (i, j) với 1 <= i < j <= N sao cho |a_i - a_j| <= D."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên N và D cách nhau một dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là số cặp chỉ số thỏa mãn điều kiện.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^9; 0 <= D <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i <= 10^4; 0 <= D <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^9; 0 <= D <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 2\n1 5 3 4 2",
                "explanation": (
                    "Sắp xếp dãy tăng dần thành 1, 2, 3, 4, 5. "
                    "Các cặp có hiệu không vượt quá 2 gồm (1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (3, 5) và (4, 5), tổng cộng 7 cặp."
                ),
            },
            {
                "input": "5 3\n10 4 7 15 11",
                "explanation": (
                    "Sau khi sắp tăng ta có 4, 7, 10, 11 và 15. "
                    "Chỉ có ba cặp chênh lệch không vượt quá 3 là (4, 7), (7, 10) và (10, 11) nên đáp án là 3."
                ),
            },
        ],
        "steps": [
            "Đọc N, D và danh sách N điểm xếp hạng a.",
            "Sắp xếp danh sách a theo thứ tự tăng dần; việc sắp xếp không làm thay đổi số lượng cặp có độ chênh lệch không quá D.",
            "Dùng hai con trỏ trên mảng đã sắp xếp: đặt trai = 0, dem = 0, duyệt phai từ 0 đến N - 1 và tăng trai chừng nào a[phai] - a[trai] > D.",
            "Khi đó mọi chỉ số từ trai đến phai - 1 đều ghép cặp hợp lệ với phai, nên cộng (phai - trai) vào dem; cuối cùng in dem.",
        ],
        "solution": (
            "# Sắp xếp dãy tăng dần rồi dùng hai con trỏ đếm các cặp có hiệu <= D trong O(N log N)\n"
            "n, d = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "trai = 0\n"
            "dem = 0\n"
            "for phai in range(n):\n"
            "    while a[phai] - a[trai] > d:\n"
            "        trai += 1\n"
            "    dem += phai - trai\n"
            "print(dem)"
        ),
        "starterCode": (
            "n, d = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2\n1 5 3 4 2", 1),
            ("5 3\n10 4 7 15 11", 1),
            ("6 0\n4 7 4 9 7 4", 1),
            ("5 1\n10 20 30 40 50", 1),
            ("300 100000000\n" + " ".join(str((i * 123456789 + 7) % 1000000000 + 1) for i in range(300)), 2),
            ("500 0\n" + " ".join(str(500000000 + (i % 10) * 10000000) for i in range(500)), 2),
            ("600 1000000000\n" + " ".join(str(1000000000 - i * 100000) for i in range(600)), 2),
            ("800 50000000\n" + " ".join(str((i * 999983 + 19) % 1000000000 + 1) for i in range(800)), 2),
            ("1000 250000000\n" + " ".join(str((i * 4567891 + 3) % 1000000000 + 1) for i in range(1000)), 2),
            ("1200 10000000\n" + " ".join(str(100000000 + (i * 77777) % 200000000) for i in range(1200)), 2),
        ],
    },

    # 28. DL088
    {
        "id": "DL088",
        "title": "Cặp hai số gần nhau nhất từ hai dãy",
        "filename": "HAISOGANNHAT2DAY.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Đội chế tạo thuyền mô hình ở phường Liên Chiểu có N thanh khung thân dài a_1, ..., a_N "
            "milimét và M thanh buồm dài b_1, ..., b_M milimét. Để mô hình cân đối nhất, các bạn "
            "cần chọn một thanh ở nhóm A ghép với một thanh ở nhóm B sao cho độ chênh lệch chiều "
            "dài |a_i - b_j| nhỏ nhất có thể. Nếu có nhiều cặp cùng đạt độ lệch nhỏ nhất thì ưu "
            "tiên chọn thanh a_i ngắn hơn, rồi mới đến b_j ngắn hơn. Độ lệch nhỏ nhất cùng kích "
            "thước hai thanh được chọn là bao nhiêu?"
        ),
        "requirement": (
            "Cho hai dãy số nguyên dương A (N phần tử) và B (M phần tử). Tìm cặp (a_i, b_j) "
            "sao cho |a_i - b_j| nhỏ nhất; nếu hòa thì ưu tiên a_i nhỏ nhất, tiếp đến b_j nhỏ "
            "nhất. In ra ba số: |a_i - b_j|, a_i và b_j."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên dương N và M cách nhau một dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương của dãy A. "
            "Dòng thứ ba chứa M số nguyên dương của dãy B."
        ),
        "outputDesc": "In ra ba số nguyên cách nhau bởi dấu cách lần lượt là độ lệch nhỏ nhất, giá trị a_i và giá trị b_j.",
        "constraints": "1 <= N, M <= 10^5; 1 <= a_i, b_j <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M <= 200; 1 <= a_i, b_j <= 10^4.",
            "Subtest 2 (60%): 1 <= N, M <= 10^5; 1 <= a_i, b_j <= 10^9.",
        ],
        "examples": [
            {
                "input": "3 3\n4 12 20\n7 15 18",
                "explanation": (
                    "Ghép từng phần tử gần nhau giữa hai dãy ta có |4 - 7| = 3, |12 - 15| = 3 và |20 - 18| = 2. "
                    "Độ lệch nhỏ nhất bằng 2 ứng với cặp a_i = 20 và b_j = 18 nên kết quả là 2 20 18."
                ),
            },
            {
                "input": "4 3\n2 9 14 25\n5 10 20",
                "explanation": (
                    "Trong mọi cặp ghép giữa A và B, cặp (9, 10) tạo ra độ chênh lệch nhỏ nhất là |9 - 10| = 1. "
                    "Vì vậy chương trình in ra ba số 1 9 10."
                ),
            },
        ],
        "steps": [
            "Đọc N, M cùng hai danh sách số nguyên dương A và B.",
            "Sắp xếp cả A và B theo thứ tự tăng dần để dễ so sánh các phần tử gần nhau nhất.",
            "Đặt hai con trỏ i = 0 (trên A) và j = 0 (trên B), lưu kỷ lục tốt nhất gồm (lech_min, best_a, best_b) khởi tạo từ cặp đầu tiên.",
            "Lặp chừng nào i < N và j < M: tính độ lệch hiện tại và cập nhật kỷ lục nếu bộ ba (lech, A[i], B[j]) nhỏ hơn theo thứ tự từ điển; sau đó tăng con trỏ ứng với phần tử nhỏ hơn (nếu A[i] == B[j] thì dừng ngay vì đã đạt độ lệch 0 với giá trị nhỏ nhất).",
        ],
        "solution": (
            "# Sắp xếp hai dãy tăng dần rồi dùng hai con trỏ tìm cặp có |a_i - b_j| nhỏ nhất theo thứ tự ưu tiên\n"
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "a.sort()\n"
            "b.sort()\n"
            "i = 0\n"
            "j = 0\n"
            "lech_min = abs(a[0] - b[0])\n"
            "best_a = a[0]\n"
            "best_b = b[0]\n"
            "while i < n and j < m:\n"
            "    va = a[i]\n"
            "    vb = b[j]\n"
            "    lech = abs(va - vb)\n"
            "    if lech < lech_min or (lech == lech_min and (va < best_a or (va == best_a and vb < best_b))):\n"
            "        lech_min = lech\n"
            "        best_a = va\n"
            "        best_b = vb\n"
            "    if va < vb:\n"
            "        i += 1\n"
            "    elif va > vb:\n"
            "        j += 1\n"
            "    else:\n"
            "        break\n"
            "print(lech_min, best_a, best_b)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 3\n4 12 20\n7 15 18", 1),
            ("4 3\n2 9 14 25\n5 10 20", 1),
            ("3 3\n5 7 9\n6 8 10", 1),
            ("4 4\n10 20 30 40\n25 20 15 10", 1),
            (
                "300 300\n"
                + " ".join(str(100000000 + i * 3000001) for i in range(300))
                + "\n"
                + " ".join(str(100000500 + j * 3000007) for j in range(300)),
                2,
            ),
            (
                "400 350\n"
                + " ".join(str((i * 1234567 + 19) % 1000000000 + 1) for i in range(400))
                + "\n"
                + " ".join(str((j * 2345679 + 41) % 1000000000 + 1) for j in range(350)),
                2,
            ),
            (
                "500 500\n"
                + " ".join(str(999999999 - i * 100000) for i in range(500))
                + "\n"
                + " ".join(str(999999998 - j * 100000) for j in range(500)),
                2,
            ),
            (
                "600 400\n"
                + " ".join(str(500000000 + (i % 50) * 1000) for i in range(600))
                + "\n"
                + " ".join(str(500000000 + (j % 40) * 1000) for j in range(400)),
                2,
            ),
            (
                "700 700\n"
                + " ".join(str((i * 999983 + 11) % 1000000000 + 1) for i in range(700))
                + "\n"
                + " ".join(str((j * 999979 + 29) % 1000000000 + 1) for j in range(700)),
                2,
            ),
            (
                "800 800\n"
                + " ".join(str(1000000000 - (i * 1111111) % 999999999) for i in range(800))
                + "\n"
                + " ".join(str(1000000000 - (j * 1111117) % 999999999) for j in range(800)),
                2,
            ),
        ],
    },
]
