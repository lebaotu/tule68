# -*- coding: utf-8 -*-
"""
Đợt 3a: 25 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Thuộc 4 dạng: so-hoc, chu-so, day-so, chu-ky.
"""

PROBLEMS = [
    # 1. SH012
    {
        "id": "SH012",
        "title": "Thẻ số hoàn hảo",
        "filename": "SOHOANHAO.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy, câu lạc bộ Khám phá Số học Trường Tiểu học Huỳnh Ngọc Huệ mở "
            "gian hàng đố vui bên sân cờ rợp bóng phượng. Ban tổ chức phát cho mỗi "
            "học sinh một thẻ tre khắc số nguyên dương N lớn hơn một. Quy ước trò "
            "chơi gọi một số là số hoàn hảo khi tổng toàn bộ các ước nguyên dương "
            "nhỏ hơn nó đúng bằng chính nó. Bạn Khang lớp 4C vừa rút được một chiếc "
            "thẻ tre khá lớn và rất háo hức muốn đổi huy hiệu. Em hãy viết chương "
            "trình giúp Khang kiểm tra tấm thẻ đó."
        ),
        "requirement": (
            "Kiểm tra xem số nguyên dương N có bằng tổng các ước nguyên dương nhỏ hơn "
            "chính nó hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số hoàn hảo, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "28",
                "explanation": (
                    "Các ước nguyên dương nhỏ hơn 28 gồm 1, 2, 4, 7 và 14. "
                    "Tổng của chúng là 1 + 2 + 4 + 7 + 14 = 28, đúng bằng chính số 28. "
                    "Vì vậy 28 là số hoàn hảo và chương trình in YES."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Các ước nguyên dương nhỏ hơn 12 gồm 1, 2, 3, 4 và 6. "
                    "Cộng lại ta thu được 1 + 2 + 3 + 4 + 6 = 16, khác với 12. "
                    "Do đó 12 không phải số hoàn hảo nên in NO."
                ),
            },
        ],
        "solution": (
            "# Tính tổng các ước thực sự của N bằng cách duyệt đến căn bậc hai\n"
            "n = int(input())\n"
            "tong_uoc = 1\n"
            "gioi_han = int(n ** 0.5)\n"
            "for d in range(2, gioi_han + 1):\n"
            "    if n % d == 0:\n"
            "        tong_uoc += d\n"
            "        if d * d != n:\n"
            "            tong_uoc += n // d\n"
            "\n"
            "if n > 1 and tong_uoc == n:\n"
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
            ("6", 1),
            ("28", 1),
            ("496", 1),
            ("1000", 2),
            ("8128", 2),
            ("8127", 2),
            ("33550", 2),
            ("99991", 2),
            ("100000", 2),
        ],
    },

    # 2. SH013
    {
        "id": "SH013",
        "title": "Đếm biển nguyên tố trong đoạn",
        "filename": "DEMNGUYENTO.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Dọc tuyến đường ven biển Nguyễn Tất Thành, đội sao đỏ Trường Tiểu học "
            "Bạch Đằng cùng cô phụ trách đi khảo sát dãy cột đèn năng lượng mặt trời "
            "được đánh số liên tiếp từ L đến R. Trong buổi sinh hoạt ngoại khóa, cô giáo "
            "đặt ra thử thách nhỏ cho các nhóm quan sát ghi nhận những cột đèn mang số "
            "nguyên tố. Nhóm của bạn Ngọc cần thống kê thật nhanh số lượng cột đèn thỏa "
            "mãn yêu cầu trên toàn đoạn đường vừa đi qua. Em hãy lập trình giúp nhóm "
            "của Ngọc tính chính xác con số cần báo cáo."
        ),
        "requirement": (
            "Đếm số lượng số nguyên tố nằm trong đoạn từ L đến R (tính cả hai đầu mút)."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương L và R.",
        "outputDesc": "In ra một số nguyên là số lượng số nguyên tố trong đoạn [L, R].",
        "constraints": "1 <= L <= R <= 50 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= 50 000.",
        ],
        "examples": [
            {
                "input": "10\n20",
                "explanation": (
                    "Trong đoạn từ 10 đến 20, các số chỉ có hai ước là 1 và chính nó "
                    "gồm 11, 13, 17 và 19. "
                    "Đếm tất cả ta có đúng 4 số nguyên tố nên in 4."
                ),
            },
            {
                "input": "1\n12",
                "explanation": (
                    "Số 1 không phải số nguyên tố, còn các số nguyên tố từ 2 đến 12 "
                    "gồm 2, 3, 5, 7 và 11. "
                    "Tổng cộng có 5 số nguyên tố nên chương trình in 5."
                ),
            },
        ],
        "solution": (
            "# Dùng sàng Eratosthenes đánh dấu các số nguyên tố đến R\n"
            "l = int(input())\n"
            "r = int(input())\n"
            "sang = [True] * (r + 1)\n"
            "sang[0] = False\n"
            "if r >= 1:\n"
            "    sang[1] = False\n"
            "\n"
            "i = 2\n"
            "while i * i <= r:\n"
            "    if sang[i]:\n"
            "        for boi in range(i * i, r + 1, i):\n"
            "            sang[boi] = False\n"
            "    i += 1\n"
            "\n"
            "dem = 0\n"
            "for x in range(l, r + 1):\n"
            "    if sang[x]:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "l = int(input())\n"
            "r = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("2\n2", 1),
            ("10\n50", 1),
            ("1\n1000", 1),
            ("1000\n5000", 2),
            ("1\n10000", 2),
            ("20000\n30000", 2),
            ("49990\n50000", 2),
            ("1\n50000", 2),
            ("49999\n49999", 2),
        ],
    },

    # 3. SH014
    {
        "id": "SH014",
        "title": "Rút gọn phân số về tối giản",
        "filename": "TOIGIANPS.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành pha màu vẽ tranh cổ động về cầu Rồng tại Trường Tiểu "
            "học Hoàng Văn Thụ, mỗi nhóm học sinh ghi chép tỷ lệ giữa lượng sơn xanh "
            "A giọt và lượng sơn trắng B giọt vào sổ theo dõi. Cô mỹ thuật muốn các "
            "nhóm chuyển tỷ lệ A/B về dạng phân số tối giản để dán lên bảng công thức "
            "chung cho cả lớp dễ tra cứu. Khi lượng giọt lớn tới hàng trăm nghìn, việc "
            "nhẩm chia từng bước rất mất thời gian. Em hãy viết chương trình tìm tử số "
            "và mẫu số sau khi rút gọn hết cỡ."
        ),
        "requirement": (
            "Cho tử số A và mẫu số B của một phân số dương, rút gọn phân số A/B về "
            "dạng tối giản."
        ),
        "inputDesc": "Gồm hai dòng lần lượt chứa hai số nguyên dương A và B.",
        "outputDesc": (
            "In ra hai số nguyên dương trên một dòng cách nhau bởi dấu cách: "
            "tử số và mẫu số sau khi rút gọn."
        ),
        "constraints": "1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "18\n24",
                "explanation": (
                    "Ước chung lớn nhất của 18 và 24 là 6. "
                    "Chia cả tử số và mẫu số cho 6 ta được phân số tối giản 3/4. "
                    "Vì thế chương trình in ra 3 4."
                ),
            },
            {
                "input": "35\n14",
                "explanation": (
                    "Hai số 35 và 14 có ước chung lớn nhất bằng 7. "
                    "Lấy 35 chia 7 được 5 và lấy 14 chia 7 được 2. "
                    "Phân số tối giản tương ứng là 5/2 nên in 5 2."
                ),
            },
        ],
        "solution": (
            "# Tìm ước chung lớn nhất của A và B bằng thuật toán Euclid\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "x = a\n"
            "y = b\n"
            "while y > 0:\n"
            "    du = x % y\n"
            "    x = y\n"
            "    y = du\n"
            "\n"
            "tu = a // x\n"
            "mau = b // x\n"
            "print(tu, mau)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("18\n24", 1),
            ("35\n14", 1),
            ("997\n991", 1),
            ("1000000\n1000000", 2),
            ("750000\n1000000", 2),
            ("999983\n999979", 2),
            ("524288\n655360", 2),
            ("123456\n789012", 2),
            ("999999\n333333", 2),
        ],
    },

    # 4. SH015
    {
        "id": "SH015",
        "title": "Đếm ước số lẻ của tấm vé",
        "filename": "UOCSOLE.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tuần, đoàn học sinh giỏi Trường Tiểu học Huỳnh Ngọc Huệ đi tham quan "
            "khu du lịch sinh thái Hòa Phú Thành và tham gia trò chơi đố vui trên xe. "
            "Mỗi chiếc vé vào cổng có in một mã số nguyên dương N ở góc phải phía trên. "
            "Chú hướng dẫn viên hứa tặng một móc khóa gỗ cho bạn nào đếm đúng số lượng "
            "ước nguyên dương lẻ của mã vé mình đang cầm. Bạn Minh lớp 5A nhìn con số "
            "dài trên vé mà chưa kịp nhẩm hết các ước. Em hãy hỗ trợ Minh tính nhanh "
            "kết quả chính xác nhất."
        ),
        "requirement": "Đếm số lượng ước nguyên dương lẻ của số tự nhiên N.",
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng ước nguyên dương lẻ của N.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Số 12 có tất cả sáu ước nguyên dương là 1, 2, 3, 4, 6 và 12. "
                    "Trong nhóm ước đó chỉ có hai số lẻ là 1 và 3. "
                    "Như vậy số 12 có đúng 2 ước nguyên dương lẻ."
                ),
            },
            {
                "input": "45",
                "explanation": (
                    "Vì 45 là số lẻ nên mọi ước nguyên dương của nó đều lẻ, gồm 1, 3, 5, "
                    "9, 15 và 45. "
                    "Tổng cộng ta đếm được 6 ước lẻ nên chương trình in 6."
                ),
            },
        ],
        "solution": (
            "# Loại bỏ toàn bộ thừa số 2 để còn lại phần lẻ, sau đó đếm ước của phần lẻ\n"
            "n = int(input())\n"
            "while n % 2 == 0:\n"
            "    n = n // 2\n"
            "\n"
            "dem = 0\n"
            "u = 1\n"
            "while u * u <= n:\n"
            "    if n % u == 0:\n"
            "        if u * u == n:\n"
            "            dem = dem + 1\n"
            "        else:\n"
            "            dem = dem + 2\n"
            "    u = u + 2\n"
            "\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("12", 1),
            ("64", 1),
            ("900", 1),
            ("1024", 2),
            ("999983", 2),
            ("720720", 2),
            ("999999", 2),
            ("524288", 2),
            ("1000000", 2),
        ],
    },

    # 5. SH016
    {
        "id": "SH016",
        "title": "Số mũ thừa số trong giai thừa",
        "filename": "SOMUGIAITHUA.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi bồi dưỡng đội tuyển Tin học trẻ tại Cung Thiếu nhi Đà Nẵng, "
            "thầy giáo giới thiệu giai thừa của N là tích mọi số nguyên dương từ 1 "
            "đến N. Thầy viết lên bảng một số nguyên dương N rất lớn cùng một số "
            "nguyên tố P rồi đố cả lớp tìm lũy thừa cao nhất của P mà tích đó chia "
            "hết. Do giá trị giai thừa quá dài nên máy tính không thể nhân trực tiếp "
            "từng số. Em hãy viết chương trình tìm số mũ lớn nhất của thừa số nguyên "
            "tố P trong giai thừa của N."
        ),
        "requirement": (
            "Cho số nguyên dương N và số nguyên tố P, tìm số nguyên không âm K lớn "
            "nhất sao cho N! chia hết cho P^K."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi số nguyên dương N và số nguyên tố P.",
        "outputDesc": "In ra một số nguyên là số mũ lớn nhất của P trong N!.",
        "constraints": "1 <= N <= 10^15; 2 <= P <= 10^6 và P là số nguyên tố.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^6; 2 <= P <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^15; 2 <= P <= 10^6.",
        ],
        "examples": [
            {
                "input": "10\n2",
                "explanation": (
                    "Trong các số từ 1 đến 10 có 5 bội của 2, 2 bội của 4 và 1 bội của 8. "
                    "Cộng dồn ta được 5 + 2 + 1 = 8 thừa số 2 trong giai thừa của 10. "
                    "Do đó số mũ lớn nhất của 2 trong giai thừa này là 8."
                ),
            },
            {
                "input": "25\n3",
                "explanation": (
                    "Từ 1 đến 25 có 8 bội của 3 (từ 3 đến 24) và có 2 bội của 9 là 9 "
                    "với 18. "
                    "Tổng số thừa số 3 góp vào tích giai thừa của 25 bằng 8 + 2 = 10. "
                    "Vì vậy số mũ lớn nhất cần tìm là 10."
                ),
            },
        ],
        "solution": (
            "# Áp dụng công thức Legendre bằng cách chia liên tiếp N cho P\n"
            "n = int(input())\n"
            "p = int(input())\n"
            "so_mu = 0\n"
            "while n >= p:\n"
            "    n //= p\n"
            "    so_mu += n\n"
            "print(so_mu)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "p = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n2", 1),
            ("10\n2", 1),
            ("25\n3", 1),
            ("1000000\n7", 1),
            ("1000000000\n2", 2),
            ("1000000000000\n5", 2),
            ("1000000000000000\n2", 2),
            ("1000000000000000\n999983", 2),
            ("987654321012345\n13", 2),
            ("100000\n999983", 2),
        ],
    },

    # 6. SH017
    {
        "id": "SH017",
        "title": "Hai bội số kẹp gần nhất",
        "filename": "BOIGANN.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Xưởng in sách giáo khoa ở phường Hải Châu đóng gói vở ô ly thành từng "
            "thùng lớn, mỗi thùng chứa đúng K quyển. Một trường tiểu học mới gửi "
            "phiếu dự trù cần khoảng N quyển cho năm học sắp tới. Để tiện cho nhà "
            "trường cân nhắc phương án đặt mua đủ số thùng nguyên, nhân viên kho "
            "cần báo cả hai mốc số lượng: mốc nhiều nhất không vượt quá N và mốc "
            "ít nhất từ N trở lên sao cho đều chia hết cho K. Em hãy viết chương "
            "trình tìm nhanh hai mốc số lượng đó."
        ),
        "requirement": (
            "Với hai số nguyên dương N và K, tìm bội lớn nhất của K không vượt quá N "
            "và bội nhỏ nhất của K không nhỏ hơn N."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương N và K.",
        "outputDesc": (
            "Gồm hai dòng: dòng đầu in bội lớn nhất của K nhỏ hơn hoặc bằng N; "
            "dòng thứ hai in bội nhỏ nhất của K lớn hơn hoặc bằng N."
        ),
        "constraints": "1 <= N, K <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, K <= 10^6.",
            "Subtest 2 (60%): 1 <= N, K <= 10^14.",
        ],
        "examples": [
            {
                "input": "25\n6",
                "explanation": (
                    "Chia 25 cho 6 được thương 4 và dư 1 nên bội của 6 lớn nhất không "
                    "vượt quá 25 là 4 x 6 = 24. "
                    "Bội kế tiếp ngay trên 25 là 24 + 6 = 30. "
                    "Vì vậy hai dòng kết quả lần lượt là 24 và 30."
                ),
            },
            {
                "input": "100\n7",
                "explanation": (
                    "Ta có 100 chia 7 được thương 14 và dư 2. "
                    "Bội của 7 lớn nhất nhỏ hơn hoặc bằng 100 là 100 - 2 = 98, còn "
                    "bội nhỏ nhất lớn hơn hoặc bằng 100 là 98 + 7 = 105."
                ),
            },
        ],
        "solution": (
            "# Tính số dư của N khi chia K để tìm hai bội kẹp hai bên N\n"
            "n = int(input())\n"
            "k = int(input())\n"
            "du = n % k\n"
            "boi_duoi = n - du\n"
            "if du == 0:\n"
            "    boi_tren = n\n"
            "else:\n"
            "    boi_tren = boi_duoi + k\n"
            "print(boi_duoi)\n"
            "print(boi_tren)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("25\n6", 1),
            ("100\n7", 1),
            ("40\n8", 1),
            ("5\n9", 1),
            ("100000000000000\n1", 2),
            ("100000000000000\n100000000000000", 2),
            ("99999999999999\n100000000000000", 2),
            ("100000000000000\n99999999999989", 2),
            ("87654321098765\n123456789", 2),
            ("12345678900000\n123456789", 2),
        ],
    },

    # 7. CS012
    {
        "id": "CS012",
        "title": "Tích các chữ số khác không",
        "filename": "TICHCHUSO.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Thư viện Trường Tiểu học Huỳnh Ngọc Huệ vừa lắp hệ thống tủ gửi cặp có mật "
            "mã kiểm tra phụ dành cho học sinh khối năm. Mỗi chiếc tủ gắn sẵn một số "
            "hiệu nguyên dương N trên cánh cửa. Để tạo mã mở khóa phụ, bạn quản thư "
            "quy định lấy tích của tất cả những chữ số khác 0 xuất hiện trong số hiệu "
            "tủ đó. Bạn Thảo lớp 5D đang cần đối chiếu mã cho chiếc tủ mới nhận trước "
            "khi vào phòng đọc. Em hãy viết chương trình giúp Thảo tính nhanh mã số."
        ),
        "requirement": (
            "Tính tích tất cả các chữ số khác 0 của số nguyên dương N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tích các chữ số khác 0 của N.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2045",
                "explanation": (
                    "Số 2045 có các chữ số khác 0 là 2, 4 và 5, còn chữ số 0 được bỏ qua. "
                    "Nhân các chữ số này lại ta được 2 x 4 x 5 = 40. "
                    "Chương trình vì vậy in ra 40."
                ),
            },
            {
                "input": "307",
                "explanation": (
                    "Bỏ qua chữ số 0 ở hàng chục, số 307 còn hai chữ số khác 0 là 3 và 7. "
                    "Tích của chúng là 3 x 7 = 21 nên in 21."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng chữ số của N và nhân dồn các chữ số khác 0\n"
            "s = input().strip()\n"
            "tich = 1\n"
            "for ch in s:\n"
            "    if ch != \"0\":\n"
            "        tich *= int(ch)\n"
            "print(tich)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("100", 1),
            ("307", 1),
            ("999", 1),
            ("2045", 2),
            ("1000000", 2),
            ("908070", 2),
            ("999999", 2),
            ("500005", 2),
            ("123456", 2),
        ],
    },

    # 8. CS013
    {
        "id": "CS013",
        "title": "Dãy chữ số leo dốc tăng dần",
        "filename": "CHUSOTANG.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong hội thi Rung chuông vàng cấp phường tổ chức tại Trường Tiểu học "
            "Ông Ích Khiêm, ban giám khảo đưa ra khái niệm số leo dốc. Một số tự "
            "nhiên có ít nhất hai chữ số được gọi là số leo dốc nếu đọc từ trái sang "
            "phải, mỗi chữ số đứng sau luôn lớn hơn hẳn chữ số đứng liền trước nó. "
            "Bạn Bảo lớp 4A muốn luyện tập phản xạ bằng cách nhập nhiều số khác nhau "
            "vào máy tính để kiểm tra ngay tức thì. Em hãy giúp Bảo hoàn thành chương "
            "trình kiểm tra này."
        ),
        "requirement": (
            "Kiểm tra xem các chữ số từ trái sang phải của số tự nhiên N có tạo "
            "thành dãy tăng dần chặt hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số tự nhiên N.",
        "outputDesc": (
            "In ra YES nếu các chữ số của N tăng dần chặt từ trái sang phải, "
            "ngược lại in ra NO."
        ),
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "1358",
                "explanation": (
                    "Đọc từ trái sang phải, các chữ số của 1358 lần lượt là 1, 3, 5, 8. "
                    "Mọi cặp liên tiếp đều thỏa 1 < 3 < 5 < 8 nên đây là dãy tăng chặt. "
                    "Chương trình in ra YES."
                ),
            },
            {
                "input": "2447",
                "explanation": (
                    "Ở giữa số 2447 có hai chữ số 4 đứng cạnh nhau bằng nhau chứ không "
                    "tăng hẳn. "
                    "Vì điều kiện tăng chặt bị vi phạm nên chương trình in NO."
                ),
            },
        ],
        "solution": (
            "# So sánh từng cặp chữ số liền kề từ trái sang phải\n"
            "s = input().strip()\n"
            "hop_le = True\n"
            "for i in range(len(s) - 1):\n"
            "    if s[i] >= s[i + 1]:\n"
            "        hop_le = False\n"
            "        break\n"
            "\n"
            "if hop_le:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("19", 1),
            ("11", 1),
            ("259", 1),
            ("1358", 2),
            ("2447", 2),
            ("456789", 2),
            ("123450", 2),
            ("1000000", 2),
            ("135789", 2),
        ],
    },

    # 9. CS014
    {
        "id": "CS014",
        "title": "Ghép số lớn nhất và nhỏ nhất",
        "filename": "GHEPLONNHO.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tiết sinh hoạt câu lạc bộ Toán vui ở Trường Tiểu học Huỳnh Ngọc Huệ có "
            "trò chơi xếp thẻ gỗ cực kỳ sôi nổi. Mỗi đội được phát đúng các thẻ chữ "
            "số tách ra từ một số nguyên dương N cho sẵn. Các bạn phải dùng đủ mọi "
            "thẻ đó để ghép thành hai số tự nhiên hợp lệ không có chữ số 0 đứng đầu: "
            "một số lớn nhất có thể và một số nhỏ nhất có thể. Sau cùng hai số được "
            "nối với nhau bằng dấu gạch ngang. Em hãy viết chương trình tìm chuỗi kết "
            "quả cho đội chơi."
        ),
        "requirement": (
            "Sắp xếp lại tất cả các chữ số của N để tạo ra số lớn nhất LON và số "
            "nhỏ nhất NHO không có chữ số 0 ở đầu, rồi in chuỗi LON-NHO."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra chuỗi có dạng LON-NHO (không có khoảng trắng).",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "305",
                "explanation": (
                    "Từ ba chữ số 3, 0, 5, xếp giảm dần ta được số lớn nhất là 530. "
                    "Để tạo số nhỏ nhất không có chữ số 0 ở đầu, ta đặt chữ số 3 đứng "
                    "đầu rồi đến 0 và 5, thu được 305. "
                    "Ghép hai số bằng dấu gạch ngang cho ra 530-305."
                ),
            },
            {
                "input": "4201",
                "explanation": (
                    "Xếp các chữ số 4, 2, 0, 1 theo thứ tự giảm dần ta nhận được số lớn "
                    "nhất là 4210. "
                    "Xếp tăng dần nhưng đưa chữ số khác 0 nhỏ nhất là 1 lên đầu, ta thu "
                    "được số nhỏ nhất 1024 nên chuỗi cần in là 4210-1024."
                ),
            },
        ],
        "solution": (
            "# Sắp xếp danh sách ký tự chữ số để dựng số lớn nhất và số nhỏ nhất\n"
            "s = input().strip()\n"
            "ds = sorted(s)\n"
            "lon = \"\".join(reversed(ds))\n"
            "\n"
            "if ds[0] == \"0\":\n"
            "    vt = 0\n"
            "    while ds[vt] == \"0\":\n"
            "        vt += 1\n"
            "    ds[0], ds[vt] = ds[vt], ds[0]\n"
            "\n"
            "nho = \"\".join(ds)\n"
            "print(lon + \"-\" + nho)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("305", 1),
            ("777", 1),
            ("1000", 1),
            ("4201", 2),
            ("900001", 2),
            ("555555", 2),
            ("1000000", 2),
            ("803025", 2),
            ("123456", 2),
        ],
    },

    # 10. CS015
    {
        "id": "CS015",
        "title": "Tổng chữ số là số nguyên tố",
        "filename": "TONGCSNT.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhân tuần lễ đọc sách tại Trường Tiểu học Huỳnh Ngọc Huệ, nhà trường đánh "
            "số phiếu mượn truyện mới liên tiếp từ L đến R. Cô thủ thư muốn chọn ra "
            "các phiếu may mắn để kẹp thêm dấu trang hình cầu Trần Thị Lý. Theo quy "
            "định của cô, một phiếu được chọn khi tổng các chữ số của số phiếu đó là "
            "một số nguyên tố. Bạn Lan lớp 5C được giao nhiệm vụ dự trù chính xác số "
            "lượng dấu trang cần cắt trước. Em hãy viết chương trình giúp Lan đếm thật "
            "nhanh."
        ),
        "requirement": (
            "Đếm số lượng số tự nhiên trong đoạn [L, R] có tổng các chữ số là một "
            "số nguyên tố."
        ),
        "inputDesc": "Gồm hai dòng lần lượt chứa hai số nguyên dương L và R.",
        "outputDesc": "In ra một số nguyên là số lượng số thỏa mãn yêu cầu.",
        "constraints": "1 <= L <= R <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^5.",
        ],
        "examples": [
            {
                "input": "10\n15",
                "explanation": (
                    "Tổng chữ số của các số từ 10 đến 15 lần lượt là 1, 2, 3, 4, 5 và 6. "
                    "Trong đó có ba giá trị là số nguyên tố gồm 2 (số 11), 3 (số 12) "
                    "và 5 (số 14). "
                    "Vì vậy đoạn này có đúng 3 số thỏa mãn."
                ),
            },
            {
                "input": "1\n10",
                "explanation": (
                    "Trong đoạn từ 1 đến 10, các số có tổng chữ số là số nguyên tố gồm "
                    "2, 3, 5 và 7 (còn số 10 có tổng chữ số bằng 1 không phải nguyên tố). "
                    "Tổng cộng có 4 số nên chương trình in 4."
                ),
            },
        ],
        "solution": (
            "# Tổng chữ số lớn nhất khi R <= 10^5 là 45 nên chỉ cần kiểm tra trong tập nguyên tố nhỏ\n"
            "l = int(input())\n"
            "r = int(input())\n"
            "tap_nt = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43}\n"
            "dem = 0\n"
            "for so in range(l, r + 1):\n"
            "    tam = so\n"
            "    tong = 0\n"
            "    while tam > 0:\n"
            "        tong += tam % 10\n"
            "        tam //= 10\n"
            "    if tong in tap_nt:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "l = int(input())\n"
            "r = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("10\n15", 1),
            ("1\n10", 1),
            ("100\n1000", 1),
            ("1\n10000", 2),
            ("50000\n60000", 2),
            ("99990\n100000", 2),
            ("12345\n54321", 2),
            ("1\n100000", 2),
            ("99999\n99999", 2),
        ],
    },

    # 11. CS016
    {
        "id": "CS016",
        "title": "Đảo một đoạn tạo số lớn nhất",
        "filename": "DAODOANSO.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại góc trò chơi trí tuệ của Trường Tiểu học Huỳnh Ngọc Huệ, trên bảng từ "
            "đang dán một số nguyên dương N rất dài có tới hàng trăm chữ số và không "
            "bắt đầu bằng chữ số 0. Người chơi được phép chọn một đoạn chữ số đứng "
            "liền kề nhau rồi lật ngược thứ tự của riêng đoạn đó đúng một lần, hoặc "
            "giữ nguyên nếu không muốn lật. Mục tiêu của thử thách là làm cho số trên "
            "bảng trở nên lớn nhất có thể. Em hãy viết chương trình tìm số lớn nhất "
            "thu được sau thao tác này."
        ),
        "requirement": (
            "Cho số nguyên dương N (có tối đa 200 chữ số), được phép đảo ngược thứ "
            "tự một đoạn chữ số liên tiếp nhiều nhất một lần. Tìm số lớn nhất có thể "
            "tạo thành."
        ),
        "inputDesc": (
            "Gồm một dòng duy nhất chứa số nguyên dương N (không có chữ số 0 ở đầu)."
        ),
        "outputDesc": "In ra số lớn nhất có thể thu được.",
        "constraints": "Số chữ số của N từ 1 đến 200.",
        "subtests": [
            "Subtest 1 (40%): Số chữ số của N không quá 20.",
            "Subtest 2 (60%): Số chữ số của N không quá 200.",
        ],
        "examples": [
            {
                "input": "2736",
                "explanation": (
                    "Nếu đảo đoạn gồm hai chữ số đầu là 27 thành 72, số mới tạo thành "
                    "là 7236. "
                    "Mọi cách đảo đoạn liên tiếp khác như 6372 hay 2763 đều nhỏ hơn. "
                    "Do đó số lớn nhất có thể tạo được là 7236."
                ),
            },
            {
                "input": "91482",
                "explanation": (
                    "Chữ số đầu tiên đã là 9 nên ta giữ nguyên vị trí đầu và xét đoạn "
                    "148 ở giữa. "
                    "Khi lật ngược đoạn 148 thành 841, ta thu được số lớn nhất là 98412."
                ),
            },
        ],
        "solution": (
            "# Thử mọi cặp biên (i, j) có chữ số s[j] > s[i] và cập nhật kết quả lớn nhất\n"
            "s = input().strip()\n"
            "m = len(s)\n"
            "tot_nhat = s\n"
            "for i in range(m):\n"
            "    for j in range(i + 1, m):\n"
            "        if s[j] > s[i]:\n"
            "            moi = s[:i] + s[i:j + 1][::-1] + s[j + 1:]\n"
            "            if moi > tot_nhat:\n"
            "                tot_nhat = moi\n"
            "print(tot_nhat)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7", 1),
            ("2736", 1),
            ("91482", 1),
            ("9876543210", 1),
            ("55555555555555555555", 2),
            ("10000000000000000000000009", 2),
            ("9981234987654321999", 2),
            ("87654321" * 10 + "9", 2),
            ("9" * 50 + "123456789" * 15 + "0" * 15, 2),
            ("9876543210" * 20, 2),
        ],
    },

    # 12. CS017
    {
        "id": "CS017",
        "title": "Đếm số có chữ số hàng đơn vị",
        "filename": "DEMDONVID.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Công viên Châu Á tại Đà Nẵng tổ chức đợt phát hành vé điện tử đánh số "
            "thứ tự liên tiếp từ 1 đến N trong suốt mùa lễ hội pháo hoa. Để tri ân "
            "khách nhí, ban quản lý chọn một chữ số may mắn D rồi tặng thêm vòng tay "
            "phát sáng cho tất cả những vé có chữ số hàng đơn vị bằng đúng D. Vì số "
            "vé phát ra lên tới hàng nghìn tỷ trong dự báo nhiều năm, ban tổ chức "
            "không thể đếm từng chiếc một. Em hãy giúp tính nhanh số lượng vé nhận "
            "được vòng tay."
        ),
        "requirement": (
            "Đếm xem trong các số nguyên dương từ 1 đến N có bao nhiêu số có chữ số "
            "hàng đơn vị bằng D."
        ),
        "inputDesc": (
            "Gồm hai dòng: dòng đầu ghi số nguyên dương N, dòng thứ hai ghi chữ số D."
        ),
        "outputDesc": "In ra một số nguyên là số lượng số thỏa mãn.",
        "constraints": "1 <= N <= 10^12; 0 <= D <= 9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^6; 0 <= D <= 9.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 0 <= D <= 9.",
        ],
        "examples": [
            {
                "input": "25\n5",
                "explanation": (
                    "Trong các số từ 1 đến 25, những số kết thúc bằng chữ số 5 gồm 5, "
                    "15 và 25. "
                    "Đếm đủ ta có đúng 3 số nên chương trình in 3."
                ),
            },
            {
                "input": "42\n0",
                "explanation": (
                    "Từ 1 đến 42, các số có chữ số hàng đơn vị là 0 chính là các bội "
                    "dương của 10 gồm 10, 20, 30 và 40. "
                    "Có tất cả 4 số thỏa mãn nên kết quả in ra là 4."
                ),
            },
        ],
        "solution": (
            "# Đếm theo từng nhóm 10 số liên tiếp và kiểm tra phần dư cuối\n"
            "n = int(input())\n"
            "d = int(input())\n"
            "nhom = n // 10\n"
            "le = n % 10\n"
            "if d == 0:\n"
            "    kq = nhom\n"
            "else:\n"
            "    if le >= d:\n"
            "        kq = nhom + 1\n"
            "    else:\n"
            "        kq = nhom\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "d = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n0", 1),
            ("5\n7", 1),
            ("25\n5", 1),
            ("42\n0", 1),
            ("1000000\n9", 2),
            ("1000000000000\n0", 2),
            ("1000000000000\n1", 2),
            ("999999999999\n9", 2),
            ("876543210984\n4", 2),
            ("876543210984\n5", 2),
        ],
    },

    # 13. DS012
    {
        "id": "DS012",
        "title": "Tổng tháp khối lập phương",
        "filename": "TONGLAPPHUONG.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Phòng STEM của Trường Tiểu học Huỳnh Ngọc Huệ vừa trang bị bộ đồ chơi lắp "
            "ghép bằng các viên gạch nhựa nhỏ kích thước một đơn vị. Nhóm bạn lớp 4E "
            "muốn xếp một dãy gồm N khối lập phương đặc đặt cạnh nhau trên bàn trưng "
            "bày. Khối thứ nhất có cạnh 1, khối thứ hai có cạnh 2, cứ như vậy đến "
            "khối thứ N có cạnh bằng N. Trước khi mở thùng lấy gạch, cô giáo nhờ cả "
            "nhóm tính tổng số viên gạch nhựa cần dùng cho đủ N khối đó. Em hãy viết "
            "chương trình giúp các bạn tính thật chuẩn."
        ),
        "requirement": (
            "Tính tổng các lập phương S = 1^3 + 2^3 + 3^3 + ... + N^3."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng S.",
        "constraints": "1 <= N <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50.",
            "Subtest 2 (60%): 1 <= N <= 1 000.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Ba khối lập phương có số viên gạch lần lượt là 1^3 = 1, 2^3 = 8 "
                    "và 3^3 = 27. "
                    "Cộng ba giá trị lại ta có 1 + 8 + 27 = 36 nên in 36."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Tổng lập phương từ 1 đến 4 bằng 1 + 8 + 27 + 64. "
                    "Kết quả phép cộng đúng bằng 100 nên chương trình in ra 100."
                ),
            },
        ],
        "solution": (
            "# Cộng dồn lập phương từng cạnh từ 1 đến N\n"
            "n = int(input())\n"
            "tong = 0\n"
            "k = 1\n"
            "while k <= n:\n"
            "    tong += k ** 3\n"
            "    k += 1\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("4", 1),
            ("50", 1),
            ("100", 2),
            ("250", 2),
            ("500", 2),
            ("777", 2),
            ("999", 2),
            ("1000", 2),
        ],
    },

    # 14. DS013
    {
        "id": "DS013",
        "title": "Hai chữ số cuối dãy Tribonacci",
        "filename": "TRIBONACCI.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên hành lang tầng hai Trường Tiểu học Huỳnh Ngọc Huệ có treo bảng đố toán "
            "mỗi tuần cho học sinh thích quy luật dãy số. Tuần này thầy phụ trách giới "
            "thiệu dãy Tribonacci mở đầu bằng ba số 1, 1 và 2. Từ số hạng thứ tư trở "
            "đi, mỗi số bằng tổng đúng ba số đứng liền trước nó. Do số hạng thứ N tăng "
            "rất nhanh, thầy chỉ yêu cầu tìm phần dư của số hạng thứ N khi chia 100 "
            "cùng chữ số hàng đơn vị của nó. Em hãy viết chương trình giải bài đố này."
        ),
        "requirement": (
            "Cho dãy Tribonacci với T_1 = 1, T_2 = 1, T_3 = 2 và T_n = T_{n-1} + "
            "T_{n-2} + T_{n-3} (n >= 4). Tìm T_N chia lấy dư cho 100 và chữ số hàng "
            "đơn vị của T_N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi dấu cách: "
            "phần dư của T_N khi chia cho 100 và chữ số hàng đơn vị của T_N."
        ),
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "7",
                "explanation": (
                    "Bảy số hạng đầu của dãy là 1, 1, 2, 4, 7, 13 và 24. "
                    "Số hạng thứ 7 là 24 có phần dư khi chia cho 100 bằng 24 và chữ "
                    "số hàng đơn vị là 4 nên in 24 4."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Tiếp nối sau 24, các số hạng thứ 8, 9, 10 lần lượt là 44, 81 và 149. "
                    "Lấy 149 chia 100 dư 49 và chữ số hàng đơn vị là 9 nên in 49 9."
                ),
            },
        ],
        "solution": (
            "# Chỉ lưu phần dư chia 100 của ba số hạng liên tiếp để tính nhanh đến N\n"
            "n = int(input())\n"
            "if n == 1 or n == 2:\n"
            "    du100 = 1\n"
            "elif n == 3:\n"
            "    du100 = 2\n"
            "else:\n"
            "    a = 1\n"
            "    b = 1\n"
            "    c = 2\n"
            "    for _ in range(4, n + 1):\n"
            "        moi = (a + b + c) % 100\n"
            "        a = b\n"
            "        b = c\n"
            "        c = moi\n"
            "    du100 = c\n"
            "\n"
            "print(du100, du100 % 10)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("7", 1),
            ("10", 1),
            ("50", 2),
            ("100", 2),
            ("1000", 2),
            ("12345", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },

    # 15. DS014
    {
        "id": "DS014",
        "title": "Số hạng thứ N của dãy biến đổi",
        "filename": "DAYBIENDOI.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong phòng tin học Trường Tiểu học Huỳnh Ngọc Huệ, nhóm bạn lớp 5B thiết "
            "kế một máy tạo dãy số mật mã cho trò truy tìm kho báu. Màn hình ban đầu "
            "hiện số đầu tiên là A. Mỗi lượt bấm nút, nếu số hiện tại chẵn thì máy "
            "cộng thêm K rồi lấy dư khi chia M; nếu số hiện tại lẻ thì máy nhân đôi "
            "cộng thêm 1 rồi cũng lấy dư khi chia M. Em hãy giúp nhóm xác định giá "
            "trị hiển thị ở vị trí thứ N."
        ),
        "requirement": (
            "Cho dãy bắt đầu từ x_1 = A. Với mỗi i >= 1, nếu x_i chẵn thì "
            "x_{i+1} = (x_i + K) mod M, nếu x_i lẻ thì x_{i+1} = (2 * x_i + 1) mod M. "
            "Tìm giá trị x_N."
        ),
        "inputDesc": (
            "Gồm 4 dòng lần lượt ghi bốn số nguyên dương A, K, M và N."
        ),
        "outputDesc": "In ra một số nguyên là giá trị của số hạng x_N.",
        "constraints": "1 <= A < M <= 10^6; 1 <= K <= 10^6; 1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; M <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; M <= 10^6.",
        ],
        "examples": [
            {
                "input": "2\n3\n10\n5",
                "explanation": (
                    "Ta bắt đầu với x_1 = 2 chẵn nên x_2 = (2 + 3) mod 10 = 5. "
                    "Tiếp theo 5 lẻ nên x_3 = (2 x 5 + 1) mod 10 = 1, rồi x_4 = 3 "
                    "và x_5 = (2 x 3 + 1) mod 10 = 7. "
                    "Vậy số hạng thứ 5 bằng 7."
                ),
            },
            {
                "input": "4\n5\n12\n4",
                "explanation": (
                    "Số hạng đầu x_1 = 4 chẵn nên x_2 = (4 + 5) mod 12 = 9. "
                    "Từ 9 lẻ suy ra x_3 = (2 x 9 + 1) mod 12 = 7, và bước cuối cho "
                    "x_4 = (2 x 7 + 1) mod 12 = 3."
                ),
            },
        ],
        "solution": (
            "# Mô phỏng lần lượt N - 1 bước biến đổi theo tính chẵn lẻ\n"
            "a = int(input())\n"
            "k = int(input())\n"
            "m = int(input())\n"
            "n = int(input())\n"
            "\n"
            "x = a\n"
            "for _ in range(n - 1):\n"
            "    if x % 2 == 0:\n"
            "        x = (x + k) % m\n"
            "    else:\n"
            "        x = (2 * x + 1) % m\n"
            "print(x)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "k = int(input())\n"
            "m = int(input())\n"
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2\n3\n10\n1", 1),
            ("2\n3\n10\n5", 1),
            ("4\n5\n12\n4", 1),
            ("1\n7\n100\n50", 1),
            ("15\n24\n1000\n5000", 2),
            ("999\n12345\n100000\n10000", 2),
            ("54321\n67890\n999983\n50000", 2),
            ("1\n1000000\n1000000\n100000", 2),
            ("999999\n999999\n1000000\n100000", 2),
            ("2025\n31415\n654321\n100000", 2),
        ],
    },

    # 16. DS015
    {
        "id": "DS015",
        "title": "Kiểm tra thẻ số tam giác",
        "filename": "SOTAMGIAC.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Bên bãi cát Mỹ Khê, các bạn học sinh Trường Tiểu học Huỳnh Ngọc Huệ rủ "
            "nhau xếp vỏ ốc trắng thành hình tam giác nhiều tầng. Tầng đầu có 1 vỏ, "
            "tầng hai có 2 vỏ, tầng ba có 3 vỏ và cứ tăng thêm một vỏ mỗi tầng dưới. "
            "Một số nguyên dương X là số tam giác nếu dùng đúng X vỏ ốc xếp vừa khít "
            "một hình tam giác hoàn chỉnh không thừa thiếu. Bạn Quân vừa gom được X "
            "vỏ ốc vào giỏ. Em hãy kiểm tra giúp Quân xem số vỏ ốc đó có xếp tròn "
            "tam giác không."
        ),
        "requirement": (
            "Kiểm tra xem số nguyên dương X có biểu diễn được dưới dạng K * (K + 1) / 2 "
            "với K là số nguyên dương nào đó hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương X.",
        "outputDesc": "In ra YES nếu X là số tam giác, ngược lại in ra NO.",
        "constraints": "1 <= X <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= X <= 1 000.",
            "Subtest 2 (60%): 1 <= X <= 10^6.",
        ],
        "examples": [
            {
                "input": "15",
                "explanation": (
                    "Ta có tổng năm tầng liên tiếp 1 + 2 + 3 + 4 + 5 = 15, khớp đúng "
                    "với công thức 5 x 6 / 2 = 15. "
                    "Vì 15 là số tam giác nên chương trình in YES."
                ),
            },
            {
                "input": "14",
                "explanation": (
                    "Bốn tầng cần 10 vỏ ốc, còn năm tầng cần tới 15 vỏ ốc. "
                    "Số 14 nằm giữa 10 và 15 nên không thể xếp vừa khít tam giác nào, "
                    "do đó in NO."
                ),
            },
        ],
        "solution": (
            "# X là số tam giác khi và chỉ khi 8 * X + 1 là số chính phương\n"
            "x = int(input())\n"
            "d = 8 * x + 1\n"
            "can = int(d ** 0.5)\n"
            "while can * can < d:\n"
            "    can += 1\n"
            "while can * can > d:\n"
            "    can -= 1\n"
            "\n"
            "if can * can == d:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "x = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("14", 1),
            ("15", 1),
            ("990", 1),
            ("5050", 2),
            ("125250", 2),
            ("499500", 2),
            ("998991", 2),
            ("999000", 2),
            ("1000000", 2),
        ],
    },

    # 17. DS016
    {
        "id": "DS016",
        "title": "Số thứ K chia hết cho A hoặc B",
        "filename": "BOITHUK.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hội thao công nghệ tại Trường Tiểu học Huỳnh Ngọc Huệ có đường ray tàu "
            "đồ chơi với các cột mốc đánh số từ 1 trở đi. Cứ mỗi cột chia hết cho A "
            "gắn cờ đỏ, mỗi cột chia hết cho B gắn cờ xanh; cột chia hết cho cả hai "
            "gắn hai cờ nhưng chỉ tính một trạm dừng. Đoàn tàu chỉ dừng tại các trạm "
            "có ít nhất một lá cờ theo thứ tự tăng dần. Em hãy tìm số hiệu cột mốc "
            "ứng với trạm dừng thứ K của đoàn tàu."
        ),
        "requirement": (
            "Xét dãy tăng dần gồm mọi số nguyên dương chia hết cho A hoặc chia hết "
            "cho B. Tìm số đứng ở vị trí thứ K trong dãy đó."
        ),
        "inputDesc": "Gồm 3 dòng lần lượt ghi ba số nguyên dương A, B và K.",
        "outputDesc": "In ra một số nguyên là số thứ K trong dãy.",
        "constraints": "1 <= A, B <= 10^5; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1 000; 1 <= K <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B <= 10^5; 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "2\n3\n5",
                "explanation": (
                    "Các số nguyên dương chia hết cho 2 hoặc 3 xếp tăng dần bắt đầu là "
                    "2, 3, 4, 6, 8, 9. "
                    "Số đứng ở vị trí thứ 5 trong dãy chính là 8 nên in 8."
                ),
            },
            {
                "input": "4\n6\n7",
                "explanation": (
                    "Dãy các bội của 4 hoặc 6 tăng dần gồm 4, 6, 8, 12, 16, 18, 20. "
                    "Chú ý số 12 chỉ được tính một lần, do đó số ở vị trí thứ 7 là 20."
                ),
            },
        ],
        "solution": (
            "# Dùng tìm kiếm nhị phân kết hợp bao hàm loại trừ theo bội chung nhỏ nhất\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "k = int(input())\n"
            "\n"
            "u = a\n"
            "v = b\n"
            "while v != 0:\n"
            "    u, v = v, u % v\n"
            "bcnn = (a // u) * b\n"
            "\n"
            "trai = 1\n"
            "phai = min(a, b) * k\n"
            "while trai < phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    so_luong = giua // a + giua // b - giua // bcnn\n"
            "    if so_luong >= k:\n"
            "        phai = giua\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "print(trai)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2\n3\n5", 1),
            ("4\n6\n7", 1),
            ("5\n5\n10", 1),
            ("1\n999\n100000", 1),
            ("3\n5\n1000000000", 2),
            ("12\n18\n1000000000000", 2),
            ("99991\n99989\n1000000000000", 2),
            ("100000\n100000\n1000000000000", 2),
            ("7\n11\n987654321012", 2),
            ("25000\n40000\n500000000000", 2),
        ],
    },

    # 18. DS017
    {
        "id": "DS017",
        "title": "Hàng số lẻ trên bảng đèn",
        "filename": "HANGSOLE.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Mặt tiền Trung tâm Hành chính Đà Nẵng buổi tối trình chiếu bảng số hình "
            "tháp rất nổi bật. Các số lẻ dương 1, 3, 5, 7, 9, 11 và tiếp tục mãi được "
            "sắp theo từng hàng ngang từ trên xuống. Hàng một có 1 số là 1; hàng hai "
            "có 2 số là 3 và 5; hàng ba có 3 số là 7, 9 và 11; hàng thứ K chứa đúng K "
            "số lẻ liên tiếp. Bạn Khoa lớp 5A muốn biết số đầu tiên cùng tổng các số "
            "trên hàng thứ K khi K rất lớn. Em hãy giúp Khoa tính nhanh."
        ),
        "requirement": (
            "Xếp dãy các số lẻ dương liên tiếp vào các hàng sao cho hàng thứ K chứa "
            "đúng K số. Tìm số đầu tiên và tổng tất cả các số trên hàng thứ K."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương K.",
        "outputDesc": (
            "Gồm hai dòng: dòng đầu in số đầu tiên của hàng thứ K; "
            "dòng thứ hai in tổng các số nằm trên hàng thứ K."
        ),
        "constraints": "1 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 10^6.",
            "Subtest 2 (60%): 1 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Hàng 1 là [1], hàng 2 là [3, 5] và hàng 3 gồm ba số lẻ [7, 9, 11]. "
                    "Số đầu tiên trên hàng 3 là 7, còn tổng ba số bằng 7 + 9 + 11 = 27. "
                    "Chương trình vì thế in 7 ở dòng đầu và 27 ở dòng hai."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Tiếp sau số 11 ở cuối hàng 3, hàng 4 chứa bốn số lẻ [13, 15, 17, 19]. "
                    "Số đầu tiên là 13 và tổng của chúng bằng 13 + 15 + 17 + 19 = 64."
                ),
            },
        ],
        "solution": (
            "# Hàng thứ K bắt đầu ở số K*K - K + 1 và có tổng đúng bằng K^3\n"
            "k = int(input())\n"
            "so_dau = k * k - k + 1\n"
            "tong_hang = k * k * k\n"
            "print(so_dau)\n"
            "print(tong_hang)"
        ),
        "starterCode": (
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("3", 1),
            ("1000000", 1),
            ("2000000", 2),
            ("12345678", 2),
            ("100000000", 2),
            ("500000000", 2),
            ("999999999", 2),
            ("1000000000", 2),
        ],
    },

    # 19. DS018
    {
        "id": "DS018",
        "title": "Tổng thương nguyên chia liên tiếp",
        "filename": "TONGTHUONG.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đội tuyển học sinh giỏi Tin học phường Sơn Trà đang tìm hiểu một bài toán "
            "thú vị về phép chia nguyên. Cho kho có N viên bi thủy tinh đem chia đều "
            "thử vào i hộp với mọi số lượng hộp i lần lượt từ 1 đến N. Ở mỗi phương "
            "án chia, người ta ghi lại số bi tối đa mỗi hộp nhận được rồi cộng toàn "
            "bộ N con số đó lại. Khi N lên tới một tỷ, việc cộng từng số sẽ chạy quá "
            "chậm. Em hãy lập trình tính tổng đó thật nhanh."
        ),
        "requirement": (
            "Cho số nguyên dương N, tính tổng T = (N // 1) + (N // 2) + ... + (N // N), "
            "trong đó // là phép chia lấy phần nguyên."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là giá trị tổng T.",
        "constraints": "1 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Các thương nguyên lần lượt là 4 // 1 = 4, 4 // 2 = 2, 4 // 3 = 1 "
                    "và 4 // 4 = 1. "
                    "Cộng bốn giá trị lại ta thu được 4 + 2 + 1 + 1 = 8 nên in 8."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Ta tính từng số hạng 6 // 1 = 6, 6 // 2 = 3, 6 // 3 = 2, 6 // 4 = 1, "
                    "6 // 5 = 1 và 6 // 6 = 1. "
                    "Tổng tất cả bằng 6 + 3 + 2 + 1 + 1 + 1 = 14."
                ),
            },
        ],
        "solution": (
            "# Gom nhóm các chỉ số i có cùng thương nguyên q = N // i để chạy O(căn N)\n"
            "n = int(input())\n"
            "tong = 0\n"
            "i = 1\n"
            "while i <= n:\n"
            "    q = n // i\n"
            "    j = n // q\n"
            "    tong += q * (j - i + 1)\n"
            "    i = j + 1\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("4", 1),
            ("6", 1),
            ("100000", 1),
            ("1000000", 2),
            ("12345678", 2),
            ("100000000", 2),
            ("500000000", 2),
            ("999999999", 2),
            ("1000000000", 2),
        ],
    },

    # 20. CK011
    {
        "id": "CK011",
        "title": "Vòng quay năm sắc màu",
        "filename": "BANHXEMAU.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tại hội trại xuân Trường Tiểu học Huỳnh Ngọc Huệ, gian hàng ném vòng đặt "
            "chiếc bánh xe gỗ chia đều 5 ô màu theo vòng thứ tự: ô 1 là DO, ô 2 là "
            "VANG, ô 3 là XANH, ô 4 là TIM và ô 5 là CAM. Ban đầu mũi tên chỉ đúng ô "
            "màu số S. Khi quay bánh xe, các ô lần lượt đi qua mũi tên thêm đúng K "
            "nấc theo chiều tăng dần rồi vòng lại ô 1 sau ô 5. Em hãy cho biết kim "
            "dừng ở màu nào."
        ),
        "requirement": (
            "Biết 5 màu xếp vòng tròn theo thứ tự 1: DO, 2: VANG, 3: XANH, 4: TIM, "
            "5: CAM. Bắt đầu từ ô S và tiến thêm K nấc, xác định tên màu dừng lại."
        ),
        "inputDesc": (
            "Gồm hai dòng: dòng đầu ghi vị trí ban đầu S, dòng thứ hai ghi số nấc K."
        ),
        "outputDesc": (
            "In ra tên màu dừng lại (một trong năm từ DO, VANG, XANH, TIM, CAM)."
        ),
        "constraints": "1 <= S <= 5; 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 5; 1 <= K <= 100.",
            "Subtest 2 (60%): 1 <= S <= 5; 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "2\n4",
                "explanation": (
                    "Bắt đầu từ ô 2 (VANG), tiến 4 nấc lần lượt qua ô 3 (XANH), ô 4 "
                    "(TIM), ô 5 (CAM) rồi vòng về ô 1 (DO). "
                    "Mũi tên dừng lại ở ô 1 nên chương trình in DO."
                ),
            },
            {
                "input": "5\n8",
                "explanation": (
                    "Từ ô 5 (CAM), quay 5 nấc sẽ trở lại đúng ô 5, sau đó tiến thêm "
                    "3 nấc nữa qua ô 1, ô 2 đến ô 3. "
                    "Ô số 3 mang màu XANH nên kết quả là XANH."
                ),
            },
        ],
        "solution": (
            "# Tính vị trí mới theo phép chia lấy dư cho 5 màu\n"
            "s = int(input())\n"
            "k = int(input())\n"
            "bang_mau = (\"DO\", \"VANG\", \"XANH\", \"TIM\", \"CAM\")\n"
            "chi_so = (s - 1 + k) % 5\n"
            "print(bang_mau[chi_so])"
        ),
        "starterCode": (
            "s = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("2\n4", 1),
            ("5\n8", 1),
            ("3\n100", 1),
            ("1\n999999", 2),
            ("4\n1000000", 2),
            ("5\n500001", 2),
            ("2\n777777", 2),
            ("3\n654321", 2),
            ("5\n1000000", 2),
        ],
    },

    # 21. CK012
    {
        "id": "CK012",
        "title": "Đếm giây sáng của dây đèn nháy",
        "filename": "GIAYDENSANG.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuẩn bị lễ đón năm học mới tại Trường Tiểu học Huỳnh Ngọc Huệ, bác bảo vệ mắc "
            "một dây đèn LED trang trí dọc cổng trường. Bộ điều khiển lập trình dây "
            "đèn hoạt động lặp đi lặp lại theo chu kỳ hai pha cố định: bật sáng liên "
            "tục trong A giây rồi tắt nghỉ suốt B giây. Từ giây thứ 1 đến hết giây "
            "thứ A đèn sáng, từ giây A + 1 đến hết giây A + B đèn tắt, sau đó lặp "
            "lại y hệt. Em hãy tính tổng số giây dây đèn sáng trong T giây hoạt động "
            "đầu tiên."
        ),
        "requirement": (
            "Một dây đèn sáng A giây rồi tắt B giây lặp lại liên tục bắt đầu từ pha "
            "sáng. Tính tổng số giây đèn sáng trong T giây đầu tiên."
        ),
        "inputDesc": "Gồm 3 dòng lần lượt ghi ba số nguyên dương A, B và T.",
        "outputDesc": "In ra một số nguyên là tổng số giây đèn sáng.",
        "constraints": "1 <= A, B, T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, T <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B, T <= 10^6.",
        ],
        "examples": [
            {
                "input": "3\n2\n12",
                "explanation": (
                    "Mỗi chu kỳ dài 3 + 2 = 5 giây chứa 3 giây đèn sáng. "
                    "Trong 12 giây có 2 chu kỳ trọn vẹn cho 2 x 3 = 6 giây sáng và "
                    "còn dư 2 giây đầu của chu kỳ mới đều đang sáng. "
                    "Tổng số giây đèn sáng là 6 + 2 = 8."
                ),
            },
            {
                "input": "4\n3\n18",
                "explanation": (
                    "Một chu kỳ kéo dài 4 + 3 = 7 giây gồm 4 giây sáng và 3 giây tắt. "
                    "Trong 18 giây có 2 chu kỳ đầy đủ (được 8 giây sáng) và dư 4 giây "
                    "đầu của chu kỳ tiếp theo đều đang sáng. "
                    "Tổng số giây đèn sáng bằng 8 + 4 = 12."
                ),
            },
        ],
        "solution": (
            "# Chia T thành số chu kỳ trọn vẹn (A + B) và phần dư cuối\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "t = int(input())\n"
            "chu_ky = a + b\n"
            "so_ck = t // chu_ky\n"
            "phan_du = t % chu_ky\n"
            "tong_sang = so_ck * a + min(phan_du, a)\n"
            "print(tong_sang)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "t = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n2\n12", 1),
            ("4\n3\n18", 1),
            ("5\n5\n3", 1),
            ("1\n1\n1000", 1),
            ("100\n200\n1000000", 2),
            ("1\n999999\n1000000", 2),
            ("999999\n1\n1000000", 2),
            ("500000\n500000\n750000", 2),
            ("123\n456\n987654", 2),
            ("1000000\n1000000\n1000000", 2),
        ],
    },

    # 22. CK013
    {
        "id": "CK013",
        "title": "Ba chiếc chuông cùng ngân vang",
        "filename": "BACHUONGREO.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong phòng trưng bày âm nhạc dân gian Trường Tiểu học Huỳnh Ngọc Huệ "
            "có lắp ba chiếc chuông gió gõ theo nhịp đều đặn. Đúng giây 0, cả ba chuông "
            "cùng vang một hồi dài. Sau đó chiếc một gõ lại sau mỗi A giây, chiếc hai "
            "sau mỗi B giây và chiếc ba sau mỗi C giây. Bạn Huyền muốn biết giây dương "
            "đầu tiên cả ba chuông cùng gõ lại và số lần cả ba cùng vang từ giây 1 đến "
            "giây T. Em hãy giúp Huyền tính hai kết quả này."
        ),
        "requirement": (
            "Cho chu kỳ A, B, C giây của ba chiếc chuông cùng reo tại giây 0 và mốc "
            "thời gian T. Tìm giây dương đầu tiên cả ba cùng reo và số lần cả ba cùng "
            "reo trong khoảng từ giây 1 đến giây T."
        ),
        "inputDesc": "Gồm 4 dòng lần lượt ghi bốn số nguyên dương A, B, C và T.",
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi dấu cách: giây đầu tiên "
            "tiếp theo cả ba cùng reo và số lần cùng reo trong [1, T]."
        ),
        "constraints": "1 <= A, B, C <= 1 000; 1 <= T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 50; 1 <= T <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B, C <= 1 000; 1 <= T <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n6\n8\n60",
                "explanation": (
                    "Bội chung nhỏ nhất của 4, 6 và 8 là 24 nên giây dương đầu tiên "
                    "cả ba chuông cùng gõ là giây 24. "
                    "Từ giây 1 đến giây 60, cả ba cùng gõ tại giây 24 và giây 48, "
                    "tức là đúng 2 lần nên in 24 2."
                ),
            },
            {
                "input": "3\n5\n6\n100",
                "explanation": (
                    "Bội chung nhỏ nhất của 3, 5 và 6 bằng 30. "
                    "Trong 100 giây đầu, cả ba chuông cùng vang vào các giây 30, 60 "
                    "và 90 nên có 3 lần, chương trình in 30 3."
                ),
            },
        ],
        "solution": (
            "# Tìm bội chung nhỏ nhất của A và B, rồi tiếp tục tìm với C\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "c = int(input())\n"
            "t = int(input())\n"
            "\n"
            "x = a\n"
            "y = b\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "ab = (a // x) * b\n"
            "\n"
            "x = ab\n"
            "y = c\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "bcnn = (ab // x) * c\n"
            "\n"
            "so_lan = t // bcnn\n"
            "print(bcnn, so_lan)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "c = int(input())\n"
            "t = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n6\n8\n60", 1),
            ("3\n5\n6\n100", 1),
            ("1\n1\n1\n100", 1),
            ("12\n18\n24\n50", 1),
            ("10\n15\n25\n1000000", 2),
            ("100\n200\n300\n1000000", 2),
            ("99\n100\n101\n1000000", 2),
            ("997\n991\n983\n1000000", 2),
            ("420\n630\n840\n999999", 2),
            ("1000\n1000\n1000\n1000000", 2),
        ],
    },

    # 23. CK014
    {
        "id": "CK014",
        "title": "Độ dài chu kỳ máy tạo mã số",
        "filename": "DOANCHUKY.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Câu lạc bộ Lập trình nhí Trường Tiểu học Huỳnh Ngọc Huệ chế tạo bộ sinh "
            "mã số tự động theo công thức đơn giản. Từ giá trị ban đầu X0, mỗi giây "
            "máy tính số kế tiếp bằng (A * x_n + B) chia lấy dư cho M. Do mọi giá "
            "trị đều nằm từ 0 đến M - 1, dãy số chắc chắn sẽ đi vào một vòng tuần "
            "hoàn cố định. Các bạn nhỏ muốn biết vòng lặp cố định đó chứa đúng bao "
            "nhiêu số. Em hãy viết chương trình tìm độ dài chu kỳ lặp lại."
        ),
        "requirement": (
            "Cho X0, A, B, M và dãy x_{n+1} = (A * x_n + B) mod M. Tìm độ dài phần "
            "chu kỳ lặp lại của dãy số."
        ),
        "inputDesc": (
            "Gồm 4 dòng lần lượt chứa bốn số nguyên X0, A, B và M."
        ),
        "outputDesc": "In ra một số nguyên là độ dài chu kỳ lặp lại của dãy.",
        "constraints": "0 <= X0 < M; 2 <= M <= 2 000; 1 <= A, B <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M <= 100.",
            "Subtest 2 (60%): 2 <= M <= 2 000.",
        ],
        "examples": [
            {
                "input": "1\n2\n1\n7",
                "explanation": (
                    "Bắt đầu từ 1, các giá trị tiếp theo lần lượt là (2 x 1 + 1) mod 7 = 3, "
                    "(2 x 3 + 1) mod 7 = 0 và (2 x 0 + 1) mod 7 = 1. "
                    "Số 1 quay trở lại ngay sau 3 bước nên chu kỳ lặp lại có độ dài 3."
                ),
            },
            {
                "input": "0\n3\n1\n8",
                "explanation": (
                    "Từ x_0 = 0, các số hạng tiếp theo theo công thức (3x + 1) mod 8 "
                    "lần lượt là 1, 4, 5 rồi quay trở lại 0. "
                    "Vòng lặp 0, 1, 4, 5 gồm 4 số nên chương trình in ra 4."
                ),
            },
        ],
        "solution": (
            "# Đánh dấu thời điểm xuất hiện đầu tiên của mỗi giá trị trong mảng\n"
            "x0 = int(input())\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "m = int(input())\n"
            "\n"
            "thoi_diem = [-1] * m\n"
            "buoc = 0\n"
            "x = x0 % m\n"
            "while thoi_diem[x] == -1:\n"
            "    thoi_diem[x] = buoc\n"
            "    x = (a * x + b) % m\n"
            "    buoc += 1\n"
            "\n"
            "print(buoc - thoi_diem[x])"
        ),
        "starterCode": (
            "x0 = int(input())\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "m = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n2\n1\n7", 1),
            ("1\n2\n2\n6", 1),
            ("0\n3\n1\n16", 1),
            ("5\n7\n3\n97", 1),
            ("1\n5\n1\n256", 2),
            ("12\n17\n23\n1000", 2),
            ("0\n13\n7\n1024", 2),
            ("42\n99\n101\n1999", 2),
            ("3\n6\n9\n2000", 2),
            ("999\n1000\n999\n2000", 2),
        ],
    },

    # 24. CK015
    {
        "id": "CK015",
        "title": "Số bóng đèn được bật trên vòng",
        "filename": "VONGDENSO.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Vòng quay Mặt Trời bên sông Hàn được trang trí bằng một vành tròn gồm N "
            "bóng đèn đánh số liên tiếp từ 1 đến N theo chiều kim đồng hồ. Ban đầu "
            "bóng số 1 bật sáng. Cứ sau mỗi giây, tín hiệu điều khiển nhảy tiến thêm "
            "đúng K bóng theo chiều kim đồng hồ để bật sáng bóng tiếp theo, lặp đi "
            "lặp lại mãi mãi. Ban kỹ thuật muốn kiểm tra xem sau một thời gian thật "
            "dài sẽ có bao nhiêu bóng đèn khác nhau từng được bật sáng ít nhất một "
            "lần. Em hãy viết chương trình tính nhanh con số đó."
        ),
        "requirement": (
            "Trên vòng tròn có N bóng đèn đánh số từ 1 đến N. Bắt đầu từ bóng 1, mỗi "
            "bước nhảy tiến đúng K bóng theo vòng tròn. Đếm số bóng đèn khác nhau "
            "được ghé qua ít nhất một lần."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương N và K.",
        "outputDesc": (
            "In ra một số nguyên là số bóng đèn khác nhau được chiếu sáng ít nhất "
            "một lần."
        ),
        "constraints": "1 <= N, K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, K <= 10^6.",
            "Subtest 2 (60%): 1 <= N, K <= 10^12.",
        ],
        "examples": [
            {
                "input": "6\n4",
                "explanation": (
                    "Từ bóng 1 nhảy tiến 4 bóng đến bóng 5, tiếp tục tiến 4 bóng sang "
                    "bóng 3 rồi quay lại bóng 1. "
                    "Như vậy chỉ có đúng 3 bóng khác nhau là 1, 5 và 3 được bật sáng."
                ),
            },
            {
                "input": "8\n3",
                "explanation": (
                    "Bắt đầu từ bóng 1 và nhảy bước 3 ta lần lượt đi qua các bóng 1, "
                    "4, 7, 2, 5, 8, 3, 6 rồi mới trở về 1. "
                    "Tất cả 8 bóng đều được bật sáng ít nhất một lần nên in 8."
                ),
            },
        ],
        "solution": (
            "# Số bóng đèn khác nhau được chiếu sáng bằng N chia cho ƯCLN(N, K)\n"
            "n = int(input())\n"
            "k = int(input())\n"
            "p = n\n"
            "q = k\n"
            "while q != 0:\n"
            "    p, q = q, p % q\n"
            "print(n // p)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n4", 1),
            ("8\n3", 1),
            ("10\n10", 1),
            ("1000000\n250000", 1),
            ("1000000000000\n1", 2),
            ("1000000000000\n1000000000000", 2),
            ("1000000000000\n400000000000", 2),
            ("999999999989\n123456789012", 2),
            ("720720720720\n360360360360", 2),
            ("987654321000\n123456789000", 2),
        ],
    },

    # 25. CK016
    {
        "id": "CK016",
        "title": "Phát phiếu khuyến học theo tuần",
        "filename": "PHATPHIEUTUAN.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Quỹ Khuyến học thành phố Đà Nẵng triển khai chiến dịch phát phiếu tặng "
            "sách tại nhà văn hóa phường theo lịch cố định bảy ngày trong tuần. Số "
            "phiếu phát ra vào Thứ Hai đến Chủ Nhật lần lượt là d1, d2, d3, d4, d5, "
            "d6, d7 và lặp lại đều đặn qua từng tuần. Chiến dịch khởi động vào ngày "
            "thứ S trong tuần (quy ước 1 là Thứ Hai đến 7 là Chủ Nhật) và diễn ra "
            "liên tục trong đúng N ngày. Em hãy tính tổng số phiếu đã phát và cho "
            "biết ngày cuối cùng của chiến dịch rơi vào thứ mấy."
        ),
        "requirement": (
            "Biết số phiếu phát mỗi ngày trong tuần d1..d7, ngày bắt đầu S (1..7) và "
            "số ngày thực hiện liên tiếp N. Tính tổng số phiếu đã phát trong N ngày "
            "và xác định ngày thứ mấy trong tuần (1..7) kết thúc đợt phát."
        ),
        "inputDesc": (
            "Gồm 3 dòng: dòng 1 chứa 7 số nguyên dương d1..d7 cách nhau bởi dấu cách; "
            "dòng 2 chứa số nguyên S; dòng 3 chứa số nguyên dương N."
        ),
        "outputDesc": (
            "Gồm hai dòng: dòng đầu in tổng số phiếu đã phát; "
            "dòng thứ hai in số nguyên từ 1 đến 7 chỉ ngày trong tuần kết thúc đợt phát."
        ),
        "constraints": "1 <= d1..d7 <= 10^4; 1 <= S <= 7; 1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "10 12 8 15 10 20 5\n6\n4",
                "explanation": (
                    "Đợt phát bắt đầu từ ngày 6 (Thứ Bảy) và kéo dài 4 ngày gồm ngày 6, "
                    "ngày 7, ngày 1 và ngày 2. "
                    "Tổng số phiếu bằng 20 + 5 + 10 + 12 = 47 và ngày kết thúc là ngày 2."
                ),
            },
            {
                "input": "5 6 7 8 9 10 11\n2\n10",
                "explanation": (
                    "Trong 10 ngày có một tuần trọn vẹn phát được 5 + 6 + 7 + 8 + 9 + 10 "
                    "+ 11 = 56 phiếu và còn dư 3 ngày là ngày 2, ngày 3, ngày 4 phát thêm "
                    "6 + 7 + 8 = 21 phiếu. "
                    "Vậy tổng cộng phát 77 phiếu và kết thúc vào ngày 4."
                ),
            },
        ],
        "solution": (
            "# Tách N ngày thành số tuần trọn vẹn và phần dư tối đa 6 ngày\n"
            "phieu = list(map(int, input().split()))\n"
            "s = int(input())\n"
            "n = int(input())\n"
            "\n"
            "tong_tuan = sum(phieu)\n"
            "so_tuan = n // 7\n"
            "ngay_du = n % 7\n"
            "tong_phieu = so_tuan * tong_tuan\n"
            "\n"
            "bat_dau = s - 1\n"
            "for i in range(ngay_du):\n"
            "    tong_phieu += phieu[(bat_dau + i) % 7]\n"
            "\n"
            "ngay_cuoi = (bat_dau + n - 1) % 7 + 1\n"
            "print(tong_phieu)\n"
            "print(ngay_cuoi)"
        ),
        "starterCode": (
            "phieu = list(map(int, input().split()))\n"
            "s = int(input())\n"
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 12 8 15 10 20 5\n6\n4", 1),
            ("5 6 7 8 9 10 11\n2\n10", 1),
            ("100 200 300 400 500 600 700\n1\n1", 1),
            ("10 10 10 10 10 10 10\n7\n7", 1),
            ("12 34 56 78 90 11 22\n3\n1000000", 2),
            ("10000 10000 10000 10000 10000 10000 10000\n1\n1000000000000", 2),
            ("1 2 3 4 5 6 7\n7\n1000000000000", 2),
            ("999 888 777 666 555 444 333\n5\n987654321012", 2),
            ("100 50 25 12 6 3 1\n4\n700000000000", 2),
            ("45 67 89 12 34 56 78\n6\n999999999999", 2),
        ],
    },
]
