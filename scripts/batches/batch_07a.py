# -*- coding: utf-8 -*-
"""
Đợt 7a: 25 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Thuộc 4 dạng: so-hoc, chu-so, day-so, chu-ky.
"""

PROBLEMS = [
    # 1. SH036
    {
        "id": "SH036",
        "title": "Kiểm tra số thuận nghịch nguyên tố",
        "filename": "THUANNGHICHNT.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, câu lạc bộ Toán vui Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Hải Châu tổ chức trò chơi săn thẻ báu trong sân trường. "
            "Mỗi tấm thẻ nhựa gắn một mã số nguyên dương N và chỉ được xếp vào rổ "
            "vàng nếu mã số đó vừa là số nguyên tố vừa đọc xuôi ngược đều giống "
            "nhau. Bạn Bảo Khang lớp 4A vừa nhặt được một tấm thẻ dưới gốc phượng "
            "nhưng chưa chắc có nên bỏ vào rổ vàng hay không. Em hãy viết chương "
            "trình giúp Bảo Khang kiểm tra nhanh mã số ấy."
        ),
        "requirement": (
            "Cho số nguyên dương N, hãy kiểm tra xem N có đồng thời là số nguyên "
            "tố và là số thuận nghịch (đọc xuôi ngược giống nhau) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra YES nếu N vừa là số nguyên tố vừa là số thuận nghịch, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "131",
                "explanation": (
                    "Số 131 chỉ chia hết cho 1 và chính nó nên đây là một số nguyên tố. "
                    "Khi đảo ngược thứ tự các chữ số của 131 ta vẫn nhận được đúng số 131. "
                    "Vì thỏa mãn cả hai điều kiện nên chương trình in ra YES."
                ),
            },
            {
                "input": "121",
                "explanation": (
                    "Số 121 đọc xuôi hay đọc ngược đều giống nhau nên là số thuận nghịch. "
                    "Tuy nhiên 121 bằng 11 nhân 11 nên không phải là số nguyên tố. "
                    "Do thiếu điều kiện nguyên tố nên chương trình in ra NO."
                ),
            },
        ],
        "solution": (
            "# Kiểm tra thuận nghịch trước rồi kiểm tra tính nguyên tố bằng cách duyệt ước tới căn bậc hai\n"
            "n = int(input())\n"
            "chuoi = str(n)\n"
            "hop_le = True\n"
            "if n < 2 or chuoi != chuoi[::-1]:\n"
            "    hop_le = False\n"
            "else:\n"
            "    u = 2\n"
            "    while u * u <= n:\n"
            "        if n % u == 0:\n"
            "            hop_le = False\n"
            "            break\n"
            "        u += 1\n"
            "if hop_le:\n"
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
            ("2", 1),
            ("121", 1),
            ("131", 1),
            ("10001", 2),
            ("10301", 2),
            ("79197", 2),
            ("98689", 2),
            ("100003", 2),
            ("999999", 2),
        ],
    },

    # 2. SH037
    {
        "id": "SH037",
        "title": "Bội chung nhỏ nhất và tổng thương ba số",
        "filename": "BCNNTONGTHUONG.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Để chuẩn bị trang trí hành lang chào mừng ngày hội đọc sách tại "
            "Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, ba tổ tình nguyện cùng "
            "gấp các dây sao giấy có độ dài từng đoạn lần lượt là A, B và C "
            "xăng-ti-mét. Thầy phụ trách muốn cắt ba dải băng giấy dài bằng nhau "
            "sao cho chiều dài chung là nhỏ nhất và mỗi dải đều ghép vừa khít "
            "bởi các đoạn sao tương ứng của từng tổ. Bạn Thanh Trúc cần tính "
            "chiều dài chung ấy cùng tổng số đoạn sao mà cả ba tổ phải ghép."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B, C. Hãy tìm bội chung nhỏ nhất M của "
            "ba số A, B, C và tính tổng các thương M // A + M // B + M // C."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên trên một dòng, cách nhau bởi dấu cách: bội chung nhỏ nhất M và tổng ba thương.",
        "constraints": "1 <= A, B, C <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 100.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^5.",
        ],
        "examples": [
            {
                "input": "2 3 4",
                "explanation": (
                    "Bội chung nhỏ nhất của ba số 2, 3 và 4 là 12 vì 12 là số nguyên dương nhỏ nhất chia hết cho cả ba số. "
                    "Ba thương tương ứng lần lượt là 12 / 2 = 6, 12 / 3 = 4 và 12 / 4 = 3. "
                    "Cộng ba thương lại ta nhận được 6 + 4 + 3 = 13, nên in ra 12 và 13."
                ),
            },
            {
                "input": "4 6 10",
                "explanation": (
                    "Xét ba số 4, 6 và 10, bội chung nhỏ nhất của chúng là 60. "
                    "Chia 60 cho từng số ta thu được các thương 15, 10 và 6. "
                    "Tổng của ba thương bằng 15 + 10 + 6 = 31, vậy hai số cần tìm là 60 và 31."
                ),
            },
        ],
        "solution": (
            "# Tìm BCNN lần lượt của (A, B) rồi với C bằng thuật toán Euclid, sau đó tính tổng thương\n"
            "a, b, c = map(int, input().split())\n"
            "x = a\n"
            "y = b\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "bcnn_ab = (a // x) * b\n"
            "x = bcnn_ab\n"
            "y = c\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "bcnn = (bcnn_ab // x) * c\n"
            "tong_thuong = bcnn // a + bcnn // b + bcnn // c\n"
            "print(bcnn, tong_thuong)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1 1", 1),
            ("2 3 4", 1),
            ("4 6 10", 1),
            ("12 18 30", 1),
            ("100 150 225", 2),
            ("1000 2500 3000", 2),
            ("997 991 983", 2),
            ("50000 75000 100000", 2),
            ("99991 99989 99971", 2),
            ("100000 99999 99998", 2),
        ],
    },

    # 3. SH038
    {
        "id": "SH038",
        "title": "Đếm số không chia hết cho bình phương",
        "filename": "DEMKHONGBINHPHUONG.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại phòng thực hành Tin học Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "cô giáo đang đánh số thứ tự các ô lưu trữ ảnh tư liệu từ L đến R. "
            "Để dễ phân loại nhóm ảnh gốc không bị trùng lặp định dạng, cô chọn "
            "riêng những ô có mã số tự nhiên không chia hết cho bình phương của "
            "bất kỳ số nguyên tố nào lớn hơn hoặc bằng 2. Bạn Minh Khoa lớp 5C "
            "muốn biết trước có tất cả bao nhiêu ô ảnh thỏa mãn quy ước này để "
            "chuẩn bị đủ nhãn dán phân màu."
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R (L <= R). Hãy đếm xem trong đoạn từ "
            "L đến R có bao nhiêu số tự nhiên không chia hết cho bình phương của "
            "bất kỳ số nguyên tố nào (số 1 được tính là hợp lệ)."
        ),
        "inputDesc": "Gồm một dòng ghi hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số lượng số thỏa mãn yêu cầu trong đoạn [L, R].",
        "constraints": "1 <= L <= R <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^5.",
        ],
        "examples": [
            {
                "input": "1 10",
                "explanation": (
                    "Trong đoạn từ 1 đến 10, các số chia hết cho bình phương số nguyên tố là 4, 8 (chia hết cho 2^2) và 9 (chia hết cho 3^2). "
                    "Bảy số còn lại gồm 1, 2, 3, 5, 6, 7 và 10 đều không chia hết cho bình phương số nguyên tố nào. "
                    "Vậy tổng cộng có 7 số thỏa mãn."
                ),
            },
            {
                "input": "10 25",
                "explanation": (
                    "Đoạn từ 10 đến 25 có tất cả 16 số nguyên dương liên tiếp. "
                    "Những số bị loại vì chia hết cho 4, 9 hoặc 25 là 12, 16, 18, 20, 24 và 25 gồm 6 số. "
                    "Lấy 16 trừ đi 6 ta thu được đúng 10 số hợp lệ."
                ),
            },
        ],
        "solution": (
            "# Sàng đánh dấu mọi bội của i*i với i >= 2, sau đó đếm các số chưa bị đánh dấu trong [L, R]\n"
            "l, r = map(int, input().split())\n"
            "hop_le = [True] * (r + 1)\n"
            "hop_le[0] = False\n"
            "i = 2\n"
            "while i * i <= r:\n"
            "    bp = i * i\n"
            "    for j in range(bp, r + 1, bp):\n"
            "        hop_le[j] = False\n"
            "    i += 1\n"
            "dem = 0\n"
            "for x in range(l, r + 1):\n"
            "    if hop_le[x]:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1", 1),
            ("4 4", 1),
            ("1 10", 1),
            ("10 25", 1),
            ("1 1000", 2),
            ("500 5000", 2),
            ("10000 30000", 2),
            ("1 50000", 2),
            ("99900 100000", 2),
            ("1 100000", 2),
        ],
    },

    # 4. SH039
    {
        "id": "SH039",
        "title": "Đếm cặp số nguyên tố tổng bằng N",
        "filename": "CAPNGUYENTOGOLDBACH.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi giao lưu câu lạc bộ Tin học trẻ tại Nhà Thiếu nhi "
            "Đà Nẵng bên bờ sông Hàn, ban tổ chức giới thiệu câu chuyện thú vị "
            "về mọi số chẵn lớn hơn 2 đều có thể tách thành tổng hai số nguyên tố. "
            "Mỗi đội nhận một bảng điểm mang số chẵn N và phải tìm ra có bao nhiêu "
            "cách ghép hai tấm thẻ mang số nguyên tố sao cho tổng đúng bằng N, "
            "không tính thứ tự đổi chỗ giữa hai tấm thẻ. Bạn Quỳnh Anh lớp 5A "
            "muốn lập trình để đếm chính xác mọi cách ghép hợp lệ."
        ),
        "requirement": (
            "Cho số nguyên dương chẵn N (N >= 4). Hãy đếm số cặp số nguyên tố "
            "(p, q) thỏa mãn p <= q và p + q = N."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương chẵn N.",
        "outputDesc": "In ra một số nguyên là số lượng cặp số nguyên tố (p, q) thỏa mãn.",
        "constraints": "4 <= N <= 10^5 và N là số chẵn.",
        "subtests": [
            "Subtest 1 (40%): 4 <= N <= 1 000.",
            "Subtest 2 (60%): 4 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Với số chẵn 10, ta tìm các cặp hai số nguyên tố có tổng bằng 10 và số đứng trước không vượt quá số đứng sau. "
                    "Có hai cách tách thỏa mãn là 3 + 7 = 10 và 5 + 5 = 10. "
                    "Vì vậy tổng số cặp tìm được bằng 2."
                ),
            },
            {
                "input": "24",
                "explanation": (
                    "Xét các số nguyên tố không vượt quá 12 để ghép với phần bù đến 24. "
                    "Ta tìm được ba cặp đều là số nguyên tố gồm (5, 19), (7, 17) và (11, 13). "
                    "Do đó số lượng cặp hợp lệ là 3."
                ),
            },
        ],
        "solution": (
            "# Sàng số nguyên tố tới N rồi duyệt p từ 2 tới N // 2 kiểm tra cả p và N - p\n"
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
            "for p in range(2, n // 2 + 1):\n"
            "    if nt[p] and nt[n - p]:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4", 1),
            ("6", 1),
            ("10", 1),
            ("100", 1),
            ("1000", 2),
            ("5000", 2),
            ("20000", 2),
            ("50000", 2),
            ("99998", 2),
            ("100000", 2),
        ],
    },

    # 5. SH040
    {
        "id": "SH040",
        "title": "Ước lớn nhất và số mũ thừa số nhỏ nhất",
        "filename": "UOCLONTHUASONHO.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Chiều thứ Sáu, lớp 5D Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê "
            "tổ chức góc học tập chia nhóm theo trò chơi giải mã viên bi số. "
            "Từ một số nguyên dương N ghi trên bảng, cô giáo yêu cầu học sinh "
            "tìm hai thông tin mật mã: thứ nhất là ước nguyên dương lớn nhất "
            "nhưng vẫn nhỏ hơn hẳn N, thứ hai là số lần liên tiếp có thể chia "
            "hết N cho ước nguyên tố nhỏ nhất của nó cho đến khi không chia hết "
            "được nữa. Bạn Gia Bảo muốn viết chương trình tìm ngay cả hai kết quả."
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 2). Hãy tìm ước nguyên dương lớn nhất "
            "nhỏ hơn N và số lần tối đa có thể chia N cho ước nguyên tố nhỏ nhất "
            "của N mà vẫn chia hết."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": (
            "Gồm hai dòng: dòng 1 ghi ước nguyên dương lớn nhất nhỏ hơn N; "
            "dòng 2 ghi số lần chia liên tiếp N cho ước nguyên tố nhỏ nhất của nó."
        ),
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "24",
                "explanation": (
                    "Ước nguyên tố nhỏ nhất của 24 là 2, nên ước nguyên dương lớn nhất nhỏ hơn 24 bằng 24 / 2 = 12. "
                    "Thực hiện chia liên tiếp cho 2 ta được 24 -> 12 -> 6 -> 3 rồi dừng lại vì 3 không chia hết cho 2. "
                    "Tổng cộng chia được 3 lần nên hai dòng kết quả lần lượt là 12 và 3."
                ),
            },
            {
                "input": "45",
                "explanation": (
                    "Số 45 có ước nguyên tố nhỏ nhất là 3, suy ra ước lớn nhất nhỏ hơn 45 là 45 / 3 = 15. "
                    "Chia liên tiếp 45 cho 3 cho kết quả 45 -> 15 -> 5 và không thể chia hết cho 3 thêm nữa. "
                    "Như vậy dòng đầu in 15 và dòng thứ hai in 2."
                ),
            },
        ],
        "solution": (
            "# Tìm ước nguyên tố nhỏ nhất p_min; ước lớn nhất nhỏ hơn N là N // p_min rồi đếm số mũ của p_min\n"
            "n = int(input())\n"
            "p_min = n\n"
            "d = 2\n"
            "while d * d <= n:\n"
            "    if n % d == 0:\n"
            "        p_min = d\n"
            "        break\n"
            "    d += 1\n"
            "uoc_lon = n // p_min\n"
            "so_lan = 0\n"
            "tam = n\n"
            "while tam % p_min == 0:\n"
            "    tam //= p_min\n"
            "    so_lan += 1\n"
            "print(uoc_lon)\n"
            "print(so_lan)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("9", 1),
            ("24", 1),
            ("45", 1),
            ("1024", 2),
            ("65536", 2),
            ("524288", 2),
            ("998001", 2),
            ("999983", 2),
            ("1000000", 2),
        ],
    },

    # 6. SH041
    {
        "id": "SH041",
        "title": "Bội chung nhỏ nhất không nhỏ hơn A",
        "filename": "BOICHUNGTUA.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên cảng cá Thọ Quang thuộc phường Sơn Trà, ba đội tàu thu gom rác "
            "thải nhựa trên vịnh Đà Nẵng định kỳ tập kết hàng hóa về bến sau mỗi "
            "P, Q và R ngày tính từ ngày khởi động hệ thống. Hôm nay đã là ngày "
            "thứ A trong sổ nhật ký vận hành kéo dài nhiều năm của ban quản lý "
            "bến cảng. Bạn Hải Đăng lớp 5B Trường Tiểu học Huỳnh Ngọc Huệ muốn tìm "
            "số thứ tự ngày sớm nhất kể từ ngày A mà cả ba đội tàu lại cùng cập "
            "bến trong một ngày."
        ),
        "requirement": (
            "Cho bốn số nguyên dương A, P, Q, R. Hãy tìm số nguyên dương X nhỏ "
            "nhất thỏa mãn X >= A và X chia hết cho cả ba số P, Q, R."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương A, P, Q, R cách nhau bởi dấu cách.",
        "outputDesc": "In ra số nguyên dương X nhỏ nhất thỏa mãn điều kiện bài toán.",
        "constraints": "1 <= A <= 10^12; 1 <= P, Q, R <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= 10^5; 1 <= P, Q, R <= 100.",
            "Subtest 2 (60%): 1 <= A <= 10^12; 1 <= P, Q, R <= 10^4.",
        ],
        "examples": [
            {
                "input": "20 3 4 6",
                "explanation": (
                    "Số chia hết cho cả 3, 4 và 6 phải là bội của bội chung nhỏ nhất của chúng là 12. "
                    "Các bội dương của 12 lần lượt là 12, 24, 36 và cứ thế tăng tiếp. "
                    "Số nhỏ nhất không nhỏ hơn 20 trong dãy này là 24."
                ),
            },
            {
                "input": "50 4 5 6",
                "explanation": (
                    "Bội chung nhỏ nhất của ba số 4, 5 và 6 bằng 60. "
                    "Các bội dương chia hết cho cả ba số là 60, 120, 180 và các bội lớn hơn. "
                    "Vì 60 đã lớn hơn hoặc bằng 50 nên giá trị nhỏ nhất cần tìm là 60."
                ),
            },
        ],
        "solution": (
            "# Tính L = BCNN(P, Q, R) rồi làm tròn lên A tới bội gần nhất của L\n"
            "a, p, q, r = map(int, input().split())\n"
            "bo_ba = (p, q, r)\n"
            "l = 1\n"
            "for so in bo_ba:\n"
            "    u = l\n"
            "    v = so\n"
            "    while v != 0:\n"
            "        u, v = v, u % v\n"
            "    l = (l // u) * so\n"
            "du = a % l\n"
            "if du == 0:\n"
            "    print(a)\n"
            "else:\n"
            "    print(a + l - du)"
        ),
        "starterCode": (
            "a, p, q, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1 1 1", 1),
            ("20 3 4 6", 1),
            ("50 4 5 6", 1),
            ("100 10 20 25", 1),
            ("1000000 12 18 30", 2),
            ("123456789 97 101 103", 2),
            ("10000000000 1000 1500 2500", 2),
            ("999999999999 9973 9967 9949", 2),
            ("500000000000 10000 9999 9998", 2),
            ("1000000000000 9999 9998 9997", 2),
        ],
    },

    # 7. SH042
    {
        "id": "SH042",
        "title": "Đếm cặp tích bằng N nguyên tố cùng nhau",
        "filename": "CAPNGUYENTOCUNG.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong kỳ thi chọn đội tuyển học sinh giỏi Tin học phường Ngũ Hành Sơn, "
            "cô giáo đưa ra bài toán xếp các cặp khối lập phương đánh số lên hai "
            "đĩa cân điện tử. Hai đĩa cân cần chọn hai số nguyên dương a và b có "
            "thứ tự rõ ràng giữa đĩa trái và đĩa phải sao cho tích của chúng bằng "
            "đúng số lớn N cho trước, đồng thời hai số không có ước chung nào lớn "
            "hơn 1. Bạn Nhật Minh lớp 5E muốn tính thật nhanh có bao nhiêu cách "
            "chọn cặp số như vậy kể cả khi N rất lớn."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm số cặp số nguyên dương có thứ tự "
            "(a, b) sao cho a * b = N và ước chung lớn nhất của a và b bằng 1."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng cặp (a, b) thỏa mãn.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Các cặp số nguyên dương có tích bằng 6 là (1, 6), (2, 3), (3, 2) và (6, 1). "
                    "Kiểm tra ước chung lớn nhất của từng cặp thấy cả bốn cặp đều có ước chung lớn nhất bằng 1. "
                    "Vì vậy có tất cả 4 cặp thỏa mãn."
                ),
            },
            {
                "input": "30",
                "explanation": (
                    "Số 30 tách thành tích ba số nguyên tố khác nhau là 2, 3 và 5. "
                    "Mỗi thừa số nguyên tố chỉ có thể đặt trọn về a hoặc về b, tạo ra tám cặp: (1, 30), (2, 15), (3, 10), (5, 6), (6, 5), (10, 3), (15, 2) và (30, 1). "
                    "Do đó tổng số cặp hợp lệ là 8."
                ),
            },
        ],
        "solution": (
            "# Mỗi thừa số nguyên tố phân biệt của N có 2 cách chọn đặt vào a hoặc b nên kết quả là 2^k\n"
            "n = int(input())\n"
            "tam = n\n"
            "kq = 1\n"
            "if tam % 2 == 0:\n"
            "    kq *= 2\n"
            "    while tam % 2 == 0:\n"
            "        tam //= 2\n"
            "d = 3\n"
            "while d * d <= tam:\n"
            "    if tam % d == 0:\n"
            "        kq *= 2\n"
            "        while tam % d == 0:\n"
            "            tam //= d\n"
            "    d += 2\n"
            "if tam > 1:\n"
            "    kq *= 2\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("6", 1),
            ("12", 1),
            ("30", 1),
            ("210", 2),
            ("30030", 2),
            ("999999937", 2),
            ("200560490130", 2),
            ("999999999989", 2),
            ("1000000000000", 2),
        ],
    },

    # 8. CS036
    {
        "id": "CS036",
        "title": "Kiểm tra số hạnh phúc",
        "filename": "SOHANHPHUC.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong giờ sinh hoạt cuối tuần tại Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Hải Châu, cô chủ nhiệm giới thiệu trò chơi biến đổi tấm thẻ số đầy "
            "bất ngờ. Bắt đầu từ một số nguyên dương N, ở mỗi lượt chơi ta thay "
            "số hiện tại bằng tổng bình phương tất cả các chữ số của nó. Nếu sau "
            "một số hữu hạn lượt mà số thu được trở về đúng 1 thì N được gọi là "
            "số hạnh phúc, còn nếu rơi vào vòng lặp vô tận thì không phải. Em "
            "hãy giúp bạn Phương Nhi kiểm tra tấm thẻ số N."
        ),
        "requirement": (
            "Cho số nguyên dương N. Thực hiện lặp lại phép thay số hiện tại bằng "
            "tổng bình phương các chữ số của nó; kiểm tra xem quá trình này có "
            "dừng ở số 1 hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số hạnh phúc, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "19",
                "explanation": (
                    "Bắt đầu từ 19 ta có 1^2 + 9^2 = 82, sau đó 8^2 + 2^2 = 68 rồi 6^2 + 8^2 = 100. "
                    "Ở bước tiếp theo 1^2 + 0^2 + 0^2 = 1 nên quá trình đạt đúng đích. "
                    "Vì vậy 19 là số hạnh phúc và chương trình in ra YES."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Biến đổi từ 20 lần lượt tạo ra dãy 4, 16, 37, 58, 89, 145, 42 rồi quay trở lại đúng 20. "
                    "Chuỗi giá trị lặp lại vòng tròn mãi mà không bao giờ chạm tới 1. "
                    "Do đó 20 không phải số hạnh phúc và chương trình in ra NO."
                ),
            },
        ],
        "solution": (
            "# Lưu các giá trị đã xuất hiện vào tập hợp để phát hiện vòng lặp vô hạn\n"
            "n = int(input())\n"
            "da_gap = set()\n"
            "hien = n\n"
            "while hien != 1 and hien not in da_gap:\n"
            "    da_gap.add(hien)\n"
            "    tong_bp = 0\n"
            "    tam = hien\n"
            "    while tam > 0:\n"
            "        cs = tam % 10\n"
            "        tong_bp += cs * cs\n"
            "        tam //= 10\n"
            "    hien = tong_bp\n"
            "if hien == 1:\n"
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
            ("7", 1),
            ("19", 1),
            ("20", 1),
            ("100", 2),
            ("999", 2),
            ("12345", 2),
            ("100000", 2),
            ("999983", 2),
            ("1000000", 2),
        ],
    },

    # 9. CS037
    {
        "id": "CS037",
        "title": "Đổi chỗ chữ số đầu và cuối",
        "filename": "DOICHOCHUSODAUCUOI.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng thứ Tư, nhóm bạn lớp 4C Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh "
            "Khê chơi trò ghép biển số xe đồ chơi bằng các thẻ nhựa rời. Khi vô "
            "tình làm rơi chiếc biển có số nguyên dương N gồm ít nhất hai chữ số, "
            "bạn Đức Anh gắn nhầm khiến chữ số đầu tiên và chữ số cuối cùng đổi "
            "vị trí cho nhau, còn các chữ số ở giữa giữ nguyên. Trước khi lắp lại "
            "cho đúng, cả nhóm tò mò muốn biết giá trị số mới nhận được cùng tổng "
            "của số ban đầu với số mới ấy."
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất hai chữ số. Tạo số mới M bằng cách "
            "hoán đổi chữ số đầu tiên và chữ số cuối cùng của N (bỏ các chữ số 0 "
            "vô nghĩa ở đầu nếu có), sau đó in ra M và tổng N + M."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên trên một dòng, cách nhau bởi dấu cách: số mới M và tổng N + M.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "1234",
                "explanation": (
                    "Đổi chỗ chữ số đầu 1 và chữ số cuối 4 của 1234, giữ nguyên hai chữ số giữa 23 ta được số mới 4231. "
                    "Cộng số ban đầu với số mới cho tổng 1234 + 4231 = 5465. "
                    "Chương trình in ra 4231 và 5465 trên cùng một dòng."
                ),
            },
            {
                "input": "5020",
                "explanation": (
                    "Hoán đổi chữ số đầu 5 và chữ số cuối 0 của 5020 ta thu được dãy chữ số 0025. "
                    "Bỏ hai chữ số 0 vô nghĩa ở đầu nên số nguyên mới có giá trị bằng 25. "
                    "Tổng của hai số bằng 5020 + 25 = 5045, do đó in ra 25 và 5045."
                ),
            },
        ],
        "solution": (
            "# Tách xâu để hoán đổi ký tự đầu và cuối, chuyển về số nguyên tự động bỏ số 0 vô nghĩa\n"
            "s = input().strip()\n"
            "n = int(s)\n"
            "s_moi = s[-1] + s[1:-1] + s[0]\n"
            "m = int(s_moi)\n"
            "print(m, n + m)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("12", 1),
            ("507", 1),
            ("1000", 1),
            ("1234", 2),
            ("5020", 2),
            ("55555", 2),
            ("123456", 2),
            ("987650", 2),
            ("1000000", 2),
        ],
    },

    # 10. CS038
    {
        "id": "CS038",
        "title": "Đếm số có các chữ số đôi một khác nhau",
        "filename": "DEMCHUSOKHACNHAU.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhân dịp hội chợ sách thiếu nhi tại công viên 29 Tháng 3 ở Đà Nẵng, "
            "ban tổ chức in các vé quay thưởng đánh số liên tiếp từ 1 đến N. "
            "Theo thể lệ của gian hàng toán học vui, một tấm vé được tặng thêm "
            "huy hiệu ngôi sao nếu toàn bộ các chữ số ghi trên tấm vé đó đều "
            "khác nhau hoàn toàn, không có chữ số nào lặp lại từ hai lần trở lên. "
            "Bạn Bảo Trân Trường Tiểu học Huỳnh Ngọc Huệ muốn đếm xem ban tổ chức "
            "cần chuẩn bị bao nhiêu chiếc huy hiệu ngôi sao."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm xem trong các số nguyên dương từ 1 "
            "đến N có bao nhiêu số mà tất cả các chữ số trong cách viết thập phân "
            "của nó đều đôi một khác nhau."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng số thỏa mãn điều kiện.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "25",
                "explanation": (
                    "Trong các số từ 1 đến 25 chỉ có hai số bị lặp chữ số là 11 và 22. "
                    "Mọi số còn lại đều có các chữ số đôi một phân biệt. "
                    "Do đó số lượng số thỏa mãn bằng 25 - 2 = 23."
                ),
            },
            {
                "input": "120",
                "explanation": (
                    "Từ 1 đến 99 có 90 số thỏa mãn sau khi bỏ 9 số lặp là 11, 22, ..., 99. "
                    "Từ 100 đến 120 có 21 số nhưng bị loại 12 số gồm 100, 101 và 110 đến 119, còn lại 9 số. "
                    "Cộng hai đoạn ta nhận được 90 + 9 = 99 số."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng số từ 1 đến N và so sánh độ dài xâu với kích thước tập hợp chữ số của nó\n"
            "n = int(input())\n"
            "dem = 0\n"
            "for x in range(1, n + 1):\n"
            "    s = str(x)\n"
            "    if len(s) == len(set(s)):\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("10", 1),
            ("25", 1),
            ("120", 1),
            ("1000", 2),
            ("5000", 2),
            ("12345", 2),
            ("54321", 2),
            ("98765", 2),
            ("100000", 2),
        ],
    },

    # 11. CS039
    {
        "id": "CS039",
        "title": "Chuyển đổi số sang chữ số La Mã",
        "filename": "SOSANGLAMA.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong giờ Mỹ thuật kết hợp Lịch sử tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Liên Chiểu, các bạn nhỏ cùng thiết kế mô hình mặt đồng hồ cổ "
            "và bảng niên đại trưng bày ở góc lớp. Cô giáo giao nhiệm vụ cho mỗi "
            "nhóm chuyển đổi một mốc số nguyên dương N thành ký hiệu chữ số La Mã "
            "chuẩn để khắc lên tấm bìa gỗ mô phỏng. Bạn Khánh Linh muốn viết một "
            "chương trình giúp cả lớp đổi nhanh và không bao giờ viết nhầm các "
            "nhóm chữ ghép trừ như IV hay CM."
        ),
        "requirement": (
            "Cho số nguyên dương N (1 <= N <= 3999). Hãy đổi N sang biểu diễn "
            "chữ số La Mã chuẩn gồm các ký tự in hoa I, V, X, L, C, D, M."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra xâu ký tự là số La Mã tương ứng với N.",
        "constraints": "1 <= N <= 3 999.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 3 999.",
        ],
        "examples": [
            {
                "input": "58",
                "explanation": (
                    "Số 58 tách theo các giá trị chuẩn thành 50 + 5 + 3. "
                    "Trong hệ chữ số La Mã, 50 viết là L, 5 viết là V và 3 viết là III. "
                    "Ghép nối lại theo thứ tự giảm dần ta thu được xâu LVIII."
                ),
            },
            {
                "input": "1994",
                "explanation": (
                    "Tách số 1994 thành tổng các mốc La Mã chuẩn là 1000 + 900 + 90 + 4. "
                    "Từng phần tương ứng với các cụm M, CM, XC và IV. "
                    "Nối liền bốn cụm đó lại cho kết quả đúng là MCMXCIV."
                ),
            },
        ],
        "solution": (
            "# Duyệt bảng giá trị La Mã giảm dần và trừ tham lam để ghép ký hiệu\n"
            "n = int(input())\n"
            "gia_tri = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]\n"
            "ky_hieu = [\"M\", \"CM\", \"D\", \"CD\", \"C\", \"XC\", \"L\", \"XL\", \"X\", \"IX\", \"V\", \"IV\", \"I\"]\n"
            "kq = []\n"
            "for i in range(len(gia_tri)):\n"
            "    while n >= gia_tri[i]:\n"
            "        kq.append(ky_hieu[i])\n"
            "        n -= gia_tri[i]\n"
            "print(\"\".join(kq))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("4", 1),
            ("58", 1),
            ("99", 1),
            ("444", 2),
            ("999", 2),
            ("1994", 2),
            ("2026", 2),
            ("3888", 2),
            ("3999", 2),
        ],
    },

    # 12. CS040
    {
        "id": "CS040",
        "title": "Giải mã số La Mã sang hệ thập phân",
        "filename": "GIAIMALAMA.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuyến tham quan cuối tuần đưa học sinh lớp 5A Trường Tiểu học "
            "Ông Ích Đường, xã Hòa Vang tới phòng trưng bày cổ vật châu Âu "
            "tại trung tâm thành phố Đà Nẵng. Trên nhiều khung tranh và tấm biển "
            "đồng cổ có khắc năm chế tác bằng các dãy chữ số La Mã dài khiến các "
            "bạn mất khá nhiều thời gian nhẩm tính. Bạn Trọng Nghĩa nảy ra ý tưởng "
            "viết một công cụ nhỏ tự động dịch mọi dãy chữ số La Mã chuẩn về số "
            "thập phân quen thuộc."
        ),
        "requirement": (
            "Cho xâu S biểu diễn một số La Mã chuẩn hợp lệ có giá trị trong đoạn "
            "từ 1 đến 3999. Hãy đổi S về giá trị số nguyên dương trong hệ thập phân."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu ký tự in hoa S là số La Mã hợp lệ.",
        "outputDesc": "In ra số nguyên dương trong hệ thập phân tương ứng với S.",
        "constraints": "Xâu S là số La Mã chuẩn biểu diễn số nguyên từ 1 đến 3 999.",
        "subtests": [
            "Subtest 1 (40%): Giá trị của S nằm trong đoạn từ 1 đến 100.",
            "Subtest 2 (60%): Giá trị của S nằm trong đoạn từ 1 đến 3 999.",
        ],
        "examples": [
            {
                "input": "XLII",
                "explanation": (
                    "Ký tự X (10) đứng trước L (50) có giá trị nhỏ hơn nên được tính theo phép trừ, cho cụm XL bằng 40. "
                    "Hai ký tự I đứng sau mỗi ký tự góp thêm 1 đơn vị. "
                    "Tổng giá trị thập phân thu được bằng 40 + 1 + 1 = 42."
                ),
            },
            {
                "input": "MCMXCIV",
                "explanation": (
                    "Lần lượt đọc từ trái sang phải, ta gặp M (1000), CM (900), XC (90) và IV (4). "
                    "Các cặp ký tự nhỏ đứng trước ký tự lớn hơn như CM, XC và IV đều áp dụng quy tắc trừ. "
                    "Cộng dồn tất cả lại ta thu được 1000 + 900 + 90 + 4 = 1994."
                ),
            },
        ],
        "solution": (
            "# Tra giá trị từng ký tự La Mã: nếu nhỏ hơn ký tự liền sau thì trừ, ngược lại thì cộng\n"
            "s = input().strip()\n"
            "bang = {\"I\": 1, \"V\": 5, \"X\": 10, \"L\": 50, \"C\": 100, \"D\": 500, \"M\": 1000}\n"
            "tong = 0\n"
            "n = len(s)\n"
            "for i in range(n):\n"
            "    gt = bang[s[i]]\n"
            "    if i + 1 < n and gt < bang[s[i + 1]]:\n"
            "        tong -= gt\n"
            "    else:\n"
            "        tong += gt\n"
            "print(tong)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("I", 1),
            ("IX", 1),
            ("XLII", 1),
            ("XCIX", 1),
            ("CDXLIV", 2),
            ("DCCC", 2),
            ("MCMXCIV", 2),
            ("MMXXVI", 2),
            ("MMMDCCCLXXXVIII", 2),
            ("MMMCMXCIX", 2),
        ],
    },

    # 13. CS041
    {
        "id": "CS041",
        "title": "Đếm tổng số chữ số một từ một đến N",
        "filename": "DEMCHUSO1DENN.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Xưởng in nhãn mác sách giáo khoa ở khu công nghiệp Hòa Khánh, Đà Nẵng "
            "nhận đơn hàng đánh số thứ tự liên tiếp từ 1 đến N cho kho sách thư viện "
            "liên trường. Trong khi chuẩn bị khuôn chữ kim loại, chú kỹ thuật viên "
            "muốn ước lượng chính xác xem khuôn chữ số 1 sẽ phải dập xuống giấy bao "
            "nhiêu lượt tất cả trên toàn bộ bộ nhãn. Bạn Anh Thư lớp 5B Trường Tiểu "
            "học Hồng Quang tình nguyện viết chương trình tính nhanh con số này kể "
            "cả khi N lên đến hàng nghìn tỷ."
        ),
        "requirement": (
            "Cho số nguyên dương N. Khi viết tất cả các số nguyên dương từ 1 đến N "
            "trong hệ thập phân, hãy đếm tổng số lần xuất hiện của chữ số 1 ở mọi "
            "hàng (hàng đơn vị, hàng chục, hàng trăm, ...)."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng số lần chữ số 1 xuất hiện từ 1 đến N.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "13",
                "explanation": (
                    "Trong các số từ 1 đến 13, những số chứa chữ số 1 là 1, 10, 11, 12 và 13. "
                    "Riêng số 11 có hai chữ số 1, bốn số còn lại mỗi số có một chữ số 1. "
                    "Tổng cộng chữ số 1 xuất hiện 1 + 1 + 2 + 1 + 1 = 6 lần."
                ),
            },
            {
                "input": "25",
                "explanation": (
                    "Ở hàng đơn vị, chữ số 1 xuất hiện trong các số 1, 11 và 21 gồm 3 lần. "
                    "Ở hàng chục, chữ số 1 xuất hiện trong cả mười số từ 10 đến 19 gồm 10 lần. "
                    "Cộng cả hai hàng lại ta có tổng cộng 3 + 10 = 13 chữ số 1."
                ),
            },
        ],
        "solution": (
            "# Đếm số lần chữ số 1 xuất hiện riêng theo từng bậc 10^k trong O(log N)\n"
            "n = int(input())\n"
            "dem = 0\n"
            "bac = 1\n"
            "while bac <= n:\n"
            "    cao = n // (bac * 10)\n"
            "    hien_tai = (n // bac) % 10\n"
            "    thap = n % bac\n"
            "    if hien_tai == 0:\n"
            "        dem += cao * bac\n"
            "    elif hien_tai == 1:\n"
            "        dem += cao * bac + thap + 1\n"
            "    else:\n"
            "        dem += (cao + 1) * bac\n"
            "    bac *= 10\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("9", 1),
            ("13", 1),
            ("100", 1),
            ("100000", 2),
            ("111111", 2),
            ("123456789", 2),
            ("1000000000", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },

    # 14. DS037
    {
        "id": "DS037",
        "title": "Tổng dãy tích vị trí và số lẻ",
        "filename": "TONGTICHSOLE.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong sân trường rợp bóng cây của Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Thanh Khê, đội mỹ thuật nhí xếp các tấm thảm hình chữ nhật trang trí "
            "dọc hành lang thành N hàng liên tiếp. Hàng thứ 1 đặt 1 tấm dài 1 ô, "
            "hàng thứ 2 đặt 2 tấm mỗi tấm dài 3 ô, hàng thứ 3 đặt 3 tấm mỗi tấm "
            "dài 5 ô, và cứ thế hàng thứ k có k tấm mỗi tấm dài 2k - 1 ô vuông. "
            "Bạn Bảo Ngọc cần biết tổng số ô vuông màu trên toàn bộ N hàng thảm."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tính tổng dãy số sau: "
            "S = 1 * 1 + 2 * 3 + 3 * 5 + ... + N * (2 * N - 1)."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là giá trị tổng S.",
        "constraints": "1 <= N <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Với N = 3, dãy gồm ba số hạng lần lượt là 1 x 1 = 1, 2 x 3 = 6 và 3 x 5 = 15. "
                    "Cộng cả ba số hạng lại ta được 1 + 6 + 15 = 22. "
                    "Vậy tổng cần tìm bằng 22."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Năm số hạng đầu tiên của dãy là 1 x 1 = 1, 2 x 3 = 6, 3 x 5 = 15, 4 x 7 = 28 và 5 x 9 = 45. "
                    "Cộng lần lượt các giá trị này ta thu được 1 + 6 + 15 + 28 + 45 = 95. "
                    "Do đó chương trình in ra 95."
                ),
            },
        ],
        "solution": (
            "# Duyệt từ hàng 1 đến N đồng thời tăng số lẻ thêm 2 sau mỗi bước\n"
            "n = int(input())\n"
            "tong = 0\n"
            "so_le = 1\n"
            "hang = 1\n"
            "while hang <= n:\n"
            "    tong += hang * so_le\n"
            "    so_le += 2\n"
            "    hang += 1\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("3", 1),
            ("100", 1),
            ("250", 2),
            ("1000", 2),
            ("2500", 2),
            ("5000", 2),
            ("9999", 2),
            ("10000", 2),
        ],
    },

    # 15. DS038
    {
        "id": "DS038",
        "title": "Số hạng và tổng dãy Pell chia dư",
        "filename": "DAYPELLCHIADU.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Buổi ngoại khóa khoa học tại Trường Tiểu học Huỳnh Ngọc Huệ, phường Ngũ Hành "
            "Sơn giới thiệu với học sinh dãy số Pell nổi tiếng có tốc độ tăng "
            "rất nhanh. Hai giá trị khởi đầu của dãy là P_0 = 0 và P_1 = 1, còn "
            "mọi số hạng tiếp theo đều bằng hai lần số đứng ngay trước nó cộng "
            "thêm số đứng trước nữa. Vì các giá trị càng về sau càng lớn nên "
            "thầy giáo chỉ yêu cầu bạn Thùy Linh tìm phần dư khi chia cho 10007 "
            "của số hạng thứ N và của tổng từ P_1 đến P_N."
        ),
        "requirement": (
            "Cho dãy Pell với P_0 = 0, P_1 = 1 và P_k = 2 * P_{k-1} + P_{k-2} "
            "(k >= 2). Với số nguyên dương N (N >= 2), hãy in ra phần dư của "
            "P_N khi chia cho 10007 và phần dư của tổng P_1 + P_2 + ... + P_N "
            "khi chia cho 10007."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên trên một dòng, cách nhau bởi dấu cách: P_N mod 10007 và tổng P_1..P_N mod 10007.",
        "constraints": "2 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Các số hạng đầu của dãy Pell là P_0 = 0, P_1 = 1, P_2 = 2 x 1 + 0 = 2 và P_3 = 2 x 2 + 1 = 5. "
                    "Tổng từ P_1 đến P_3 bằng 1 + 2 + 5 = 8. "
                    "Cả 5 và 8 đều nhỏ hơn 10007 nên kết quả in ra là 5 và 8."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Tiếp tục tính theo công thức ta được P_1 = 1, P_2 = 2, P_3 = 5, P_4 = 12 và P_5 = 29. "
                    "Cộng năm số hạng đầu cho tổng bằng 1 + 2 + 5 + 12 + 29 = 49. "
                    "Khi chia cho 10007, phần dư tương ứng là 29 và 49."
                ),
            },
        ],
        "solution": (
            "# Tính lần lượt từng số hạng dãy Pell và cộng dồn tổng theo modulo 10007\n"
            "n = int(input())\n"
            "mod = 10007\n"
            "p0 = 0\n"
            "p1 = 1\n"
            "tong = 1\n"
            "for _ in range(2, n + 1):\n"
            "    p2 = (2 * p1 + p0) % mod\n"
            "    tong = (tong + p2) % mod\n"
            "    p0 = p1\n"
            "    p1 = p2\n"
            "print(p1, tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("3", 1),
            ("5", 1),
            ("20", 1),
            ("100", 2),
            ("500", 2),
            ("1000", 2),
            ("10000", 2),
            ("50000", 2),
            ("100000", 2),
        ],
    },

    # 16. DS039
    {
        "id": "DS039",
        "title": "Dãy cộng tổng chữ số hai số trước",
        "filename": "DAYTONGCHUSOTRUOC.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ ra chơi tại Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "hai bạn Hoàng Nam và Thảo Vy bày ra trò viết dãy số bí mật lên "
            "bảng con. Trước hết hai bạn chọn tùy ý hai số nguyên dương khởi "
            "đầu là A và B. Từ số thứ ba trở đi, mỗi số mới được tạo bằng cách "
            "lấy tổng các chữ số của hai số đứng liền ngay trước nó cộng lại "
            "với nhau. Em hãy giúp hai bạn tìm nhanh giá trị của số hạng đứng "
            "ở vị trí thứ N trong dãy."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B, N (N >= 3). Xây dựng dãy số với "
            "x_1 = A, x_2 = B và với mọi k >= 3 thì x_k bằng tổng chữ số của "
            "x_{k-2} cộng tổng chữ số của x_{k-1}. Hãy tìm giá trị x_N."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, N cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là giá trị của số hạng thứ N.",
        "constraints": "1 <= A, B <= 10^6; 3 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1 000; 3 <= N <= 500.",
            "Subtest 2 (60%): 1 <= A, B <= 10^6; 3 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "12 25 5",
                "explanation": (
                    "Ta có x_1 = 12 (tổng chữ số 3) và x_2 = 25 (tổng chữ số 7), suy ra x_3 = 3 + 7 = 10. "
                    "Tiếp tục x_4 = 7 + (1 + 0) = 8 và x_5 = (1 + 0) + 8 = 9. "
                    "Do đó số hạng đứng ở vị trí thứ 5 bằng 9."
                ),
            },
            {
                "input": "19 28 6",
                "explanation": (
                    "Hai số đầu 19 và 28 đều có tổng chữ số bằng 10 nên x_3 = 10 + 10 = 20. "
                    "Các số tiếp theo lần lượt là x_4 = 10 + 2 = 12, x_5 = 2 + 3 = 5 và x_6 = 3 + 5 = 8. "
                    "Vậy số hạng thứ 6 của dãy là 8."
                ),
            },
        ],
        "solution": (
            "# Phát hiện chu kỳ của cặp hai số hạng liên tiếp (x_{k-2}, x_{k-1}) để nhảy nhanh tới vị trí N\n"
            "a, b, n = map(int, input().split())\n"
            "ds = [a, b]\n"
            "da_thay = {}\n"
            "kq = -1\n"
            "for _ in range(2, n):\n"
            "    cap = (ds[-2], ds[-1])\n"
            "    if cap in da_thay:\n"
            "        bat_dau = da_thay[cap]\n"
            "        chu_ky = (len(ds) - 2) - bat_dau\n"
            "        kq = ds[bat_dau + (n - 1 - bat_dau) % chu_ky]\n"
            "        break\n"
            "    da_thay[cap] = len(ds) - 2\n"
            "    t1 = 0\n"
            "    u = ds[-2]\n"
            "    while u > 0:\n"
            "        t1 += u % 10\n"
            "        u //= 10\n"
            "    t2 = 0\n"
            "    v = ds[-1]\n"
            "    while v > 0:\n"
            "        t2 += v % 10\n"
            "        v //= 10\n"
            "    ds.append(t1 + t2)\n"
            "if kq == -1:\n"
            "    kq = ds[n - 1]\n"
            "print(kq)"
        ),
        "starterCode": (
            "a, b, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1 3", 1),
            ("12 25 5", 1),
            ("19 28 6", 1),
            ("99 99 50", 1),
            ("1234 5678 1000", 2),
            ("99999 88888 5000", 2),
            ("100000 999999 12345", 2),
            ("543210 678901 50000", 2),
            ("999999 999999 99999", 2),
            ("1000000 999999 100000", 2),
        ],
    },

    # 17. DS040
    {
        "id": "DS040",
        "title": "Số nguyên tố theo vị trí và tổng đoạn",
        "filename": "DAYNGUYENTOLR.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Tại câu lạc bộ lập trình nhí Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Sơn Trà, thầy giáo treo một băng giấy dài liệt kê liên tiếp các số "
            "nguyên tố theo thứ tự tăng dần bắt đầu từ vị trí thứ 1 là số 2, vị "
            "trí thứ 2 là số 3, vị trí thứ 3 là số 5. Trong bài thực hành hôm "
            "nay, thầy chọn hai vị trí L và R rồi yêu cầu bạn Gia Hân đọc ra số "
            "nguyên tố nằm ở hai đầu mút L, R cùng tổng toàn bộ các số nguyên tố "
            "nằm trong đoạn vị trí đó."
        ),
        "requirement": (
            "Xét dãy các số nguyên tố tăng dần p_1 = 2, p_2 = 3, p_3 = 5, ... "
            "Cho hai vị trí nguyên dương L và R (L <= R), hãy tìm p_L, p_R và "
            "tổng p_L + p_{L+1} + ... + p_R."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": (
            "Gồm hai dòng: dòng 1 in p_L và p_R cách nhau bởi dấu cách; "
            "dòng 2 in tổng các số nguyên tố từ vị trí L đến vị trí R."
        ),
        "constraints": "1 <= L <= R <= 5 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 100.",
            "Subtest 2 (60%): 1 <= L <= R <= 5 000.",
        ],
        "examples": [
            {
                "input": "2 5",
                "explanation": (
                    "Năm số nguyên tố đầu tiên là 2, 3, 5, 7 và 11, nên số thứ 2 là 3 và số thứ 5 là 11. "
                    "Tổng các số nguyên tố từ vị trí 2 đến vị trí 5 bằng 3 + 5 + 7 + 11 = 26. "
                    "Vì thế dòng đầu in 3 11 và dòng thứ hai in 26."
                ),
            },
            {
                "input": "1 4",
                "explanation": (
                    "Bốn số nguyên tố đầu tiên của dãy lần lượt là 2, 3, 5 và 7. "
                    "Hai số tại đầu mút vị trí 1 và 4 là 2 và 7, còn tổng của chúng bằng 2 + 3 + 5 + 7 = 17. "
                    "Chương trình in 2 7 ở dòng đầu và 17 ở dòng tiếp theo."
                ),
            },
        ],
        "solution": (
            "# Sàng tới 50000 đủ hơn 5000 số nguyên tố, lưu danh sách rồi lấy theo chỉ số L..R\n"
            "l, r = map(int, input().split())\n"
            "gioi_han = 50000\n"
            "la_nt = [True] * (gioi_han + 1)\n"
            "la_nt[0] = False\n"
            "la_nt[1] = False\n"
            "i = 2\n"
            "while i * i <= gioi_han:\n"
            "    if la_nt[i]:\n"
            "        for j in range(i * i, gioi_han + 1, i):\n"
            "            la_nt[j] = False\n"
            "    i += 1\n"
            "ds_nt = []\n"
            "for x in range(2, gioi_han + 1):\n"
            "    if la_nt[x]:\n"
            "        ds_nt.append(x)\n"
            "tong = sum(ds_nt[l - 1:r])\n"
            "print(ds_nt[l - 1], ds_nt[r - 1])\n"
            "print(tong)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1", 1),
            ("1 4", 1),
            ("2 5", 1),
            ("10 100", 1),
            ("1 500", 2),
            ("200 1000", 2),
            ("1000 2500", 2),
            ("2500 5000", 2),
            ("5000 5000", 2),
            ("1 5000", 2),
        ],
    },

    # 18. DS041
    {
        "id": "DS041",
        "title": "Tổng nhóm lũy thừa của hai chứa N",
        "filename": "TONGNHOMLUYTHUA2.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Để sắp xếp kho sách điện tử tại Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Thanh Khê, các em học sinh chia toàn bộ mã sách nguyên dương thành "
            "từng tầng giá theo quy luật nhân đôi sức chứa: tầng 1 chỉ có sách "
            "số 1, tầng 2 gồm các sách 2 và 3, tầng 3 gồm 4, 5, 6 và 7, cứ thế "
            "mỗi tầng sau chứa gấp đôi số cuốn của tầng liền trước. Khi biết mã "
            "một cuốn sách là N, bạn Thiên Ân muốn tính tổng mọi mã sách nằm "
            "cùng tầng với nó chia lấy dư cho 1000000007."
        ),
        "requirement": (
            "Các số nguyên dương được chia thành các nhóm liên tiếp: nhóm 1 gồm "
            "[1], nhóm 2 gồm [2, 3], nhóm 3 gồm [4, 5, 6, 7], ..., nhóm k gồm "
            "2^(k-1) số từ 2^(k-1) đến 2^k - 1. Cho số nguyên dương N, tính tổng "
            "tất cả các số trong cùng nhóm chứa N, chia lấy dư cho 1000000007."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra phần dư khi chia tổng các số cùng nhóm với N cho 1000000007.",
        "constraints": "1 <= N <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Số 5 nằm trong nhóm thứ 3 gồm bốn số liên tiếp là 4, 5, 6 và 7. "
                    "Tổng của cả nhóm này bằng 4 + 5 + 6 + 7 = 22. "
                    "Chia 22 cho 1000000007 vẫn giữ nguyên số dư là 22."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Số 10 thuộc nhóm thứ 4 gồm tám số từ 8 đến 15. "
                    "Cộng toàn bộ tám số từ 8 đến 15 ta được (8 + 15) x 8 / 2 = 92. "
                    "Vì 92 nhỏ hơn 1000000007 nên số dư cuối cùng bằng 92."
                ),
            },
        ],
        "solution": (
            "# Tìm lũy thừa lớn nhất của 2 không vượt quá N là đầu nhóm, tính tổng cấp số cộng rồi chia dư\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "dau = 1\n"
            "while dau * 2 <= n:\n"
            "    dau *= 2\n"
            "cuoi = dau * 2 - 1\n"
            "tong = ((dau + cuoi) * dau // 2) % mod\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("5", 1),
            ("10", 1),
            ("1000000", 2),
            ("1073741823", 2),
            ("1073741824", 2),
            ("1000000000000", 2),
            ("70368744177664", 2),
            ("100000000000000", 2),
        ],
    },

    # 19. DS042
    {
        "id": "DS042",
        "title": "Tổng N phần tử đầu dãy bậc thang",
        "filename": "TONGDAYBACTHANG.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên lối đi ven sông Hàn gần cầu Sông Hàn, một trò chơi nhảy ô số "
            "cho thiếu nhi được vẽ thành dãy vô hạn nối tiếp từng bậc tăng dần: "
            "bậc một ghi số 1, bậc hai ghi 1 rồi 2, bậc ba ghi 1, 2, 3, và cứ thế "
            "nối liền thành dãy 1, 1, 2, 1, 2, 3, 1, 2, 3, 4. Bạn Quang Vinh lớp "
            "5C Trường Tiểu học Huỳnh Ngọc Huệ tưởng tượng một chú robot bước qua "
            "đúng N ô đầu tiên và cộng tất cả các số ghi trên ô lại, rồi lấy dư "
            "cho 1000000007."
        ),
        "requirement": (
            "Xét dãy số tạo bằng cách nối liên tiếp các nhóm bậc thang (1), "
            "(1, 2), (1, 2, 3), ..., (1, 2, ..., k), ... Cho số nguyên dương N, "
            "hãy tính tổng của N phần tử đầu tiên trong dãy chia lấy dư cho 1000000007."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra phần dư khi chia tổng N phần tử đầu tiên của dãy cho 1000000007.",
        "constraints": "1 <= N <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Năm phần tử đầu tiên của dãy bậc thang lần lượt là 1, 1, 2, 1 và 2. "
                    "Cộng năm số này lại ta thu được 1 + 1 + 2 + 1 + 2 = 7. "
                    "Phần dư khi chia 7 cho 1000000007 là 7."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Mười phần tử đầu tiên ghép trọn bốn nhóm đầu gồm (1), (1, 2), (1, 2, 3) và (1, 2, 3, 4). "
                    "Tổng của từng nhóm lần lượt là 1, 3, 6 và 10. "
                    "Cộng bốn tổng nhóm lại cho kết quả bằng 1 + 3 + 6 + 10 = 20."
                ),
            },
        ],
        "solution": (
            "# Tìm kiếm nhị phân số nhóm đầy đủ k rồi dùng công thức tổng tứ diện cộng phần dư\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "lo = 0\n"
            "hi = 20000000\n"
            "while lo < hi:\n"
            "    mid = (lo + hi + 1) // 2\n"
            "    if mid * (mid + 1) // 2 <= n:\n"
            "        lo = mid\n"
            "    else:\n"
            "        hi = mid - 1\n"
            "k = lo\n"
            "du = n - k * (k + 1) // 2\n"
            "tong_day = k * (k + 1) * (k + 2) // 6\n"
            "tong_du = du * (du + 1) // 2\n"
            "print((tong_day + tong_du) % mod)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("5", 1),
            ("10", 1),
            ("100", 1),
            ("1000000", 2),
            ("1000000000", 2),
            ("50000005000000", 2),
            ("50000005000001", 2),
            ("99999999999999", 2),
            ("100000000000000", 2),
        ],
    },

    # 20. CK038
    {
        "id": "CK038",
        "title": "Nốt nhạc ở nhịp thứ N",
        "filename": "NOTNHACNHIPN.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong phòng âm nhạc Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, cô "
            "giáo hướng dẫn các em lớp 4B luyện cảm âm trên vòng tròn bảy nốt "
            "nhạc quen thuộc xếp theo thứ tự từ 1 đến 7 là DO, RE, MI, FA, SOL, "
            "LA và SI. Ở nhịp đầu tiên, tiếng đàn vang lên nốt mang số thứ tự S; "
            "mỗi nhịp tiếp theo giai điệu nhảy tiến thêm đúng K nốt và quay vòng "
            "lại từ DO sau khi qua SI. Bạn Hà Vy muốn biết ở nhịp thứ N tiếng "
            "đàn sẽ vang lên nốt nhạc nào."
        ),
        "requirement": (
            "Bảy nốt nhạc xếp vòng tròn theo thứ tự 1: DO, 2: RE, 3: MI, 4: FA, "
            "5: SOL, 6: LA, 7: SI. Nhịp thứ 1 vang lên nốt thứ S; mỗi nhịp tiếp "
            "theo tiến đúng K nốt theo vòng tròn. Cho S, K, N, hãy in tên nốt "
            "nhạc vang lên ở nhịp thứ N."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương S, K, N cách nhau bởi dấu cách.",
        "outputDesc": "In ra tên nốt nhạc in hoa tương ứng ở nhịp thứ N (một trong các xâu DO, RE, MI, FA, SOL, LA, SI).",
        "constraints": "1 <= S <= 7; 1 <= K <= 100; 1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 7; 1 <= K <= 10; 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= S <= 7; 1 <= K <= 100; 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "1 2 4",
                "explanation": (
                    "Nhịp 1 bắt đầu tại nốt số 1 là DO, sau đó mỗi nhịp nhảy tiến 2 nốt. "
                    "Các nhịp tiếp theo lần lượt vang lên MI ở nhịp 2, SOL ở nhịp 3 và SI ở nhịp 4. "
                    "Vậy nốt nhạc ở nhịp thứ 4 là SI."
                ),
            },
            {
                "input": "5 3 6",
                "explanation": (
                    "Nhịp 1 vang lên nốt số 5 là SOL rồi nhảy tiến 3 nốt sau mỗi nhịp. "
                    "Lần lượt qua 5 bước nhảy vòng tròn bảy nốt ta đi qua DO, FA, SI, MI và dừng tại nốt số 6. "
                    "Nốt nhạc số 6 tương ứng là LA."
                ),
            },
        ],
        "solution": (
            "# Đổi sang chỉ số 0..6, tiến (N - 1) * K bước theo modulo 7 rồi tra danh sách nốt\n"
            "s, k, n = map(int, input().split())\n"
            "ds_not = (\"DO\", \"RE\", \"MI\", \"FA\", \"SOL\", \"LA\", \"SI\")\n"
            "buoc = (n - 1) * k\n"
            "chi_so = (s - 1 + buoc) % 7\n"
            "print(ds_not[chi_so])"
        ),
        "starterCode": (
            "s, k, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1 1", 1),
            ("1 2 4", 1),
            ("5 3 6", 1),
            ("7 7 100", 1),
            ("3 5 1000", 2),
            ("2 19 12345", 2),
            ("6 42 100000", 2),
            ("4 99 500000", 2),
            ("7 100 999999", 2),
            ("1 97 1000000", 2),
        ],
    },

    # 21. CK039
    {
        "id": "CK039",
        "title": "Đếm phút có xe buýt xuất bến",
        "filename": "PHUTXEBUYT.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Mỗi sáng cuối tuần, bạn Tuấn Kiệt Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Thanh Khê ngồi quan sát bảng điện tử tại trạm trung chuyển xe buýt "
            "trung tâm thành phố Đà Nẵng. Tính từ thời điểm 0 phút, tuyến xe "
            "buýt số một đều đặn xuất bến sau mỗi P phút, còn tuyến xe buýt số "
            "hai đều đặn xuất bến sau mỗi Q phút. Em hãy giúp Tuấn Kiệt đếm xem "
            "trong T phút đầu tiên kể từ phút 1 đến phút T có bao nhiêu phút mà "
            "có ít nhất một trong hai tuyến xe xuất bến."
        ),
        "requirement": (
            "Tuyến xe A xuất bến vào các phút chia hết cho P (P, 2P, 3P, ...) và "
            "tuyến xe B xuất bến vào các phút chia hết cho Q (Q, 2Q, 3Q, ...). "
            "Cho ba số nguyên dương P, Q, T, hãy đếm xem trong các phút từ 1 đến "
            "T có bao nhiêu phút có ít nhất một tuyến xe xuất bến."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương P, Q, T cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số phút thỏa mãn trong đoạn từ 1 đến T.",
        "constraints": "1 <= P, Q <= 10^4; 1 <= T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P, Q <= 100; 1 <= T <= 1 000.",
            "Subtest 2 (60%): 1 <= P, Q <= 10^4; 1 <= T <= 10^6.",
        ],
        "examples": [
            {
                "input": "3 4 12",
                "explanation": (
                    "Trong 12 phút đầu, tuyến A xuất bến vào các phút 3, 6, 9, 12 gồm 4 phút, còn tuyến B xuất bến vào các phút 4, 8, 12 gồm 3 phút. "
                    "Phút thứ 12 bị đếm ở cả hai tuyến nên chỉ tính một lần. "
                    "Vậy tổng số phút có ít nhất một xe xuất bến là 4 + 3 - 1 = 6."
                ),
            },
            {
                "input": "4 6 20",
                "explanation": (
                    "Từ phút 1 đến phút 20, tuyến A có 5 lượt xuất bến (4, 8, 12, 16, 20) và tuyến B có 3 lượt (6, 12, 18). "
                    "Hai tuyến chỉ trùng nhau đúng một lần tại phút 12. "
                    "Áp dụng nguyên lý bù trừ ta thu được 5 + 3 - 1 = 7 phút."
                ),
            },
        ],
        "solution": (
            "# Đếm bội của P cộng bội của Q trừ bội của BCNN(P, Q) trong đoạn 1..T\n"
            "p, q, t = map(int, input().split())\n"
            "a = p\n"
            "b = q\n"
            "while b != 0:\n"
            "    a, b = b, a % b\n"
            "bcnn = (p // a) * q\n"
            "dem_a = t // p\n"
            "dem_b = t // q\n"
            "dem_chung = t // bcnn\n"
            "print(dem_a + dem_b - dem_chung)"
        ),
        "starterCode": (
            "p, q, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1 1", 1),
            ("3 4 12", 1),
            ("4 6 20", 1),
            ("5 7 1000", 1),
            ("12 18 10000", 2),
            ("100 100 50000", 2),
            ("97 101 250000", 2),
            ("9973 9967 100000", 2),
            ("500 750 999999", 2),
            ("9999 10000 1000000", 2),
        ],
    },

    # 22. CK040
    {
        "id": "CK040",
        "title": "Mã khóa ba bánh xoay",
        "filename": "MAKHOABABANH.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiếc tủ đồ dùng của lớp 5A Trường Tiểu học Huỳnh Ngọc Huệ, phường Liên "
            "Chiểu dùng ổ khóa số gồm ba bánh xe xoay tròn, mỗi bánh ghi các chữ "
            "số từ 0 đến 9. Hiện tại ổ khóa đang hiện bộ ba chữ số a, b, c. "
            "Mỗi lần xoay một bước, bánh thứ nhất tăng 1 nấc, bánh thứ hai tăng "
            "2 nấc và bánh thứ ba tăng 3 nấc rồi quay vòng lại 0 khi vượt quá 9. "
            "Bạn Bảo Lâm muốn biết sau K bước xoay ba chữ số trên ổ khóa là gì "
            "cùng tổng của chúng."
        ),
        "requirement": (
            "Cho ba chữ số ban đầu a, b, c (0 <= a, b, c <= 9) và số nguyên dương "
            "K. Sau mỗi bước xoay, bánh 1 tăng 1, bánh 2 tăng 2 và bánh 3 tăng 3 "
            "theo chu kỳ 10 (từ 0 đến 9). Hãy in ra ba chữ số hiển thị sau đúng "
            "K bước xoay và tổng của ba chữ số đó."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên a, b, c, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra bốn số nguyên trên một dòng, cách nhau bởi dấu cách: ba chữ số mới theo thứ tự và tổng của ba chữ số đó.",
        "constraints": "0 <= a, b, c <= 9; 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 0 <= a, b, c <= 9; 1 <= K <= 100.",
            "Subtest 2 (60%): 0 <= a, b, c <= 9; 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "1 2 3 4",
                "explanation": (
                    "Sau 4 bước xoay, bánh một tăng 4 thành 5, bánh hai tăng 8 từ 2 vòng về 0 và bánh ba tăng 12 từ 3 thành 5. "
                    "Bộ ba chữ số mới hiển thị trên ổ khóa là 5, 0 và 5. "
                    "Tổng của ba chữ số đó bằng 5 + 0 + 5 = 10, nên in ra 5 0 5 10."
                ),
            },
            {
                "input": "7 8 9 5",
                "explanation": (
                    "Sau 5 bước, các bánh lần lượt tăng thêm 5, 10 và 15 nấc theo vòng tròn 10 chữ số. "
                    "Bánh một hiện (7 + 5) mod 10 = 2, bánh hai hiện (8 + 10) mod 10 = 8 và bánh ba hiện (9 + 15) mod 10 = 4. "
                    "Tổng ba chữ số bằng 2 + 8 + 4 = 14, cho dãy kết quả 2 8 4 14."
                ),
            },
        ],
        "solution": (
            "# Tính trực tiếp vị trí từng bánh xe sau K bước bằng phép chia lấy dư cho 10\n"
            "a, b, c, k = map(int, input().split())\n"
            "banh1 = (a + k) % 10\n"
            "banh2 = (b + 2 * k) % 10\n"
            "banh3 = (c + 3 * k) % 10\n"
            "tong = banh1 + banh2 + banh3\n"
            "print(banh1, banh2, banh3, tong)"
        ),
        "starterCode": (
            "a, b, c, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0 0 0 1", 1),
            ("1 2 3 4", 1),
            ("7 8 9 5", 1),
            ("9 9 9 10", 1),
            ("4 5 6 1000", 2),
            ("0 1 2 12345", 2),
            ("8 3 7 99999", 2),
            ("5 5 5 500003", 2),
            ("9 8 7 999999", 2),
            ("3 6 9 1000000", 2),
        ],
    },

    # 23. CK041
    {
        "id": "CK041",
        "title": "Tổng N chữ số tận cùng nhân lặp",
        "filename": "TONGCHUSONHANLAP.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên bàn học câu lạc bộ STEM Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Thanh Khê, một màn hình LED một chữ số tạo ra chuỗi ánh sáng theo quy "
            "luật rất riêng. Ban đầu màn hình hiện chữ số d từ 1 đến 9; ở mỗi "
            "nhịp tiếp theo, bộ xử lý nhân chữ số đang hiện với hệ số k rồi chỉ "
            "hiển thị chữ số hàng đơn vị của tích thu được. Bạn Gia Phúc muốn "
            "tính tổng của N chữ số đầu tiên xuất hiện trên màn hình LED đó."
        ),
        "requirement": (
            "Cho chữ số khởi đầu d (1 <= d <= 9), hệ số nhân k (1 <= k <= 9) và "
            "số nguyên dương N. Dãy gồm N chữ số có phần tử đầu là d, mỗi phần "
            "tử sau bằng (phần tử liền trước * k) mod 10. Tính tổng N chữ số này."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương d, k, N cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng của N chữ số đầu tiên trong dãy.",
        "constraints": "1 <= d <= 9; 1 <= k <= 9; 1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= d, k <= 9; 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= d, k <= 9; 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "3 2 6",
                "explanation": (
                    "Bắt đầu từ 3 và liên tục nhân 2 lấy chữ số cuối, sáu số hạng đầu của dãy là 3, 6, 2, 4, 8 và 6. "
                    "Cộng cả sáu chữ số này lại ta được 3 + 6 + 2 + 4 + 8 + 6 = 29. "
                    "Vì thế kết quả cần in bằng 29."
                ),
            },
            {
                "input": "7 3 5",
                "explanation": (
                    "Khởi đầu bằng 7 và mỗi bước nhân 3 lấy hàng đơn vị cho năm chữ số đầu tiên là 7, 1, 3, 9 và 7. "
                    "Tổng của năm chữ số đó bằng 7 + 1 + 3 + 9 + 7 = 27. "
                    "Do đó chương trình in ra 27."
                ),
            },
        ],
        "solution": (
            "# Dò phần mở đầu và chu kỳ lặp trên tập 0..9 rồi tính tổng trực tiếp trong O(1)\n"
            "d, k, n = map(int, input().split())\n"
            "vi_tri = {}\n"
            "ds = []\n"
            "hien = d\n"
            "while hien not in vi_tri:\n"
            "    vi_tri[hien] = len(ds)\n"
            "    ds.append(hien)\n"
            "    hien = (hien * k) % 10\n"
            "if n <= len(ds):\n"
            "    print(sum(ds[:n]))\n"
            "else:\n"
            "    bat_dau = vi_tri[hien]\n"
            "    doan_dau = ds[:bat_dau]\n"
            "    vong = ds[bat_dau:]\n"
            "    con_lai = n - bat_dau\n"
            "    so_vong = con_lai // len(vong)\n"
            "    du = con_lai % len(vong)\n"
            "    tong = sum(doan_dau) + so_vong * sum(vong) + sum(vong[:du])\n"
            "    print(tong)"
        ),
        "starterCode": (
            "d, k, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2 1", 1),
            ("5 2 100", 1),
            ("3 2 6", 1),
            ("7 3 5", 1),
            ("9 1 10000", 2),
            ("2 5 50000", 2),
            ("4 7 123456", 2),
            ("8 9 500000", 2),
            ("7 7 999999", 2),
            ("9 9 1000000", 2),
        ],
    },

    # 24. CK042
    {
        "id": "CK042",
        "title": "Đếm bit một trong đoạn tín hiệu tuần hoàn",
        "filename": "DEMBITTUANHOAN.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại trạm khí tượng hải văn ven biển Nguyễn Tất Thành ở Đà Nẵng, "
            "một thiết bị phát tín hiệu thử nghiệm gửi đi liên tục chuỗi nhị phân "
            "bằng cách lặp đi lặp lại vô hạn lần một đoạn mẫu S gồm các ký tự 0 "
            "và 1. Mọi vị trí tín hiệu được đánh số từ 1 trở đi theo thứ tự phát "
            "sóng. Bạn Minh Khôi Trường Tiểu học Huỳnh Ngọc Huệ muốn đếm chính "
            "xác có bao nhiêu bit 1 nằm từ vị trí L đến vị trí R trên luồng tín "
            "hiệu kéo dài rất xa này."
        ),
        "requirement": (
            "Một luồng tín hiệu vô hạn được tạo bằng cách lặp vô hạn lần xâu nhị "
            "phân S độ dài M (đánh số vị trí từ 1). Cho xâu S và hai số nguyên "
            "dương L, R (L <= R), hãy đếm số lượng ký tự '1' từ vị trí L đến "
            "vị trí R."
        ),
        "inputDesc": (
            "Gồm hai dòng: dòng 1 ghi xâu nhị phân S chỉ gồm ký tự '0' và '1'; "
            "dòng 2 ghi hai số nguyên dương L và R cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số lượng ký tự '1' trong đoạn vị trí từ L đến R.",
        "constraints": "1 <= len(S) <= 1 000; 1 <= L <= R <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= len(S) <= 50; 1 <= L <= R <= 10^5.",
            "Subtest 2 (60%): 1 <= len(S) <= 1 000; 1 <= L <= R <= 10^14.",
        ],
        "examples": [
            {
                "input": "10110\n2 9",
                "explanation": (
                    "Lặp xâu mẫu 10110 hai lần tạo ra mười vị trí đầu là 1011010110. "
                    "Đoạn từ vị trí thứ 2 đến vị trí thứ 9 là 01101011. "
                    "Đếm trong đoạn này thấy có đúng 5 ký tự 1."
                ),
            },
            {
                "input": "110\n4 11",
                "explanation": (
                    "Lặp xâu 110 nhiều lần cho mười một ký tự đầu là 11011011011. "
                    "Từ vị trí 4 đến vị trí 11 ta có đoạn tín hiệu 11011011. "
                    "Trong tám vị trí này xuất hiện tổng cộng 6 ký tự 1."
                ),
            },
        ],
        "solution": (
            "# Lập mảng tổng tiền tố số bit 1 trên một chu kỳ rồi tính đếm(1..R) trừ đếm(1..L-1)\n"
            "s = input().strip()\n"
            "l, r = map(int, input().split())\n"
            "m = len(s)\n"
            "pref = [0] * (m + 1)\n"
            "for i in range(m):\n"
            "    pref[i + 1] = pref[i] + (1 if s[i] == \"1\" else 0)\n"
            "tong_chu_ky = pref[m]\n"
            "dem_r = (r // m) * tong_chu_ky + pref[r % m]\n"
            "l_tru = l - 1\n"
            "dem_l = (l_tru // m) * tong_chu_ky + pref[l_tru % m]\n"
            "print(dem_r - dem_l)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10110\n2 9", 1),
            ("110\n4 11", 1),
            ("0000\n1 100", 1),
            ("1\n1 1", 1),
            ("1010101\n100 100000", 2),
            ("1100101110" * 10 + "\n1 1000000000", 2),
            ("01011001" * 50 + "\n123456789 987654321012", 2),
            ("1" * 1000 + "\n50000000000000 100000000000000", 2),
            ("0" * 999 + "1" + "\n1 100000000000000", 2),
            ("1011001010" * 100 + "\n7 99999999999999", 2),
        ],
    },

    # 25. CK043
    {
        "id": "CK043",
        "title": "Điểm thưởng robot trên vòng tròn trạm",
        "filename": "ROBOTVONGTRAM.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trong ngày hội Robocon thiếu nhi phường Cẩm Lệ, ban tổ chức lắp đặt "
            "một đường ray tròn gồm M trạm đánh số từ 0 đến M - 1, mỗi trạm gắn "
            "thẻ điểm thưởng không âm. Chú robot của đội Trường Tiểu học Huỳnh Ngọc Huệ "
            "Đại Nghĩa bắt đầu tại trạm 0 và lập tức nhận điểm của trạm này. "
            "Tiếp theo robot thực hiện đúng N bước nhảy theo chiều kim đồng hồ, "
            "mỗi bước tiến thêm K trạm và cộng điểm trạm vừa đến. Hãy tính tổng "
            "điểm thưởng robot thu được cùng số hiệu trạm dừng cuối cùng."
        ),
        "requirement": (
            "Trên vòng tròn có M trạm 0, 1, ..., M - 1 với điểm thưởng tương ứng "
            "a_0, a_1, ..., a_{M-1}. Robot xuất phát tại trạm 0 (nhận a_0), sau "
            "đó thực hiện N bước nhảy, mỗi bước chuyển từ trạm x sang trạm "
            "(x + K) % M và cộng điểm thưởng tại trạm đó. Hãy tìm tổng điểm "
            "thưởng thu được và số hiệu trạm dừng sau bước thứ N."
        ),
        "inputDesc": (
            "Gồm hai dòng: dòng 1 ghi ba số nguyên dương M, K, N; dòng 2 ghi M "
            "số nguyên không âm a_0, a_1, ..., a_{M-1} cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Gồm hai dòng: dòng 1 ghi tổng điểm thưởng robot thu được; "
            "dòng 2 ghi số hiệu trạm dừng cuối cùng."
        ),
        "constraints": "2 <= M <= 10^5; 1 <= K <= 10^9; 1 <= N <= 10^12; 0 <= a_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M <= 1 000; 1 <= K <= 1 000; 1 <= N <= 10^5.",
            "Subtest 2 (60%): 2 <= M <= 10^5; 1 <= K <= 10^9; 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "6 2 4\n5 1 3 2 4 6",
                "explanation": (
                    "Xuất phát tại trạm 0 nhận 5 điểm, qua 4 bước nhảy mỗi bước tiến 2 trạm robot lần lượt ghé trạm 2, 4, 0 rồi dừng ở trạm 2. "
                    "Điểm nhận được tại năm lượt đứng là 5 + 3 + 4 + 5 + 3 = 20. "
                    "Vậy dòng đầu in tổng điểm 20 và dòng thứ hai in trạm dừng 2."
                ),
            },
            {
                "input": "5 3 3\n2 4 6 8 10",
                "explanation": (
                    "Robot đứng ở trạm 0 nhận 2 điểm rồi thực hiện 3 bước nhảy tiến 3 trạm theo vòng tròn 5 trạm. "
                    "Các trạm tiếp theo là trạm 3 (8 điểm), trạm 1 (4 điểm) và dừng cuối cùng ở trạm 4 (10 điểm). "
                    "Tổng điểm thưởng bằng 2 + 8 + 4 + 10 = 24 và trạm dừng là 4."
                ),
            },
        ],
        "solution": (
            "# Độ dài chu kỳ các trạm đi qua là M // UCLN(M, K); tính tổng một chu kỳ và phần dư cho N + 1 lượt\n"
            "m, k, n = map(int, input().split())\n"
            "diem = list(map(int, input().split()))\n"
            "u = m\n"
            "v = k % m\n"
            "while v != 0:\n"
            "    u, v = v, u % v\n"
            "chu_ky = m // u\n"
            "so_luot = n + 1\n"
            "so_vong = so_luot // chu_ky\n"
            "du = so_luot % chu_ky\n"
            "tong_vong = 0\n"
            "tong_du = 0\n"
            "tram = 0\n"
            "buoc = k % m\n"
            "for i in range(chu_ky):\n"
            "    gt = diem[tram]\n"
            "    tong_vong += gt\n"
            "    if i < du:\n"
            "        tong_du += gt\n"
            "    tram = (tram + buoc) % m\n"
            "tong_diem = so_vong * tong_vong + tong_du\n"
            "tram_cuoi = (n * buoc) % m\n"
            "print(tong_diem)\n"
            "print(tram_cuoi)"
        ),
        "starterCode": (
            "m, k, n = map(int, input().split())\n"
            "diem = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 1 1\n10 20", 1),
            ("6 2 4\n5 1 3 2 4 6", 1),
            ("5 3 3\n2 4 6 8 10", 1),
            ("10 4 1000\n3 7 2 9 5 1 8 4 6 10", 1),
            ("100 35 1000000\n" + " ".join(str((i * 13 + 7) % 100) for i in range(100)), 2),
            ("1000 1000 500000000\n" + " ".join(str((i * 17 + 5) % 500) for i in range(1000)), 2),
            ("10000 999999937 10000000000\n" + " ".join(str((i * 29 + 11) % 1000) for i in range(10000)), 2),
            ("20000 123456 98765432101\n" + " ".join(str((i * 31 + 19) % 1000) for i in range(20000)), 2),
            ("50000 1000000000 500000000000\n" + " ".join(str((i * 37 + 3) % 997) for i in range(50000)), 2),
            ("50000 999999997 1000000000000\n" + " ".join(str((i * 41 + 1) % 999) for i in range(50000)), 2),
        ],
    },
]
