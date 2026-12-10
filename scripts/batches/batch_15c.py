# -*- coding: utf-8 -*-
"""
Đợt 15c: 32 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: mo-phong (MP088–MP095), luoi-hinh (LH088–LH095),
toi-uu (TU088–TU095), thuc-te (TT088–TT095).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM MO-PHONG (8 bài: MP088 - MP095)
    # ------------------------------------------------------------------

    # 1. MP088
    {
        "id": "MP088",
        "title": "Xếp tháp bi tam giác đủ tầng và số bi dư",
        "filename": "XEPTHAPBI.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Giờ sinh hoạt ngoại khóa tại Trường Tiểu học Huỳnh Ngọc Huệ, Khánh An mang theo N "
            "viên bi màu để xếp mô hình tháp tam giác trên khay gỗ. Tầng đỉnh trên cùng dùng đúng "
            "1 viên bi, tầng thứ hai dùng 2 viên, tầng thứ ba dùng 3 viên và cứ mỗi tầng bên dưới "
            "lại nhiều hơn tầng ngay trên nó 1 viên bi. Khánh An xếp đến khi không đủ bi cho tầng "
            "tiếp theo nữa. Hỏi bạn xếp được nhiều nhất bao nhiêu tầng trọn vẹn và còn dư mấy viên bi?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Tìm số tầng nguyên dương lớn nhất h sao cho 1 + 2 + ... + h <= N "
            "và số viên bi dư ra N - h * (h + 1) // 2."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số tầng trọn vẹn tối đa và số bi còn dư.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Bốn tầng đầu cần 1 + 2 + 3 + 4 = 10 viên bi, còn tầng thứ 5 cần thêm 5 viên nhưng chỉ còn 2 viên. "
                    "Do đó xếp được tối đa 4 tầng và dư 2 viên bi, kết quả là 4 2."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Tổng 1 + 2 + 3 + 4 + 5 đúng bằng 15 nên xếp vừa khít 5 tầng và không thừa viên bi nào. "
                    "Chương trình in ra 5 0."
                ),
            },
        ],
        "steps": [
            "Đọc N, khởi tạo số tầng h = 0 và số bi còn lại con = N.",
            "Lặp tăng từng tầng: chừng nào con >= h + 1 thì tăng h lên 1 và trừ h khỏi con.",
            "Khi không đủ bi cho tầng tiếp theo, in h và số bi dư con.",
        ],
        "solution": (
            "# Mô phỏng xếp lần lượt từng tầng 1, 2, 3... cho đến khi không đủ bi\n"
            "n = int(input())\n"
            "h = 0\n"
            "con = n\n"
            "while con >= h + 1:\n"
            "    h += 1\n"
            "    con -= h\n"
            "print(h, con)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12", 1),
            ("15", 1),
            ("1", 1),
            ("2", 1),
            ("100", 2),
            ("5050", 2),
            ("5051", 2),
            ("500000", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 2. MP089
    {
        "id": "MP089",
        "title": "Hai bạn tưới hàng chậu hoa từ hai đầu vào giữa",
        "filename": "TUOICAYBINHNUOC.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Dọc hành lang lớp học phường Hải Châu đặt thẳng hàng N chậu hoa; chậu thứ i cần a_i "
            "ca nước. Minh Quân cầm bình C1 ca tưới từ đầu hàng vào giữa, còn Thảo Vy cầm bình C2 "
            "ca tưới từ cuối hàng vào giữa (ban đầu cả hai bình đều đầy). Thiếu nước cho chậu kế "
            "tiếp thì bạn đó đổ đầy lại bình. Khi N lẻ, bạn đang còn nhiều nước hơn (bằng nhau thì "
            "Minh Quân) tưới chậu chính giữa. Hỏi cả hai phải đổ thêm nước tất cả bao nhiêu lần và "
            "tổng lượng nước dư cuối cùng là bao nhiêu?"
        ),
        "requirement": (
            "Cho N chậu hoa a_1..a_N và hai dung tích bình C1, C2 (a_i <= min(C1, C2)). Hai bạn tưới "
            "đồng thời từ hai đầu (l tăng dần, r giảm dần); khi l == r, bạn còn nhiều nước hơn (hòa "
            "chọn bạn 1) tưới chậu giữa. Tính tổng số lần đổ thêm nước và tổng nước còn dư ở hai bình."
        ),
        "inputDesc": "Dòng đầu chứa ba số nguyên dương N, C1, C2. Dòng thứ hai chứa N số nguyên dương a_1, ..., a_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng số lần đổ thêm nước và tổng lượng nước dư ở hai bình.",
        "constraints": "2 <= N <= 10^4; 1 <= a_i <= min(C1, C2) <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= C1, C2 <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^4; 1 <= C1, C2 <= 10^4.",
        ],
        "examples": [
            {
                "input": "5 6 5\n2 3 4 2 3",
                "explanation": (
                    "Bước 1: Quân tưới chậu 1 (còn 4), Vy tưới chậu 5 (còn 2). Bước 2: Quân tưới chậu 2 (còn 1), Vy tưới chậu 4 (còn 0). "
                    "Chậu giữa 3 cần 4 ca: Quân còn nhiều nước hơn (1 > 0) nên Quân đổ đầy bình lần 1 (6 ca) rồi tưới chậu 3 còn 2 ca; tổng đổ 1 lần và dư 2 + 0 = 2 ca, in 1 2."
                ),
            },
            {
                "input": "4 5 5\n2 4 3 3",
                "explanation": (
                    "Quân tưới chậu 1 (còn 3) rồi phải đổ đầy lần 1 để tưới chậu 2 (còn 1). "
                    "Vy tưới chậu 4 (còn 2) rồi đổ đầy lần 2 để tưới chậu 3 (còn 2); tổng đổ 2 lần và còn dư 1 + 2 = 3 ca, in 2 3."
                ),
            },
        ],
        "steps": [
            "Đọc N, C1, C2 và mảng A; đặt hai con trỏ l = 0, r = N - 1, lượng nước w1 = C1, w2 = C2 và biến đếm lan = 0.",
            "Trong khi l < r: bạn 1 tưới A[l] (nạp đầy C1 nếu w1 < A[l]), bạn 2 tưới A[r] (nạp đầy C2 nếu w2 < A[r]), rồi tăng l và giảm r.",
            "Nếu sau vòng lặp còn chậu giữa l == r: chọn bạn còn nhiều nước hơn (w1 >= w2 chọn bạn 1, ngược lại chọn bạn 2) để tưới A[l] (nạp đầy bình nếu thiếu), cuối cùng in lan và w1 + w2.",
        ],
        "solution": (
            "# Mô phỏng hai con trỏ l, r tưới đồng thời từ hai đầu hàng chậu hoa vào giữa\n"
            "n, c1, c2 = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "w1 = c1\n"
            "w2 = c2\n"
            "lan = 0\n"
            "l = 0\n"
            "r = n - 1\n"
            "while l < r:\n"
            "    if w1 < a[l]:\n"
            "        lan += 1\n"
            "        w1 = c1\n"
            "    w1 -= a[l]\n"
            "    if w2 < a[r]:\n"
            "        lan += 1\n"
            "        w2 = c2\n"
            "    w2 -= a[r]\n"
            "    l += 1\n"
            "    r -= 1\n"
            "if l == r:\n"
            "    if w1 >= w2:\n"
            "        if w1 < a[l]:\n"
            "            lan += 1\n"
            "            w1 = c1\n"
            "        w1 -= a[l]\n"
            "    else:\n"
            "        if w2 < a[l]:\n"
            "            lan += 1\n"
            "            w2 = c2\n"
            "        w2 -= a[l]\n"
            "print(lan, w1 + w2)"
        ),
        "starterCode": (
            "n, c1, c2 = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 6 5\n2 3 4 2 3", 1),
            ("4 5 5\n2 4 3 3", 1),
            ("3 5 5\n5 5 5", 1),
            ("2 8 6\n3 4", 1),
            ("201 100 120\n" + " ".join(str((i * 17) % 80 + 10) for i in range(201)), 2),
            ("1000 500 500\n" + " ".join(["500"] * 1000), 2),
            ("5001 1000 800\n" + " ".join(str((i % 250) + 1) for i in range(5001)), 2),
            ("10000 10000 10000\n" + " ".join(["1"] * 10000), 2),
            ("8001 300 350\n" + " ".join(str((i * 29) % 299 + 1) for i in range(8001)), 2),
            ("10000 5000 6000\n" + " ".join(["4999"] * 10000), 2),
        ],
    },

    # 3. MP090
    {
        "id": "MP090",
        "title": "Trò chơi rút bi tăng dần theo từng lượt",
        "filename": "TROCHOIRUTBI.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong giờ sinh hoạt ở phường An Hải, An và Bình chơi rút bi từ túi N viên. An đi lượt "
            "đầu, hai bạn luân phiên nhau: lượt 1 rút 1 viên, lượt 2 rút 2 viên, cứ thế lượt k rút "
            "đúng k viên bi. Đến lượt ai mà số bi còn lại nhỏ hơn yêu cầu của lượt đó thì người ấy "
            "thua và trò chơi dừng ngay (người vừa rút thành công ngay trước đó thắng). Hãy cho biết "
            "tên người thắng (AN hoặc BINH) cùng số bi còn dư trong túi."
        ),
        "requirement": (
            "Cho số nguyên dương N. An và Bình luân phiên rút 1, 2, 3, ... viên bi (An đi trước). "
            "Người không đủ bi để rút ở lượt mình sẽ thua; in tên người thắng (AN hoặc BINH) và số bi dư."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra 'AN X' hoặc 'BINH X', trong đó X là số viên bi còn dư trong túi khi trò chơi dừng.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "8",
                "explanation": (
                    "Lượt 1 An rút 1 (còn 7), lượt 2 Bình rút 2 (còn 5), lượt 3 An rút 3 (còn 2). "
                    "Đến lượt 4 Bình cần 4 viên nhưng chỉ còn 2 nên Bình thua, An thắng với 2 viên dư: AN 2."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Lượt 1 An rút 1 (còn 4), lượt 2 Bình rút 2 (còn 2). "
                    "Lượt 3 An cần 3 viên nhưng chỉ còn 2 nên Bình thắng và còn dư 2 viên: BINH 2."
                ),
            },
        ],
        "steps": [
            "Đọc N, khởi tạo số lượt thành công k = 0 và số bi còn lại con = N.",
            "Trong khi con >= k + 1, tăng k thêm 1 và trừ k khỏi con.",
            "Nếu tổng số lượt thành công k là số lẻ thì An là người vừa đi cuối nên thắng (in AN con), ngược lại Bình thắng (in BINH con).",
        ],
        "solution": (
            "# Đếm số lượt rút thành công k và kiểm tra tính chẵn lẻ của k để biết người thắng\n"
            "n = int(input())\n"
            "k = 0\n"
            "con = n\n"
            "while con >= k + 1:\n"
            "    k += 1\n"
            "    con -= k\n"
            "if k % 2 == 1:\n"
            "    print('AN', con)\n"
            "else:\n"
            "    print('BINH', con)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8", 1),
            ("5", 1),
            ("1", 1),
            ("3", 1),
            ("100", 2),
            ("1000", 2),
            ("5050", 2),
            ("500000", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 4. MP091
    {
        "id": "MP091",
        "title": "Xếp hàng lên xe đẩy theo thứ tự trên băng chuyền",
        "filename": "BANGCHUYENXE.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại kho bưu phẩm phường Liên Chiểu, N kiện hàng nối đuôi nhau đi ra theo thứ tự từ "
            "1 đến N trên băng chuyền, kiện thứ i nặng w_i kilôgam. Nhân viên bốc xếp dùng xe đẩy "
            "có tải trọng tối đa M kilôgam và phải bốc lần lượt đúng thứ tự kiện hàng: chừng nào "
            "tổng khối lượng trên xe hiện tại cộng kiện tiếp theo không vượt quá M thì xếp lên xe "
            "đó; nếu vượt quá M thì cho xe chạy đi và đưa một xe mới vào. Hỏi cần tất cả bao nhiêu "
            "chuyến xe và chuyến xe chở nặng nhất mang bao nhiêu kilôgam?"
        ),
        "requirement": (
            "Cho N, tải trọng M và dãy trọng lượng w_1, ..., w_N (w_i <= M). Gom liên tiếp theo "
            "đúng thứ tự sao cho mỗi chuyến có tổng <= M; tính tổng số chuyến và tổng khối lượng "
            "của chuyến nặng nhất."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và M. Dòng thứ hai chứa N số nguyên dương w_1, ..., w_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số chuyến xe và trọng lượng lớn nhất trong các chuyến.",
        "constraints": "1 <= N <= 10^5; 1 <= w_i <= M <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 1 <= M <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= M <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 10\n4 5 3 6 2 7",
                "explanation": (
                    "Chuyến 1 chở (4, 5) nặng 9 kg; chuyến 2 chở (3, 6) nặng 9 kg; chuyến 3 chở (2, 7) nặng 9 kg. "
                    "Cần tổng cộng 3 chuyến và chuyến nặng nhất đạt 9 kg nên in 3 9."
                ),
            },
            {
                "input": "5 8\n2 4 3 5 1",
                "explanation": (
                    "Chuyến 1 gom (2, 4) nặng 6 kg; chuyến 2 gom (3, 5) nặng 8 kg; chuyến 3 chở (1) nặng 1 kg. "
                    "Có 3 chuyến xe và chuyến nặng nhất là 8 kg, kết quả là 3 8."
                ),
            },
        ],
        "steps": [
            "Đọc N, M và mảng trọng lượng W; khởi tạo số chuyến so_chuyen = 1, trọng lượng xe hiện tại cur = 0 và max_xe = 0.",
            "Duyệt từng kiện w trong W: nếu cur + w <= M thì cộng w vào cur; ngược lại cập nhật max_xe = max(max_xe, cur), tăng so_chuyen lên 1 và đặt cur = w.",
            "Kết thúc vòng lặp, cập nhật max_xe thêm lần cuối với cur của chuyến cuối rồi in so_chuyen và max_xe.",
        ],
        "solution": (
            "# Mô phỏng gom hàng liên tiếp theo thứ tự băng chuyền và theo dõi chuyến nặng nhất\n"
            "n, m = map(int, input().split())\n"
            "w = list(map(int, input().split()))\n"
            "chuyen = 1\n"
            "cur = 0\n"
            "nang_nhat = 0\n"
            "for x in w:\n"
            "    if cur + x <= m:\n"
            "        cur += x\n"
            "    else:\n"
            "        if cur > nang_nhat:\n"
            "            nang_nhat = cur\n"
            "        chuyen += 1\n"
            "        cur = x\n"
            "if cur > nang_nhat:\n"
            "    nang_nhat = cur\n"
            "print(chuyen, nang_nhat)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "w = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 10\n4 5 3 6 2 7", 1),
            ("5 8\n2 4 3 5 1", 1),
            ("1 50\n30", 1),
            ("4 10\n10 10 10 10", 1),
            ("1000 500\n" + " ".join(str((i * 31) % 400 + 50) for i in range(1000)), 2),
            ("10000 1000\n" + " ".join(["501"] * 10000), 2),
            ("50000 100000\n" + " ".join(["2"] * 50000), 2),
            ("100000 10000\n" + " ".join(str((i % 1000) + 1) for i in range(100000)), 2),
            ("80000 50000\n" + " ".join(str((i * 19) % 49999 + 1) for i in range(80000)), 2),
            ("100000 100000\n" + " ".join(["99999"] * 100000), 2),
        ],
    },

    # 5. MP092
    {
        "id": "MP092",
        "title": "Mô phỏng chuyển bi giữa các chiếc cốc",
        "filename": "CHUYENBICOC.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trên bàn thực hành lớp 4A Trường Tiểu học Huỳnh Ngọc Huệ đặt N chiếc cốc đánh số từ "
            "1 đến N, ban đầu cốc thứ i có a_i viên bi. Cô giáo thực hiện lần lượt Q lệnh chuyển "
            "bi; mỗi lệnh gồm ba số u, v, k mang nghĩa: lấy tối đa k viên bi từ cốc u (nếu cốc u "
            "có ít hơn k viên thì lấy hết toàn bộ số bi hiện có ở cốc u) rồi bỏ sang cốc v. Sau "
            "đúng Q lệnh, hãy cho biết cốc nhiều bi nhất và cốc ít bi nhất (nếu có nhiều cốc bằng "
            "nhau thì chọn cốc mang số thứ tự nhỏ nhất)."
        ),
        "requirement": (
            "Cho N cốc bi ban đầu và Q thao tác (u, v, k) chuyển min(k, a[u]) viên từ cốc u sang "
            "cốc v. Dòng 1 in số hiệu cốc nhiều bi nhất và số bi của nó; dòng 2 in số hiệu cốc ít "
            "bi nhất và số bi của nó (hòa chọn chỉ số nhỏ nhất)."
        ),
        "inputDesc": "Dòng 1: N và Q. Dòng 2: N số a_1..a_N. Q dòng tiếp theo: mỗi dòng gồm ba số u, v, k (1 <= u, v <= N, u != v).",
        "outputDesc": "Dòng 1 in 'chi_so_max gia_tri_max'. Dòng 2 in 'chi_so_min gia_tri_min'.",
        "constraints": "2 <= N <= 1 000; 1 <= Q <= 2 000; 1 <= a_i, k <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50; 1 <= Q <= 100.",
            "Subtest 2 (60%): 2 <= N <= 1 000; 1 <= Q <= 2 000.",
        ],
        "examples": [
            {
                "input": "4 3\n5 8 3 6\n1 2 4\n3 4 10\n2 1 2",
                "explanation": (
                    "Lệnh 1 chuyển 4 bi từ cốc 1 sang 2 thành [1, 12, 3, 6]; lệnh 2 chuyển hết 3 bi từ cốc 3 sang 4 thành [1, 12, 0, 9]; "
                    "lệnh 3 chuyển 2 bi từ cốc 2 sang 1 thành [3, 10, 0, 9]. Cốc nhiều nhất là cốc 2 (10 bi) và ít nhất là cốc 3 (0 bi)."
                ),
            },
            {
                "input": "3 2\n10 10 10\n1 3 5\n2 3 5",
                "explanation": (
                    "Sau hai lệnh, cốc 1 và cốc 2 cùng còn 5 bi, còn cốc 3 có 20 bi. "
                    "Cốc nhiều nhất là cốc 3 (20 bi); cốc ít nhất ưu tiên chỉ số nhỏ hơn là cốc 1 (5 bi)."
                ),
            },
        ],
        "steps": [
            "Đọc N, Q và mảng số bi a[1..N] (thêm phần tử 0 ở đầu để dùng chỉ số 1-based).",
            "Với mỗi lệnh (u, v, k), tính lượng chuyển thuc = min(k, a[u]), giảm a[u] đi thuc và tăng a[v] thêm thuc.",
            "Duyệt chỉ số i từ 1 đến N tìm vị trí đầu tiên đạt giá trị lớn nhất và vị trí đầu tiên đạt giá trị nhỏ nhất rồi in ra 2 dòng.",
        ],
        "solution": (
            "# Mô phỏng trực tiếp Q lệnh chuyển bi và tìm cốc lớn nhất / nhỏ nhất sau cùng\n"
            "n, q = map(int, input().split())\n"
            "a = [0] + list(map(int, input().split()))\n"
            "for _ in range(q):\n"
            "    u, v, k = map(int, input().split())\n"
            "    chuyen = k if k < a[u] else a[u]\n"
            "    a[u] -= chuyen\n"
            "    a[v] += chuyen\n"
            "idx_max = 1\n"
            "idx_min = 1\n"
            "for i in range(2, n + 1):\n"
            "    if a[i] > a[idx_max]:\n"
            "        idx_max = i\n"
            "    if a[i] < a[idx_min]:\n"
            "        idx_min = i\n"
            "print(idx_max, a[idx_max])\n"
            "print(idx_min, a[idx_min])"
        ),
        "starterCode": (
            "n, q = map(int, input().split())\n"
            "a = [0] + list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 3\n5 8 3 6\n1 2 4\n3 4 10\n2 1 2", 1),
            ("3 2\n10 10 10\n1 3 5\n2 3 5", 1),
            ("2 1\n5 5\n1 2 100", 1),
            ("5 4\n2 4 6 8 10\n5 1 4\n4 2 2\n3 5 1\n1 3 3", 1),
            ("10 20\n" + " ".join(str((i + 1) * 10) for i in range(10)) + "\n" + "\n".join(f"{(i % 10) + 1} {((i + 3) % 10) + 1} {(i * 7) % 30 + 1}" for i in range(20)), 2),
            ("50 200\n" + " ".join(["100"] * 50) + "\n" + "\n".join(f"{(i % 50) + 1} {((i + 1) % 50) + 1} 25" for i in range(200)), 2),
            ("100 500\n" + " ".join(str(i + 1) for i in range(100)) + "\n" + "\n".join(f"{(i % 99) + 1} 100 50" for i in range(500)), 2),
            ("500 1000\n" + " ".join(["500"] * 500) + "\n" + "\n".join(f"{(i % 500) + 1} {((i + 7) % 500) + 1} 1000" for i in range(1000)), 2),
            ("1000 2000\n" + " ".join(str((i % 100) + 10) for i in range(1000)) + "\n" + "\n".join(f"{(i % 1000) + 1} {((i + 13) % 1000) + 1} 50" for i in range(2000)), 2),
            ("1000 1500\n" + " ".join(["10000"] * 1000) + "\n" + "\n".join(f"{(i % 999) + 2} 1 10000" for i in range(1500)), 2),
        ],
    },

    # 6. MP093
    {
        "id": "MP093",
        "title": "Robot leo tháp có đêm nghỉ sạc không trượt",
        "filename": "ROBOTLEOTHAP7.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Một chú robot kiểm tra cáp treo tại khu du lịch Bà Nà cần leo từ mặt đất lên đỉnh cột "
            "tháp cao H mét. Ban ngày robot leo lên được A mét; đến ban đêm khi tắt động cơ, robot "
            "bị trượt xuống B mét (B < A). Riêng vào ban đêm của những ngày chia hết cho 7 (ngày "
            "thứ 7, 14, 21 và các bội tiếp theo), trạm tự động bật khóa an toàn nên đêm đó robot "
            "không bị trượt chút nào. Hỏi "
            "vào ban ngày của ngày thứ mấy thì robot chạm hoặc vượt độ cao H lần đầu tiên?"
        ),
        "requirement": (
            "Cho H, A, B (1 <= B < A). Mỗi ngày robot tăng A mét; cuối ngày giảm B mét trừ các ngày "
            "chia hết cho 7 không bị giảm. Tìm số thứ tự ngày đầu tiên robot đạt độ cao >= H."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương H, A, B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số ngày cần thiết để robot chạm đỉnh H.",
        "constraints": "1 <= H <= 10^12; 1 <= B < A <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= H <= 10^5; 1 <= B < A <= 1 000.",
            "Subtest 2 (60%): 1 <= H <= 10^12; 1 <= B < A <= 10^9.",
        ],
        "examples": [
            {
                "input": "25 5 2",
                "explanation": (
                    "Sau 6 ngày đầu mỗi ngày tăng ròng 3 mét nên đầu ngày 7 ở mức 18 mét; ban ngày thứ 7 leo thêm 5 thành 23 mét và đêm ngày 7 không trượt. "
                    "Sang ngày thứ 8 leo thêm 5 đạt 28 >= 25 nên chạm đỉnh vào ngày thứ 8."
                ),
            },
            {
                "input": "10 4 3",
                "explanation": (
                    "Sau 6 ngày đầu robot tăng ròng 6 mét (đầu ngày 7 ở mức 6 mét). "
                    "Ban ngày thứ 7 leo thêm 4 đạt đúng 10 mét nên hoàn thành vào ngày thứ 7."
                ),
            },
        ],
        "steps": [
            "Nhận xét sau mỗi tuần trọn vẹn 7 ngày (6 đêm trượt B mét và 1 đêm thứ 7 không trượt), độ cao tăng thêm đúng tuan_tang = 7 * A - 6 * B.",
            "Nếu H <= A thì xong ngay ngày 1; ngược lại nhảy tắt số tuần trọn vẹn an toàn so_tuan = max(0, (H - A) // tuan_tang - 1) để chắc chắn chưa vượt đỉnh.",
            "Từ mốc độ cao cur = so_tuan * tuan_tang và ngay = so_tuan * 7, mô phỏng tối đa 14 ngày còn lại (nhớ đêm chia hết cho 7 không trượt) cho tới khi cur + A >= H.",
        ],
        "solution": (
            "# Nhảy tắt theo chu kỳ 7 ngày (tăng 7*A - 6*B) rồi mô phỏng nốt vài ngày cuối\n"
            "h, a, b = map(int, input().split())\n"
            "if h <= a:\n"
            "    print(1)\n"
            "else:\n"
            "    tuan_tang = 7 * a - 6 * b\n"
            "    so_tuan = (h - a) // tuan_tang - 1\n"
            "    if so_tuan < 0:\n"
            "        so_tuan = 0\n"
            "    ngay = so_tuan * 7\n"
            "    cao = so_tuan * tuan_tang\n"
            "    while True:\n"
            "        ngay += 1\n"
            "        cao += a\n"
            "        if cao >= h:\n"
            "            print(ngay)\n"
            "            break\n"
            "        if ngay % 7 != 0:\n"
            "            cao -= b"
        ),
        "starterCode": (
            "h, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("25 5 2", 1),
            ("10 4 3", 1),
            ("5 10 3", 1),
            ("50 7 6", 1),
            ("100000 15 14", 2),
            ("1000000000000 2 1", 2),
            ("1000000000000 1000000000 999999999", 2),
            ("999999999999 500 300", 2),
            ("700000000000 7 6", 2),
            ("123456789012 987654 987650", 2),
        ],
    },

    # 7. MP094
    {
        "id": "MP094",
        "title": "Phát K viên kẹo đi lại dọc hàng ngang",
        "filename": "PHATKEOQUALAI.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong buổi liên hoan lớp ở Trường Tiểu học Huỳnh Ngọc Huệ, có N học sinh ngồi thành "
            "hàng ngang đánh số từ 1 đến N. Cô giáo phát lần lượt K viên kẹo theo chiều đi qua đi "
            "lại như con thoi: bắt đầu từ bạn 1, 2, ..., đến bạn N, rồi quay ngược về bạn N - 1, "
            "..., 2, 1, rồi lại đi tiếp sang 2, ..., N, cứ thế cho đến khi phát hết K viên kẹo. "
            "Sau khi phát xong, bạn nhận được nhiều kẹo nhất có mấy viên và bạn nhận ít nhất có "
            "mấy viên?"
        ),
        "requirement": (
            "Cho N học sinh (N >= 2) và K viên kẹo phát lần lượt theo thứ tự 1, 2, ..., N, N-1, "
            "..., 2, 1, 2, ... Tìm số kẹo lớn nhất và nhỏ nhất trong N học sinh sau khi phát hết K viên."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số kẹo nhiều nhất và số kẹo ít nhất.",
        "constraints": "2 <= N <= 10^5; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= K <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "4 10",
                "explanation": (
                    "Thứ tự 10 viên kẹo phát ra là 1, 2, 3, 4, 3, 2, 1, 2, 3, 4. "
                    "Các bạn nhận lần lượt (2, 3, 3, 2) viên nên nhiều nhất là 3 và ít nhất là 2, in 3 2."
                ),
            },
            {
                "input": "3 5",
                "explanation": (
                    "Năm viên kẹo được phát cho các bạn 1, 2, 3, 2, 1 nên số kẹo lần lượt là (2, 2, 1). "
                    "Nhiều nhất là 2 viên và ít nhất là 1 viên, cho kết quả 2 1."
                ),
            },
        ],
        "steps": [
            "Nhận xét chu kỳ con thoi đầy đủ 1, 2, ..., N, N-1, ..., 2 có độ dài C = 2 * (N - 1): trong mỗi chu kỳ, hai bạn đầu cuối (1 và N) nhận đúng 1 viên, còn các bạn ở giữa (2..N-1) nhận đúng 2 viên.",
            "Đặt q = K // C và r = K % C; gán số kẹo cơ bản từ q chu kỳ trọn vẹn cho từng bạn trong mảng N phần tử.",
            "Mô phỏng nốt r viên kẹo dư (r < 2*N) vào mảng rồi lấy max và min của mảng trong O(N).",
        ],
        "solution": (
            "# Chia cho chu kỳ C = 2 * (N - 1) rồi mô phỏng tối đa C - 1 viên kẹo dư trong O(N)\n"
            "n, k = map(int, input().split())\n"
            "c = 2 * (n - 1)\n"
            "q = k // c\n"
            "r = k % c\n"
            "keo = [2 * q] * n\n"
            "keo[0] = q\n"
            "keo[n - 1] = q\n"
            "for step in range(r):\n"
            "    if step < n:\n"
            "        keo[step] += 1\n"
            "    else:\n"
            "        keo[2 * n - 2 - step] += 1\n"
            "print(max(keo), min(keo))"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 10", 1),
            ("3 5", 1),
            ("2 7", 1),
            ("5 3", 1),
            ("10 1000", 2),
            ("100 999999999", 2),
            ("2 1000000000000", 2),
            ("100000 1000000000000", 2),
            ("50000 987654321012", 2),
            ("99999 199996", 2),
        ],
    },

    # 8. MP095
    {
        "id": "MP095",
        "title": "Đếm số lượt trừ luân phiên trên máy đổi xu",
        "filename": "MAYDOIXUTRU.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong gian hàng toán học tự động ở phường Thanh Khê có một chiếc máy hiển thị hai "
            "khay xu chứa A đồng xu xanh và B đồng xu đỏ. Mỗi lần người chơi nhấn nút đỏ, máy tự "
            "động rút bớt ở khay nhiều xu hơn một lượng bằng đúng số xu của khay ít hơn. Máy chỉ "
            "dừng hoạt động khi số xu ở hai khay trở nên bằng nhau. Với A và B có thể lớn tới "
            "10^12, hỏi người chơi phải nhấn nút đúng bao nhiêu lần thì máy dừng?"
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B. Mỗi bước, nếu A > B thì gán A = A - B, nếu B > A thì "
            "gán B = B - A; dừng khi A == B. Đếm tổng số bước thực hiện."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số lượt nhấn nút cho đến khi hai khay bằng nhau.",
        "constraints": "1 <= A, B <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B <= 10^12.",
        ],
        "examples": [
            {
                "input": "10 4",
                "explanation": (
                    "Quá trình diễn ra: (10, 4) -> (6, 4) -> (2, 4) -> (2, 2) rồi dừng lại. "
                    "Tổng cộng mất đúng 3 lượt nhấn nút."
                ),
            },
            {
                "input": "7 3",
                "explanation": (
                    "Các trạng thái liên tiếp là (7, 3) -> (4, 3) -> (1, 3) -> (1, 2) -> (1, 1). "
                    "Sau 4 lượt nhấn nút hai khay cùng còn 1 đồng xu nên đáp án là 4."
                ),
            },
        ],
        "steps": [
            "Nhận xét nhiều bước trừ liên tiếp A - B khi A > B chính là phép chia lấy thương A // B và số dư A % B trong thuật toán Euclid.",
            "Trong khi A != B: đổi chỗ để A >= B; nếu A % B == 0 thì chỉ cần trừ (A // B - 1) lần là A bằng B rồi dừng; ngược lại cộng A // B vào tổng bước và gán A = A % B.",
            "In tổng số bước trong thời gian O(log(max(A, B))).",
        ],
        "solution": (
            "# Tăng tốc phép trừ liên tiếp bằng phép chia lấy thương kiểu Euclid O(log max(A, B))\n"
            "a, b = map(int, input().split())\n"
            "buoc = 0\n"
            "while a != b:\n"
            "    if a < b:\n"
            "        a, b = b, a\n"
            "    if a % b == 0:\n"
            "        buoc += a // b - 1\n"
            "        a = b\n"
            "    else:\n"
            "        buoc += a // b\n"
            "        a = a % b\n"
            "print(buoc)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 4", 1),
            ("7 3", 1),
            ("5 5", 1),
            ("1 100", 1),
            ("100000 3", 2),
            ("1000000000000 1", 2),
            ("1000000000000 999999999999", 2),
            ("987654321012 123456789012", 2),
            ("832040 514229", 2),
            ("1000000000000 500000000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM LUOI-HINH (8 bài: LH088 - LH095)
    # ------------------------------------------------------------------

    # 9. LH088
    {
        "id": "LH088",
        "title": "Tổng các ô đường viền và các ô bên trong bảng số",
        "filename": "TONGVIENMATRAN.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Khu vườn ươm cây giống tại xã Hòa Tiến được chia thành lưới hình chữ nhật gồm M hàng "
            "và N cột, mỗi ô ghi số chậu hoa đặt trong ô đó. Các ô nằm ở hàng đầu tiên, hàng cuối "
            "cùng, cột đầu tiên hoặc cột cuối cùng thuộc khu vực hàng rào viền ngoài; tất cả các "
            "ô còn lại thuộc khu vực lõi bên trong. Cô phụ trách muốn thống kê tổng số chậu hoa ở "
            "viền ngoài và tổng số chậu hoa ở phần lõi bên trong là bao nhiêu?"
        ),
        "requirement": (
            "Cho bảng số nguyên dương kích thước M × N. Tính tổng các ô nằm trên đường viền ngoài "
            "cùng (hàng 1, hàng M, cột 1 hoặc cột N) và tổng các ô nằm hoàn toàn bên trong."
        ),
        "inputDesc": "Dòng đầu chứa M và N. M dòng tiếp theo, mỗi dòng chứa N số nguyên dương.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng đường viền và tổng phần lõi bên trong.",
        "constraints": "2 <= M, N <= 200; 1 <= a_{i,j} <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 20.",
            "Subtest 2 (60%): 2 <= M, N <= 200.",
        ],
        "examples": [
            {
                "input": "3 4\n1 2 3 4\n5 6 7 8\n9 1 2 3",
                "explanation": (
                    "Phần lõi bên trong chỉ gồm hai ô ở hàng 2 cột 2 và cột 3 có giá trị 6 và 7, tổng bằng 13. "
                    "Toàn bộ 10 ô trên đường viền có tổng 1+2+3+4+5+8+9+1+2+3 = 38 nên in 38 13."
                ),
            },
            {
                "input": "2 3\n4 5 6\n7 8 9",
                "explanation": (
                    "Vì bảng chỉ có 2 hàng nên tất cả 6 ô đều nằm trên đường viền ngoài cùng, không có ô nào ở lõi. "
                    "Tổng viền là 39 và tổng lõi là 0, kết quả là 39 0."
                ),
            },
        ],
        "steps": [
            "Đọc M, N và khởi tạo hai biến tong_vien = 0, tong_trong = 0.",
            "Duyệt hàng i từ 0 đến M - 1 và cột j từ 0 đến N - 1 của từng ô a[i][j].",
            "Nếu i == 0 hoặc i == M - 1 hoặc j == 0 hoặc j == N - 1 thì cộng vào tong_vien, ngược lại cộng vào tong_trong; cuối cùng in hai tổng.",
        ],
        "solution": (
            "# Duyệt từng ô (i, j) phân loại thuộc đường viền ngoài hay phần lõi bên trong\n"
            "m, n = map(int, input().split())\n"
            "tong_vien = 0\n"
            "tong_trong = 0\n"
            "for i in range(m):\n"
            "    row = list(map(int, input().split()))\n"
            "    for j in range(n):\n"
            "        if i == 0 or i == m - 1 or j == 0 or j == n - 1:\n"
            "            tong_vien += row[j]\n"
            "        else:\n"
            "            tong_trong += row[j]\n"
            "print(tong_vien, tong_trong)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 4\n1 2 3 4\n5 6 7 8\n9 1 2 3", 1),
            ("2 3\n4 5 6\n7 8 9", 1),
            ("2 2\n10 20\n30 40", 1),
            ("4 4\n1 1 1 1\n1 5 5 1\n1 5 5 1\n1 1 1 1", 1),
            ("20 20\n" + "\n".join(" ".join(["10"] * 20) for _ in range(20)), 2),
            ("50 40\n" + "\n".join(" ".join(str((i + j) % 9 + 1) for j in range(40)) for i in range(50)), 2),
            ("100 100\n" + "\n".join(" ".join(["1000"] * 100) for _ in range(100)), 2),
            ("150 120\n" + "\n".join(" ".join(str((i * 3 + j) % 50 + 1) for j in range(120)) for i in range(150)), 2),
            ("200 200\n" + "\n".join(" ".join(["500"] * 200) for _ in range(200)), 2),
            ("200 2\n" + "\n".join("100 200" for _ in range(200)), 2),
        ],
    },

    # 10. LH089
    {
        "id": "LH089",
        "title": "Tổng đường chéo chính, đường chéo phụ và hợp hai đường chéo",
        "filename": "TONGCHEOMATRAN.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên sân gạch vuông kích thước N × N tại Trường Tiểu học Huỳnh Ngọc Huệ, mỗi viên gạch "
            "được đánh dấu một số điểm cho trò chơi ô ăn quan tập thể. Đội thiết kế trò chơi cần "
            "tính ba chỉ số trang trí: tổng điểm trên đường chéo chính (từ góc trên-trái xuống "
            "dưới-phải), tổng điểm trên đường chéo phụ (từ góc trên-phải xuống dưới-trái) và tổng "
            "điểm hợp của tất cả các ô nằm trên ít nhất một trong hai đường chéo (khi N lẻ thì ô "
            "tâm chỉ tính một lần). Ba tổng đó là bao nhiêu?"
        ),
        "requirement": (
            "Cho ma trận vuông N × N các số nguyên dương. Tính tổng đường chéo chính, tổng đường "
            "chéo phụ và tổng các ô thuộc ít nhất một trong hai đường chéo (không cộng trùng ô tâm)."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. N dòng tiếp theo, mỗi dòng chứa N số nguyên dương.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách lần lượt là tổng chéo chính, tổng chéo phụ và tổng hợp.",
        "constraints": "2 <= N <= 200; 1 <= a_{i,j} <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 20.",
            "Subtest 2 (60%): 2 <= N <= 200.",
        ],
        "examples": [
            {
                "input": "3\n1 2 3\n4 5 6\n7 8 9",
                "explanation": (
                    "Đường chéo chính gồm 1, 5, 9 có tổng 15; đường chéo phụ gồm 3, 5, 7 cũng có tổng 15. "
                    "Do ô tâm 5 nằm chung cả hai đường nên tổng hợp là 15 + 15 - 5 = 25, in 15 15 25."
                ),
            },
            {
                "input": "2\n2 4\n6 8",
                "explanation": (
                    "Đường chéo chính gồm 2 và 8 (tổng 10), đường chéo phụ gồm 4 và 6 (tổng 10). "
                    "Vì N = 2 chẵn nên hai đường chéo không có ô chung, tổng hợp là 20 nên in 10 10 20."
                ),
            },
        ],
        "steps": [
            "Đọc N và khởi tạo chinh = 0, phu = 0, tam = 0.",
            "Với mỗi hàng i từ 0 đến N - 1, đọc hàng row: cộng row[i] vào chinh và cộng row[N - 1 - i] vào phu; nếu N lẻ và i == N // 2 thì lưu tam = row[i].",
            "Tính tổng hợp hop = chinh + phu - tam rồi in chinh, phu, hop.",
        ],
        "solution": (
            "# Cộng hai phần tử trên hai đường chéo ở mỗi hàng và trừ ô tâm nếu N lẻ\n"
            "n = int(input())\n"
            "chinh = 0\n"
            "phu = 0\n"
            "tam = 0\n"
            "for i in range(n):\n"
            "    row = list(map(int, input().split()))\n"
            "    chinh += row[i]\n"
            "    phu += row[n - 1 - i]\n"
            "    if n % 2 == 1 and i == n // 2:\n"
            "        tam = row[i]\n"
            "print(chinh, phu, chinh + phu - tam)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n1 2 3\n4 5 6\n7 8 9", 1),
            ("2\n2 4\n6 8", 1),
            ("4\n1 2 3 4\n5 6 7 8\n9 10 11 12\n13 14 15 16", 1),
            ("5\n1 1 1 1 2\n1 1 1 2 1\n1 1 9 1 1\n1 2 1 1 1\n2 1 1 1 1", 1),
            ("25\n" + "\n".join(" ".join(["4"] * 25) for _ in range(25)), 2),
            ("50\n" + "\n".join(" ".join(str((i + j) % 10 + 1) for j in range(50)) for i in range(50)), 2),
            ("101\n" + "\n".join(" ".join(["1000"] * 101) for _ in range(101)), 2),
            ("150\n" + "\n".join(" ".join(str((i * 2 + j) % 100 + 1) for j in range(150)) for i in range(150)), 2),
            ("199\n" + "\n".join(" ".join(["7"] * 199) for _ in range(199)), 2),
            ("200\n" + "\n".join(" ".join(["999"] * 200) for _ in range(200)), 2),
        ],
    },

    # 11. LH090
    {
        "id": "LH090",
        "title": "Khung hình chữ nhật nhỏ nhất bao trọn tập điểm",
        "filename": "KHUNGBAODIEM.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên bản đồ số hóa công viên phường Hòa Xuân, nhóm học sinh đánh dấu tọa độ nguyên "
            "(x_i, y_i) của N cây xanh quý cần bảo vệ. Để làm hàng rào bảo vệ tiết kiệm nhất có "
            "các cạnh song song với hai trục tọa độ Đông-Tây và Bắc-Nam sao cho mọi cây đều nằm "
            "bên trong hoặc trên cạnh hàng rào, nhóm cần tìm khung hình chữ nhật bao nhỏ nhất. "
            "Hãy tính chu vi và diện tích của khung hình chữ nhật bao đó."
        ),
        "requirement": (
            "Cho N điểm nguyên (x_i, y_i). Tìm chu vi 2 * (dx + dy) và diện tích dx * dy của hình "
            "chữ nhật nhỏ nhất có cạnh song song trục tọa độ chứa cả N điểm."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. N dòng tiếp theo, mỗi dòng chứa hai số nguyên x_i, y_i.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là chu vi và diện tích của hình chữ nhật bao.",
        "constraints": "2 <= N <= 10^4; 0 <= x_i, y_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 0 <= x_i, y_i <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^4; 0 <= x_i, y_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "4\n1 2\n5 4\n2 7\n4 3",
                "explanation": (
                    "Hoành độ nhỏ nhất là 1, lớn nhất là 5 nên chiều rộng bằng 5 - 1 = 4; tung độ từ 2 đến 7 nên chiều cao bằng 7 - 2 = 5. "
                    "Chu vi bằng 2 × (4 + 5) = 18 và diện tích bằng 4 × 5 = 20, in 18 20."
                ),
            },
            {
                "input": "3\n2 5\n8 5\n4 5",
                "explanation": (
                    "Cả ba điểm nằm trên cùng một đường ngang y = 5 nên chiều cao bằng 0 và chiều rộng bằng 8 - 2 = 6. "
                    "Chu vi bằng 2 × (6 + 0) = 12 và diện tích bằng 0, kết quả là 12 0."
                ),
            },
        ],
        "steps": [
            "Đọc điểm đầu tiên (x, y) để khởi tạo min_x = max_x = x và min_y = max_y = y.",
            "Duyệt N - 1 điểm tiếp theo để cập nhật min_x, max_x, min_y, max_y.",
            "Tính dx = max_x - min_x, dy = max_y - min_y, rồi in ra chu vi 2 * (dx + dy) và diện tích dx * dy.",
        ],
        "solution": (
            "# Tìm biên min/max theo trục X và Y rồi tính chu vi, diện tích khung bao\n"
            "n = int(input())\n"
            "x, y = map(int, input().split())\n"
            "min_x = x\n"
            "max_x = x\n"
            "min_y = y\n"
            "max_y = y\n"
            "for _ in range(n - 1):\n"
            "    x, y = map(int, input().split())\n"
            "    if x < min_x:\n"
            "        min_x = x\n"
            "    if x > max_x:\n"
            "        max_x = x\n"
            "    if y < min_y:\n"
            "        min_y = y\n"
            "    if y > max_y:\n"
            "        max_y = y\n"
            "dx = max_x - min_x\n"
            "dy = max_y - min_y\n"
            "print(2 * (dx + dy), dx * dy)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n1 2\n5 4\n2 7\n4 3", 1),
            ("3\n2 5\n8 5\n4 5", 1),
            ("2\n0 0\n10 10", 1),
            ("5\n3 4\n3 4\n3 4\n3 4\n3 4", 1),
            ("100\n" + "\n".join(f"{i * 7} {(i * 11) % 500}" for i in range(100)), 2),
            ("1000\n" + "\n".join(f"{(i * 37) % 10000} {(i * 53) % 10000}" for i in range(1000)), 2),
            ("5000\n" + "\n".join(f"{i * 20} {100000 - i * 15}" for i in range(5000)), 2),
            ("10000\n" + "\n".join(f"{(i * 17) % 100001} {(i * 29) % 100001}" for i in range(10000)), 2),
            ("2\n0 0\n100000 100000", 2),
            ("2000\n" + "\n".join(f"50000 {i * 50}" for i in range(2000)), 2),
        ],
    },

    # 12. LH091
    {
        "id": "LH091",
        "title": "Diện tích phần giao và phần hợp hai hình chữ nhật",
        "filename": "GIAOHAIHCN.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên sân cỏ trung tâm phường Sơn Trà, ban tổ chức trải hai tấm bạt hình chữ nhật có "
            "các cạnh song song hai trục tọa độ. Tấm bạt thứ nhất phủ từ góc dưới-trái (x1, y1) đến "
            "góc trên-phải (x2, y2); tấm bạt thứ hai phủ từ (x3, y3) đến (x4, y4). Hai tấm bạt có "
            "thể chồng lên nhau một phần hoặc hoàn toàn tách rời. Hãy tính diện tích phần sân bị "
            "cả hai tấm bạt cùng che phủ và tổng diện tích phần sân được ít nhất một tấm bạt che phủ."
        ),
        "requirement": (
            "Cho tọa độ hai hình chữ nhật [x1, x2] × [y1, y2] và [x3, x4] × [y3, y4] (x1 < x2, "
            "y1 < y2, x3 < x4, y3 < y4). Tính diện tích phần giao và diện tích phần hợp của chúng."
        ),
        "inputDesc": "Dòng đầu chứa bốn số nguyên x1, y1, x2, y2. Dòng thứ hai chứa bốn số nguyên x3, y3, x4, y4.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là diện tích phần giao và diện tích phần hợp.",
        "constraints": "0 <= x1 < x2 <= 10^5; 0 <= y1 < y2 <= 10^5; 0 <= x3 < x4 <= 10^5; 0 <= y3 < y4 <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): Tọa độ không vượt quá 1 000.",
            "Subtest 2 (60%): Tọa độ không vượt quá 10^5.",
        ],
        "examples": [
            {
                "input": "0 0 6 4\n3 2 8 6",
                "explanation": (
                    "Hình 1 có diện tích 6 × 4 = 24, hình 2 có diện tích 5 × 4 = 20. "
                    "Phần giao nằm trên [3, 6] × [2, 4] rộng 3 cao 2 nên giao = 6 và hợp = 24 + 20 - 6 = 38, in 6 38."
                ),
            },
            {
                "input": "0 0 4 4\n5 1 9 5",
                "explanation": (
                    "Hai hình chữ nhật tách rời nhau theo trục X (x2 = 4 < x3 = 5) nên diện tích phần giao bằng 0. "
                    "Diện tích phần hợp bằng tổng hai diện tích 16 + 16 = 32, kết quả là 0 32."
                ),
            },
        ],
        "steps": [
            "Tính diện tích từng hình chữ nhật s1 = (x2 - x1) * (y2 - y1) và s2 = (x4 - x3) * (y4 - y3).",
            "Tìm độ dài đoạn giao theo trục X là ox = max(0, min(x2, x4) - max(x1, x3)) và theo trục Y là oy = max(0, min(y2, y4) - max(y1, y3)).",
            "Diện tích phần giao là giao = ox * oy và diện tích phần hợp là hop = s1 + s2 - giao.",
        ],
        "solution": (
            "# Tính đoạn giao theo từng trục X, Y rồi suy ra diện tích giao và hợp\n"
            "x1, y1, x2, y2 = map(int, input().split())\n"
            "x3, y3, x4, y4 = map(int, input().split())\n"
            "s1 = (x2 - x1) * (y2 - y1)\n"
            "s2 = (x4 - x3) * (y4 - y3)\n"
            "ox = min(x2, x4) - max(x1, x3)\n"
            "oy = min(y2, y4) - max(y1, y3)\n"
            "if ox < 0:\n"
            "    ox = 0\n"
            "if oy < 0:\n"
            "    oy = 0\n"
            "giao = ox * oy\n"
            "hop = s1 + s2 - giao\n"
            "print(giao, hop)"
        ),
        "starterCode": (
            "x1, y1, x2, y2 = map(int, input().split())\n"
            "x3, y3, x4, y4 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0 0 6 4\n3 2 8 6", 1),
            ("0 0 4 4\n5 1 9 5", 1),
            ("1 1 5 5\n2 2 4 4", 1),
            ("0 0 5 5\n5 0 10 5", 1),
            ("100 200 800 900\n300 400 1000 1000", 2),
            ("0 0 100000 100000\n0 0 100000 100000", 2),
            ("0 0 60000 80000\n40000 30000 100000 100000", 2),
            ("1000 2000 50000 40000\n60000 50000 90000 80000", 2),
            ("10 10 99990 99990\n5000 5000 95000 95000", 2),
            ("12345 23456 78901 89012\n34567 45678 90123 98765", 2),
        ],
    },

    # 13. LH092
    {
        "id": "LH092",
        "title": "Tìm hàng có tổng lớn nhất và cột có tổng lớn nhất",
        "filename": "HANGCOTTONGMAX.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Bảng chấm điểm hội thi đọc sách ở phường Cẩm Lệ có M hàng (tương ứng M lớp) và N cột "
            "(tương ứng N tuần thi đua), ô ở hàng i cột j ghi số quyển sách lớp i đã đọc trong tuần "
            "j. Ban thi đua cần tuyên dương hai hạng mục: lớp đọc nhiều sách nhất cả đợt (hàng có "
            "tổng lớn nhất) và tuần sôi nổi nhất (cột có tổng lớn nhất); nếu nhiều hàng hoặc cột "
            "bằng tổng nhau thì chọn chỉ số nhỏ nhất. Hãy in kết quả tuyên dương trên hai dòng."
        ),
        "requirement": (
            "Cho bảng M × N số nguyên dương. Dòng 1 in chỉ số hàng (1-based) có tổng lớn nhất và "
            "tổng đó; dòng 2 in chỉ số cột (1-based) có tổng lớn nhất và tổng đó (hòa chọn chỉ số nhỏ nhất)."
        ),
        "inputDesc": "Dòng đầu chứa M và N. M dòng tiếp theo, mỗi dòng chứa N số nguyên dương.",
        "outputDesc": "Dòng 1: 'chi_so_hang tong_hang_max'. Dòng 2: 'chi_so_cot tong_cot_max'.",
        "constraints": "2 <= M, N <= 200; 1 <= a_{i,j} <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 20; 1 <= a_{i,j} <= 100.",
            "Subtest 2 (60%): 2 <= M, N <= 200; 1 <= a_{i,j} <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 4\n2 5 1 4\n6 3 8 2\n4 7 3 5",
                "explanation": (
                    "Tổng các hàng lần lượt là 12, 19 và 19 nên hàng tốt nhất ưu tiên chỉ số nhỏ hơn là hàng 2 (tổng 19). "
                    "Tổng các cột lần lượt là 12, 15, 12 và 11 nên cột tốt nhất là cột 2 (tổng 15)."
                ),
            },
            {
                "input": "2 3\n10 4 6\n5 12 8",
                "explanation": (
                    "Hàng 1 có tổng 20, hàng 2 có tổng 25 nên chọn hàng 2 với tổng 25. "
                    "Ba cột có tổng lần lượt là 15, 16 và 14 nên chọn cột 2 với tổng 16."
                ),
            },
        ],
        "steps": [
            "Đọc M, N và tạo mảng tong_cot gồm N phần tử bằng 0 để cộng dồn tổng từng cột trong lúc đọc từng hàng.",
            "Với mỗi hàng i từ 1 đến M: đọc hàng, tính tổng hàng s và cập nhật hàng lớn nhất nếu s > best_row_sum; đồng thời cộng row[j] vào tong_cot[j].",
            "Duyệt mảng tong_cot từ 0 đến N - 1 tìm cột đầu tiên đạt tổng lớn nhất rồi in kết quả 2 dòng.",
        ],
        "solution": (
            "# Vừa đọc từng hàng vừa cập nhật hàng tổng lớn nhất và cộng dồn mảng tổng cột\n"
            "m, n = map(int, input().split())\n"
            "tong_cot = [0] * n\n"
            "best_r = 1\n"
            "best_r_sum = -1\n"
            "for i in range(1, m + 1):\n"
            "    row = list(map(int, input().split()))\n"
            "    sr = 0\n"
            "    for j in range(n):\n"
            "        sr += row[j]\n"
            "        tong_cot[j] += row[j]\n"
            "    if sr > best_r_sum:\n"
            "        best_r_sum = sr\n"
            "        best_r = i\n"
            "best_c = 1\n"
            "best_c_sum = tong_cot[0]\n"
            "for j in range(1, n):\n"
            "    if tong_cot[j] > best_c_sum:\n"
            "        best_c_sum = tong_cot[j]\n"
            "        best_c = j + 1\n"
            "print(best_r, best_r_sum)\n"
            "print(best_c, best_c_sum)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 4\n2 5 1 4\n6 3 8 2\n4 7 3 5", 1),
            ("2 3\n10 4 6\n5 12 8", 1),
            ("2 2\n5 5\n5 5", 1),
            ("4 3\n1 2 3\n4 5 6\n7 8 9\n10 1 1", 1),
            ("30 30\n" + "\n".join(" ".join(str((i * 7 + j * 13) % 100 + 1) for j in range(30)) for i in range(30)), 2),
            ("100 80\n" + "\n".join(" ".join(str((i + j * 5) % 500 + 1) for j in range(80)) for i in range(100)), 2),
            ("150 150\n" + "\n".join(" ".join(["10000"] * 150) for _ in range(150)), 2),
            ("200 100\n" + "\n".join(" ".join(str(i + 1 if j == 99 else 1) for j in range(100)) for i in range(200)), 2),
            ("120 200\n" + "\n".join(" ".join(str((i * 11 + j * 17) % 9999 + 1) for j in range(200)) for i in range(120)), 2),
            ("200 200\n" + "\n".join(" ".join(str((i + j) % 1000 + 1) for j in range(200)) for i in range(200)), 2),
        ],
    },

    # 14. LH093
    {
        "id": "LH093",
        "title": "Đếm số ô đen và ô trắng trong hình chữ nhật bàn cờ",
        "filename": "OCOBANCOHCN.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sàn nhà thi đấu cờ vua phường Ngũ Hành Sơn được lát gạch đen và trắng xen kẽ giống hệt "
            "bàn cờ vô hạn: ô ở hàng r cột c có tổng (r + c) chẵn được lát gạch Đen, còn ô có tổng "
            "(r + c) lẻ được lát gạch Trắng. Ban tổ chức khoanh vùng một khu vực hình chữ nhật từ "
            "góc trên-trái (r1, c1) đến góc dưới-phải (r2, c2) để kê bàn thi đấu. Hãy đếm chính xác "
            "khu vực này chứa bao nhiêu viên gạch Đen và bao nhiêu viên gạch Trắng."
        ),
        "requirement": (
            "Trên lưới bàn cờ vô hạn (ô (r, c) có r + c chẵn là Đen, lẻ là Trắng), cho hình chữ "
            "nhật [r1..r2] × [c1..c2]. Đếm số ô Đen và số ô Trắng bên trong hình chữ nhật."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương r1, c1, r2, c2 cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số ô Đen và số ô Trắng.",
        "constraints": "1 <= r1 <= r2 <= 10^5; 1 <= c1 <= c2 <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= r1 <= r2 <= 500; 1 <= c1 <= c2 <= 500.",
            "Subtest 2 (60%): 1 <= r1 <= r2 <= 10^5; 1 <= c1 <= c2 <= 10^5.",
        ],
        "examples": [
            {
                "input": "1 1 3 3",
                "explanation": (
                    "Hình chữ nhật 3 × 3 gồm 9 ô bắt đầu bằng ô (1, 1) có 1 + 1 = 2 (màu Đen). "
                    "Do số ô lẻ và góc bắt đầu màu Đen nên có 5 ô Đen và 4 ô Trắng, in 5 4."
                ),
            },
            {
                "input": "2 3 4 6",
                "explanation": (
                    "Khu vực rộng 3 hàng × 4 cột gồm 12 ô chẵn, nên hai màu đen và trắng luôn chia đều nhau. "
                    "Có đúng 6 ô Đen và 6 ô Trắng, kết quả là 6 6."
                ),
            },
        ],
        "steps": [
            "Tính chiều cao H = r2 - r1 + 1, chiều rộng W = c2 - c1 + 1 và tổng số ô S = H * W.",
            "Nếu S chẵn thì số ô Đen và số ô Trắng bằng nhau đều là S // 2.",
            "Nếu S lẻ (cả H và W đều lẻ) thì màu của ô góc (r1, c1) có nhiều hơn màu kia đúng 1 ô: nếu (r1 + c1) chẵn thì Đen = S // 2 + 1, Trắng = S // 2; ngược lại Đen = S // 2, Trắng = S // 2 + 1.",
        ],
        "solution": (
            "# Tính O(1) số ô Đen và Trắng theo tổng số ô S và tính chẵn lẻ của (r1 + c1)\n"
            "r1, c1, r2, c2 = map(int, input().split())\n"
            "s = (r2 - r1 + 1) * (c2 - c1 + 1)\n"
            "if s % 2 == 0:\n"
            "    den = s // 2\n"
            "    trang = s // 2\n"
            "else:\n"
            "    if (r1 + c1) % 2 == 0:\n"
            "        den = s // 2 + 1\n"
            "        trang = s // 2\n"
            "    else:\n"
            "        den = s // 2\n"
            "        trang = s // 2 + 1\n"
            "print(den, trang)"
        ),
        "starterCode": (
            "r1, c1, r2, c2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1 3 3", 1),
            ("2 3 4 6", 1),
            ("1 2 1 2", 1),
            ("1 2 3 4", 1),
            ("1 1 500 500", 2),
            ("2 1 500 499", 2),
            ("1 1 100000 100000", 2),
            ("1 1 99999 99999", 2),
            ("1 2 99999 100000", 2),
            ("12345 67890 98765 99999", 2),
        ],
    },

    # 15. LH094
    {
        "id": "LH094",
        "title": "Cắt tấm ván hình chữ nhật thành các mảnh vuông lớn nhất",
        "filename": "CATVANGVUONG.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Tại xưởng mộc ở xã Hòa Vang, bác thợ có một tấm gỗ hình chữ nhật kích thước A × B "
            "milimét. Bác cắt tấm gỗ theo quy trình sau: chừng nào phần gỗ còn lại chưa hết, bác "
            "luôn cắt ra mảnh hình vuông lớn nhất có thể với cạnh bằng cạnh ngắn hơn của tấm gỗ hiện "
            "tại, rồi tiếp tục lặp với phần thừa hình chữ nhật còn lại. Khi cắt hết sạch tấm gỗ, "
            "bác thu được tổng cộng bao nhiêu mảnh vuông và cạnh của mảnh vuông cuối cùng dài mấy milimét?"
        ),
        "requirement": (
            "Cho hai kích thước nguyên dương A và B của hình chữ nhật. Liên tục cắt ra hình vuông "
            "cạnh min(A, B) cho đến khi hết; in tổng số hình vuông thu được và cạnh hình vuông cuối cùng."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng số mảnh vuông và cạnh mảnh vuông cuối cùng.",
        "constraints": "1 <= A, B <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B <= 10^12.",
        ],
        "examples": [
            {
                "input": "11 4",
                "explanation": (
                    "Từ 11×4 cắt được 2 mảnh 4×4 còn 3×4; cắt tiếp 1 mảnh 3×3 còn 3×1; cuối cùng cắt 3 mảnh 1×1 là hết. "
                    "Tổng số mảnh là 2 + 1 + 3 = 6 mảnh và cạnh mảnh cuối là 1, in 6 1."
                ),
            },
            {
                "input": "12 8",
                "explanation": (
                    "Từ 12×8 cắt 1 mảnh 8×8 còn 4×8, sau đó cắt đúng 2 mảnh 4×4 là hết gỗ. "
                    "Tổng cộng có 3 mảnh vuông và cạnh mảnh cuối cùng bằng 4, kết quả là 3 4."
                ),
            },
        ],
        "steps": [
            "Nhận xét từ hình chữ nhật A × B (A >= B), ta cắt liên tiếp được đúng A // B mảnh vuông cạnh B và còn lại hình chữ nhật (A % B) × B.",
            "Lặp thao tác này theo thuật toán Euclid: cộng A // B vào tổng số mảnh và thay (A, B) bằng (B, A % B) đến khi số dư bằng 0.",
            "Khi dừng, giá trị khác 0 cuối cùng chính là cạnh của mảnh vuông nhỏ nhất (ước chung lớn nhất của A và B).",
        ],
        "solution": (
            "# Dùng thuật toán Euclid đếm nhanh tổng thương A // B và tìm cạnh cuối cùng ƯCLN(A, B)\n"
            "a, b = map(int, input().split())\n"
            "so_manh = 0\n"
            "while b > 0:\n"
            "    so_manh += a // b\n"
            "    a, b = b, a % b\n"
            "print(so_manh, a)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("11 4", 1),
            ("12 8", 1),
            ("7 7", 1),
            ("1 25", 1),
            ("100000 37", 2),
            ("1000000000000 1", 2),
            ("1000000000000 600000000000", 2),
            ("987654321012 345678901234", 2),
            ("832040 514229", 2),
            ("999999999989 999999999971", 2),
        ],
    },

    # 16. LH095
    {
        "id": "LH095",
        "title": "Tìm giá trị ô (r, c) trong ma trận xoắn ốc cỡ lớn",
        "filename": "TOADOXOANOC.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên một bảng vuông khổng lồ kích thước N × N (đánh số hàng và cột từ 1 đến N), người "
            "ta điền các số nguyên dương từ 1 đến N^2 theo chiều xoắn ốc thuận kim đồng hồ đi từ "
            "ngoài vào trong: bắt đầu từ ô (1, 1) đi sang phải đến (1, N), xuống dưới đến (N, N), "
            "sang trái đến (N, 1), lên trên đến (2, 1), rồi cuộn tiếp vào vòng trong từ (2, 2). "
            "Với N lên tới 10^9, không thể tạo cả bảng trong bộ nhớ; hãy tính trực tiếp giá trị "
            "nằm tại hàng r, cột c."
        ),
        "requirement": (
            "Cho kích thước bảng vuông N và tọa độ (r, c) (1 <= r, c <= N). Tìm số được điền tại "
            "ô (r, c) trong ma trận xoắn ốc theo chiều kim đồng hồ từ 1 đến N^2."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương N, r, c cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là giá trị ghi ở ô (r, c).",
        "constraints": "2 <= N <= 10^9; 1 <= r, c <= N.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500.",
            "Subtest 2 (60%): 2 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "4 2 3",
                "explanation": (
                    "Vòng ngoài cùng của bảng 4×4 điền các số từ 1 đến 12; vòng trong (2×2) bắt đầu từ (2, 2) = 13, sang phải (2, 3) = 14. "
                    "Do đó ô (2, 3) chứa số 14."
                ),
            },
            {
                "input": "5 4 2",
                "explanation": (
                    "Vòng ngoài cùng của bảng 5×5 chứa 16 số (1..16); vòng thứ hai (cạnh 3) bắt đầu tại (2, 2) = 17. "
                    "Đi theo chiều kim đồng hồ: (2,2)=17, (2,3)=18, (2,4)=19, (3,4)=20, (4,4)=21, (4,3)=22 và (4,2)=23."
                ),
            },
        ],
        "steps": [
            "Xác định lớp vòng xoắn k (tính từ 0 ở viền ngoài cùng): k = min(r - 1, c - 1, N - r, N - c).",
            "Tổng số ô đã điền trọn vẹn ở k vòng ngoài cùng bằng truoc = 4 * k * (N - k), và độ dài cạnh của vòng hiện tại là m = N - 2 * k.",
            "Xét ô (r, c) nằm trên cạnh nào trong 4 cạnh của vòng k (cạnh trên r == k + 1, cạnh phải c == N - k, cạnh dưới r == N - k, hoặc cạnh trái c == k + 1) để cộng độ lệch chính xác vào truoc trong O(1).",
        ],
        "solution": (
            "# Xác định lớp vòng k của ô (r, c) rồi tính thẳng giá trị theo 4 cạnh trong O(1)\n"
            "n, r, c = map(int, input().split())\n"
            "k = min(r - 1, c - 1, n - r, n - c)\n"
            "truoc = 4 * k * (n - k)\n"
            "m = n - 2 * k\n"
            "top = k + 1\n"
            "bot = n - k\n"
            "if r == top:\n"
            "    kq = truoc + (c - top + 1)\n"
            "elif c == bot:\n"
            "    kq = truoc + m + (r - top)\n"
            "elif r == bot:\n"
            "    kq = truoc + 2 * m - 1 + (bot - c)\n"
            "else:\n"
            "    kq = truoc + 3 * m - 2 + (bot - r)\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, r, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 2 3", 1),
            ("5 4 2", 1),
            ("3 2 2", 1),
            ("2 2 1", 1),
            ("500 250 251", 2),
            ("1000000000 1 1", 2),
            ("1000000000 500000000 500000000", 2),
            ("999999999 500000000 500000000", 2),
            ("1000000000 2 1", 2),
            ("1000000000 123456789 987654321", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM TOI-UU (8 bài: TU088 - TU095)
    # ------------------------------------------------------------------

    # 17. TU088
    {
        "id": "TU088",
        "title": "Ghép cặp chèo thuyền kayak ít thuyền nhất",
        "filename": "GHEPCAPTHUYEN.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong chuyến dã ngoại cuối tuần tại khu du lịch sinh thái xã Hòa Vang, có N thành viên "
            "cùng đăng ký chèo thuyền kayak trên hồ, cân nặng từng người lần lượt là w_1, w_2, ..., "
            "w_N. Mỗi chiếc thuyền chỉ chở được tối đa 2 người và tổng cân nặng trên thuyền không "
            "được vượt quá M kilôgam (đảm bảo mọi người đều nặng không quá M). Để tiết kiệm chi phí "
            "thuê thuyền, trưởng đoàn cần thuê ít nhất bao nhiêu chiếc thuyền?"
        ),
        "requirement": (
            "Cho N người với cân nặng w_1..w_N và tải trọng thuyền M (w_i <= M). Mỗi thuyền chở "
            "tối đa 2 người có tổng cân nặng <= M. Tìm số thuyền ít nhất cần dùng."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và M. Dòng thứ hai chứa N số nguyên dương w_1..w_N.",
        "outputDesc": "In ra một số nguyên duy nhất là số thuyền ít nhất cần thuê.",
        "constraints": "1 <= N <= 10^5; 1 <= w_i <= M <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 1 <= M <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= M <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 100\n40 70 50 60 30",
                "explanation": (
                    "Sắp xếp cân nặng tăng dần thành 30, 40, 50, 60, 70. "
                    "Ghép (30, 70) và (40, 60) thành 2 thuyền, bạn 50 đi 1 thuyền riêng, tổng cộng cần ít nhất 3 thuyền."
                ),
            },
            {
                "input": "4 80\n50 60 70 80",
                "explanation": (
                    "Hai bạn nhẹ nhất là 50 và 60 có tổng 110 vượt quá 80 nên không thể ghép cặp nào. "
                    "Mỗi bạn phải đi một thuyền riêng, cần tối thiểu 4 thuyền."
                ),
            },
        ],
        "steps": [
            "Đọc N, M và sắp xếp mảng cân nặng W theo thứ tự tăng dần.",
            "Dùng hai con trỏ l = 0 (người nhẹ nhất) và r = N - 1 (người nặng nhất), biến đếm thuyen = 0.",
            "Trong khi l <= r: nếu l < r và W[l] + W[r] <= M thì ghép hai người này cùng một thuyền (tăng l và giảm r); ngược lại người nặng nhất W[r] đi một mình (giảm r), luôn tăng thuyen thêm 1.",
        ],
        "solution": (
            "# Tham lam hai con trỏ: ghép người nặng nhất với người nhẹ nhất nếu đủ tải trọng\n"
            "n, m = map(int, input().split())\n"
            "w = list(map(int, input().split()))\n"
            "w.sort()\n"
            "l = 0\n"
            "r = n - 1\n"
            "thuyen = 0\n"
            "while l <= r:\n"
            "    if l < r and w[l] + w[r] <= m:\n"
            "        l += 1\n"
            "    r -= 1\n"
            "    thuyen += 1\n"
            "print(thuyen)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "w = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 100\n40 70 50 60 30", 1),
            ("4 80\n50 60 70 80", 1),
            ("1 50\n50", 1),
            ("6 10\n5 5 5 5 5 5", 1),
            ("1000 1000\n" + " ".join(str((i * 19) % 900 + 50) for i in range(1000)), 2),
            ("10000 1000000\n" + " ".join(["500000"] * 10000), 2),
            ("50000 100000\n" + " ".join(str((i % 90000) + 1) for i in range(50000)), 2),
            ("100000 1000000\n" + " ".join(["500001"] * 100000), 2),
            ("80000 500000\n" + " ".join(str((i * 37) % 500000 + 1) for i in range(80000)), 2),
            ("100000 100000\n" + " ".join(["1"] * 50000 + ["99999"] * 50000), 2),
        ],
    },

    # 18. TU089
    {
        "id": "TU089",
        "title": "Mua nhiều đầu sách nhất với ngân sách S",
        "filename": "MUASACHNHIEUNHAT.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Tại hội sách thiếu nhi phường Hải Châu có N đầu sách khoa học vui với giá bán lần "
            "lượt là p_1, p_2, ..., p_N nghìn đồng (mỗi đầu sách chỉ mua tối đa một quyển). Lớp "
            "5D trích quỹ thư viện góc lớp đúng S nghìn đồng để mua bổ sung được nhiều quyển sách "
            "nhất có thể; nếu có nhiều cách mua cùng đạt số quyển tối đa thì lớp muốn giữ lại số "
            "tiền thừa nhiều nhất. Lớp sẽ mua được bao nhiêu quyển và còn thừa mấy nghìn đồng?"
        ),
        "requirement": (
            "Cho N mức giá p_1..p_N và ngân sách S. Tìm số lượng phần tử lớn nhất có tổng <= S và "
            "số tiền dư lớn nhất có thể khi chọn đủ số lượng tối đa đó."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và S. Dòng thứ hai chứa N số nguyên dương p_1..p_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số quyển sách tối đa mua được và số tiền còn dư.",
        "constraints": "1 <= N <= 10^5; 1 <= S <= 10^9; 1 <= p_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 1 <= S <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= S <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 100\n45 20 35 60 30",
                "explanation": (
                    "Sắp xếp giá tăng dần thành 20, 30, 35, 45, 60. "
                    "Mua ba quyển rẻ nhất hết 20 + 30 + 35 = 85 nghìn đồng, còn thừa 15 nghìn đồng nên in 3 15."
                ),
            },
            {
                "input": "4 50\n15 10 25 20",
                "explanation": (
                    "Ba quyển rẻ nhất có giá 10, 15 và 20, tổng bằng 45 <= 50 (quyển thứ tư giá 25 không đủ tiền). "
                    "Do đó mua được 3 quyển và dư 5 nghìn đồng, kết quả là 3 5."
                ),
            },
        ],
        "steps": [
            "Đọc N, ngân sách S và sắp xếp mảng giá sách P theo thứ tự tăng dần.",
            "Duyệt lần lượt từ quyển rẻ nhất: nếu giá x <= tiền còn lại con thì cộng 1 vào số quyển mua được và trừ x khỏi con; ngược lại dừng vòng lặp ngay.",
            "In số quyển đã mua và số tiền thừa con.",
        ],
        "solution": (
            "# Sắp xếp giá tăng dần rồi chọn tham lam từ quyển rẻ nhất để tối đa số lượng và tiền dư\n"
            "n, s = map(int, input().split())\n"
            "p = list(map(int, input().split()))\n"
            "p.sort()\n"
            "mua = 0\n"
            "con = s\n"
            "for x in p:\n"
            "    if con >= x:\n"
            "        con -= x\n"
            "        mua += 1\n"
            "    else:\n"
            "        break\n"
            "print(mua, con)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "p = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 100\n45 20 35 60 30", 1),
            ("4 50\n15 10 25 20", 1),
            ("3 10\n20 30 40", 1),
            ("4 200\n10 20 30 40", 1),
            ("1000 50000\n" + " ".join(str((i * 23) % 500 + 10) for i in range(1000)), 2),
            ("10000 1000000000\n" + " ".join(["100000"] * 10000), 2),
            ("50000 500000000\n" + " ".join(str((i % 20000) + 1) for i in range(50000)), 2),
            ("100000 1000000000\n" + " ".join(["10000"] * 100000), 2),
            ("80000 250000000\n" + " ".join(str((i * 41) % 99991 + 1) for i in range(80000)), 2),
            ("100000 999999999\n" + " ".join(["100000"] * 100000), 2),
        ],
    },

    # 19. TU090
    {
        "id": "TU090",
        "title": "San đều N chồng sách bằng ít bước chuyển nhất",
        "filename": "CANBANGCHONGSACH.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên bàn thư viện Trường Tiểu học Huỳnh Ngọc Huệ đang xếp N chồng sách giáo khoa, "
            "chồng thứ i có a_i quyển sách. Biết rằng tổng số sách của cả N chồng chia hết cho N "
            "nên có thể chia đều cho tất cả N chồng có chiều cao bằng nhau. Mỗi thao tác, thủ thư "
            "nhấc đúng 1 quyển sách từ một chồng bất kỳ đặt sang một chồng bất kỳ khác. Hỏi cần "
            "tối thiểu bao nhiêu thao tác để cả N chồng có số sách bằng nhau?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương có tổng chia hết cho N. Mỗi bước chuyển 1 đơn vị từ một phần "
            "tử sang phần tử khác; tìm số bước ít nhất để mọi phần tử đều bằng nhau."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương có tổng chia hết cho N.",
        "outputDesc": "In ra một số nguyên duy nhất là số thao tác ít nhất.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4\n2 8 3 7",
                "explanation": (
                    "Tổng 20 quyển chia đều 4 chồng nên mỗi chồng cần có 5 quyển. "
                    "Chồng 2 dư 3 quyển và chồng 4 dư 2 quyển; chuyển đúng 3 + 2 = 5 quyển sang hai chồng thiếu là đạt cân bằng."
                ),
            },
            {
                "input": "5\n1 1 1 1 11",
                "explanation": (
                    "Mức trung bình của 5 chồng là 15 / 5 = 3 quyển. "
                    "Chỉ có chồng cuối thừa 11 - 3 = 8 quyển cần chia sang bốn chồng còn lại nên cần tối thiểu 8 bước."
                ),
            },
        ],
        "steps": [
            "Đọc N, dãy A và tính mức cân bằng trung bình muc = sum(A) // N.",
            "Mỗi quyển sách dư ra ở các chồng cao hơn muc đều phải được chuyển đi đúng 1 lần sang các chồng thấp hơn muc.",
            "Cộng tất cả các phần dư (x - muc) với những phần tử x > muc để được số thao tác ít nhất.",
        ],
        "solution": (
            "# Tổng lượng thừa ở các chồng vượt mức trung bình chính là số bước chuyển tối thiểu\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "muc = sum(a) // n\n"
            "buoc = 0\n"
            "for x in a:\n"
            "    if x > muc:\n"
            "        buoc += x - muc\n"
            "print(buoc)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n2 8 3 7", 1),
            ("5\n1 1 1 1 11", 1),
            ("3\n6 6 6", 1),
            ("2\n10 20", 1),
            ("1000\n" + " ".join(["100"] * 500 + ["200"] * 500), 2),
            ("10000\n" + " ".join(["1"] * 9999 + ["10001"]), 2),
            ("50000\n" + " ".join(["50000"] * 50000), 2),
            ("100000\n" + " ".join(["1"] * 50000 + ["99999"] * 50000), 2),
            ("80000\n" + " ".join(["10", "20", "30", "40"] * 20000), 2),
            ("100000\n" + " ".join(["100000"] * 25000 + ["20000"] * 75000), 2),
        ],
    },

    # 20. TU091
    {
        "id": "TU091",
        "title": "Đổi phiếu thưởng bằng bốn mệnh giá dùng ít tờ nhất",
        "filename": "DOIPHIEU4LOAI.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Quầy đổi quà ngày hội thiếu nhi phường Thanh Khê sử dụng bốn loại phiếu mệnh giá "
            "50 điểm, 20 điểm, 10 điểm và 1 điểm với số lượng không hạn chế. Mỗi khi học sinh đến "
            "đổi tổng số S điểm thưởng, cô phụ trách luôn ưu tiên trao tổng số tờ phiếu ít nhất "
            "có thể. Hãy tính tổng số tờ phiếu ít nhất và số lượng từng loại mệnh giá (50, 20, 10, 1) "
            "mà cô cần lấy ra."
        ),
        "requirement": (
            "Cho số nguyên dương S. Phân tích S thành tổng các mệnh giá 50, 20, 10, 1 sao cho tổng "
            "số tờ nhỏ nhất; dòng 1 in tổng số tờ, dòng 2 in số tờ từng loại theo thứ tự 50, 20, 10, 1."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương S.",
        "outputDesc": "Dòng 1 in tổng số tờ ít nhất. Dòng 2 in bốn số nguyên là số tờ mệnh giá 50, 20, 10 và 1.",
        "constraints": "1 <= S <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 1 000.",
            "Subtest 2 (60%): 1 <= S <= 10^6.",
        ],
        "examples": [
            {
                "input": "137",
                "explanation": (
                    "Lấy 2 tờ 50 (100), còn 37 lấy 1 tờ 20 (120), còn 17 lấy 1 tờ 10 (130), và 7 tờ 1. "
                    "Tổng số tờ là 2 + 1 + 1 + 7 = 11 tờ, phân bổ 2 1 1 7."
                ),
            },
            {
                "input": "80",
                "explanation": (
                    "Đổi 80 điểm dùng 1 tờ 50, 1 tờ 20, 1 tờ 10 và 0 tờ 1, tất cả gồm 3 tờ phiếu. "
                    "Dòng đầu in 3 và dòng hai in 1 1 1 0."
                ),
            },
        ],
        "steps": [
            "Đọc số điểm S và nhận xét hệ mệnh giá chuẩn (50, 20, 10, 1) cho phép chọn tham lam từ mệnh giá lớn nhất đến nhỏ nhất luôn tối ưu.",
            "Lần lượt tính c50 = S // 50, S %= 50; c20 = S // 20, S %= 20; c10 = S // 10, S %= 10; và c1 = S.",
            "In tổng c50 + c20 + c10 + c1 ở dòng 1 và bốn số c50, c20, c10, c1 ở dòng 2.",
        ],
        "solution": (
            "# Hệ mệnh giá 50, 20, 10, 1 đạt tối ưu tuyệt đối bằng chọn tham lam từ lớn về nhỏ\n"
            "s = int(input())\n"
            "c50 = s // 50\n"
            "s %= 50\n"
            "c20 = s // 20\n"
            "s %= 20\n"
            "c10 = s // 10\n"
            "c1 = s % 10\n"
            "print(c50 + c20 + c10 + c1)\n"
            "print(c50, c20, c10, c1)"
        ),
        "starterCode": (
            "s = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("137", 1),
            ("80", 1),
            ("1", 1),
            ("99", 1),
            ("500", 2),
            ("1234", 2),
            ("99999", 2),
            ("500000", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 21. TU092
    {
        "id": "TU092",
        "title": "Chọn xem nhiều tiết mục văn nghệ không trùng giờ nhất",
        "filename": "XEMTIETMUCMAX.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong ngày hội văn nghệ thiếu nhi tại quảng trường phường Hải Châu có N tiết mục "
            "biểu diễn ở nhiều sân khấu nhỏ, tiết mục thứ i diễn ra từ phút s_i đến phút e_i "
            "(s_i < e_i). Gia Hân muốn xem trọn vẹn nhiều tiết mục nhất có thể (chỉ xem từng tiết "
            "mục một, và nếu tiết mục sau bắt đầu lớn hơn hoặc bằng phút kết thúc tiết mục trước "
            "thì kịp chuyển sân khấu). Hỏi Gia Hân có thể xem trọn vẹn tối đa bao nhiêu tiết mục?"
        ),
        "requirement": (
            "Cho N khoảng thời gian [s_i, e_i] (s_i < e_i). Chọn tập con lớn nhất các khoảng không "
            "giao nhau (cho phép chạm đầu mút e_i <= s_j)."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. N dòng tiếp theo, mỗi dòng chứa hai số nguyên s_i, e_i.",
        "outputDesc": "In ra một số nguyên duy nhất là số tiết mục tối đa có thể xem trọn vẹn.",
        "constraints": "1 <= N <= 10^5; 0 <= s_i < e_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 0 <= s_i < e_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= s_i < e_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n1 4\n3 5\n0 6\n5 7\n8 9",
                "explanation": (
                    "Chọn tiết mục [1, 4], tiếp theo chọn [5, 7] (vì 5 >= 4) và cuối cùng chọn [8, 9] (vì 8 >= 7). "
                    "Không có cách nào chọn được 4 tiết mục nên kết quả tối đa là 3."
                ),
            },
            {
                "input": "4\n1 6\n2 5\n4 8\n6 10",
                "explanation": (
                    "Chọn tiết mục kết thúc sớm nhất là [2, 5], sau đó tiết mục [4, 8] bị trùng giờ nên bỏ qua và chọn tiếp [6, 10]. "
                    "Tối đa xem trọn được 2 tiết mục nên kết quả là 2."
                ),
            },
        ],
        "steps": [
            "Đọc N cặp (s_i, e_i) và lưu dưới dạng (e_i, s_i) để sắp xếp toàn bộ tiết mục theo thời điểm kết thúc e_i tăng dần.",
            "Khởi tạo thời điểm rảnh gần nhất ket_thuc = -1 và biến đếm xem = 0.",
            "Duyệt danh sách đã sắp xếp: hễ gặp tiết mục có s >= ket_thuc thì chọn ngay, tăng xem thêm 1 và cập nhật ket_thuc = e.",
        ],
        "solution": (
            "# Tham lam kinh điển: sắp xếp theo thời điểm kết thúc tăng dần và chọn sớm nhất\n"
            "n = int(input())\n"
            "ds = []\n"
            "for _ in range(n):\n"
            "    s, e = map(int, input().split())\n"
            "    ds.append((e, s))\n"
            "ds.sort()\n"
            "xem = 0\n"
            "cuoi = -1\n"
            "for e, s in ds:\n"
            "    if s >= cuoi:\n"
            "        xem += 1\n"
            "        cuoi = e\n"
            "print(xem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n1 4\n3 5\n0 6\n5 7\n8 9", 1),
            ("4\n1 6\n2 5\n4 8\n6 10", 1),
            ("1\n10 20", 1),
            ("4\n0 10\n1 9\n2 8\n3 7", 1),
            ("200\n" + "\n".join(f"{i * 10} {i * 10 + 15}" for i in range(200)), 2),
            ("1000\n" + "\n".join(f"{i * 5} {i * 5 + 5}" for i in range(1000)), 2),
            ("5000\n" + "\n".join(f"{(i * 17) % 10000} {(i * 17) % 10000 + (i % 50) + 1}" for i in range(5000)), 2),
            ("20000\n" + "\n".join(f"{i * 3} {i * 3 + 6}" for i in range(20000)), 2),
            ("50000\n" + "\n".join(f"{i * 10} {i * 10 + 10}" for i in range(50000)), 2),
            ("100000\n" + "\n".join(f"{(i * 23) % 500000} {(i * 23) % 500000 + 100}" for i in range(100000)), 2),
        ],
    },

    # 22. TU093
    {
        "id": "TU093",
        "title": "Mua bút chì theo chiếc, vỉ 6 và hộp 12 tiết kiệm nhất",
        "filename": "MUABUTTIETKIEM.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhân dịp đầu năm học mới, nhà trường cần mua ít nhất N chiếc bút chì phát cho học "
            "sinh (được phép mua dư nếu tổng số tiền rẻ hơn). Nhà sách bán theo ba quy cách: mua "
            "lẻ 1 chiếc giá A đồng, mua vỉ 6 chiếc giá B đồng và mua hộp 12 chiếc giá C đồng. Với "
            "N có thể lên tới 10^12 trong bài toán mô phỏng đặt hàng quy mô lớn, hãy tìm số tiền "
            "ít nhất cần chi để có đủ ít nhất N chiếc bút chì."
        ),
        "requirement": (
            "Cho số bút cần mua N và ba mức giá A (1 chiếc), B (6 chiếc), C (12 chiếc). Tìm chi phí "
            "tối thiểu để mua được ít nhất N chiếc bút."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương N, A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số tiền ít nhất phải trả.",
        "constraints": "1 <= N <= 10^12; 1 <= A, B, C <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 1 <= A, B, C <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= A, B, C <= 10^6.",
        ],
        "examples": [
            {
                "input": "10 5 25 40",
                "explanation": (
                    "Mua lẻ 10 chiếc tốn 50 đồng; mua 1 vỉ 6 và 4 lẻ tốn 45 đồng; mua 2 vỉ 6 tốn 50 đồng. "
                    "Mua hẳn 1 hộp 12 chiếc chỉ hết 40 đồng (dư 2 chiếc) là phương án rẻ nhất, in 40."
                ),
            },
            {
                "input": "19 4 20 35",
                "explanation": (
                    "Mua 1 hộp 12 chiếc hết 35 đồng, còn thiếu 7 chiếc: mua 1 vỉ 6 và 1 lẻ hết 20 + 4 = 24 đồng (rẻ hơn mua thêm 1 hộp 12 giá 35 hay 2 vỉ giá 40). "
                    "Tổng chi phí tối thiểu là 35 + 24 = 59 đồng."
                ),
            },
        ],
        "steps": [
            "Chuẩn hóa chi phí rẻ nhất cho đúng 6 chiếc là gia6 = min(6 * A, B) và cho đúng 12 chiếc là gia12 = min(12 * A, 2 * B, C).",
            "Chia N thành phần nguyên q = N // 12 (mỗi phần 12 chiếc mua với giá gia12) và phần dư r = N % 12 (0 <= r <= 11).",
            "Với phần dư r, so sánh 4 phương án phủ đủ r chiếc: r*A (toàn lẻ), ((r + 5) // 6) * gia6 (chỉ vỉ 6), gia6 + max(0, r - 6) * A (1 vỉ 6 + lẻ), và gia12 (mua thêm 1 hộp 12); lấy min rồi cộng vào q * gia12.",
        ],
        "solution": (
            "# Tách phần bội 12 theo giá tối ưu gia12 rồi xét 4 phương án cho phần dư r < 12\n"
            "n, a, b, c = map(int, input().split())\n"
            "gia6 = min(6 * a, b)\n"
            "gia12 = min(12 * a, 2 * gia6, c)\n"
            "q = n // 12\n"
            "r = n % 12\n"
            "p1 = r * a\n"
            "p2 = ((r + 5) // 6) * gia6\n"
            "p3 = gia6 + (r - 6) * a if r >= 6 else gia6\n"
            "p4 = gia12 if r > 0 else 0\n"
            "print(q * gia12 + min(p1, p2, p3, p4))"
        ),
        "starterCode": (
            "n, a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 5 25 40", 1),
            ("19 4 20 35", 1),
            ("1 10 8 5", 1),
            ("12 3 20 50", 1),
            ("100 5 28 55", 2),
            ("1000000000000 1000 5000 9000", 2),
            ("999999999995 100 500 800", 2),
            ("1000000000000 1000000 1000000 1000000", 2),
            ("123456789011 7 40 85", 2),
            ("999999999997 50 200 450", 2),
        ],
    },

    # 23. TU094
    {
        "id": "TU094",
        "title": "Chia dãy gói hàng vào K xe có tải trọng tối đa nhỏ nhất",
        "filename": "CHIADOANTAIMIN.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Kho sách giáo khoa phường Hòa Khánh cần chuyển N kiện sách xếp sẵn theo thứ tự từ 1 "
            "đến N (kiện thứ i nặng a_i kilôgam) bằng đúng hoặc ít hơn K chiếc xe tải giống nhau. "
            "Mỗi xe chỉ được chở một đoạn các kiện hàng đứng liên tiếp nhau mà không được xáo trộn "
            "thứ tự. Để chọn loại xe có tải trọng nhỏ nhất mà vẫn chở hết hàng trong không quá K "
            "xe, hãy tìm giá trị nhỏ nhất của tổng khối lượng lớn nhất trên một chiếc xe."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương và số nguyên dương K (K <= N). Chia dãy thành tối đa K đoạn "
            "liên tiếp sao cho tổng lớn nhất trong các đoạn là nhỏ nhất có thể."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và K. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra một số nguyên duy nhất là tải trọng tối đa nhỏ nhất cần thiết.",
        "constraints": "1 <= K <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 500; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 3\n7 2 5 10 8",
                "explanation": (
                    "Chia thành 3 đoạn [7, 2, 5] (tổng 14), [10] (tổng 10) và [8] (tổng 8); đoạn lớn nhất là 14. "
                    "Không có cách chia nào làm giảm tổng đoạn lớn nhất xuống dưới 14 nên đáp án là 14."
                ),
            },
            {
                "input": "4 2\n1 2 3 4",
                "explanation": (
                    "Chia thành [1, 2, 3] (tổng 6) và [4] (tổng 4) đạt mức lớn nhất là 6. "
                    "Mọi cách chia 2 đoạn khác đều có ít nhất một đoạn >= 7 nên kết quả là 6."
                ),
            },
        ],
        "steps": [
            "Nhận xét đáp án M nằm trong đoạn [max(A), sum(A)] và có tính đơn điệu: nếu tải trọng M chia được <= K xe thì mọi M' > M cũng chia được.",
            "Thực hiện tìm kiếm nhị phân trên [lo, hi] với lo = max(A), hi = sum(A).",
            "Với mỗi giá trị thử mid, dùng phép gom tham lam đếm số xe ít nhất cần dùng khi mỗi xe chở tối đa mid; nếu số xe <= K thì hạ hi = mid, ngược lại nâng lo = mid + 1.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân theo tải trọng tối đa mid kết hợp kiểm tra tham lam O(N)\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "lo = max(a)\n"
            "hi = sum(a)\n"
            "while lo < hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    xe = 1\n"
            "    cur = 0\n"
            "    for x in a:\n"
            "        if cur + x <= mid:\n"
            "            cur += x\n"
            "        else:\n"
            "            xe += 1\n"
            "            cur = x\n"
            "    if xe <= k:\n"
            "        hi = mid\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "print(lo)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 3\n7 2 5 10 8", 1),
            ("4 2\n1 2 3 4", 1),
            ("5 5\n3 9 2 7 4", 1),
            ("4 1\n10 20 30 40", 1),
            ("500 20\n" + " ".join(str((i * 17) % 1000 + 1) for i in range(500)), 2),
            ("10000 100\n" + " ".join(["1000000000"] * 10000), 2),
            ("30000 500\n" + " ".join(str((i * 12345) % 1000000000 + 1) for i in range(30000)), 2),
            ("50000 25000\n" + " ".join(str((i % 10) * 100000000 + 5) for i in range(50000)), 2),
            ("80000 10\n" + " ".join(["500000000"] * 80000), 2),
            ("100000 1000\n" + " ".join(str((i % 1000) * 1000000 + 1) for i in range(100000)), 2),
        ],
    },

    # 24. TU095
    {
        "id": "TU095",
        "title": "Thuê hai loại xe chở N kiện hàng tiết kiệm nhất",
        "filename": "GHEPBAIXETIETKIEM.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Hợp tác xã nông sản xã Hòa Tiến cần thuê xe vận chuyển ít nhất N kiện hàng (có thể "
            "còn chỗ trống trên xe). Đơn vị vận tải có hai loại xe: xe lớn chở tối đa A kiện với "
            "giá P đồng/chuyến và xe nhỏ chở tối đa B kiện với giá Q đồng/chuyến (B < A <= 1 000). "
            "Hãy tìm tổng chi phí ít nhất để chở hết N kiện hàng và tổng số chuyến xe của phương án "
            "đó (nếu nhiều phương án cùng chi phí thấp nhất thì chọn phương án dùng ít chuyến xe hơn)."
        ),
        "requirement": (
            "Cho N, A, P, B, Q (1 <= B < A <= 1 000). Tìm cặp số nguyên không âm (x, y) sao cho "
            "x * A + y * B >= N với chi phí x * P + y * Q nhỏ nhất (hòa chọn x + y nhỏ nhất); in "
            "chi phí nhỏ nhất và tổng số chuyến x + y."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên dương N, A, P, B, Q cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là chi phí thấp nhất và tổng số chuyến xe.",
        "constraints": "1 <= N <= 10^12; 1 <= B < A <= 1 000; 1 <= P, Q <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 1 <= P, Q <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= P, Q <= 10^9.",
        ],
        "examples": [
            {
                "input": "25 10 30 6 19",
                "explanation": (
                    "Dùng 2 xe lớn (20 kiện, 60 đồng) và 1 xe nhỏ (6 kiện, 19 đồng) chở được 26 >= 25 kiện với tổng 79 đồng trong 3 chuyến. "
                    "Rẻ hơn dùng 3 xe lớn (90 đồng) hay 5 xe nhỏ (95 đồng), kết quả là 79 3."
                ),
            },
            {
                "input": "12 10 50 4 15",
                "explanation": (
                    "Thuê 3 xe nhỏ chở đúng 12 kiện chỉ mất 45 đồng (3 chuyến), rẻ hơn hẳn thuê 1 xe lớn 1 xe nhỏ (65 đồng). "
                    "Do đó phương án tốt nhất là 45 3."
                ),
            },
        ],
        "steps": [
            "Nhận xét nếu P * B <= Q * A (xe lớn rẻ hơn hoặc bằng xe nhỏ tính trên mỗi kiện) thì số chuyến xe nhỏ tối ưu y luôn nhỏ hơn A (vì A chuyến xe nhỏ chở A*B kiện có thể thay bằng B chuyến xe lớn rẻ hơn và ít chuyến hơn).",
            "Ngược lại nếu Q * A < P * B (xe nhỏ rẻ hơn trên mỗi kiện) thì số chuyến xe lớn tối ưu x luôn nhỏ hơn B.",
            "Chỉ cần duyệt biến ít hơn (y từ 0 đến A hoặc x từ 0 đến B, tối đa 1001 lần), tính phần xe còn lại bằng làm tròn lên ceil(max(0, N - ...) / ...) và cập nhật cặp (chi_phi, tong_chuyen) nhỏ nhất.",
        ],
        "solution": (
            "# Giới hạn số chuyến của loại xe kém hiệu quả hơn <= max(A, B) để giải trong O(A)\n"
            "n, a, p, b, q = map(int, input().split())\n"
            "best_cost = -1\n"
            "best_trips = -1\n"
            "if p * b <= q * a:\n"
            "    for y in range(a + 1):\n"
            "        rem = n - y * b\n"
            "        x = (rem + a - 1) // a if rem > 0 else 0\n"
            "        cost = x * p + y * q\n"
            "        trips = x + y\n"
            "        if best_cost == -1 or cost < best_cost or (cost == best_cost and trips < best_trips):\n"
            "            best_cost = cost\n"
            "            best_trips = trips\n"
            "else:\n"
            "    for x in range(b + 1):\n"
            "        rem = n - x * a\n"
            "        y = (rem + b - 1) // b if rem > 0 else 0\n"
            "        cost = x * p + y * q\n"
            "        trips = x + y\n"
            "        if best_cost == -1 or cost < best_cost or (cost == best_cost and trips < best_trips):\n"
            "            best_cost = cost\n"
            "            best_trips = trips\n"
            "print(best_cost, best_trips)"
        ),
        "starterCode": (
            "n, a, p, b, q = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("25 10 30 6 19", 1),
            ("12 10 50 4 15", 1),
            ("1 10 20 5 12", 1),
            ("100 15 45 10 30", 1),
            ("10000 100 250 37 95", 2),
            ("1000000000000 1000 999999999 999 999999998", 2),
            ("1000000000000 500 1000 300 599", 2),
            ("987654321012 777 500000 444 300000", 2),
            ("999999999999 1000 1000000000 1 1000000", 2),
            ("555555555555 250 123456 175 86420", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM THUC-TE (8 bài: TT088 - TT095)
    # ------------------------------------------------------------------

    # 25. TT088
    {
        "id": "TT088",
        "title": "Tính cước bãi giữ xe tự động theo block 30 phút",
        "filename": "TINHCUOCGUIXE.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Bãi giữ xe thông minh tại công viên Biển Đông phường An Hải áp dụng bảng cước như sau: "
            "trong 2 giờ đầu tiên (từ 1 đến 120 phút), khách chỉ trả trọn gói P1 nghìn đồng; kể từ "
            "phút thứ 121 trở đi, mỗi block 30 phút tiếp theo (nếu lẻ phút vẫn tính tròn 1 block) "
            "được cộng thêm P2 nghìn đồng. Xe của gia đình Bảo Nam gửi trong bãi đúng T phút. Tổng "
            "số tiền gửi xe (nghìn đồng) gia đình cần thanh toán là bao nhiêu?"
        ),
        "requirement": (
            "Cho thời gian gửi T phút và hai mức phí P1, P2. Nếu T <= 120 thì phí là P1; nếu T > 120 "
            "thì cộng thêm ceil((T - 120) / 30) * P2."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương T, P1, P2 cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng tiền gửi xe (nghìn đồng).",
        "constraints": "1 <= T <= 10^5; 1 <= P1, P2 <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T <= 600.",
            "Subtest 2 (60%): 1 <= T <= 10^5.",
        ],
        "examples": [
            {
                "input": "155 10 3",
                "explanation": (
                    "Hai giờ đầu (120 phút) hết 10 nghìn đồng; phần vượt quá là 155 - 120 = 35 phút được tính thành 2 block 30 phút. "
                    "Tiền phụ trội là 2 × 3 = 6 nghìn nên tổng cộng là 16 nghìn đồng."
                ),
            },
            {
                "input": "90 12 4",
                "explanation": (
                    "Thời gian gửi 90 phút chưa vượt quá 120 phút đầu tiên nên chỉ trả mức trọn gói 12 nghìn đồng."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương T, P1, P2.",
            "Nếu T <= 120 thì tổng tiền bằng đúng P1.",
            "Nếu T > 120 thì tính số block phụ trội = (T - 120 + 29) // 30 rồi cộng block * P2 vào P1.",
        ],
        "solution": (
            "# Áp dụng công thức làm tròn lên cho phần phút vượt quá 120 phút đầu\n"
            "t, p1, p2 = map(int, input().split())\n"
            "if t <= 120:\n"
            "    print(p1)\n"
            "else:\n"
            "    them = (t - 120 + 29) // 30\n"
            "    print(p1 + them * p2)"
        ),
        "starterCode": (
            "t, p1, p2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("155 10 3", 1),
            ("90 12 4", 1),
            ("120 15 5", 1),
            ("121 15 5", 1),
            ("150 10 3", 2),
            ("1440 20 5", 2),
            ("10000 50 10", 2),
            ("99999 1000 1000", 2),
            ("100000 500 250", 2),
            ("1 1000 1000", 2),
        ],
    },

    # 26. TT089
    {
        "id": "TT089",
        "title": "Tích tem hóa đơn đổi vở thưởng và số tem còn dư",
        "filename": "QUYDOITEMVO.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Nhà sách gần Trường Tiểu học Huỳnh Ngọc Huệ triển khai chương trình khuyến học đầu "
            "học kỳ: khi khách thanh toán hóa đơn trị giá S nghìn đồng, cứ mỗi K nghìn đồng trọn "
            "vẹn sẽ nhận được 1 con tem tích điểm (phần tiền lẻ nhỏ hơn K không được tính tem). "
            "Sau đó cứ gom đủ M con tem sẽ đổi lấy ngay 1 quyển vở ô li thưởng, số tem chưa đủ M "
            "được giữ lại cho lần sau. Với hóa đơn S nghìn đồng, bạn nhỏ sẽ đổi được bao nhiêu "
            "quyển vở thưởng và giữ lại mấy con tem dư?"
        ),
        "requirement": (
            "Cho S, K, M. Tính tổng số tem = S // K, rồi tính số vở đổi được = tem // M và số tem "
            "còn dư = tem % M."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương S, K, M cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số quyển vở đổi được và số tem còn dư.",
        "constraints": "1 <= S <= 10^6; 1 <= K <= 1 000; 2 <= M <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 10 000.",
            "Subtest 2 (60%): 1 <= S <= 10^6.",
        ],
        "examples": [
            {
                "input": "265 20 4",
                "explanation": (
                    "Hóa đơn 265 nghìn chia cho mỗi mốc 20 nghìn nhận được 265 // 20 = 13 con tem. "
                    "Với 4 tem đổi 1 quyển vở, 13 tem đổi được 3 quyển vở và còn dư 1 con tem, in 3 1."
                ),
            },
            {
                "input": "150 25 3",
                "explanation": (
                    "Tổng số tem tích được là 150 // 25 = 6 con tem. "
                    "Đổi 6 tem theo mức 3 tem/quyển thu được đúng 2 quyển vở và dư 0 tem, kết quả là 2 0."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương S, K, M.",
            "Tính số tem tích được bằng phép chia nguyên tem = S // K.",
            "Tính số vở đổi được vo = tem // M và số tem còn dư du = tem % M rồi in ra.",
        ],
        "solution": (
            "# Chia nguyên hai bước để tìm số tem, số vở đổi được và số tem dư\n"
            "s, k, m = map(int, input().split())\n"
            "tem = s // k\n"
            "print(tem // m, tem % m)"
        ),
        "starterCode": (
            "s, k, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("265 20 4", 1),
            ("150 25 3", 1),
            ("19 20 5", 1),
            ("100 10 15", 1),
            ("50000 35 7", 2),
            ("1000000 1 100", 2),
            ("999999 999 99", 2),
            ("750000 1000 2", 2),
            ("123456 78 9", 2),
            ("1000000 333 17", 2),
        ],
    },

    # 27. TT090
    {
        "id": "TT090",
        "title": "Tính hóa đơn tiền điện sinh hoạt bốn bậc thang",
        "filename": "TINHTIENDIEN4BAC.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Hợp tác xã điện lực xã Hòa Vang áp dụng biểu giá 4 bậc cho điện sinh hoạt hàng tháng: "
            "50 kWh đầu tiên tính giá g1 đồng/kWh; 50 kWh tiếp theo (từ kWh thứ 51 đến 100) tính giá "
            "g2 đồng/kWh; 100 kWh kế tiếp (từ kWh thứ 101 đến 200) tính giá g3 đồng/kWh; toàn bộ sản "
            "lượng từ kWh thứ 201 trở đi tính giá g4 đồng/kWh. Tháng vừa rồi gia đình bác Ba dùng "
            "hết E kWh điện. Hãy tính chính xác tổng tiền điện (đồng) gia đình bác phải đóng."
        ),
        "requirement": (
            "Cho lượng điện tiêu thụ E (kWh) và bốn đơn giá g1, g2, g3, g4 cho các ngưỡng 0..50, "
            "51..100, 101..200 và > 200. Tính tổng tiền điện phải trả."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên không âm E. Dòng thứ hai chứa bốn số nguyên dương g1, g2, g3, g4.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng tiền điện phải trả.",
        "constraints": "0 <= E <= 10^5; 1 000 <= g1 < g2 < g3 < g4 <= 10 000.",
        "subtests": [
            "Subtest 1 (40%): 0 <= E <= 500.",
            "Subtest 2 (60%): 0 <= E <= 10^5.",
        ],
        "examples": [
            {
                "input": "120\n1800 2000 2500 3000",
                "explanation": (
                    "Gồm 50 kWh bậc 1 (90000 đồng), 50 kWh bậc 2 (100000 đồng) và 20 kWh bậc 3 (50000 đồng). "
                    "Tổng số tiền là 90000 + 100000 + 50000 = 240000 đồng."
                ),
            },
            {
                "input": "250\n1500 1800 2200 2800",
                "explanation": (
                    "Bốn bậc tiêu thụ lần lượt là 50×1500 = 75000, 50×1800 = 90000, 100×2200 = 220000 và 50×2800 = 140000. "
                    "Cộng cả bốn bậc cho tổng 525000 đồng."
                ),
            },
        ],
        "steps": [
            "Đọc E và bốn đơn giá g1, g2, g3, g4.",
            "Tính lượng điện tiêu thụ ở từng bậc: b1 = min(E, 50), b2 = min(max(E - 50, 0), 50), b3 = min(max(E - 100, 0), 100), b4 = max(E - 200, 0).",
            "Nhân từng bậc với đơn giá tương ứng rồi cộng lại để ra tổng tiền điện.",
        ],
        "solution": (
            "# Tách sản lượng điện vào đúng 4 bậc thang rồi nhân đơn giá tương ứng\n"
            "e = int(input())\n"
            "g1, g2, g3, g4 = map(int, input().split())\n"
            "b1 = min(e, 50)\n"
            "b2 = min(max(e - 50, 0), 50)\n"
            "b3 = min(max(e - 100, 0), 100)\n"
            "b4 = max(e - 200, 0)\n"
            "print(b1 * g1 + b2 * g2 + b3 * g3 + b4 * g4)"
        ),
        "starterCode": (
            "e = int(input())\n"
            "g1, g2, g3, g4 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("120\n1800 2000 2500 3000", 1),
            ("250\n1500 1800 2200 2800", 1),
            ("0\n1800 2000 2500 3000", 1),
            ("50\n1800 2000 2500 3000", 1),
            ("100\n1700 1900 2400 2900", 2),
            ("200\n1700 1900 2400 2900", 2),
            ("201\n1700 1900 2400 2900", 2),
            ("1000\n1800 2100 2600 3200", 2),
            ("50000\n2000 3000 4000 5000", 2),
            ("100000\n7000 8000 9000 10000", 2),
        ],
    },

    # 28. TT091
    {
        "id": "TT091",
        "title": "Khuyến mãi mua A tặng B và số hộp thực sự mang về",
        "filename": "MUAATANG_B.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Siêu thị tại phường Cẩm Lệ mở chương trình ưu đãi cho sữa tươi học đường: mỗi khi "
            "khách mua đủ A hộp sữa (với đơn giá P nghìn đồng/hộp) sẽ được tặng miễn phí ngay B "
            "hộp sữa cùng loại. Ban phụ huynh lớp 5A cần mang về ít nhất N hộp sữa cho buổi dã "
            "ngoại với chi phí mua ít nhất có thể (lưu ý nếu trả tiền đủ A hộp cuối thì vẫn nhận "
            "trọn bộ B hộp tặng miễn phí nên tổng hộp mang về có thể lớn hơn N). Hãy tính số tiền "
            "ít nhất phải trả và tổng số hộp sữa mang về."
        ),
        "requirement": (
            "Cho N, A, B, P. Cứ mua A hộp trả tiền thì được tặng thêm B hộp miễn phí (giá P mỗi hộp "
            "mua). Tìm số tiền ít nhất để có ít nhất N hộp sữa và tổng số hộp thực nhận ứng với số "
            "hộp mua tối thiểu đó."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương N, A, B, P cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số tiền ít nhất phải trả và tổng số hộp sữa mang về.",
        "constraints": "1 <= N <= 10^6; 1 <= A, B <= 100; 1 <= P <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "14 3 2 10",
                "explanation": (
                    "Mỗi gói trọn gồm 3 mua + 2 tặng = 5 hộp; 2 gói trọn được 10 hộp (trả tiền 6 hộp). "
                    "Còn thiếu 4 hộp: chỉ cần trả tiền thêm 3 hộp nữa là đủ 1 bộ nên được tặng thêm 2 hộp, tổng trả 9 hộp = 90 nghìn và mang về 15 hộp, in 90 15."
                ),
            },
            {
                "input": "12 3 2 10",
                "explanation": (
                    "Hai gói trọn mang về 10 hộp (trả 6 hộp), còn thiếu 2 hộp nhỏ hơn A = 3 nên chỉ mua lẻ thêm 2 hộp (không kích hoạt quà tặng). "
                    "Tổng trả tiền 8 hộp = 80 nghìn và mang về đúng 12 hộp, kết quả là 80 12."
                ),
            },
        ],
        "steps": [
            "Mỗi bộ trọn vẹn gồm (A + B) hộp cần trả tiền đúng A hộp; tính số bộ trọn vẹn q = N // (A + B) và phần thiếu r = N % (A + B).",
            "Nếu r >= A thì mua thêm đúng A hộp sẽ được tặng luôn B hộp (đủ vượt r), tức tăng số bộ trọn lên q + 1 và không mua lẻ; ngược lại mua lẻ thêm r hộp.",
            "Tính tổng số hộp phải trả tiền mua = q_full * A + le, suy ra tiền = mua * P và tổng hộp mang về = q_full * (A + B) + le.",
        ],
        "solution": (
            "# Xác định số bộ (A + B) trọn vẹn và xử lý phần dư r >= A hay r < A\n"
            "n, a, b, p = map(int, input().split())\n"
            "bo = a + b\n"
            "q = n // bo\n"
            "r = n % bo\n"
            "if r >= a:\n"
            "    mua = (q + 1) * a\n"
            "    mang_ve = (q + 1) * bo\n"
            "else:\n"
            "    mua = q * a + r\n"
            "    mang_ve = q * bo + r\n"
            "print(mua * p, mang_ve)"
        ),
        "starterCode": (
            "n, a, b, p = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("14 3 2 10", 1),
            ("12 3 2 10", 1),
            ("5 5 5 10", 1),
            ("1 4 2 8", 1),
            ("100 7 3 15", 2),
            ("10000 10 5 20", 2),
            ("999999 3 1 1000", 2),
            ("1000000 100 100 1000", 2),
            ("500000 1 100 50", 2),
            ("777777 17 8 33", 2),
        ],
    },

    # 29. TT092
    {
        "id": "TT092",
        "title": "Mua nước trái cây đổi vỏ liên tiếp và số vỏ dư",
        "filename": "DOIVOCHAI_DU.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Cửa hàng nước ép trái cây ở phường Ngũ Hành Sơn bán mỗi chai giá P nghìn đồng. "
            "Nhằm khuyến khích thu gom chai tái chế, cửa hàng quy định cứ mang đúng K vỏ chai "
            "rỗng quay lại sẽ được đổi lấy 1 chai nước mới hoàn toàn miễn phí (chai đổi về sau "
            "khi uống xong vẫn tiếp tục dùng vỏ để gom đổi tiếp). Với số tiền S nghìn đồng ban "
            "đầu, cả nhóm bạn uống được tối đa bao nhiêu chai và cuối cùng còn dư lại mấy vỏ chai?"
        ),
        "requirement": (
            "Cho ngân sách S, giá mỗi chai P và tỷ lệ đổi K vỏ lấy 1 chai mới (K >= 2). Tính tổng "
            "số chai tối đa uống được và số vỏ chai còn dư lại sau khi không thể đổi thêm nữa."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương S, P, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng số chai uống được và số vỏ chai còn dư.",
        "constraints": "1 <= P <= S <= 10^6; 2 <= K <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 10 000.",
            "Subtest 2 (60%): 1 <= S <= 10^6.",
        ],
        "examples": [
            {
                "input": "50 5 3",
                "explanation": (
                    "Với 50 nghìn mua được 10 chai (có 10 vỏ); đổi 9 vỏ lấy 3 chai mới (còn 1 + 3 = 4 vỏ); "
                    "đổi 3 vỏ lấy 1 chai mới (còn 1 + 1 = 2 vỏ). Tổng cộng uống 14 chai và dư 2 vỏ, in 14 2."
                ),
            },
            {
                "input": "40 8 4",
                "explanation": (
                    "Mua ban đầu được 5 chai (5 vỏ), đổi 4 vỏ lấy 1 chai mới nên còn 1 + 1 = 2 vỏ không đủ đổi tiếp. "
                    "Tổng số chai là 6 và còn dư 2 vỏ, kết quả là 6 2."
                ),
            },
        ],
        "steps": [
            "Tính số chai mua ban đầu mua = S // P, đặt tổng số chai tong = mua và số vỏ hiện có vo = mua.",
            "Lặp chừng nào vo >= K: tính số chai đổi được doi = vo // K, cộng doi vào tong và cập nhật vo = (vo % K) + doi.",
            "Khi vo < K không đổi được nữa, in ra tong và vo.",
        ],
        "solution": (
            "# Mua số chai ban đầu bằng S // P rồi lặp đổi K vỏ lấy 1 chai cho đến khi vo < K\n"
            "s, p, k = map(int, input().split())\n"
            "tong = s // p\n"
            "vo = tong\n"
            "while vo >= k:\n"
            "    doi = vo // k\n"
            "    tong += doi\n"
            "    vo = (vo % k) + doi\n"
            "print(tong, vo)"
        ),
        "starterCode": (
            "s, p, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("50 5 3", 1),
            ("40 8 4", 1),
            ("10 10 2", 1),
            ("100 10 2", 1),
            ("10000 7 5", 2),
            ("1000000 1 2", 2),
            ("1000000 3 100", 2),
            ("999999 13 7", 2),
            ("500000 500000 2", 2),
            ("888888 11 4", 2),
        ],
    },

    # 30. TT093
    {
        "id": "TT093",
        "title": "Ngày đủ tiền mua bộ lắp ráp robot theo lịch tiết kiệm tuần",
        "filename": "NGAYDUMUAROBOT.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Quốc Bảo đặt mục tiêu tiết kiệm đủ G đồng để mua một bộ lắp ráp robot thông minh. "
            "Cậu bắt đầu bỏ ống heo từ ngày Thứ Hai (ngày thứ 1): mỗi ngày trong tuần (Thứ Hai đến "
            "Thứ Sáu) cậu tiết kiệm được A đồng, còn mỗi ngày cuối tuần (Thứ Bảy và Chủ Nhật) cậu "
            "phụ giúp việc nhà nên tiết kiệm được B đồng. Với giá trị G có thể lên tới 10^12, hỏi "
            "đến đúng ngày thứ mấy thì tổng tiền trong ống heo của Quốc Bảo đạt ít nhất G đồng?"
        ),
        "requirement": (
            "Cho G, A, B. Lặp theo chu kỳ tuần 7 ngày: 5 ngày đầu mỗi ngày cộng A, 2 ngày cuối tuần "
            "mỗi ngày cộng B. Tìm ngày đầu tiên tổng tiền tích lũy >= G."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương G, A, B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số thứ tự ngày đầu tiên đủ tiền mua bộ robot.",
        "constraints": "1 <= G <= 10^12; 1 <= A, B <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= G <= 10^5; 1 <= A, B <= 1 000.",
            "Subtest 2 (60%): 1 <= G <= 10^12; 1 <= A, B <= 10^9.",
        ],
        "examples": [
            {
                "input": "100 10 20",
                "explanation": (
                    "Một tuần trọn vẹn tiết kiệm được 5×10 + 2×20 = 90 đồng (hết ngày thứ 7). "
                    "Sang Thứ Hai tuần sau (ngày thứ 8) bỏ thêm 10 đồng đạt đúng 100 đồng nên đáp án là 8."
                ),
            },
            {
                "input": "75 10 20",
                "explanation": (
                    "Hết Thứ Sáu (ngày 5) có 50 đồng; ngày Thứ Bảy (ngày 6) bỏ thêm 20 thành 70 đồng; "
                    "ngày Chủ Nhật (ngày 7) bỏ thêm 20 thành 90 >= 75 nên đạt mục tiêu vào ngày thứ 7."
                ),
            },
        ],
        "steps": [
            "Tính tổng số tiền tiết kiệm được trong một tuần trọn vẹn 7 ngày là tuan = 5 * A + 2 * B.",
            "Nhảy tắt qua số tuần trọn vẹn trước khi chạm đích: so_tuan = (G - 1) // tuan, cập nhật ngay = so_tuan * 7 và so_tien = so_tuan * tuan.",
            "Mô phỏng nốt tối đa 7 ngày còn lại trong tuần cuối (ngày 1..5 cộng A, ngày 6..7 cộng B) cho tới khi so_tien >= G.",
        ],
        "solution": (
            "# Nhảy tắt số tuần trọn vẹn bằng phép chia rồi mô phỏng tối đa 7 ngày cuối\n"
            "g, a, b = map(int, input().split())\n"
            "tuan = 5 * a + 2 * b\n"
            "so_tuan = (g - 1) // tuan\n"
            "ngay = so_tuan * 7\n"
            "tien = so_tuan * tuan\n"
            "for d in range(1, 8):\n"
            "    ngay += 1\n"
            "    if d <= 5:\n"
            "        tien += a\n"
            "    else:\n"
            "        tien += b\n"
            "    if tien >= g:\n"
            "        print(ngay)\n"
            "        break"
        ),
        "starterCode": (
            "g, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100 10 20", 1),
            ("75 10 20", 1),
            ("5 10 20", 1),
            ("90 10 20", 1),
            ("100000 15 30", 2),
            ("1000000000000 1 1", 2),
            ("1000000000000 1000000000 1000000000", 2),
            ("999999999999 7 19", 2),
            ("123456789012 50000 120000", 2),
            ("700000000000 100000 250000", 2),
        ],
    },

    # 31. TT094
    {
        "id": "TT094",
        "title": "Đóng gói vừa khít N sản phẩm vào hai cỡ thùng dùng ít thùng nhất",
        "filename": "DONGGOIVUAKHIT.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Xưởng bánh đặc sản ở phường Liên Chiểu cần đóng gói chính xác N chiếc bánh vào các "
            "thùng cỡ lớn (mỗi thùng chứa đúng A chiếc) và thùng cỡ vừa (mỗi thùng chứa đúng B chiếc, "
            "với B < A) sao cho mọi thùng đều đầy kín và không thừa hay thiếu chiếc nào. Trong các "
            "cách đóng khít, xưởng muốn dùng tổng số thùng (x + y) ít nhất. Hãy tìm số thùng lớn x "
            "và số thùng vừa y cần dùng; nếu không tồn tại cách đóng khít nào thì in 0 0."
        ),
        "requirement": (
            "Cho N, A, B (1 <= B < A <= 10^5). Tìm cặp số nguyên không âm (x, y) thỏa mãn "
            "A * x + B * y = N sao cho x + y nhỏ nhất (tương đương y nhỏ nhất); nếu vô nghiệm in 0 0."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương N, A, B cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số thùng lớn x và số thùng vừa y (hoặc 0 0 nếu vô nghiệm).",
        "constraints": "1 <= N <= 10^12; 1 <= B < A <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 1 <= B < A <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= B < A <= 10^5.",
        ],
        "examples": [
            {
                "input": "29 7 4",
                "explanation": (
                    "Thử số thùng vừa nhỏ nhất: y = 0 (29 không chia hết 7), y = 1 (25 không chia hết 7), y = 2 (21 chia hết 7 được x = 3). "
                    "Vậy cần 3 thùng lớn và 2 thùng vừa (3×7 + 2×4 = 29), tổng ít nhất là 5 thùng, in 3 2."
                ),
            },
            {
                "input": "20 6 4",
                "explanation": (
                    "Với y = 0 còn 20 không chia hết 6, y = 1 còn 16 không chia hết 6, y = 2 còn 12 chia hết 6 được x = 2. "
                    "Phương án ít thùng nhất là 2 thùng lớn và 2 thùng vừa, kết quả là 2 2."
                ),
            },
        ],
        "steps": [
            "Vì B < A nên giảm tổng số thùng x + y tương đương với chọn số thùng vừa y nhỏ nhất sao cho N - B * y >= 0 và chia hết cho A.",
            "Nhận xét nếu có nghiệm thì nghiệm với y nhỏ nhất luôn thỏa 0 <= y < A (nếu y >= A thì có thể đổi A thùng vừa thành B thùng lớn để giảm tổng số thùng).",
            "Duyệt y từ 0 đến min(A - 1, N // B): hễ gặp (N - B * y) % A == 0 thì in x = (N - B * y) // A cùng y và dừng ngay; nếu hết vòng lặp không thấy thì in 0 0.",
        ],
        "solution": (
            "# Duyệt số thùng nhỏ y trong [0, A - 1] tìm nghiệm đầu tiên để x + y nhỏ nhất\n"
            "n, a, b = map(int, input().split())\n"
            "gioi = a - 1\n"
            "max_y = n // b\n"
            "if max_y < gioi:\n"
            "    gioi = max_y\n"
            "tim_thay = False\n"
            "for y in range(gioi + 1):\n"
            "    rem = n - b * y\n"
            "    if rem % a == 0:\n"
            "        print(rem // a, y)\n"
            "        tim_thay = True\n"
            "        break\n"
            "if not tim_thay:\n"
            "    print(0, 0)"
        ),
        "starterCode": (
            "n, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("29 7 4", 1),
            ("20 6 4", 1),
            ("11 6 4", 1),
            ("24 8 3", 1),
            ("100000 97 53", 2),
            ("1000000000000 100000 99999", 2),
            ("999999999999 100000 99998", 2),
            ("987654321012 12345 6789", 2),
            ("1000000000000 99991 12345", 2),
            ("500000000001 100000 50000", 2),
        ],
    },

    # 32. TT095
    {
        "id": "TT095",
        "title": "Tính cước vận tải hàng hóa khối lượng lớn theo 3 khung ưu đãi",
        "filename": "CUOCVANTAILON.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Cảng vận tải Đà Nẵng áp dụng chính sách giảm cước lũy thoái cho các lô hàng nặng W "
            "kilôgam vận chuyển trên quãng đường D kilômét: 1 000 kilôgam đầu tiên tính đơn giá "
            "C1 đồng/kg/km; 9 000 kilôgam tiếp theo (từ kilôgam 1 001 đến 10 000) tính đơn giá C2 "
            "đồng/kg/km; toàn bộ phần khối lượng vượt trên 10 000 kilôgam tính đơn giá ưu đãi C3 "
            "đồng/kg/km. Với lô hàng quy mô lớn lên tới 10^12 kilôgam, hãy tính tổng tiền cước."
        ),
        "requirement": (
            "Cho khối lượng W (kg), quãng đường D (km) và ba đơn giá C1, C2, C3 (đồng/kg/km) cho "
            "3 khung: 1..1000 kg, 1001..10000 kg và > 10000 kg. Tính tổng tiền cước vận chuyển."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương W và D. Dòng thứ hai chứa ba số nguyên dương C1, C2, C3.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng cước vận chuyển (đồng).",
        "constraints": "1 <= W <= 10^12; 1 <= D <= 10^6; 1 <= C3 < C2 < C1 <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= W <= 20 000; 1 <= D <= 1 000.",
            "Subtest 2 (60%): 1 <= W <= 10^12; 1 <= D <= 10^6.",
        ],
        "examples": [
            {
                "input": "12000 10\n50 40 30",
                "explanation": (
                    "Gồm 1000 kg khung 1 (50000 đ/km), 9000 kg khung 2 (360000 đ/km) và 2000 kg khung 3 (60000 đ/km). "
                    "Mỗi km hết 470000 đồng nên đi 10 km có tổng cước 4700000 đồng."
                ),
            },
            {
                "input": "2500 5\n60 45 30",
                "explanation": (
                    "Gồm 1000 kg ở khung 1 (60000 đ/km) và 1500 kg ở khung 2 (67500 đ/km), tổng 127500 đ/km. "
                    "Nhân với quãng đường 5 km thu được 637500 đồng."
                ),
            },
        ],
        "steps": [
            "Đọc W, D và ba mức đơn giá C1, C2, C3.",
            "Tách W vào 3 khung: k1 = min(W, 1000), k2 = min(max(W - 1000, 0), 9000) và k3 = max(W - 10000, 0).",
            "Tính chi phí trên 1 km là (k1 * C1 + k2 * C2 + k3 * C3) rồi nhân với quãng đường D để ra tổng cước.",
        ],
        "solution": (
            "# Phân tách khối lượng W vào 3 khung ưu đãi rồi nhân quãng đường D trong O(1)\n"
            "w, d = map(int, input().split())\n"
            "c1, c2, c3 = map(int, input().split())\n"
            "k1 = min(w, 1000)\n"
            "k2 = min(max(w - 1000, 0), 9000)\n"
            "k3 = max(w - 10000, 0)\n"
            "print((k1 * c1 + k2 * c2 + k3 * c3) * d)"
        ),
        "starterCode": (
            "w, d = map(int, input().split())\n"
            "c1, c2, c3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12000 10\n50 40 30", 1),
            ("2500 5\n60 45 30", 1),
            ("800 20\n100 80 50", 1),
            ("10000 2\n30 20 10", 1),
            ("10001 100\n90 60 30", 2),
            ("1000000 500\n100 80 60", 2),
            ("1000000000 10000\n500 300 100", 2),
            ("1000000000000 1000000\n1000 500 100", 2),
            ("987654321012 123456\n800 400 200", 2),
            ("500000000000 999999\n300 200 100", 2),
        ],
    },
]
