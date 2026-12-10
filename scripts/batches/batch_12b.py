# -*- coding: utf-8 -*-
"""
Đợt 12b: 28 bài gốc mới cho ngân hàng Tin học trẻ Bảng A (Python)
Gồm 4 chuyên đề (7 bài/chuyên đề):
- day-so: DS067..DS073
- chu-ky: CK067..CK073
- thoi-gian: TG067..TG073
- dem-to-hop: DT067..DT073
"""


def _ck071_case(n, p, pattern, break_pos=None, break_val=None):
    vals = [pattern[i % p] for i in range(n)]
    if break_pos is not None:
        vals[break_pos] = break_val
    return f"{n} {p}\n" + " ".join(str(x) for x in vals)


def _tg070_case(pairs):
    lines = [str(len(pairs))] + [f"{h} {m}" for h, m in pairs]
    return "\n".join(lines)


def _tg070_gen(n, h_start, h_step, m_start, m_step, extra=None):
    pairs = [((h_start + i * h_step) % 24, (m_start + i * m_step) % 60) for i in range(n)]
    if extra:
        for idx, hm in extra:
            pairs[idx] = hm
    return _tg070_case(pairs)


def _dt069_grid(m, n, blocked):
    bset = set(blocked)
    rows = [f"{m} {n}"]
    for i in range(m):
        rows.append(" ".join("1" if (i, j) in bset else "0" for j in range(n)))
    return "\n".join(rows)


def _dt070_arith(n, start, step):
    return f"{n}\n" + " ".join(str(start + i * step) for i in range(n))


def _dt070_cyc(n, pat):
    k = len(pat)
    return f"{n}\n" + " ".join(str(pat[i % k]) for i in range(n))


