# -*- coding: utf-8 -*-
"""
Đợt 4a: 25 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Thuộc 4 dạng: so-hoc, chu-so, day-so, chu-ky.
"""

PROBLEMS = [
    # 1. SH018
    {
        "id": "SH018",
        "title": "Cặp thẻ nguyên tố cùng nhau",
        "filename": "NGUYENTOCUNG.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, câu lạc bộ Toán vui Trường Tiểu học Huỳnh Ngọc Huệ mở "
            "hội thi ghép thẻ số tại sảnh Cung Thiếu nhi Đà Nẵng. Mỗi đội chơi "
            "bốc ngẫu nhiên hai tấm thẻ gỗ khắc hai số tự nhiên A và B rồi đặt "
            "lên bàn giám khảo. Hai tấm thẻ chỉ được xem là hợp cặp khi chúng "
            "không có ước chung nguyên dương nào lớn hơn một. Bạn Bảo Ngọc lớp "
            "5B vừa rút xong cặp thẻ mới và muốn kiểm chứng ngay kết quả. Hãy "
            "viết chương trình giúp Ngọc xác định cặp thẻ ấy có đạt chuẩn không."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B, kiểm tra xem A và B có nguyên tố cùng "
            "nhau (ước chung lớn nhất bằng 1) hay không."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương A và B.",
        "outputDesc": "In ra YES nếu A và B nguyên tố cùng nhau, ngược lại in ra NO.",
        "constraints": "1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "14\n25",
                "explanation": (
                    "Các ước nguyên dương của 14 là 1, 2, 7, 14 còn các ước của 25 là 1, 5, 25. "
                    "Hai số này chỉ có duy nhất ước chung bằng 1 nên chúng nguyên tố cùng nhau. "
                    "Vì vậy chương trình in YES."
                ),
            },
            {
                "input": "18\n24",
                "explanation": (
                    "Số 18 và số 24 đều chia hết cho 2, 3 và 6 nên ước chung lớn nhất bằng 6. "
                    "Do ước chung lớn nhất khác 1, hai số không nguyên tố cùng nhau. "
                    "Bởi thế chương trình in NO."
                ),
            },
        ],
        "solution": (
            "# Dùng thuật toán Euclid tìm ước chung lớn nhất rồi so sánh với 1\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "x = a\n"
            "y = b\n"
            "while y > 0:\n"
            "    du = x % y\n"
            "    x = y\n"
            "    y = du\n"
            "\n"
            "if x == 1:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("1\n999", 1),
            ("14\n25", 1),
            ("18\n24", 1),
            ("1000\n1000", 2),
            ("999983\n999979", 2),
            ("524288\n1000000", 2),
            ("123456\n654321", 2),
            ("999999\n1000000", 2),
            ("777777\n142857", 2),
        ],
    },

    # 2. SH019
    {
        "id": "SH019",
        "title": "Chữ số khác không tận cùng của giai thừa",
        "filename": "CHUSOKHAC0GT.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong tiết sinh hoạt câu lạc bộ Tin học tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Thanh Khê, cô giáo giới thiệu về tích giai thừa của số nguyên dương N, "
            "được tính bằng tích mọi số nguyên dương từ 1 đến N. Khi N lớn, kết quả giai "
            "thừa của N có rất nhiều chữ số 0 ở tận cùng khiến học sinh khó quan sát. Bạn "
            "Gia Huy lớp 4A nhận thử thách tìm chữ số tận cùng khác 0 của giai thừa N mà "
            "không cần in toàn bộ tích khổng lồ này. Hãy lập trình xác định nhanh chữ số đó."
        ),
        "requirement": (
            "Tìm chữ số khác 0 ở hàng thấp nhất (tận cùng bên phải) của N! = 1 x 2 x ... x N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một chữ số từ 1 đến 9 là chữ số khác 0 tận cùng của N!.",
        "constraints": "1 <= N <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Giai thừa của 5 bằng 1 x 2 x 3 x 4 x 5 = 120. "
                    "Bỏ chữ số 0 ở tận cùng bên phải đi, chữ số đầu tiên khác 0 là 2. "
                    "Do đó kết quả cần tìm bằng 2."
                ),
            },
            {
                "input": "7",
                "explanation": (
                    "Ta tính 7! = 1 x 2 x 3 x 4 x 5 x 6 x 7 = 5040. "
                    "Khi loại bỏ chữ số 0 ở hàng đơn vị, chữ số tận cùng còn lại là 4. "
                    "Vậy đáp án đúng cho N = 7 là 4."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N, khởi tạo chữ số tận cùng kq = 1 cùng hai biến đếm thừa số 2 (dem2 = 0) và thừa số 5 (dem5 = 0).",
            "Duyệt từng số i từ 1 đến N: tách hết thừa số 2 để cộng vào dem2, tách hết thừa số 5 để cộng vào dem5, rồi nhân phần còn lại vào kq và lấy dư cho 10.",
            "Vì mỗi cặp (2, 5) tạo ra một số 0 ở cuối nên chỉ còn dư (dem2 - dem5) thừa số 2; nhân kq với 2 đúng (dem2 - dem5) lần và luôn giữ lại chữ số cuối (chia lấy dư 10).",
            "In ra giá trị kq là chữ số khác 0 tận cùng của N!.",
        ],
        "solution": (
            "# Tách riêng thừa số 2 và 5 khi nhân từ 1 đến N để tránh số 0 tận cùng\n"
            "n = int(input())\n"
            "kq = 1\n"
            "dem2 = 0\n"
            "dem5 = 0\n"
            "for i in range(1, n + 1):\n"
            "    x = i\n"
            "    while x % 2 == 0:\n"
            "        dem2 += 1\n"
            "        x //= 2\n"
            "    while x % 5 == 0:\n"
            "        dem5 += 1\n"
            "        x //= 5\n"
            "    kq = (kq * x) % 10\n"
            "# Nhân bù số thừa số 2 còn thừa sau khi ghép cặp với thừa số 5\n"
            "for _ in range(dem2 - dem5):\n"
            "    kq = (kq * 2) % 10\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("5", 1),
            ("10", 1),
            ("20", 1),
            ("25", 2),
            ("100", 2),
            ("512", 2),
            ("2026", 2),
            ("7777", 2),
            ("10000", 2),
        ],
    },

    # 3. SH020
    {
        "id": "SH020",
        "title": "Cặp số nguyên tố sinh đôi đầu tiên",
        "filename": "NGUYENTOSINHDOI.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu, nhóm học sinh yêu toán Trường Tiểu học Huỳnh Ngọc Huệ "
            "cùng nhau trang trí bảng tin lớp bằng hai hàng đèn led song song dọc "
            "hành lang. Cô chủ nhiệm quy ước một cặp số nguyên tố hơn kém nhau "
            "đúng hai đơn vị được gọi là cặp số nguyên tố sinh đôi. Cho trước mốc "
            "số nguyên dương N, nhóm cần chọn cặp số nguyên tố sinh đôi nhỏ nhất "
            "sao cho số bé hơn trong cặp không nhỏ hơn N để gắn lên đôi bóng đèn "
            "chính giữa. Bạn Minh Khôi nhờ em viết chương trình tìm cặp số ấy."
        ),
        "requirement": (
            "Tìm cặp số nguyên tố sinh đôi (p, p + 2) đầu tiên sao cho cả p và p + 2 "
            "đều là số nguyên tố và p >= N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên p và p + 2 trên cùng một dòng, cách nhau bởi một dấu cách.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Xét các số từ 4 trở đi, số 5 và số 7 đều là số nguyên tố và hơn kém nhau đúng 2. "
                    "Không có cặp số nguyên tố sinh đôi nào bắt đầu từ 4. "
                    "Do đó cặp đầu tiên thỏa mãn là 5 và 7."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Số 15 là hợp số, số 16 là số chẵn nên không phải số nguyên tố. "
                    "Đến số 17 thì cả 17 và 19 đều là số nguyên tố cách nhau 2 đơn vị. "
                    "Vì vậy chương trình in ra 17 19."
                ),
            },
        ],
        "solution": (
            "# Duyệt từ số lẻ đầu tiên >= max(3, N) và kiểm tra cả p lẫn p + 2 là nguyên tố\n"
            "n = int(input())\n"
            "p = n\n"
            "if p < 3:\n"
            "    p = 3\n"
            "if p % 2 == 0:\n"
            "    p += 1\n"
            "\n"
            "while True:\n"
            "    ok1 = True\n"
            "    d = 3\n"
            "    while d * d <= p:\n"
            "        if p % d == 0:\n"
            "            ok1 = False\n"
            "            break\n"
            "        d += 2\n"
            "    if ok1:\n"
            "        q = p + 2\n"
            "        ok2 = True\n"
            "        d = 3\n"
            "        while d * d <= q:\n"
            "            if q % d == 0:\n"
            "                ok2 = False\n"
            "                break\n"
            "            d += 2\n"
            "        if ok2:\n"
            "            print(p, q)\n"
            "            break\n"
            "    p += 2"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("14", 1),
            ("1000", 1),
            ("2025", 2),
            ("10000", 2),
            ("35000", 2),
            ("75000", 2),
            ("99900", 2),
            ("100000", 2),
        ],
    },

    # 4. SH021
    {
        "id": "SH021",
        "title": "Đếm số phong phú trên kệ sách",
        "filename": "SOPHONGPHU.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại phòng đọc thiếu nhi Thư viện Khoa học Tổng hợp Đà Nẵng bên bờ "
            "sông Hàn, các đầu sách truyện tranh được đánh mã số liên tiếp từ 1 "
            "đến N. Cô thủ thư giới thiệu một khái niệm số học khá thú vị: số "
            "nguyên dương k gọi là số phong phú nếu tổng toàn bộ các ước nguyên "
            "dương nhỏ hơn k lớn hơn chính k. Bạn Thảo Vy Trường Tiểu học Huỳnh Ngọc Huệ "
            "Ngọc Huệ muốn thống kê xem trên kệ sách có bao nhiêu cuốn mang mã "
            "số phong phú. Em hãy viết mã lệnh giúp Vy đếm thật nhanh."
        ),
        "requirement": (
            "Đếm có bao nhiêu số tự nhiên từ 1 đến N là số phong phú (tổng các ước "
            "nguyên dương nhỏ hơn nó lớn hơn chính số đó)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng số phong phú trong đoạn từ 1 đến N.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "20",
                "explanation": (
                    "Trong đoạn từ 1 đến 20, số 12 có tổng ước thực sự là 1 + 2 + 3 + 4 + 6 = 16 > 12. "
                    "Tương tự, số 18 có tổng ước thực sự bằng 21 > 18 và số 20 có tổng ước thực sự bằng 22 > 20. "
                    "Các số còn lại đều không thỏa mãn nên có tất cả 3 số phong phú."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Xét các số từ 1 đến 15, chỉ duy nhất số 12 có tổng các ước nhỏ hơn nó là 16 lớn hơn 12. "
                    "Số 6 có tổng ước thực sự bằng 6 nên không lớn hơn chính nó. "
                    "Như vậy chỉ có đúng 1 số phong phú."
                ),
            },
        ],
        "solution": (
            "# Dùng sàng cộng dồn tổng các ước thực sự cho từng số từ 1 đến N\n"
            "n = int(input())\n"
            "tong_uoc = [0] * (n + 1)\n"
            "gioi_han = n // 2\n"
            "for d in range(1, gioi_han + 1):\n"
            "    boi = d * 2\n"
            "    while boi <= n:\n"
            "        tong_uoc[boi] += d\n"
            "        boi += d\n"
            "\n"
            "dem = 0\n"
            "for k in range(1, n + 1):\n"
            "    if tong_uoc[k] > k:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("11", 1),
            ("12", 1),
            ("1000", 1),
            ("2500", 2),
            ("10000", 2),
            ("25000", 2),
            ("50000", 2),
            ("80000", 2),
            ("100000", 2),
        ],
    },

    # 5. SH022
    {
        "id": "SH022",
        "title": "Đếm mã số nguyên tố cùng nhau",
        "filename": "HAMPHIEULER.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị cho lễ hội công nghệ học sinh phường Hải Châu, câu lạc bộ "
            "Tin học Trường Tiểu học Huỳnh Ngọc Huệ thiết kế một hệ thống phát "
            "thẻ dự thi đánh số từ 1 đến N. Ban giám khảo quy định những tấm "
            "thẻ đặc biệt phải mang số hiệu nguyên tố cùng nhau với tổng số thẻ "
            "N, tức là ước chung lớn nhất giữa số thẻ và N đúng bằng một. Do số "
            "lượng N trong mô phỏng rất lớn, cách đếm từng số không kịp thời "
            "gian. Hãy giúp đội của bạn Quốc An tính đúng số lượng thẻ đặc biệt."
        ),
        "requirement": (
            "Cho số nguyên dương N, đếm số lượng số tự nhiên k thỏa mãn 1 <= k <= N "
            "và ước chung lớn nhất của k với N bằng 1 (hàm phi Euler)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng số từ 1 đến N nguyên tố cùng nhau với N.",
        "constraints": "1 <= N <= 10^10.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^10.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Trong các số từ 1 đến 12, những số chỉ có ước chung bằng 1 với 12 gồm 1, 5, 7 và 11. "
                    "Mọi số còn lại đều chia hết cho 2 hoặc chia hết cho 3. "
                    "Tổng cộng có 4 số thỏa mãn yêu cầu."
                ),
            },
            {
                "input": "9",
                "explanation": (
                    "Các số từ 1 đến 9 không chia hết cho 3 là 1, 2, 4, 5, 7 và 8. "
                    "Cả 6 số này đều có ước chung lớn nhất với 9 bằng 1. "
                    "Bởi vậy chương trình in ra 6."
                ),
            },
        ],
        "solution": (
            "# Phân tích thừa số nguyên tố của N để áp dụng công thức hàm phi Euler\n"
            "n = int(input())\n"
            "kq = n\n"
            "con_lai = n\n"
            "if con_lai % 2 == 0:\n"
            "    while con_lai % 2 == 0:\n"
            "        con_lai //= 2\n"
            "    kq = kq // 2\n"
            "\n"
            "p = 3\n"
            "while p * p <= con_lai:\n"
            "    if con_lai % p == 0:\n"
            "        while con_lai % p == 0:\n"
            "            con_lai //= p\n"
            "        kq = kq // p * (p - 1)\n"
            "    p += 2\n"
            "\n"
            "if con_lai > 1:\n"
            "    kq = kq // con_lai * (con_lai - 1)\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("7", 1),
            ("36", 1),
            ("10000", 1),
            ("1000003", 2),
            ("1234567890", 2),
            ("8589934592", 2),
            ("9999999967", 2),
            ("9999999999", 2),
            ("10000000000", 2),
        ],
    },

    # 6. SH023
    {
        "id": "SH023",
        "title": "Phân tích thừa số mã khóa lớn",
        "filename": "PHANTICHTHUASO.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trong vòng chung kết sân chơi Tin học nhí tại phường Sơn Trà, đội "
            "Trường Tiểu học Huỳnh Ngọc Huệ nhận được một mật mã là số nguyên dương "
            "N rất lớn để mở kho báu mô phỏng. Để giải khóa, đội cần phân tích "
            "N thành tích các thừa số nguyên tố rồi điền hai thông số vào bảng "
            "điều khiển: số lượng thừa số nguyên tố khác nhau và tổng toàn bộ "
            "các số mũ trong dạng phân tích đó. Bạn Thanh Trúc rất mong em hỗ "
            "trợ viết chương trình tính nhanh hai thông số mở khóa."
        ),
        "requirement": (
            "Phân tích số nguyên dương N (N >= 2) thành tích các thừa số nguyên tố. "
            "Hãy tìm số lượng thừa số nguyên tố phân biệt và tổng số mũ của chúng "
            "(tổng số thừa số nguyên tố kể cả lặp)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "Gồm hai dòng: dòng 1 in số lượng thừa số nguyên tố phân biệt, "
            "dòng 2 in tổng các số mũ của chúng."
        ),
        "constraints": "2 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Phân tích số 12 ra thừa số nguyên tố ta được 12 = 2^2 * 3^1. "
                    "Có 2 thừa số nguyên tố phân biệt là 2 và 3. "
                    "Tổng các số mũ là 2 + 1 = 3 nên in dòng đầu 2 và dòng sau 3."
                ),
            },
            {
                "input": "36",
                "explanation": (
                    "Số 36 phân tích thành 2^2 * 3^2 với hai thừa số nguyên tố khác nhau là 2 và 3. "
                    "Tổng hai số mũ bằng 2 + 2 = 4. "
                    "Vì vậy hai dòng đáp án lần lượt là 2 và 4."
                ),
            },
        ],
        "solution": (
            "# Chia dần N cho 2 rồi các số lẻ để đếm số thừa số nguyên tố phân biệt và tổng số mũ\n"
            "n = int(input())\n"
            "so_pb = 0\n"
            "tong_mu = 0\n"
            "tam = n\n"
            "\n"
            "if tam % 2 == 0:\n"
            "    so_pb += 1\n"
            "    while tam % 2 == 0:\n"
            "        tong_mu += 1\n"
            "        tam //= 2\n"
            "\n"
            "d = 3\n"
            "while d * d <= tam:\n"
            "    if tam % d == 0:\n"
            "        so_pb += 1\n"
            "        while tam % d == 0:\n"
            "            tong_mu += 1\n"
            "            tam //= d\n"
            "    d += 2\n"
            "\n"
            "if tam > 1:\n"
            "    so_pb += 1\n"
            "    tong_mu += 1\n"
            "\n"
            "print(so_pb)\n"
            "print(tong_mu)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("30", 1),
            ("1024", 1),
            ("999983", 1),
            ("1000000", 2),
            ("742073813481", 2),
            ("549755813888", 2),
            ("999999999989", 2),
            ("999999000000", 2),
            ("1000000000000", 2),
        ],
    },

    # 7. CS018
    {
        "id": "CS018",
        "title": "Kiểm tra thẻ số Harshad",
        "filename": "SOHARSHAD.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Vào giờ ra chơi sáng thứ tư, góc toán học hành lang Trường Tiểu học "
            "Lý Tự Trọng trưng bày bộ thẻ đố mang tên số Harshad. Theo bảng giới "
            "thiệu của thầy phụ trách, một số nguyên dương được gọi là số Harshad "
            "nếu chính số đó chia hết cho tổng các chữ số của nó. Bạn Hoàng Nam "
            "lớp 5A chọn ngẫu nhiên một số N trên bảng thẻ và muốn kiểm tra xem "
            "đó có phải số Harshad không để nhận nhãn dán khen thưởng. Em hãy "
            "viết chương trình hỗ trợ Nam kiểm tra thật chính xác."
        ),
        "requirement": (
            "Kiểm tra xem số nguyên dương N có chia hết cho tổng các chữ số của "
            "chính nó (số Harshad) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số Harshad, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "18",
                "explanation": (
                    "Tổng các chữ số của 18 bằng 1 + 8 = 9. "
                    "Vì 18 chia hết cho 9 nên 18 thỏa mãn điều kiện số Harshad. "
                    "Do đó chương trình in YES."
                ),
            },
            {
                "input": "19",
                "explanation": (
                    "Tổng các chữ số của 19 bằng 1 + 9 = 10. "
                    "Số 19 chia cho 10 dư 9 nên không chia hết cho tổng chữ số của nó. "
                    "Vì thế chương trình in NO."
                ),
            },
        ],
        "solution": (
            "# Tính tổng các chữ số của N rồi kiểm tra phép chia hết\n"
            "n = int(input())\n"
            "tam = n\n"
            "tong_cs = 0\n"
            "while tam > 0:\n"
            "    tong_cs += tam % 10\n"
            "    tam //= 10\n"
            "\n"
            "if n % tong_cs == 0:\n"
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
            ("18", 1),
            ("19", 1),
            ("1000", 1),
            ("2025", 2),
            ("12345", 2),
            ("100008", 2),
            ("555555", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 8. CS019
    {
        "id": "CS019",
        "title": "Mã hóa số thẻ sang nhị phân",
        "filename": "DOINHIPHAN.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong tiết thực hành câu lạc bộ Robot tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "các bạn học sinh làm quen với dãy đèn tín hiệu chỉ có hai trạng thái "
            "tắt và bật tương ứng với chữ số 0 và chữ số 1. Để nạp mã định danh "
            "cho xe mô hình, mỗi học sinh cần đổi số thứ tự N ở hệ thập phân "
            "sang dạng biểu diễn nhị phân chuẩn không chứa số 0 thừa ở đầu. Bạn "
            "Phương Linh lớp 4B đang muốn tự kiểm tra kết quả quy đổi của mình. "
            "Hãy lập trình chuyển đổi số N sang xâu nhị phân."
        ),
        "requirement": (
            "Chuyển số nguyên dương N từ hệ thập phân sang biểu diễn nhị phân "
            "(chỉ gồm chữ số 0 và 1, không có chữ số 0 vô nghĩa ở đầu)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra xâu nhị phân biểu diễn của số N.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "13",
                "explanation": (
                    "Ta phân tích 13 = 8 + 4 + 1 = 1*2^3 + 1*2^2 + 0*2^1 + 1*2^0. "
                    "Ghép các bit từ bậc cao xuống bậc thấp thu được dãy 1101. "
                    "Vậy biểu diễn nhị phân của 13 là 1101."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Chia liên tiếp 20 cho 2 ta lần lượt nhận các số dư 0, 0, 1, 0 và 1. "
                    "Viết ngược các số dư từ cuối lên đầu thu được xâu 10100. "
                    "Kiểm tra lại thấy 16 + 4 = 20 hoàn toàn khớp."
                ),
            },
        ],
        "solution": (
            "# Chia liên tiếp cho 2 lấy số dư và ghép từ phải sang trái\n"
            "n = int(input())\n"
            "bits = []\n"
            "tam = n\n"
            "while tam > 0:\n"
            "    bits.append(str(tam % 2))\n"
            "    tam //= 2\n"
            "\n"
            "bits.reverse()\n"
            "print(\"\".join(bits))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("15", 1),
            ("1000", 1),
            ("1024", 2),
            ("4095", 2),
            ("65535", 2),
            ("524288", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 9. CS020
    {
        "id": "CS020",
        "title": "Giải mã dãy tín hiệu nhị phân",
        "filename": "NHIPHANTHAPPHAN.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều cuối tuần, nhóm nghiên cứu nhí Trường Tiểu học Huỳnh Ngọc Huệ "
            "tham quan trạm đèn biển trên bán đảo Sơn Trà và nghĩ ra trò chơi "
            "truyền tin bằng chuỗi nhấp nháy hai màu. Mỗi bản tin là một xâu "
            "chỉ gồm các ký tự 0 và 1 biểu thị một số tự nhiên viết ở hệ nhị "
            "phân có độ dài không quá bốn mươi ký tự. Bạn Anh Tuấn cần đọc nhanh "
            "giá trị thập phân tương ứng với từng bản tin gửi về bảng nhận. Em "
            "hãy xây dựng chương trình giải mã chính xác xâu nhị phân đó."
        ),
        "requirement": (
            "Cho một xâu nhị phân S gồm các ký tự '0' và '1', tính giá trị số "
            "thập phân tương ứng của S."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu nhị phân S.",
        "outputDesc": "In ra một số nguyên là giá trị thập phân của xâu nhị phân S.",
        "constraints": "1 <= độ dài xâu S <= 40, S chỉ gồm các ký tự '0' và '1'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= độ dài S <= 15.",
            "Subtest 2 (60%): 1 <= độ dài S <= 40.",
        ],
        "examples": [
            {
                "input": "1011",
                "explanation": (
                    "Xâu 1011 có các vị trí từ trái sang phải tương ứng với 2^3, 2^2, 2^1 và 2^0. "
                    "Tính tổng giá trị ta có 1*8 + 0*4 + 1*2 + 1*1 = 11. "
                    "Vì vậy số thập phân tương ứng là 11."
                ),
            },
            {
                "input": "11010",
                "explanation": (
                    "Xâu 11010 gồm năm ký tự, các bit bằng 1 nằm ở hàng 16, hàng 8 và hàng 2. "
                    "Cộng lại ta thu được 16 + 8 + 2 = 26. "
                    "Do đó đáp án đúng là 26."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng bit từ trái sang phải, mỗi bước nhân đôi giá trị hiện tại rồi cộng bit\n"
            "s = input().strip()\n"
            "gia_tri = 0\n"
            "for ch in s:\n"
            "    gia_tri = gia_tri * 2\n"
            "    if ch == \"1\":\n"
            "        gia_tri += 1\n"
            "print(gia_tri)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0", 1),
            ("1", 1),
            ("1011", 1),
            ("111111111111111", 1),
            ("10000000000000000", 2),
            ("10101010101010101010", 2),
            ("1100110011001100110011001", 2),
            ("1000000000000000000000000000000000000000", 2),
            ("1110101101111001101000101011010101010101", 2),
            ("1111111111111111111111111111111111111111", 2),
        ],
    },

    # 10. CS021
    {
        "id": "CS021",
        "title": "Chữ số xuất hiện nhiều nhất",
        "filename": "TANSUATCHUSO.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Ở ngày hội đọc sách phường Thanh Khê, ban tổ chức trao tặng cho các "
            "bạn nhỏ Trường Tiểu học Huỳnh Ngọc Huệ những chiếc móc khóa in dãy "
            "số nguyên dương N. Để chọn ra chữ số may mắn nhất trên chiếc móc "
            "khóa, mỗi em sẽ đếm xem chữ số nào từ 0 đến 9 xuất hiện nhiều lần "
            "nhất trong N. Trường hợp có nhiều chữ số cùng đạt số lần xuất hiện "
            "cao nhất thì ưu tiên chọn chữ số có giá trị lớn hơn. Hãy viết mã "
            "giúp bạn Khánh Linh tìm đúng chữ số đó cùng số lần xuất hiện."
        ),
        "requirement": (
            "Cho số nguyên dương N, tìm chữ số xuất hiện nhiều lần nhất trong N "
            "(nếu nhiều chữ số có cùng số lần xuất hiện lớn nhất thì chọn chữ số "
            "lớn hơn) và cho biết số lần xuất hiện của nó."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "In ra hai số nguyên trên cùng một dòng cách nhau bởi một dấu cách: "
            "chữ số xuất hiện nhiều nhất và số lần xuất hiện của chữ số đó."
        ),
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "25521",
                "explanation": (
                    "Trong số 25521, chữ số 1 xuất hiện 1 lần, chữ số 2 xuất hiện 2 lần và chữ số 5 xuất hiện 2 lần. "
                    "Hai chữ số 2 và 5 cùng có tần suất cao nhất là 2 nên ta chọn chữ số lớn hơn là 5. "
                    "Vì vậy đáp án gồm hai số 5 và 2."
                ),
            },
            {
                "input": "103030",
                "explanation": (
                    "Đếm từng chữ số trong 103030 ta thấy chữ số 0 xuất hiện 3 lần, chữ số 3 xuất hiện 2 lần và chữ số 1 xuất hiện 1 lần. "
                    "Chữ số 0 có số lần xuất hiện nhiều nhất là 3. "
                    "Do đó chương trình in ra 0 3."
                ),
            },
        ],
        "solution": (
            "# Đếm tần suất mỗi chữ số 0..9 rồi duyệt từ 0 lên 9 dùng >= để ưu tiên chữ số lớn hơn\n"
            "n = int(input())\n"
            "dem = [0] * 10\n"
            "tam = n\n"
            "while tam > 0:\n"
            "    dem[tam % 10] += 1\n"
            "    tam //= 10\n"
            "\n"
            "cs_tot = 0\n"
            "lan_tot = 0\n"
            "for d in range(10):\n"
            "    if dem[d] >= lan_tot:\n"
            "        lan_tot = dem[d]\n"
            "        cs_tot = d\n"
            "print(cs_tot, lan_tot)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7", 1),
            ("100", 1),
            ("898", 1),
            ("1000", 1),
            ("123456", 2),
            ("25521", 2),
            ("103030", 2),
            ("778899", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 11. CS022
    {
        "id": "CS022",
        "title": "Đếm số siêu chẵn trong đoạn",
        "filename": "SOSIEUCHAN.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhân dịp hội chợ xuân bên công viên APEC Đà Nẵng, lớp 5C Trường "
            "Tiểu học Núi Thành phát hành dãy phiếu bốc thăm được đánh số liên "
            "tục từ A đến B. Ban tổ chức chọn ra những tấm phiếu đặc biệt gọi "
            "là số siêu chẵn hợp chuẩn: mọi chữ số cấu tạo nên số đó đều phải "
            "là chữ số chẵn và tổng tất cả các chữ số của nó chia hết cho 4. "
            "Bạn Nhật Minh phụ trách thống kê trước số lượng phần quà cần chuẩn "
            "bị. Em hãy lập trình đếm chính xác số phiếu thỏa mãn."
        ),
        "requirement": (
            "Đếm có bao nhiêu số nguyên dương trong đoạn từ A đến B mà mọi chữ số "
            "của nó đều là chữ số chẵn (0, 2, 4, 6, 8) đồng thời tổng các chữ số "
            "chia hết cho 4."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương A và B.",
        "outputDesc": "In ra một số nguyên là số lượng số thỏa mãn trong đoạn [A, B].",
        "constraints": "1 <= A <= B <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= B <= 1 000.",
            "Subtest 2 (60%): 1 <= A <= B <= 10^5.",
        ],
        "examples": [
            {
                "input": "1\n30",
                "explanation": (
                    "Các số trong đoạn [1, 30] chỉ gồm chữ số chẵn là 2, 4, 6, 8, 20, 22, 24, 26 và 28. "
                    "Kiểm tra tổng chữ số chia hết cho 4 ta giữ lại 4, 8, 22 (tổng 4) và 26 (tổng 8). "
                    "Tổng cộng có 4 số thỏa mãn yêu cầu."
                ),
            },
            {
                "input": "20\n50",
                "explanation": (
                    "Trong đoạn từ 20 đến 50, những số toàn chữ số chẵn có tổng chữ số chia hết cho 4 là 22, 26, 40, 44 và 48. "
                    "Các số như 20, 24, 28, 42, 46 đều có tổng chữ số chia cho 4 dư 2 nên bị loại. "
                    "Vậy có tất cả 5 số thỏa mãn."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng số trong đoạn [A, B], kiểm tra mọi chữ số chẵn và tổng chữ số chia hết cho 4\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "dem = 0\n"
            "for x in range(a, b + 1):\n"
            "    tam = x\n"
            "    tong_cs = 0\n"
            "    hop_le = True\n"
            "    while tam > 0:\n"
            "        cs = tam % 10\n"
            "        if cs % 2 != 0:\n"
            "            hop_le = False\n"
            "            break\n"
            "        tong_cs += cs\n"
            "        tam //= 10\n"
            "    if hop_le and tong_cs % 4 == 0:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("4\n4", 1),
            ("1\n30", 1),
            ("1\n1000", 1),
            ("2000\n4999", 2),
            ("10000\n30000", 2),
            ("22222\n88888", 2),
            ("80000\n90000", 2),
            ("1\n100000", 2),
            ("90000\n100000", 2),
        ],
    },

    # 12. CS023
    {
        "id": "CS023",
        "title": "Tổng chữ số dãy số chẵn",
        "filename": "CHUSOSOCHAN.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dọc tuyến phố đi bộ bên đường Bạch Đằng, ban quản lý dự định gắn "
            "các biển số nhà mang số chẵn liên tiếp bắt đầu từ 2, 4, 6 cho đến "
            "không vượt quá N. Mỗi chữ số trên biển đều cần một chữ nổi bằng "
            "đồng riêng biệt nên xưởng gia công muốn dự trù tổng số chữ nổi "
            "phải đúc. Trong giờ toán nâng cao ở Trường Tiểu học Huỳnh Ngọc Huệ, thầy "
            "đặt bài toán mô phỏng với giới hạn N rất lớn. Em hãy tính giúp tổng "
            "số chữ số cần dùng cho toàn bộ dãy biển chẵn này."
        ),
        "requirement": (
            "Tính tổng số lượng chữ số cần dùng để viết tất cả các số nguyên dương "
            "chẵn từ 2 đến không vượt quá N (2, 4, 6, ...)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng số chữ số cần dùng.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Các số chẵn từ 2 đến 10 gồm 2, 4, 6, 8 và 10. "
                    "Có 4 số một chữ số dùng 4 chữ số và 1 số hai chữ số là 10 dùng 2 chữ số. "
                    "Tổng cộng cần dùng 4 + 2 = 6 chữ số."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Các số chẵn không vượt quá 15 là 2, 4, 6, 8, 10, 12 và 14. "
                    "Nhóm một chữ số có 4 số dùng 4 chữ số, nhóm hai chữ số có 3 số dùng 6 chữ số. "
                    "Cộng lại ta được 4 + 6 = 10 chữ số."
                ),
            },
        ],
        "solution": (
            "# Đếm số lượng số chẵn theo từng nhóm có cùng độ dài chữ số (1, 2, 3, ...)\n"
            "n = int(input())\n"
            "m = n - (n % 2)\n"
            "tong = 0\n"
            "do_dai = 1\n"
            "dau = 2\n"
            "cuoi = 8\n"
            "moc = 10\n"
            "while dau <= m:\n"
            "    den = cuoi\n"
            "    if den > m:\n"
            "        den = m\n"
            "    so_luong = (den - dau) // 2 + 1\n"
            "    tong += so_luong * do_dai\n"
            "    do_dai += 1\n"
            "    dau = moc\n"
            "    moc *= 10\n"
            "    cuoi = moc - 2\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("99", 1),
            ("10000", 1),
            ("100000", 2),
            ("999999", 2),
            ("123456789", 2),
            ("98765432101", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },

    # 13. DS019
    {
        "id": "DS019",
        "title": "Tổng tích hai số liên tiếp",
        "filename": "TONGTICHLIENTIEP.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong xưởng thủ công Trường Tiểu học Huỳnh Ngọc Huệ, nhóm lớp 5D "
            "dựng bộ khung gỗ trang trí gồm N tấm bảng chữ nhật xếp nối tiếp "
            "nhau. Tấm đầu tiên chứa 1 hàng nhân 2 cột ô gỗ nhỏ, tấm thứ hai "
            "chứa 2 hàng nhân 3 cột, tấm thứ ba chứa 3 hàng nhân 4 cột và tiếp "
            "tục đến tấm thứ N chứa N hàng nhân N cộng 1 cột. Bạn Hoài An cần "
            "biết tổng số ô gỗ nhỏ trên cả N tấm bảng để đặt mua sơn màu. Hãy "
            "viết chương trình tính giúp An con số đó."
        ),
        "requirement": (
            "Cho số nguyên dương N, tính tổng S = 1*2 + 2*3 + 3*4 + ... + N*(N + 1)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là giá trị của tổng S.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Với N = 3, tổng gồm ba số hạng là 1*2 = 2, 2*3 = 6 và 3*4 = 12. "
                    "Cộng các tích này lại ta có 2 + 6 + 12 = 20. "
                    "Vậy kết quả cần tìm bằng 20."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Năm số hạng liên tiếp là 1*2 = 2, 2*3 = 6, 3*4 = 12, 4*5 = 20 và 5*6 = 30. "
                    "Tổng của năm số hạng này là 2 + 6 + 12 + 20 + 30 = 70. "
                    "Do đó chương trình in 70."
                ),
            },
        ],
        "solution": (
            "# Áp dụng công thức rút gọn tổng 1*2 + 2*3 + ... + N*(N+1) = N*(N+1)*(N+2)//3\n"
            "n = int(input())\n"
            "ket_qua = n * (n + 1) * (n + 2) // 3\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("10", 1),
            ("1000", 1),
            ("2025", 2),
            ("10000", 2),
            ("35000", 2),
            ("60000", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },

    # 14. DS020
    {
        "id": "DS020",
        "title": "Đếm và cộng dãy cấp số nhân",
        "filename": "CAPSONHAN.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Tại vườn ươm trải nghiệm ở xã Hòa Vang, câu lạc bộ Khoa học nhí "
            "quan sát sự phát triển của một loài bèo theo từng ngày. Ngày đầu "
            "tiên trong khay có A cánh bèo, mỗi ngày tiếp theo số cánh bèo lại "
            "tăng gấp R lần so với ngày liền trước. Các bạn chỉ ghi nhận những "
            "ngày mà số cánh bèo trong khay chưa vượt quá ngưỡng sức chứa M. "
            "Bạn Bảo Châu lớp 4D muốn biết có bao nhiêu ngày được ghi nhận và "
            "tổng số cánh bèo cộng dồn qua các ngày đó là bao nhiêu."
        ),
        "requirement": (
            "Xét cấp số nhân có số hạng đầu là A và công bội là R (R >= 2). "
            "Hãy đếm số lượng số hạng không vượt quá M và tính tổng của các số "
            "hạng đó."
        ),
        "inputDesc": "Gồm ba dòng lần lượt ghi ba số nguyên dương A, R và M.",
        "outputDesc": (
            "Gồm hai dòng: dòng 1 in số lượng số hạng không vượt quá M, "
            "dòng 2 in tổng của các số hạng đó."
        ),
        "constraints": "1 <= A <= M <= 10^6, 2 <= R <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= M <= 1 000.",
            "Subtest 2 (60%): 1 <= A <= M <= 10^6.",
        ],
        "examples": [
            {
                "input": "2\n3\n60",
                "explanation": (
                    "Bắt đầu từ 2 và nhân 3 liên tiếp, các số hạng không vượt quá 60 gồm 2, 6, 18 và 54. "
                    "Số hạng tiếp theo là 162 vượt quá 60 nên dừng lại, tổng cộng có 4 số hạng. "
                    "Tổng của chúng là 2 + 6 + 18 + 54 = 80."
                ),
            },
            {
                "input": "3\n2\n30",
                "explanation": (
                    "Với số hạng đầu 3 và công bội 2, các số hạng không vượt quá 30 là 3, 6, 12 và 24. "
                    "Dãy có tất cả 4 số hạng hợp lệ vì số kế tiếp là 48 lớn hơn 30. "
                    "Cộng bốn số lại ta nhận được 3 + 6 + 12 + 24 = 45."
                ),
            },
        ],
        "solution": (
            "# Sinh lần lượt từng số hạng cấp số nhân cho tới khi vượt quá M\n"
            "a = int(input())\n"
            "r = int(input())\n"
            "m = int(input())\n"
            "so_hang = a\n"
            "dem = 0\n"
            "tong = 0\n"
            "while so_hang <= m:\n"
            "    dem += 1\n"
            "    tong += so_hang\n"
            "    so_hang *= r\n"
            "print(dem)\n"
            "print(tong)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "r = int(input())\n"
            "m = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n2\n5", 1),
            ("1\n2\n16", 1),
            ("2\n3\n60", 1),
            ("7\n4\n1000", 1),
            ("1\n2\n524288", 2),
            ("1\n2\n1000000", 2),
            ("3\n5\n1000000", 2),
            ("10\n10\n1000000", 2),
            ("999\n2\n999999", 2),
            ("1\n100\n1000000", 2),
        ],
    },

    # 15. DS021
    {
        "id": "DS021",
        "title": "Số hạng thứ N của dãy truy hồi",
        "filename": "DAYTRUYHOI.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong phòng máy tính Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, "
            "thầy giáo hướng dẫn học sinh tạo một dãy mã khóa tự động từ hai "
            "số khởi đầu A và B. Từ số hạng thứ ba trở đi, mỗi số hạng mới "
            "được tạo bằng cách lấy số hạng đứng ngay trước nó cộng với hai "
            "lần số hạng đứng trước nữa rồi lấy số dư khi chia cho M. Bạn Đức "
            "Anh muốn kiểm tra giá trị của số hạng thứ N mà không cần viết hết "
            "cả dãy ra giấy. Em hãy lập trình tìm đúng số hạng thứ N."
        ),
        "requirement": (
            "Cho dãy số F xác định bởi F(1) = A, F(2) = B và với mọi k >= 3 thì "
            "F(k) = (F(k - 1) + 2 * F(k - 2)) mod M. Hãy tìm giá trị của F(N)."
        ),
        "inputDesc": "Gồm bốn dòng lần lượt ghi bốn số nguyên A, B, N và M.",
        "outputDesc": "In ra một số nguyên là giá trị của số hạng thứ N.",
        "constraints": "0 <= A, B < M, 2 <= M <= 10^6, 3 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 1 000, 2 <= M <= 1 000.",
            "Subtest 2 (60%): 3 <= N <= 10^5, 2 <= M <= 10^6.",
        ],
        "examples": [
            {
                "input": "1\n2\n5\n100",
                "explanation": (
                    "Hai số đầu là F(1) = 1 và F(2) = 2, sau đó F(3) = (2 + 2*1) mod 100 = 4. "
                    "Tiếp theo F(4) = (4 + 2*2) mod 100 = 8 và F(5) = (8 + 2*4) mod 100 = 16. "
                    "Vậy số hạng thứ 5 bằng 16."
                ),
            },
            {
                "input": "2\n3\n6\n10",
                "explanation": (
                    "Ta tính lần lượt F(3) = (3 + 4) mod 10 = 7 và F(4) = (7 + 6) mod 10 = 3. "
                    "Hai bước tiếp theo cho F(5) = (3 + 14) mod 10 = 7 và F(6) = (7 + 6) mod 10 = 3. "
                    "Do đó số hạng thứ 6 là 3."
                ),
            },
        ],
        "solution": (
            "# Cập nhật liên tiếp hai số hạng gần nhất và luôn lấy dư theo M\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "n = int(input())\n"
            "m = int(input())\n"
            "truoc_nua = a\n"
            "truoc = b\n"
            "for buoc in range(3, n + 1):\n"
            "    moi = (truoc + 2 * truoc_nua) % m\n"
            "    truoc_nua = truoc\n"
            "    truoc = moi\n"
            "print(truoc)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "n = int(input())\n"
            "m = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0\n1\n3\n10", 1),
            ("1\n2\n5\n100", 1),
            ("2\n3\n6\n10", 1),
            ("5\n7\n1000\n997", 1),
            ("12\n34\n5000\n10000", 2),
            ("1\n1\n25000\n100000", 2),
            ("99\n88\n50000\n999983", 2),
            ("0\n0\n100000\n1000000", 2),
            ("12345\n67890\n99999\n1000000", 2),
            ("54321\n98765\n100000\n999999", 2),
        ],
    },

    # 16. DS022
    {
        "id": "DS022",
        "title": "Vị trí ô số trên vòng xoắn vuông",
        "filename": "VONGXOANVUONG.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sân Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê có một bảng ô gạch "
            "đánh số theo từng vòng vuông đồng tâm mở rộng dần ra ngoài. Vòng 1 "
            "chính giữa chỉ có ô số 1, vòng 2 gồm 8 ô từ 2 đến 9, vòng 3 gồm "
            "16 ô từ 10 đến 25 và vòng k kết thúc tại ô (2k - 1)^2. Trong giờ "
            "trò chơi dân gian, bạn Gia Bảo cầm thẻ số X và cần tìm đúng vòng "
            "cùng thứ tự ô trong vòng ấy tính từ 1. Hãy viết chương trình giúp "
            "Bảo xác định hai thông số này."
        ),
        "requirement": (
            "Cho bảng số xếp theo các vòng vuông: vòng 1 chứa số 1, vòng 2 chứa "
            "các số từ 2 đến 9, vòng 3 chứa từ 10 đến 25, tổng quát vòng k kết "
            "thúc ở (2k - 1)^2. Với số X cho trước, tìm chỉ số vòng chứa X và vị "
            "trí của X trong vòng đó (đánh số từ 1)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương X.",
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi một dấu cách: "
            "số thứ tự vòng và vị trí của X trong vòng đó."
        ),
        "constraints": "1 <= X <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= X <= 1 000.",
            "Subtest 2 (60%): 1 <= X <= 10^6.",
        ],
        "examples": [
            {
                "input": "14",
                "explanation": (
                    "Vòng 1 kết thúc ở 1 và vòng 2 kết thúc ở 9 nên số 14 thuộc vòng 3. "
                    "Vòng 3 bắt đầu từ 10 gồm các số 10, 11, 12, 13, 14 nên 14 đứng ở vị trí 14 - 9 = 5. "
                    "Vì vậy chương trình in ra 3 5."
                ),
            },
            {
                "input": "7",
                "explanation": (
                    "Vòng 1 chỉ chứa số 1 còn vòng 2 chứa các số từ 2 đến 9 nên số 7 thuộc vòng 2. "
                    "Đếm từ đầu vòng 2 là số 2 thì số 7 nằm ở vị trí 7 - 1 = 6. "
                    "Do đó hai số cần in là 2 và 6."
                ),
            },
        ],
        "solution": (
            "# Tăng dần chỉ số vòng k đến khi (2k - 1)^2 >= X rồi tính vị trí trong vòng\n"
            "x = int(input())\n"
            "vong = 1\n"
            "while (2 * vong - 1) * (2 * vong - 1) < x:\n"
            "    vong += 1\n"
            "\n"
            "if vong == 1:\n"
            "    vi_tri = 1\n"
            "else:\n"
            "    moc_truoc = (2 * vong - 3) * (2 * vong - 3)\n"
            "    vi_tri = x - moc_truoc\n"
            "print(vong, vi_tri)"
        ),
        "starterCode": (
            "x = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("9", 1),
            ("961", 1),
            ("962", 2),
            ("10000", 2),
            ("123456", 2),
            ("500000", 2),
            ("998001", 2),
            ("1000000", 2),
        ],
    },

    # 17. DS023
    {
        "id": "DS023",
        "title": "Số thứ N bỏ số chính phương",
        "filename": "DAYKHONGCHINHPHUONG.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại buổi tập huấn đội tuyển Tin học trẻ phường Ngũ Hành Sơn, cô "
            "giáo giới thiệu một dãy số tự nhiên đặc biệt thu được khi loại bỏ "
            "toàn bộ các số chính phương như 1, 4, 9, 16 ra khỏi tập số nguyên "
            "dương. Những số còn lại xếp tăng dần tạo thành dãy vô tận bắt đầu "
            "bằng 2, 3, 5, 6, 7, 8, 10, 11. Với vị trí N có thể lên tới hàng "
            "trăm nghìn tỷ, bạn Hải Đăng cần tìm chính xác số hạng đứng ở vị "
            "trí thứ N trong dãy. Hãy lập trình giúp Đăng hoàn thành thử thách."
        ),
        "requirement": (
            "Xét dãy tăng dần gồm tất cả các số nguyên dương không phải là số "
            "chính phương: 2, 3, 5, 6, 7, 8, 10, 11, ... Hãy tìm số hạng thứ N "
            "của dãy này."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số hạng thứ N trong dãy.",
        "constraints": "1 <= N <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Bỏ đi các số chính phương 1 và 4, năm số đầu tiên của dãy là 2, 3, 5, 6 và 7. "
                    "Số hạng đứng ở vị trí thứ 5 chính là số 7. "
                    "Bởi vậy chương trình in ra 7."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Mười số đầu tiên không phải số chính phương gồm 2, 3, 5, 6, 7, 8, 10, 11, 12 và 13. "
                    "Trong đoạn từ 1 đến 13 có 3 số chính phương là 1, 4, 9 nên còn đúng 10 số. "
                    "Do đó số hạng thứ 10 bằng 13."
                ),
            },
        ],
        "solution": (
            "# Tìm kiếm nhị phân số nhỏ nhất x sao cho x - isqrt(x) >= N\n"
            "n = int(input())\n"
            "lo = 1\n"
            "hi = n * 2 + 5\n"
            "while lo < hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    can = int(mid ** 0.5)\n"
            "    while (can + 1) * (can + 1) <= mid:\n"
            "        can += 1\n"
            "    while can * can > mid:\n"
            "        can -= 1\n"
            "    if mid - can >= n:\n"
            "        hi = mid\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "print(lo)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("5", 1),
            ("100000", 1),
            ("1000000", 2),
            ("999999000", 2),
            ("100000000000", 2),
            ("12345678901234", 2),
            ("99999990000000", 2),
            ("100000000000000", 2),
        ],
    },

    # 18. DS024
    {
        "id": "DS024",
        "title": "Phân số thứ N theo tổng đường chéo",
        "filename": "PHANSOTHUN.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong bảo tàng toán học mini của Trường Tiểu học Huỳnh Ngọc Huệ, các "
            "tấm thẻ phân số không rút gọn được xếp thành từng nhóm theo tổng "
            "của tử số và mẫu số tăng dần. Nhóm đầu tiên chỉ có phân số 1/1, "
            "nhóm thứ hai gồm 1/2 rồi đến 2/1, nhóm thứ ba gồm 1/3, 2/2, 3/1 "
            "và trong mỗi nhóm tử số luôn tăng dần từ 1. Khi nối toàn bộ các "
            "nhóm thành một dãy duy nhất, bạn Minh Thư muốn tìm nhanh tử số và "
            "mẫu số của phân số đứng ở vị trí thứ N rất lớn."
        ),
        "requirement": (
            "Xét dãy phân số xếp theo nhóm: (1/1), (1/2, 2/1), (1/3, 2/2, 3/1), "
            "(1/4, 2/3, 3/2, 4/1), ... Hãy tìm tử số và mẫu số của phân số thứ N "
            "(không rút gọn)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi một dấu cách: "
            "tử số và mẫu số của phân số thứ N."
        ),
        "constraints": "1 <= N <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Năm phân số đầu tiên của dãy lần lượt là 1/1, 1/2, 2/1, 1/3 và 2/2. "
                    "Phân số ở vị trí thứ 5 thuộc nhóm thứ 3 và có tử số bằng 2, mẫu số bằng 2. "
                    "Do đó chương trình in ra 2 2."
                ),
            },
            {
                "input": "8",
                "explanation": (
                    "Ba nhóm đầu chứa 1 + 2 + 3 = 6 phân số nên vị trí thứ 8 thuộc nhóm thứ 4. "
                    "Nhóm thứ 4 gồm 1/4, 2/3, 3/2, 4/1 và vị trí thứ 8 là phần tử thứ 2 của nhóm này. "
                    "Vì vậy phân số cần tìm có tử số 2 và mẫu số 3."
                ),
            },
        ],
        "solution": (
            "# Tìm kiếm nhị phân chỉ số nhóm g nhỏ nhất sao cho g*(g+1)//2 >= N\n"
            "n = int(input())\n"
            "trai = 1\n"
            "phai = 20000000\n"
            "while trai < phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    if giua * (giua + 1) // 2 >= n:\n"
            "        phai = giua\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "\n"
            "nhom = trai\n"
            "da_qua = (nhom - 1) * nhom // 2\n"
            "tu = n - da_qua\n"
            "mau = nhom + 1 - tu\n"
            "print(tu, mau)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("6", 1),
            ("100000", 1),
            ("1000000", 2),
            ("500000500000", 2),
            ("500000500001", 2),
            ("12345678901234", 2),
            ("99999999999999", 2),
            ("100000000000000", 2),
        ],
    },

    # 19. CK017
    {
        "id": "CK017",
        "title": "Phân công trực nhật ba lớp",
        "filename": "TRUCBALOP.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Khối năm Trường Tiểu học Huỳnh Ngọc Huệ tổ chức phong trào giữ "
            "xanh khu vườn hoa trước cổng trường bằng lịch trực nhật xoay vòng "
            "đều đặn theo từng chu kỳ năm ngày. Trong mỗi chu kỳ, lớp 5A phụ "
            "trách tưới cây vào ngày thứ nhất và ngày thứ hai, lớp 5B đảm nhận "
            "ngày thứ ba và ngày thứ tư, còn lớp 5C trực vào ngày thứ năm. "
            "Cô tổng phụ trách muốn tra cứu nhanh xem vào ngày học thứ N tính "
            "từ lúc phát động thì lớp nào đến lượt trực."
        ),
        "requirement": (
            "Lịch trực nhật lặp lại theo chu kỳ 5 ngày: ngày 1 và 2 là lớp 5A, "
            "ngày 3 và 4 là lớp 5B, ngày 5 là lớp 5C. Cho số nguyên dương N, "
            "xác định lớp trực nhật vào ngày thứ N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra tên lớp trực nhật ngày thứ N (5A, 5B hoặc 5C).",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "8",
                "explanation": (
                    "Sau 1 chu kỳ trọn vẹn 5 ngày, ngày thứ 8 ứng với ngày thứ 3 của chu kỳ tiếp theo. "
                    "Theo lịch quy định, ngày thứ 3 và ngày thứ 4 thuộc về lớp 5B. "
                    "Do đó chương trình in 5B."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Số 15 chia hết cho 5 nên ngày thứ 15 chính là ngày cuối cùng của chu kỳ thứ ba. "
                    "Ngày thứ 5 trong mỗi chu kỳ do lớp 5C phụ trách trực nhật. "
                    "Vì vậy đáp án là 5C."
                ),
            },
        ],
        "solution": (
            "# Quy đổi ngày thứ N về vị trí 1..5 trong chu kỳ 5 ngày\n"
            "n = int(input())\n"
            "ngay_ck = (n - 1) % 5 + 1\n"
            "if ngay_ck <= 2:\n"
            "    print(\"5A\")\n"
            "elif ngay_ck <= 4:\n"
            "    print(\"5B\")\n"
            "else:\n"
            "    print(\"5C\")"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("4", 1),
            ("1000", 1),
            ("2026", 2),
            ("12343", 2),
            ("50004", 2),
            ("999997", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 20. CK018
    {
        "id": "CK018",
        "title": "Điểm thưởng robot nhảy vòng tròn",
        "filename": "ROBOTDIEMCHAN.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong ngày hội STEM tại Trường Tiểu học Huỳnh Ngọc Huệ, đội robot nhí "
            "đặt một mô hình sân đấu hình tròn gồm đúng mười ô đánh số tuần tự "
            "từ 0 đến 9 theo chiều kim đồng hồ. Ban đầu con robot đứng sẵn tại "
            "ô S và chưa có điểm thưởng nào. Ở mỗi bước di chuyển, robot nhảy "
            "tiến về phía trước đúng D ô quanh vòng tròn; nếu ô vừa đáp xuống "
            "mang số chẵn thì robot nhận thêm một điểm thưởng. Bạn Trung Kiên "
            "muốn biết sau đúng K bước nhảy robot gom được bao nhiêu điểm."
        ),
        "requirement": (
            "Trên vòng tròn 10 ô đánh số 0..9, robot xuất phát từ ô S và thực "
            "hiện K bước nhảy, mỗi bước tiến D ô theo chiều tăng chỉ số (quay "
            "vòng theo modulo 10). Sau mỗi bước, nếu ô dừng là số chẵn thì cộng "
            "1 điểm thưởng. Tính tổng số điểm thưởng sau K bước."
        ),
        "inputDesc": "Gồm ba dòng lần lượt ghi ba số nguyên S, D và K.",
        "outputDesc": "In ra một số nguyên là tổng số điểm thưởng robot tích lũy được.",
        "constraints": "0 <= S <= 9, 1 <= D <= 100, 1 <= K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "1\n3\n5",
                "explanation": (
                    "Xuất phát ở ô 1 và mỗi bước tiến 3 ô, robot lần lượt đáp xuống các ô 4, 7, 0, 3 và 6. "
                    "Trong năm ô đó có ba ô chẵn là 4, 0 và 6 mang lại điểm thưởng. "
                    "Vậy sau 5 bước robot đạt tổng cộng 3 điểm."
                ),
            },
            {
                "input": "2\n2\n4",
                "explanation": (
                    "Bắt đầu từ ô 2 và mỗi bước tiến 2 ô, bốn vị trí robot đáp xuống là 4, 6, 8 và 0. "
                    "Cả bốn ô này đều là số chẵn nên bước nào cũng được cộng 1 điểm. "
                    "Tổng điểm thưởng sau 4 bước bằng 4."
                ),
            },
        ],
        "solution": (
            "# Mô phỏng lần lượt K bước nhảy trên vòng 10 ô và đếm số lần rơi vào ô chẵn\n"
            "s = int(input())\n"
            "d = int(input())\n"
            "k = int(input())\n"
            "o_hien_tai = s\n"
            "diem = 0\n"
            "for buoc in range(k):\n"
            "    o_hien_tai = (o_hien_tai + d) % 10\n"
            "    if o_hien_tai % 2 == 0:\n"
            "        diem += 1\n"
            "print(diem)"
        ),
        "starterCode": (
            "s = int(input())\n"
            "d = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0\n1\n1", 1),
            ("1\n2\n10", 1),
            ("1\n3\n5", 1),
            ("4\n5\n1000", 1),
            ("9\n7\n5000", 2),
            ("0\n10\n10000", 2),
            ("3\n4\n25000", 2),
            ("8\n13\n50000", 2),
            ("5\n99\n99999", 2),
            ("6\n100\n100000", 2),
        ],
    },

    # 21. CK019
    {
        "id": "CK019",
        "title": "Số vòng chạy khi tái ngộ vạch đích",
        "filename": "SOVONGGAPLAI.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng sớm cuối tuần, hai bạn nhỏ câu lạc bộ điền kinh Trường Tiểu "
            "học Hòa Thuận luyện tập chạy bền quanh đường chạy khép kín ở sân "
            "vận động Hòa Xuân. Cả hai cùng xuất phát tại một vạch mốc vào thời "
            "điểm không giây và giữ vận tốc ổn định suốt buổi tập. Bạn thứ nhất "
            "hoàn thành mỗi vòng tròn đúng T1 giây còn bạn thứ hai hoàn thành "
            "mỗi vòng đúng T2 giây. Huấn luyện viên muốn biết khi hai bạn cùng "
            "chạm lại vạch xuất phát lần đầu tiên thì mỗi người đã chạy trọn "
            "bao nhiêu vòng."
        ),
        "requirement": (
            "Hai vận động viên cùng xuất phát tại một điểm trên đường chạy tròn; "
            "người thứ nhất chạy 1 vòng hết T1 giây, người thứ hai chạy 1 vòng "
            "hết T2 giây. Tính số vòng mỗi người đã chạy được khi cả hai gặp lại "
            "nhau lần đầu tiên tại vạch xuất phát."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương T1 và T2.",
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi một dấu cách: "
            "số vòng chạy của bạn thứ nhất và số vòng chạy của bạn thứ hai."
        ),
        "constraints": "1 <= T1, T2 <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T1, T2 <= 1 000.",
            "Subtest 2 (60%): 1 <= T1, T2 <= 10^6.",
        ],
        "examples": [
            {
                "input": "8\n12",
                "explanation": (
                    "Bội chung nhỏ nhất của 8 và 12 là 24 nên sau 24 giây hai bạn gặp lại nhau tại vạch xuất phát. "
                    "Trong 24 giây đó, bạn thứ nhất chạy được 24 / 8 = 3 vòng còn bạn thứ hai chạy được 24 / 12 = 2 vòng. "
                    "Bởi vậy chương trình in ra 3 2."
                ),
            },
            {
                "input": "6\n15",
                "explanation": (
                    "Thời điểm tái ngộ đầu tiên tại vạch mốc là bội chung nhỏ nhất của 6 và 15 bằng 30 giây. "
                    "Bạn thứ nhất hoàn thành 30 / 6 = 5 vòng và bạn thứ hai hoàn thành 30 / 15 = 2 vòng. "
                    "Do đó hai số cần in lần lượt là 5 và 2."
                ),
            },
        ],
        "solution": (
            "# Tìm ước chung lớn nhất để suy ra số vòng mỗi bạn chạy khi tái ngộ vạch xuất phát\n"
            "t1 = int(input())\n"
            "t2 = int(input())\n"
            "lon = max(t1, t2)\n"
            "nho = min(t1, t2)\n"
            "while True:\n"
            "    du = lon % nho\n"
            "    if du == 0:\n"
            "        ucln = nho\n"
            "        break\n"
            "    lon = nho\n"
            "    nho = du\n"
            "print(t2 // ucln, t1 // ucln)"
        ),
        "starterCode": (
            "t1 = int(input())\n"
            "t2 = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("8\n12", 1),
            ("6\n15", 1),
            ("1000\n750", 1),
            ("120\n120", 2),
            ("999983\n999979", 2),
            ("360000\n480000", 2),
            ("123456\n789012", 2),
            ("500000\n1000000", 2),
            ("999999\n1000000", 2),
        ],
    },

    # 22. CK020
    {
        "id": "CK020",
        "title": "Bóng đèn sáng trên vòng cầu Rồng",
        "filename": "DENCUACAURONG.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Buổi tối cuối tuần bên cầu Rồng lung linh ánh sáng, nhóm học sinh "
            "Trường Tiểu học Huỳnh Ngọc Huệ quan sát một vòng đèn trang trí gồm sáu "
            "bóng xếp thành vòng tròn đánh số từ 1 đến 6 theo chiều thuận. Lúc "
            "bắt đầu chỉ có bóng số S phát sáng. Cứ mỗi giây trôi qua, ánh sáng "
            "chuyển sang bóng khác theo quy tắc luân phiên: ở giây lẻ thì dịch "
            "tiến một bóng, còn ở giây chẵn thì dịch tiến hai bóng quanh vòng "
            "tròn. Bạn Mỹ Duyên muốn biết sau đúng T giây thì bóng nào đang sáng."
        ),
        "requirement": (
            "Trên vòng tròn 6 bóng đèn đánh số từ 1 đến 6, ban đầu bóng S sáng. "
            "Ở mỗi giây thứ i (i = 1, 2, ..., T), nếu i lẻ thì đèn sáng dịch tiến "
            "1 bóng, nếu i chẵn thì dịch tiến 2 bóng theo chiều tăng vòng tròn. "
            "Xác định bóng đang sáng sau T giây theo định dạng BONG X."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương S và T.",
        "outputDesc": "In ra xâu có dạng BONG X với X là số hiệu bóng đèn đang sáng (từ 1 đến 6).",
        "constraints": "1 <= S <= 6, 1 <= T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T <= 1 000.",
            "Subtest 2 (60%): 1 <= T <= 10^6.",
        ],
        "examples": [
            {
                "input": "1\n3",
                "explanation": (
                    "Bắt đầu ở bóng 1, giây 1 lẻ dịch 1 bóng tới bóng 2, giây 2 chẵn dịch 2 bóng tới bóng 4. "
                    "Đến giây 3 là giây lẻ, ánh sáng dịch thêm 1 bóng sang bóng 5. "
                    "Vì vậy sau 3 giây chương trình in BONG 5."
                ),
            },
            {
                "input": "4\n4",
                "explanation": (
                    "Từ bóng 4, bốn giây đầu dịch lần lượt 1, 2, 1 và 2 bóng qua các vị trí 5, 1, 2 rồi quay lại 4. "
                    "Tổng số bước dịch trong 4 giây là 6 nên đèn trở về đúng bóng 4. "
                    "Do đó đáp án cần in là BONG 4."
                ),
            },
        ],
        "solution": (
            "# Tính tổng số bước dịch tiến trong T giây (giây lẻ +1, giây chẵn +2) rồi lấy dư 6\n"
            "s = int(input())\n"
            "t = int(input())\n"
            "so_giay_chan = t // 2\n"
            "so_giay_le = t - so_giay_chan\n"
            "tong_buoc = so_giay_le + so_giay_chan * 2\n"
            "bong = (s - 1 + tong_buoc) % 6 + 1\n"
            "print(\"BONG \" + str(bong))"
        ),
        "starterCode": (
            "s = int(input())\n"
            "t = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("6\n2", 1),
            ("1\n3", 1),
            ("5\n1000", 1),
            ("2\n2025", 2),
            ("3\n12345", 2),
            ("6\n99999", 2),
            ("4\n500001", 2),
            ("1\n999999", 2),
            ("6\n1000000", 2),
        ],
    },

    # 23. CK021
    {
        "id": "CK021",
        "title": "Hai chữ số cuối của lũy thừa",
        "filename": "HAICHUSOCUOI.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong phòng thực hành Tin học Trường Tiểu học Huỳnh Ngọc Huệ, "
            "nhóm học sinh lớp 5 chế tạo một đồng hồ điện tử hai chữ số chuyên "
            "hiển thị phần dư khi chia kết quả phép lũy thừa cho một trăm. Thầy "
            "giáo nhập hai số nguyên dương A và B khá lớn rồi đố cả lớp biết "
            "màn hình sẽ hiện giá trị nào khi tính A mũ B. Bạn Gia Khánh nhận "
            "ra không thể nhân trực tiếp toàn bộ phép lũy thừa khổng lồ này. Em "
            "hãy viết chương trình tính nhanh số dư của A mũ B khi chia cho 100."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B, tìm số dư của lũy thừa A^B khi chia "
            "cho 100 (giá trị từ 0 đến 99, tương ứng hai chữ số tận cùng bỏ chữ "
            "số 0 đứng trước nếu có)."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương A và B.",
        "outputDesc": "In ra một số nguyên từ 0 đến 99 là số dư của A^B khi chia cho 100.",
        "constraints": "1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "2\n10",
                "explanation": (
                    "Ta tính được 2^10 = 1024 có hai chữ số cuối cùng là 24. "
                    "Khi chia 1024 cho 100 ta thu được số dư đúng bằng 24. "
                    "Vậy chương trình in 24."
                ),
            },
            {
                "input": "3\n5",
                "explanation": (
                    "Giá trị của 3^5 bằng 3 * 3 * 3 * 3 * 3 = 243. "
                    "Số dư của 243 khi chia cho 100 là 43. "
                    "Do đó đáp án đúng là 43."
                ),
            },
        ],
        "solution": (
            "# Dùng lũy thừa nhị phân nhân và chia lấy dư cho 100 ở từng bước\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "kq = 1\n"
            "co_so = a % 100\n"
            "so_mu = b\n"
            "while so_mu > 0:\n"
            "    if so_mu % 2 == 1:\n"
            "        kq = (kq * co_so) % 100\n"
            "    co_so = (co_so * co_so) % 100\n"
            "    so_mu //= 2\n"
            "print(kq)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("10\n2", 1),
            ("2\n10", 1),
            ("7\n1000", 1),
            ("13\n2025", 2),
            ("25\n99999", 2),
            ("101\n500000", 2),
            ("123456\n654321", 2),
            ("999999\n999999", 2),
            ("1000000\n1000000", 2),
        ],
    },

    # 24. CK022
    {
        "id": "CK022",
        "title": "Chữ số tận cùng tổng lũy thừa",
        "filename": "TANCONGTONGLUYTHUA.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại buổi giao lưu học sinh giỏi Tin học tiểu học khu vực cầu Trần "
            "Thị Lý, ban chuyên môn ra một câu hỏi thử tài tư duy quy luật cho "
            "các đội tuyển. Cho hai số nguyên dương N và K, hãy xét tổng các "
            "lũy thừa bậc K của tất cả các số tự nhiên từ 1 đến N rồi xác định "
            "chữ số hàng đơn vị của tổng khổng lồ đó. Vì N có thể đạt tới một "
            "trăm nghìn tỷ nên không thể cộng từng số hạng một. Bạn Quỳnh Anh "
            "rất cần em lập trình tìm chính xác chữ số cuối cùng ấy."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K, tìm chữ số tận cùng (số dư khi chia "
            "cho 10) của tổng S = 1^K + 2^K + 3^K + ... + N^K."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương N và K.",
        "outputDesc": "In ra một chữ số duy nhất từ 0 đến 9 là chữ số tận cùng của tổng S.",
        "constraints": "1 <= N <= 10^14, 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000, 1 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^14, 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n2",
                "explanation": (
                    "Tổng các bình phương từ 1 đến 5 là 1 + 4 + 9 + 16 + 25 = 55. "
                    "Chữ số hàng đơn vị của 55 là 5. "
                    "Vì vậy chương trình in ra 5."
                ),
            },
            {
                "input": "3\n3",
                "explanation": (
                    "Với N = 3 và K = 3, ta có tổng 1^3 + 2^3 + 3^3 = 1 + 8 + 27 = 36. "
                    "Số 36 chia cho 10 dư 6 nên chữ số tận cùng bằng 6. "
                    "Do đó đáp án là 6."
                ),
            },
        ],
        "solution": (
            "# Chữ số tận cùng của i^K lặp theo chu kỳ 10 trên cơ số i\n"
            "n = int(input())\n"
            "k = int(input())\n"
            "bang = [0] * 10\n"
            "for cs in range(1, 10):\n"
            "    gt = 1\n"
            "    co = cs\n"
            "    mu = k\n"
            "    while mu > 0:\n"
            "        if mu % 2 == 1:\n"
            "            gt = (gt * co) % 10\n"
            "        co = (co * co) % 10\n"
            "        mu //= 2\n"
            "    bang[cs] = gt\n"
            "\n"
            "tong_chu_ky = 0\n"
            "for cs in range(1, 10):\n"
            "    tong_chu_ky = (tong_chu_ky + bang[cs]) % 10\n"
            "\n"
            "so_ck = n // 10\n"
            "du = n % 10\n"
            "kq = ((so_ck % 10) * tong_chu_ky) % 10\n"
            "for r in range(1, du + 1):\n"
            "    kq = (kq + bang[r]) % 10\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("4\n2", 1),
            ("5\n2", 1),
            ("1000\n999", 1),
            ("123456\n789", 2),
            ("987654321\n4", 2),
            ("1000000000000\n5", 2),
            ("12345678901237\n1000000", 2),
            ("99999999999999\n999999", 2),
            ("100000000000000\n1000000", 2),
        ],
    },

    # 25. CK023
    {
        "id": "CK023",
        "title": "Hệ thống tưới nước tự động",
        "filename": "TUOITUDONG.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Khu vườn rau sạch của Trường Tiểu học Huỳnh Ngọc Huệ mới lắp đặt một "
            "máy bơm tưới tự động vận hành theo từng chu kỳ tuần hoàn kéo dài "
            "đúng P phút. Trong mỗi chu kỳ, máy mở van bơm nước suốt A phút "
            "đầu với lưu lượng đều đặn R lít mỗi phút, sau đó tự ngắt nghỉ suốt "
            "P trừ A phút còn lại. Hôm nay cả vườn cần cấp đủ ít nhất V lít "
            "nước và máy sẽ tắt hẳn ngay sau phút đạt mức cần thiết. Bạn Thiên "
            "Phúc muốn tính số chu kỳ trọn vẹn đã chạy cùng tổng số phút cần dùng."
        ),
        "requirement": (
            "Một máy bơm hoạt động theo chu kỳ P phút: mở nước A phút đầu với "
            "tốc độ R lít/phút rồi nghỉ P - A phút sau. Để bơm đạt ít nhất V lít "
            "nước (dừng ngay khi kết thúc phút vừa đủ hoặc vượt V lít), hãy tìm "
            "số chu kỳ trọn vẹn đủ P phút đã chạy qua và tổng số phút nguyên tối "
            "thiểu tính từ lúc bật máy."
        ),
        "inputDesc": "Gồm bốn dòng lần lượt ghi bốn số nguyên dương P, A, R và V.",
        "outputDesc": (
            "Gồm hai dòng: dòng 1 in số chu kỳ trọn vẹn đã chạy, "
            "dòng 2 in tổng số phút tối thiểu cần dùng."
        ),
        "constraints": "1 <= A < P <= 10^6, 1 <= R <= 10^6, 1 <= V <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P, R <= 1 000, 1 <= V <= 10^5.",
            "Subtest 2 (60%): 1 <= A < P <= 10^6, 1 <= R <= 10^6, 1 <= V <= 10^14.",
        ],
        "examples": [
            {
                "input": "10\n4\n5\n45",
                "explanation": (
                    "Mỗi chu kỳ 10 phút máy bơm được 4 * 5 = 20 lít nước. "
                    "Sau 2 chu kỳ trọn vẹn mất 20 phút, máy đã bơm 40 lít và còn thiếu 5 lít nữa. "
                    "Ở chu kỳ thứ ba chỉ cần thêm 1 phút bơm nên tổng thời gian là 21 phút."
                ),
            },
            {
                "input": "8\n3\n4\n24",
                "explanation": (
                    "Mỗi chu kỳ 8 phút máy bơm được 3 * 4 = 12 lít nước. "
                    "Sau 1 chu kỳ trọn vẹn tốn 8 phút máy có 12 lít, sang chu kỳ thứ hai máy bơm thêm đúng 3 phút là đủ 24 lít và dừng ngay không cần nghỉ. "
                    "Vậy có 1 chu kỳ trọn vẹn đã chạy và tổng thời gian bằng 11 phút."
                ),
            },
        ],
        "solution": (
            "# Tính lượng nước mỗi chu kỳ và xử lý trường hợp chia hết bằng (V - 1) // luong_ck\n"
            "p = int(input())\n"
            "a = int(input())\n"
            "r = int(input())\n"
            "v = int(input())\n"
            "luong_ck = a * r\n"
            "so_ck = (v - 1) // luong_ck\n"
            "con_lai = v - so_ck * luong_ck\n"
            "phut_them = (con_lai + r - 1) // r\n"
            "tong_phut = so_ck * p + phut_them\n"
            "print(so_ck)\n"
            "print(tong_phut)"
        ),
        "starterCode": (
            "p = int(input())\n"
            "a = int(input())\n"
            "r = int(input())\n"
            "v = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n2\n3\n1", 1),
            ("5\n2\n3\n6", 1),
            ("10\n4\n5\n45", 1),
            ("8\n3\n4\n24", 1),
            ("100\n25\n10\n100000", 2),
            ("1000000\n1\n1\n100000000", 2),
            ("60\n15\n20\n1000000000000", 2),
            ("123456\n54321\n99999\n12345678901234", 2),
            ("1000000\n999999\n1000000\n999999000000", 2),
            ("1000000\n1000\n1000\n100000000000000", 2),
        ],
    },
]
