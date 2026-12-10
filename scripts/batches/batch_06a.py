# -*- coding: utf-8 -*-
"""
Đợt 6a: 25 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Thuộc 4 dạng: so-hoc, chu-so, day-so, chu-ky.
"""

PROBLEMS = [
    # 1. SH030
    {
        "id": "SH030",
        "title": "Kiểm tra số nửa nguyên tố",
        "filename": "SONUANGUYENTO.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng thứ Bảy, câu lạc bộ Toán tuổi thơ Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Hải Châu tổ chức buổi sinh hoạt chuyên đề về các cặp thẻ số. "
            "Cô giáo quy định một tấm thẻ mang mã số N được xếp vào nhóm nửa "
            "nguyên tố nếu mã số đó tách được thành tích của đúng hai thừa số "
            "nguyên tố, kể cả khi hai thừa số này giống nhau. Bạn Gia Huy lớp "
            "5B vừa bốc ngẫu nhiên tấm thẻ ghi số N từ chiếc hộp gỗ trước lớp. "
            "Em hãy viết chương trình giúp Gia Huy xác định xem tấm thẻ ấy có "
            "đạt tiêu chuẩn hay không."
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 2), kiểm tra xem N có phải là tích "
            "của đúng hai số nguyên tố (có thể bằng nhau) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số nửa nguyên tố, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Số 6 phân tích thành tích 2 x 3, trong đó 2 và 3 đều là số nguyên tố. "
                    "Vì có đúng hai thừa số nguyên tố nên 6 là số nửa nguyên tố. "
                    "Do đó chương trình in ra YES."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Khi tách số 12 ra các thừa số nguyên tố, ta nhận được 2 x 2 x 3. "
                    "Tổng cộng có đến ba thừa số nguyên tố nên 12 không thỏa mãn điều kiện đề bài. "
                    "Vì thế chương trình in ra NO."
                ),
            },
        ],
        "solution": (
            "# Đếm tổng số thừa số nguyên tố (tính cả bội) của N\n"
            "n = int(input())\n"
            "tam = n\n"
            "dem = 0\n"
            "u = 2\n"
            "while u * u <= tam and dem <= 2:\n"
            "    while tam % u == 0:\n"
            "        dem += 1\n"
            "        tam //= u\n"
            "    u += 1\n"
            "if tam > 1:\n"
            "    dem += 1\n"
            "if dem == 2:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("4", 1),
            ("6", 1),
            ("12", 1),
            ("999", 2),
            ("10000", 2),
            ("49999", 2),
            ("998001", 2),
            ("999983", 2),
            ("999998", 2),
        ],
    },

    # 2. SH031
    {
        "id": "SH031",
        "title": "Tìm ba số từ tổng từng cặp",
        "filename": "TIMBASOTUTONG.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong hội trại thiếu nhi ven biển Mỹ Khê, ba tổ của lớp 5C Trường "
            "Tiểu học Trần Cao Vân cùng đi thu gom vỏ chai nhựa đổi cây xanh. "
            "Khi tổng kết, chị phụ trách chỉ ghi lại ba con số: tổng số chai "
            "của tổ một và tổ hai là X, tổng của tổ hai và tổ ba là Y, còn "
            "tổng của tổ ba và tổ một là Z. Bạn Ngọc Hân muốn công bố rõ số "
            "chai nhựa từng tổ đóng góp lên bảng tin của liên đội. Hãy hỗ trợ "
            "Ngọc Hân tìm chính xác ba con số này."
        ),
        "requirement": (
            "Cho ba số nguyên dương X, Y, Z lần lượt là tổng của từng cặp "
            "A + B = X, B + C = Y và C + A = Z. Hãy tìm ba số nguyên dương "
            "A, B, C tương ứng."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương X, Y, Z cách nhau bởi dấu cách.",
        "outputDesc": "In ra ba số nguyên dương A, B, C trên một dòng, cách nhau bởi dấu cách.",
        "constraints": "2 <= X, Y, Z <= 2 * 10^6; dữ liệu luôn đảm bảo tồn tại bộ ba số nguyên dương A, B, C.",
        "subtests": [
            "Subtest 1 (40%): 2 <= X, Y, Z <= 1 000.",
            "Subtest 2 (60%): 2 <= X, Y, Z <= 2 * 10^6.",
        ],
        "examples": [
            {
                "input": "8 12 10",
                "explanation": (
                    "Tổng của cả ba số bằng (8 + 12 + 10) / 2 = 15. "
                    "Lần lượt trừ đi từng tổng cặp ta tìm được A = 15 - 12 = 3, B = 15 - 10 = 5 và C = 15 - 8 = 7. "
                    "Kiểm tra lại thấy 3 + 5 = 8, 5 + 7 = 12 và 7 + 3 = 10 hoàn toàn khớp."
                ),
            },
            {
                "input": "14 10 16",
                "explanation": (
                    "Cộng ba tổng cặp rồi chia đôi ta được A + B + C = (14 + 10 + 16) / 2 = 20. "
                    "Từ đó suy ra A = 20 - 10 = 10, B = 20 - 16 = 4 và C = 20 - 14 = 6. "
                    "Bộ ba số tìm được theo đúng thứ tự là 10, 4 và 6."
                ),
            },
        ],
        "solution": (
            "# Tính tổng A + B + C = (X + Y + Z) // 2 rồi suy ra từng số\n"
            "x, y, z = map(int, input().split())\n"
            "tong_ba = (x + y + z) // 2\n"
            "a = tong_ba - y\n"
            "b = tong_ba - z\n"
            "c = tong_ba - x\n"
            "print(a, b, c)"
        ),
        "starterCode": (
            "x, y, z = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 2 2", 1),
            ("8 12 10", 1),
            ("14 10 16", 1),
            ("470 830 600", 1),
            ("3000 5000 4000", 2),
            ("66666 153086 111110", 2),
            ("500001 500000 999999", 2),
            ("350000 1000000 850000", 2),
            ("1999997 1999995 1999996", 2),
            ("2000000 2000000 2000000", 2),
        ],
    },

    # 3. SH032
    {
        "id": "SH032",
        "title": "Tổng số nguyên tố tận cùng 3 hoặc 7",
        "filename": "TONGNTDUOI37.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhân tuần lễ đọc sách tại Thư viện Khoa học Tổng hợp Đà Nẵng bên "
            "bờ sông Hàn, thủ thư sắp xếp các ngăn sách thiếu nhi theo mã số "
            "liên tiếp từ L đến R. Đội tình nguyện nhí Trường Tiểu học Huỳnh Ngọc Huệ "
            "Thanh được giao kiểm kê những ngăn mang mã số nguyên tố có chữ "
            "số hàng đơn vị là 3 hoặc 7 để dán nhãn ưu tiên. Bạn Minh Quân "
            "cần tính tổng toàn bộ các mã ngăn sách đặc biệt đó nhằm đối chiếu "
            "với sổ theo dõi cuối buổi."
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R (L <= R), tính tổng tất cả các "
            "số nguyên tố nằm trong đoạn từ L đến R có chữ số tận cùng là 3 "
            "hoặc 7."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng các số nguyên tố thỏa mãn điều kiện.",
        "constraints": "1 <= L <= R <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^5.",
        ],
        "examples": [
            {
                "input": "1 20",
                "explanation": (
                    "Trong đoạn từ 1 đến 20, các số nguyên tố gồm 2, 3, 5, 7, 11, 13, 17 và 19. "
                    "Lọc ra những số có chữ số tận cùng bằng 3 hoặc 7 ta được 3, 7, 13 và 17. "
                    "Cộng bốn số này lại cho tổng bằng 40."
                ),
            },
            {
                "input": "10 30",
                "explanation": (
                    "Xét đoạn từ 10 đến 30, các số nguyên tố xuất hiện là 11, 13, 17, 19, 23 và 29. "
                    "Những số kết thúc bởi chữ số 3 hoặc 7 trong nhóm này là 13, 17 và 23. "
                    "Tổng của ba số đó bằng 13 + 17 + 23 = 53."
                ),
            },
        ],
        "solution": (
            "# Dùng sàng Eratosthenes tìm các số nguyên tố tới R rồi cộng các số tận cùng 3 hoặc 7\n"
            "l, r = map(int, input().split())\n"
            "la_nt = [True] * (r + 1)\n"
            "la_nt[0] = False\n"
            "if r >= 1:\n"
            "    la_nt[1] = False\n"
            "i = 2\n"
            "while i * i <= r:\n"
            "    if la_nt[i]:\n"
            "        for j in range(i * i, r + 1, i):\n"
            "            la_nt[j] = False\n"
            "    i += 1\n"
            "tong = 0\n"
            "for x in range(l, r + 1):\n"
            "    if la_nt[x] and (x % 10 == 3 or x % 10 == 7):\n"
            "        tong += x\n"
            "print(tong)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 20", 1),
            ("10 30", 1),
            ("1 2", 1),
            ("1 1000", 1),
            ("100 5000", 2),
            ("1000 20000", 2),
            ("1 50000", 2),
            ("50000 99999", 2),
            ("99990 100000", 2),
            ("1 100000", 2),
        ],
    },

    # 4. SH033
    {
        "id": "SH033",
        "title": "Đếm và tính tổng ước chung",
        "filename": "UOCCHUNGHAISO.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho ngày hội STEM tại Cung Thiếu nhi Đà Nẵng, lớp 5A "
            "Trường Tiểu học Huỳnh Ngọc Huệ mang đến A chiếc bánh quy và B hộp "
            "sữa tươi để chia đều vào các phần quà giao lưu. Mỗi cách chọn số "
            "phần quà hợp lệ phải chia hết cả hai loại thực phẩm mà không dư "
            "một món nào. Bạn Khánh Linh muốn biết có bao nhiêu mức chia phần "
            "quà khác nhau có thể áp dụng, đồng thời tính tổng tất cả các mức "
            "chia ấy để điền vào phiếu báo cáo."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B, hãy đếm số lượng ước chung nguyên "
            "dương của A và B, đồng thời tính tổng tất cả các ước chung đó."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": (
            "Gồm hai dòng: dòng đầu ghi số lượng ước chung nguyên dương, dòng "
            "thứ hai ghi tổng các ước chung nguyên dương của A và B."
        ),
        "constraints": "1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "12 18",
                "explanation": (
                    "Các số nguyên dương cùng chia hết cho cả 12 và 18 gồm 1, 2, 3 và 6. "
                    "Như vậy có tất cả 4 ước chung nguyên dương. "
                    "Cộng bốn ước này lại cho tổng bằng 1 + 2 + 3 + 6 = 12."
                ),
            },
            {
                "input": "20 30",
                "explanation": (
                    "Hai số 20 và 30 có chung các ước nguyên dương là 1, 2, 5 và 10. "
                    "Số lượng ước chung đếm được là 4 ước. "
                    "Tổng của chúng bằng 1 + 2 + 5 + 10 = 18."
                ),
            },
        ],
        "solution": (
            "# Ước chung của A và B chính là ước của ƯCLN(A, B)\n"
            "a, b = map(int, input().split())\n"
            "u = a\n"
            "v = b\n"
            "while v != 0:\n"
            "    du = u % v\n"
            "    u = v\n"
            "    v = du\n"
            "dem = 0\n"
            "tong = 0\n"
            "d = 1\n"
            "while d * d <= u:\n"
            "    if u % d == 0:\n"
            "        dem += 1\n"
            "        tong += d\n"
            "        doi = u // d\n"
            "        if doi != d:\n"
            "            dem += 1\n"
            "            tong += doi\n"
            "    d += 1\n"
            "print(dem)\n"
            "print(tong)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1", 1),
            ("12 18", 1),
            ("20 30", 1),
            ("360 480", 1),
            ("10000 15000", 2),
            ("99991 99989", 2),
            ("720720 720720", 2),
            ("524288 786432", 2),
            ("999936 999936", 2),
            ("1000000 500000", 2),
        ],
    },

    # 5. SH034
    {
        "id": "SH034",
        "title": "Nhân nhỏ nhất thành số chính phương",
        "filename": "NHANCHINHPHUONG.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong xưởng mộc nhỏ gần cầu Thuận Phước, bác thợ đóng các tấm "
            "bảng gỗ ghép từ những ô vuông nhỏ kích thước bằng nhau để tặng "
            "phòng học mỹ thuật Trường Tiểu học Huỳnh Ngọc Huệ. Hiện tại kho gỗ "
            "có sẵn từng lô gồm đúng N mảnh vuông nhỏ. Để ghép vừa khít thành "
            "một bức tranh hình vuông lớn mà không thừa mảnh nào, bạn Bảo Nam "
            "cần tìm xem phải đặt mua ít nhất bao nhiêu lô như thế."
        ),
        "requirement": (
            "Cho số nguyên dương N, tìm số nguyên dương nhỏ nhất K sao cho "
            "tích N * K là một số chính phương (bình phương của một số nguyên)."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra số nguyên dương K nhỏ nhất thỏa mãn điều kiện.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Ta có 12 = 2 x 2 x 3, thừa số 2 đã đủ cặp còn thừa số 3 chỉ xuất hiện một lần. "
                    "Nhân thêm K = 3 sẽ được 12 x 3 = 36 = 6 x 6 là số chính phương. "
                    "Không có số nguyên dương nào nhỏ hơn 3 thỏa mãn nên đáp án là 3."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Phân tích 20 = 2 x 2 x 5, trong đó thừa số 5 có số mũ lẻ bằng 1. "
                    "Khi nhân thêm K = 5 ta thu được 20 x 5 = 100 = 10 x 10. "
                    "Bởi vậy số nguyên dương nhỏ nhất cần tìm bằng 5."
                ),
            },
        ],
        "solution": (
            "# Phân tích N ra thừa số nguyên tố, nhân các thừa số có số mũ lẻ vào K\n"
            "n = int(input())\n"
            "tam = n\n"
            "k = 1\n"
            "d = 2\n"
            "while d * d <= tam:\n"
            "    mu = 0\n"
            "    while tam % d == 0:\n"
            "        mu += 1\n"
            "        tam //= d\n"
            "    if mu % 2 == 1:\n"
            "        k *= d\n"
            "    if d == 2:\n"
            "        d = 3\n"
            "    else:\n"
            "        d += 2\n"
            "if tam > 1:\n"
            "    k *= tam\n"
            "print(k)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("12", 1),
            ("20", 1),
            ("9999", 1),
            ("1000000", 2),
            ("123456789", 2),
            ("999999999989", 2),
            ("720000000000", 2),
            ("999998000001", 2),
            ("1000000000000", 2),
        ],
    },

    # 6. SH035
    {
        "id": "SH035",
        "title": "Tổng bội chia hết A không chia hết B",
        "filename": "BOICHIAAKHONGB.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên đại lộ Nguyễn Tất Thành hướng về vịnh Đà Nẵng, ban quản lý "
            "đô thị đánh số thứ tự các trụ đèn trang trí liên tiếp từ 1 đến N. "
            "Vào buổi tối cuối tuần, hệ thống tự động bật chế độ tiết kiệm "
            "điện bằng cách thắp sáng những trụ có số thứ tự chia hết cho A, "
            "trừ những trụ đồng thời chia hết cho B cần bảo dưỡng. Bạn Gia "
            "Bảo lớp 5D Trường Tiểu học Huỳnh Ngọc Huệ muốn tính tổng các số "
            "thứ tự của những trụ đèn đang sáng."
        ),
        "requirement": (
            "Cho ba số nguyên dương N, A, B. Tính tổng tất cả các số tự nhiên "
            "từ 1 đến N thỏa mãn chia hết cho A nhưng không chia hết cho B."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương N, A, B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng các số thỏa mãn yêu cầu.",
        "constraints": "1 <= N <= 10^12; 1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 1 <= A, B <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "20 3 2",
                "explanation": (
                    "Các số từ 1 đến 20 chia hết cho 3 là 3, 6, 9, 12, 15 và 18. "
                    "Loại bỏ những số chia hết cho 2 gồm 6, 12 và 18, ta còn lại 3, 9 và 15. "
                    "Cộng ba số này lại cho kết quả 3 + 9 + 15 = 27."
                ),
            },
            {
                "input": "30 4 6",
                "explanation": (
                    "Những số không vượt quá 30 chia hết cho 4 gồm 4, 8, 12, 16, 20, 24 và 28. "
                    "Bỏ đi các số chia hết cho 6 là 12 và 24, ta giữ lại 4, 8, 16, 20 và 28. "
                    "Tổng của năm số còn lại bằng 76."
                ),
            },
        ],
        "solution": (
            "# Tổng cần tìm bằng tổng các bội của A trừ tổng các bội của BCNN(A, B)\n"
            "n, a, b = map(int, input().split())\n"
            "x = a\n"
            "y = b\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "bcnn = (a // x) * b\n"
            "so_a = n // a\n"
            "tong_a = a * so_a * (so_a + 1) // 2\n"
            "so_ab = n // bcnn\n"
            "tong_ab = bcnn * so_ab * (so_ab + 1) // 2\n"
            "print(tong_a - tong_ab)"
        ),
        "starterCode": (
            "n, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("20 3 2", 1),
            ("30 4 6", 1),
            ("100 5 5", 1),
            ("10000 7 11", 1),
            ("1000000 12 18", 2),
            ("1000000000 15 25", 2),
            ("100000000000 999 1000", 2),
            ("500000000000 12345 67890", 2),
            ("999999999999 1000000 999999", 2),
            ("1000000000000 1 2", 2),
        ],
    },

    # 7. CS030
    {
        "id": "CS030",
        "title": "Tăng chữ số lẻ giữ nguyên chữ số chẵn",
        "filename": "TANGLEGIUCHAN.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ học mật mã vui tại Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Hải Châu, cô tổng phụ trách bày ra trò chơi chuyển đổi số báo "
            "danh cho các đội thi. Với mỗi số tự nhiên N, người chơi giữ "
            "nguyên tất cả các chữ số chẵn, còn mỗi chữ số lẻ được tăng thêm "
            "một đơn vị, riêng chữ số 9 khi tăng sẽ quay vòng thành chữ số 0. "
            "Nếu kết quả có chữ số 0 đứng đầu thì lược bỏ. Bạn Thanh Trúc "
            "muốn biết số mới tạo ra sau khi biến đổi là bao nhiêu."
        ),
        "requirement": (
            "Cho số nguyên dương N, hãy tăng mỗi chữ số lẻ thêm 1 (riêng chữ "
            "số 9 đổi thành 0) và giữ nguyên các chữ số chẵn, sau đó in ra số "
            "tự nhiên mới thu được (không chứa chữ số 0 vô nghĩa ở đầu)."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra số tự nhiên mới sau khi biến đổi.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "129",
                "explanation": (
                    "Xét từng chữ số của 129: chữ số 1 lẻ nên tăng thành 2, chữ số 2 chẵn nên giữ nguyên, chữ số 9 lẻ đổi thành 0. "
                    "Ghép lần lượt ba chữ số mới ta nhận được 220. "
                    "Do đó số cần in là 220."
                ),
            },
            {
                "input": "9345",
                "explanation": (
                    "Đổi từng chữ số của 9345 ta có 9 thành 0, 3 thành 4, 4 giữ nguyên và 5 thành 6. "
                    "Dãy chữ số mới là 0446, bỏ chữ số 0 vô nghĩa ở đầu còn lại 446. "
                    "Vậy số tự nhiên thu được bằng 446."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng chữ số của xâu N, biến đổi chữ số lẻ rồi đổi kết quả về số nguyên\n"
            "s = input().strip()\n"
            "moi = \"\"\n"
            "for ch in s:\n"
            "    cs = int(ch)\n"
            "    if cs % 2 == 1:\n"
            "        cs = (cs + 1) % 10\n"
            "    moi += str(cs)\n"
            "print(int(moi))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("9", 1),
            ("129", 1),
            ("842", 1),
            ("999", 1),
            ("9345", 2),
            ("10305", 2),
            ("90909", 2),
            ("246802", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 8. CS031
    {
        "id": "CS031",
        "title": "Cân bằng số lượng chữ số chẵn lẻ",
        "filename": "DEMCHANLEBANG.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trên bến du thuyền sông Hàn gần cầu Rồng, đội hướng dẫn viên nhí "
            "Trường Tiểu học Huỳnh Ngọc Huệ phát thẻ số thứ tự cho khách tham quan "
            "chuyến tàu buổi tối. Những tấm thẻ có số lượng chữ số chẵn đúng "
            "bằng số lượng chữ số lẻ được ban tổ chức gọi là thẻ cân bằng và "
            "tặng kèm một chiếc quạt giấy in hình cầu Rồng. Bạn Hải Đăng đang "
            "cầm tấm thẻ mang số N trên tay. Hãy kiểm tra giúp Hải Đăng xem "
            "tấm thẻ này có trúng quà hay không."
        ),
        "requirement": (
            "Cho số nguyên dương N, kiểm tra xem trong biểu diễn thập phân "
            "của N có số lượng chữ số chẵn bằng số lượng chữ số lẻ hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra YES nếu số chữ số chẵn bằng số chữ số lẻ, ngược lại in ra NO.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2345",
                "explanation": (
                    "Trong số 2345 có hai chữ số chẵn là 2, 4 và hai chữ số lẻ là 3, 5. "
                    "Số lượng chữ số chẵn bằng đúng số lượng chữ số lẻ và cùng bằng 2. "
                    "Do đó tấm thẻ đạt tiêu chuẩn cân bằng và chương trình in YES."
                ),
            },
            {
                "input": "12345",
                "explanation": (
                    "Số 12345 chứa hai chữ số chẵn là 2, 4 nhưng có đến ba chữ số lẻ là 1, 3, 5. "
                    "Vì 2 khác 3 nên số lượng hai loại chữ số không bằng nhau. "
                    "Bởi vậy chương trình in NO."
                ),
            },
        ],
        "solution": (
            "# Tách lần lượt từng chữ số của N bằng phép chia lấy dư cho 10 để đếm chẵn và lẻ\n"
            "n = int(input())\n"
            "tam = n\n"
            "chan = 0\n"
            "le = 0\n"
            "while tam > 0:\n"
            "    cs = tam % 10\n"
            "    if cs % 2 == 0:\n"
            "        chan += 1\n"
            "    else:\n"
            "        le += 1\n"
            "    tam //= 10\n"
            "if chan == le:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("22", 1),
            ("123", 1),
            ("980", 1),
            ("2345", 2),
            ("12345", 2),
            ("102030", 2),
            ("135246", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 9. CS032
    {
        "id": "CS032",
        "title": "Số bước nhân chữ số về một chữ số",
        "filename": "BUOCNHANCHUSO.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi ngoại khóa Toán học ở Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Sơn Trà, thầy giáo giới thiệu trò chơi nén số bằng phép "
            "nhân. Bắt đầu từ một số nguyên dương N, ở mỗi lượt chơi em thay "
            "số hiện tại bằng tích tất cả các chữ số của nó. Trò chơi dừng "
            "ngay khi số trên bảng chỉ còn lại đúng một chữ số. Bạn Phương "
            "Anh tò mò muốn biết với số N cho trước thì cần thực hiện bao "
            "nhiêu lượt nhân để kết thúc."
        ),
        "requirement": (
            "Cho số nguyên dương N. Mỗi bước thay số hiện tại bằng tích các "
            "chữ số của nó cho tới khi số thu được nhỏ hơn 10. Hãy đếm tổng "
            "số bước thực hiện."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số bước nhân chữ số cần thực hiện.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "39",
                "explanation": (
                    "Bước thứ nhất lấy 3 x 9 = 27, bước thứ hai lấy 2 x 7 = 14, và bước thứ ba lấy 1 x 4 = 4. "
                    "Đến số 4 chỉ còn một chữ số nên quá trình dừng lại. "
                    "Tổng cộng cần thực hiện 3 bước."
                ),
            },
            {
                "input": "77",
                "explanation": (
                    "Bắt đầu từ 77 ta tính lần lượt 7 x 7 = 49, rồi 4 x 9 = 36, tiếp theo 3 x 6 = 18 và cuối cùng 1 x 8 = 8. "
                    "Số 8 nhỏ hơn 10 nên trò chơi kết thúc sau lần tính thứ tư. "
                    "Do đó số bước cần tìm là 4."
                ),
            },
        ],
        "solution": (
            "# Lặp nhân các chữ số qua dạng xâu cho đến khi số chỉ còn một chữ số\n"
            "n = int(input())\n"
            "buoc = 0\n"
            "while n >= 10:\n"
            "    tich = 1\n"
            "    for ch in str(n):\n"
            "        tich *= int(ch)\n"
            "    n = tich\n"
            "    buoc += 1\n"
            "print(buoc)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("39", 1),
            ("77", 1),
            ("999", 1),
            ("6788", 2),
            ("68889", 2),
            ("100000", 2),
            ("277777", 2),
            ("679999", 2),
            ("999999", 2),
        ],
    },

    # 10. CS033
    {
        "id": "CS033",
        "title": "Chuyển đổi số sang hệ cơ số K",
        "filename": "DOICOSOK.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại câu lạc bộ Tin học Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh "
            "Khê, các bạn nhỏ đang chế tạo một bộ đèn mã hóa dùng để truyền "
            "tin giữa hai nhóm trại. Mỗi chiếc đèn có đúng K mức tín hiệu đánh "
            "số từ 0 đến K - 1, nên mọi con số thập phân N trước khi phát đi "
            "cần được viết lại dưới hệ đếm cơ số K. Bạn Tuấn Kiệt phụ trách "
            "máy tính trung tâm muốn viết chương trình chuyển đổi nhanh số N "
            "sang chuỗi chữ số ở hệ cơ số K."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K (2 <= K <= 9), hãy đổi số N từ "
            "hệ thập phân sang biểu diễn trong hệ cơ số K."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra xâu biểu diễn số N trong hệ cơ số K.",
        "constraints": "1 <= N <= 10^6; 2 <= K <= 9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 2 <= K <= 9.",
            "Subtest 2 (60%): 1 <= N <= 10^6; 2 <= K <= 9.",
        ],
        "examples": [
            {
                "input": "25 3",
                "explanation": (
                    "Chia liên tiếp 25 cho 3 ta được thương 8 dư 1, thương 2 dư 2 và thương 0 dư 2. "
                    "Đọc các số dư từ dưới lên trên thu được dãy chữ số 221. "
                    "Kiểm tra lại thấy 2 x 9 + 2 x 3 + 1 = 25 nên biểu diễn hệ cơ số 3 là 221."
                ),
            },
            {
                "input": "45 8",
                "explanation": (
                    "Lấy 45 chia cho 8 được thương 5 dư 5, tiếp tục lấy 5 chia 8 được thương 0 dư 5. "
                    "Ghép các số dư ngược lại cho kết quả 55. "
                    "Thật vậy, 5 x 8 + 5 = 45 nên số 45 ở hệ cơ số 8 viết là 55."
                ),
            },
        ],
        "solution": (
            "# Chia liên tiếp N cho K rồi ghép phần dư lên đầu xâu kết quả\n"
            "n, k = map(int, input().split())\n"
            "kq = \"\"\n"
            "tam = n\n"
            "while tam > 0:\n"
            "    du = tam % k\n"
            "    kq = str(du) + kq\n"
            "    tam //= k\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 2", 1),
            ("25 3", 1),
            ("45 8", 1),
            ("1000 5", 1),
            ("4095 2", 2),
            ("12345 4", 2),
            ("98765 6", 2),
            ("500000 7", 2),
            ("999999 9", 2),
            ("1000000 8", 2),
        ],
    },

    # 11. CS034
    {
        "id": "CS034",
        "title": "Xóa K chữ số tạo số lớn nhất",
        "filename": "XOAKCHUSO.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong cuộc thi sáng tạo khoa học nhí tại Công viên 29 tháng 3, "
            "Đà Nẵng, đội của bạn Nhật Minh lớp 5E Trường Tiểu học Huỳnh Ngọc Huệ "
            "Phủ nhận được một dải băng giấy ghi số nguyên dương N rất dài. "
            "Ban giám khảo yêu cầu đội thi dùng kéo cắt bỏ đúng K chữ số tùy "
            "ý trên dải băng, giữ nguyên thứ tự các chữ số còn lại để tạo "
            "thành số tự nhiên lớn nhất có thể. Em hãy viết chương trình giúp "
            "Nhật Minh tìm số lớn nhất đó."
        ),
        "requirement": (
            "Cho số nguyên dương N (có tối đa 100 chữ số, không bắt đầu bằng "
            "0) và số nguyên dương K nhỏ hơn số chữ số của N. Hãy xóa đúng K "
            "chữ số của N mà không đổi thứ tự các chữ số còn lại sao cho số "
            "tạo thành là lớn nhất."
        ),
        "inputDesc": (
            "Gồm hai dòng: dòng đầu ghi số nguyên dương N, dòng thứ hai ghi "
            "số nguyên dương K."
        ),
        "outputDesc": "In ra số tự nhiên lớn nhất thu được sau khi xóa đúng K chữ số.",
        "constraints": "N có từ 2 đến 100 chữ số (không có chữ số 0 ở đầu); 1 <= K < độ dài của N.",
        "subtests": [
            "Subtest 1 (40%): N có tối đa 10 chữ số; 1 <= K < độ dài của N.",
            "Subtest 2 (60%): N có tối đa 100 chữ số; 1 <= K < độ dài của N.",
        ],
        "examples": [
            {
                "input": "1432219\n3",
                "explanation": (
                    "Số 1432219 gồm 7 chữ số, cần xóa 3 chữ số để giữ lại 4 chữ số lớn nhất. "
                    "Bỏ đi chữ số 1 đầu tiên cùng hai chữ số 2, 1 phía trước số 9, ta còn lại 4329. "
                    "Mọi cách xóa khác đều tạo ra số nhỏ hơn 4329 nên đáp án là 4329."
                ),
            },
            {
                "input": "59284\n2",
                "explanation": (
                    "Từ số 59284 cần xóa 2 chữ số để chọn ra số gồm 3 chữ số lớn nhất. "
                    "Ta xóa chữ số 5 để đưa chữ số 9 lên hàng trăm và xóa chữ số 2 để giữ chữ số 8 ở hàng chục. "
                    "Ba chữ số còn lại ghép thành 984 là giá trị lớn nhất đạt được."
                ),
            },
        ],
        "solution": (
            "# Dùng ngăn xếp tham lam: xóa chữ số đứng trước nếu nhỏ hơn chữ số đang xét\n"
            "s = input().strip()\n"
            "k = int(input())\n"
            "ngan_xep = []\n"
            "con_lai = k\n"
            "for ch in s:\n"
            "    while con_lai > 0 and len(ngan_xep) > 0 and ngan_xep[-1] < ch:\n"
            "        ngan_xep.pop()\n"
            "        con_lai -= 1\n"
            "    ngan_xep.append(ch)\n"
            "if con_lai > 0:\n"
            "    ngan_xep = ngan_xep[:-con_lai]\n"
            "print(\"\".join(ngan_xep))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1432219\n3", 1),
            ("59284\n2", 1),
            ("987654\n3", 1),
            ("10\n1", 1),
            ("1234567890123456789\n9", 2),
            ("918273645564738291\n8", 2),
            ("111111111111111111119\n20", 2),
            ("99887766554433221100998877665544332211\n15", 2),
            ("50294817362019485736291048573629184756301928374655647382910293847561029384756\n35", 2),
            ("1234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890\n50", 2),
        ],
    },

    # 12. CS035
    {
        "id": "CS035",
        "title": "Đếm số có một và nhiều chữ số không cuối",
        "filename": "DEMSO0TAN.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Tại lễ hội pháo hoa quốc tế trên sông Hàn, ban tổ chức phát hành "
            "các mã vé điện tử đánh số liên tiếp từ 1 đến N. Trong đợt quay số "
            "tri ân khán giả, những vé kết thúc bằng đúng một chữ số 0 nhận "
            "phần quà lưu niệm, còn những vé kết thúc bằng ít nhất hai chữ số "
            "0 nhận vé tham quan bán đảo Sơn Trà. Bạn Thùy Dung Trường Tiểu "
            "học Tôn Đức Thắng muốn tính nhanh số lượng vé trúng thưởng mỗi "
            "loại để chuẩn bị quà."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm xem trong các số tự nhiên từ 1 "
            "đến N có bao nhiêu số có đúng một chữ số 0 ở tận cùng và bao "
            "nhiêu số có ít nhất hai chữ số 0 ở tận cùng."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": (
            "In ra hai số nguyên trên cùng một dòng cách nhau bởi dấu cách: "
            "số đầu là lượng số có đúng một chữ số 0 tận cùng, số sau là "
            "lượng số có ít nhất hai chữ số 0 tận cùng."
        ),
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "120",
                "explanation": (
                    "Từ 1 đến 120 có 12 số tận cùng bằng 0 là 10, 20, ..., 120. "
                    "Trong đó chỉ duy nhất số 100 kết thúc bằng hai chữ số 0, còn 11 số kia kết thúc bằng đúng một chữ số 0. "
                    "Vậy hai số cần in lần lượt là 11 và 1."
                ),
            },
            {
                "input": "250",
                "explanation": (
                    "Trong đoạn từ 1 đến 250 có tổng cộng 25 số chia hết cho 10, gồm hai số chia hết cho 100 là 100 và 200. "
                    "Số lượng số có đúng một chữ số 0 ở cuối bằng 25 - 2 = 23. "
                    "Do đó chương trình in ra 23 và 2."
                ),
            },
        ],
        "solution": (
            "# Số có ít nhất 2 chữ số 0 tận cùng là bội của 100; có đúng 1 chữ số 0 là bội 10 trừ bội 100\n"
            "n = int(input())\n"
            "boi_muoi = n // 10\n"
            "tu_hai_khong = n // 100\n"
            "dung_mot_khong = boi_muoi - tu_hai_khong\n"
            "print(dung_mot_khong, tu_hai_khong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("9", 1),
            ("10", 1),
            ("120", 1),
            ("250", 1),
            ("99999", 2),
            ("1000000", 2),
            ("987654321", 2),
            ("12345678900", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },

    # 13. DS031
    {
        "id": "DS031",
        "title": "Tổng dãy số hình ngũ giác",
        "filename": "TONGNGUGIAC.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ thủ công ở Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "nhóm của bạn Hoài An xếp các viên sỏi trắng nhặt từ bãi biển "
            "Non Nước thành chuỗi mô hình hình ngũ giác đều lớn dần. Mô hình "
            "thứ k cần đúng k * (3 * k - 1) / 2 viên sỏi, cụ thể các mô hình "
            "đầu tiên lần lượt dùng 1, 5, 12, 22 viên sỏi. Để trưng bày trọn "
            "bộ N mô hình liên tiếp từ thứ 1 đến thứ N, Hoài An cần chuẩn bị "
            "tổng cộng bao nhiêu viên sỏi?"
        ),
        "requirement": (
            "Dãy số hình ngũ giác có số hạng thứ k được xác định bởi công "
            "thức P_k = k * (3 * k - 1) / 2 (với k >= 1). Cho số nguyên dương "
            "N, hãy tính tổng N số hạng đầu tiên của dãy số này."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra tổng N số hạng đầu tiên của dãy số hình ngũ giác.",
        "constraints": "1 <= N <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Ba số hạng đầu của dãy hình ngũ giác lần lượt là 1, 5 và 12. "
                    "Cộng ba giá trị này lại ta được 1 + 5 + 12 = 18. "
                    "Do đó tổng cần tìm bằng 18."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Năm số hạng đầu tiên của dãy là 1, 5, 12, 22 và 35. "
                    "Tính tổng lần lượt ta có 1 + 5 + 12 + 22 + 35 = 75. "
                    "Bởi vậy chương trình in ra 75."
                ),
            },
        ],
        "solution": (
            "# Tính từng số hạng P_k = k * (3*k - 1) // 2 và cộng dồn từ 1 đến N\n"
            "n = int(input())\n"
            "tong = 0\n"
            "for k in range(1, n + 1):\n"
            "    so_hang = k * (3 * k - 1) // 2\n"
            "    tong += so_hang\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("5", 1),
            ("100", 1),
            ("250", 2),
            ("1000", 2),
            ("2500", 2),
            ("5000", 2),
            ("9999", 2),
            ("10000", 2),
        ],
    },

    # 14. DS032
    {
        "id": "DS032",
        "title": "Phần dư hai số hạng dãy Lucas",
        "filename": "DAYLUCAS1000.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Ở góc sáng tạo Toán học Trường Tiểu học Huỳnh Ngọc Huệ, phường Ngũ Hành "
            "Sơn, thầy giáo treo một tấm bảng giới thiệu dãy số Lucas nổi "
            "tiếng bắt đầu bằng hai số 2 và 1, còn mỗi số tiếp theo bằng "
            "tổng hai số đứng ngay trước nó. Vì giá trị của dãy tăng rất "
            "nhanh nên màn hình LED của lớp chỉ hiển thị phần dư khi chia cho "
            "1000 của số hạng thứ N cùng số hạng đứng liền trước nó. Bạn Anh "
            "Thư cần lập trình tính chính xác hai con số hiển thị trên màn hình."
        ),
        "requirement": (
            "Cho dãy Lucas xác định bởi L_1 = 2, L_2 = 1 và L_k = L_{k-1} + "
            "L_{k-2} với mọi k >= 3. Với số nguyên dương N cho trước, hãy "
            "tìm phần dư của L_N và phần dư của L_{N-1} khi chia cho 1000."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi dấu cách, lần "
            "lượt là L_N chia lấy dư 1000 và L_{N-1} chia lấy dư 1000."
        ),
        "constraints": "2 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Năm số hạng đầu của dãy Lucas là L_1 = 2, L_2 = 1, L_3 = 3, L_4 = 4 và L_5 = 7. "
                    "Khi chia cho 1000, số dư của L_5 là 7 và số dư của L_4 là 4. "
                    "Do đó hai số cần in lần lượt là 7 và 4."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Tiếp tục cộng hai số liền trước, ta có L_6 = 11, L_7 = 18, L_8 = 29, L_9 = 47 và L_10 = 76. "
                    "Lấy phần dư khi chia cho 1000 của L_10 và L_9 ta nhận được 76 và 47. "
                    "Vậy chương trình in ra 76 47."
                ),
            },
        ],
        "solution": (
            "# Tính lần lượt các số hạng dãy Lucas theo modulo 1000\n"
            "n = int(input())\n"
            "truoc = 2\n"
            "hien = 1\n"
            "for i in range(3, n + 1):\n"
            "    tiep = (truoc + hien) % 1000\n"
            "    truoc = hien\n"
            "    hien = tiep\n"
            "print(hien, truoc)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("5", 1),
            ("10", 1),
            ("100", 1),
            ("1000", 2),
            ("5000", 2),
            ("12345", 2),
            ("50000", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },

    # 15. DS033
    {
        "id": "DS033",
        "title": "Số hạng thứ N của dãy tự sinh",
        "filename": "DAYTUSINH.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều thứ Năm, tại phòng máy Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Thanh Khê, các bạn học sinh lớp 5B lập trình mô phỏng một "
            "dãy số tự lớn dần theo quy tắc thú vị. Số đầu tiên của dãy là X, "
            "và mỗi số tiếp theo luôn được tạo bằng cách lấy số đứng ngay "
            "trước cộng thêm tổng các chữ số của chính số đó. Bạn Đức Anh "
            "muốn kiểm tra xem sau khi xây dựng đến vị trí thứ N thì con số "
            "xuất hiện trên màn hình là bao nhiêu."
        ),
        "requirement": (
            "Cho hai số nguyên dương X và N. Xây dựng dãy số bắt đầu từ "
            "a_1 = X, với mọi k >= 1 ta có a_{k+1} = a_k + tổng các chữ số "
            "của a_k. Hãy tìm giá trị của số hạng a_N."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương X và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là giá trị của số hạng thứ N.",
        "constraints": "1 <= X <= 10^5; 1 <= N <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= X <= 1 000; 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= X <= 10^5; 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "12 4",
                "explanation": (
                    "Bắt đầu từ a_1 = 12, tổng chữ số là 1 + 2 = 3 nên a_2 = 12 + 3 = 15. "
                    "Tiếp theo a_3 = 15 + (1 + 5) = 21 và a_4 = 21 + (2 + 1) = 24. "
                    "Vậy số hạng thứ 4 của dãy bằng 24."
                ),
            },
            {
                "input": "5 5",
                "explanation": (
                    "Xuất phát từ a_1 = 5, ta lần lượt tính a_2 = 5 + 5 = 10 và a_3 = 10 + 1 = 11. "
                    "Hai bước tiếp theo cho a_4 = 11 + 2 = 13 và a_5 = 13 + 4 = 17. "
                    "Do đó số hạng thứ 5 là 17."
                ),
            },
        ],
        "solution": (
            "# Lặp N - 1 lần, mỗi lần cộng thêm tổng các chữ số của số hiện tại\n"
            "x, n = map(int, input().split())\n"
            "hien = x\n"
            "for i in range(n - 1):\n"
            "    tam = hien\n"
            "    tong_cs = 0\n"
            "    while tam > 0:\n"
            "        tong_cs += tam % 10\n"
            "        tam //= 10\n"
            "    hien += tong_cs\n"
            "print(hien)"
        ),
        "starterCode": (
            "x, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1", 1),
            ("12 4", 1),
            ("5 5", 1),
            ("999 500", 1),
            ("100 2000", 2),
            ("12345 1000", 2),
            ("50000 5000", 2),
            ("77777 8888", 2),
            ("99999 9999", 2),
            ("100000 10000", 2),
        ],
    },

    # 16. DS034
    {
        "id": "DS034",
        "title": "Biểu diễn tổng các số liên tiếp",
        "filename": "TONGLIENTIEP.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Tại hội thi xếp mô hình bậc thang bằng khối gỗ ở Trường Tiểu học "
            "Trần Văn Ơn, phường Hải Châu, mỗi đội được phát đúng N khối gỗ nhỏ "
            "giống hệt nhau. Để chiếc cầu thang nhìn đẹp mắt, đội thi phải "
            "xếp ít nhất hai bậc, sao cho mỗi bậc cao hơn bậc liền trước đúng "
            "một khối gỗ và dùng hết toàn bộ N khối gỗ đó. Bạn Gia Khánh muốn "
            "kiểm tra trước xem với số lượng N khối gỗ được giao có thể xếp "
            "được mô hình đúng yêu cầu hay không."
        ),
        "requirement": (
            "Cho số nguyên dương N, kiểm tra xem có thể viết N thành tổng của "
            "ít nhất hai số nguyên dương liên tiếp hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra YES nếu N biểu diễn được như yêu cầu, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "9",
                "explanation": (
                    "Số 9 có thể tách thành tổng hai số nguyên dương liên tiếp 4 + 5 = 9 (hoặc 2 + 3 + 4 = 9). "
                    "Vì tồn tại ít nhất một cách biểu diễn hợp lệ nên 9 thỏa mãn điều kiện bài toán. "
                    "Do đó chương trình in ra YES."
                ),
            },
            {
                "input": "8",
                "explanation": (
                    "Thử mọi độ dài từ hai số liên tiếp trở lên: 3 + 4 = 7 nhỏ hơn 8 còn 4 + 5 = 9 lại lớn hơn 8. "
                    "Với ba số liên tiếp thì 1 + 2 + 3 = 6 và 2 + 3 + 4 = 9 cũng không bằng 8. "
                    "Không có cách tách nào phù hợp nên chương trình in NO."
                ),
            },
        ],
        "solution": (
            "# Thử độ dài k >= 2 của dãy liên tiếp: tổng k số đầu từ a là k*a + k*(k-1)//2 = N\n"
            "n = int(input())\n"
            "co_the = False\n"
            "k = 2\n"
            "while k * (k + 1) // 2 <= n:\n"
            "    con_lai = n - k * (k - 1) // 2\n"
            "    if con_lai % k == 0:\n"
            "        co_the = True\n"
            "        break\n"
            "    k += 1\n"
            "if co_the:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("8", 1),
            ("9", 1),
            ("1024", 2),
            ("1025", 2),
            ("65536", 2),
            ("524288", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 17. DS035
    {
        "id": "DS035",
        "title": "Dãy số gấp đôi rồi cộng một",
        "filename": "GAPDOICONGMOT.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong phòng thí nghiệm Tin học Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Thanh Khê, nhóm em yêu lập trình thiết kế trò chơi nuôi cấy "
            "hạt giống ảo trên máy tính. Lúc ban đầu chậu cây có A hạt giống; "
            "sau mỗi ngày, số hạt giống mới luôn bằng gấp đôi số hạt ngày hôm "
            "trước rồi cộng thêm 1 hạt thưởng. Vì sau N ngày số hạt có thể "
            "rất khổng lồ, bạn Quang Vinh chỉ cần tìm phần dư của số hạt ngày "
            "thứ N khi chia cho 1000000007."
        ),
        "requirement": (
            "Cho dãy số bắt đầu từ x_0 = A, với mọi k >= 0 ta có "
            "x_{k+1} = 2 * x_k + 1. Hãy tìm phần dư của x_N khi chia cho "
            "1000000007."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra phần dư của x_N khi chia cho 1000000007.",
        "constraints": "1 <= A <= 10^9; 1 <= N <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= 1 000; 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= A <= 10^9; 1 <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "3 2",
                "explanation": (
                    "Bắt đầu từ x_0 = 3, sau ngày thứ nhất ta có x_1 = 2 x 3 + 1 = 7. "
                    "Sang ngày thứ hai ta tính được x_2 = 2 x 7 + 1 = 15. "
                    "Phần dư của 15 khi chia cho 1000000007 vẫn là 15."
                ),
            },
            {
                "input": "5 3",
                "explanation": (
                    "Với x_0 = 5, lần lượt qua ba ngày ta nhận được x_1 = 11, x_2 = 23 và x_3 = 47. "
                    "Vì 47 nhỏ hơn 1000000007 nên số dư cần tìm chính bằng 47. "
                    "Do đó chương trình in ra 47."
                ),
            },
        ],
        "solution": (
            "# Nhận xét x_N = (A + 1) * 2^N - 1, dùng lũy thừa nhị phân tính 2^N mod 1000000007\n"
            "a, n = map(int, input().split())\n"
            "mod = 1000000007\n"
            "luy_thua = 1\n"
            "co_so = 2\n"
            "mu = n\n"
            "while mu > 0:\n"
            "    if mu % 2 == 1:\n"
            "        luy_thua = (luy_thua * co_so) % mod\n"
            "    co_so = (co_so * co_so) % mod\n"
            "    mu //= 2\n"
            "kq = ((a + 1) * luy_thua - 1) % mod\n"
            "print(kq)"
        ),
        "starterCode": (
            "a, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1", 1),
            ("3 2", 1),
            ("5 3", 1),
            ("100 1000", 1),
            ("12345 100000", 2),
            ("999999999 50", 2),
            ("1000000000 1000000000", 2),
            ("42 1000000000000", 2),
            ("987654321 50000000000000", 2),
            ("1000000000 100000000000000", 2),
        ],
    },

    # 18. DS036
    {
        "id": "DS036",
        "title": "Tổng số quá bán và số cấp dưới",
        "filename": "QUABANCAPDUOI.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đội tuyển Tin học trẻ xã Hòa Vang vừa tổ chức buổi giao lưu "
            "giải toán tại Trường Tiểu học Huỳnh Ngọc Huệ với hai khái niệm mới "
            "rất thú vị. Với mỗi số nguyên dương X, số quá bán là số tự nhiên "
            "nhỏ nhất có hai lần giá trị không nhỏ hơn X, còn số cấp dưới là "
            "số tự nhiên lớn nhất có bình phương nhỏ hơn hẳn X. Bạn Bảo Trâm "
            "cần tính tổng hai đại lượng: tổng các số quá bán của mọi số "
            "nguyên dương nhỏ hơn N cộng với tổng các số cấp dưới của mọi số "
            "nguyên dương nhỏ hơn M."
        ),
        "requirement": (
            "Với mỗi số nguyên dương X, gọi a(X) là số tự nhiên nhỏ nhất sao "
            "cho 2 * a(X) >= X và b(X) là số tự nhiên lớn nhất sao cho "
            "b(X) * b(X) < X. Cho hai số nguyên dương N và M, hãy tính tổng "
            "u + v, trong đó u là tổng a(X) với 1 <= X < N và v là tổng b(X) "
            "với 1 <= X < M."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và M cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là giá trị tổng u + v.",
        "constraints": "2 <= N, M <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N, M <= 1 000.",
            "Subtest 2 (60%): 2 <= N, M <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 6",
                "explanation": (
                    "Với N = 5, các số nguyên dương nhỏ hơn 5 là 1, 2, 3, 4 có số quá bán lần lượt là 1, 1, 2, 2 nên u = 6. "
                    "Với M = 6, các số 1, 2, 3, 4, 5 có số cấp dưới lần lượt là 0, 1, 1, 1, 2 nên v = 5. "
                    "Tổng cần tìm bằng u + v = 6 + 5 = 11."
                ),
            },
            {
                "input": "7 10",
                "explanation": (
                    "Các số từ 1 đến 6 có số quá bán lần lượt là 1, 1, 2, 2, 3, 3 nên tổng u = 12. "
                    "Các số từ 1 đến 9 có số cấp dưới gồm một số 0, ba số 1 và năm số 2 nên tổng v = 0 + 3 + 10 = 13. "
                    "Cộng hai tổng lại ta được 12 + 13 = 25."
                ),
            },
        ],
        "solution": (
            "# Tính u theo công thức O(1) và gom nhóm các đoạn cùng giá trị b theo căn bậc hai của M\n"
            "n, m = map(int, input().split())\n"
            "k = n - 1\n"
            "cap = k // 2\n"
            "u = cap * (cap + 1)\n"
            "if k % 2 == 1:\n"
            "    u += cap + 1\n"
            "v = 0\n"
            "b = 1\n"
            "gioi_han = m - 1\n"
            "while b * b + 1 <= gioi_han:\n"
            "    trai = b * b + 1\n"
            "    phai = (b + 1) * (b + 1)\n"
            "    if phai > gioi_han:\n"
            "        phai = gioi_han\n"
            "    v += b * (phai - trai + 1)\n"
            "    b += 1\n"
            "print(u + v)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 2", 1),
            ("5 6", 1),
            ("7 10", 1),
            ("1000 1000", 1),
            ("50000 10000", 2),
            ("1000000 1000000", 2),
            ("12345678 87654321", 2),
            ("500000000 250000000", 2),
            ("999999999 999999999", 2),
            ("1000000000 1000000000", 2),
        ],
    },

    # 19. CK031
    {
        "id": "CK031",
        "title": "Tra cứu con giáp theo năm",
        "filename": "MUOIHAICONGIAP.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong tiết hoạt động trải nghiệm tìm hiểu Tết cổ truyền tại "
            "Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, cô giáo giới thiệu "
            "vòng xoay mười hai con giáp lặp đều đặn sau mỗi chu kỳ mười hai "
            "năm. Biết năm 2020 ứng với con giáp CHUOT và tiếp nối theo đúng "
            "thứ tự CHUOT, TRAU, HO, MEO, RONG, RAN, NGUA, DE, KHI, GA, CHO, "
            "HEO. Bạn Thiên Ân muốn viết công cụ tra nhanh tên con giáp của "
            "một năm Y bất kỳ."
        ),
        "requirement": (
            "Cho số nguyên dương Y là một năm dương lịch. Biết năm 2020 là "
            "năm CHUOT và mười hai con giáp lặp theo thứ tự: CHUOT, TRAU, "
            "HO, MEO, RONG, RAN, NGUA, DE, KHI, GA, CHO, HEO. Hãy in ra tên "
            "con giáp (viết hoa không dấu) của năm Y."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương Y.",
        "outputDesc": "In ra tên con giáp viết hoa không dấu tương ứng với năm Y.",
        "constraints": "1900 <= Y <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1900 <= Y <= 2 100.",
            "Subtest 2 (60%): 1900 <= Y <= 10^6.",
        ],
        "examples": [
            {
                "input": "2024",
                "explanation": (
                    "Năm 2024 cách năm mốc 2020 đúng 4 năm. "
                    "Đếm tiếp 4 bước từ CHUOT qua TRAU, HO, MEO sẽ đến RONG. "
                    "Vì thế năm 2024 ứng với con giáp RONG."
                ),
            },
            {
                "input": "2026",
                "explanation": (
                    "Hiệu 2026 - 2020 bằng 6, chia cho 12 vẫn dư 6. "
                    "Tính từ vị trí 0 là CHUOT, vị trí thứ 6 trong vòng mười hai con giáp là NGUA. "
                    "Do đó chương trình in ra NGUA."
                ),
            },
        ],
        "solution": (
            "# Dùng từ điển ánh xạ số dư (Y - 2020) % 12 sang tên 12 con giáp\n"
            "y = int(input())\n"
            "con_giap = {\n"
            "    0: \"CHUOT\", 1: \"TRAU\", 2: \"HO\", 3: \"MEO\",\n"
            "    4: \"RONG\", 5: \"RAN\", 6: \"NGUA\", 7: \"DE\",\n"
            "    8: \"KHI\", 9: \"GA\", 10: \"CHO\", 11: \"HEO\"\n"
            "}\n"
            "chi_so = (y - 2020) % 12\n"
            "print(con_giap[chi_so])"
        ),
        "starterCode": (
            "y = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1900", 1),
            ("2020", 1),
            ("2024", 1),
            ("2026", 1),
            ("2031", 2),
            ("2500", 2),
            ("10000", 2),
            ("123456", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 20. CK032
    {
        "id": "CK032",
        "title": "Tổng dung lượng phát sóng chu kỳ ba giây",
        "filename": "PHATSONGBAGIAY.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên đỉnh bán đảo Sơn Trà, một trạm đo thời tiết gửi dữ liệu về "
            "trung tâm theo nhịp ba giây lặp lại đều đặn. Cụ thể, ở giây thứ "
            "nhất của mỗi chu kỳ trạm truyền A byte nhiệt độ, giây thứ hai "
            "truyền B byte độ ẩm, còn giây thứ ba truyền C byte tốc độ gió. "
            "Trong buổi tham quan thực tế cùng Trường Tiểu học Huỳnh Ngọc Huệ, bạn "
            "Hữu Nghĩa muốn tính tổng dung lượng dữ liệu trạm đã phát đi sau "
            "N giây đầu tiên."
        ),
        "requirement": (
            "Cho bốn số nguyên dương N, A, B, C. Trong N giây đầu tiên (đánh "
            "số từ 1 đến N), giây chia 3 dư 1 gửi A byte, giây chia 3 dư 2 "
            "gửi B byte và giây chia hết cho 3 gửi C byte. Hãy tính tổng số "
            "byte đã gửi."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương N, A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra tổng số byte đã gửi trong N giây đầu tiên.",
        "constraints": "1 <= N <= 10^6; 1 <= A, B, C <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 1 <= A, B, C <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^6; 1 <= A, B, C <= 10^4.",
        ],
        "examples": [
            {
                "input": "5 10 20 30",
                "explanation": (
                    "Trong 5 giây đầu có 1 chu kỳ trọn vẹn gồm 3 giây (tổng 10 + 20 + 30 = 60 byte) và dư 2 giây. "
                    "Hai giây lẻ tiếp theo là giây 4 gửi 10 byte và giây 5 gửi 20 byte. "
                    "Tổng dung lượng truyền đi bằng 60 + 10 + 20 = 90 byte."
                ),
            },
            {
                "input": "7 4 5 6",
                "explanation": (
                    "Bảy giây đầu tạo thành 2 chu kỳ đầy đủ cùng 1 giây dư ở cuối. "
                    "Mỗi chu kỳ phát 4 + 5 + 6 = 15 byte, nên 2 chu kỳ phát 30 byte và giây thứ 7 phát thêm 4 byte. "
                    "Cộng lại thu được tổng bằng 34 byte."
                ),
            },
        ],
        "solution": (
            "# Tách N giây thành số chu kỳ trọn vẹn (N // 3) và phần dư (N % 3)\n"
            "n, a, b, c = map(int, input().split())\n"
            "vong = n // 3\n"
            "du = n % 3\n"
            "tong = vong * (a + b + c)\n"
            "if du == 1:\n"
            "    tong += a\n"
            "elif du == 2:\n"
            "    tong += a + b\n"
            "print(tong)"
        ),
        "starterCode": (
            "n, a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 10 20 30", 1),
            ("5 10 20 30", 1),
            ("7 4 5 6", 1),
            ("999 50 60 70", 1),
            ("1000 100 200 300", 2),
            ("12345 111 222 333", 2),
            ("500000 1000 2000 3000", 2),
            ("999998 4321 5678 9012", 2),
            ("999999 9999 9999 9999", 2),
            ("1000000 10000 10000 10000", 2),
        ],
    },

    # 21. CK033
    {
        "id": "CK033",
        "title": "Chu kỳ số dư lũy thừa của hai",
        "filename": "CHUKYLUYTHUA2.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại buổi giao lưu câu lạc bộ Tin học Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Thanh Khê, các bạn học sinh viết ra bảng dãy số dư khi chia "
            "lần lượt các lũy thừa của hai (1, 2, 4, 8, 16) cho một số lẻ M lớn hơn hoặc "
            "bằng 3. Dãy số dư này luôn lặp lại tuần hoàn bắt đầu từ giá trị "
            "1 ngay khi gặp lại phần dư 1 lần tiếp theo. Bạn Gia Hưng muốn "
            "tìm độ dài chu kỳ K nhỏ nhất cùng tổng tất cả các số dư nằm "
            "trong một chu kỳ đầu tiên."
        ),
        "requirement": (
            "Cho số nguyên dương lẻ M (M >= 3). Tìm số nguyên dương K nhỏ "
            "nhất sao cho 2^K chia M dư 1, đồng thời tính tổng các số dư "
            "(2^0 mod M) + (2^1 mod M) + ... + (2^(K-1) mod M)."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương lẻ M.",
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi dấu cách: số đầu "
            "là độ dài chu kỳ K, số sau là tổng các phần dư trong chu kỳ đó."
        ),
        "constraints": "3 <= M <= 10^5; M là số lẻ.",
        "subtests": [
            "Subtest 1 (40%): 3 <= M <= 1 000; M là số lẻ.",
            "Subtest 2 (60%): 3 <= M <= 10^5; M là số lẻ.",
        ],
        "examples": [
            {
                "input": "7",
                "explanation": (
                    "Các số dư liên tiếp của lũy thừa 2 khi chia cho 7 là 1, 2, 4 rồi 8 chia 7 lại dư 1. "
                    "Vậy chu kỳ ngắn nhất có độ dài K = 3 gồm ba số dư 1, 2 và 4. "
                    "Tổng các số dư trong chu kỳ là 1 + 2 + 4 = 7 nên chương trình in 3 7."
                ),
            },
            {
                "input": "9",
                "explanation": (
                    "Chia dần các lũy thừa của 2 cho 9 ta thu được dãy số dư 1, 2, 4, 8, 7, 5 rồi quay về 1 ở bước thứ sáu. "
                    "Do đó độ dài chu kỳ K = 6. "
                    "Cộng sáu phần dư này lại cho tổng 1 + 2 + 4 + 8 + 7 + 5 = 27."
                ),
            },
        ],
        "solution": (
            "# Nhân đôi liên tiếp theo modulo M cho đến khi quay lại số dư 1\n"
            "m = int(input())\n"
            "hien = 1\n"
            "k = 0\n"
            "tong = 0\n"
            "while True:\n"
            "    tong += hien\n"
            "    k += 1\n"
            "    hien = (hien * 2) % m\n"
            "    if hien == 1:\n"
            "        break\n"
            "print(k, tong)"
        ),
        "starterCode": (
            "m = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("7", 1),
            ("9", 1),
            ("997", 1),
            ("1001", 2),
            ("4095", 2),
            ("50001", 2),
            ("65535", 2),
            ("99991", 2),
            ("99999", 2),
        ],
    },

    # 22. CK034
    {
        "id": "CK034",
        "title": "Số lượt quay cabin vòng đu quay",
        "filename": "DUQUAYCABIN.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tối cuối tuần, gia đình bạn Minh Châu lớp 4A Trường Tiểu học "
            "Nguyễn Văn Trỗi đến vui chơi tại vòng đu quay mặt trời ở Công "
            "viên Châu Á, Đà Nẵng. Vòng đu quay gồm N cabin đánh số tròn từ "
            "1 đến N, hiện cabin số 1 đang dừng ngay cổng đón khách. Do chế "
            "độ kiểm tra kỹ thuật, mỗi lượt bấm nút vòng quay lại dịch tiến "
            "đúng K cabin theo chiều kim đồng hồ. Minh Châu muốn biết cần ít "
            "nhất bao nhiêu lượt bấm nút để cabin yêu thích mang số T về đúng "
            "cổng đón khách."
        ),
        "requirement": (
            "Trên vòng tròn có N cabin đánh số từ 1 đến N, ban đầu cabin 1 "
            "đang ở cổng đón khách. Mỗi lượt quay sẽ đưa cabin đứng cách đó "
            "K vị trí theo chiều tăng dần về cổng đón khách (sau N quay lại "
            "1). Tìm số lượt quay ít nhất để cabin số T về đúng cổng đón khách."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương N, K, T cách nhau bởi dấu cách.",
        "outputDesc": "In ra số lượt quay ít nhất cần thực hiện.",
        "constraints": "2 <= N <= 10^5; 1 <= K <= 10^5; 1 <= T <= N; dữ liệu luôn đảm bảo cabin T có thể về được cổng.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000; 1 <= K <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "8 3 2",
                "explanation": (
                    "Xuất phát ở cabin 1 trên vòng 8 cabin với bước nhảy 3, sau lượt 1 tới cabin 4. "
                    "Sau lượt 2 tới cabin 7 và sau lượt 3 tiến thêm 3 cabin vòng qua 8 để tới đúng cabin 2. "
                    "Như vậy cần ít nhất 3 lượt quay."
                ),
            },
            {
                "input": "10 3 3",
                "explanation": (
                    "Trên vòng 10 cabin, lần lượt qua các lượt quay từ cabin 1 ta đi tới 4, 7, 10 rồi 3. "
                    "Cabin mục tiêu số 3 đến cổng đón khách ngay ở lượt quay thứ tư. "
                    "Do đó kết quả cần tìm bằng 4."
                ),
            },
        ],
        "solution": (
            "# Mô phỏng từng lượt tiến K cabin trên vòng tròn tối đa N lượt\n"
            "n, k, t = map(int, input().split())\n"
            "vi_tri = 1\n"
            "buoc = 0\n"
            "while vi_tri != t and buoc <= n:\n"
            "    vi_tri = (vi_tri - 1 + k) % n + 1\n"
            "    buoc += 1\n"
            "print(buoc)"
        ),
        "starterCode": (
            "n, k, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 1 2", 1),
            ("8 3 2", 1),
            ("10 3 3", 1),
            ("100 6 49", 1),
            ("1000 7 1", 2),
            ("5000 13 3214", 2),
            ("12345 100 12341", 2),
            ("50000 250 49751", 2),
            ("99991 317 54321", 2),
            ("100000 99999 2", 2),
        ],
    },

    # 23. CK035
    {
        "id": "CK035",
        "title": "Kiểm tra xâu lặp chu kỳ",
        "filename": "XAULAPCHUKY.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Để trang trí sân khấu lễ bế giảng năm học tại Trường Tiểu học "
            "Hoàng Diệu, phường Hải Châu, lớp 5A đặt in một dải băng rôn gồm "
            "chuỗi ký tự in hoa S. Cô chủ nhiệm yêu cầu họa tiết trên băng "
            "rôn phải có tính lặp đều, tức là toàn bộ chuỗi S phải được ghép "
            "bởi ít nhất hai bản sao liên tiếp của cùng một đoạn họa tiết ngắn "
            "hơn. Bạn Thảo Nhi vừa nhận mẫu in thử từ nhà in. Hãy giúp Thảo "
            "Nhi kiểm tra xem mẫu băng rôn này có đạt yêu cầu hay không."
        ),
        "requirement": (
            "Cho xâu ký tự S có độ dài N. Kiểm tra xem S có thể được tạo "
            "thành bằng cách lặp lại liên tiếp ít nhất hai lần một xâu con "
            "thực sự (có độ dài nhỏ hơn N) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu ký tự S gồm các chữ cái in hoa không khoảng trắng.",
        "outputDesc": "In ra YES nếu S là xâu lặp chu kỳ, ngược lại in ra NO.",
        "constraints": "1 <= độ dài S <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= độ dài S <= 200.",
            "Subtest 2 (60%): 1 <= độ dài S <= 10^4.",
        ],
        "examples": [
            {
                "input": "ABCABCABC",
                "explanation": (
                    "Xâu ABCABCABC có độ dài 9 và gồm đúng ba đoạn ABC ghép nối liên tiếp nhau. "
                    "Vì đoạn ABC ngắn hơn độ dài xâu và được lặp lại 3 lần nên xâu thỏa mãn yêu cầu. "
                    "Do đó chương trình in YES."
                ),
            },
            {
                "input": "ABABAC",
                "explanation": (
                    "Xâu ABABAC có độ dài 6, các độ dài chu kỳ khả dĩ nhỏ hơn 6 chỉ có thể là 1, 2 hoặc 3. "
                    "Lặp đoạn A, đoạn AB hay đoạn ABA đều không tạo thành ABABAC do ký tự cuối là C. "
                    "Vì thế chương trình in NO."
                ),
            },
        ],
        "solution": (
            "# Thử mọi ước d của độ dài N (1 <= d <= N // 2) để kiểm tra lặp đoạn đầu độ dài d\n"
            "s = input().strip()\n"
            "n = len(s)\n"
            "lap_duoc = False\n"
            "for d in range(1, n // 2 + 1):\n"
            "    if n % d == 0:\n"
            "        if s[:d] * (n // d) == s:\n"
            "            lap_duoc = True\n"
            "            break\n"
            "if lap_duoc:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("A", 1),
            ("AA", 1),
            ("ABCABCABC", 1),
            ("ABABAC", 1),
            ("DANANG" * 50, 2),
            ("SONG" * 250 + "X", 2),
            ("A" * 5000, 2),
            ("ABCD" * 1250 + "ABCE", 2),
            ("TINHOCTRE" * 1000, 2),
            ("XY" * 5000, 2),
        ],
    },

    # 24. CK036
    {
        "id": "CK036",
        "title": "Đếm số lần hiện số trên hộp hai chữ số",
        "filename": "DONGHOHAICHUSO.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong bảo tàng Đà Nẵng trên đường Trần Phú, có một hộp đếm điện "
            "tử nhỏ chỉ hiển thị hai chữ số cuối từ 00 đến 99. Ban đầu màn "
            "hình đang hiển thị số S; sau mỗi lượt bấm nút tự động, giá trị "
            "trên hộp tăng thêm K đơn vị và chỉ giữ lại hai chữ số cuối. "
            "Bạn Gia Minh Trường Tiểu học Huỳnh Ngọc Huệ muốn biết trong suốt "
            "N lượt bấm liên tiếp, kể từ lượt thứ 1 đến lượt thứ N, màn hình "
            "sẽ hiển thị đúng con số may mắn X bao nhiêu lần."
        ),
        "requirement": (
            "Cho bốn số nguyên S, K, N, X. Bắt đầu từ trạng thái S (0 <= S "
            "<= 99), ở mỗi bước cộng thêm K rồi lấy phần dư khi chia cho 100. "
            "Hãy đếm xem trong N bước đầu tiên (từ bước 1 đến bước N) có bao "
            "nhiêu bước kết quả bằng đúng X."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên S, K, N, X cách nhau bởi dấu cách.",
        "outputDesc": "In ra số lần màn hình hiển thị đúng số X trong N bước.",
        "constraints": "0 <= S, X <= 99; 1 <= K <= 10^6; 1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 0 <= S, X <= 99; 1 <= K <= 1 000; 1 <= N <= 10^5.",
            "Subtest 2 (60%): 0 <= S, X <= 99; 1 <= K <= 10^6; 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "10 25 10 60",
                "explanation": (
                    "Bắt đầu từ 10 và mỗi bước cộng 25 lấy dư 100, các số hiện ra lần lượt là 35, 60, 85, 10 rồi lặp lại. "
                    "Trong 10 bước đầu, dãy hiển thị là 35, 60, 85, 10, 35, 60, 85, 10, 35, 60. "
                    "Số 60 xuất hiện đúng 3 lần ở các bước 2, 6 và 10."
                ),
            },
            {
                "input": "5 30 45 35",
                "explanation": (
                    "Từ số 5 cộng 30 mỗi bước tạo thành chu kỳ 10 số: 35, 65, 95, 25, 55, 85, 15, 45, 75, 5. "
                    "Trong 45 bước có 4 chu kỳ đầy đủ cùng 5 bước dư đầu tiên là 35, 65, 95, 25, 55. "
                    "Số 35 xuất hiện 1 lần mỗi chu kỳ và 1 lần ở phần dư, tổng cộng là 5 lần."
                ),
            },
        ],
        "solution": (
            "# Dò chu kỳ trạng thái từ bước 1 (dài tối đa 100) rồi nhân số chu kỳ nguyên cộng phần dư\n"
            "s, k, n, x = map(int, input().split())\n"
            "dau = (s + k) % 100\n"
            "chu_ky = [dau]\n"
            "hien = (dau + k) % 100\n"
            "while hien != dau:\n"
            "    chu_ky.append(hien)\n"
            "    hien = (hien + k) % 100\n"
            "p = len(chu_ky)\n"
            "vong = n // p\n"
            "du = n % p\n"
            "dem_vong = 0\n"
            "dem_du = 0\n"
            "for i in range(p):\n"
            "    if chu_ky[i] == x:\n"
            "        dem_vong += 1\n"
            "        if i < du:\n"
            "            dem_du += 1\n"
            "print(vong * dem_vong + dem_du)"
        ),
        "starterCode": (
            "s, k, n, x = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 25 10 60", 1),
            ("5 30 45 35", 1),
            ("0 2 100 1", 1),
            ("99 100 500 99", 1),
            ("12 7 1000000 45", 2),
            ("0 1 1000000000 0", 2),
            ("50 37 12345678901 13", 2),
            ("88 125 99999999999 13", 2),
            ("7 999999 500000000000 7", 2),
            ("0 1 1000000000000 99", 2),
        ],
    },

    # 25. CK037
    {
        "id": "CK037",
        "title": "Hai bóng đèn nhấp nháy tuần hoàn",
        "filename": "HAIDENTUANHOAN.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trên cầu Trần Thị Lý vào buổi tối, hai dải đèn trang trí màu "
            "xanh và vàng cùng khởi động tại giây thứ 0 theo nhịp bật tắt "
            "riêng biệt. Dải đèn thứ nhất sáng liên tiếp A1 giây rồi tắt B1 "
            "giây, sau đó lặp lại; dải đèn thứ hai sáng liên tiếp A2 giây rồi "
            "tắt B2 giây và cũng lặp lại mãi. Bạn Mỹ Duyên Trường Tiểu học "
            "Hải Vân muốn biết trong T giây đầu tiên có bao nhiêu giây cả hai "
            "dải đèn cùng sáng và bao nhiêu giây chỉ đúng một dải đèn sáng."
        ),
        "requirement": (
            "Hai dải đèn cùng bắt đầu chu kỳ tại giây 0: đèn 1 sáng A1 giây "
            "rồi tắt B1 giây; đèn 2 sáng A2 giây rồi tắt B2 giây. Xét T giây "
            "đầu tiên (từ giây 0 đến giây T - 1), hãy tính số giây cả hai đèn "
            "cùng sáng và số giây chỉ có đúng một đèn sáng."
        ),
        "inputDesc": (
            "Gồm ba dòng: dòng 1 ghi A1 và B1, dòng 2 ghi A2 và B2, dòng 3 "
            "ghi số nguyên dương T."
        ),
        "outputDesc": (
            "Gồm hai dòng: dòng đầu ghi số giây cả hai đèn cùng sáng, dòng "
            "thứ hai ghi số giây chỉ có đúng một đèn sáng."
        ),
        "constraints": "1 <= A1, B1, A2, B2; A1 + B1 <= 500; A2 + B2 <= 500; 1 <= T <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): A1 + B1 <= 100; A2 + B2 <= 100; 1 <= T <= 10^5.",
            "Subtest 2 (60%): A1 + B1 <= 500; A2 + B2 <= 500; 1 <= T <= 10^12.",
        ],
        "examples": [
            {
                "input": "2 2\n3 1\n10",
                "explanation": (
                    "Cả hai đèn đều có chu kỳ 4 giây: trong các giây 0, 1, 2, 3 đèn một sáng ở giây 0, 1 còn đèn hai sáng ở giây 0, 1, 2. "
                    "Mỗi chu kỳ có 2 giây cả hai cùng sáng (giây 0, 1) và 1 giây chỉ một đèn sáng (giây 2). "
                    "Trong 10 giây gồm 2 chu kỳ và 2 giây dư (0, 1), cả hai cùng sáng 6 giây và chỉ một đèn sáng 2 giây."
                ),
            },
            {
                "input": "2 3\n1 2\n15",
                "explanation": (
                    "Chu kỳ chung của hai đèn là 15 giây, trùng đúng với thời gian khảo sát từ giây 0 đến giây 14. "
                    "Đèn một sáng ở 6 giây (0, 1, 5, 6, 10, 11) còn đèn hai sáng ở 5 giây (0, 3, 6, 9, 12). "
                    "Hai đèn cùng sáng tại giây 0 và 6 (2 giây), còn đúng một đèn sáng tại 7 giây (1, 3, 5, 9, 10, 11, 12)."
                ),
            },
        ],
        "solution": (
            "# Tìm chu kỳ chung BCNN(P1, P2) rồi đếm trên một chu kỳ và phần dư\n"
            "a1, b1 = map(int, input().split())\n"
            "a2, b2 = map(int, input().split())\n"
            "t = int(input())\n"
            "p1 = a1 + b1\n"
            "p2 = a2 + b2\n"
            "u = p1\n"
            "v = p2\n"
            "while v != 0:\n"
            "    u, v = v, u % v\n"
            "chu_ky = (p1 // u) * p2\n"
            "so_vong = t // chu_ky\n"
            "du = t % chu_ky\n"
            "cung_vong = 0\n"
            "cung_du = 0\n"
            "mot_vong = 0\n"
            "mot_du = 0\n"
            "for s in range(chu_ky):\n"
            "    sang1 = (s % p1) < a1\n"
            "    sang2 = (s % p2) < a2\n"
            "    if sang1 and sang2:\n"
            "        cung_vong += 1\n"
            "        if s < du:\n"
            "            cung_du += 1\n"
            "    elif sang1 or sang2:\n"
            "        mot_vong += 1\n"
            "        if s < du:\n"
            "            mot_du += 1\n"
            "print(so_vong * cung_vong + cung_du)\n"
            "print(so_vong * mot_vong + mot_du)"
        ),
        "starterCode": (
            "a1, b1 = map(int, input().split())\n"
            "a2, b2 = map(int, input().split())\n"
            "t = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 2\n3 1\n10", 1),
            ("2 3\n1 2\n15", 1),
            ("1 1\n1 1\n1", 1),
            ("5 7\n4 9\n10000", 1),
            ("10 15\n12 18\n1000000", 2),
            ("100 150\n120 180\n1000000000", 2),
            ("200 299\n250 247\n123456789012", 2),
            ("1 499\n499 1\n500000000000", 2),
            ("249 250\n248 251\n999999999999", 2),
            ("250 250\n249 250\n1000000000000", 2),
        ],
    },
]