PROBLEMS = [
    # =========================================================================
    # NHÓM 1: DÃY SỐ (DS067 .. DS073)
    # =========================================================================
    # 1. DS067
    {
        "id": "DS067",
        "title": "Tổng tích ba số nguyên dương liên tiếp",
        "filename": "TONGTICH3SO.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng thứ tư tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo tổ chức "
            "trò chơi ghép khối lập phương theo quy luật tăng dần. Tầng thứ nhất cần 1*2*3 khối gỗ nhỏ, "
            "tầng thứ hai cần 2*3*4 khối, tầng thứ ba cần 3*4*5 khối và cứ tiếp tục cho tới tầng thứ N. "
            "Bạn Minh Khôi phụ trách kiểm đếm toàn bộ khối gỗ mang ra sân để cả lớp xếp mô hình. "
            "Khi số tầng N tăng lên hàng nghìn, Minh Khôi cần tính nhanh tổng số khối gỗ cần chuẩn bị."
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính tổng S = 1*2*3 + 2*3*4 + ... + N*(N+1)*(N+2)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là giá trị tổng S.",
        "constraints": "1 <= N <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "2",
                "explanation": (
                    "Với N = 2, tổng gồm hai số hạng là 1*2*3 = 6 và 2*3*4 = 24. "
                    "Cộng hai giá trị này ta nhận được 6 + 24 = 30."
                ),
            },
            {
                "input": "3",
                "explanation": (
                    "Với N = 3, ba số hạng lần lượt là 1*2*3 = 6, 2*3*4 = 24 và 3*4*5 = 60. "
                    "Tổng của ba số hạng này bằng 6 + 24 + 60 = 90."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N từ đầu vào và khởi tạo biến tổng tong = 0.",
            "Dùng vòng lặp cho k chạy từ 1 đến N, ở mỗi bước tính tích tich = k * (k + 1) * (k + 2).",
            "Cộng dồn tich vào biến tong sau mỗi lượt lặp.",
            "Kết thúc vòng lặp, in giá trị tong ra màn hình.",
        ],
        "solution": (
            "# Duyệt k từ 1 đến N và cộng dồn tích ba số liên tiếp k*(k+1)*(k+2)\n"
            "n = int(input())\n"
            "tong = 0\n"
            "for k in range(1, n + 1):\n"
            "    tich = k * (k + 1) * (k + 2)\n"
            "    tong += tich\n"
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
            ("100", 1),
            ("101", 2),
            ("500", 2),
            ("1234", 2),
            ("5000", 2),
            ("9999", 2),
            ("10000", 2),
        ],
    },
    # 2. DS068
    {
        "id": "DS068",
        "title": "Tổng bội của 3 và tổng bội của 7",
        "filename": "TONGBOI3VA7.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu ở câu lạc bộ Toán vui của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, "
            "thầy giáo phát cho hai đội một bộ thẻ đánh số từ 1 đến N. Đội Xanh có nhiệm vụ gom toàn bộ "
            "các thẻ mang số chia hết cho 3 rồi cộng điểm trên thẻ lại. Đội Cam làm việc tương tự với "
            "tất cả những thẻ chia hết cho 7 không vượt quá N. Bạn Gia Hân làm trọng tài muốn biết ngay "
            "tổng điểm của đội Xanh và tổng điểm của đội Cam để công bố kết quả thật công bằng."
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính hai giá trị: tổng các bội nguyên dương của 3 không vượt quá N "
            "và tổng các bội nguyên dương của 7 không vượt quá N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "In ra hai số nguyên cách nhau một dấu cách lần lượt là tổng các bội của 3 "
            "và tổng các bội của 7 không vượt quá N."
        ),
        "constraints": "7 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 7 <= N <= 1 000.",
            "Subtest 2 (60%): 7 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Trong phạm vi từ 1 đến 10, các bội của 3 gồm 3, 6, 9 có tổng bằng 18. "
                    "Trong cùng phạm vi đó chỉ có một bội của 7 là 7, nên hai giá trị cần tìm là 18 và 7."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Từ 1 đến 15 có năm bội của 3 là 3, 6, 9, 12, 15 với tổng bằng 45. "
                    "Các bội của 7 không vượt quá 15 gồm 7 và 14, có tổng bằng 21."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N.",
            "Tính số lượng bội của 3 là so3 = N // 3, bội lớn nhất là cuoi3 = so3 * 3, rồi tính tổng tong3 = (3 + cuoi3) * so3 // 2.",
            "Tương tự tính số lượng bội của 7 là so7 = N // 7, bội lớn nhất là cuoi7 = so7 * 7 và tong7 = (7 + cuoi7) * so7 // 2.",
            "In hai tổng thu được trên cùng một dòng cách nhau một dấu cách.",
        ],
        "solution": (
            "# Tính riêng tổng bội của 3 và bội của 7 theo công thức (đầu + cuối) * số số hạng // 2\n"
            "n = int(input())\n"
            "so3 = n // 3\n"
            "cuoi3 = so3 * 3\n"
            "tong3 = (3 + cuoi3) * so3 // 2\n"
            "so7 = n // 7\n"
            "cuoi7 = so7 * 7\n"
            "tong7 = (7 + cuoi7) * so7 // 2\n"
            "print(tong3, tong7)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7", 1),
            ("10", 1),
            ("21", 1),
            ("1000", 1),
            ("1001", 2),
            ("2100", 2),
            ("12345", 2),
            ("50000", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },
    # 3. DS069
    {
        "id": "DS069",
        "title": "Tổng dãy bậc thang số chính phương",
        "filename": "DAYBACTHANGCP.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi trải nghiệm STEM tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "bạn Hoàng Nam xếp các viên gạch vuông đánh số theo từng bậc cầu thang. "
            "Bậc thứ nhất có 1 viên ghi số 1, bậc thứ hai có 2 viên ghi số 4, bậc thứ ba có "
            "3 viên ghi số 9 và tổng quát bậc thứ k có đúng k viên đều ghi số k^2. "
            "Nam lấy đúng N viên gạch đầu tiên tính từ bậc một rồi cộng hết giá trị trên đó, "
            "sau cùng lấy phần dư khi chia cho 10^9 + 7."
        ),
        "requirement": (
            "Xét dãy bậc thang số chính phương 1, 4, 4, 9, 9, 9, 16, 16, 16, 16, ... trong đó số k^2 "
            "xuất hiện đúng k lần liên tiếp. Cho N, tính tổng N số hạng đầu tiên của dãy chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra phần dư của tổng N số hạng đầu tiên khi chia cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Bốn số hạng đầu tiên của dãy là 1, 4, 4 và 9. "
                    "Cộng bốn số này lại ta được 1 + 4 + 4 + 9 = 18."
                ),
            },
            {
                "input": "7",
                "explanation": (
                    "Bảy số hạng đầu tiên gồm một số 1, hai số 4, ba số 9 và một số 16. "
                    "Tổng bảy số này bằng 1 + 4 + 4 + 9 + 9 + 9 + 16 = 52."
                ),
            },
        ],
        "steps": [
            "Khởi tạo hằng số MOD = 10^9 + 7, biến tổng bằng 0, chỉ số bậc k = 1 và số phần tử còn cần lấy là N.",
            "Trong khi còn phần tử cần lấy, chọn số lượng phần tử lấy ở bậc k là min(k, con_lai).",
            "Cộng thêm lay * k * k vào tổng theo modulo MOD, giảm con_lai đi lay và tăng k thêm 1.",
            "Khi vòng lặp kết thúc, in ra tổng chia dư MOD.",
        ],
        "solution": (
            "# Duyệt từng bậc k (có k số k^2), cộng dồn theo modulo 10^9 + 7\n"
            "mod = 1000000007\n"
            "n = int(input())\n"
            "tong = 0\n"
            "k = 1\n"
            "con_lai = n\n"
            "while con_lai > 0:\n"
            "    lay = k if con_lai >= k else con_lai\n"
            "    tong = (tong + lay * k * k) % mod\n"
            "    con_lai -= lay\n"
            "    k += 1\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("4", 1),
            ("7", 1),
            ("100", 1),
            ("105", 2),
            ("1000", 2),
            ("5050", 2),
            ("25000", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },
    # 4. DS070
    {
        "id": "DS070",
        "title": "K số Fibonacci đầu tiên từ ngưỡng L",
        "filename": "KFIBTUL.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật ở góc đọc sách Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, "
            "bạn Thảo Vy tìm hiểu dãy Fibonacci quen thuộc bắt đầu bằng 1, 1, 2, 3, 5, 8. "
            "Mỗi số hạng từ vị trí thứ ba trở đi luôn bằng tổng hai số đứng ngay trước nó. "
            "Vy chọn một mốc khởi điểm L rồi ghi chép đúng K số hạng đầu tiên của dãy Fibonacci "
            "có giá trị lớn hơn hoặc bằng L vào sổ tay toán học. Bên cạnh danh sách K số đó, "
            "Vy còn muốn biết ngay tổng của chúng để kiểm tra lại phép tính."
        ),
        "requirement": (
            "Cho hai số nguyên dương L và K. Tìm K số hạng đầu tiên trong dãy Fibonacci "
            "(1, 1, 2, 3, 5, 8, ...) có giá trị lớn hơn hoặc bằng L, sau đó tính tổng và liệt kê K số đó."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và K cách nhau một dấu cách.",
        "outputDesc": (
            "Dòng 1 in tổng của K số Fibonacci tìm được. "
            "Dòng 2 in lần lượt K số đó theo thứ tự tăng dần, cách nhau một dấu cách."
        ),
        "constraints": "1 <= L <= 10^6; 2 <= K <= 20.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= 100; 2 <= K <= 5.",
            "Subtest 2 (60%): 1 <= L <= 10^6; 2 <= K <= 20.",
        ],
        "examples": [
            {
                "input": "5 4",
                "explanation": (
                    "Bốn số hạng đầu tiên trong dãy Fibonacci lớn hơn hoặc bằng 5 là 5, 8, 13 và 21. "
                    "Tổng của bốn số này là 5 + 8 + 13 + 21 = 47."
                ),
            },
            {
                "input": "10 3",
                "explanation": (
                    "Các số Fibonacci từ 10 trở lên bắt đầu bằng 13, 21 và 34. "
                    "Ba số này có tổng bằng 13 + 21 + 34 = 68."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên L và K trên cùng một dòng.",
            "Khởi tạo hai số Fibonacci đầu tiên a = 1, b = 1 cùng danh sách kết quả rỗng và biến tổng bằng 0.",
            "Lặp sinh từng số hạng Fibonacci: nếu a >= L thì đưa a vào danh sách và cộng a vào tổng, dừng khi đã đủ K số.",
            "In tổng ở dòng thứ nhất và in K số cách nhau bằng dấu cách ở dòng thứ hai.",
        ],
        "solution": (
            "# Sinh lần lượt dãy Fibonacci 1, 1, 2, 3, 5, ... và gom đủ K số >= L\n"
            "dong = input().split()\n"
            "l = int(dong[0])\n"
            "k = int(dong[1])\n"
            "a = 1\n"
            "b = 1\n"
            "ds = []\n"
            "tong = 0\n"
            "while len(ds) < k:\n"
            "    if a >= l:\n"
            "        ds.append(str(a))\n"
            "        tong += a\n"
            "    a, b = b, a + b\n"
            "print(tong)\n"
            "print(' '.join(ds))"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "l = int(dong[0])\n"
            "k = int(dong[1])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 4", 1),
            ("5 4", 1),
            ("10 3", 1),
            ("100 5", 1),
            ("1 20", 2),
            ("144 8", 2),
            ("1000 10", 2),
            ("50000 12", 2),
            ("500000 15", 2),
            ("1000000 20", 2),
        ],
    },
    # 5. DS071
    {
        "id": "DS071",
        "title": "Số hạng thứ N không chia hết cho 2, 3 và 5",
        "filename": "DAYKHONG235.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Buổi bồi dưỡng đội tuyển Tin học trẻ tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê "
            "có một bài đố số học về các mã số an toàn. Cô giáo liệt kê tăng dần tất cả các số nguyên dương "
            "không chia hết cho 2, không chia hết cho 3 và không chia hết cho 5 như 1, 7, 11, 13, 17, 19, 23, 29, 31. "
            "Bạn Quốc Bảo nhận ra quy luật lặp rất đều theo từng nhóm 30 số liên tiếp. "
            "Với vị trí N có thể lên tới 10^12, Bảo muốn tìm nhanh số hạng thứ N."
        ),
        "requirement": (
            "Xét dãy tăng dần các số nguyên dương không chia hết cho 2, 3 và 5: "
            "1, 7, 11, 13, 17, 19, 23, 29, 31, ... Cho số nguyên dương N, tìm số hạng thứ N của dãy."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số hạng thứ N của dãy.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Năm số hạng đầu tiên không chia hết cho 2, 3 và 5 là 1, 7, 11, 13 và 17. "
                    "Do đó số hạng đứng ở vị trí thứ 5 là 17."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Nhóm 30 số đầu tiên chứa đúng 8 số hợp lệ từ 1 đến 29. "
                    "Hai số tiếp theo ở nhóm sau là 31 và 37, nên số hạng thứ 10 là 37."
                ),
            },
        ],
        "steps": [
            "Nhận xét rằng bội chung nhỏ nhất của 2, 3 và 5 là 30, nên tính chia hết lặp lại theo chu kỳ 30.",
            "Trong mỗi khối 30 số có đúng 8 số dư không chia hết cho 2, 3, 5 là [1, 7, 11, 13, 17, 19, 23, 29].",
            "Tính chỉ số khối đầy đủ nhom = (N - 1) // 8 và vị trí trong khối vt = (N - 1) % 8.",
            "Tính trực tiếp kết quả bằng nhom * 30 + du[vt] rồi in ra màn hình.",
        ],
        "solution": (
            "# Chu kỳ 30 có đúng 8 số không chia hết cho 2, 3, 5\n"
            "n = int(input())\n"
            "du = [1, 7, 11, 13, 17, 19, 23, 29]\n"
            "nhom = (n - 1) // 8\n"
            "vt = (n - 1) % 8\n"
            "print(nhom * 30 + du[vt])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("8", 1),
            ("10", 1),
            ("10000", 1),
            ("10001", 2),
            ("1000000", 2),
            ("123456789", 2),
            ("8000000000", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },
    # 6. DS072
    {
        "id": "DS072",
        "title": "Tổng các số chia hết cho A hoặc B trong đoạn",
        "filename": "TONGBOIABDOAN.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong hội trại khoa học tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "các gian hàng dọc hành lang được đánh số liên tiếp từ L đến R. Ban tổ chức chọn "
            "trao cờ lưu niệm cho mọi gian hàng có số thứ tự chia hết cho A hoặc chia hết cho B, "
            "riêng gian hàng chia hết cho cả A lẫn B cũng chỉ được tính một lần. Bạn Hải Đăng "
            "muốn tính tổng tất cả các số thứ tự gian hàng nhận cờ để làm mã khóa hộp quà. "
            "Vì R có thể lên tới một tỷ, cách duyệt từng gian hàng không thể chạy kịp."
        ),
        "requirement": (
            "Cho bốn số nguyên dương L, R, A, B. Tính tổng tất cả các số nguyên x thuộc đoạn [L, R] "
            "sao cho x chia hết cho A hoặc x chia hết cho B."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương L, R, A, B cách nhau dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng các số thỏa mãn trong đoạn [L, R].",
        "constraints": "1 <= L <= R <= 10^9; 1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^4; 1 <= A, B <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^9; 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "1 10 2 3",
                "explanation": (
                    "Trong đoạn từ 1 đến 10, các số chia hết cho 2 hoặc 3 gồm 2, 3, 4, 6, 8, 9 và 10. "
                    "Cộng bảy số này lại ta thu được 2 + 3 + 4 + 6 + 8 + 9 + 10 = 42."
                ),
            },
            {
                "input": "5 15 3 5",
                "explanation": (
                    "Trong đoạn từ 5 đến 15, những số chia hết cho 3 hoặc 5 gồm 5, 6, 9, 10, 12 và 15. "
                    "Chú ý số 15 chỉ tính một lần, nên tổng bằng 5 + 6 + 9 + 10 + 12 + 15 = 57."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số L, R, A, B và tìm ước chung lớn nhất của A, B bằng thuật toán Euclid để tính BCNN = A // gcd * B.",
            "Với mỗi ước d trong ba số A, B và BCNN, tính tổng các bội của d trong đoạn [L, R] bằng hiệu hai tổng cấp số cộng trên [1, R] và [1, L - 1].",
            "Áp dụng nguyên lý bao hàm - loại trừ: tổng cần tìm bằng tổng bội A cộng tổng bội B trừ tổng bội BCNN.",
            "In kết quả cuối cùng ra màn hình.",
        ],
        "solution": (
            "# Dùng nguyên lý bao hàm - loại trừ kết hợp tổng cấp số cộng O(1)\n"
            "dong = input().split()\n"
            "l = int(dong[0])\n"
            "r = int(dong[1])\n"
            "a = int(dong[2])\n"
            "b = int(dong[3])\n"
            "x = a\n"
            "y = b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "bcnn = (a // x) * b\n"
            "truoc = l - 1\n"
            "ca_r = r // a\n"
            "ca_l = truoc // a\n"
            "sa = a * (ca_r * (ca_r + 1) - ca_l * (ca_l + 1)) // 2\n"
            "cb_r = r // b\n"
            "cb_l = truoc // b\n"
            "sb = b * (cb_r * (cb_r + 1) - cb_l * (cb_l + 1)) // 2\n"
            "cc_r = r // bcnn\n"
            "cc_l = truoc // bcnn\n"
            "sc = bcnn * (cc_r * (cc_r + 1) - cc_l * (cc_l + 1)) // 2\n"
            "print(sa + sb - sc)"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "l = int(dong[0])\n"
            "r = int(dong[1])\n"
            "a = int(dong[2])\n"
            "b = int(dong[3])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 10 2 3", 1),
            ("5 15 3 5", 1),
            ("10 20 4 4", 1),
            ("100 10000 12 18", 1),
            ("1 1000000000 1 1", 2),
            ("1 1000000000 3 5", 2),
            ("1000000 1000000000 999983 999979", 2),
            ("500000000 1000000000 1000000 500000", 2),
            ("123456789 987654321 77 121", 2),
            ("999999990 1000000000 1000000 999999", 2),
        ],
    },
    # 7. DS073
    {
        "id": "DS073",
        "title": "Số Fibonacci rất lớn chia lấy dư M",
        "filename": "FIBLONMODM.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi giao lưu câu lạc bộ lập trình tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "thầy giáo giới thiệu bài toán dự đoán số lượng cành cây phát triển theo quy luật Fibonacci "
            "với F_1 = 1, F_2 = 1 và F_n = F_(n-1) + F_(n-2). Khi chỉ số N tăng tới 10^15, "
            "giá trị F_N khổng lồ đến mức không thể lưu trọn vẹn hay tính từng bước một. "
            "Vì vậy thầy chỉ yêu cầu tìm phần dư của F_N khi chia cho một số nguyên dương M cho trước "
            "bằng cách rút gọn phép nhân ma trận nhanh."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và M. Tìm phần dư của số Fibonacci thứ N "
            "(với F_1 = 1, F_2 = 1, F_k = F_(k-1) + F_(k-2)) khi chia cho M."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và M cách nhau dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là F_N mod M.",
        "constraints": "1 <= N <= 10^15; 2 <= M <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 2 <= M <= 10^9.",
            "Subtest 2 (60%): 1 <= N <= 10^15; 2 <= M <= 10^9.",
        ],
        "examples": [
            {
                "input": "7 10",
                "explanation": (
                    "Bảy số Fibonacci đầu tiên lần lượt là 1, 1, 2, 3, 5, 8 và 13. "
                    "Lấy số thứ bảy là 13 chia cho 10 ta được phần dư bằng 3."
                ),
            },
            {
                "input": "10 100",
                "explanation": (
                    "Số Fibonacci thứ 10 là F_10 = 55. "
                    "Khi chia 55 cho 100, phần dư thu được chính là 55."
                ),
            },
        ],
        "steps": [
            "Biểu diễn bước chuyển Fibonacci bằng ma trận 2x2 A = [[1, 1], [1, 0]], khi đó phần tử hàng 0 cột 1 của A^N chính là F_N.",
            "Khởi tạo ma trận kết quả R là ma trận đơn vị [[1, 0], [0, 1]] và số mũ e = N.",
            "Dùng lũy thừa nhị phân trên ma trận: nếu e lẻ thì nhân R với A theo modulo M, sau đó bình phương A theo modulo M và chia đôi e.",
            "Khi e về 0, in ra phần tử r01 % M.",
        ],
        "solution": (
            "# Lũy thừa nhị phân ma trận 2x2 tính F_N mod M trong O(log N)\n"
            "dong = input().split()\n"
            "n = int(dong[0])\n"
            "m = int(dong[1])\n"
            "r00, r01, r10, r11 = 1, 0, 0, 1\n"
            "a00, a01, a10, a11 = 1, 1, 1, 0\n"
            "e = n\n"
            "while e > 0:\n"
            "    if e % 2 == 1:\n"
            "        n00 = (r00 * a00 + r01 * a10) % m\n"
            "        n01 = (r00 * a01 + r01 * a11) % m\n"
            "        n10 = (r10 * a00 + r11 * a10) % m\n"
            "        n11 = (r10 * a01 + r11 * a11) % m\n"
            "        r00, r01, r10, r11 = n00, n01, n10, n11\n"
            "    t00 = (a00 * a00 + a01 * a10) % m\n"
            "    t01 = (a00 * a01 + a01 * a11) % m\n"
            "    t10 = (a10 * a00 + a11 * a10) % m\n"
            "    t11 = (a10 * a01 + a11 * a11) % m\n"
            "    a00, a01, a10, a11 = t00, t01, t10, t11\n"
            "    e //= 2\n"
            "print(r01 % m)"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "n = int(dong[0])\n"
            "m = int(dong[1])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 100", 1),
            ("7 10", 1),
            ("10 100", 1),
            ("100000 1000000000", 1),
            ("1000000 998244353", 2),
            ("123456789 1000000000", 2),
            ("1000000000000 999999937", 2),
            ("987654321012345 123456789", 2),
            ("999999999999999 2", 2),
            ("1000000000000000 999999929", 2),
        ],
    },
    # =========================================================================
    # NHÓM 2: CHU KỲ (CK067 .. CK073)
    # =========================================================================
    # 8. CK067
    {
        "id": "CK067",
        "title": "Lịch tưới cây zích zắc sáu tổ",
        "filename": "TUOICAYZICZAC.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Mỗi sáng trước giờ vào lớp tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "sáu tổ của lớp 5B thay phiên nhau tưới vườn hoa trước hành lang. "
            "Để các tổ đều có khoảng nghỉ hợp lý, lớp trưởng lập lịch trực đi tới rồi quay ngược: "
            "TO1, TO2, TO3, TO4, TO5, TO6, sau đó quay lại TO5, TO4, TO3, TO2 rồi mới bắt đầu vòng mới từ TO1. "
            "Bạn Bảo Trâm muốn tra nhanh xem vào ngày trực thứ N kể từ đầu học kỳ thì tổ nào phụ trách tưới cây."
        ),
        "requirement": (
            "Sáu tổ TO1..TO6 trực tưới cây lặp lại theo chu kỳ 10 ngày: "
            "TO1, TO2, TO3, TO4, TO5, TO6, TO5, TO4, TO3, TO2. Cho ngày thứ N, xác định tên tổ trực ngày đó."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra tên tổ trực tưới cây vào ngày thứ N (một trong các xâu TO1..TO6).",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "7",
                "explanation": (
                    "Sáu ngày đầu lần lượt thuộc về TO1, TO2, TO3, TO4, TO5 và TO6. "
                    "Sang ngày thứ 7 lịch quay ngược về TO5."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Một chu kỳ đầy đủ dài 10 ngày kết thúc ở TO2 vào ngày thứ 10. "
                    "Ngày thứ 11 quay lại TO1 và ngày thứ 12 đến lượt TO2."
                ),
            },
        ],
        "steps": [
            "Lưu danh sách 10 phần tử biểu diễn đúng một chu kỳ trực từ ngày 1 đến ngày 10.",
            "Đọc số nguyên dương N từ đầu vào.",
            "Tìm vị trí tương ứng trong chu kỳ bằng công thức (N - 1) % 10 rồi in tên tổ tại vị trí đó.",
        ],
        "solution": (
            "# Danh sách chu kỳ 10 ngày đi tới rồi quay ngược của 6 tổ\n"
            "vong = ['TO1', 'TO2', 'TO3', 'TO4', 'TO5', 'TO6', 'TO5', 'TO4', 'TO3', 'TO2']\n"
            "n = int(input())\n"
            "print(vong[(n - 1) % 10])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("7", 1),
            ("10", 1),
            ("100", 1),
            ("101", 2),
            ("256", 2),
            ("9999", 2),
            ("123456", 2),
            ("999998", 2),
            ("1000000", 2),
        ],
    },
    # 9. CK068
    {
        "id": "CK068",
        "title": "Lượt chảy trọn vẹn của đồng hồ cát",
        "filename": "LUOTDONGHOCAT.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong góc thí nghiệm của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo đặt một "
            "chiếc đồng hồ cát lớn để học sinh đo thời gian quan sát cây mầm. Mỗi lượt cát chảy hết "
            "tốn đúng A phút, sau đó các em cần thêm B phút để lật ngược đồng hồ chuẩn bị cho lượt mới. "
            "Sau đúng T phút kể từ lúc thả cát lần đầu, bạn Anh Thư muốn biết đồng hồ đã hoàn thành "
            "bao nhiêu lượt chảy trọn vẹn và lượt đang chạy lúc kết thúc đã chảy dở bao nhiêu phút."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B, T. Mỗi lượt chảy hết mất A phút và cần B phút lật chuẩn bị cho lượt sau. "
            "Trong T phút đầu tiên, tính số lượt chảy trọn vẹn A phút và số phút đang chảy dở ở thời điểm T "
            "(nếu đúng lúc T đồng hồ đang trong thời gian lật ngược thì số phút chảy dở bằng 0)."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, T cách nhau dấu cách.",
        "outputDesc": (
            "In ra hai số nguyên cách nhau một dấu cách lần lượt là số lượt chảy trọn vẹn "
            "và số phút đang chảy dở tại thời điểm T."
        ),
        "constraints": "1 <= A, B <= 10^4; A <= T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 100; A <= T <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^4; A <= T <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 2 17",
                "explanation": (
                    "Mỗi chu kỳ chảy rồi lật tốn 5 + 2 = 7 phút, nên trong 17 phút có 2 chu kỳ trọn vẹn chiếm 14 phút. "
                    "Ba phút cuối cùng nhỏ hơn 5 phút, vì vậy đồng hồ hoàn thành 2 lượt và đang chảy dở 3 phút."
                ),
            },
            {
                "input": "4 3 23",
                "explanation": (
                    "Mỗi chu kỳ dài 4 + 3 = 7 phút, nên 23 phút gồm 3 chu kỳ đầy đủ tốn 21 phút và dư 2 phút. "
                    "Hai phút dư chưa đủ hoàn thành lượt thứ tư, do đó kết quả là 3 lượt trọn vẹn và 2 phút chảy dở."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên A, B, T và tính độ dài một chu kỳ đầy đủ chu_ky = A + B.",
            "Chia T cho chu_ky để lấy số chu kỳ đầy đủ q = T // chu_ky và phần thời gian dư r = T % chu_ky.",
            "Nếu r >= A thì đồng hồ kịp chảy xong thêm một lượt nữa và đang trong pha lật (luot = q + 1, chay_do = 0); ngược lại luot = q và chay_do = r.",
            "In ra hai số luot và chay_do cách nhau một dấu cách.",
        ],
        "solution": (
            "# Chia T theo chu kỳ (A + B) để tách lượt hoàn chỉnh và phần chảy dở\n"
            "dong = input().split()\n"
            "a = int(dong[0])\n"
            "b = int(dong[1])\n"
            "t = int(dong[2])\n"
            "chu_ky = a + b\n"
            "q = t // chu_ky\n"
            "r = t % chu_ky\n"
            "if r >= a:\n"
            "    luot = q + 1\n"
            "    chay_do = 0\n"
            "else:\n"
            "    luot = q\n"
            "    chay_do = r\n"
            "print(luot, chay_do)"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "a = int(dong[0])\n"
            "b = int(dong[1])\n"
            "t = int(dong[2])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2 17", 1),
            ("4 3 23", 1),
            ("6 4 18", 1),
            ("10 5 1000", 1),
            ("1 1 1000000", 2),
            ("100 50 1000000", 2),
            ("250 100 999950", 2),
            ("9999 10000 1000000", 2),
            ("10000 10000 999999", 2),
            ("3333 6667 993333", 2),
        ],
    },
    # 10. CK069
    {
        "id": "CK069",
        "title": "Con trỏ nhảy tăng dần trên vòng tròn",
        "filename": "CONTRONHAYTANG.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Giờ ra chơi tại sân Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, các bạn lớp 5A vẽ một vòng tròn "
            "lớn chia thành 26 ô đánh số từ 0 đến 25 theo chiều kim đồng hồ. Một chiếc kim quay bắt đầu "
            "chỉ đúng vào ô 0. Ở lần đẩy thứ nhất kim tiến thuận chiều 1 ô, lần thứ hai tiến thêm 2 ô, "
            "lần thứ ba tiến thêm 3 ô và ở lần thứ k kim tiến đúng k ô. Sau N lần đẩy liên tiếp, "
            "bạn Đức Anh muốn biết kim dừng tại ô số mấy và đã quay trọn được bao nhiêu vòng tròn đầy đủ."
        ),
        "requirement": (
            "Trên vòng tròn 26 ô đánh số từ 0 đến 25, con trỏ xuất phát tại ô 0 và ở bước thứ k (k = 1..N) "
            "tiến thuận chiều k ô. Tìm ô con trỏ dừng lại sau N bước và tổng số vòng tròn trọn vẹn (mỗi vòng 26 ô) đã đi qua."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "In ra hai số nguyên cách nhau một dấu cách lần lượt là chỉ số ô dừng lại "
            "và số vòng tròn trọn vẹn con trỏ đã quay qua."
        ),
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "7",
                "explanation": (
                    "Sau 7 bước, tổng số ô con trỏ đã tiến là 1 + 2 + 3 + 4 + 5 + 6 + 7 = 28 ô. "
                    "Chia 28 cho 26 được thương 1 và dư 2, nên con trỏ dừng ở ô 2 sau 1 vòng trọn vẹn."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Tổng số bước nhảy sau 10 lần đẩy là 10 * 11 / 2 = 55 ô. "
                    "Vì 55 = 2 * 26 + 3, con trỏ dừng tại ô số 3 và quay trọn 2 vòng."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N là số lần đẩy con trỏ.",
            "Tính tổng số ô con trỏ di chuyển theo công thức tong_buoc = N * (N + 1) // 2.",
            "Lấy phần dư tong_buoc % 26 để tìm ô dừng lại và lấy phần nguyên tong_buoc // 26 để biết số vòng trọn vẹn.",
            "In hai kết quả vừa tìm được trên cùng một dòng.",
        ],
        "solution": (
            "# Tổng số ô tiến sau N bước là N*(N+1)//2, chia 26 lấy dư và thương\n"
            "n = int(input())\n"
            "tong_buoc = n * (n + 1) // 2\n"
            "o_dung = tong_buoc % 26\n"
            "so_vong = tong_buoc // 26\n"
            "print(o_dung, so_vong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("7", 1),
            ("10", 1),
            ("100", 1),
            ("104", 2),
            ("500", 2),
            ("1234", 2),
            ("25000", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },
    # 11. CK070
    {
        "id": "CK070",
        "title": "Độ dài chu kỳ phân số 1/N",
        "filename": "CHUKYPHANSO1N.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tiết toán nâng cao tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê hôm nay bàn về phép chia "
            "tạo thành số thập phân vô hạn tuần hoàn. Khi chia 1 cho 7, bạn Thanh Trúc thấy phần thập phân "
            "cứ lặp đi lặp lại nhóm sáu chữ số 142857, còn khi chia 1 cho 11 thì chỉ lặp nhóm hai chữ số 09. "
            "Thầy giáo giải thích rằng với mọi số N không chia hết cho 2 và không chia hết cho 5, "
            "phân số 1/N luôn tuần hoàn ngay sau dấu phẩy. Trúc tò mò muốn tìm chính xác độ dài chu kỳ ngắn nhất đó."
        ),
        "requirement": (
            "Cho số nguyên dương N không chia hết cho 2 và không chia hết cho 5. "
            "Tìm độ dài chu kỳ tuần hoàn của số thập phân 1 / N, tức số nguyên dương k nhỏ nhất sao cho 10^k chia N dư 1."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N (N không chia hết cho 2 và 5).",
        "outputDesc": "In ra một số nguyên dương là độ dài chu kỳ tuần hoàn của 1 / N.",
        "constraints": "3 <= N <= 10^5; N không chia hết cho 2 và không chia hết cho 5.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 500.",
            "Subtest 2 (60%): 3 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "7",
                "explanation": (
                    "Phân số 1/7 viết dưới dạng thập phân là 0.(142857) với nhóm lặp 142857. "
                    "Số mũ nhỏ nhất để 10^k chia 7 dư 1 là k = 6."
                ),
            },
            {
                "input": "11",
                "explanation": (
                    "Phân số 1/11 có dạng thập phân tuần hoàn là 0.(09). "
                    "Vì 10^1 chia 11 dư 10 còn 10^2 = 100 chia 11 dư 1, độ dài chu kỳ bằng 2."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N.",
            "Khởi tạo số dư ban đầu du = 10 % N và độ dài chu kỳ do_dai = 1.",
            "Trong khi du khác 1, cập nhật du = (du * 10) % N và tăng do_dai thêm 1.",
            "Khi du bằng 1, dừng vòng lặp và in giá trị do_dai.",
        ],
        "solution": (
            "# Mô phỏng phép chia lấy dư nhân 10 liên tiếp cho đến khi quay về số dư 1\n"
            "n = int(input())\n"
            "du = 10 % n\n"
            "do_dai = 1\n"
            "while du != 1:\n"
            "    du = (du * 10) % n\n"
            "    do_dai += 1\n"
            "print(do_dai)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("7", 1),
            ("11", 1),
            ("499", 1),
            ("997", 2),
            ("2027", 2),
            ("9999", 2),
            ("49999", 2),
            ("99989", 2),
            ("99991", 2),
        ],
    },
    # 12. CK071
    {
        "id": "CK071",
        "title": "Kiểm tra dãy tuần hoàn theo chu kỳ P",
        "filename": "KTRACHUKYP.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Đội văn nghệ Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê đang lắp dải đèn LED trang trí "
            "sân khấu lễ tổng kết năm học. Dải đèn gồm N bóng mang mã màu là các số nguyên dương. "
            "Cô phụ trách mong muốn dải đèn lặp lại nhịp nhàng đúng theo chu kỳ P bóng: nghĩa là bóng ở "
            "vị trí thứ nhất phải cùng màu với bóng thứ P + 1, bóng thứ hai cùng màu bóng thứ P + 2 và tương tự "
            "cho đến hết dải. Bạn Mỹ Duyên cần kiểm tra nhanh xem dải đèn vừa lắp có đúng quy luật này không."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_0, a_1, ..., a_(N-1) và số nguyên dương P. "
            "Kiểm tra xem dãy có tuần hoàn hoàn hảo theo chu kỳ P (tức a_i == a_(i mod P) với mọi 0 <= i < N) hay không."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương N và P cách nhau dấu cách. "
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra YES nếu dãy tuần hoàn hoàn hảo theo chu kỳ P, ngược lại in ra NO.",
        "constraints": "1 <= P < N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P < N <= 200; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 1 <= P < N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "7 3\n4 9 2 4 9 2 4",
                "explanation": (
                    "Ba phần tử đầu của chu kỳ độ dài 3 là 4, 9, 2 và các vị trí tiếp theo lặp đúng 4, 9, 2, 4. "
                    "Mọi phần tử đều khớp với vị trí i mod 3 nên kết quả là YES."
                ),
            },
            {
                "input": "6 2\n5 8 5 8 5 7",
                "explanation": (
                    "Hai phần tử đầu là 5 và 8, nhưng phần tử cuối cùng ở chỉ số 5 có giá trị 7 khác với 8. "
                    "Vì có một vị trí vi phạm chu kỳ 2 nên kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, P ở dòng đầu và danh sách N số nguyên ở dòng thứ hai.",
            "Khởi tạo biến cờ hop_le = True.",
            "Duyệt chỉ số i từ P đến N - 1: nếu thấy a[i] != a[i % P] thì gán hop_le = False và dừng vòng lặp ngay.",
            "In YES nếu hop_le vẫn đúng, ngược lại in NO.",
        ],
        "solution": (
            "# Kiểm tra mọi phần tử từ chỉ số P trở đi có khớp a[i % P] không\n"
            "dong1 = input().split()\n"
            "n = int(dong1[0])\n"
            "p = int(dong1[1])\n"
            "a = list(map(int, input().split()))\n"
            "hop_le = True\n"
            "for i in range(p, n):\n"
            "    if a[i] != a[i % p]:\n"
            "        hop_le = False\n"
            "        break\n"
            "if hop_le:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "dong1 = input().split()\n"
            "n = int(dong1[0])\n"
            "p = int(dong1[1])\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7 3\n4 9 2 4 9 2 4", 1),
            ("6 2\n5 8 5 8 5 7", 1),
            (_ck071_case(120, 5, [11, 22, 33, 44, 55]), 1),
            (_ck071_case(200, 7, [3, 6, 9, 12, 15, 18, 21], 199, 999), 1),
            (_ck071_case(5000, 1, [777777]), 2),
            (_ck071_case(20000, 12, [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200]), 2),
            (_ck071_case(50000, 10, [5, 10, 15, 20, 25, 30, 35, 40, 45, 50], 25005, 999999), 2),
            (_ck071_case(100000, 8, [123456, 234567, 345678, 456789, 567890, 678901, 789012, 890123]), 2),
            (_ck071_case(100000, 15, [i * 1000 + 7 for i in range(15)], 99999, 1), 2),
            (_ck071_case(100000, 25, [1000000 - i * 17 for i in range(25)]), 2),
        ],
    },
    # 13. CK072
    {
        "id": "CK072",
        "title": "Tổng bình phương số dư theo chu kỳ M",
        "filename": "TONGBINHDONGDU.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại câu lạc bộ Tin học Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "bạn Quang Huy thiết kế một máy tính điểm thưởng cho trò chơi bước nhảy số học. "
            "Ở bước thứ k tính từ 1 đến N, người chơi lấy số dư r của k khi chia cho M "
            "rồi nhận được r^2 điểm thưởng. Vì số bước N trong các màn thử thách cao cấp có thể lên tới "
            "10^12, Huy nhận thấy số dư cứ lặp đi lặp lại sau mỗi M bước nên muốn gom trọn từng chu kỳ "
            "để tính tổng điểm cực nhanh."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và M. Tính tổng S = (1 % M)^2 + (2 % M)^2 + ... + (N % M)^2."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và M cách nhau dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng S cần tìm.",
        "constraints": "1 <= N <= 10^12; 2 <= M <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 2 <= M <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 2 <= M <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 4",
                "explanation": (
                    "Với M = 4, các số dư từ k = 1 đến 6 là 1, 2, 3, 0, 1 và 2. "
                    "Bình phương rồi cộng lại ta có 1 + 4 + 9 + 0 + 1 + 4 = 19."
                ),
            },
            {
                "input": "10 3",
                "explanation": (
                    "Mỗi chu kỳ 3 bước tạo dãy số dư 1, 2, 0 có tổng bình phương bằng 1 + 4 + 0 = 5. "
                    "Trong 10 bước có 3 chu kỳ đầy đủ và dư 1 bước đầu, nên tổng là 3 * 5 + 1 = 16."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương N và M.",
            "Tính tổng bình phương các số dư trong một chu kỳ đầy đủ dài M bằng cách cộng r * r với r chạy từ 1 đến M - 1.",
            "Tính số chu kỳ trọn vẹn so_ck = N // M và số phần tử dư ở cuối phan_du = N % M.",
            "Cộng thêm tổng r * r với r từ 1 đến phan_du vào tích so_ck * tong_ck rồi in kết quả.",
        ],
        "solution": (
            "# Tận dụng tính tuần hoàn chu kỳ M để tính tổng bình phương số dư trong O(M)\n"
            "dong = input().split()\n"
            "n = int(dong[0])\n"
            "m = int(dong[1])\n"
            "tong_ck = 0\n"
            "for r in range(1, m):\n"
            "    tong_ck += r * r\n"
            "so_ck = n // m\n"
            "phan_du = n % m\n"
            "tong_du = 0\n"
            "for r in range(1, phan_du + 1):\n"
            "    tong_du += r * r\n"
            "print(so_ck * tong_ck + tong_du)"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "n = int(dong[0])\n"
            "m = int(dong[1])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 4", 1),
            ("10 3", 1),
            ("100 10", 1),
            ("100000 1000", 1),
            ("1 100000", 2),
            ("1000000000 100", 2),
            ("987654321012 99991", 2),
            ("1000000000000 2", 2),
            ("1000000000000 100000", 2),
            ("999999999999 77777", 2),
        ],
    },
    # 14. CK073
    {
        "id": "CK073",
        "title": "Hai robot chạy ngược chiều trên đường tròn",
        "filename": "ROBOTNGUOCCHIEU.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Sáng thứ bảy tại sân vận động nhỏ của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "câu lạc bộ Robotics tổ chức chạy thử hai robot tự hành trên đường ray tròn khép kín có chu vi L mét. "
            "Hai robot xuất phát cùng một lúc ngay tại vạch 0 nhưng chạy ngược chiều nhau với vận tốc không đổi "
            "lần lượt là V1 và V2 mét mỗi giây. Trong T giây đầu tiên, bạn Anh Khoa muốn tính ngay hai chỉ số: "
            "tổng số lần hai robot lướt qua nhau trên đường ray và số thời điểm giây nguyên cả hai cùng đứng tại vạch 0."
        ),
        "requirement": (
            "Trên đường chạy tròn chu vi L, hai robot xuất phát đồng thời từ vạch 0 theo hai chiều ngược nhau "
            "với vận tốc V1 và V2 mét/giây. Trong khoảng thời gian T giây đầu (không tính lúc t = 0, tính cả t = T), "
            "tìm tổng số lần hai robot lướt qua nhau và số thời điểm giây nguyên t (1 <= t <= T) mà cả hai cùng ở vạch 0."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương L, V1, V2, T cách nhau dấu cách.",
        "outputDesc": (
            "In ra hai số nguyên cách nhau một dấu cách lần lượt là tổng số lần hai robot lướt qua nhau "
            "và số thời điểm giây nguyên cả hai cùng có mặt tại vạch 0."
        ),
        "constraints": "2 <= L <= 10^9; 1 <= V1, V2 <= 10^6; 1 <= T <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= L <= 1 000; 1 <= V1, V2 <= 100; 1 <= T <= 10^4.",
            "Subtest 2 (60%): 2 <= L <= 10^9; 1 <= V1, V2 <= 10^6; 1 <= T <= 10^12.",
        ],
        "examples": [
            {
                "input": "12 2 4 12",
                "explanation": (
                    "Hai robot đi ngược chiều nên tổng vận tốc là 6 m/s; trong 12 giây tổng quãng đường là 72 m, "
                    "chia cho chu vi 12 m được đúng 6 lần lướt qua nhau. Robot thứ nhất về vạch 0 sau mỗi 6 giây "
                    "còn robot thứ hai sau mỗi 3 giây, nên ở giây thứ 6 và giây thứ 12 cả hai cùng có mặt tại vạch 0 (2 lần)."
                ),
            },
            {
                "input": "10 3 2 20",
                "explanation": (
                    "Tổng vận tốc bằng 5 m/s nên trong 20 giây chúng lướt qua nhau 20 * 5 // 10 = 10 lần. "
                    "Chu kỳ giây nguyên về vạch 0 của hai robot là 10 giây và 5 giây, bội chung nhỏ nhất là 10 giây, "
                    "do đó cả hai cùng ở vạch 0 tại giây 10 và giây 20 (2 lần)."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số L, V1, V2 và T.",
            "Vì hai robot chạy ngược chiều, tổng quãng đường hai xe đi được sau T giây là T * (V1 + V2), nên số lần lướt qua nhau là T * (V1 + V2) // L.",
            "Tính chu kỳ giây nguyên về vạch 0 của từng robot: t1 = L // gcd(L, V1) và t2 = L // gcd(L, V2) bằng thuật toán Euclid.",
            "Tính chu kỳ chung bcnn = t1 // gcd(t1, t2) * t2, suy ra số thời điểm giây nguyên cả hai cùng ở vạch 0 là T // bcnn rồi in hai kết quả.",
        ],
        "solution": (
            "# Đếm số lần lướt qua nhau và số thời điểm giây nguyên cùng ở vạch 0\n"
            "dong = input().split()\n"
            "l = int(dong[0])\n"
            "v1 = int(dong[1])\n"
            "v2 = int(dong[2])\n"
            "t = int(dong[3])\n"
            "luot_qua = t * (v1 + v2) // l\n"
            "x, y = l, v1\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "t1 = l // x\n"
            "x, y = l, v2\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "t2 = l // x\n"
            "x, y = t1, t2\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "chu_ky_chung = (t1 // x) * t2\n"
            "tai_vach_0 = t // chu_ky_chung\n"
            "print(luot_qua, tai_vach_0)"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "l = int(dong[0])\n"
            "v1 = int(dong[1])\n"
            "v2 = int(dong[2])\n"
            "t = int(dong[3])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12 2 4 12", 1),
            ("10 3 2 20", 1),
            ("15 4 6 100", 1),
            ("1000 15 25 10000", 1),
            ("1000000000 1000000 500000 1000000000000", 2),
            ("1000000000 3 7 1000000000000", 2),
            ("999999937 123456 654321 1000000000000", 2),
            ("720720 120 168 100000000000", 2),
            ("100000000 999999 1000000 1000000000000", 2),
            ("600000000 400000 600000 900000000000", 2),
        ],
    },
    # =========================================================================
    # NHÓM 3: THỜI GIAN (TG067 .. TG073)
    # =========================================================================
    # 15. TG067
    {
        "id": "TG067",
        "title": "Quy đổi phút sang ngày, giờ và phút",
        "filename": "DOIPHUTNGAYGIO.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Thư viện Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê vừa phát động tuần lễ đọc sách trực tuyến "
            "cho toàn thể học sinh. Hệ thống thống kê tự động cộng dồn tổng thời gian đọc sách của mỗi lớp "
            "chỉ bằng một con số duy nhất là M phút. Cô thư viện muốn ghi lên bảng vinh danh thời lượng đọc "
            "của lớp 5C theo dạng dễ hình dung hơn gồm số ngày trọn vẹn, số giờ lẻ và số phút lẻ còn lại. "
            "Bạn Khánh Linh phụ trách bảng tin cần quy đổi nhanh M phút sang bộ ba giá trị ấy."
        ),
        "requirement": (
            "Cho số nguyên dương M là tổng số phút. Quy đổi M phút thành 3 số nguyên không âm: "
            "số ngày trọn vẹn, số giờ lẻ (0..23) và số phút lẻ (0..59)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương M.",
        "outputDesc": "In ra ba số nguyên ngay, gio, phut cách nhau bởi dấu cách.",
        "constraints": "1 <= M <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M <= 5 000.",
            "Subtest 2 (60%): 1 <= M <= 10^6.",
        ],
        "examples": [
            {
                "input": "1505",
                "explanation": (
                    "Một ngày có 24 * 60 = 1440 phút nên 1505 phút gồm 1 ngày trọn vẹn và dư 65 phút. "
                    "Đổi 65 phút được 1 giờ 5 phút, vậy kết quả là 1 1 5."
                ),
            },
            {
                "input": "3020",
                "explanation": (
                    "Lấy 3020 chia 1440 được 2 ngày và còn dư 140 phút. "
                    "Tiếp tục đổi 140 phút thành 2 giờ và 20 phút, thu được kết quả 2 2 20."
                ),
            },
        ],
        "steps": [
            "Đọc số phút M và nhớ rằng mỗi ngày có 24 * 60 = 1440 phút.",
            "Tính số ngày ngay = M // 1440 và số phút còn lại con = M % 1440.",
            "Tính số giờ gio = con // 60 và số phút lẻ phut = con % 60 rồi in ngay, gio, phut.",
        ],
        "solution": (
            "# Đổi M phút sang ngày (1440 phút), giờ (60 phút) và phút lẻ\n"
            "m = int(input())\n"
            "ngay = m // 1440\n"
            "con = m % 1440\n"
            "gio = con // 60\n"
            "phut = con % 60\n"
            "print(ngay, gio, phut)"
        ),
        "starterCode": (
            "m = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("59", 1),
            ("1505", 1),
            ("5000", 1),
            ("1440", 2),
            ("10080", 2),
            ("43200", 2),
            ("123456", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },
    # 16. TG068
    {
        "id": "TG068",
        "title": "Số tiết học trọn vẹn trong buổi học",
        "filename": "SOTIETHOCTRON.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu năm học mới tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô hiệu phó dự kiến sắp xếp lịch học buổi sáng dài đúng T phút. "
            "Mỗi tiết học chính khóa kéo dài P phút và ngay sau mỗi tiết các em được nghỉ ra chơi R phút "
            "để thư giãn mắt. Riêng sau tiết học cuối cùng của buổi thì học sinh ra về luôn nên không cần "
            "tính thêm R phút ra chơi nữa. Bạn Bảo An muốn biết tối đa có thể xếp được bao nhiêu tiết học "
            "trọn vẹn trong khoảng thời gian T phút ấy."
        ),
        "requirement": (
            "Cho tổng thời gian buổi học T phút, độ dài mỗi tiết học P phút và thời gian ra chơi R phút "
            "giữa hai tiết liên tiếp (tiết cuối không cần cộng R phút nghỉ). Tính số tiết học trọn vẹn tối đa."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương T, P, R cách nhau dấu cách.",
        "outputDesc": "In ra một số nguyên dương là số tiết học trọn vẹn tối đa.",
        "constraints": "1 <= P, R <= 100; P <= T <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P, R <= 50; P <= T <= 500.",
            "Subtest 2 (60%): 1 <= P, R <= 100; P <= T <= 10^5.",
        ],
        "examples": [
            {
                "input": "100 30 5",
                "explanation": (
                    "Ba tiết học cùng hai quãng ra chơi xen giữa tốn 30 + 5 + 30 + 5 + 30 = 100 phút, vừa khít buổi học. "
                    "Do đó số tiết học trọn vẹn tối đa xếp được là 3."
                ),
            },
            {
                "input": "185 35 10",
                "explanation": (
                    "Bốn tiết học với ba lần nghỉ ra chơi tốn 4 * 35 + 3 * 10 = 170 phút, vẫn nhỏ hơn 185 phút. "
                    "Năm tiết học cần tới 215 phút nên số tiết tối đa là 4."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên T, P và R.",
            "Nhận xét rằng nếu ghép thêm R phút ảo vào cuối buổi thì mỗi tiết đều gắn với đúng một khối P + R phút.",
            "Tính số tiết trọn vẹn tối đa bằng công thức (T + R) // (P + R) và in ra màn hình.",
        ],
        "solution": (
            "# Tiết cuối không cần R phút nghỉ nên cộng thêm R vào T rồi chia cho (P + R)\n"
            "dong = input().split()\n"
            "t = int(dong[0])\n"
            "p = int(dong[1])\n"
            "r = int(dong[2])\n"
            "so_tiet = (t + r) // (p + r)\n"
            "print(so_tiet)"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "t = int(dong[0])\n"
            "p = int(dong[1])\n"
            "r = int(dong[2])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100 30 5", 1),
            ("185 35 10", 1),
            ("40 40 15", 1),
            ("500 35 5", 1),
            ("1000 45 10", 2),
            ("5000 50 100", 2),
            ("12345 40 15", 2),
            ("99999 100 100", 2),
            ("100000 1 1", 2),
            ("100000 35 10", 2),
        ],
    },
    # 17. TG069
    {
        "id": "TG069",
        "title": "Kiểm tra năm có 53 ngày Chủ Nhật",
        "filename": "NAM53CHUNHAT.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Lớp 5D Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê có truyền thống tổ chức một buổi "
            "nhặt rác làm sạch sân trường vào mỗi sáng Chủ Nhật cùng phụ huynh. Khi xem tờ lịch bàn đầu năm, "
            "bạn Tuấn Kiệt nhận ra đa số các năm có 52 ngày Chủ Nhật nhưng thỉnh thoảng lại xuất hiện "
            "những năm đặc biệt có tận 53 ngày Chủ Nhật. Chỉ cần biết số năm Y theo lịch Gregory và thứ W "
            "của ngày mùng 1 tháng 1 năm đó, Kiệt muốn xác định ngay năm Y có 53 ngày Chủ Nhật hay không."
        ),
        "requirement": (
            "Cho số năm Y và thứ W của ngày mùng 1 tháng 1 năm Y (quy ước 2..7 là Thứ Hai..Thứ Bảy, 8 là Chủ Nhật). "
            "Kiểm tra xem năm Y theo lịch Gregory có đúng 53 ngày Chủ Nhật hay không."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên Y và W cách nhau dấu cách.",
        "outputDesc": "In ra YES nếu năm Y có 53 ngày Chủ Nhật, ngược lại in ra NO.",
        "constraints": "1 <= Y <= 10^6; 2 <= W <= 8.",
        "subtests": [
            "Subtest 1 (40%): 1 <= Y <= 2 500; 2 <= W <= 8.",
            "Subtest 2 (60%): 1 <= Y <= 10^6; 2 <= W <= 8.",
        ],
        "examples": [
            {
                "input": "2023 8",
                "explanation": (
                    "Năm 2023 không phải năm nhuận nên có 365 = 52 * 7 + 1 ngày, chỉ có đúng thứ của ngày 1/1 xuất hiện 53 lần. "
                    "Vì mùng 1 tháng 1 là Chủ Nhật (W = 8), năm 2023 có 53 ngày Chủ Nhật nên in YES."
                ),
            },
            {
                "input": "2025 4",
                "explanation": (
                    "Năm 2025 là năm thường có 365 ngày và bắt đầu bằng Thứ Tư (W = 4). "
                    "Chỉ có Thứ Tư xuất hiện 53 lần còn Chủ Nhật chỉ có 52 ngày, nên kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số năm Y và thứ W của ngày mùng 1 tháng 1.",
            "Kiểm tra năm nhuận theo lịch Gregory: Y chia hết cho 400, hoặc Y chia hết cho 4 nhưng không chia hết cho 100.",
            "Năm thường (365 ngày) có 53 Chủ Nhật khi và chỉ khi W == 8; năm nhuận (366 ngày) có 53 Chủ Nhật khi W == 7 hoặc W == 8.",
            "In YES nếu điều kiện đúng, ngược lại in NO.",
        ],
        "solution": (
            "# Năm thường 365 ngày cần 1/1 là CN (8); năm nhuận 366 ngày cần 1/1 là T7 (7) hoặc CN (8)\n"
            "dong = input().split()\n"
            "y = int(dong[0])\n"
            "w = int(dong[1])\n"
            "nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "if w == 8 or (nhuan and w == 7):\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "y = int(dong[0])\n"
            "w = int(dong[1])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2023 8", 1),
            ("2025 4", 1),
            ("2024 7", 1),
            ("1900 7", 1),
            ("2000 7", 2),
            ("2100 7", 2),
            ("2400 8", 2),
            ("100000 6", 2),
            ("999996 7", 2),
            ("1000000 7", 2),
        ],
    },
    # 18. TG070
    {
        "id": "TG070",
        "title": "Tìm mốc giờ sớm nhất và muộn nhất",
        "filename": "SOMMUONNHAT.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Hôm nay Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê tổ chức ngày hội đọc sách "
            "cùng hội thi kể chuyện thiếu nhi. Tại cổng vào thư viện có máy quét thẻ ghi lại N mốc giờ "
            "gồm giờ và phút mà các bạn học sinh ghé tham quan trong ngày. Cuối buổi, bạn Ngọc Anh giúp "
            "cô thủ thư tổng hợp báo cáo ngắn gọn cho nhà trường bằng cách xác định mốc giờ sớm nhất "
            "và mốc giờ muộn nhất trong danh sách rồi ghi theo chuẩn hai chữ số giờ phút."
        ),
        "requirement": (
            "Cho N mốc giờ trong cùng một ngày, mỗi mốc gồm giờ H_i (0..23) và phút M_i (0..59). "
            "Tìm mốc giờ sớm nhất và mốc giờ muộn nhất rồi in theo định dạng HH:MM-HH:MM."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N. "
            "N dòng tiếp theo, mỗi dòng chứa hai số nguyên H_i và M_i cách nhau dấu cách."
        ),
        "outputDesc": (
            "In ra một xâu duy nhất theo định dạng HH:MM-HH:MM (mỗi phần giờ và phút luôn đủ 2 chữ số, "
            "bổ sung số 0 ở đầu nếu nhỏ hơn 10)."
        ),
        "constraints": "2 <= N <= 10^4; 0 <= H_i <= 23; 0 <= M_i <= 59.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50; 0 <= H_i <= 23; 0 <= M_i <= 59.",
            "Subtest 2 (60%): 2 <= N <= 10^4; 0 <= H_i <= 23; 0 <= M_i <= 59.",
        ],
        "examples": [
            {
                "input": "4\n9 30\n7 15\n16 40\n12 5",
                "explanation": (
                    "Đổi bốn mốc giờ sang phút từ đầu ngày ta được 570, 435, 1000 và 725 phút. "
                    "Mốc sớm nhất là 07:15 và mốc muộn nhất là 16:40, ghép lại thành 07:15-16:40."
                ),
            },
            {
                "input": "3\n21 9\n6 5\n14 55",
                "explanation": (
                    "So sánh ba mốc giờ, mốc sớm nhất là 6 giờ 5 phút (06:05) và mốc muộn nhất là 21 giờ 9 phút (21:09). "
                    "Viết đủ hai chữ số cho giờ và phút ta nhận được 06:05-21:09."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng mốc giờ N và khởi tạo mốc nhỏ nhất min_p = 1440, mốc lớn nhất max_p = -1.",
            "Đọc từng dòng gồm giờ H và phút M, quy đổi về số phút tính từ 00:00 bằng tong_p = H * 60 + M.",
            "Cập nhật min_p nếu tong_p < min_p và cập nhật max_p nếu tong_p > max_p.",
            "Đổi ngược min_p và max_p về dạng giờ, phút đủ 2 chữ số rồi in theo mẫu HH:MM-HH:MM.",
        ],
        "solution": (
            "# Đổi mỗi mốc H:M ra số phút từ đầu ngày để tìm min và max\n"
            "n = int(input())\n"
            "min_p = 1440\n"
            "max_p = -1\n"
            "for _ in range(n):\n"
            "    dong = input().split()\n"
            "    p = int(dong[0]) * 60 + int(dong[1])\n"
            "    if p < min_p:\n"
            "        min_p = p\n"
            "    if p > max_p:\n"
            "        max_p = p\n"
            "h1 = min_p // 60\n"
            "m1 = min_p % 60\n"
            "h2 = max_p // 60\n"
            "m2 = max_p % 60\n"
            "print(f'{h1:02d}:{m1:02d}-{h2:02d}:{m2:02d}')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n9 30\n7 15\n16 40\n12 5", 1),
            ("3\n21 9\n6 5\n14 55", 1),
            ("2\n0 0\n23 59", 1),
            (_tg070_gen(50, 8, 3, 15, 11, [(17, (5, 4)), (41, (22, 8))]), 1),
            ("5\n10 10\n10 10\n10 10\n10 10\n10 10", 2),
            (_tg070_gen(200, 12, 1, 0, 7, [(0, (1, 2)), (199, (20, 45))]), 2),
            (_tg070_gen(1000, 7, 5, 13, 19, [(500, (0, 1)), (777, (23, 58))]), 2),
            (_tg070_gen(3000, 9, 2, 20, 13, [(1234, (3, 7)), (2999, (19, 9))]), 2),
            (_tg070_gen(10000, 6, 7, 11, 23), 2),
            (_tg070_gen(10000, 10, 0, 30, 0, [(4321, (4, 5)), (8765, (18, 55))]), 2),
        ],
    },
    # 19. TG071
    {
        "id": "TG071",
        "title": "Đếm ngày cuối tuần trong một tháng",
        "filename": "CUOITUANTRONGTHANG.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Kỳ nghỉ hè năm nay, câu lạc bộ bơi lội dành cho học sinh tiểu học tại phường Hòa Xuân "
            "chỉ mở lớp huấn luyện kỹ năng phòng chống đuối nước vào các ngày cuối tuần gồm Thứ Bảy "
            "và Chủ Nhật. Bạn Gia Bảo đăng ký tham gia trọn một tháng có D ngày, trong đó ngày mùng 1 "
            "của tháng rơi vào thứ W. Để chuẩn bị đủ số phiếu tập và lịch đưa đón cùng bố mẹ, "
            "Bảo muốn đếm chính xác trong tháng đó có tất cả bao nhiêu ngày cuối tuần."
        ),
        "requirement": (
            "Cho số ngày D của một tháng (28 <= D <= 31) và thứ W của ngày mùng 1 tháng đó "
            "(2..7 là Thứ Hai..Thứ Bảy, 8 là Chủ Nhật). Đếm tổng số ngày Thứ Bảy và Chủ Nhật trong tháng."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên D và W cách nhau dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng số ngày cuối tuần (Thứ Bảy và Chủ Nhật) trong tháng.",
        "constraints": "28 <= D <= 31; 2 <= W <= 8.",
        "subtests": [
            "Subtest 1 (40%): D = 30; 2 <= W <= 8.",
            "Subtest 2 (60%): 28 <= D <= 31; 2 <= W <= 8.",
        ],
        "examples": [
            {
                "input": "30 7",
                "explanation": (
                    "Tháng 30 ngày bắt đầu từ Thứ Bảy nên các ngày Thứ Bảy là 1, 8, 15, 22, 29 "
                    "và các ngày Chủ Nhật là 2, 9, 16, 23, 30. Tổng cộng có 5 + 5 = 10 ngày cuối tuần."
                ),
            },
            {
                "input": "31 2",
                "explanation": (
                    "Ngày mùng 1 là Thứ Hai nên các ngày cuối tuần trong tháng 31 ngày là (6, 7), (13, 14), "
                    "(20, 21) và (27, 28). Tổng số ngày cuối tuần là 8 ngày."
                ),
            },
        ],
        "steps": [
            "Đọc số ngày D của tháng và thứ W của ngày đầu tiên.",
            "Khởi tạo biến đếm dem = 0 và biến theo dõi thứ hiện tại thu = W.",
            "Duyệt lần lượt D ngày của tháng: nếu thu bằng 7 hoặc 8 thì tăng dem thêm 1, sau đó chuyển thu sang ngày hôm sau (qua 8 thì quay về 2).",
            "In tổng số ngày cuối tuần dem ra màn hình.",
        ],
        "solution": (
            "# Duyệt từng ngày từ 1 đến D và đếm các ngày Thứ Bảy (7) hoặc Chủ Nhật (8)\n"
            "dong = input().split()\n"
            "d = int(dong[0])\n"
            "w = int(dong[1])\n"
            "dem = 0\n"
            "thu = w\n"
            "for _ in range(d):\n"
            "    if thu == 7 or thu == 8:\n"
            "        dem += 1\n"
            "    thu += 1\n"
            "    if thu > 8:\n"
            "        thu = 2\n"
            "print(dem)"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "d = int(dong[0])\n"
            "w = int(dong[1])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("30 2", 1),
            ("30 6", 1),
            ("30 7", 1),
            ("30 8", 1),
            ("28 7", 2),
            ("29 7", 2),
            ("29 8", 2),
            ("31 2", 2),
            ("31 6", 2),
            ("31 8", 2),
        ],
    },
    # 20. TG072
    {
        "id": "TG072",
        "title": "Đếm số ngày Thứ Hai trong chiến dịch dài",
        "filename": "DEMTHUHAILON.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Liên đội Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê xây dựng một trò chơi mô phỏng chiến dịch "
            "trồng cây xanh kéo dài liên tiếp N ngày trên máy tính. Ngày đầu tiên của chiến dịch rơi vào "
            "thứ W trong tuần, và cứ đến mỗi ngày Thứ Hai cả đội lại tổ chức một buổi tổng kết trao huy hiệu. "
            "Trong phần thử thách mở rộng với N có thể lên đến 10^12 ngày, bạn Nhật Minh muốn tính ngay "
            "số buổi tổng kết diễn ra vào Thứ Hai mà không cần đếm lần lượt từng ngày."
        ),
        "requirement": (
            "Cho số ngày N của một chiến dịch liên tiếp và thứ W của ngày đầu tiên "
            "(2 là Thứ Hai, 3..7 là Thứ Ba..Thứ Bảy, 8 là Chủ Nhật). Đếm số ngày Thứ Hai trong suốt N ngày đó."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và W cách nhau dấu cách.",
        "outputDesc": "In ra một số nguyên là số ngày Thứ Hai xuất hiện trong N ngày chiến dịch.",
        "constraints": "1 <= N <= 10^12; 2 <= W <= 8.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4; 2 <= W <= 8.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 2 <= W <= 8.",
        ],
        "examples": [
            {
                "input": "10 8",
                "explanation": (
                    "Ngày thứ nhất là Chủ Nhật (W = 8) nên ngày thứ 2 và ngày thứ 9 của chiến dịch là Thứ Hai. "
                    "Trong 10 ngày liên tiếp đó có tất cả 2 ngày Thứ Hai."
                ),
            },
            {
                "input": "25 2",
                "explanation": (
                    "Chiến dịch bắt đầu ngay vào Thứ Hai nên các ngày Thứ Hai rơi vào ngày 1, 8, 15 và 22. "
                    "Do đó trong 25 ngày có đúng 4 ngày Thứ Hai."
                ),
            },
        ],
        "steps": [
            "Đọc số ngày N và thứ W của ngày đầu tiên.",
            "Tính khoảng cách ngày từ ngày đầu tiên đến ngày Thứ Hai đầu tiên: nếu W == 2 thì kc = 0, ngược lại kc = 9 - W.",
            "Nếu N <= kc thì chưa kịp gặp ngày Thứ Hai nào nên kết quả là 0.",
            "Ngược lại, tính số ngày Thứ Hai bằng công thức 1 + (N - 1 - kc) // 7 và in ra.",
        ],
        "solution": (
            "# Xác định vị trí ngày Thứ Hai đầu tiên rồi tính số lần xuất hiện trong O(1)\n"
            "dong = input().split()\n"
            "n = int(dong[0])\n"
            "w = int(dong[1])\n"
            "if w == 2:\n"
            "    kc = 0\n"
            "else:\n"
            "    kc = 9 - w\n"
            "if n <= kc:\n"
            "    print(0)\n"
            "else:\n"
            "    print(1 + (n - 1 - kc) // 7)"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "n = int(dong[0])\n"
            "w = int(dong[1])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 8", 1),
            ("10 8", 1),
            ("25 2", 1),
            ("10000 5", 1),
            ("6 3", 2),
            ("7 3", 2),
            ("1000000000 4", 2),
            ("999999999999 7", 2),
            ("1000000000000 2", 2),
            ("1000000000000 8", 2),
        ],
    },
    # 21. TG073
    {
        "id": "TG073",
        "title": "Cộng K ngày lớn từ đầu năm lịch Gregory",
        "filename": "CONGKNAMNGAY.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong giờ câu lạc bộ Thiên văn nhí tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "thầy giáo kể về những chuyến du hành của tàu vũ trụ kéo dài hàng trăm năm. "
            "Giả sử tàu rời bệ phóng đúng ngày mùng 1 tháng 1 của năm Y theo lịch Gregory "
            "và hành trình kéo dài thêm đúng K ngày nữa. Để biết chính xác thời điểm tàu hạ cánh, "
            "bạn Hoàng Phúc muốn xác định năm mới đạt tới và số thứ tự của ngày đó trong năm mới "
            "(tính từ 1 đến 365 với năm thường hoặc 366 với năm nhuận)."
        ),
        "requirement": (
            "Bắt đầu từ ngày mùng 1 tháng 1 của năm Y (ngày thứ 1 của năm Y), cộng thêm K ngày theo lịch Gregory. "
            "Tìm năm mới đạt tới và số thứ tự ngày trong năm mới đó (1..365 hoặc 1..366)."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương Y và K cách nhau dấu cách.",
        "outputDesc": (
            "In ra hai số nguyên cách nhau một dấu cách lần lượt là năm mới đạt tới "
            "và số thứ tự ngày trong năm mới đó."
        ),
        "constraints": "1900 <= Y <= 10^6; 1 <= K <= 10^11.",
        "subtests": [
            "Subtest 1 (40%): 1900 <= Y <= 2 500; 1 <= K <= 10^4.",
            "Subtest 2 (60%): 1900 <= Y <= 10^6; 1 <= K <= 10^11.",
        ],
        "examples": [
            {
                "input": "2023 365",
                "explanation": (
                    "Năm 2023 là năm thường có đúng 365 ngày. "
                    "Bắt đầu từ ngày 1/1/2023 rồi cộng thêm 365 ngày sẽ bước sang đúng ngày thứ 1 của năm 2024."
                ),
            },
            {
                "input": "2024 400",
                "explanation": (
                    "Năm 2024 là năm nhuận nên có 366 ngày, trừ đi 366 ngày sẽ sang ngày đầu tiên của năm 2025 "
                    "và còn dư 34 ngày để cộng tiếp. Kết quả là ngày thứ 35 của năm 2025."
                ),
            },
        ],
        "steps": [
            "Đọc năm bắt đầu Y và số ngày cần cộng thêm K.",
            "Nhận xét rằng mọi chu kỳ 400 năm liên tiếp theo lịch Gregory luôn có đúng 97 năm nhuận nên chứa đúng 146097 ngày.",
            "Nhảy nhanh theo chu kỳ 400 năm: tăng Y thêm (K // 146097) * 400 và lấy lại phần dư K %= 146097.",
            "Lặp trừ dần số ngày của từng năm hiện tại (366 nếu nhuận, 365 nếu thường) cho đến khi K nhỏ hơn số ngày năm hiện tại, rồi in Y và K + 1.",
        ],
        "solution": (
            "# Nhảy nhanh từng chu kỳ 400 năm (146097 ngày) rồi trừ từng năm còn lại\n"
            "dong = input().split()\n"
            "y = int(dong[0])\n"
            "k = int(dong[1])\n"
            "chu_ky = k // 146097\n"
            "y += chu_ky * 400\n"
            "k %= 146097\n"
            "while True:\n"
            "    nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "    ngay_nam = 366 if nhuan else 365\n"
            "    if k >= ngay_nam:\n"
            "        k -= ngay_nam\n"
            "        y += 1\n"
            "    else:\n"
            "        break\n"
            "print(y, k + 1)"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "y = int(dong[0])\n"
            "k = int(dong[1])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2023 364", 1),
            ("2023 365", 1),
            ("2024 400", 1),
            ("1900 10000", 1),
            ("2000 146097", 2),
            ("2024 365", 2),
            ("2024 366", 2),
            ("1900 500000", 2),
            ("2025 10000000000", 2),
            ("1000000 100000000000", 2),
        ],
    },
    # =========================================================================
    # NHÓM 4: ĐẾM TỔ HỢP (DT067 .. DT073)
    # =========================================================================
    # 22. DT067
    {
        "id": "DT067",
        "title": "Đếm số ba chữ số có đúng hai chữ số giống nhau",
        "filename": "SO3CS2GIONG.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê đánh số tủ gửi đồ cho học sinh khối ba đến khối năm "
            "bằng các số tự nhiên có đúng ba chữ số từ 100 đến N. Bạn Thanh Mai thích những chiếc tủ mang "
            "số đẹp kiểu song sinh, tức là trong ba chữ số của số tủ có đúng hai chữ số giống nhau còn "
            "chữ số thứ ba phải khác hai chữ số kia (như 101 hay 242, không tính 111 hay 222). "
            "Mai muốn đếm xem từ tủ 100 đến tủ N có bao nhiêu chiếc tủ mang số đẹp như vậy."
        ),
        "requirement": (
            "Cho số nguyên N (100 <= N <= 999). Đếm số lượng số tự nhiên trong đoạn [100, N] "
            "có đúng hai chữ số giống nhau và chữ số còn lại khác với hai chữ số đó."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng số thỏa mãn điều kiện.",
        "constraints": "100 <= N <= 999.",
        "subtests": [
            "Subtest 1 (40%): 100 <= N <= 300.",
            "Subtest 2 (60%): 100 <= N <= 999.",
        ],
        "examples": [
            {
                "input": "105",
                "explanation": (
                    "Trong các số từ 100 đến 105, chỉ có hai số thỏa mãn điều kiện là 100 (hai chữ số 0, một chữ số 1) "
                    "và 101 (hai chữ số 1, một chữ số 0). Vậy số lượng đếm được là 2."
                ),
            },
            {
                "input": "115",
                "explanation": (
                    "Từ 100 đến 115 có các số thỏa mãn là 100, 101, 110, 112, 113, 114 và 115. "
                    "Số 111 bị loại vì có cả ba chữ số giống nhau, nên tổng cộng có 7 số."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và khởi tạo biến đếm dem = 0.",
            "Duyệt từng số x từ 100 đến N, tách ba chữ số hàng trăm a, hàng chục b và hàng đơn vị c.",
            "Kiểm tra xem có đúng hai trong ba chữ số bằng nhau bằng cách kiểm tra tập hợp {a, b, c} có đúng 2 phần tử khác nhau.",
            "Nếu thỏa mãn thì tăng dem thêm 1, cuối cùng in giá trị dem.",
        ],
        "solution": (
            "# Duyệt từ 100 đến N và đếm các số có đúng 2 chữ số khác nhau trong 3 chữ số\n"
            "n = int(input())\n"
            "dem = 0\n"
            "for x in range(100, n + 1):\n"
            "    a = x // 100\n"
            "    b = (x // 10) % 10\n"
            "    c = x % 10\n"
            "    if len({a, b, c}) == 2:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100", 1),
            ("105", 1),
            ("115", 1),
            ("300", 1),
            ("333", 2),
            ("500", 2),
            ("777", 2),
            ("850", 2),
            ("998", 2),
            ("999", 2),
        ],
    },
    # 23. DT068
    {
        "id": "DT068",
        "title": "Tổng số cái bắt tay theo từng bàn",
        "filename": "BATTAYTHEOBAN.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật tại hội trường Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "các bạn học sinh từ nhiều lớp đến dự ngày hội giao lưu câu lạc bộ cờ vua. "
            "Hội trường được kê gọn gàng thành N chiếc bàn tròn, mỗi bàn xếp đúng K bạn ngồi quây quần. "
            "Trước khi bốc thăm thi đấu, hai bạn bất kỳ ngồi chung một bàn sẽ bắt tay làm quen với nhau "
            "đúng một lần, còn các bạn ở bàn khác nhau không bắt tay nhau. Bạn Minh Triết muốn tính tổng "
            "số cái bắt tay diễn ra khắp hội trường."
        ),
        "requirement": (
            "Cho N chiếc bàn, mỗi bàn có đúng K bạn. Hai bạn ngồi cùng bàn bắt tay nhau đúng một lần, "
            "hai bạn khác bàn không bắt tay nhau. Tính tổng số cái bắt tay trong toàn hội trường."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau dấu cách.",
        "outputDesc": "In ra một số nguyên dương là tổng số cái bắt tay.",
        "constraints": "1 <= N <= 10^4; 2 <= K <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 2 <= K <= 50.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 2 <= K <= 1 000.",
        ],
        "examples": [
            {
                "input": "3 4",
                "explanation": (
                    "Mỗi bàn có 4 bạn nên số cặp bắt tay trong một bàn là 4 * 3 / 2 = 6 cái. "
                    "Có 3 bàn như vậy nên tổng số cái bắt tay bằng 3 * 6 = 18."
                ),
            },
            {
                "input": "5 6",
                "explanation": (
                    "Ở mỗi bàn gồm 6 bạn, số cái bắt tay diễn ra là 6 * 5 / 2 = 15 cái. "
                    "Nhân với 5 bàn ta thu được tổng cộng 5 * 15 = 75 cái bắt tay."
                ),
            },
        ],
        "steps": [
            "Đọc số bàn N và số bạn ở mỗi bàn K.",
            "Tính số cặp bắt tay trong một bàn theo công thức tổ hợp chập 2 của K: mot_ban = K * (K - 1) // 2.",
            "Nhân kết quả đó với N bàn rồi in ra tổng số cái bắt tay.",
        ],
        "solution": (
            "# Mỗi bàn có K*(K-1)//2 cái bắt tay, nhân với N bàn\n"
            "dong = input().split()\n"
            "n = int(dong[0])\n"
            "k = int(dong[1])\n"
            "mot_ban = k * (k - 1) // 2\n"
            "print(n * mot_ban)"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "n = int(dong[0])\n"
            "k = int(dong[1])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 2", 1),
            ("3 4", 1),
            ("5 6", 1),
            ("50 50", 1),
            ("100 100", 2),
            ("500 200", 2),
            ("1234 567", 2),
            ("5000 1000", 2),
            ("9999 999", 2),
            ("10000 1000", 2),
        ],
    },
    # 24. DT069
    {
        "id": "DT069",
        "title": "Đếm đường đi ba hướng tránh chướng ngại",
        "filename": "DUONGDI3HUONG.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong sân vườn Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo lát một bảng ô vuông "
            "gồm M hàng và N cột cho trò chơi robot vượt chướng ngại vật. Những ô đặt chậu hoa ghi số 1 "
            "không thể đi qua, còn các ô trống ghi số 0. Robot xuất phát tại ô góc trên trái (1, 1) và cần "
            "tới ô góc dưới phải (M, N) bằng các bước sang phải, đi xuống hoặc đi chéo xuống phải. "
            "Bạn Anh Dũng muốn đếm số hành trình khác nhau lấy dư cho 10^9 + 7."
        ),
        "requirement": (
            "Cho lưới M x N gồm các ô 0 (đi được) và 1 (chướng ngại, ô (1, 1) và (M, N) luôn là 0). "
            "Từ (1, 1) đến (M, N), mỗi bước được đi sang phải (r, c+1), xuống dưới (r+1, c) hoặc chéo (r+1, c+1). "
            "Đếm số đường đi khác nhau chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương M và N cách nhau dấu cách. "
            "M dòng tiếp theo, mỗi dòng chứa N số (0 hoặc 1) cách nhau dấu cách."
        ),
        "outputDesc": "In ra số lượng đường đi tìm được chia lấy dư cho 10^9 + 7.",
        "constraints": "2 <= M, N <= 50; mỗi ô nhận giá trị 0 hoặc 1.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 8.",
            "Subtest 2 (60%): 2 <= M, N <= 50.",
        ],
        "examples": [
            {
                "input": "2 2\n0 0\n0 0",
                "explanation": (
                    "Trên lưới 2 x 2 không có chướng ngại, robot có thể đi phải rồi xuống, đi xuống rồi phải, "
                    "hoặc đi thẳng một bước chéo từ (1, 1) đến (2, 2). Tổng cộng có 3 đường đi."
                ),
            },
            {
                "input": "3 3\n0 0 0\n0 1 0\n0 0 0",
                "explanation": (
                    "Ô chính giữa (2, 2) bị chặn nên robot phải vòng qua nửa trên hoặc nửa dưới của bảng. "
                    "Mỗi phía có 2 đường đi (một đường chỉ đi thẳng và một đường dùng bước chéo), nên tổng cộng có 4 đường đi."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước M, N và ma trận lưới M x N.",
            "Tạo bảng quy hoạch động dp kích thước M x N, đặt dp[0][0] = 1 (số cách tới ô xuất phát).",
            "Duyệt lần lượt từng ô (i, j): nếu ô bị chặn thì dp[i][j] = 0, ngược lại cộng số cách từ tối đa ba ô liền trước (i-1, j), (i, j-1) và (i-1, j-1) rồi chia lấy dư 10^9 + 7.",
            "In ra kết quả dp[M - 1][N - 1].",
        ],
        "solution": (
            "# Quy hoạch động 2 chiều đếm số đường đi 3 hướng tránh ô chướng ngại\n"
            "mod = 1000000007\n"
            "dong1 = input().split()\n"
            "m = int(dong1[0])\n"
            "n = int(dong1[1])\n"
            "luoi = []\n"
            "for _ in range(m):\n"
            "    luoi.append(list(map(int, input().split())))\n"
            "dp = []\n"
            "for _ in range(m):\n"
            "    dp.append([0] * n)\n"
            "dp[0][0] = 1\n"
            "for i in range(m):\n"
            "    for j in range(n):\n"
            "        if luoi[i][j] == 1:\n"
            "            dp[i][j] = 0\n"
            "            continue\n"
            "        if i == 0 and j == 0:\n"
            "            continue\n"
            "        cach = 0\n"
            "        if i > 0:\n"
            "            cach += dp[i - 1][j]\n"
            "        if j > 0:\n"
            "            cach += dp[i][j - 1]\n"
            "        if i > 0 and j > 0:\n"
            "            cach += dp[i - 1][j - 1]\n"
            "        dp[i][j] = cach % mod\n"
            "print(dp[m - 1][n - 1])"
        ),
        "starterCode": (
            "dong1 = input().split()\n"
            "m = int(dong1[0])\n"
            "n = int(dong1[1])\n"
            "luoi = []\n"
            "for _ in range(m):\n"
            "    luoi.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 2\n0 0\n0 0", 1),
            ("3 3\n0 0 0\n0 1 0\n0 0 0", 1),
            (_dt069_grid(5, 6, [(1, 2), (2, 2), (3, 4)]), 1),
            (_dt069_grid(8, 8, [(2, 3), (4, 4), (5, 2), (6, 5)]), 1),
            (_dt069_grid(10, 10, [(0, 1), (1, 0), (1, 1)]), 2),
            (_dt069_grid(15, 20, [(i, i) for i in range(2, 13)]), 2),
            (_dt069_grid(25, 25, [(i, j) for i in range(25) for j in range(25) if (i + j) % 7 == 3 and (i, j) not in ((0, 0), (24, 24))]), 2),
            (_dt069_grid(40, 35, [(10, j) for j in range(5, 30)] + [(25, j) for j in range(2, 28)]), 2),
            (_dt069_grid(50, 50, []), 2),
            (_dt069_grid(50, 50, [(i, j) for i in range(50) for j in range(50) if (i * 3 + j * 5) % 11 == 4 and (i, j) not in ((0, 0), (49, 49))]), 2),
        ],
    },
    # 25. DT070
    {
        "id": "DT070",
        "title": "Đếm bộ ba có tổng là số chẵn",
        "filename": "BOBATONGCHAN.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều thứ ba tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, đội tuyển cờ vua và "
            "câu lạc bộ Toán học cùng tổ chức trò chơi ghép thẻ nhận quà. Trên bảng treo N tấm thẻ "
            "ghi các số nguyên dương theo thứ tự từ 1 đến N. Người chơi cần chọn ra đúng ba tấm thẻ ở "
            "ba vị trí khác nhau sao cho tổng ba số ghi trên đó là một số chẵn. Bạn Thu Hà muốn đếm "
            "tổng số bộ ba hợp lệ có thể chọn được ngay cả khi số lượng thẻ lên tới một trăm nghìn."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Đếm số bộ ba chỉ số 1 <= i < j < k <= N "
            "sao cho tổng a_i + a_j + a_k là một số chẵn."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N. "
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số lượng bộ ba có tổng chẵn.",
        "constraints": "3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n2 3 4 5 6",
                "explanation": (
                    "Dãy gồm 3 số chẵn (2, 4, 6) và 2 số lẻ (3, 5). "
                    "Ta chọn được 1 bộ ba toàn số chẵn là (2, 4, 6) và 3 bộ gồm 1 chẵn 2 lẻ, tổng cộng 4 bộ ba."
                ),
            },
            {
                "input": "6\n1 2 3 4 5 7",
                "explanation": (
                    "Dãy có 2 số chẵn và 4 số lẻ nên không lập được bộ ba nào toàn số chẵn. "
                    "Số cách chọn 1 số chẵn và 2 số lẻ là 2 * (4 * 3 / 2) = 12 bộ ba."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng N và dãy N số nguyên dương.",
            "Đếm số phần tử chẵn c và số phần tử lẻ l trong dãy.",
            "Tổng ba số là số chẵn khi cả ba đều chẵn (C(c, 3) cách) hoặc gồm đúng 1 số chẵn và 2 số lẻ (c * C(l, 2) cách).",
            "Tính kết quả c * (c - 1) * (c - 2) // 6 + c * l * (l - 1) // 2 rồi in ra màn hình.",
        ],
        "solution": (
            "# Tổng 3 số chẵn <=> (3 số chẵn) hoặc (1 số chẵn + 2 số lẻ)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "c = 0\n"
            "l = 0\n"
            "for x in a:\n"
            "    if x % 2 == 0:\n"
            "        c += 1\n"
            "    else:\n"
            "        l += 1\n"
            "kq = c * (c - 1) * (c - 2) // 6 + c * l * (l - 1) // 2\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n2 3 4 5 6", 1),
            ("6\n1 2 3 4 5 7", 1),
            ("4\n1 3 5 7", 1),
            (_dt070_arith(100, 1, 1), 1),
            (_dt070_arith(500, 2, 2), 2),
            (_dt070_arith(1000, 1, 2), 2),
            (_dt070_cyc(10000, [2, 3, 5, 8, 9]), 2),
            (_dt070_cyc(50000, [1000000, 999999, 888888, 777777]), 2),
            (_dt070_arith(100000, 1, 1), 2),
            (_dt070_cyc(100000, [4, 6, 8]), 2),
        ],
    },
    # 26. DT071
    {
        "id": "DT071",
        "title": "Đếm cách tách số thành tổng các số lẻ",
        "filename": "TACHKEOLE.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong lễ hội trung thu ở Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, "
            "cô giáo có đúng N chiếc kẹo dẻo muốn chia vào các gói nhỏ sao cho mỗi gói đều chứa "
            "một số lẻ chiếc kẹo (như 1, 3 hay 5 chiếc). Hai cách chia được xem là giống nhau nếu "
            "chúng chỉ khác nhau thứ tự sắp xếp các gói kẹo, chẳng hạn 3 + 1 và 1 + 3 chỉ tính là một cách. "
            "Bạn Phương Linh tò mò muốn đếm xem với N chiếc kẹo có tất cả bao nhiêu cách chia khác nhau, "
            "lấy phần dư khi chia cho 10^9 + 7."
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số cách tách N thành tổng các số nguyên dương lẻ "
            "(không phân biệt thứ tự các số hạng), in kết quả chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số cách tách N thành tổng các số lẻ chia lấy dư cho 10^9 + 7.",
        "constraints": "2 <= N <= 300.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 20.",
            "Subtest 2 (60%): 2 <= N <= 300.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Số 5 có đúng ba cách tách thành tổng các số nguyên dương lẻ là 5, 3 + 1 + 1 và 1 + 1 + 1 + 1 + 1. "
                    "Do đó số cách tách bằng 3."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Số 6 có bốn cách tách không phân biệt thứ tự gồm 5 + 1, 3 + 3, 3 + 1 + 1 + 1 và sáu số 1 cộng lại. "
                    "Vậy kết quả cần tìm là 4."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và tạo mảng quy hoạch động dp độ dài N + 1 với dp[0] = 1.",
            "Duyệt từng số lẻ le trong các giá trị 1, 3, 5, ... không vượt quá N.",
            "Với mỗi số lẻ le, duyệt tổng s tăng dần từ le đến N và cộng dồn dp[s] = (dp[s] + dp[s - le]) % (10^9 + 7).",
            "Sau khi xét hết các số lẻ, in ra giá trị dp[N].",
        ],
        "solution": (
            "# Quy hoạch động 1 chiều duyệt từng số lẻ 1, 3, 5, ... để không tính trùng thứ tự\n"
            "mod = 1000000007\n"
            "n = int(input())\n"
            "dp = [0] * (n + 1)\n"
            "dp[0] = 1\n"
            "for le in range(1, n + 1, 2):\n"
            "    for s in range(le, n + 1):\n"
            "        dp[s] = (dp[s] + dp[s - le]) % mod\n"
            "print(dp[n])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("5", 1),
            ("6", 1),
            ("20", 1),
            ("35", 2),
            ("50", 2),
            ("100", 2),
            ("180", 2),
            ("250", 2),
            ("300", 2),
        ],
    },
    # 27. DT072
    {
        "id": "DT072",
        "title": "Sơn màu N cột cờ liền kề khác màu",
        "filename": "TOCOKMAU.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trước ngày hội thể thao học sinh tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "các thầy cô dự định sơn trang trí N cột cờ xếp thẳng thành một hàng ngang dọc lối vào. "
            "Nhà trường chuẩn bị sẵn K màu sơn tươi sáng khác nhau để mỗi cột được sơn đúng một màu. "
            "Nhằm tạo vẻ nổi bật hài hòa, hai cột đứng cạnh nhau không bao giờ được sơn trùng màu. "
            "Bạn Thiên Phúc muốn đếm tổng số cách sơn hợp lệ cho N cột cờ theo modulo 10^9 + 7 "
            "ngay cả khi N lên tới 10^12."
        ),
        "requirement": (
            "Cho N cột cờ xếp thành hàng ngang và K màu sơn khác nhau. "
            "Đếm số cách sơn mỗi cột đúng một màu sao cho hai cột liền kề luôn khác màu, chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau dấu cách.",
        "outputDesc": "In ra số cách sơn hợp lệ chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^12; 2 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4; 2 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 2 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "3 3",
                "explanation": (
                    "Cột cờ thứ nhất có 3 cách chọn màu, cột thứ hai có 2 cách chọn khác cột đầu "
                    "và cột thứ ba cũng có 2 cách chọn khác cột giữa. Tổng số cách sơn là 3 * 2 * 2 = 12."
                ),
            },
            {
                "input": "4 2",
                "explanation": (
                    "Với 2 màu sơn, khi đã chọn màu cho cột đầu tiên thì màu của ba cột sau bị cố định xen kẽ hoàn toàn. "
                    "Vì cột đầu có 2 lựa chọn nên tổng cộng chỉ có 2 * 1 * 1 * 1 = 2 cách sơn."
                ),
            },
        ],
        "steps": [
            "Đọc số cột cờ N và số màu sơn K.",
            "Nhận xét quy tắc nhân: cột đầu tiên có K cách chọn, mỗi cột trong N - 1 cột còn lại có đúng K - 1 cách chọn khác cột ngay trước nó.",
            "Suy ra tổng số cách sơn bằng K * (K - 1)^(N - 1) mod (10^9 + 7).",
            "Dùng hàm pow(K - 1, N - 1, MOD) để tính lũy thừa nhanh theo modulo rồi nhân với K % MOD và in kết quả.",
        ],
        "solution": (
            "# Quy tắc nhân: cột đầu K cách, N-1 cột sau mỗi cột (K-1) cách\n"
            "mod = 1000000007\n"
            "dong = input().split()\n"
            "n = int(dong[0])\n"
            "k = int(dong[1])\n"
            "kq = (k % mod) * pow((k - 1) % mod, n - 1, mod) % mod\n"
            "print(kq)"
        ),
        "starterCode": (
            "dong = input().split()\n"
            "n = int(dong[0])\n"
            "k = int(dong[1])\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 5", 1),
            ("3 3", 1),
            ("4 2", 1),
            ("10000 1000", 1),
            ("1 1000000000", 2),
            ("2 1000000000", 2),
            ("1000000 5", 2),
            ("123456789012 999999937", 2),
            ("1000000000000 2", 2),
            ("1000000000000 1000000000", 2),
        ],
    },
    # 28. DT073
    {
        "id": "DT073",
        "title": "Đếm xâu có số chữ cái A và B đều chẵn",
        "filename": "XAUABCHAN.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi sinh hoạt câu lạc bộ mật mã nhí của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô giáo hướng dẫn học sinh tạo các mã khóa dài N ký tự chỉ gồm bốn chữ cái A, B, C và D. "
            "Một mã khóa đạt chuẩn cân bằng kép khi số lần xuất hiện của A là số chẵn đồng thời "
            "số lần xuất hiện của B cũng là số chẵn (số 0 vẫn là số chẵn). "
            "Bạn Bảo Châu muốn đếm số mã khóa hợp lệ độ dài N đến 10^12 theo modulo 10^9 + 7."
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số xâu độ dài N chỉ gồm các chữ cái A, B, C, D sao cho "
            "số lượng chữ cái A là số chẵn và số lượng chữ cái B cũng là số chẵn, chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số xâu thỏa mãn điều kiện chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "2",
                "explanation": (
                    "Với độ dài 2, các xâu không chứa A và B gồm CC, CD, DC, DD (4 xâu). "
                    "Ngoài ra có hai xâu AA và BB thỏa mãn số lượng A và B đều chẵn, nên tổng cộng có 6 xâu."
                ),
            },
            {
                "input": "3",
                "explanation": (
                    "Với độ dài 3, có 8 xâu chỉ gồm C và D, 6 xâu chứa đúng hai chữ A cùng một chữ C hoặc D, "
                    "và 6 xâu chứa đúng hai chữ B cùng một chữ C hoặc D. Tổng số xâu hợp lệ là 8 + 6 + 6 = 20."
                ),
            },
        ],
        "steps": [
            "Đọc độ dài xâu N và đặt hằng số MOD = 10^9 + 7.",
            "Từ phép đếm tính chẵn lẻ của A và B trên tập 4 chữ cái, suy ra công thức đóng cho số xâu hợp lệ độ dài N >= 1 là 4^(N - 1) + 2^(N - 1).",
            "Tính hai lũy thừa theo modulo bằng hàm pow(4, N - 1, MOD) và pow(2, N - 1, MOD).",
            "Cộng hai giá trị vừa tính rồi lấy phần dư cho MOD và in kết quả.",
        ],
        "solution": (
            "# Công thức đóng cho số xâu gồm A,B,C,D có số A chẵn và số B chẵn: 4^(N-1) + 2^(N-1)\n"
            "mod = 1000000007\n"
            "n = int(input())\n"
            "p4 = pow(4, n - 1, mod)\n"
            "p2 = pow(2, n - 1, mod)\n"
            "print((p4 + p2) % mod)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("3", 1),
            ("10", 1),
            ("11", 2),
            ("50", 2),
            ("1000", 2),
            ("1000000", 2),
            ("987654321012", 2),
            ("1000000000000", 2),
        ],
    },
]
