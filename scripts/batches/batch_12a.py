# -*- coding: utf-8 -*-
"""
Đợt 12a: 29 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: so-hoc (SH068–SH074), chu-so (CS068–CS074),
xau-ky-tu (XK068–XK074), danh-sach (DL067–DL074).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM SO-HOC (7 bài: SH068 - SH074)
    # ------------------------------------------------------------------

    # 1. SH068
    {
        "id": "SH068",
        "title": "Kiểm tra số nguyên tố Mersenne",
        "filename": "MERSENNE.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu, câu lạc bộ Tin học Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê "
            "tổ chức buổi đố vui khám phá những con số kỳ diệu trong toán học. "
            "Thầy giáo giới thiệu số nguyên tố Mersenne: vừa là số nguyên tố vừa có tổng với 1 "
            "bằng một lũy thừa đúng của hai như 3, 7, 31 hay 127. Bạn Hoàng Nam vừa bốc được "
            "chiếc thẻ ghi số nguyên dương N từ hộp thăm trên bàn. Liệu con số trên tay Nam "
            "có thỏa mãn cả hai tính chất hiếm có ấy hay không?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem N có phải là số nguyên tố Mersenne hay không "
            "(vừa là số nguyên tố, vừa có N + 1 là lũy thừa đúng của 2)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số nguyên tố Mersenne, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "31",
                "explanation": (
                    "Số 31 chỉ chia hết cho 1 và 31 nên là số nguyên tố. "
                    "Ngoài ra 31 + 1 = 32 = 2^5 là lũy thừa đúng của 2, do đó màn hình in YES."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Tuy 15 + 1 = 16 = 2^4 là lũy thừa của 2 nhưng 15 = 3 x 5 là hợp số. "
                    "Vì không thỏa mãn điều kiện nguyên tố nên đáp án là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và gán m = N + 1 để kiểm tra điều kiện lũy thừa của 2.",
            "Chia liên tiếp m cho 2 chừng nào m còn chẵn; nếu sau vòng lặp m khác 1 thì N không phải số Mersenne.",
            "Nếu m bằng 1, tiếp tục kiểm tra tính nguyên tố của N bằng cách thử các ước từ 2 đến phần nguyên căn bậc hai của N.",
            "In YES khi N đạt cả hai điều kiện, ngược lại in NO.",
        ],
        "solution": (
            "# Kiểm tra N + 1 là lũy thừa của 2 và N là số nguyên tố\n"
            "n = int(input())\n"
            "m = n + 1\n"
            "while m % 2 == 0:\n"
            "    m //= 2\n"
            "la_mersenne = (m == 1)\n"
            "if la_mersenne:\n"
            "    d = 2\n"
            "    while d * d <= n:\n"
            "        if n % d == 0:\n"
            "            la_mersenne = False\n"
            "            break\n"
            "        d += 1\n"
            "if la_mersenne:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("7", 1),
            ("15", 1),
            ("127", 1),
            ("2047", 2),
            ("8191", 2),
            ("65535", 2),
            ("131071", 2),
            ("524287", 2),
            ("999983", 2),
        ],
    },

    # 2. SH069
    {
        "id": "SH069",
        "title": "Chữ số lớn nhất của tổng ước thực sự",
        "filename": "CSMAXTONGUOC.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong sân Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, lớp 5A đang chơi "
            "trò truy tìm mật mã khóa rương bằng kiến thức về ước số. Mỗi đội nhận được một "
            "số nguyên dương N khắc trên tấm gỗ rồi phải liệt kê tất cả các ước thực sự nhỏ hơn "
            "chính N để cộng dồn thành một tổng chung. Sau khi có tổng ấy, chữ số lớn nhất xuất hiện "
            "trong tổng chính là con số mở ngăn khóa bí mật. Bạn Thảo Nguyên đang ghi lại số N "
            "của đội mình để xác định thật nhanh mật mã cần tìm."
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính tổng tất cả các ước nguyên dương thực sự (nhỏ hơn N) của N, "
            "sau đó tìm chữ số lớn nhất trong tổng vừa tính."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một chữ số duy nhất là chữ số lớn nhất trong tổng các ước thực sự của N.",
        "constraints": "2 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Các ước thực sự của 12 gồm 1, 2, 3, 4 và 6 nên tổng bằng 1 + 2 + 3 + 4 + 6 = 16. "
                    "Trong hai chữ số 1 và 6 của 16, chữ số lớn nhất là 6."
                ),
            },
            {
                "input": "28",
                "explanation": (
                    "Số 28 có các ước thực sự là 1, 2, 4, 7 và 14, cộng lại được đúng 28. "
                    "So sánh hai chữ số 2 và 8, ta thu được chữ số lớn nhất bằng 8."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo tổng ước thực sự tong = 1 vì mọi N >= 2 đều có ước 1.",
            "Duyệt các ước d từ 2 đến phần nguyên căn bậc hai của N: khi N chia hết cho d thì cộng d vào tong, và nếu N // d khác d thì cộng thêm N // d.",
            "Tách từng chữ số của tong bằng phép chia lấy dư cho 10 để cập nhật chữ số lớn nhất.",
            "In chữ số lớn nhất tìm được ra màn hình.",
        ],
        "solution": (
            "# Tính tổng các ước thực sự của N trong O(sqrt(N)) rồi tìm chữ số lớn nhất\n"
            "n = int(input())\n"
            "tong = 1\n"
            "d = 2\n"
            "while d * d <= n:\n"
            "    if n % d == 0:\n"
            "        tong += d\n"
            "        khac = n // d\n"
            "        if khac != d:\n"
            "            tong += khac\n"
            "    d += 1\n"
            "cs_max = 0\n"
            "tam = tong\n"
            "while tam > 0:\n"
            "    cs = tam % 10\n"
            "    if cs > cs_max:\n"
            "        cs_max = cs\n"
            "    tam //= 10\n"
            "print(cs_max)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("12", 1),
            ("36", 1),
            ("997", 1),
            ("4096", 2),
            ("12345", 2),
            ("55440", 2),
            ("83160", 2),
            ("99991", 2),
            ("100000", 2),
        ],
    },

    # 3. SH070
    {
        "id": "SH070",
        "title": "Tìm cặp số tổng nhỏ nhất biết ƯCLN và BCNN",
        "filename": "TIMABUCLNBCNN.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Ở góc thực hành sáng tạo Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, hai bạn Minh Trí "
            "và Gia Hân ghép hai thanh nẹp tre dài a và b milimét để làm khung diều giấy. "
            "Thầy phụ trách yêu cầu ước chung lớn nhất của hai độ dài đúng bằng G còn bội chung nhỏ nhất "
            "đúng bằng L sao cho khớp kích thước mẫu vẽ sẵn. Để tiết kiệm nguyên liệu tre nhất, "
            "hai bạn muốn tổng độ dài a + b nhỏ nhất có thể với a không lớn hơn b. "
            "Cặp kích thước a và b nào sẽ đáp ứng trọn vẹn bài toán của nhóm?"
        ),
        "requirement": (
            "Cho hai số nguyên dương G và L (đảm bảo L chia hết cho G). Tìm cặp số nguyên dương "
            "(a, b) thỏa mãn a <= b, UCLN(a, b) = G, BCNN(a, b) = L và tổng a + b đạt giá trị nhỏ nhất."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương G và L cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên dương a và b (a <= b) cách nhau một dấu cách.",
        "constraints": "1 <= G <= L <= 10^6; L chia hết cho G.",
        "subtests": [
            "Subtest 1 (40%): 1 <= G <= L <= 1 000.",
            "Subtest 2 (60%): 1 <= G <= L <= 10^6.",
        ],
        "examples": [
            {
                "input": "6 72",
                "explanation": (
                    "Đặt m = 72 // 6 = 12, các cặp ước nguyên tố cùng nhau (u, v) với u * v = 12 và u <= v "
                    "gồm (1, 12) và (3, 4). Nhân với G = 6 ta được hai cặp (6, 72) có tổng 78 và (18, 24) "
                    "có tổng 42, nên cặp có tổng nhỏ nhất là 18 24."
                ),
            },
            {
                "input": "5 30",
                "explanation": (
                    "Ta có m = 30 // 5 = 6 với các phân tích nguyên tố cùng nhau (1, 6) và (2, 3). "
                    "Nhân G = 5 cho ra (5, 30) tổng 35 và (10, 15) tổng 25, vì vậy chọn 10 15."
                ),
            },
        ],
        "steps": [
            "Đặt m = L // G; mọi cặp hợp lệ đều có dạng a = u * G, b = v * G với u * v = m, u <= v và UCLN(u, v) = 1.",
            "Nhận xét u + v nhỏ nhất khi u tiến sát căn bậc hai của m nhất có thể, nên ta tìm phần nguyên r = sqrt(m).",
            "Duyệt ngược u từ r về 1: khi m chia hết cho u, đặt v = m // u và dùng thuật toán Euclid kiểm tra UCLN(u, v) == 1.",
            "Ngay khi gặp cặp đầu tiên thỏa mãn, in u * G và v * G rồi dừng vòng lặp.",
        ],
        "solution": (
            "# Đặt m = L // G, tìm ước u <= sqrt(m) lớn nhất sao cho UCLN(u, m // u) = 1\n"
            "g, l = map(int, input().split())\n"
            "m = l // g\n"
            "r = int(m ** 0.5)\n"
            "while (r + 1) * (r + 1) <= m:\n"
            "    r += 1\n"
            "while r * r > m:\n"
            "    r -= 1\n"
            "for u in range(r, 0, -1):\n"
            "    if m % u == 0:\n"
            "        v = m // u\n"
            "        x = u\n"
            "        y = v\n"
            "        while y != 0:\n"
            "            x, y = y, x % y\n"
            "        if x == 1:\n"
            "            print(u * g, v * g)\n"
            "            break"
        ),
        "starterCode": (
            "g, l = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 72", 1),
            ("5 30", 1),
            ("12 12", 1),
            ("1 840", 1),
            ("10 12000", 2),
            ("1 999999", 2),
            ("15 900900", 2),
            ("13 999999", 2),
            ("1 720720", 2),
            ("250 1000000", 2),
        ],
    },

    # 4. SH071
    {
        "id": "SH071",
        "title": "Đếm cặp số nguyên tố họ hàng",
        "filename": "NTHOHANG4.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi ngoại khóa tại Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, "
            "nhóm học sinh khối 5 đọc cuốn sách về những cặp số nguyên tố cách đều nhau. "
            "Bên cạnh cặp sinh đôi cách nhau hai đơn vị, toán học còn gọi hai số nguyên tố "
            "cách nhau đúng bốn đơn vị như (3, 7) hay (13, 17) là cặp số nguyên tố họ hàng. "
            "Cô thủ thư đặt thử thách đếm số cặp nguyên tố họ hàng không vượt quá N. "
            "Bạn Nhật Minh muốn tìm ra đáp số chính xác cho mọi giá trị N."
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số lượng cặp số nguyên tố họ hàng dạng (p, p + 4) "
            "sao cho cả p và p + 4 đều là số nguyên tố và p + 4 <= N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng cặp số nguyên tố họ hàng thỏa mãn.",
        "constraints": "7 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 7 <= N <= 500.",
            "Subtest 2 (60%): 7 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "20",
                "explanation": (
                    "Không vượt quá 20 có ba cặp số nguyên tố cách nhau 4 đơn vị là (3, 7), (7, 11) "
                    "và (13, 17). Tổng cộng có 3 cặp thỏa mãn."
                ),
            },
            {
                "input": "50",
                "explanation": (
                    "Từ 2 đến 50 có sáu cặp số nguyên tố họ hàng gồm (3, 7), (7, 11), (13, 17), "
                    "(19, 23), (37, 41) và (43, 47). Vì vậy số lượng cần tìm là 6."
                ),
            },
        ],
        "steps": [
            "Tạo danh sách đánh dấu sang gồm N + 1 phần tử bằng 1, rồi đặt sang[0] = 0 và sang[1] = 0.",
            "Chạy sàng Eratosthenes với i từ 2 đến căn bậc hai của N: nếu sang[i] == 1 thì đánh dấu các bội của i từ i*i đến N bằng 0.",
            "Duyệt p từ 2 đến N - 4 và tăng biến đếm lên 1 mỗi khi cả sang[p] và sang[p + 4] đều bằng 1.",
            "In tổng số cặp đếm được ra màn hình.",
        ],
        "solution": (
            "# Dùng sàng Eratosthenes tìm số nguyên tố đến N rồi đếm cặp (p, p + 4)\n"
            "n = int(input())\n"
            "sang = [1] * (n + 1)\n"
            "sang[0] = 0\n"
            "sang[1] = 0\n"
            "i = 2\n"
            "while i * i <= n:\n"
            "    if sang[i] == 1:\n"
            "        j = i * i\n"
            "        while j <= n:\n"
            "            sang[j] = 0\n"
            "            j += i\n"
            "    i += 1\n"
            "dem = 0\n"
            "for p in range(2, n - 3):\n"
            "    if sang[p] == 1 and sang[p + 4] == 1:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7", 1),
            ("20", 1),
            ("100", 1),
            ("500", 1),
            ("2000", 2),
            ("10000", 2),
            ("25000", 2),
            ("50000", 2),
            ("80000", 2),
            ("100000", 2),
        ],
    },

    # 5. SH072
    {
        "id": "SH072",
        "title": "Đếm ước lập phương đúng",
        "filename": "DEMUOCLAPPHUONG.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Xưởng mô hình gỗ tại phường Liên Chiểu vừa gửi tặng đội sáng tạo Trường Tiểu học "
            "Ngô Sĩ Liên lô hàng gồm đúng N khối lập phương nhỏ bằng nhau. Cô giáo hướng dẫn "
            "các bạn chia đều toàn bộ N khối gỗ vào các hộp nhỏ giống hệt nhau, sao cho số khối d "
            "trong mỗi hộp xếp khít thành một hình lập phương lớn dạng x^3. Mỗi cỡ hộp hợp lệ "
            "tương ứng một ước lập phương đúng của N. Với lô hàng lên tới nghìn tỷ khối, "
            "có tất cả bao nhiêu cỡ hộp d thỏa mãn?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số lượng ước nguyên dương d của N sao cho d là số lập phương đúng "
            "(tồn tại số nguyên dương x để d = x^3)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên duy nhất là số lượng ước lập phương đúng của N.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "216",
                "explanation": (
                    "Phân tích thừa số nguyên tố ta có 216 = 2^3 x 3^3. "
                    "Số mũ của 2 và 3 đều chia lấy nguyên cho 3 được 1, nên số ước lập phương là "
                    "(1 + 1) x (1 + 1) = 4, gồm 1, 8, 27 và 216."
                ),
            },
            {
                "input": "64",
                "explanation": (
                    "Ta có 64 = 2^6, số mũ 6 chia nguyên cho 3 được 2 nên tạo ra 2 + 1 = 3 ước "
                    "lập phương đúng. Ba ước đó lần lượt là 1 = 1^3, 8 = 2^3 và 64 = 4^3."
                ),
            },
        ],
        "steps": [
            "Nhận xét: nếu N = p1^e1 * p2^e2 * ... thì một ước là lập phương đúng khi số mũ của mỗi thừa số nguyên tố chia hết cho 3, cho ra tích các (ei // 3 + 1).",
            "Khởi tạo kết quả kq = 1, tách trước thừa số 2 để đếm số mũ e2 rồi nhân kq với (e2 // 3 + 1).",
            "Duyệt các số lẻ d = 3, 5, 7, ... chừng nào d * d * d <= N (vì mọi thừa số lớn hơn căn bậc ba của phần còn lại có số mũ tối đa 2 nên không làm tăng kết quả).",
            "Với mỗi d chia hết N, đếm số mũ e, nhân kq với (e // 3 + 1) rồi cuối cùng in kq.",
        ],
        "solution": (
            "# Phân tích thừa số nguyên tố đến căn bậc 3 để nhân (e // 3 + 1)\n"
            "n = int(input())\n"
            "kq = 1\n"
            "e = 0\n"
            "while n % 2 == 0:\n"
            "    n //= 2\n"
            "    e += 1\n"
            "if e >= 3:\n"
            "    kq *= (e // 3 + 1)\n"
            "d = 3\n"
            "while d * d * d <= n:\n"
            "    if n % d == 0:\n"
            "        e = 0\n"
            "        while n % d == 0:\n"
            "            n //= d\n"
            "            e += 1\n"
            "        if e >= 3:\n"
            "            kq *= (e // 3 + 1)\n"
            "    d += 2\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("24", 1),
            ("216", 1),
            ("46656", 1),
            ("1000000000", 2),
            ("999999999989", 2),
            ("1000000000000", 2),
            ("729000000000", 2),
            ("524288000000", 2),
            ("941192000000", 2),
        ],
    },

    # 6. SH073
    {
        "id": "SH073",
        "title": "Ước chung lớn nhất của cả dãy số",
        "filename": "UCLNDAYSO.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Đoàn tình nguyện thiếu nhi phường Ngũ Hành Sơn gom được N thùng vở trắng từ nhiều "
            "mạnh thường quân để chuẩn bị chia thành các phần quà đồng đều gửi tặng bạn nhỏ vùng xa. "
            "Số quyển vở trong từng thùng có thể rất lớn, nhưng ban tổ chức muốn đóng gói sao cho "
            "mỗi túi quà chứa đúng g quyển với g là ước chung lớn nhất của cả N thùng mà không dư "
            "một quyển nào. Bên cạnh giá trị g, cô tổng phụ trách còn muốn biết có bao nhiêu thùng "
            "chứa sẵn đúng g quyển để khỏi cần mở ra chia lại."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Hãy tính ước chung lớn nhất g của "
            "tất cả N số trong dãy và đếm số lượng phần tử trong dãy có giá trị bằng đúng g."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N.\n"
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên g và số lượng phần tử bằng g trên cùng một dòng, cách nhau một dấu cách.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^12.",
        ],
        "examples": [
            {
                "input": "5\n12 18 6 24 6",
                "explanation": (
                    "Ước chung lớn nhất của năm số 12, 18, 6, 24 và 6 là g = 6. "
                    "Trong dãy xuất hiện đúng 2 phần tử mang giá trị 6, nên kết quả là 6 2."
                ),
            },
            {
                "input": "4\n15 25 35 20",
                "explanation": (
                    "Bốn số 15, 25, 35 và 20 đều chia hết cho 5 và không có ước chung nào lớn hơn, "
                    "suy ra g = 5. Vì không có phần tử nào bằng 5 trong dãy nên ta in 5 0."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và danh sách N số nguyên dương a.",
            "Khởi tạo g = a[0], sau đó lần lượt cập nhật g = UCLN(g, a[i]) bằng thuật toán Euclid cho mọi phần tử còn lại.",
            "Duyệt lại danh sách a một lần nữa để đếm có bao nhiêu phần tử bằng đúng g.",
            "In ra g và biến đếm trên cùng một dòng.",
        ],
        "solution": (
            "# Tính ƯCLN toàn dãy bằng thuật toán Euclid rồi đếm số phần tử bằng đúng g\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "g = a[0]\n"
            "for i in range(1, n):\n"
            "    u = g\n"
            "    v = a[i]\n"
            "    while v != 0:\n"
            "        u, v = v, u % v\n"
            "    g = u\n"
            "    if g == 1:\n"
            "        break\n"
            "dem = 0\n"
            "for x in a:\n"
            "    if x == g:\n"
            "        dem += 1\n"
            "print(g, dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n12 18 6 24 6", 1),
            ("4\n15 25 35 20", 1),
            ("6\n7 7 7 7 7 7", 1),
            ("5\n14 21 35 10 1", 1),
            (
                "300\n" + " ".join(str(1000000000 * (1 if i % 15 == 0 else (i % 7 + 2))) for i in range(300)),
                2,
            ),
            (
                "400\n" + " ".join(str(987654321 * (i % 5 + 2)) for i in range(400)),
                2,
            ),
            (
                "500\n" + " ".join(str(1234567891 * (1 if i % 50 == 0 else (i % 9 + 1))) for i in range(500)),
                2,
            ),
            (
                "600\n" + " ".join(str(1000000000000 if i % 2 == 0 else 500000000000) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1 if i == 400 else 2 * (i + 100000000)) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(333333333 * (1 if i % 10 == 0 else (i % 11 + 2))) for i in range(1000)),
                2,
            ),
        ],
    },

    # 7. SH074
    {
        "id": "SH074",
        "title": "Tổng các số chính phương trên đoạn",
        "filename": "TONGCPDOAN.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hội thi Toán học trẻ tại xã Hòa Vang đưa ra bài toán về những khu vườn hình vuông "
            "có diện tích là số chính phương như 1, 4, 9 hay 16 mét vuông. Ban tổ chức cho trước "
            "đoạn diện tích từ L đến R và yêu cầu tính tổng tất cả các số chính phương nằm trong "
            "đoạn đó. Do R có thể chạm mốc một nghìn tỷ khiến tổng rất lớn, đề bài chỉ yêu cầu "
            "lấy phần dư khi chia cho 10^9 + 7. Làm thế nào tính thật nhanh mà không cần cộng "
            "từng số một?"
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R (L <= R). Tính tổng tất cả các số chính phương nằm trong "
            "đoạn [L, R], sau đó in ra phần dư của tổng đó khi chia cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra phần dư của tổng các số chính phương thuộc [L, R] khi chia cho 10^9 + 7.",
        "constraints": "1 <= L <= R <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^5.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12.",
        ],
        "examples": [
            {
                "input": "5 30",
                "explanation": (
                    "Trong đoạn từ 5 đến 30 có ba số chính phương là 9 = 3^2, 16 = 4^2 và 25 = 5^2. "
                    "Cộng ba số này lại ta được 9 + 16 + 25 = 50, chia lấy dư cho 10^9 + 7 vẫn bằng 50."
                ),
            },
            {
                "input": "1 16",
                "explanation": (
                    "Các số chính phương thuộc đoạn [1, 16] gồm 1, 4, 9 và 16. "
                    "Tổng của chúng bằng 1 + 4 + 9 + 16 = 30."
                ),
            },
        ],
        "steps": [
            "Tìm số nguyên dương a nhỏ nhất sao cho a * a >= L bằng tìm kiếm nhị phân trên đoạn [1, 10^6 + 1].",
            "Tìm số nguyên dương b lớn nhất sao cho b * b <= R cũng bằng tìm kiếm nhị phân.",
            "Nếu a > b thì không có số chính phương nào trong đoạn, kết quả bằng 0.",
            "Ngược lại áp dụng công thức tổng bình phương S(k) = k * (k + 1) * (2 * k + 1) // 6 để tính (S(b) - S(a - 1)) % (10^9 + 7).",
        ],
        "solution": (
            "# Tìm a = ceil(sqrt(L)), b = floor(sqrt(R)) bằng nhị phân và dùng công thức tổng bình phương\n"
            "l, r = map(int, input().split())\n"
            "mod = 1000000007\n"
            "lo = 1\n"
            "hi = 1000001\n"
            "while lo < hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    if mid * mid >= l:\n"
            "        hi = mid\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "a = lo\n"
            "lo = 0\n"
            "hi = 1000001\n"
            "while lo < hi:\n"
            "    mid = (lo + hi + 1) // 2\n"
            "    if mid * mid <= r:\n"
            "        lo = mid\n"
            "    else:\n"
            "        hi = mid - 1\n"
            "b = lo\n"
            "if a > b:\n"
            "    print(0)\n"
            "else:\n"
            "    sb = b * (b + 1) * (2 * b + 1) // 6\n"
            "    sa = (a - 1) * a * (2 * a - 1) // 6\n"
            "    print((sb - sa) % mod)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 30", 1),
            ("1 16", 1),
            ("5 8", 1),
            ("100 100000", 1),
            ("1 1000000000", 2),
            ("999999 1000001", 2),
            ("123456789 9876543210", 2),
            ("500000000000 1000000000000", 2),
            ("999999000000 999999999999", 2),
            ("1 1000000000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM CHU-SO (7 bài: CS068 - CS074)
    # ------------------------------------------------------------------

    # 8. CS068
    {
        "id": "CS068",
        "title": "Đếm chữ số chia hết cho ba",
        "filename": "DEMCSCHIA3.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Vào giờ ra chơi ở Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, nhóm bạn lớp 4B "
            "tụ tập quanh bảng tin thi đố nhanh trên các mã số thẻ thư viện. Luật chơi quy định "
            "mỗi thẻ mang một số nguyên dương N, ai đếm đúng số lượng chữ số chia hết cho 3 trong N "
            "(gồm các chữ số 0, 3, 6 và 9) sẽ được thưởng một ngôi sao giấy. Bạn Khánh Linh vừa "
            "cầm lên tấm thẻ mới phát từ cô thủ thư và muốn kiểm tra lại kết quả mình nhẩm được "
            "bằng chương trình máy tính."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm xem trong biểu diễn thập phân của N có bao nhiêu chữ số "
            "chia hết cho 3 (tức là các chữ số 0, 3, 6 hoặc 9)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng chữ số chia hết cho 3 của N.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "30692",
                "explanation": (
                    "Xét lần lượt từng chữ số của 30692 gồm 3, 0, 6, 9 và 2. "
                    "Có bốn chữ số chia hết cho 3 là 3, 0, 6 và 9 nên đáp án bằng 4."
                ),
            },
            {
                "input": "1476",
                "explanation": (
                    "Trong các chữ số 1, 4, 7 và 6 của 1476 chỉ có duy nhất chữ số 6 chia hết cho 3. "
                    "Do đó số lượng cần in là 1."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N dưới dạng chuỗi ký tự để dễ duyệt từng chữ số từ trái sang phải.",
            "Khởi tạo biến đếm dem = 0 và duyệt qua từng ký tự ch trong chuỗi.",
            "Nếu ký tự ch nằm trong tập '0369' thì tăng dem thêm 1.",
            "Kết thúc vòng lặp, in giá trị dem ra màn hình.",
        ],
        "solution": (
            "# Duyệt từng ký tự chữ số của N và đếm chữ số thuộc tập {0, 3, 6, 9}\n"
            "s = input().strip()\n"
            "dem = 0\n"
            "for ch in s:\n"
            "    if ch in '0369':\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("306", 1),
            ("147", 1),
            ("999", 1),
            ("30692", 2),
            ("124578", 2),
            ("609030", 2),
            ("100000", 2),
            ("963036", 2),
            ("1000000", 2),
        ],
    },

    # 9. CS069
    {
        "id": "CS069",
        "title": "Nhận diện số đầu nặng",
        "filename": "SODAUNANG.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong phòng thực hành Tin học Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, "
            "cô giáo vừa đặt tên vui cho một nhóm số tự nhiên là số đầu nặng. Một số từ hai chữ số "
            "trở lên được gọi là đầu nặng nếu chữ số đứng đầu tiên bên trái lớn hơn chặt tổng của "
            "tất cả các chữ số đứng sau nó, giống như đầu tàu kéo nhẹ tênh cả đoàn toa phía sau. "
            "Bạn Bảo Châu đang ghi chép hàng loạt biển số xe đồ chơi có giá trị N để phân loại "
            "những chiếc xe mang số đầu nặng vào một góc trưng bày riêng."
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất hai chữ số. Kiểm tra xem chữ số đầu tiên bên trái của N "
            "có lớn hơn chặt tổng tất cả các chữ số còn lại hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số đầu nặng, ngược lại in ra NO.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "8231",
                "explanation": (
                    "Chữ số đầu tiên bên trái là 8, còn tổng các chữ số phía sau bằng 2 + 3 + 1 = 6. "
                    "Vì 8 > 6 nên 8231 là số đầu nặng và chương trình in YES."
                ),
            },
            {
                "input": "642",
                "explanation": (
                    "Chữ số đứng đầu là 6 và tổng hai chữ số còn lại là 4 + 2 = 6. "
                    "Do 6 không lớn hơn chặt 6 nên 642 không đạt yêu cầu, màn hình in NO."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng chuỗi ký tự s để lấy ngay chữ số đầu tiên dau = int(s[0]).",
            "Khởi tạo tong_sau = 0 rồi duyệt các chỉ số từ 1 đến hết chuỗi, cộng dần giá trị từng chữ số vào tong_sau.",
            "So sánh dau với tong_sau: nếu dau > tong_sau thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# So sánh chữ số đầu tiên bên trái với tổng các chữ số còn lại\n"
            "s = input().strip()\n"
            "dau = int(s[0])\n"
            "tong_sau = 0\n"
            "for i in range(1, len(s)):\n"
            "    tong_sau += int(s[i])\n"
            "if dau > tong_sau:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("642", 1),
            ("908", 1),
            ("1000", 1),
            ("8231", 2),
            ("911111", 2),
            ("922221", 2),
            ("700006", 2),
            ("511120", 2),
            ("1000000", 2),
        ],
    },

    # 10. CS070
    {
        "id": "CS070",
        "title": "Đổi số sang mã bát phân",
        "filename": "HEBATPHAN.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trạm quan sát thời tiết nhỏ đặt trên sân thượng Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê "
            "lưu mã trạm đo mỗi ngày bằng hệ đếm cơ số 8 để gọn nhẹ hơn dạng nhị phân. "
            "Khi nhận một chỉ số nguyên dương N theo hệ thập phân quen thuộc, máy tính cần chuyển N "
            "sang biểu diễn hệ bát phân chỉ dùng các chữ số từ 0 đến 7 rồi gắn thêm tiền tố OCT- "
            "ở phía trước để phân biệt với các loại mã khác. Bạn Đức Anh đang thử viết đoạn mã nhỏ "
            "tạo đúng nhãn bát phân cho từng chỉ số N."
        ),
        "requirement": (
            "Cho số nguyên dương N ở hệ thập phân. Chuyển N sang hệ bát phân (cơ số 8) và gắn tiền tố "
            "\"OCT-\" ngay phía trước kết quả."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra chuỗi định dạng OCT-<giá trị bát phân của N>.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Chia 10 cho 8 được thương 1 dư 2, tiếp tục chia 1 cho 8 được thương 0 dư 1. "
                    "Đọc ngược các số dư từ dưới lên thu được 12, ghép tiền tố thành OCT-12."
                ),
            },
            {
                "input": "64",
                "explanation": (
                    "Số 64 bằng đúng 1 x 8^2 + 0 x 8^1 + 0 x 8^0 nên biểu diễn trong hệ bát phân là 100. "
                    "Gắn thêm tiền tố ở đầu ta có chuỗi OCT-100."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và tạo danh sách rỗng ds_du để lưu các số dư khi chia cho 8.",
            "Lặp khi N > 0: lấy phần dư N % 8 chuyển sang chuỗi đưa vào ds_du rồi cập nhật N //= 8.",
            "Đảo ngược danh sách ds_du và nối lại thành chuỗi bát phân hoàn chỉnh.",
            "Ghép tiền tố 'OCT-' vào phía trước chuỗi vừa tạo rồi in ra màn hình.",
        ],
        "solution": (
            "# Chia liên tiếp cho 8 lấy dư rồi đảo ngược để tạo chuỗi bát phân\n"
            "n = int(input())\n"
            "ds_du = []\n"
            "while n > 0:\n"
            "    ds_du.append(str(n % 8))\n"
            "    n //= 8\n"
            "ds_du.reverse()\n"
            "print('OCT-' + ''.join(ds_du))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("10", 1),
            ("64", 1),
            ("511", 1),
            ("1024", 2),
            ("4095", 2),
            ("32768", 2),
            ("123456", 2),
            ("524287", 2),
            ("1000000", 2),
        ],
    },

    # 11. CS071
    {
        "id": "CS071",
        "title": "Đếm bước trừ chữ số lớn nhất",
        "filename": "TRUCSLONNHAT.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại buổi giao lưu Tin học trẻ ở xã Bà Nà, các bạn học sinh thích thú với trò chơi "
            "giảm điểm số trên màn hình điện tử. Ban đầu màn hình hiển thị một số nguyên dương N. "
            "Mỗi lượt bấm nút, máy tự động tìm chữ số lớn nhất đang xuất hiện trong số hiện tại "
            "rồi trừ số hiện tại đi đúng chữ số ấy, lặp lại liên tục cho đến khi màn hình hiện số 0. "
            "Bạn Phương Vy muốn biết trước cần bấm nút chính xác bao nhiêu lượt để đưa con số N "
            "về 0 hoàn toàn."
        ),
        "requirement": (
            "Cho số nguyên dương N. Ở mỗi bước, trừ N đi chữ số lớn nhất trong biểu diễn thập phân "
            "hiện tại của N. Lặp lại cho đến khi N bằng 0 và đếm tổng số bước thực hiện."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng số bước cần thực hiện để N giảm về 0.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "27",
                "explanation": (
                    "Bắt đầu từ 27, chữ số lớn nhất là 7 nên sau bước 1 còn 20; bước 2 trừ 2 còn 18; "
                    "bước 3 trừ 8 còn 10; bước 4 trừ 1 còn 9 và bước 5 trừ 9 về 0. "
                    "Tổng cộng cần đúng 5 bước."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Lần lượt thực hiện 15 - 5 = 10, 10 - 1 = 9 và 9 - 9 = 0. "
                    "Sau 3 bước giá trị đã chạm mốc 0."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo bộ đếm số bước buoc = 0.",
            "Trong khi N còn lớn hơn 0, tìm chữ số lớn nhất của N bằng cách lấy ký tự lớn nhất trong chuỗi str(N).",
            "Trừ N đi giá trị nguyên của chữ số lớn nhất đó và tăng buoc thêm 1.",
            "Khi N giảm về 0, kết thúc vòng lặp và in ra giá trị buoc.",
        ],
        "solution": (
            "# Lặp trừ N đi chữ số lớn nhất hiện tại cho đến khi N bằng 0\n"
            "n = int(input())\n"
            "buoc = 0\n"
            "while n > 0:\n"
            "    cs_lon = int(max(str(n)))\n"
            "    n -= cs_lon\n"
            "    buoc += 1\n"
            "print(buoc)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("15", 1),
            ("27", 1),
            ("1000", 1),
            ("5432", 2),
            ("25000", 2),
            ("100000", 2),
            ("345678", 2),
            ("777777", 2),
            ("1000000", 2),
        ],
    },

    # 12. CS072
    {
        "id": "CS072",
        "title": "Chữ số hàng chục của lũy thừa",
        "filename": "HANGCHUCLUYTHUA.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Phòng câu lạc bộ Toán học Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê vừa treo "
            "tấm bảng thách đấu tuần này dành cho đội tuyển Tin học trẻ. Đề bài cho trước hai số "
            "nguyên dương A và N rồi hỏi chữ số đứng ở hàng chục của lũy thừa khổng lồ A^N, "
            "quy ước là 0 nếu giá trị lũy thừa nhỏ hơn 10. Với số mũ N có thể lên tới một nghìn tỷ, "
            "máy tính không thể nhân thẳng A từng lần một để tìm ra toàn bộ chữ số. "
            "Bí quyết nào giúp xác định đúng chữ số hàng chục trong tích tắc?"
        ),
        "requirement": (
            "Cho hai số nguyên dương A và N. Tìm chữ số hàng chục (chữ số thứ hai tính từ phải sang; "
            "bằng 0 nếu A^N < 10) của lũy thừa A^N."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra một chữ số duy nhất là chữ số hàng chục của A^N.",
        "constraints": "1 <= A <= 10^9; 2 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= 1 000; 2 <= N <= 100.",
            "Subtest 2 (60%): 1 <= A <= 10^9; 2 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "3 4",
                "explanation": (
                    "Ta tính được 3^4 = 81. Hai chữ số cuối cùng là 81 nên chữ số hàng chục "
                    "đứng thứ hai từ phải sang bằng 8."
                ),
            },
            {
                "input": "7 3",
                "explanation": (
                    "Giá trị 7^3 = 343 có phần dư khi chia cho 100 là 43. "
                    "Lấy 43 chia nguyên cho 10 thu được chữ số hàng chục là 4."
                ),
            },
        ],
        "steps": [
            "Nhận xét hai chữ số tận cùng của A^N chính là phần dư (A^N) % 100, từ đó chữ số hàng chục là ((A^N) % 100) // 10.",
            "Khởi tạo kq = 1 và co_so = A % 100 để tránh tính với số nguyên quá lớn.",
            "Áp dụng lũy thừa nhị phân: khi N > 0, nếu N lẻ thì nhân kq với co_so rồi lấy dư 100; sau đó bình phương co_so lấy dư 100 và chia nguyên N cho 2.",
            "Kết thúc vòng lặp, in ra kq // 10.",
        ],
        "solution": (
            "# Dùng lũy thừa nhị phân theo mô-đun 100 rồi lấy chữ số hàng chục\n"
            "a, n = map(int, input().split())\n"
            "kq = 1\n"
            "co_so = a % 100\n"
            "while n > 0:\n"
            "    if n % 2 == 1:\n"
            "        kq = (kq * co_so) % 100\n"
            "    co_so = (co_so * co_so) % 100\n"
            "    n //= 2\n"
            "print(kq // 10)"
        ),
        "starterCode": (
            "a, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 4", 1),
            ("7 3", 1),
            ("2 3", 1),
            ("999 99", 1),
            ("10 1000000000000", 2),
            ("17 1000000000000", 2),
            ("123456789 987654321012", 2),
            ("999999997 123456789011", 2),
            ("555555555 999999999999", 2),
            ("1000000000 2", 2),
        ],
    },

    # 13. CS073
    {
        "id": "CS073",
        "title": "Đếm số may mắn gồm chữ số bốn và bảy",
        "filename": "DEMSO47.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong lễ hội đèn lồng trường học ở phường Hải Châu, các bạn lớp 5C đánh số thứ tự "
            "từ 1 đến N cho những chiếc đèn giấy treo dọc hành lang. Cô giáo gọi những chiếc đèn "
            "có số thứ tự chỉ cấu tạo hoàn toàn từ hai chữ số 4 và 7 như 4, 7, 44, 47, 74 hay 77 "
            "là đèn may mắn. Với số lượng đèn giả định N có thể lên tới một nghìn tỷ trong bài tập "
            "nâng cao, việc duyệt từng số một chắc chắn quá chậm. Có bao nhiêu số may mắn không "
            "vượt quá N?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số lượng số nguyên dương không vượt quá N mà trong biểu diễn "
            "thập phân chỉ chứa toàn các chữ số 4 và 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng số may mắn không vượt quá N.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "50",
                "explanation": (
                    "Không vượt quá 50 có các số chỉ gồm chữ số 4 và 7 là 4, 7, 44 và 47. "
                    "Đếm đủ tất cả ta thu được kết quả bằng 4."
                ),
            },
            {
                "input": "77",
                "explanation": (
                    "Các số may mắn từ 1 đến 77 gồm 2 số có một chữ số (4, 7) và 4 số có hai chữ số "
                    "(44, 47, 74, 77). Tổng cộng có 6 số thỏa mãn."
                ),
            },
        ],
        "steps": [
            "Biểu diễn N thành chuỗi s có độ dài k; mọi số may mắn có độ dài từ 1 đến k - 1 đều nhỏ hơn N, đóng góp tổng cộng 2^k - 2 số.",
            "Với các số may mắn cùng độ dài k, duyệt từng vị trí i từ trái sang phải, gọi rem = k - 1 - i là số vị trí còn lại bên phải.",
            "So sánh chữ số s[i] với '4' và '7': nếu s[i] > '7' cộng 2^(rem + 1) rồi dừng; nếu s[i] == '7' cộng 2^rem rồi đi tiếp; nếu '4' < s[i] < '7' cộng 2^rem rồi dừng; nếu s[i] < '4' dừng ngay.",
            "Nếu duyệt trọn cả k chữ số mà không dừng giữa chừng (nghĩa là chính N cũng toàn chữ số 4 và 7), cộng thêm 1 vào kết quả rồi in ra.",
        ],
        "solution": (
            "# Đếm số chỉ gồm chữ số 4 và 7 không vượt quá N trong O(log N)\n"
            "s = input().strip()\n"
            "k = len(s)\n"
            "tong = (1 << k) - 2\n"
            "khop_het = True\n"
            "for i in range(k):\n"
            "    ch = s[i]\n"
            "    rem = k - 1 - i\n"
            "    if ch < '4':\n"
            "        khop_het = False\n"
            "        break\n"
            "    elif ch == '4':\n"
            "        continue\n"
            "    elif ch < '7':\n"
            "        tong += (1 << rem)\n"
            "        khop_het = False\n"
            "        break\n"
            "    elif ch == '7':\n"
            "        tong += (1 << rem)\n"
            "    else:\n"
            "        tong += (1 << (rem + 1))\n"
            "        khop_het = False\n"
            "        break\n"
            "if khop_het:\n"
            "    tong += 1\n"
            "print(tong)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("50", 1),
            ("77", 1),
            ("7474", 1),
            ("4444444", 2),
            ("47474747", 2),
            ("777777777", 2),
            ("50000000000", 2),
            ("747474747474", 2),
            ("1000000000000", 2),
        ],
    },

    # 14. CS074
    {
        "id": "CS074",
        "title": "Thống kê chữ số chẵn lẻ số rất lớn",
        "filename": "THONGKECSLON.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Phòng lưu trữ điện tử tại phường Thanh Khê gắn cho mỗi bộ tài liệu học tập một mã số "
            "nhận diện N dài tới 18 chữ số. Để kiểm tra lỗi gõ nhầm mã, nhóm học sinh Trường Tiểu học "
            "Huỳnh Ngọc Huệ xây dựng bộ quy tắc đối chiếu hai chiều: tách riêng tất cả các chữ số lẻ "
            "để ghi nhận số lượng và tổng của chúng ở dòng thứ nhất, còn số lượng cùng tổng các chữ số "
            "chẵn được ghi ở dòng thứ hai. Bảng thống kê hai dòng tương ứng với mã N sẽ ra sao?"
        ),
        "requirement": (
            "Cho số nguyên dương N rất lớn. Hãy thống kê riêng các chữ số lẻ và các chữ số chẵn của N: "
            "dòng 1 in số lượng và tổng các chữ số lẻ; dòng 2 in số lượng và tổng các chữ số chẵn."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "Dòng 1 in hai số: số lượng chữ số lẻ và tổng các chữ số lẻ (cách nhau một dấu cách).\n"
            "Dòng 2 in hai số: số lượng chữ số chẵn và tổng các chữ số chẵn (cách nhau một dấu cách)."
        ),
        "constraints": "100 <= N <= 10^18.",
        "subtests": [
            "Subtest 1 (40%): 100 <= N <= 10^6.",
            "Subtest 2 (60%): 100 <= N <= 10^18.",
        ],
        "examples": [
            {
                "input": "247519",
                "explanation": (
                    "Số 247519 có bốn chữ số lẻ là 7, 5, 1 và 9 với tổng 7 + 5 + 1 + 9 = 22 nên dòng 1 in 4 22. "
                    "Hai chữ số chẵn là 2 và 4 có tổng 6 nên dòng 2 in 2 6."
                ),
            },
            {
                "input": "80356",
                "explanation": (
                    "Các chữ số lẻ gồm 3 và 5 tạo thành 2 chữ số có tổng bằng 8. "
                    "Ba chữ số chẵn là 8, 0 và 6 cộng lại bằng 14, cho ra hai dòng 2 8 và 3 14."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên lớn N dưới dạng chuỗi s để xử lý gọn gàng cả trường hợp tới 19 chữ số.",
            "Khởi tạo bốn biến dem_le, tong_le, dem_chan, tong_chan đều bằng 0.",
            "Duyệt từng ký tự trong s, đổi thành chữ số d: nếu d % 2 == 1 thì cập nhật nhóm lẻ, ngược lại cập nhật nhóm chẵn.",
            "In dem_le và tong_le trên dòng đầu, rồi in dem_chan và tong_chan trên dòng thứ hai.",
        ],
        "solution": (
            "# Duyệt từng chữ số của số rất lớn N để thống kê riêng nhóm lẻ và nhóm chẵn\n"
            "s = input().strip()\n"
            "dem_le = 0\n"
            "tong_le = 0\n"
            "dem_chan = 0\n"
            "tong_chan = 0\n"
            "for ch in s:\n"
            "    d = ord(ch) - 48\n"
            "    if d % 2 == 1:\n"
            "        dem_le += 1\n"
            "        tong_le += d\n"
            "    else:\n"
            "        dem_chan += 1\n"
            "        tong_chan += d\n"
            "print(dem_le, tong_le)\n"
            "print(dem_chan, tong_chan)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100", 1),
            ("80356", 1),
            ("247519", 1),
            ("999999", 1),
            ("2468024680", 2),
            ("135791357913579", 2),
            ("10203040506070809", 2),
            ("987654321012345678", 2),
            ("888888888888888888", 2),
            ("1000000000000000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM XAU-KY-TU (7 bài: XK068 - XK074)
    # ------------------------------------------------------------------

    # 15. XK068
    {
        "id": "XK068",
        "title": "Nhân đôi nguyên âm trong xâu",
        "filename": "NHANDOINGUYENAM.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong giờ học Tiếng Anh vui tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô giáo thiết kế trò chơi đọc ngân dài âm thanh cho những từ tiếng Anh không dấu "
            "trên thẻ Flashcard. Quy tắc rất dễ nhớ: mỗi khi gặp nguyên âm thuộc năm chữ cái "
            "a, e, i, o, u (kể cả chữ hoa hay chữ thường), bạn phải viết lặp lại đúng chữ cái đó "
            "hai lần liên tiếp, còn mọi phụ âm đều giữ nguyên như cũ. Bạn Minh Khuê đang muốn tạo "
            "nhanh phiên bản ngân dài cho chuỗi S trên thẻ."
        ),
        "requirement": (
            "Cho xâu S chỉ gồm các chữ cái Latinh. Tạo xâu mới bằng cách nhân đôi mọi ký tự nguyên âm "
            "(a, e, i, o, u, A, E, I, O, U) và giữ nguyên các phụ âm."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu chữ cái Latinh S.",
        "outputDesc": "In ra xâu kết quả sau khi nhân đôi các nguyên âm.",
        "constraints": "1 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "DaNang",
                "explanation": (
                    "Trong từ DaNang có hai chữ cái nguyên âm 'a' ở vị trí thứ 2 và thứ 4. "
                    "Nhân đôi cả hai chữ 'a' và giữ nguyên phụ âm ta thu được DaaNaang."
                ),
            },
            {
                "input": "HaiChau",
                "explanation": (
                    "Các nguyên âm xuất hiện trong HaiChau gồm a, i, a và u đều được viết lặp đôi. "
                    "Ghép cùng các phụ âm giữ nguyên cho ra chuỗi HaaiiChaauu."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và chuẩn bị chuỗi nguyên âm mau = 'aeiouAEIOU' cùng danh sách rỗng kq.",
            "Duyệt lần lượt từng ký tự ch trong S: luôn thêm ch vào danh sách kq.",
            "Nếu ch nằm trong mau thì thêm ch thêm một lần nữa vào danh sách kq.",
            "Nối toàn bộ danh sách kq thành một xâu hoàn chỉnh và in ra màn hình.",
        ],
        "solution": (
            "# Duyệt từng ký tự, nếu là nguyên âm thì thêm hai lần vào danh sách kết quả\n"
            "s = input().strip()\n"
            "nguyen_am = 'aeiouAEIOU'\n"
            "kq = []\n"
            "for ch in s:\n"
            "    kq.append(ch)\n"
            "    if ch in nguyen_am:\n"
            "        kq.append(ch)\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("DaNang", 1),
            ("HaiChau", 1),
            ("BCDFG", 1),
            ("AEIOUaeiou", 1),
            ("SonTra" * 80, 2),
            ("CamLeHoaVang" * 60, 2),
            ("bcdfghjklmnpqrstvwxyz" * 40, 2),
            ("TinHocTreDaNang" * 70, 2),
            ("A" * 500 + "b" * 500, 2),
            ("AnHaiLienChieu" * 80, 2),
        ],
    },

    # 16. XK069
    {
        "id": "XK069",
        "title": "Câu cùng chữ cái mở đầu",
        "filename": "CUNGCHUDAUTU.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Buổi sinh hoạt câu lạc bộ Văn thơ nhỏ ở Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê "
            "rộn ràng tiếng cười với thử thách đặt câu nói lái đầu vần không dấu. Một câu được xem là "
            "đạt chuẩn đồng âm đầu nếu mọi từ trong câu đều khởi đầu bằng cùng một chữ cái Latinh, "
            "không phân biệt chữ in hoa hay chữ in thường như câu Mua mang mai moi. Bạn Gia Bảo vừa "
            "viết xong một câu dài S nộp cho ban giám khảo. Liệu câu văn của Bảo có vượt qua quy tắc "
            "đồng âm đầu hay không?"
        ),
        "requirement": (
            "Cho xâu S gồm ít nhất hai từ chữ cái Latinh không dấu cách nhau bởi dấu cách. "
            "Kiểm tra xem tất cả các từ trong câu có bắt đầu bằng cùng một chữ cái (không phân biệt hoa thường) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa câu S gồm ít nhất hai từ cách nhau bởi dấu cách.",
        "outputDesc": "In ra YES nếu mọi từ bắt đầu bằng cùng một chữ cái, ngược lại in ra NO.",
        "constraints": "1 <= |S| <= 10^4; S chỉ gồm chữ cái Latinh và dấu cách.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "Mua mang mai moi",
                "explanation": (
                    "Bốn từ Mua, mang, mai và moi lần lượt mở đầu bằng 'M', 'm', 'm', 'm'. "
                    "Chuyển về chữ thường tất cả đều là 'm' nên màn hình in YES."
                ),
            },
            {
                "input": "Bien xanh cat trang",
                "explanation": (
                    "Từ đầu tiên Bien bắt đầu bằng 'b' trong khi từ thứ hai xanh mở đầu bằng 'x'. "
                    "Vì khác chữ cái mở đầu nên chương trình in NO."
                ),
            },
        ],
        "steps": [
            "Đọc câu S và dùng phương thức split() để tách câu thành danh sách các từ.",
            "Lấy chữ cái đầu tiên ở dạng chữ thường của từ đầu tiên làm chữ mẫu ch_mau = tu[0][0].lower().",
            "Duyệt qua các từ còn lại trong danh sách, nếu có từ nào có chữ đầu thường khác ch_mau thì đánh dấu sai và dừng ngay.",
            "In YES nếu tất cả các từ đều khớp, ngược lại in NO.",
        ],
        "solution": (
            "# Tách các từ và đối chiếu chữ cái đầu (không phân biệt hoa thường) với từ đầu tiên\n"
            "ds_tu = input().split()\n"
            "ch_mau = ds_tu[0][0].lower()\n"
            "dung = True\n"
            "for i in range(1, len(ds_tu)):\n"
            "    if ds_tu[i][0].lower() != ch_mau:\n"
            "        dung = False\n"
            "        break\n"
            "if dung:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("Mua mang mai moi", 1),
            ("Bien xanh cat trang", 1),
            ("Son sang som sua", 1),
            ("Hoa hong haNoi hai", 1),
            (" ".join(["Danang" if i % 2 == 0 else "dep" for i in range(300)]), 2),
            (" ".join(["Thanh" if i < 299 else "Khe" for i in range(300)]), 2),
            (" ".join(["An", "anh", "ao", "am"] * 100), 2),
            (" ".join(["Hoa", "xuan", "hoa", "vang"] * 80), 2),
            (" ".join(["Cam" if i % 3 == 0 else "co" for i in range(450)]), 2),
            (" ".join(["Lien" if i != 250 else "Chieu" for i in range(500)]), 2),
        ],
    },

    # 17. XK070
    {
        "id": "XK070",
        "title": "Đếm tần suất năm nguyên âm",
        "filename": "DEM5NGUYENAM.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Nhóm phát thanh măng non Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê đang phân tích "
            "những đoạn bản tin không dấu trước khi thu âm để luyện phát âm tròn vành rõ chữ. "
            "Cô giáo hướng dẫn các bạn lập bảng thống kê số lần xuất hiện của năm nguyên âm cơ bản "
            "theo đúng thứ tự bảng chữ cái a, e, i, o và u, không phân biệt chữ hoa hay chữ thường. "
            "Nhìn vào năm con số thu được từ bản tin S, cả nhóm sẽ biết ngay nguyên âm nào cần chú ý "
            "luyện đọc nhiều nhất."
        ),
        "requirement": (
            "Cho xâu S. Đếm số lần xuất hiện (không phân biệt chữ hoa, chữ thường) của năm nguyên âm "
            "theo đúng thứ tự a, e, i, o, u."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu ký tự S.",
        "outputDesc": "In ra năm số nguyên trên một dòng, lần lượt là số lần xuất hiện của a, e, i, o, u.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "Thanh pho Da Nang",
                "explanation": (
                    "Chuyển cả câu về chữ thường thành 'thanh pho da nang', chữ 'a' xuất hiện 3 lần, "
                    "chữ 'o' xuất hiện 1 lần, còn e, i, u không xuất hiện. "
                    "Năm số theo đúng thứ tự là 3 0 0 1 0."
                ),
            },
            {
                "input": "Giao duc Tieu hoc",
                "explanation": (
                    "Đếm không phân biệt hoa thường trên chuỗi 'Giao duc Tieu hoc', ta có 1 chữ a, "
                    "1 chữ e, 2 chữ i, 2 chữ o và 2 chữ u. Kết quả tương ứng là 1 1 2 2 2."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và đổi toàn bộ sang chữ thường bằng phương thức lower().",
            "Khởi tạo mảng dem gồm 5 số 0 tương ứng với năm nguyên âm a, e, i, o, u.",
            "Duyệt qua từng ký tự trong xâu đã đổi thường và cộng 1 vào vị trí tương ứng nếu gặp một trong năm nguyên âm.",
            "In năm giá trị trong mảng dem trên cùng một dòng cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Đổi xâu về chữ thường rồi đếm lần lượt 5 nguyên âm a, e, i, o, u\n"
            "s = input().lower()\n"
            "ca = 0\n"
            "ce = 0\n"
            "ci = 0\n"
            "co = 0\n"
            "cu = 0\n"
            "for ch in s:\n"
            "    if ch == 'a':\n"
            "        ca += 1\n"
            "    elif ch == 'e':\n"
            "        ce += 1\n"
            "    elif ch == 'i':\n"
            "        ci += 1\n"
            "    elif ch == 'o':\n"
            "        co += 1\n"
            "    elif ch == 'u':\n"
            "        cu += 1\n"
            "print(ca, ce, ci, co, cu)"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("Thanh pho Da Nang", 1),
            ("Giao duc Tieu hoc", 1),
            ("BCDFG XYZ", 1),
            ("AaaEeIiiOoUuuu", 1),
            ("Phuong Hai Chau Da Nang " * 60, 2),
            ("AEIOUaeiou" * 150, 2),
            ("Xa Hoa Vang xa Hoa Tien " * 80, 2),
            ("bcdfghjklmnpqrstvwxyz " * 90, 2),
            ("Ngu Hanh Son va Son Tra " * 100, 2),
            ("Tin hoc tre thanh pho Da Nang 2026 " * 120, 2),
        ],
    },

    # 18. XK071
    {
        "id": "XK071",
        "title": "Tạo mã tài khoản học sinh",
        "filename": "TAOMAHOCSINH.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Đầu năm học mới, phòng máy Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê cấp cho "
            "mỗi học sinh một mã đăng nhập thư viện số thống nhất và hoàn toàn bằng chữ thường. "
            "Từ họ tên đầy đủ không dấu của từng bạn, thầy phụ trách lấy từ cuối cùng làm phần tên "
            "chính đặt trước dấu gạch dưới, tiếp theo ghép lần lượt chữ cái đầu tiên của họ và toàn bộ "
            "các từ đệm phía trước. Chẳng hạn bạn Nguyen Tran Minh An sẽ có mã là an_ntm. "
            "Với họ tên cho trước, mã tài khoản chuẩn sẽ được tạo ra như thế nào?"
        ),
        "requirement": (
            "Cho họ tên đầy đủ không dấu gồm ít nhất hai từ cách nhau bởi dấu cách. Tạo mã tài khoản "
            "chữ thường theo định dạng <tên cuối>_<các chữ cái đầu của họ và tên đệm theo đúng thứ tự>."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa họ tên đầy đủ không dấu (có thể có nhiều dấu cách thừa).",
        "outputDesc": "In ra chuỗi mã tài khoản viết thường theo đúng quy tắc.",
        "constraints": "1 <= |S| <= 1 000; gồm ít nhất 2 từ chữ cái Latinh.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 1 000.",
        ],
        "examples": [
            {
                "input": "Le Bao Tu",
                "explanation": (
                    "Tên cuối đổi sang chữ thường là 'tu', còn hai từ phía trước là 'Le' và 'Bao' "
                    "lấy chữ cái đầu viết thường được 'l' và 'b'. Ghép lại qua dấu gạch dưới thành tu_lb."
                ),
            },
            {
                "input": "Nguyen Tran Minh An",
                "explanation": (
                    "Từ cuối cùng là 'an' đứng trước dấu gạch dưới. Ba từ họ đệm Nguyen, Tran, Minh "
                    "đóng góp các chữ cái đầu 'n', 't', 'm', tạo thành mã an_ntm."
                ),
            },
        ],
        "steps": [
            "Đọc dòng họ tên, đổi toàn bộ sang chữ thường rồi dùng split() tách thành danh sách các từ.",
            "Lấy phần tử cuối cùng ds_tu[-1] làm phần tên chính.",
            "Duyệt các từ từ chỉ số 0 đến len(ds_tu) - 2 để gom chữ cái đầu tiên của mỗi từ vào chuỗi viết tắt.",
            "Ghép tên chính, dấu gạch dưới '_' và chuỗi viết tắt rồi in ra màn hình.",
        ],
        "solution": (
            "# Tách họ tên thành các từ chữ thường rồi ghép <tên cuối>_<chữ đầu họ đệm>\n"
            "ds_tu = input().lower().split()\n"
            "ten = ds_tu[-1]\n"
            "ho_dem = []\n"
            "for i in range(len(ds_tu) - 1):\n"
            "    ho_dem.append(ds_tu[i][0])\n"
            "print(ten + '_' + ''.join(ho_dem))"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("Le Bao Tu", 1),
            ("Nguyen Tran Minh An", 1),
            ("   Tran   Van   Binh  ", 1),
            ("Vo Thi Sau", 1),
            ("Nguyen Pham Hoang Minh Khang", 2),
            ("LE THI HONG NHUNG", 2),
            ("Ton Nu Ngoc Bich Tram Anh", 2),
            ("   Huynh    Nhat    Gia    Huy   ", 2),
            (" ".join(["Nguyen", "Tran", "Le", "Pham", "Hoang"] * 10 + ["Quynh"]), 2),
            (" ".join(["Vo", "Bui", "Dang", "Do"] * 15 + ["PhuongVy"]), 2),
        ],
    },

    # 19. XK072
    {
        "id": "XK072",
        "title": "Độ dài hậu tố chung dài nhất",
        "filename": "HAUTOCHUNG.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Câu lạc bộ Ghép vần tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê tổ chức cuộc thi "
            "tìm những cặp từ có phần đuôi giống nhau càng dài càng tốt. Khi so sánh hai từ không dấu "
            "A và B, ban giám khảo đối chiếu từng chữ cái từ cuối mỗi từ lùi dần về phía đầu cho tới "
            "lúc gặp hai ký tự khác nhau hoặc hết một trong hai từ. Chẳng hạn cặp từ sontra và muitra "
            "trùng khít ba chữ cái cuối cùng là tra. Độ dài phần hậu tố chung dài nhất của "
            "hai xâu A và B bằng bao nhiêu?"
        ),
        "requirement": (
            "Cho hai xâu ký tự A và B. Tính độ dài hậu tố chung dài nhất của A và B "
            "(số ký tự giống hệt nhau liên tiếp tính từ cuối hai xâu ngược về đầu)."
        ),
        "inputDesc": (
            "Dòng 1 chứa xâu A.\n"
            "Dòng 2 chứa xâu B."
        ),
        "outputDesc": "In ra một số nguyên là độ dài hậu tố chung dài nhất của A và B.",
        "constraints": "1 <= |A|, |B| <= 10^5; A và B không chứa dấu cách.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |A|, |B| <= 200.",
            "Subtest 2 (60%): 1 <= |A|, |B| <= 10^5.",
        ],
        "examples": [
            {
                "input": "sontra\nmuitra",
                "explanation": (
                    "Đọc ngược từ cuối hai xâu ta thấy lần lượt trùng các ký tự a, r, t rồi dừng "
                    "khi gặp n khác i. Do đó hậu tố chung dài nhất là 'tra' có độ dài 3."
                ),
            },
            {
                "input": "lienchieu\nbuoichieu",
                "explanation": (
                    "Năm ký tự cuối của cả hai xâu đều là 'chieu', còn ký tự đứng trước đó là 'n' "
                    "khác với 'i'. Vì vậy kết quả là 5."
                ),
            },
        ],
        "steps": [
            "Đọc hai xâu A và B, đặt hai chỉ số i = len(A) - 1 và j = len(B) - 1 ở cuối mỗi xâu.",
            "Khởi tạo độ dài hậu tố chung dem = 0.",
            "Lặp chừng nào i >= 0, j >= 0 và A[i] == B[j]: tăng dem thêm 1 rồi giảm cả i và j đi 1.",
            "Khi vòng lặp dừng, in ra giá trị dem.",
        ],
        "solution": (
            "# Duyệt song song từ cuối hai xâu ngược về đầu để đếm hậu tố chung\n"
            "a = input().strip()\n"
            "b = input().strip()\n"
            "i = len(a) - 1\n"
            "j = len(b) - 1\n"
            "dem = 0\n"
            "while i >= 0 and j >= 0 and a[i] == b[j]:\n"
            "    dem += 1\n"
            "    i -= 1\n"
            "    j -= 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("sontra\nmuitra", 1),
            ("lienchieu\nbuoichieu", 1),
            ("danang\nhanoi", 1),
            ("sontra\nsontra", 1),
            ("abc" * 200 + "danang" * 50 + "\n" + "xyz" * 150 + "danang" * 50, 2),
            ("a" * 1000 + "\n" + "b" + "a" * 999, 2),
            ("hoatien" * 200 + "\n" + "hoatien" * 200, 2),
            ("camle" * 300 + "x\n" + "camle" * 300 + "y", 2),
            ("pq" * 500 + "anhai" * 100 + "\n" + "rs" * 400 + "anhai" * 100, 2),
            ("z" * 1200 + "\n" + "z" * 800, 2),
        ],
    },

    # 20. XK073
    {
        "id": "XK073",
        "title": "Đếm xâu con có nguyên âm",
        "filename": "XAUCONNGUYENAM.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong chuyên đề luyện thi Tin học trẻ tại phường An Hải, thầy giáo giao cho bạn Bảo Trâm "
            "một chuỗi chữ cái thường S có độ dài lên tới hàng trăm nghìn ký tự. Từ chuỗi S, "
            "mỗi đoạn cắt liên tiếp không rỗng tạo thành một xâu con; một xâu con được gọi là dễ đọc "
            "nếu bên trong nó xuất hiện ít nhất một nguyên âm thuộc năm chữ cái a, e, i, o, u. "
            "Nếu liệt kê từng cặp đầu cuối thì chương trình sẽ chạy rất lâu. Có cách nào đếm trọn vẹn "
            "mọi xâu con dễ đọc chỉ sau một lượt quét chuỗi S?"
        ),
        "requirement": (
            "Cho xâu S chỉ gồm các chữ cái Latinh thường. Đếm tổng số xâu con liên tiếp (khác rỗng) "
            "của S chứa ít nhất một ký tự nguyên âm trong tập {a, e, i, o, u}."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu chữ cái thường S.",
        "outputDesc": "In ra một số nguyên là tổng số xâu con liên tiếp chứa ít nhất một nguyên âm.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "ban",
                "explanation": (
                    "Xâu 'ban' dài 3 có tổng cộng 3 x 4 // 2 = 6 xâu con liên tiếp. "
                    "Loại bỏ 2 xâu con chỉ gồm phụ âm là 'b' và 'n', còn lại 4 xâu con chứa nguyên âm "
                    "gồm 'a', 'ba', 'an' và 'ban'."
                ),
            },
            {
                "input": "treo",
                "explanation": (
                    "Xâu 'treo' dài 4 có 10 xâu con tất cả. Đoạn phụ âm liên tiếp duy nhất là 'tr' "
                    "dài 2 tạo ra 2 x 3 // 2 = 3 xâu con toàn phụ âm ('t', 'r', 'tr'), nên còn 10 - 3 = 7 xâu con hợp lệ."
                ),
            },
        ],
        "steps": [
            "Tính tổng số xâu con liên tiếp của S có độ dài n theo công thức tong = n * (n + 1) // 2.",
            "Duyệt xâu S từ trái sang phải để đo độ dài từng đoạn phụ âm liên tiếp không chứa nguyên âm.",
            "Mỗi khi gặp nguyên âm hoặc kết thúc xâu, nếu đoạn phụ âm trước đó dài L thì trừ tong đi L * (L + 1) // 2 rồi đặt lại L = 0.",
            "Sau vòng lặp, giá trị tong còn lại chính là số xâu con chứa ít nhất một nguyên âm.",
        ],
        "solution": (
            "# Lấy tổng số xâu con trừ đi các xâu con chỉ gồm toàn phụ âm trong O(N)\n"
            "s = input().strip()\n"
            "n = len(s)\n"
            "tong = n * (n + 1) // 2\n"
            "nguyen_am = 'aeiou'\n"
            "phu_am = 0\n"
            "for ch in s:\n"
            "    if ch in nguyen_am:\n"
            "        tong -= phu_am * (phu_am + 1) // 2\n"
            "        phu_am = 0\n"
            "    else:\n"
            "        phu_am += 1\n"
            "tong -= phu_am * (phu_am + 1) // 2\n"
            "print(tong)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("ban", 1),
            ("treo", 1),
            ("bcdfg", 1),
            ("aeiou", 1),
            ("dananghoavang" * 50, 2),
            ("b" * 400 + "a" + "c" * 400, 2),
            ("strng" * 200, 2),
            ("aei" * 300, 2),
            ("bcdfae" * 250, 2),
            ("x" * 1000 + "u" + "y" * 500 + "o", 2),
        ],
    },

    # 21. XK074
    {
        "id": "XK074",
        "title": "Gom nhóm các từ đảo chữ",
        "filename": "NHOMANAGRAM.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Tiết trò chơi ghép chữ tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê dùng một bộ thẻ gồm N "
            "từ chữ cái thường. Hai từ được gọi là đảo chữ của nhau nếu chỉ cần sắp xếp lại thứ tự "
            "các chữ cái của từ này là thu được đúng từ kia, chẳng hạn cặp từ cam và mac hay bộ ba "
            "tra, rat và art. Cô giáo muốn gom toàn bộ N thẻ từ vào từng giỏ sao cho các từ đảo chữ "
            "nằm chung một giỏ. Cuối cùng lớp sẽ cần bao nhiêu giỏ riêng biệt và giỏ đông nhất đựng "
            "bao nhiêu thẻ?"
        ),
        "requirement": (
            "Cho danh sách gồm N từ chỉ gồm các chữ cái Latinh thường. Gom các từ là đảo chữ (anagram) "
            "của nhau vào cùng một nhóm. In tổng số nhóm phân biệt và số lượng từ trong nhóm đông nhất."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N.\n"
            "N dòng tiếp theo, mỗi dòng chứa một từ gồm các chữ cái Latinh thường."
        ),
        "outputDesc": (
            "Dòng 1 in tổng số nhóm đảo chữ phân biệt.\n"
            "Dòng 2 in số lượng từ của nhóm có nhiều từ nhất."
        ),
        "constraints": "2 <= N <= 10^4; tổng độ dài các từ không vượt quá 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50.",
            "Subtest 2 (60%): 2 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "5\ncam\nmac\ntra\nrat\nart",
                "explanation": (
                    "Sắp xếp chữ cái từng từ ta thu được hai nhóm là {cam, mac} cùng mã 'acm' gồm 2 từ "
                    "và {tra, rat, art} cùng mã 'art' gồm 3 từ. Vì vậy có 2 nhóm và nhóm đông nhất có 3 từ."
                ),
            },
            {
                "input": "4\nhoa\nao\noa\nho",
                "explanation": (
                    "Bốn từ chia thành ba nhóm phân biệt gồm {hoa} (1 từ), {ao, oa} (2 từ) và {ho} (1 từ). "
                    "Do đó dòng đầu in 3 và dòng thứ hai in 2."
                ),
            },
        ],
        "steps": [
            "Nhận xét hai từ là đảo chữ của nhau khi và chỉ khi sắp xếp các chữ cái tăng dần cho ra cùng một chuỗi khóa.",
            "Khởi tạo từ điển nhom = {} để đếm số lượng từ ứng với mỗi chuỗi khóa.",
            "Đọc lần lượt N từ, với mỗi từ tạo khóa khoa = ''.join(sorted(tu)) và tăng nhom[khoa] thêm 1.",
            "In số nhóm len(nhom) ở dòng đầu và giá trị lớn nhất max(nhom.values()) ở dòng thứ hai.",
        ],
        "solution": (
            "# Sắp xếp ký tự từng từ làm khóa từ điển để gom các từ đảo chữ\n"
            "n = int(input())\n"
            "nhom = {}\n"
            "for _ in range(n):\n"
            "    tu = input().strip()\n"
            "    khoa = ''.join(sorted(tu))\n"
            "    if khoa in nhom:\n"
            "        nhom[khoa] += 1\n"
            "    else:\n"
            "        nhom[khoa] = 1\n"
            "dong_nhat = 0\n"
            "for sl in nhom.values():\n"
            "    if sl > dong_nhat:\n"
            "        dong_nhat = sl\n"
            "print(len(nhom))\n"
            "print(dong_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\ncam\nmac\ntra\nrat\nart", 1),
            ("4\nhoa\nao\noa\nho", 1),
            ("3\ndang\ngdan\nngad", 1),
            ("4\nban\ncon\ndat\nem", 1),
            (
                "200\n" + "\n".join(["abc", "bca", "cab", "xyz", "zyx"] * 40),
                2,
            ),
            (
                "250\n" + "\n".join(["danang", "nganda", "nangda", "hoavang", "vanghoa"] * 50),
                2,
            ),
            (
                "300\n" + "\n".join(["a" * (i % 15 + 1) + "b" * (15 - i % 15) for i in range(300)]),
                2,
            ),
            (
                "360\n" + "\n".join(["sontra", "trason", "camle", "lecam", "anhai", "haian"] * 60),
                2,
            ),
            (
                "400\n" + "\n".join(["k" + chr(97 + i % 26) + chr(97 + (i * 3) % 26) for i in range(400)]),
                2,
            ),
            (
                "500\n" + "\n".join(["listen", "silent", "enlist", "tinsel", "inlets"] * 100),
                2,
            ),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM DANH-SACH (8 bài: DL067 - DL074)
    # ------------------------------------------------------------------

    # 22. DL067
    {
        "id": "DL067",
        "title": "Đếm số chính phương trong dãy",
        "filename": "DEMCPTRONGDAY.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sân chơi toán học cuối tuần ở Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê "
            "bày một dãy gồm N tấm bìa mang các số nguyên dương a_1, a_2, ..., a_N. "
            "Mỗi tấm bìa ghi số chính phương như 1, 4, 9 hay 16 đại diện cho một mảnh ghép có thể "
            "xếp thành hình vuông hoàn chỉnh bằng các viên sỏi. Bạn Quốc Bảo được giao nhiệm vụ "
            "đi dọc hết dãy thẻ để thống kê xem có tất cả bao nhiêu tấm bìa mang số chính phương "
            "trong danh sách đó."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Đếm số lượng phần tử trong dãy là "
            "số chính phương (bằng bình phương của một số nguyên dương)."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N.\n"
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số lượng phần tử chính phương trong dãy.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "6\n4 7 9 12 16 20",
                "explanation": (
                    "Trong sáu phần tử đã cho, các số chính phương gồm 4 = 2^2, 9 = 3^2 và 16 = 4^2. "
                    "Ba số còn lại không phải bình phương đúng, nên tổng số lượng là 3."
                ),
            },
            {
                "input": "5\n1 2 3 25 30",
                "explanation": (
                    "Dãy chứa hai số chính phương là 1 = 1^2 và 25 = 5^2. "
                    "Vì vậy chương trình in kết quả bằng 2."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và danh sách N số nguyên dương a.",
            "Khởi tạo biến đếm dem = 0.",
            "Với mỗi phần tử x trong a, tính căn nguyên r = int(x ** 0.5) và kiểm tra r * r == x; nếu đúng thì tăng dem thêm 1.",
            "In tổng số phần tử chính phương đếm được ra màn hình.",
        ],
        "solution": (
            "# Duyệt từng phần tử của dãy và kiểm tra căn bậc hai nguyên\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = 0\n"
            "for x in a:\n"
            "    r = int(x ** 0.5)\n"
            "    if r * r == x:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n4 7 9 12 16 20", 1),
            ("5\n1 2 3 25 30", 1),
            ("4\n2 3 5 6", 1),
            ("5\n1 100 10000 998001 1000000", 1),
            ("300\n" + " ".join(str((i + 1) * (i + 1) if i % 3 == 0 else i + 2) for i in range(300)), 2),
            ("400\n" + " ".join(str(i * i + 1) for i in range(1, 401)), 2),
            ("500\n" + " ".join(str((i + 1) * (i + 1)) for i in range(500)), 2),
            ("600\n" + " ".join(str(1000000 - i) for i in range(600)), 2),
            ("800\n" + " ".join(str((i % 50 + 1) ** 2 if i % 4 == 0 else (i * 7 + 3)) for i in range(800)), 2),
            ("1000\n" + " ".join(str((i + 1) ** 2 if i < 999 else 999999) for i in range(1000)), 2),
        ],
    },

    # 23. DL068
    {
        "id": "DL068",
        "title": "Vị trí đầu của nhỏ nhất và cuối của lớn nhất",
        "filename": "VITRIMINMAX.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong hội khỏe phù đổng Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, "
            "thầy thể dục ghi lại điểm ném bóng của N vận động viên xếp theo thứ tự thi đấu "
            "từ 1 đến N. Do nhiều bạn có thể đạt cùng mức điểm thấp nhất hoặc cùng mức điểm cao nhất, "
            "ban tổ chức quy ước đánh dấu hai vị trí tiêu biểu: vị trí xuất hiện đầu tiên của số điểm "
            "nhỏ nhất và vị trí xuất hiện cuối cùng của số điểm lớn nhất. Hai chỉ số 1-based này "
            "nằm ở đâu trong bảng điểm?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Tìm hai vị trí (đánh số từ 1): "
            "vị trí xuất hiện đầu tiên của giá trị nhỏ nhất và vị trí xuất hiện cuối cùng của giá trị lớn nhất."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N.\n"
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên trên một dòng: vị trí đầu của giá trị nhỏ nhất và vị trí cuối của giá trị lớn nhất.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "6\n5 2 9 2 9 4",
                "explanation": (
                    "Giá trị nhỏ nhất là 2 xuất hiện ở vị trí 2 và 4 nên vị trí đầu tiên là 2. "
                    "Giá trị lớn nhất là 9 xuất hiện ở vị trí 3 và 5 nên vị trí cuối cùng là 5."
                ),
            },
            {
                "input": "5\n8 3 8 1 6",
                "explanation": (
                    "Số nhỏ nhất là 1 nằm tại vị trí 4, còn số lớn nhất là 8 xuất hiện tại vị trí 1 và 3. "
                    "Chọn vị trí xuất hiện cuối cùng của 8 ta được cặp kết quả 4 3."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và danh sách a; khởi tạo v_min = a[0], p_min = 1, v_max = a[0], p_max = 1.",
            "Duyệt chỉ số i từ 1 đến N - 1: nếu a[i] < v_min (so sánh nhỏ hơn chặt) thì cập nhật v_min và p_min = i + 1.",
            "Trong cùng vòng lặp, nếu a[i] >= v_max (có dấu bằng để lấy vị trí cuối) thì cập nhật v_max và p_max = i + 1.",
            "In p_min và p_max trên cùng một dòng cách nhau một dấu cách.",
        ],
        "solution": (
            "# Duyệt một lần: dùng < cho min đầu tiên và >= cho max cuối cùng\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "v_min = a[0]\n"
            "p_min = 1\n"
            "v_max = a[0]\n"
            "p_max = 1\n"
            "for i in range(1, n):\n"
            "    if a[i] < v_min:\n"
            "        v_min = a[i]\n"
            "        p_min = i + 1\n"
            "    if a[i] >= v_max:\n"
            "        v_max = a[i]\n"
            "        p_max = i + 1\n"
            "print(p_min, p_max)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n5 2 9 2 9 4", 1),
            ("5\n8 3 8 1 6", 1),
            ("4\n7 7 7 7", 1),
            ("2\n10 5", 1),
            ("300\n" + " ".join(str(10 + (i % 15)) for i in range(300)), 2),
            ("400\n" + " ".join(str(500000 - i) for i in range(400)), 2),
            ("500\n" + " ".join(str(1000 + i) for i in range(500)), 2),
            ("600\n" + " ".join(str(1 if i in (120, 450) else (1000000 if i in (50, 580) else 500)) for i in range(600)), 2),
            ("800\n" + " ".join(str(999999 if i % 100 == 0 else (2 if i % 75 == 0 else 100)) for i in range(800)), 2),
            ("1000\n" + " ".join(str(50000) for _ in range(1000)), 2),
        ],
    },

    # 24. DL069
    {
        "id": "DL069",
        "title": "Nén thứ hạng dãy số phân biệt",
        "filename": "THUHANGDAYSO.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Cuộc thi bơi lội thiếu nhi tại hồ bơi phường Sơn Trà ghi nhận thành tích hoàn thành "
            "đường đua (tính bằng phần trăm giây) của N vận động viên nhí với các con số đôi một "
            "khác nhau. Để bảng điện tử dễ theo dõi hơn, ban tổ chức muốn thay mỗi chỉ số thời gian "
            "bằng đúng thứ hạng tăng dần của nó từ 1 cho người nhanh nhất (số nhỏ nhất) đến N cho "
            "số lớn nhất mà vẫn giữ nguyên thứ tự làn bơi ban đầu. Dãy thứ hạng mới sẽ hiển thị "
            "những con số nào?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương đôi một khác nhau a_1, a_2, ..., a_N. Thay mỗi phần tử bằng "
            "thứ hạng tăng dần của nó (từ 1 cho phần tử nhỏ nhất đến N cho phần tử lớn nhất) và in dãy mới."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N.\n"
            "Dòng thứ hai chứa N số nguyên dương đôi một khác nhau a_1, a_2, ..., a_N."
        ),
        "outputDesc": "In ra N số nguyên là thứ hạng tương ứng của từng phần tử theo đúng thứ tự ban đầu.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6; các a_i đôi một khác nhau.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n40 10 30 20",
                "explanation": (
                    "Sắp xếp tăng dần bốn số ta có 10 hạng 1, 20 hạng 2, 30 hạng 3 và 40 hạng 4. "
                    "Thay ngược lại vị trí ban đầu của 40, 10, 30, 20 thu được 4 1 3 2."
                ),
            },
            {
                "input": "5\n15 5 25 10 20",
                "explanation": (
                    "Thứ tự tăng dần là 5, 10, 15, 20, 25 ứng với các hạng 1, 2, 3, 4, 5. "
                    "Ánh xạ từng phần tử ban đầu cho ra dãy thứ hạng 3 1 5 2 4."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và danh sách a, sau đó tạo bản sao đã sắp xếp tăng dần b = sorted(a).",
            "Khởi tạo từ điển hang = {} rồi duyệt chỉ số i từ 0 đến N - 1 để gán hang[b[i]] = i + 1.",
            "Duyệt qua từng phần tử x trong danh sách gốc a và tra cứu ngay thứ hạng hang[x].",
            "Gom các thứ hạng thành chuỗi cách nhau bởi dấu cách và in ra màn hình.",
        ],
        "solution": (
            "# Sắp xếp dãy để gán thứ hạng vào từ điển rồi ánh xạ lại dãy gốc O(N log N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = sorted(a)\n"
            "hang = {}\n"
            "for i in range(n):\n"
            "    hang[b[i]] = i + 1\n"
            "kq = []\n"
            "for x in a:\n"
            "    kq.append(str(hang[x]))\n"
            "print(' '.join(kq))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n40 10 30 20", 1),
            ("5\n15 5 25 10 20", 1),
            ("2\n999 1", 1),
            ("6\n10 20 30 40 50 60", 1),
            ("250\n" + " ".join(str(1000000 - i * 37) for i in range(250)), 2),
            ("300\n" + " ".join(str(((i * 73) % 300) * 100 + 7) for i in range(300)), 2),
            ("400\n" + " ".join(str((i * 197) % 400 + 5000) for i in range(400)), 2),
            ("500\n" + " ".join(str(500 - i if i % 2 == 0 else 1000 + i) for i in range(500)), 2),
            ("600\n" + " ".join(str(((i * 251) % 600) * 999 + 1) for i in range(600)), 2),
            ("800\n" + " ".join(str(((i * 389) % 800) + 1) for i in range(800)), 2),
        ],
    },

    # 25. DL070
    {
        "id": "DL070",
        "title": "Đoạn con liên tiếp dài nhất có tổng chẵn",
        "filename": "DOANCONTONGCHAN.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đội văn nghệ Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê xếp N giỏ hoa giấy "
            "thành một hàng ngang trang trí sân khấu, giỏ thứ i đựng a_i bông hoa. "
            "Để ghép đôi các bông hoa thành từng cặp cân đối, cô tổng phụ trách cần chọn một đoạn "
            "gồm nhiều giỏ hoa liên tiếp nhất sao cho tổng số bông hoa trong đoạn đó là một số chẵn. "
            "Với quy mô tới hàng trăm nghìn giỏ trong bài luyện tập, bạn Thiên Ân cần tìm ra độ dài "
            "lớn nhất của đoạn giỏ hoa thỏa mãn chỉ trong nháy mắt."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N (luôn tồn tại ít nhất một đoạn con có tổng chẵn). "
            "Tìm độ dài lớn nhất của một đoạn con liên tiếp có tổng các phần tử là số chẵn."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N.\n"
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là độ dài đoạn con liên tiếp dài nhất có tổng chẵn.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n2 3 4 5 6",
                "explanation": (
                    "Tổng toàn bộ năm phần tử bằng 2 + 3 + 4 + 5 + 6 = 20 là số chẵn. "
                    "Do đó ta chọn luôn cả dãy dài 5 phần tử."
                ),
            },
            {
                "input": "6\n2 3 4 6 8 10",
                "explanation": (
                    "Tổng cả dãy bằng 33 là số lẻ với phần tử lẻ duy nhất là 3 ở vị trí thứ 2. "
                    "Bỏ phần bên trái đến số 3 còn đoạn [4, 6, 8, 10] dài 4, dài hơn đoạn bên trái [2] dài 1 nên đáp án là 4."
                ),
            },
        ],
        "steps": [
            "Tính tổng toàn dãy tong = sum(a); nếu tong là số chẵn thì in ngay N vì cả dãy đều hợp lệ.",
            "Nếu tong là số lẻ, dãy chắc chắn chứa ít nhất một số lẻ; ta tìm chỉ số dau của số lẻ đầu tiên và chỉ số cuoi của số lẻ cuối cùng.",
            "Để tổng trở thành chẵn cần bỏ đi đúng một đoạn chứa số lẻ ở một trong hai đầu: bỏ từ 0 đến dau còn dài N - 1 - dau, hoặc bỏ từ cuoi đến cuối dãy còn dài cuoi.",
            "In ra giá trị lớn hơn giữa cuoi và N - 1 - dau.",
        ],
        "solution": (
            "# Nếu tổng cả dãy chẵn thì lấy N; nếu lẻ thì bỏ từ đầu đến số lẻ đầu hoặc từ số lẻ cuối về cuối\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = sum(a)\n"
            "if tong % 2 == 0:\n"
            "    print(n)\n"
            "else:\n"
            "    dau = -1\n"
            "    cuoi = -1\n"
            "    for i in range(n):\n"
            "        if a[i] % 2 == 1:\n"
            "            if dau == -1:\n"
            "                dau = i\n"
            "            cuoi = i\n"
            "    bo_trai = n - 1 - dau\n"
            "    bo_phai = cuoi\n"
            "    if bo_trai > bo_phai:\n"
            "        print(bo_trai)\n"
            "    else:\n"
            "        print(bo_phai)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n2 3 4 5 6", 1),
            ("6\n2 3 4 6 8 10", 1),
            ("2\n2 1", 1),
            ("5\n1 3 5 7 9", 1),
            ("300\n" + " ".join(str(2 * (i + 1) if i != 20 else 3) for i in range(300)), 2),
            ("400\n" + " ".join(str(2 * (i + 1) if i != 380 else 7) for i in range(400)), 2),
            ("500\n" + " ".join(str(2 * i + 1) for i in range(500)), 2),
            ("501\n" + " ".join(str(2 * i + 1) for i in range(501)), 2),
            ("800\n" + " ".join(str(100 if i % 100 != 0 else 101) for i in range(800)), 2),
            ("1000\n" + " ".join(str(1000000 - 2 * i if i != 500 else 999999) for i in range(1000)), 2),
        ],
    },

    # 26. DL071
    {
        "id": "DL071",
        "title": "Kiểm tra dãy con không liên tiếp",
        "filename": "DAYCONKHONGLIEN.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trên hành trình dã ngoại tìm hiểu di tích quanh phường An Hải, mỗi đội học sinh "
            "Trường Tiểu học Huỳnh Ngọc Huệ đi qua một chuỗi gồm N trạm mang các mã số A theo đúng "
            "thứ tự thời gian. Ban tổ chức phát sẵn một danh sách gồm M trạm bắt buộc B mà đội "
            "phải ghé qua theo đúng trình tự đã định, dù giữa hai trạm bắt buộc có thể đi qua "
            "thêm nhiều trạm khác. Khi nộp nhật ký hành trình A cho cô giáo kiểm tra, liệu đội "
            "có hoàn thành đủ toàn bộ lộ trình B hay không?"
        ),
        "requirement": (
            "Cho dãy A gồm N số nguyên dương và dãy B gồm M số nguyên dương. Kiểm tra xem B có phải "
            "là một dãy con (không nhất thiết liên tiếp nhưng phải giữ nguyên thứ tự xuất hiện) của A hay không."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương N và M cách nhau bởi dấu cách.\n"
            "Dòng 2 chứa N số nguyên dương của dãy A.\n"
            "Dòng 3 chứa M số nguyên dương của dãy B."
        ),
        "outputDesc": "In ra YES nếu B là dãy con của A, ngược lại in ra NO.",
        "constraints": "1 <= M <= N <= 10^5; 1 <= a_i, b_j <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M <= N <= 200; 1 <= a_i, b_j <= 10^6.",
            "Subtest 2 (60%): 1 <= M <= N <= 10^5; 1 <= a_i, b_j <= 10^6.",
        ],
        "examples": [
            {
                "input": "6 3\n3 1 4 1 5 9\n3 4 9",
                "explanation": (
                    "Các phần tử 3, 4 và 9 lần lượt xuất hiện trong dãy A tại các vị trí 1, 3 và 6 "
                    "theo đúng thứ tự từ trái sang phải. Do đó B là dãy con của A và ta in YES."
                ),
            },
            {
                "input": "5 3\n2 7 4 9 1\n2 9 4",
                "explanation": (
                    "Sau khi khớp số 2 ở vị trí 1 và số 9 ở vị trí 4, phần còn lại của dãy A chỉ còn "
                    "số 1 nên không thể tìm thấy số 4 nữa. Vì vậy kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, M cùng hai danh sách a và b.",
            "Dùng kỹ thuật hai con trỏ với i = 0 (duyệt dãy A) và j = 0 (vị trí cần khớp trong dãy B).",
            "Lặp khi i < N và j < M: nếu a[i] == b[j] thì tăng j thêm 1 để chuyển sang phần tử kế tiếp của B, đồng thời luôn tăng i thêm 1.",
            "Sau vòng lặp, nếu j == M nghĩa là đã khớp trọn vẹn dãy B nên in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Dùng kỹ thuật hai con trỏ kiểm tra B có là dãy con của A trong O(N + M)\n"
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "i = 0\n"
            "j = 0\n"
            "while i < n and j < m:\n"
            "    if a[i] == b[j]:\n"
            "        j += 1\n"
            "    i += 1\n"
            "if j == m:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 3\n3 1 4 1 5 9\n3 4 9", 1),
            ("5 3\n2 7 4 9 1\n2 9 4", 1),
            ("4 4\n5 5 5 5\n5 5 5 5", 1),
            ("5 1\n10 20 30 40 50\n30", 1),
            (
                "400 100\n" + " ".join(str(i + 1) for i in range(400)) + "\n" + " ".join(str(i * 4 + 1) for i in range(100)),
                2,
            ),
            (
                "400 100\n" + " ".join(str(i + 1) for i in range(400)) + "\n" + " ".join(str(i * 4 + 1 if i < 99 else 2) for i in range(100)),
                2,
            ),
            (
                "600 200\n" + " ".join(str((i * 13) % 50 + 1) for i in range(600)) + "\n" + " ".join(str((i * 3 * 13) % 50 + 1) for i in range(200)),
                2,
            ),
            (
                "800 300\n" + " ".join(str(i % 20 + 1) for i in range(800)) + "\n" + " ".join(str(21 if i == 299 else (i % 20 + 1)) for i in range(300)),
                2,
            ),
            (
                "1000 500\n" + " ".join(str(1000000 - i) for i in range(1000)) + "\n" + " ".join(str(1000000 - 2 * i) for i in range(500)),
                2,
            ),
            (
                "1000 500\n" + " ".join(str(1000000 - i) for i in range(1000)) + "\n" + " ".join(str(1000000 - 2 * i if i != 250 else 1000000) for i in range(500)),
                2,
            ),
        ],
    },

    # 27. DL072
    {
        "id": "DL072",
        "title": "Hợp và hiệu đối xứng hai danh sách mã thẻ",
        "filename": "HOPHIEUDOIXUNG.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Thư viện Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê lưu hai tệp nhật ký quét thẻ "
            "bạn đọc trong hai tuần liên tiếp: tuần một có N lượt quét mã thẻ A và tuần hai có M lượt "
            "quét mã thẻ B. Một bạn có thể quét thẻ nhiều lần trong cùng một tuần, nhưng cô thủ thư "
            "chỉ quan tâm tới tập hợp các mã thẻ phân biệt của mỗi tuần. Cô muốn biết tổng số bạn đọc "
            "khác nhau đã đến thư viện ít nhất một tuần cùng số bạn chỉ ghé đúng một trong hai tuần đó."
        ),
        "requirement": (
            "Cho hai danh sách số nguyên dương A (N phần tử) và B (M phần tử). Coi mỗi danh sách là một "
            "tập hợp các giá trị phân biệt, hãy tính số phần tử của hợp hai tập và số phần tử thuộc đúng "
            "một trong hai tập (hiệu đối xứng)."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương N và M cách nhau bởi dấu cách.\n"
            "Dòng 2 chứa N số nguyên dương của danh sách A.\n"
            "Dòng 3 chứa M số nguyên dương của danh sách B."
        ),
        "outputDesc": "In ra hai số nguyên trên cùng một dòng: kích thước tập hợp và kích thước hiệu đối xứng.",
        "constraints": "1 <= N, M <= 10^5; 1 <= a_i, b_j <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M <= 200; 1 <= a_i, b_j <= 10^4.",
            "Subtest 2 (60%): 1 <= N, M <= 10^5; 1 <= a_i, b_j <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 4\n10 20 30 20 40\n30 40 50 60",
                "explanation": (
                    "Hai tập mã phân biệt là {10, 20, 30, 40} và {30, 40, 50, 60}. "
                    "Hợp hai tập gồm 6 mã từ 10 đến 60, trong đó có 4 mã chỉ xuất hiện ở đúng một tuần "
                    "là 10, 20, 50 và 60 nên đáp án là 6 4."
                ),
            },
            {
                "input": "4 3\n5 8 12 8\n8 12 20",
                "explanation": (
                    "Tập A gồm {5, 8, 12} và tập B gồm {8, 12, 20} cho tập hợp {5, 8, 12, 20} có 4 phần tử. "
                    "Hai phần tử 5 và 20 chỉ có mặt ở đúng một tập nên kết quả là 4 2."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, M và hai danh sách mã thẻ a, b.",
            "Chuyển danh sách a thành tập hợp tap_a = set(a) và danh sách b thành tap_b = set(b) để loại bỏ phần tử trùng lặp.",
            "Tính kích thước tập hợp bằng len(tap_a | tap_b) và kích thước hiệu đối xứng bằng len(tap_a ^ tap_b).",
            "In hai giá trị thu được trên cùng một dòng cách nhau một dấu cách.",
        ],
        "solution": (
            "# Chuyển hai danh sách sang kiểu set để tính hợp và hiệu đối xứng trong O(N + M)\n"
            "n, m = map(int, input().split())\n"
            "tap_a = set(map(int, input().split()))\n"
            "tap_b = set(map(int, input().split()))\n"
            "hop = len(tap_a | tap_b)\n"
            "doi_xung = len(tap_a ^ tap_b)\n"
            "print(hop, doi_xung)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 4\n10 20 30 20 40\n30 40 50 60", 1),
            ("4 3\n5 8 12 8\n8 12 20", 1),
            ("3 3\n7 7 7\n7 7 7", 1),
            ("3 2\n100 200 300\n400 500", 1),
            (
                "400 400\n" + " ".join(str(100000000 + (i % 250) * 1000) for i in range(400)) + "\n"
                + " ".join(str(100000000 + ((i + 100) % 250) * 1000) for i in range(400)),
                2,
            ),
            (
                "500 500\n" + " ".join(str(500000000 + i * 2) for i in range(500)) + "\n"
                + " ".join(str(500000000 + i * 2 + 1) for i in range(500)),
                2,
            ),
            (
                "600 400\n" + " ".join(str(999999000 + (i % 300)) for i in range(600)) + "\n"
                + " ".join(str(999999150 + (i % 300)) for i in range(400)),
                2,
            ),
            (
                "700 700\n" + " ".join(str(1000000000 - (i % 100)) for i in range(700)) + "\n"
                + " ".join(str(1000000000 - (i % 100)) for i in range(700)),
                2,
            ),
            (
                "800 600\n" + " ".join(str((i * 10007) % 1000000000 + 1) for i in range(800)) + "\n"
                + " ".join(str((i * 20014) % 1000000000 + 1) for i in range(600)),
                2,
            ),
            (
                "1000 1000\n" + " ".join(str(1000000 + i * 999) for i in range(1000)) + "\n"
                + " ".join(str(1000000 + (i + 500) * 999) for i in range(1000)),
                2,
            ),
        ],
    },

    # 28. DL073
    {
        "id": "DL073",
        "title": "Hai đoạn con không giao nhau độ dài K tổng lớn nhất",
        "filename": "HAIDOANLENK.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhân dịp hội chợ STEM tại xã Hòa Tiến, hai nhóm bạn lớp 5 lập kế hoạch tổ chức hai đợt "
            "trưng bày robot dọc theo dãy N ngày nghỉ liên tiếp, mỗi ngày dự kiến đón a_i lượt khách "
            "tham quan. Mỗi đợt trưng bày kéo dài đúng K ngày liên tiếp và hai đợt không được trùng "
            "lên nhau dù chỉ một ngày để nhóm có thời gian bảo dưỡng thiết bị. Tổng số lượt khách "
            "cao nhất mà hai đợt trưng bày cùng nhau thu hút được là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N và số nguyên dương K (2*K <= N). "
            "Tìm tổng lớn nhất của hai đoạn con liên tiếp không giao nhau sao cho mỗi đoạn có độ dài đúng K."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương N và K cách nhau bởi dấu cách.\n"
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng lớn nhất của hai đoạn con độ dài K không giao nhau.",
        "constraints": "2 <= 2*K <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= 2*K <= N <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= 2*K <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 2\n3 8 1 5 9 2",
                "explanation": (
                    "Các đoạn dài 2 có tổng lần lượt là 11, 9, 6, 14 và 11. "
                    "Chọn hai đoạn không giao nhau [3, 8] (tổng 11) và [5, 9] (tổng 14) "
                    "mang lại tổng lớn nhất bằng 11 + 14 = 25."
                ),
            },
            {
                "input": "7 3\n4 2 6 1 5 3 7",
                "explanation": (
                    "Đoạn đầu [4, 2, 6] có tổng 12 và đoạn cuối [5, 3, 7] có tổng 15 không có phần tử chung nào. "
                    "Cộng hai đoạn này thu được tổng cực đại 12 + 15 = 27."
                ),
            },
        ],
        "steps": [
            "Dùng cửa sổ trượt tính mảng w gồm tổng mọi đoạn con liên tiếp độ dài K: w[i] là tổng từ a[i] đến a[i + K - 1].",
            "Nhận xét hai cửa sổ bắt đầu ở chỉ số i và j (i < j) không giao nhau khi và chỉ khi i <= j - K.",
            "Duyệt cửa sổ bên phải j từ K đến len(w) - 1, luôn cập nhật max_trai = max(max_trai, w[j - K]) rồi cập nhật kq = max(kq, max_trai + w[j]).",
            "In giá trị kq tìm được ra màn hình.",
        ],
        "solution": (
            "# Tính tổng mọi cửa sổ độ dài K rồi ghép với cửa sổ lớn nhất cách ít nhất K vị trí\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "tong = 0\n"
            "for i in range(k):\n"
            "    tong += a[i]\n"
            "w = [tong]\n"
            "for i in range(k, n):\n"
            "    tong += a[i] - a[i - k]\n"
            "    w.append(tong)\n"
            "max_trai = w[0]\n"
            "kq = 0\n"
            "for j in range(k, len(w)):\n"
            "    if w[j - k] > max_trai:\n"
            "        max_trai = w[j - k]\n"
            "    if max_trai + w[j] > kq:\n"
            "        kq = max_trai + w[j]\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 2\n3 8 1 5 9 2", 1),
            ("7 3\n4 2 6 1 5 3 7", 1),
            ("2 1\n15 25", 1),
            ("8 4\n10 20 30 40 50 60 70 80", 1),
            ("300 25\n" + " ".join(str(100000000 + ((i * 97) % 500000000)) for i in range(300)), 2),
            ("400 100\n" + " ".join(str(1000000000 if (50 <= i < 150 or 250 <= i < 350) else 1000) for i in range(400)), 2),
            ("500 50\n" + " ".join(str(1000000000 - abs(i - 250) * 3000000) for i in range(500)), 2),
            ("600 1\n" + " ".join(str((i * 1234567) % 1000000000 + 1) for i in range(600)), 2),
            ("800 400\n" + " ".join(str(500000000 + i * 100000) for i in range(800)), 2),
            ("1000 75\n" + " ".join(str((i * 999983) % 900000000 + 100000000) for i in range(1000)), 2),
        ],
    },

    # 29. DL074
    {
        "id": "DL074",
        "title": "Đếm bộ ba cấp số nhân theo thứ tự",
        "filename": "BOBACAPSONHAN.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong phòng thí nghiệm khoa học vui ở xã Bà Nà, các bạn học sinh ghi lại độ cao N "
            "cây non trồng dọc sườn đồi theo thứ tự từ đầu hàng đến cuối hàng. Thầy hướng dẫn "
            "gọi ba vị trí tăng dần i < j < k là một bộ ba tăng trưởng đều với công bội R nếu "
            "chiều cao cây thứ j gấp đúng R lần cây thứ i và cây thứ k gấp đúng R lần cây thứ j. "
            "Với hàng nghìn cây non và chiều cao rất lớn, có tất cả bao nhiêu bộ ba chỉ số thỏa mãn "
            "quy luật nhân R liên tiếp đó?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N và số nguyên dương R (R >= 2). "
            "Đếm số bộ ba chỉ số 1 <= i < j < k <= N sao cho a_j = a_i * R và a_k = a_j * R."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương N và R cách nhau bởi dấu cách.\n"
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số bộ ba chỉ số thỏa mãn điều kiện.",
        "constraints": "3 <= N <= 10^5; 1 <= a_i <= 10^9; 2 <= R <= 100.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 1 <= a_i <= 10^4; 2 <= R <= 100.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= a_i <= 10^9; 2 <= R <= 100.",
        ],
        "examples": [
            {
                "input": "5 2\n1 2 2 4 8",
                "explanation": (
                    "Với công bội R = 2 có hai bộ ba tạo dãy (1, 2, 4) tại các vị trí (1, 2, 4), (1, 3, 4) "
                    "và hai bộ ba tạo dãy (2, 4, 8) tại (2, 4, 5), (3, 4, 5). Tổng cộng có 4 bộ ba hợp lệ."
                ),
            },
            {
                "input": "6 3\n1 3 9 3 9 27",
                "explanation": (
                    "Với R = 3, số 3 ở vị trí 2 ghép được 1 số 1 bên trái và 2 số 9 bên phải tạo 2 bộ ba; "
                    "số 9 ở vị trí 3 tạo 1 bộ ba; số 3 ở vị trí 4 tạo 1 bộ ba và số 9 ở vị trí 5 tạo 2 bộ ba. "
                    "Cộng lại thu được 6 bộ ba."
                ),
            },
        ],
        "steps": [
            "Khởi tạo từ điển phai đếm tần suất xuất hiện của mọi phần tử trong dãy a, và từ điển trai rỗng cho các phần tử nằm bên trái vị trí đang xét.",
            "Duyệt từng phần tử x đóng vai trò phần tử giữa a_j từ trái sang phải: trước hết giảm phai[x] đi 1 để phai chỉ còn các phần tử sau j.",
            "Nếu x chia hết cho R, đặt truoc = x // R và sau = x * R; cộng thêm trai.get(truoc, 0) * phai.get(sau, 0) vào biến đếm.",
            "Cập nhật trai[x] tăng thêm 1 rồi chuyển sang phần tử kế tiếp; kết thúc vòng lặp in tổng số bộ ba.",
        ],
        "solution": (
            "# Duyệt phần tử giữa a_j bằng hai từ điển tần suất bên trái và bên phải trong O(N)\n"
            "n, r = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "phai = {}\n"
            "for x in a:\n"
            "    phai[x] = phai.get(x, 0) + 1\n"
            "trai = {}\n"
            "dem = 0\n"
            "for x in a:\n"
            "    phai[x] -= 1\n"
            "    if x % r == 0:\n"
            "        truoc = x // r\n"
            "        sau = x * r\n"
            "        if truoc in trai and sau in phai:\n"
            "            dem += trai[truoc] * phai[sau]\n"
            "    trai[x] = trai.get(x, 0) + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n, r = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2\n1 2 2 4 8", 1),
            ("6 3\n1 3 9 3 9 27", 1),
            ("5 4\n16 4 1 16 4", 1),
            ("6 5\n2 10 50 2 10 50", 1),
            ("300 2\n" + " ".join(str(2 ** (i % 10)) for i in range(300)), 2),
            ("400 3\n" + " ".join(str(3 ** (i % 8)) for i in range(400)), 2),
            ("500 10\n" + " ".join(str(10 ** (i % 9)) for i in range(500)), 2),
            ("600 100\n" + " ".join(str(10000 * (100 ** (i % 3))) for i in range(600)), 2),
            ("800 2\n" + " ".join(str(100000000 if i < 250 else (200000000 if i < 550 else 400000000)) for i in range(800)), 2),
            ("1000 5\n" + " ".join(str(5 ** (i % 6) * (1 if i % 2 == 0 else 7)) for i in range(1000)), 2),
        ],
    },
]
