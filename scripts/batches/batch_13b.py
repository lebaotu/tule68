# -*- coding: utf-8 -*-
"""
Đợt 13b: 29 bài gốc mới cho ngân hàng Tin học trẻ Bảng A (Python)
Gồm 4 chuyên đề:
- day-so: DS074..DS081 (8 bài)
- chu-ky: CK074..CK080 (7 bài)
- thoi-gian: TG074..TG080 (7 bài)
- dem-to-hop: DT074..DT080 (7 bài)
"""


def _ck076_case(unit, reps, l_pos, r_pos):
    return f"{unit * reps}\n{l_pos} {r_pos}"


def _ck078_case(u1, r1, u2, r2, flip_pos=None, flip_ch=None):
    a = u1 * r1
    b = u2 * r2
    if flip_pos is not None:
        b = b[:flip_pos] + flip_ch + b[flip_pos + 1:]
    return f"{a}\n{b}"


def _ck079_cyc(p, l_pos, r_pos, pat):
    k = len(pat)
    vals = [str(pat[i % k]) for i in range(p)]
    return f"{p} {l_pos} {r_pos}\n" + " ".join(vals)


def _ck079_arith(p, l_pos, r_pos, start, step):
    vals = [str(start + i * step) for i in range(p)]
    return f"{p} {l_pos} {r_pos}\n" + " ".join(vals)


def _dt078_cyc(n, pat):
    k = len(pat)
    vals = [str(pat[i % k]) for i in range(n)]
    return f"{n}\n" + " ".join(vals)


def _dt078_arith(n, start, step):
    vals = [str(start + i * step) for i in range(n)]
    return f"{n}\n" + " ".join(vals)


PROBLEMS = [
    # =========================================================================
    # NHÓM 1: DÃY SỐ (DS074 .. DS081)
    # =========================================================================
    # 1. DS074
    {
        "id": "DS074",
        "title": "Tổng các số chính phương chẵn không vượt quá N",
        "filename": "TONGCPCHAN.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng thứ hai tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo mang vào lớp "
            "những tấm thảm vuông lớn có cạnh là các số chẵn 2, 4, 6, 8 ô vuông đơn vị. "
            "Diện tích của các tấm thảm lần lượt là 4, 16, 36, 64 ô vuông và cứ tăng dần như thế. "
            "Để trang trí hành lang trưng bày tranh vẽ, nhóm của bạn Bảo Nam chỉ chọn những tấm thảm "
            "có diện tích không vượt quá N ô vuông. "
            "Bảo Nam muốn cộng nhanh tổng diện tích của tất cả các tấm thảm đạt điều kiện để dự trù keo dán."
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính tổng tất cả các số chính phương chẵn (4, 16, 36, 64, ...) "
            "không vượt quá N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng các số chính phương chẵn không vượt quá N.",
        "constraints": "4 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 4 <= N <= 1 000.",
            "Subtest 2 (60%): 4 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "20",
                "explanation": (
                    "Không vượt quá 20 chỉ có hai số chính phương chẵn là 4 (bằng 2*2) và 16 (bằng 4*4). "
                    "Cộng hai số này lại ta thu được tổng bằng 4 + 16 = 20."
                ),
            },
            {
                "input": "64",
                "explanation": (
                    "Các số chính phương chẵn không vượt quá 64 gồm 4, 16, 36 và 64 tương ứng với bình phương của 2, 4, 6 và 8. "
                    "Tổng của bốn số này bằng 4 + 16 + 36 + 64 = 120."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo biến tong = 0, cạnh chẵn đầu tiên c = 2.",
            "Lặp khi c * c <= N: cộng c * c vào biến tong rồi tăng c thêm 2 để sang số chẵn tiếp theo.",
            "Khi vòng lặp dừng, in ra giá trị biến tong.",
        ],
        "solution": (
            "# Duyệt các số chẵn c = 2, 4, 6, ... sao cho c * c <= N và cộng dồn c * c\n"
            "n = int(input())\n"
            "tong = 0\n"
            "canh = 2\n"
            "while canh * canh <= n:\n"
            "    tong += canh * canh\n"
            "    canh += 2\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4", 1),
            ("20", 1),
            ("64", 1),
            ("1000", 1),
            ("1024", 2),
            ("5000", 2),
            ("25000", 2),
            ("100000", 2),
            ("500000", 2),
            ("1000000", 2),
        ],
    },
    # 2. DS075
    {
        "id": "DS075",
        "title": "Số hạng và tổng dãy có hiệu tăng dần đều",
        "filename": "DAYHIEUTANG.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ ba ở phòng thực hành Tin học Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, "
            "thầy giáo viết lên bảng một dãy số mở đầu bằng 1, 2, 4, 7, 11, 16. "
            "Bạn Quỳnh Anh nhanh chóng phát hiện khoảng cách giữa hai số kề nhau lần lượt là 1, 2, 3, 4, 5 "
            "và cứ tăng thêm 1 đơn vị sau mỗi bước. "
            "Trong bài tập nhóm, tổ của Quỳnh Anh được giao tìm giá trị của phần tử đứng ở vị trí thứ N "
            "cùng tổng của N phần tử đầu tiên để kiểm chứng công thức vừa tìm ra."
        ),
        "requirement": (
            "Xét dãy số 1, 2, 4, 7, 11, 16, ... với số hạng thứ k được xác định bởi a_k = 1 + k*(k - 1)/2. "
            "Cho số nguyên dương N, tìm số hạng thứ N và tổng của N số hạng đầu tiên."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số hạng thứ N và tổng N số hạng đầu tiên.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Bốn số hạng đầu tiên của dãy lần lượt là 1, 2, 4 và 7 nên số hạng thứ tư bằng 7. "
                    "Tổng của bốn số hạng này bằng 1 + 2 + 4 + 7 = 14."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Sáu số hạng đầu tiên là 1, 2, 4, 7, 11 và 16 nên số hạng thứ sáu có giá trị 16. "
                    "Cộng cả sáu số hạng lại ta được 1 + 2 + 4 + 7 + 11 + 16 = 41."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N từ đầu vào.",
            "Tính số hạng thứ N theo công thức so_n = 1 + N * (N - 1) // 2.",
            "Tính tổng N số hạng đầu theo công thức tong = N + (N - 1) * N * (N + 1) // 6.",
            "In ra hai giá trị so_n và tong trên cùng một dòng cách nhau một dấu cách.",
        ],
        "solution": (
            "# Áp dụng công thức trực tiếp cho số hạng thứ N và tổng N số hạng đầu tiên\n"
            "n = int(input())\n"
            "so_n = 1 + n * (n - 1) // 2\n"
            "tong = n + (n - 1) * n * (n + 1) // 6\n"
            "print(so_n, tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("4", 1),
            ("6", 1),
            ("1000", 1),
            ("1001", 2),
            ("2500", 2),
            ("10000", 2),
            ("35000", 2),
            ("75000", 2),
            ("100000", 2),
        ],
    },
    # 3. DS076
    {
        "id": "DS076",
        "title": "Kiểm tra số Pronic",
        "filename": "SOPRONIC.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt câu lạc bộ Khoa học tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "các bạn nhỏ chơi trò xếp bi thủy tinh thành hình chữ nhật đặc kín. "
            "Một số viên bi N được gọi là số Pronic nếu xếp được thành đúng k hàng và k + 1 cột, "
            "tức là tích hai số nguyên dương liên tiếp như 2, 6, 12, 20 hay 30. "
            "Bạn Nhật Minh vừa nhận một túi gồm N viên bi tròn màu xanh và muốn kiểm tra nhanh "
            "xem N có phải số Pronic để xếp hình chữ nhật chuẩn hay không."
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem N có biểu diễn được dưới dạng tích hai số nguyên dương "
            "liên tiếp k * (k + 1) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số Pronic, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Ta phân tích được 12 = 3 * 4, đúng là tích của hai số nguyên dương liên tiếp 3 và 4. "
                    "Do đó 12 là số Pronic nên chương trình in YES."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Ta có 3 * 4 = 12 nhỏ hơn 15 trong khi 4 * 5 = 20 lại lớn hơn 15. "
                    "Không có cặp số nguyên dương liên tiếp nào có tích bằng 15 nên in NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và ước lượng k = int(N ** 0.5) (vì k < sqrt(N) < k + 1 khi N = k * (k + 1)).",
            "Điều chỉnh k tăng hoặc giảm từng đơn vị nếu cần sao cho k * (k + 1) tiến sát N nhất.",
            "Kiểm tra nếu k >= 1 và k * (k + 1) == N thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Ước lượng k gần căn bậc hai của N rồi kiểm tra chính xác tích k * (k + 1) == N\n"
            "n = int(input())\n"
            "k = int(n ** 0.5)\n"
            "while k * (k + 1) < n:\n"
            "    k += 1\n"
            "while k > 1 and k * (k + 1) > n:\n"
            "    k -= 1\n"
            "if k >= 1 and k * (k + 1) == n:\n"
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
            ("12", 1),
            ("15", 1),
            ("992", 1),
            ("1000", 2),
            ("2550", 2),
            ("99900", 2),
            ("500000", 2),
            ("999000", 2),
            ("1000000", 2),
        ],
    },
    # 4. DS077
    {
        "id": "DS077",
        "title": "Tổng dãy truy hồi nhân ba trừ một",
        "filename": "TONGDAY3TRU1.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng thứ năm ở lớp Tin học Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, "
            "cô giáo nêu bài toán đếm số mảnh giấy origami gấp qua nhiều vòng. "
            "Ở vòng đầu tiên cả lớp gấp 2 mảnh giấy, từ vòng thứ hai trở đi số mảnh giấy ở vòng mới "
            "luôn bằng ba lần số mảnh vòng trước bớt đi 1 mảnh. "
            "Vì số lượng tăng rất nhanh, cô giáo quy ước lấy phần dư khi chia cho 10^9 + 7. "
            "Bạn Gia Bảo cần tính tổng số mảnh giấy qua N vòng đầu theo phép chia dư này."
        ),
        "requirement": (
            "Xét dãy truy hồi a_1 = 2 và a_k = (3 * a_{k-1} - 1) mod (10^9 + 7) với k >= 2. "
            "Cho số nguyên dương N, tính tổng (a_1 + a_2 + ... + a_N) mod (10^9 + 7)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là phần dư của tổng N số hạng đầu khi chia cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Ba số hạng đầu tiên được tính lần lượt là a_1 = 2, a_2 = 3*2 - 1 = 5 và a_3 = 3*5 - 1 = 14. "
                    "Tổng của ba số hạng này là 2 + 5 + 14 = 21."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Năm số hạng đầu lần lượt là 2, 5, 14, 41 và 122 theo công thức nhân 3 rồi trừ 1. "
                    "Cộng năm số hạng lại ta nhận được 2 + 5 + 14 + 41 + 122 = 184."
                ),
            },
        ],
        "steps": [
            "Đọc N, đặt hằng số MOD = 1000000007, khởi tạo số hạng hiện tại cur = 2 và tổng tong = 2.",
            "Dùng vòng lặp chạy từ bước 2 đến N: cập nhật cur = (3 * cur - 1) % MOD.",
            "Sau mỗi lần cập nhật cur, cộng dồn vào tổng theo phép chia dư tong = (tong + cur) % MOD.",
            "Kết thúc vòng lặp, in giá trị tong ra màn hình.",
        ],
        "solution": (
            "# Tính lần lượt từng số hạng a_k và cộng dồn tổng theo modulo 10^9 + 7\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "cur = 2\n"
            "tong = 2\n"
            "for _ in range(2, n + 1):\n"
            "    cur = (3 * cur - 1) % mod\n"
            "    tong = (tong + cur) % mod\n"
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
            ("20", 1),
            ("50", 2),
            ("500", 2),
            ("5000", 2),
            ("25000", 2),
            ("75000", 2),
            ("100000", 2),
        ],
    },
    # 5. DS078
    {
        "id": "DS078",
        "title": "Đếm số lẻ và số chẵn trong dãy Fibonacci",
        "filename": "CHANLEFIBONACCI.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ ngoại khóa Toán ở Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, "
            "cô giáo giới thiệu dãy Fibonacci mở đầu bằng 1, 1, 2, 3, 5, 8, 13, 21. "
            "Bạn Khánh Vy tô đỏ các số lẻ và tô xanh các số chẵn rồi nhận ra "
            "tính chẵn lẻ của dãy lặp đều đặn theo từng bộ ba gồm hai số lẻ nối tiếp một số chẵn. "
            "Khi xét tới N số hạng đầu tiên với N rất lớn, Khánh Vy muốn xác định thật nhanh "
            "số lượng số lẻ và số lượng số chẵn của dãy."
        ),
        "requirement": (
            "Trong N số hạng đầu tiên của dãy Fibonacci (1, 1, 2, 3, 5, 8, ...), "
            "hãy đếm số lượng số hạng lẻ và số lượng số hạng chẵn."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số lượng số lẻ và số lượng số chẵn.",
        "constraints": "3 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 50.",
            "Subtest 2 (60%): 3 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Năm số Fibonacci đầu tiên là 1, 1, 2, 3, 5. "
                    "Trong đó có 4 số lẻ (1, 1, 3, 5) và 1 số chẵn (2) nên in ra 4 1."
                ),
            },
            {
                "input": "7",
                "explanation": (
                    "Bảy số Fibonacci đầu tiên gồm 1, 1, 2, 3, 5, 8, 13. "
                    "Ta đếm được 5 số lẻ và 2 số chẵn (2 và 8) nên kết quả là 5 2."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và nhận xét tính chẵn lẻ của dãy Fibonacci lặp chu kỳ 3: Lẻ, Lẻ, Chẵn.",
            "Tính số nhóm đầy đủ gồm 3 số hạng là nhom = N // 3 và số phần tử dư ở cuối là du = N % 3.",
            "Mỗi nhóm 3 phần tử có đúng 1 số chẵn và 2 số lẻ; các phần tử dư (chỉ có 0, 1 hoặc 2 số) đều là số lẻ.",
            "Suy ra so_chan = nhom và so_le = nhom * 2 + du, rồi in ra so_le và so_chan.",
        ],
        "solution": (
            "# Tính chẵn lẻ của dãy Fibonacci lặp chu kỳ 3: (Lẻ, Lẻ, Chẵn)\n"
            "n = int(input())\n"
            "nhom = n // 3\n"
            "du = n % 3\n"
            "so_chan = nhom\n"
            "so_le = nhom * 2 + du\n"
            "print(so_le, so_chan)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("5", 1),
            ("7", 1),
            ("50", 1),
            ("100", 2),
            ("999", 2),
            ("10000", 2),
            ("250001", 2),
            ("777776", 2),
            ("1000000", 2),
        ],
    },
    # 6. DS079
    {
        "id": "DS079",
        "title": "Tổng bội của K không chia hết cho K bình phương",
        "filename": "BOIKKHONGK2.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chiều thứ sáu tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, câu lạc bộ Tin học "
            "tổ chức thử thách chọn mã số vé dự thưởng từ 1 đến N. "
            "Những tấm vé hợp lệ phải mang số chia hết cho K để qua vòng sơ loại, "
            "nhưng lại không được chia hết cho K bình phương vì những vé đó thuộc nhóm đặc biệt khác. "
            "Với giới hạn N lên tới hàng nghìn tỷ, việc duyệt từng mã vé sẽ mất rất nhiều thời gian. "
            "Bạn Hoàng Quân cần tìm cách tính tổng toàn bộ các mã vé hợp lệ chỉ bằng vài phép tính cơ bản."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. Tính tổng tất cả các số nguyên dương không vượt quá N "
            "chia hết cho K nhưng không chia hết cho K^2."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng các số thỏa mãn yêu cầu.",
        "constraints": "1 <= N <= 10^12; 2 <= K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4; 2 <= K <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 2 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "10 2",
                "explanation": (
                    "Không vượt quá 10 có các bội của 2 là 2, 4, 6, 8, 10 với tổng bằng 30. "
                    "Bỏ đi các bội của 4 là 4 và 8 (tổng 12), ta còn 2 + 6 + 10 = 18."
                ),
            },
            {
                "input": "30 3",
                "explanation": (
                    "Các bội của 3 từ 1 đến 30 có tổng bằng 165, trong đó các bội của 9 gồm 9, 18, 27 có tổng bằng 54. "
                    "Lấy hiệu hai tổng này ta nhận được 165 - 54 = 111."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương N và K.",
            "Tính số lượng bội của K không vượt quá N là c1 = N // K và tổng các bội đó là s1 = K * c1 * (c1 + 1) // 2.",
            "Đặt k2 = K * K, tính số lượng bội của k2 là c2 = N // k2 và tổng các bội của k2 là s2 = k2 * c2 * (c2 + 1) // 2.",
            "Hiệu s1 - s2 chính là tổng các số chia hết cho K nhưng không chia hết cho K^2; in kết quả ra màn hình.",
        ],
        "solution": (
            "# Lấy tổng các bội của K trừ đi tổng các bội của K^2 trong đoạn [1, N]\n"
            "n, k = map(int, input().split())\n"
            "c1 = n // k\n"
            "s1 = k * c1 * (c1 + 1) // 2\n"
            "k2 = k * k\n"
            "c2 = n // k2\n"
            "s2 = k2 * c2 * (c2 + 1) // 2\n"
            "print(s1 - s2)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 2", 1),
            ("30 3", 1),
            ("5 7", 1),
            ("10000 100", 1),
            ("1000000 13", 2),
            ("1000000000 1000", 2),
            ("123456789012 97", 2),
            ("999999999999 99991", 2),
            ("1000000000000 100000", 2),
            ("1000000000000 2", 2),
        ],
    },
    # 7. DS080
    {
        "id": "DS080",
        "title": "Số thứ N chia hết cho ít nhất một trong ba số",
        "filename": "BOITHUN_ABC.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sáng thứ bảy ở Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, ba nhóm học sinh "
            "cùng đánh dấu các mốc số nguyên dương trên một trục số rất dài. "
            "Nhóm Một đánh dấu tất cả các bội của A, nhóm Hai đánh dấu các bội của B "
            "còn nhóm Ba đánh dấu các bội của C. "
            "Sau đó các số có ít nhất một dấu đánh được gom chung thành một dãy duy nhất xếp tăng dần không trùng lặp. "
            "Bạn Thiện Nhân muốn xác định thật nhanh số đứng ở đúng vị trí thứ N trong dãy hợp nhất đó."
        ),
        "requirement": (
            "Xếp tăng dần tất cả các số nguyên dương chia hết cho ít nhất một trong ba số nguyên dương A, B, C. "
            "Tìm số đứng ở vị trí thứ N trong dãy này."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương A, B, C và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số hạng thứ N của dãy.",
        "constraints": "1 <= A, B, C <= 10^4; 1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 100; 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^4; 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "2 3 5 10",
                "explanation": (
                    "Mười số nguyên dương đầu tiên chia hết cho ít nhất một trong các số 2, 3, 5 là "
                    "2, 3, 4, 5, 6, 8, 9, 10, 12, 14. "
                    "Vì vậy số đứng ở vị trí thứ 10 là 14."
                ),
            },
            {
                "input": "3 4 6 7",
                "explanation": (
                    "Các số chia hết cho 3, 4 hoặc 6 xếp tăng dần bắt đầu bằng 3, 4, 6, 8, 9, 12, 15. "
                    "Số đứng ở vị trí thứ 7 trong dãy này là 15."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số A, B, C, N rồi dùng thuật toán Euclid tính các bội chung nhỏ nhất ab = BCNN(A, B), bc = BCNN(B, C), ac = BCNN(A, C) và abc = BCNN(ab, C).",
            "Với mỗi số X, đếm số lượng số hợp lệ không vượt quá X theo nguyên lý bao hàm - loại trừ: X//A + X//B + X//C - X//ab - X//bc - X//ac + X//abc.",
            "Tìm kiếm nhị phân trên đoạn [1, min(A, B, C) * N] để tìm giá trị X nhỏ nhất có số lượng phần tử hợp lệ đạt ít nhất N.",
            "In ra giá trị X tìm được khi kết thúc tìm kiếm nhị phân.",
        ],
        "solution": (
            "# Tính các BCNN bằng thuật toán Euclid rồi tìm kiếm nhị phân theo bao hàm - loại trừ\n"
            "a, b, c, n = map(int, input().split())\n"
            "x, y = a, b\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "ab = a // x * b\n"
            "x, y = b, c\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "bc = b // x * c\n"
            "x, y = a, c\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "ac = a // x * c\n"
            "x, y = ab, c\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "abc = ab // x * c\n"
            "lo = 1\n"
            "hi = min(a, b, c) * n\n"
            "while lo < hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    dem = mid // a + mid // b + mid // c - mid // ab - mid // bc - mid // ac + mid // abc\n"
            "    if dem >= n:\n"
            "        hi = mid\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "print(lo)"
        ),
        "starterCode": (
            "a, b, c, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 5 10", 1),
            ("3 4 6 7", 1),
            ("1 5 9 100", 1),
            ("12 18 30 10000", 1),
            ("7 11 13 1000000", 2),
            ("100 200 300 1000000000", 2),
            ("997 991 983 10000000000", 2),
            ("10000 9999 9998 100000000000", 2),
            ("3 5 7 1000000000000", 2),
            ("10000 10000 10000 1000000000000", 2),
        ],
    },
    # 8. DS081
    {
        "id": "DS081",
        "title": "Tổng dãy lặp bậc thang giới hạn lớn",
        "filename": "TONGBACTHANG_LON.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chiều chủ nhật tại khu đọc sách cộng đồng ở phường Hòa Xuân, bạn Minh Thư quan sát "
            "một dãy thẻ điểm xếp hình bậc thang rất thú vị: số 1 xuất hiện một lần, "
            "số 2 xuất hiện hai lần, số 3 xuất hiện ba lần, số 4 xuất hiện bốn lần và tiếp nối mãi. "
            "Trong trò chơi đố vui trực tuyến, người chơi phải cộng nhanh N thẻ đầu tiên "
            "rồi chia lấy dư cho 10^9 + 7. "
            "Vì N có thể tới một triệu tỷ, Minh Thư cần gộp trọn từng bậc số để tính ngay lập tức."
        ),
        "requirement": (
            "Cho dãy số lặp bậc thang 1, 2, 2, 3, 3, 3, 4, 4, 4, 4, ... (số k xuất hiện đúng k lần). "
            "Tính tổng N số hạng đầu tiên của dãy chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng N số hạng đầu tiên chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Năm số hạng đầu tiên của dãy lặp bậc thang là 1, 2, 2, 3 và 3. "
                    "Cộng năm số hạng này lại ta nhận được 1 + 2 + 2 + 3 + 3 = 11."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Mười số hạng đầu tiên gồm trọn bốn bậc từ 1 đến 4 là 1, 2, 2, 3, 3, 3, 4, 4, 4, 4. "
                    "Tổng của chúng bằng 1*1 + 2*2 + 3*3 + 4*4 = 1 + 4 + 9 + 16 = 30."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và đặt MOD = 1000000007.",
            "Tìm kiếm nhị phân số nguyên k lớn nhất sao cho k * (k + 1) // 2 <= N (k bậc đầy đủ đầu tiên).",
            "Tổng của k bậc đầy đủ bằng 1^2 + 2^2 + ... + k^2 = k * (k + 1) * (2 * k + 1) // 6.",
            "Số phần tử dư còn lại là du = N - k * (k + 1) // 2, mỗi phần tử mang giá trị k + 1; cộng du * (k + 1) vào tổng rồi lấy dư MOD.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân số bậc đầy đủ k rồi áp dụng công thức tổng bình phương\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "lo = 0\n"
            "hi = 200000000\n"
            "while lo < hi:\n"
            "    mid = (lo + hi + 1) // 2\n"
            "    if mid * (mid + 1) // 2 <= n:\n"
            "        lo = mid\n"
            "    else:\n"
            "        hi = mid - 1\n"
            "k = lo\n"
            "du = n - k * (k + 1) // 2\n"
            "tong_day = k * (k + 1) * (2 * k + 1) // 6\n"
            "ket_qua = (tong_day + du * (k + 1)) % mod\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("5", 1),
            ("10", 1),
            ("10000", 1),
            ("1000000", 2),
            ("500000500000", 2),
            ("1000000000000", 2),
            ("123456789012345", 2),
            ("999999999999999", 2),
            ("1000000000000000", 2),
        ],
    },
    # =========================================================================
    # NHÓM 2: CHU KỲ (CK074 .. CK080)
    # =========================================================================
    # 9. CK074
    {
        "id": "CK074",
        "title": "Lịch trực thư viện chu kỳ 12 ngày",
        "filename": "TRUCTHUVIEN12.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Đầu học kỳ mới tại thư viện Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "bốn bạn cộng tác viên AN, BINH, CHI và DUNG chia nhau luân phiên sắp xếp sách báo. "
            "Cô thủ thư phân công mỗi bạn trực liên tiếp đúng 3 ngày rồi chuyển sang người kế tiếp: "
            "ngày 1 đến 3 là AN, ngày 4 đến 6 là BINH, ngày 7 đến 9 là CHI, "
            "ngày 10 đến 12 là DUNG và từ ngày 13 lại quay về AN. "
            "Cô thủ thư muốn tra cứu nhanh tên bạn trực vào ngày hoạt động thứ N."
        ),
        "requirement": (
            "Bốn bạn AN, BINH, CHI, DUNG luân phiên trực theo chu kỳ 12 ngày, mỗi bạn trực liên tiếp 3 ngày. "
            "Cho số nguyên dương N, xác định tên bạn trực vào ngày thứ N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra tên bạn trực vào ngày thứ N (một trong bốn chuỗi AN, BINH, CHI, DUNG).",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Ba ngày đầu tiên (ngày 1, 2, 3) do AN trực, còn ba ngày tiếp theo (ngày 4, 5, 6) do BINH phụ trách. "
                    "Do đó vào ngày thứ 5, người trực thư viện là BINH."
                ),
            },
            {
                "input": "22",
                "explanation": (
                    "Chu kỳ 12 ngày lặp trọn một lượt sau ngày 12 nên ngày 22 ứng với ngày thứ 10 trong chu kỳ mới. "
                    "Ba ngày 10, 11, 12 thuộc ca trực của DUNG nên kết quả là DUNG."
                ),
            },
        ],
        "steps": [
            "Đọc số ngày N và lưu danh sách bốn tên theo đúng thứ tự: AN, BINH, CHI, DUNG.",
            "Xác định vị trí không tính vòng lặp trong chu kỳ 12 ngày bằng công thức vi_tri = (N - 1) % 12.",
            "Vì mỗi bạn trực 3 ngày liên tiếp nên chỉ số của bạn trực là chi_so = vi_tri // 3; in ra tên tương ứng.",
        ],
        "solution": (
            "# Tìm vị trí trong chu kỳ 12 ngày rồi chia nguyên cho 3 để xác định bạn trực\n"
            "n = int(input())\n"
            "ds_ten = [\"AN\", \"BINH\", \"CHI\", \"DUNG\"]\n"
            "vi_tri = (n - 1) % 12\n"
            "chi_so = vi_tri // 3\n"
            "print(ds_ten[chi_so])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("5", 1),
            ("22", 1),
            ("100", 1),
            ("105", 2),
            ("1200", 2),
            ("4567", 2),
            ("99999", 2),
            ("500008", 2),
            ("1000000", 2),
        ],
    },
    # 10. CK075
    {
        "id": "CK075",
        "title": "Chênh lệch hạt đỏ và hạt xanh trên dây tuần hoàn",
        "filename": "CHENHHATDOXANH.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ thủ công tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, bạn Thảo Nguyên xâu một dây hạt cườm "
            "trang trí góc học tập theo quy luật tuần hoàn. "
            "Cứ sau khi xâu liên tiếp A hạt màu đỏ, Thảo Nguyên lại xâu tiếp B hạt màu xanh "
            "rồi lặp lại mẫu đó cho tới khi đủ N hạt. "
            "Xâu xong dây dài N hạt, cô giáo hỏi số hạt đỏ và số hạt xanh chênh nhau bao nhiêu hạt. "
            "Thảo Nguyên cần tính ngay hiệu tuyệt đối giữa số hạt hai màu dựa vào chu kỳ."
        ),
        "requirement": (
            "Một dây hạt lặp vô hạn gồm A hạt đỏ tiếp theo là B hạt xanh. "
            "Trong N hạt đầu tiên, tính hiệu tuyệt đối giữa số hạt đỏ và số hạt xanh."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên không âm là hiệu tuyệt đối giữa số hạt đỏ và số hạt xanh.",
        "constraints": "1 <= A, B <= 10^4; 1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 100; 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^4; 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "3 2 12",
                "explanation": (
                    "Mỗi chu kỳ có 3 + 2 = 5 hạt nên 12 hạt gồm 2 chu kỳ trọn vẹn và dư 2 hạt đầu là hạt đỏ. "
                    "Tổng số hạt đỏ là 2*3 + 2 = 8, số hạt xanh là 4 nên độ chênh lệch bằng |8 - 4| = 4."
                ),
            },
            {
                "input": "2 5 15",
                "explanation": (
                    "Mỗi chu kỳ dài 7 hạt nên 15 hạt chứa 2 chu kỳ đầy đủ và dư thêm 1 hạt đỏ. "
                    "Số hạt đỏ là 2*2 + 1 = 5 và số hạt xanh là 10, suy ra chênh lệch bằng |5 - 10| = 5."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương A, B, N và tính độ dài một chu kỳ là p = A + B.",
            "Tính số chu kỳ trọn vẹn q = N // p và số hạt dư ở cuối r = N % p.",
            "Số hạt đỏ trong N hạt đầu là do = q * A + min(r, A), còn số hạt xanh là xanh = N - do.",
            "In ra hiệu tuyệt đối abs(do - xanh).",
        ],
        "solution": (
            "# Đếm số hạt đỏ theo số chu kỳ trọn vẹn và phần dư rồi suy ra độ chênh lệch\n"
            "a, b, n = map(int, input().split())\n"
            "chu_ky = a + b\n"
            "so_ck = n // chu_ky\n"
            "du = n % chu_ky\n"
            "hat_do = so_ck * a + min(du, a)\n"
            "hat_xanh = n - hat_do\n"
            "print(abs(hat_do - hat_xanh))"
        ),
        "starterCode": (
            "a, b, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 2 12", 1),
            ("2 5 15", 1),
            ("4 4 8", 1),
            ("17 23 1000", 1),
            ("1 1 999999", 2),
            ("100 300 50000", 2),
            ("1234 5678 400000", 2),
            ("9999 1 1000000", 2),
            ("5000 5000 999999", 2),
            ("3333 7777 1000000", 2),
        ],
    },
    # 11. CK076
    {
        "id": "CK076",
        "title": "Đếm ba màu đèn RGB trên đoạn vị trí",
        "filename": "DEMRGBDOAN.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Dịp lễ hội mùa hè gần khu du lịch tại xã Bà Nà, đoàn trường lắp một dây đèn trang trí "
            "gồm ba màu đỏ, lục và lam ký hiệu lần lượt là R, G, B. "
            "Thợ điện nối liên tiếp đoạn dây mẫu S lặp vô hạn kể từ bóng thứ 1. "
            "Đội kỹ thuật chỉ kiểm tra riêng đoạn đèn từ bóng thứ L đến bóng thứ R ngay cổng chính. "
            "Bạn Quang Huy phụ trách thống kê nhanh xem trên đoạn từ L đến R có bao nhiêu bóng R, "
            "bao nhiêu bóng G và bao nhiêu bóng B."
        ),
        "requirement": (
            "Cho xâu chu kỳ S chỉ gồm các ký tự 'R', 'G', 'B' lặp vô hạn từ vị trí 1. "
            "Đếm số lần xuất hiện của từng ký tự 'R', 'G', 'B' trên đoạn vị trí từ L đến R."
        ),
        "inputDesc": (
            "Dòng thứ nhất chứa xâu S chỉ gồm các ký tự 'R', 'G', 'B'. "
            "Dòng thứ hai chứa hai số nguyên dương L và R cách nhau một dấu cách."
        ),
        "outputDesc": (
            "In ra ba số nguyên cách nhau một dấu cách lần lượt là số lần xuất hiện của 'R', 'G' và 'B' "
            "trong đoạn vị trí [L, R]."
        ),
        "constraints": "1 <= |S| <= 10^4; 1 <= L <= R <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100; 1 <= L <= R <= 1 000.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4; 1 <= L <= R <= 10^6.",
        ],
        "examples": [
            {
                "input": "RGBR\n2 7",
                "explanation": (
                    "Khi lặp xâu RGBR từ vị trí 1 ta có chuỗi RGBRRGBR nên đoạn từ vị trí 2 đến 7 là GBRRGB. "
                    "Đếm trên đoạn này có 2 ký tự R, 2 ký tự G và 2 ký tự B."
                ),
            },
            {
                "input": "RRGGB\n3 12",
                "explanation": (
                    "Lặp xâu RRGGB từ vị trí 1, đoạn từ vị trí 3 đến 12 gồm các ký tự GGBRRGGBRR. "
                    "Trong 10 ký tự này có 4 chữ R, 4 chữ G và 2 chữ B nên kết quả là 4 4 2."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S (độ dài m) cùng hai vị trí L, R.",
            "Tạo ba mảng cộng dồn pr, pg, pb lưu số lượng R, G, B trong k ký tự đầu tiên của S (với k từ 0 đến m).",
            "Với mỗi màu, số lần xuất hiện trong X vị trí đầu tiên là (X // m) * pref[m] + pref[X % m].",
            "Lấy kết quả tại R trừ đi kết quả tại L - 1 cho từng màu R, G, B rồi in ra trên cùng một dòng.",
        ],
        "solution": (
            "# Dùng mảng cộng dồn theo độ dài chu kỳ S để đếm từng màu trên [1, R] trừ [1, L - 1]\n"
            "s = input().strip()\n"
            "l, r = map(int, input().split())\n"
            "m = len(s)\n"
            "pr = [0] * (m + 1)\n"
            "pg = [0] * (m + 1)\n"
            "pb = [0] * (m + 1)\n"
            "for i in range(m):\n"
            "    pr[i + 1] = pr[i] + (1 if s[i] == \"R\" else 0)\n"
            "    pg[i + 1] = pg[i] + (1 if s[i] == \"G\" else 0)\n"
            "    pb[i + 1] = pb[i] + (1 if s[i] == \"B\" else 0)\n"
            "l1 = l - 1\n"
            "dem_r = (r // m) * pr[m] + pr[r % m] - ((l1 // m) * pr[m] + pr[l1 % m])\n"
            "dem_g = (r // m) * pg[m] + pg[r % m] - ((l1 // m) * pg[m] + pg[l1 % m])\n"
            "dem_b = (r // m) * pb[m] + pb[r % m] - ((l1 // m) * pb[m] + pb[l1 % m])\n"
            "print(dem_r, dem_g, dem_b)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("RGBR\n2 7", 1),
            ("RRGGB\n3 12", 1),
            ("B\n1 100", 1),
            (_ck076_case("RBGGR", 20, 15, 1000), 1),
            (_ck076_case("RGB", 100, 1, 99999), 2),
            (_ck076_case("RRGGBBBR", 125, 500, 500000), 2),
            (_ck076_case("GBRGBRR", 500, 12345, 765432), 2),
            (_ck076_case("RGRGBBGB", 1000, 100000, 900000), 2),
            (_ck076_case("BRGBGRRGG", 1000, 77777, 999999), 2),
            (_ck076_case("RRGRGBBGBB", 1000, 1, 1000000), 2),
        ],
    },
    # 12. CK077
    {
        "id": "CK077",
        "title": "Độ dài chu kỳ Pisano của dãy Fibonacci",
        "filename": "CHUKYPISANO.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong tiết chuyên đề số học tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "thầy giáo cho học sinh lấy từng số Fibonacci chia lấy dư cho một số nguyên M. "
            "Khi viết dãy số dư khởi đầu bằng 0, 1, 1, 2 ra giấy, bạn Đăng Khoa nhận thấy cặp hai số dư kề nhau "
            "sau một số bước nhất định lại quay về cặp (0, 1) rồi lặp y hệt mãi về sau. "
            "Độ dài ngắn nhất của vòng lặp ấy gọi là chu kỳ Pisano theo mô-đun M. "
            "Đăng Khoa muốn lập trình tìm chính xác độ dài chu kỳ này."
        ),
        "requirement": (
            "Xét dãy Fibonacci F_0 = 0, F_1 = 1, F_k = F_{k-1} + F_{k-2}. "
            "Cho số nguyên M, tìm độ dài chu kỳ Pisano nhỏ nhất p >= 1 sao cho (F_p mod M, F_{p+1} mod M) = (0, 1)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên M.",
        "outputDesc": "In ra một số nguyên dương là độ dài chu kỳ Pisano ứng với M.",
        "constraints": "2 <= M <= 2 000.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M <= 50.",
            "Subtest 2 (60%): 2 <= M <= 2 000.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Lấy dãy Fibonacci chia dư 3 ta được 0, 1, 1, 2, 0, 2, 2, 1 rồi tiếp theo lại là 0, 1. "
                    "Sau đúng 8 bước cặp số dư quay lại (0, 1) nên chu kỳ Pisano bằng 8."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Dãy số dư Fibonacci theo mô-đun 5 bắt đầu bằng 0, 1, 1, 2, 3, 0, 3, 3, 1, 4, 0, 4, 4, 3, 2, 0, 2, 2, 4, 1. "
                    "Đúng đến vị trí thứ 20 cặp số dư mới lặp lại (0, 1) nên đáp án là 20."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên M và khởi tạo cặp số dư mở đầu a = 0, b = 1 cùng biến đếm độ dài p = 0.",
            "Trong vòng lặp, chuyển sang cặp kế tiếp bằng cách đặt a, b = b, (a + b) % M và tăng p thêm 1.",
            "Ngay khi a == 0 và b == 1 thì dừng vòng lặp vì chu kỳ đầu tiên đã khép kín.",
            "In ra giá trị p thu được.",
        ],
        "solution": (
            "# Mô phỏng cặp số dư (F_k % M, F_{k+1} % M) cho đến khi quay lại (0, 1)\n"
            "m = int(input())\n"
            "a = 0\n"
            "b = 1\n"
            "p = 0\n"
            "while True:\n"
            "    a, b = b, (a + b) % m\n"
            "    p += 1\n"
            "    if a == 0 and b == 1:\n"
            "        break\n"
            "print(p)"
        ),
        "starterCode": (
            "m = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("3", 1),
            ("5", 1),
            ("50", 1),
            ("100", 2),
            ("256", 2),
            ("997", 2),
            ("1000", 2),
            ("1999", 2),
            ("2000", 2),
        ],
    },
    # 13. CK078
    {
        "id": "CK078",
        "title": "So sánh hai xâu chu kỳ lặp vô hạn",
        "filename": "HAICHUKYGIONG.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Chiều thứ tư tại phòng Mỹ thuật Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "hai nhóm học sinh vẽ hai đường viền hoa văn trang trí bảng tin lớp. "
            "Nhóm Một dùng đoạn mẫu ký hiệu A rồi chép lặp vô hạn, "
            "còn nhóm Hai dùng đoạn mẫu B và cũng lặp vô hạn từ đầu dòng. "
            "Dù A và B có thể dài ngắn khác nhau, cô giáo muốn biết khi vẽ kéo dài mãi "
            "thì hai dải hoa văn có khớp nhau tại mọi vị trí hay không. "
            "Bạn Bảo Trâm tìm cách kiểm tra thật nhanh điều kiện trùng khớp này."
        ),
        "requirement": (
            "Cho hai xâu ký tự khác rỗng A và B. Kiểm tra xem khi lặp vô hạn xâu A và lặp vô hạn xâu B, "
            "hai xâu vô hạn thu được có giống hệt nhau ở mọi vị trí hay không."
        ),
        "inputDesc": "Dòng thứ nhất chứa xâu A, dòng thứ hai chứa xâu B (chỉ gồm các chữ cái tiếng Anh thường).",
        "outputDesc": "In ra YES nếu hai xâu lặp vô hạn giống hệt nhau, ngược lại in ra NO.",
        "constraints": "1 <= |A|, |B| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |A|, |B| <= 100.",
            "Subtest 2 (60%): 1 <= |A|, |B| <= 10^4.",
        ],
        "examples": [
            {
                "input": "abab\nababab",
                "explanation": (
                    "Cả hai xâu đều được tạo từ cùng mẫu cơ sở ab lặp lại nên khi kéo dài vô hạn đều tạo thành abababab liên tục. "
                    "Kiểm tra ghép nối thấy A + B và B + A cùng bằng ababababab nên in YES."
                ),
            },
            {
                "input": "aba\nab",
                "explanation": (
                    "Lặp xâu aba cho ra abaabaaba còn lặp xâu ab cho ra abababab, hai xâu khác nhau ngay từ ký tự thứ tư. "
                    "Tương ứng A + B là abaab khác B + A là ababa nên in NO."
                ),
            },
        ],
        "steps": [
            "Đọc hai xâu mẫu A và B từ hai dòng đầu vào.",
            "Nhận xét hai xâu lặp vô hạn trùng nhau ở mọi vị trí khi và chỉ khi A + B bằng B + A.",
            "Tạo hai xâu ghép ghep1 = A + B và ghep2 = B + A rồi so sánh trực tiếp.",
            "Nếu ghep1 == ghep2 thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Hai xâu lặp vô hạn trùng khớp tại mọi vị trí khi và chỉ khi A + B == B + A\n"
            "a = input().strip()\n"
            "b = input().strip()\n"
            "ghep_ab = a + b\n"
            "ghep_ba = b + a\n"
            "if ghep_ab == ghep_ba:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abab\nababab", 1),
            ("aba\nab", 1),
            ("zzz\nzzzzz", 1),
            (_ck078_case("abcde", 12, "abcde", 18), 1),
            (_ck078_case("abcde", 100, "abcde", 150, 740, "x"), 2),
            (_ck078_case("xyzz", 1000, "xyzz", 2500), 2),
            (_ck078_case("mnopqrs", 1000, "mnopqrs", 1200, 0, "a"), 2),
            (_ck078_case("abacaba", 1200, "abacaba", 1400), 2),
            (_ck078_case("thtdanang", 1000, "thtdanang", 1100, 9899, "z"), 2),
            (_ck078_case("abcdefghij", 1000, "abcdefghij", 1000), 2),
        ],
    },
    # 14. CK079
    {
        "id": "CK079",
        "title": "Tổng đoạn dài trên dãy số lặp chu kỳ",
        "filename": "TONGDOANCHUKY.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sáng thứ sáu tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, câu lạc bộ Robot "
            "cho xe tự hành chạy trên đường ray khép kín gồm P trạm cảm biến từ 1 đến P. "
            "Qua trạm thứ i, xe ghi nhận đúng c_i điểm năng lượng và sau trạm thứ P "
            "xe lại quay về trạm 1 cứ thế lặp mãi. "
            "Giáo viên phụ trách muốn biết tổng điểm năng lượng xe tích lũy từ lần qua trạm thứ L "
            "đến lần thứ R với R lên tới một triệu tỷ. "
            "Bạn Đức Anh cần tính chính xác tổng điểm trên đoạn dài đó."
        ),
        "requirement": (
            "Cho dãy chu kỳ gồm P số nguyên dương c_1, c_2, ..., c_P lặp vô hạn kể từ vị trí 1. "
            "Tính tổng các phần tử từ vị trí L đến vị trí R."
        ),
        "inputDesc": (
            "Dòng thứ nhất chứa ba số nguyên dương P, L, R cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa P số nguyên dương c_1, c_2, ..., c_P."
        ),
        "outputDesc": "In ra một số nguyên là tổng các phần tử từ vị trí L đến vị trí R.",
        "constraints": "1 <= P <= 10^5; 1 <= c_i <= 10^6; 1 <= L <= R <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P <= 1 000; 1 <= L <= R <= 10^5.",
            "Subtest 2 (60%): 1 <= P <= 10^5; 1 <= L <= R <= 10^15.",
        ],
        "examples": [
            {
                "input": "3 2 7\n2 5 1",
                "explanation": (
                    "Dãy chu kỳ mở rộng là 2, 5, 1, 2, 5, 1, 2 nên sáu phần tử từ vị trí 2 đến 7 gồm 5, 1, 2, 5, 1, 2. "
                    "Cộng sáu giá trị này ta thu được 5 + 1 + 2 + 5 + 1 + 2 = 16."
                ),
            },
            {
                "input": "4 5 10\n3 1 4 2",
                "explanation": (
                    "Các phần tử từ vị trí 5 đến 10 của dãy lặp 3, 1, 4, 2 lần lượt là 3, 1, 4, 2, 3, 1. "
                    "Tổng của đoạn này bằng 3 + 1 + 4 + 2 + 3 + 1 = 14."
                ),
            },
        ],
        "steps": [
            "Đọc P, L, R và dãy P số c_1, ..., c_P.",
            "Xây dựng mảng cộng dồn pref có kích thước P + 1 sao cho pref[k] là tổng k phần tử đầu của chu kỳ, với tong_ck = pref[P].",
            "Tính tổng từ vị trí 1 đến R bằng (R // P) * tong_ck + pref[R % P], tương tự tính tổng từ 1 đến L - 1.",
            "Lấy tổng đến R trừ đi tổng đến L - 1 rồi in kết quả.",
        ],
        "solution": (
            "# Tính mảng tổng tiền tố của một chu kỳ rồi lấy tong(R) - tong(L - 1)\n"
            "p, l, r = map(int, input().split())\n"
            "c = list(map(int, input().split()))\n"
            "pref = [0] * (p + 1)\n"
            "for i in range(p):\n"
            "    pref[i + 1] = pref[i] + c[i]\n"
            "tong_ck = pref[p]\n"
            "tong_r = (r // p) * tong_ck + pref[r % p]\n"
            "l1 = l - 1\n"
            "tong_l1 = (l1 // p) * tong_ck + pref[l1 % p]\n"
            "print(tong_r - tong_l1)"
        ),
        "starterCode": (
            "p, l, r = map(int, input().split())\n"
            "c = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 2 7\n2 5 1", 1),
            ("4 5 10\n3 1 4 2", 1),
            ("1 10 25\n9", 1),
            (_ck079_cyc(1000, 123, 98765, [4, 7, 2, 9, 5]), 1),
            (_ck079_cyc(10000, 1, 1000000000, [10, 20, 30, 40, 50]), 2),
            (_ck079_arith(20000, 500000, 999999999999, 100, 3), 2),
            (_ck079_cyc(50000, 123456789, 123456789012345, [1000000, 500000, 250000, 750000]), 2),
            (_ck079_arith(100000, 1, 1000000000000000, 1, 10), 2),
            (_ck079_cyc(100000, 999999999000000, 1000000000000000, [999999, 1000000, 999998, 999997, 999996]), 2),
            (_ck079_cyc(100000, 1, 1000000000000000, [1000000, 1000000, 1000000, 1000000]), 2),
        ],
    },
    # 15. CK080
    {
        "id": "CK080",
        "title": "Chữ số thập phân thứ N của phân số A trên B",
        "filename": "CHUSOTHUNPHANSO.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi học về số thập phân tuần hoàn tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô giáo viết phép chia 1 cho 7 và chỉ ra chuỗi 142857 lặp mãi sau dấu phẩy. "
            "Một số phân số khác như 5 phần 12 lại có vài chữ số mở đầu rồi mới vào chu kỳ lặp. "
            "Bạn Bảo Ngọc thắc mắc với phân số A phần B (A nhỏ hơn B), chữ số ở vị trí thứ N "
            "sau dấu phẩy là chữ số nào khi N lên tới một nghìn tỷ. "
            "Bảo Ngọc cần mô phỏng phép chia dài để tìm chu kỳ rồi nhảy thẳng tới N."
        ),
        "requirement": (
            "Cho phân số A / B (1 <= A < B) và số nguyên dương N. "
            "Tìm chữ số đứng ở vị trí thứ N sau dấu phẩy thập phân của thương A / B."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra một chữ số duy nhất (từ 0 đến 9) là chữ số ở vị trí thứ N sau dấu phẩy.",
        "constraints": "1 <= A < B <= 10^5; 1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A < B <= 1 000; 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= A < B <= 10^5; 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "1 7 10",
                "explanation": (
                    "Phân số 1/7 có biểu diễn thập phân là 0,142857142857 với chu kỳ 6 chữ số 142857. "
                    "Vị trí thứ 10 trùng với vị trí thứ 4 trong chu kỳ nên chữ số cần tìm là 8."
                ),
            },
            {
                "input": "5 12 6",
                "explanation": (
                    "Ta có 5/12 = 0,4166666 nên sau hai chữ số đầu 4 và 1 thì chữ số 6 lặp lại mãi. "
                    "Tại vị trí thứ 6 sau dấu phẩy, chữ số xuất hiện là 6."
                ),
            },
        ],
        "steps": [
            "Đọc A, B, N; tạo mảng da_gap = [-1] * B để ghi vị trí xuất hiện đầu tiên của từng số dư và danh sách chu_so lưu các chữ số đã chia được.",
            "Bắt đầu với số dư r = A % B, lặp khi r != 0 và da_gap[r] == -1: đánh dấu da_gap[r] = len(chu_so), tính chữ số mới (r * 10) // B, lưu vào chu_so và cập nhật r = (r * 10) % B.",
            "Nếu N <= len(chu_so) thì đáp án là chu_so[N - 1]; nếu r == 0 thì phép chia hết nên mọi vị trí sau đó đều là 0.",
            "Trường hợp còn lại, chu kỳ bắt đầu tại bd = da_gap[r] với độ dài ck = len(chu_so) - bd; đáp án là chu_so[bd + (N - 1 - bd) % ck].",
        ],
        "solution": (
            "# Mô phỏng phép chia dài và đánh dấu số dư lặp để xác định tiền chu kỳ và chu kỳ\n"
            "a, b, n = map(int, input().split())\n"
            "da_gap = [-1] * b\n"
            "chu_so = []\n"
            "r = a % b\n"
            "while r != 0 and da_gap[r] == -1:\n"
            "    da_gap[r] = len(chu_so)\n"
            "    r = r * 10\n"
            "    chu_so.append(r // b)\n"
            "    r = r % b\n"
            "if n <= len(chu_so):\n"
            "    print(chu_so[n - 1])\n"
            "elif r == 0:\n"
            "    print(0)\n"
            "else:\n"
            "    bat_dau = da_gap[r]\n"
            "    do_dai_ck = len(chu_so) - bat_dau\n"
            "    vi_tri = bat_dau + (n - 1 - bat_dau) % do_dai_ck\n"
            "    print(chu_so[vi_tri])"
        ),
        "starterCode": (
            "a, b, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 7 10", 1),
            ("5 12 6", 1),
            ("3 8 5", 1),
            ("17 997 10000", 1),
            ("1 4 2", 2),
            ("7 600 1000000000", 2),
            ("123 99991 987654321012", 2),
            ("4567 100000 5", 2),
            ("23456 99989 1000000000000", 2),
            ("99998 99999 1000000000000", 2),
        ],
    },
    # =========================================================================
    # NHÓM 3: THỜI GIAN (TG074 .. TG080)
    # =========================================================================
    # 16. TG074
    {
        "id": "TG074",
        "title": "Tổng thời lượng buổi chiếu phim kèm quảng cáo",
        "filename": "THOILUONGPHIM.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tối thứ bảy, câu lạc bộ Thiếu nhi tại phường Cẩm Lệ tổ chức buổi chiếu phim hoạt hình "
            "khoa học ngoài trời cho học sinh tiểu học trong khu phố. "
            "Nội dung chính của bộ phim dài H giờ M phút, ngoài ra giữa suất chiếu ban tổ chức còn xen kẽ "
            "thêm K đoạn phim ngắn giới thiệu kỹ năng sống, mỗi đoạn kéo dài đúng A phút. "
            "Để thông báo chính xác thời gian đón con cho các bậc phụ huynh, bạn Anh Kiệt trong đội hỗ trợ "
            "cần quy đổi và cộng gộp toàn bộ thời lượng buổi chiếu ra đơn vị phút."
        ),
        "requirement": (
            "Một bộ phim dài H giờ M phút có xen kẽ K đoạn quảng cáo, mỗi đoạn dài A phút. "
            "Tính tổng thời lượng của cả buổi chiếu tính theo phút."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên không âm H, M, K, A cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng thời lượng buổi chiếu tính theo phút.",
        "constraints": "0 <= H <= 10; 0 <= M <= 59; 0 <= K <= 20; 1 <= A <= 15.",
        "subtests": [
            "Subtest 1 (40%): 0 <= H <= 3; 0 <= M <= 59; 0 <= K <= 10; 1 <= A <= 15.",
            "Subtest 2 (60%): 0 <= H <= 10; 0 <= M <= 59; 0 <= K <= 20; 1 <= A <= 15.",
        ],
        "examples": [
            {
                "input": "1 30 3 5",
                "explanation": (
                    "Bộ phim dài 1 giờ 30 phút bằng 90 phút, cộng thêm 3 đoạn quảng cáo mỗi đoạn 5 phút là 15 phút. "
                    "Tổng thời lượng buổi chiếu bằng 90 + 15 = 105 phút."
                ),
            },
            {
                "input": "2 15 4 3",
                "explanation": (
                    "Thời lượng phim là 2*60 + 15 = 135 phút và tổng thời lượng 4 đoạn quảng cáo là 4*3 = 12 phút. "
                    "Cả buổi chiếu kéo dài 135 + 12 = 147 phút."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên H, M, K, A từ dòng đầu vào.",
            "Quy đổi thời lượng phim ra phút bằng h * 60 + m và tính tổng thời lượng quảng cáo là k * a.",
            "Cộng hai giá trị lại rồi in tổng số phút ra màn hình.",
        ],
        "solution": (
            "# Đổi giờ sang phút rồi cộng với số phút phim và tổng thời lượng K đoạn quảng cáo\n"
            "h, m, k, a = map(int, input().split())\n"
            "phut_phim = h * 60 + m\n"
            "phut_qc = k * a\n"
            "print(phut_phim + phut_qc)"
        ),
        "starterCode": (
            "h, m, k, a = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 30 3 5", 1),
            ("2 15 4 3", 1),
            ("0 45 0 5", 1),
            ("3 59 10 15", 1),
            ("4 0 5 10", 2),
            ("5 25 12 8", 2),
            ("7 10 15 6", 2),
            ("8 50 18 12", 2),
            ("10 0 20 1", 2),
            ("10 59 20 15", 2),
        ],
    },
    # 17. TG075
    {
        "id": "TG075",
        "title": "Thời gian còn lại đến giờ nguyên tiếp theo",
        "filename": "TRONGGIOKETIEP.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại phòng truyền thanh của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "chuông nhạc báo giờ tự động reo đúng vào đầu mỗi giờ nguyên như 8 giờ đúng, 9 giờ đúng hay 10 giờ đúng. "
            "Khi bạn Trung Hiếu nhìn lên đồng hồ điện tử, màn hình đang hiển thị mốc H giờ M phút S giây "
            "và chưa phải là thời điểm tròn giờ. "
            "Để canh chuẩn bị đọc bản tin phát thanh đúng lúc chuông vang lên, Trung Hiếu cần tính ngay "
            "còn thiếu bao nhiêu phút và bao nhiêu giây nữa thì đồng hồ chạm mốc giờ nguyên kế tiếp."
        ),
        "requirement": (
            "Cho mốc thời gian H giờ M phút S giây (đảm bảo không đồng thời M = 0 và S = 0). "
            "Tính khoảng thời gian cần cộng thêm (gồm số phút và số giây) để tròn đúng sang giờ nguyên tiếp theo."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên H, M, S cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số phút và số giây cần cộng thêm.",
        "constraints": "0 <= H <= 23; 0 <= M, S <= 59; M + S > 0.",
        "subtests": [
            "Subtest 1 (40%): S = 0 (mốc thời gian tròn phút).",
            "Subtest 2 (60%): Không có ràng buộc bổ sung.",
        ],
        "examples": [
            {
                "input": "10 45 0",
                "explanation": (
                    "Từ 10 giờ 45 phút 0 giây đến tròn 11 giờ 0 phút 0 giây còn thiếu đúng 15 phút và 0 giây. "
                    "Do đó hai số cần tìm là 15 và 0."
                ),
            },
            {
                "input": "8 20 35",
                "explanation": (
                    "Trong giờ hiện tại đã trôi qua 20*60 + 35 = 1235 giây nên còn lại 3600 - 1235 = 2365 giây. "
                    "Đổi 2365 giây ra phút và giây ta được 39 phút 25 giây."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên H, M, S từ đầu vào.",
            "Tính số giây đã trôi qua trong giờ hiện tại là da_qua = M * 60 + S.",
            "Số giây còn thiếu để đủ 1 giờ (3600 giây) là con_lai = 3600 - da_qua.",
            "Tách thành phut = con_lai // 60 và giay = con_lai % 60 rồi in hai số này ra màn hình.",
        ],
        "solution": (
            "# Quy đổi phần phút giây đã qua sang giây rồi lấy 3600 trừ đi để tách lại phút và giây\n"
            "h, m, s = map(int, input().split())\n"
            "da_qua = m * 60 + s\n"
            "con_lai = 3600 - da_qua\n"
            "phut = con_lai // 60\n"
            "giay = con_lai % 60\n"
            "print(phut, giay)"
        ),
        "starterCode": (
            "h, m, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 45 0", 1),
            ("0 1 0", 1),
            ("14 30 0", 1),
            ("23 59 0", 1),
            ("8 20 35", 2),
            ("0 0 1", 2),
            ("23 59 59", 2),
            ("12 0 40", 2),
            ("6 15 15", 2),
            ("19 58 2", 2),
        ],
    },
    # 18. TG076
    {
        "id": "TG076",
        "title": "Năm nhuận có tổng chữ số chia hết cho 4",
        "filename": "NHUANTONGCS4.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Nhân dịp tìm hiểu về lịch dương tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô giáo đố cả lớp về những năm nhuận đặc biệt trong lịch Gregory. "
            "Một năm là năm nhuận nếu chia hết cho 400 hoặc chia hết cho 4 nhưng không chia hết cho 100. "
            "Bạn Tú Anh đặt thêm tiêu chí tổng các chữ số của năm cũng phải chia hết cho 4 "
            "như năm 2024 vừa nhuận vừa có tổng chữ số bằng 8. "
            "Tú Anh muốn kiểm tra nhanh năm Y bất kỳ có đạt đồng thời hai điều kiện ấy hay không."
        ),
        "requirement": (
            "Cho số nguyên dương Y biểu thị một năm. Kiểm tra xem Y có đồng thời là năm nhuận theo lịch Gregory "
            "và có tổng các chữ số chia hết cho 4 hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương Y.",
        "outputDesc": "In ra YES nếu năm Y thỏa mãn cả hai điều kiện, ngược lại in ra NO.",
        "constraints": "1 <= Y <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= Y <= 2 500.",
            "Subtest 2 (60%): 1 <= Y <= 10^6.",
        ],
        "examples": [
            {
                "input": "2024",
                "explanation": (
                    "Năm 2024 chia hết cho 4 và không chia hết cho 100 nên là năm nhuận. "
                    "Tổng các chữ số là 2 + 0 + 2 + 4 = 8 chia hết cho 4 nên chương trình in YES."
                ),
            },
            {
                "input": "2016",
                "explanation": (
                    "Tuy 2016 là năm nhuận nhưng tổng các chữ số bằng 2 + 0 + 1 + 6 = 9 không chia hết cho 4. "
                    "Vì thiếu điều kiện thứ hai nên chương trình in NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương Y từ đầu vào.",
            "Kiểm tra điều kiện năm nhuận: la_nhuan = (Y % 400 == 0) or (Y % 4 == 0 and Y % 100 != 0).",
            "Tính tổng các chữ số của Y bằng cách tách từng chữ số qua phép chia lấy dư cho 10.",
            "Nếu la_nhuan đúng và tổng chữ số chia hết cho 4 thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Kiểm tra điều kiện năm nhuận lịch Gregory kết hợp tổng các chữ số chia hết cho 4\n"
            "y = int(input())\n"
            "la_nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "tam = y\n"
            "tong_cs = 0\n"
            "while tam > 0:\n"
            "    tong_cs += tam % 10\n"
            "    tam //= 10\n"
            "if la_nhuan and tong_cs % 4 == 0:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "y = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2024", 1),
            ("2016", 1),
            ("1900", 1),
            ("2400", 1),
            ("4000", 2),
            ("12000", 2),
            ("100004", 2),
            ("202400", 2),
            ("800000", 2),
            ("999996", 2),
        ],
    },
    # 19. TG077
    {
        "id": "TG077",
        "title": "Lùi lịch về K ngày trước đó",
        "filename": "LUILICHKNGAY.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Ở vườn sinh học của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, các bạn học sinh "
            "ghi chép cẩn thận ngày thu hoạch của từng luống rau sạch. "
            "Hôm nay là ngày D tháng M năm Y và cô giáo cho biết luống cải xanh này đã được gieo hạt "
            "đúng K ngày trước hôm nay. "
            "Vì phiếu ghi ngày gieo bị nước mưa làm nhòe mực, bạn Gia Linh cần tính ngược lại trên cuốn lịch "
            "có xét đầy đủ năm nhuận để khôi phục chính xác ngày, tháng và năm gieo hạt ban đầu."
        ),
        "requirement": (
            "Cho một ngày hợp lệ D tháng M năm Y theo lịch Gregory và số nguyên dương K. "
            "Tìm ngày, tháng, năm của thời điểm cách đó đúng K ngày về trước."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương D, M, Y và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách lần lượt là ngày, tháng và năm sau khi lùi K ngày.",
        "constraints": "Ngày D/M/Y hợp lệ với 1900 <= Y <= 2 500; 1 <= K <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 30.",
            "Subtest 2 (60%): 1 <= K <= 1 000.",
        ],
        "examples": [
            {
                "input": "5 3 2024 10",
                "explanation": (
                    "Năm 2024 là năm nhuận nên tháng 2 có 29 ngày. "
                    "Lùi 5 ngày từ 5/3/2024 ta về 29/2/2024, lùi tiếp 5 ngày nữa sẽ là ngày 24 tháng 2 năm 2024."
                ),
            },
            {
                "input": "10 1 2025 15",
                "explanation": (
                    "Lùi 10 ngày từ 10/1/2025 đưa lịch về ngày cuối cùng của năm trước là 31/12/2024. "
                    "Lùi thêm 5 ngày nữa ta thu được ngày 26 tháng 12 năm 2024."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên D, M, Y, K.",
            "Lặp đúng K lần, ở mỗi bước giảm D đi 1 đơn vị.",
            "Nếu D giảm xuống 0 thì giảm tháng M đi 1 (nếu M bằng 0 thì đặt M = 12 và giảm Y đi 1), rồi gán D bằng số ngày của tháng M trong năm Y (có xét tháng 2 năm nhuận có 29 ngày).",
            "Sau K bước lùi, in ra bộ ba D, M, Y.",
        ],
        "solution": (
            "# Lùi từng ngày một trong K bước và xử lý chuyển tháng, chuyển năm cùng năm nhuận\n"
            "d, m, y, k = map(int, input().split())\n"
            "for _ in range(k):\n"
            "    d -= 1\n"
            "    if d == 0:\n"
            "        m -= 1\n"
            "        if m == 0:\n"
            "            m = 12\n"
            "            y -= 1\n"
            "        if m in (1, 3, 5, 7, 8, 10, 12):\n"
            "            d = 31\n"
            "        elif m in (4, 6, 9, 11):\n"
            "            d = 30\n"
            "        else:\n"
            "            if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):\n"
            "                d = 29\n"
            "            else:\n"
            "                d = 28\n"
            "print(d, m, y)"
        ),
        "starterCode": (
            "d, m, y, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 3 2024 10", 1),
            ("10 1 2025 15", 1),
            ("1 3 2023 1", 1),
            ("20 5 2024 30", 1),
            ("1 3 2000 60", 2),
            ("1 3 1900 100", 2),
            ("15 8 2024 366", 2),
            ("1 1 2025 500", 2),
            ("31 12 2400 731", 2),
            ("1 1 2500 1000", 2),
        ],
    },
    # 20. TG078
    {
        "id": "TG078",
        "title": "Số phút mở cửa thực tế có trừ giờ nghỉ trưa",
        "filename": "PHUTMOCUATHUC.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhà sách thiếu nhi gần ngã tư trung tâm ở xã Hòa Vang mở cửa phục vụ học sinh trong cùng một ngày "
            "từ lúc H1 giờ M1 phút đến lúc H2 giờ M2 phút. "
            "Tuy nhiên vào buổi trưa, nhà sách luôn đóng cửa nghỉ ngơi từ 12 giờ 00 phút đến 13 giờ 30 phút "
            "nên khoảng thời gian nào rơi vào khung giờ đó đều không đón khách. "
            "Bác chủ nhà sách muốn tổng hợp số phút hoạt động thực tế mỗi ngày trong tuần. "
            "Bạn Hải Yến giúp bác tính nhanh số phút mở cửa thật sự sau khi trừ phần giao với giờ nghỉ trưa."
        ),
        "requirement": (
            "Một cửa hàng hoạt động từ H1:M1 đến H2:M2 trong cùng ngày nhưng nghỉ trưa từ 12:00 đến 13:30. "
            "Tính tổng số phút cửa hàng thực sự mở cửa."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên H1, M1, H2, M2 cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số phút cửa hàng thực sự mở cửa.",
        "constraints": "0 <= H1 < H2 <= 23; 0 <= M1, M2 <= 59.",
        "subtests": [
            "Subtest 1 (40%): H2 <= 12.",
            "Subtest 2 (60%): Không có ràng buộc bổ sung.",
        ],
        "examples": [
            {
                "input": "8 0 11 30",
                "explanation": (
                    "Khoảng từ 8:00 đến 11:30 nằm hoàn toàn trước giờ nghỉ trưa 12:00 nên không bị trừ phút nào. "
                    "Tổng thời gian mở cửa thực tế là 3 giờ 30 phút, tức 210 phút."
                ),
            },
            {
                "input": "10 30 15 0",
                "explanation": (
                    "Từ 10:30 đến 15:00 có tổng thời lượng 270 phút và chứa trọn khung nghỉ trưa 12:00 đến 13:30 dài 90 phút. "
                    "Trừ đi thời gian nghỉ trưa ta còn 270 - 90 = 180 phút mở cửa thực tế."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số H1, M1, H2, M2 và đổi hai mốc giờ ra số phút tính từ đầu ngày: t1 = H1 * 60 + M1, t2 = H2 * 60 + M2.",
            "Xác định khung nghỉ trưa tính theo phút là từ 720 (12:00) đến 810 (13:30).",
            "Tính phần giao giữa hai đoạn [t1, t2] và [720, 810] bằng công thức nghi = max(0, min(t2, 810) - max(t1, 720)).",
            "In ra hiệu (t2 - t1) - nghi là số phút mở cửa thực tế.",
        ],
        "solution": (
            "# Đổi các mốc giờ về phút rồi trừ đi độ dài phần giao với đoạn nghỉ trưa [720, 810]\n"
            "h1, m1, h2, m2 = map(int, input().split())\n"
            "t1 = h1 * 60 + m1\n"
            "t2 = h2 * 60 + m2\n"
            "giao_dau = max(t1, 720)\n"
            "giao_cuoi = min(t2, 810)\n"
            "nghi = max(0, giao_cuoi - giao_dau)\n"
            "print((t2 - t1) - nghi)"
        ),
        "starterCode": (
            "h1, m1, h2, m2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 0 11 30", 1),
            ("7 15 12 0", 1),
            ("9 45 12 20", 1),
            ("0 0 11 59", 1),
            ("10 30 15 0", 2),
            ("12 10 13 20", 2),
            ("12 30 16 0", 2),
            ("13 30 18 45", 2),
            ("11 45 13 45", 2),
            ("0 0 23 59", 2),
        ],
    },
    # 21. TG079
    {
        "id": "TG079",
        "title": "Đếm ngày làm việc trong dự án kéo dài N ngày",
        "filename": "NGAYLAMVIECLON.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Ban quản lý công viên cây xanh tại xã Hòa Tiến lập kế hoạch chăm sóc vườn ươm "
            "kéo dài suốt N ngày liên tiếp bắt đầu từ thứ W trong tuần. "
            "Theo quy ước, các số từ 2 đến 7 ứng với Thứ Hai đến Thứ Bảy còn số 8 là Chủ Nhật. "
            "Đội công nhân chỉ làm việc từ Thứ Hai đến Thứ Sáu và nghỉ trọn Thứ Bảy cùng Chủ Nhật. "
            "Khi N lên tới hàng nghìn tỷ ngày trong bản mô phỏng, bạn Thành Đạt cần tính thật nhanh "
            "tổng số ngày làm việc trong toàn bộ dự án đó."
        ),
        "requirement": (
            "Một dự án kéo dài N ngày liên tiếp bắt đầu từ thứ W (2 đến 7 là Thứ Hai đến Thứ Bảy, 8 là Chủ Nhật). "
            "Đếm số ngày làm việc (từ Thứ Hai đến Thứ Sáu) trong N ngày này."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương W và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng số ngày làm việc.",
        "constraints": "2 <= W <= 8; 1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= W <= 8; 1 <= N <= 10^4.",
            "Subtest 2 (60%): 2 <= W <= 8; 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "2 10",
                "explanation": (
                    "Bắt đầu từ Thứ Hai, 10 ngày gồm 1 tuần trọn vẹn (5 ngày làm việc) và thêm 3 ngày là Thứ Hai, Thứ Ba, Thứ Tư. "
                    "Cả 3 ngày dư đều là ngày làm việc nên tổng cộng có 5 + 3 = 8 ngày."
                ),
            },
            {
                "input": "6 5",
                "explanation": (
                    "Năm ngày liên tiếp kể từ Thứ Sáu gồm Thứ Sáu, Thứ Bảy, Chủ Nhật, Thứ Hai và Thứ Ba. "
                    "Bỏ Thứ Bảy và Chủ Nhật đi, ta đếm được đúng 3 ngày làm việc."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên W và N.",
            "Tách N ngày thành so_tuan = N // 7 tuần trọn vẹn và du = N % 7 ngày lẻ còn lại.",
            "Mỗi tuần trọn vẹn luôn có đúng 5 ngày làm việc nên ban đầu kq = so_tuan * 5.",
            "Duyệt du ngày lẻ (tối đa 6 ngày), xác định thứ từng ngày là (W - 2 + i) % 7 + 2; nếu thứ <= 6 thì cộng thêm 1 vào kq rồi in kq.",
        ],
        "solution": (
            "# Tách thành các tuần đủ (mỗi tuần 5 ngày làm việc) cộng tối đa 6 ngày dư\n"
            "w, n = map(int, input().split())\n"
            "so_tuan = n // 7\n"
            "du = n % 7\n"
            "kq = so_tuan * 5\n"
            "for i in range(du):\n"
            "    thu = (w - 2 + i) % 7 + 2\n"
            "    if thu <= 6:\n"
            "        kq += 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "w, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 10", 1),
            ("6 5", 1),
            ("7 2", 1),
            ("8 10000", 1),
            ("3 700000", 2),
            ("7 1000000000", 2),
            ("8 999999999999", 2),
            ("5 123456789012", 2),
            ("4 1000000000000", 2),
            ("6 1000000000000", 2),
        ],
    },
    # 22. TG080
    {
        "id": "TG080",
        "title": "Cộng K giây vào mốc thứ và giờ phút giây",
        "filename": "CONGGIAYTHU.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Tại trạm đo khí tượng nhỏ đặt trên sườn núi ở xã Bà Nà, đồng hồ dữ liệu khởi động "
            "vào ngày thứ W trong tuần (từ 2 đến 7 là Thứ Hai đến Thứ Bảy, 8 là Chủ Nhật) "
            "tại đúng thời điểm H giờ M phút S giây. "
            "Thiết bị được cài đặt sẽ phát tín hiệu hiệu chuẩn định kỳ sau đúng K giây kể từ lúc bật máy. "
            "Khi K có thể lên tới một nghìn tỷ giây tương đương rất nhiều năm, "
            "bạn Hoàng Phúc cần xác định ngay tín hiệu đó rơi vào thứ mấy và vào lúc mấy giờ mấy phút mấy giây."
        ),
        "requirement": (
            "Cho thời điểm bắt đầu gồm thứ W (từ 2 đến 8) và mốc giờ H:M:S cùng số giây K. "
            "Tìm thứ trong tuần và thời điểm giờ, phút, giây sau khi cộng thêm đúng K giây."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên W, H, M, S, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra bốn số nguyên cách nhau một dấu cách lần lượt là thứ mới, giờ, phút và giây.",
        "constraints": "2 <= W <= 8; 0 <= H <= 23; 0 <= M, S <= 59; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 10^5.",
            "Subtest 2 (60%): 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "2 23 59 50 25",
                "explanation": (
                    "Từ 23 giờ 59 phút 50 giây của Thứ Hai, cộng 10 giây đã tròn sang 0 giờ 0 phút 0 giây của Thứ Ba. "
                    "Cộng nốt 15 giây còn lại ta nhận được Thứ Ba lúc 0 giờ 0 phút 15 giây, tức 3 0 0 15."
                ),
            },
            {
                "input": "7 14 30 0 90000",
                "explanation": (
                    "Một ngày có 86400 giây nên 90000 giây bằng đúng 1 ngày và dư 3600 giây (tức 1 giờ). "
                    "Từ Thứ Bảy lúc 14:30:00 tiến thêm 1 ngày 1 giờ sẽ thành Chủ Nhật (thứ 8) lúc 15:30:00."
                ),
            },
        ],
        "steps": [
            "Đọc năm số nguyên W, H, M, S, K.",
            "Tính tổng số giây kể từ 00:00:00 của ngày bắt đầu là tong = H * 3600 + M * 60 + S + K.",
            "Tính số ngày tăng thêm them_ngay = tong // 86400 và số giây còn lại trong ngày giay_ngay = tong % 86400.",
            "Tính thu_moi = (W - 2 + them_ngay) % 7 + 2, tách giờ, phút, giây từ giay_ngay rồi in ra bốn số.",
        ],
        "solution": (
            "# Quy đổi sang tổng số giây rồi chia cho 86400 để lấy số ngày tăng thêm và giờ phút giây mới\n"
            "w, h, m, s, k = map(int, input().split())\n"
            "tong = h * 3600 + m * 60 + s + k\n"
            "them_ngay = tong // 86400\n"
            "giay_ngay = tong % 86400\n"
            "thu_moi = (w - 2 + them_ngay) % 7 + 2\n"
            "gio = giay_ngay // 3600\n"
            "phut = (giay_ngay % 3600) // 60\n"
            "giay = giay_ngay % 60\n"
            "print(thu_moi, gio, phut, giay)"
        ),
        "starterCode": (
            "w, h, m, s, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 23 59 50 25", 1),
            ("7 14 30 0 90000", 1),
            ("8 0 0 0 1", 1),
            ("5 12 34 56 100000", 1),
            ("8 23 59 59 86401", 2),
            ("3 6 0 0 604800", 2),
            ("4 18 45 30 100000000", 2),
            ("6 10 20 30 9876543210", 2),
            ("2 0 0 0 1000000000000", 2),
            ("8 23 59 59 1000000000000", 2),
        ],
    },
    # =========================================================================
    # NHÓM 4: ĐẾM - TỔ HỢP (DT074 .. DT080)
    # =========================================================================
    # 23. DT074
    {
        "id": "DT074",
        "title": "Đếm số có ba chữ số chia hết cho hàng đơn vị",
        "filename": "SO3CSCHIACUOI.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng thứ ba tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo phát cho mỗi tổ "
            "các thẻ tủ đồ đánh số liên tiếp từ 100 đến N. "
            "Nhóm của bạn Gia Hân đặt ra một trò chơi vui khi kiểm tra mã tủ: một thẻ ba chữ số được gọi là "
            "thẻ cân bằng nếu chữ số hàng đơn vị khác 0 và tổng của chữ số hàng trăm với chữ số hàng chục "
            "chia hết cho đúng chữ số hàng đơn vị đó. "
            "Gia Hân muốn đếm xem từ tủ số 100 đến tủ số N có tất cả bao nhiêu thẻ cân bằng như vậy."
        ),
        "requirement": (
            "Cho số nguyên dương N (100 <= N <= 999). Đếm số lượng số tự nhiên x từ 100 đến N "
            "có chữ số hàng đơn vị khác 0 và tổng hai chữ số đầu chia hết cho chữ số hàng đơn vị."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng các số thỏa mãn yêu cầu.",
        "constraints": "100 <= N <= 999.",
        "subtests": [
            "Subtest 1 (40%): 100 <= N <= 300.",
            "Subtest 2 (60%): 100 <= N <= 999.",
        ],
        "examples": [
            {
                "input": "115",
                "explanation": (
                    "Trong đoạn từ 100 đến 115 có ba số thỏa mãn là 101 (1 + 0 chia hết cho 1), "
                    "111 (1 + 1 chia hết cho 1) và 112 (1 + 1 chia hết cho 2). "
                    "Như vậy tổng số lượng đếm được là 3."
                ),
            },
            {
                "input": "125",
                "explanation": (
                    "Ngoài ba số 101, 111, 112 ở đoạn trước, từ 116 đến 125 có thêm hai số là 121 và 123 vì 1 + 2 = 3 chia hết cho 1 và 3. "
                    "Tổng cộng có 5 số thỏa mãn điều kiện."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và khởi tạo biến đếm dem = 0.",
            "Duyệt từng số x từ 100 đến N, tách ba chữ số: tram = x // 100, chuc = (x // 10) % 10, dv = x % 10.",
            "Kiểm tra nếu dv != 0 và (tram + chuc) % dv == 0 thì tăng biến dem lên 1.",
            "Sau khi duyệt hết đến N, in giá trị dem ra màn hình.",
        ],
        "solution": (
            "# Duyệt từng số ba chữ số từ 100 đến N và kiểm tra điều kiện chia hết\n"
            "n = int(input())\n"
            "dem = 0\n"
            "for x in range(100, n + 1):\n"
            "    tram = x // 100\n"
            "    chuc = (x // 10) % 10\n"
            "    dv = x % 10\n"
            "    if dv != 0 and (tram + chuc) % dv == 0:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100", 1),
            ("115", 1),
            ("125", 1),
            ("300", 1),
            ("350", 2),
            ("500", 2),
            ("678", 2),
            ("800", 2),
            ("950", 2),
            ("999", 2),
        ],
    },
    # 24. DT075
    {
        "id": "DT075",
        "title": "Tổng số trận giải bóng đá vòng tròn hai lượt",
        "filename": "SOTRANVONGTRON2.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật trên sân cỏ nhân tạo tại phường Thanh Khê, liên đội các trường tiểu học "
            "tổ chức giải bóng đá giao hữu mùa xuân với N đội bóng đăng ký tham dự. "
            "Ở vòng bảng, giải thi đấu theo thể thức vòng tròn hai lượt nên bất kỳ hai đội nào "
            "cũng gặp nhau đúng 2 trận gồm lượt đi và lượt về. "
            "Kết thúc vòng bảng, ban tổ chức tiếp tục xếp thêm K trận đấu kịch tính cho vòng chung kết tranh cúp. "
            "Bạn Nhật Hào giúp thầy tổng phụ trách tính tổng số trận đấu của cả giải để phân công trọng tài."
        ),
        "requirement": (
            "Một giải đấu có N đội thi đấu vòng tròn hai lượt (mỗi cặp đội gặp nhau đúng 2 trận) "
            "và sau đó có thêm K trận đấu vòng chung kết. Tính tổng số trận đấu của giải."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng số trận đấu của cả giải.",
        "constraints": "2 <= N <= 10^4; 0 <= K <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 20; 0 <= K <= 20.",
            "Subtest 2 (60%): 2 <= N <= 10^4; 0 <= K <= 1 000.",
        ],
        "examples": [
            {
                "input": "4 2",
                "explanation": (
                    "Với 4 đội có 6 cặp đấu và mỗi cặp đá 2 lượt nên vòng bảng có 4*3 = 12 trận. "
                    "Cộng thêm 2 trận vòng chung kết ta có tổng cộng 12 + 2 = 14 trận đấu."
                ),
            },
            {
                "input": "6 3",
                "explanation": (
                    "Sáu đội đá vòng tròn hai lượt tạo thành 6*5 = 30 trận đấu vòng bảng. "
                    "Thêm 3 trận đấu vòng chung kết nữa nên cả giải gồm 30 + 3 = 33 trận."
                ),
            },
        ],
        "steps": [
            "Đọc số đội N và số trận chung kết K.",
            "Nhận xét có N * (N - 1) // 2 cặp đội và mỗi cặp đấu 2 trận, nên số trận vòng bảng là N * (N - 1).",
            "Cộng thêm K trận vòng chung kết rồi in tổng số trận ra màn hình.",
        ],
        "solution": (
            "# Mỗi cặp trong N đội đấu 2 lượt cho ra N * (N - 1) trận, cộng thêm K trận chung kết\n"
            "n, k = map(int, input().split())\n"
            "vong_bang = n * (n - 1)\n"
            "print(vong_bang + k)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 0", 1),
            ("4 2", 1),
            ("6 3", 1),
            ("20 20", 1),
            ("50 10", 2),
            ("100 0", 2),
            ("500 250", 2),
            ("2500 500", 2),
            ("9999 999", 2),
            ("10000 1000", 2),
        ],
    },
    # 25. DT076
    {
        "id": "DT076",
        "title": "Đếm cách tách thành tổng ba số chẵn",
        "filename": "TACH3SOCHAN.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều thứ năm ở Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, cô giáo chuẩn bị "
            "một khay gồm N viên kẹo dẻo (với N là số chẵn) để chia thành ba gói quà cho ba tổ trực nhật. "
            "Mỗi gói quà đều phải chứa một số chẵn viên kẹo lớn hơn 0 và để tránh đếm lặp lại cùng một cách chia, "
            "cô yêu cầu ghi số kẹo của ba gói theo thứ tự không giảm từ bé đến lớn. "
            "Bạn Phương Thảo muốn tính xem với N viên kẹo ban đầu có tất cả bao nhiêu cách chia ba gói khác nhau."
        ),
        "requirement": (
            "Cho số nguyên dương chẵn N. Đếm số bộ ba số nguyên dương chẵn (a, b, c) "
            "thỏa mãn a <= b <= c và a + b + c = N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương chẵn N.",
        "outputDesc": "In ra một số nguyên là số bộ ba (a, b, c) thỏa mãn yêu cầu.",
        "constraints": "6 <= N <= 1 000; N là số chẵn.",
        "subtests": [
            "Subtest 1 (40%): 6 <= N <= 60.",
            "Subtest 2 (60%): 6 <= N <= 1 000.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Số 12 tách được thành ba bộ số chẵn không giảm là (2, 2, 8), (2, 4, 6) và (4, 4, 4). "
                    "Do đó có tất cả 3 cách tách hợp lệ."
                ),
            },
            {
                "input": "18",
                "explanation": (
                    "Với N = 18 ta liệt kê được bảy bộ gồm (2, 2, 14), (2, 4, 12), (2, 6, 10), (2, 8, 8), "
                    "(4, 4, 10), (4, 6, 8) và (6, 6, 6). "
                    "Tổng số cách chia bằng 7."
                ),
            },
        ],
        "steps": [
            "Đọc số chẵn N và đặt m = N // 2 để quy bài toán về đếm bộ nguyên dương x <= y <= z sao cho x + y + z = m.",
            "Cho x chạy từ 1 đến m // 3 vì 3 * x <= x + y + z = m.",
            "Với mỗi giá trị x, giá trị y hợp lệ chạy từ x đến (m - x) // 2 (để y <= z = m - x - y), nên có (m - x) // 2 - x + 1 cách chọn y.",
            "Cộng dồn số cách chọn qua mọi giá trị x rồi in tổng ra màn hình.",
        ],
        "solution": (
            "# Chia đôi N về m = N // 2 rồi đếm nhanh số bộ nguyên dương x <= y <= z có tổng bằng m\n"
            "n = int(input())\n"
            "m = n // 2\n"
            "dem = 0\n"
            "for x in range(1, m // 3 + 1):\n"
            "    y_max = (m - x) // 2\n"
            "    if y_max >= x:\n"
            "        dem += y_max - x + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6", 1),
            ("12", 1),
            ("18", 1),
            ("60", 1),
            ("100", 2),
            ("240", 2),
            ("500", 2),
            ("778", 2),
            ("998", 2),
            ("1000", 2),
        ],
    },
    # 26. DT077
    {
        "id": "DT077",
        "title": "Đếm đường đi trên lưới bắt buộc qua một trạm",
        "filename": "DUONGDIQUADIEM.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong sân chơi giao thông của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, "
            "các tuyến đường được kẻ thành lưới ô vuông từ điểm xuất phát (0, 0) đến đích (M, N). "
            "Mỗi bước, xe mô hình chỉ được đi sang phải 1 đơn vị hoặc đi lên trên 1 đơn vị. "
            "Ban tổ chức đặt một trạm tiếp nhiên liệu tại giao điểm (X, Y) và quy định xe bắt buộc đi qua trạm này "
            "trên hành trình tới đích. "
            "Bạn Tuấn Kiệt cần đếm tổng số tuyến đường hợp lệ rồi lấy phần dư khi chia cho 10^9 + 7."
        ),
        "requirement": (
            "Trên lưới tọa độ từ (0, 0) đến (M, N), mỗi bước chỉ đi sang phải (+1, 0) hoặc lên trên (0, +1). "
            "Đếm số đường đi từ (0, 0) đến (M, N) bắt buộc đi qua điểm (X, Y), chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên M, N, X, Y cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số đường đi hợp lệ chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= M, N <= 500; 0 <= X <= M; 0 <= Y <= N.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 15.",
            "Subtest 2 (60%): 1 <= M, N <= 500.",
        ],
        "examples": [
            {
                "input": "2 2 1 1",
                "explanation": (
                    "Từ (0, 0) đến trạm (1, 1) có 2 cách đi là phải-lên hoặc lên-phải. "
                    "Từ (1, 1) đến đích (2, 2) cũng có 2 cách đi nên tổng cộng có 2 * 2 = 4 đường đi."
                ),
            },
            {
                "input": "3 2 1 1",
                "explanation": (
                    "Chặng đầu từ (0, 0) đến (1, 1) gồm 2 cách đi, còn chặng sau từ (1, 1) đến (3, 2) cần 2 bước phải và 1 bước lên nên có 3 cách. "
                    "Nhân hai chặng lại ta được 2 * 3 = 6 đường đi hợp lệ."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số M, N, X, Y và tách hành trình thành hai chặng độc lập: từ (0, 0) đến (X, Y) và từ (X, Y) đến (M, N).",
            "Chặng một cần X bước sang phải và Y bước lên trên nên số cách đi là tổ hợp C(X + Y, X).",
            "Chặng hai cần dx = M - X bước sang phải và dy = N - Y bước lên trên nên số cách đi là tổ hợp C(dx + dy, dx).",
            "Tính từng tổ hợp bằng phép nhân chia dần rồi in tích hai chặng chia lấy dư cho 10^9 + 7.",
        ],
        "solution": (
            "# Nhân số đường đi chặng (0, 0) -> (X, Y) với chặng (X, Y) -> (M, N) rồi lấy dư 10^9 + 7\n"
            "m, n, x, y = map(int, input().split())\n"
            "mod = 1000000007\n"
            "c1 = 1\n"
            "k1 = min(x, y)\n"
            "for i in range(1, k1 + 1):\n"
            "    c1 = c1 * (x + y - i + 1) // i\n"
            "dx = m - x\n"
            "dy = n - y\n"
            "c2 = 1\n"
            "k2 = min(dx, dy)\n"
            "for i in range(1, k2 + 1):\n"
            "    c2 = c2 * (dx + dy - i + 1) // i\n"
            "print((c1 % mod) * (c2 % mod) % mod)"
        ),
        "starterCode": (
            "m, n, x, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 2 1 1", 1),
            ("3 2 1 1", 1),
            ("5 5 0 0", 1),
            ("15 15 7 8", 1),
            ("30 30 15 15", 2),
            ("100 100 50 50", 2),
            ("250 200 100 120", 2),
            ("400 350 200 175", 2),
            ("500 500 500 500", 2),
            ("500 500 250 250", 2),
        ],
    },
    # 27. DT078
    {
        "id": "DT078",
        "title": "Đếm cặp phần tử cùng chữ số hàng đơn vị",
        "filename": "CAPCUNGDUOI.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng thứ sáu tại sân Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, các bạn học sinh "
            "xếp hàng tham gia trò chơi ghép đôi theo mã số dự thi ghi trên áo. "
            "Mỗi bạn trong số N thí sinh mang một số nguyên dương từ a_1 đến a_N và hai bạn được gọi là "
            "cặp cùng đuôi nếu mã số của hai bạn có chung chữ số hàng đơn vị. "
            "Khi số lượng học sinh tham gia lên đến hàng trăm nghìn người ở ngày hội toàn thành phố, "
            "bạn Hồng Nhung cần thống kê nhanh có tất cả bao nhiêu cặp cùng đuôi khác nhau."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. "
            "Đếm số cặp chỉ số (i, j) với 1 <= i < j <= N sao cho a_i và a_j có cùng chữ số hàng đơn vị."
        ),
        "inputDesc": (
            "Dòng thứ nhất chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng số cặp chỉ số thỏa mãn yêu cầu.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n12 25 32 45 52",
                "explanation": (
                    "Nhóm có chữ số hàng đơn vị là 2 gồm ba số (12, 32, 52) tạo thành 3*2/2 = 3 cặp. "
                    "Nhóm có chữ số hàng đơn vị là 5 gồm hai số (25, 45) tạo thêm 1 cặp nên tổng cộng có 4 cặp."
                ),
            },
            {
                "input": "6\n11 21 31 41 19 29",
                "explanation": (
                    "Bốn số tận cùng bằng 1 tạo ra 4*3/2 = 6 cặp cùng đuôi. "
                    "Hai số tận cùng bằng 9 tạo thêm 1 cặp nữa nên đáp án bằng 6 + 1 = 7."
                ),
            },
        ],
        "steps": [
            "Đọc N và danh sách N số nguyên dương a.",
            "Tạo mảng dem gồm 10 phần tử khởi tạo bằng 0 để đếm số lần xuất hiện của từng chữ số hàng đơn vị từ 0 đến 9.",
            "Duyệt từng số x trong dãy a và tăng dem[x % 10] thêm 1.",
            "Với mỗi nhóm chữ số có c phần tử, cộng c * (c - 1) // 2 vào tổng kết quả rồi in ra màn hình.",
        ],
        "solution": (
            "# Gom các số theo chữ số hàng đơn vị 0..9 rồi tính tổng c * (c - 1) // 2\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = [0] * 10\n"
            "for x in a:\n"
            "    dem[x % 10] += 1\n"
            "kq = 0\n"
            "for c in dem:\n"
            "    kq += c * (c - 1) // 2\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n12 25 32 45 52", 1),
            ("6\n11 21 31 41 19 29", 1),
            ("4\n10 21 32 43", 1),
            (_dt078_cyc(200, [13, 27, 43, 57, 83]), 1),
            (_dt078_arith(1000, 10, 1), 2),
            (_dt078_cyc(10000, [15, 25, 35, 45]), 2),
            (_dt078_arith(25000, 7, 3), 2),
            (_dt078_cyc(50000, [101, 202, 303, 401, 502, 601]), 2),
            (_dt078_arith(100000, 1000, 5), 2),
            (_dt078_cyc(100000, [999999, 888889, 777779, 666669]), 2),
        ],
    },
    # 28. DT079
    {
        "id": "DT079",
        "title": "Đếm xâu chữ hoa có ít nhất một chữ A",
        "filename": "XAUCOCHUA.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi thiết kế mã thẻ thư viện tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "mỗi mã thẻ là một dãy đúng N ký tự chọn từ 26 chữ cái tiếng Anh in hoa từ A đến Z. "
            "Để dễ phân loại nhóm thẻ của học sinh khối năm, ban quản trị yêu cầu mỗi mã thẻ "
            "phải chứa ít nhất một chữ cái A ở bất kỳ vị trí nào. "
            "Vì số mã hợp lệ rất lớn khi N đạt tới một nghìn tỷ, "
            "bạn Khôi Nguyên cần tính số mã thẻ hợp lệ chia lấy dư cho 10^9 + 7."
        ),
        "requirement": (
            "Đếm số lượng xâu độ dài N tạo từ 26 chữ cái tiếng Anh in hoa A..Z có chứa ít nhất một chữ cái 'A'. "
            "Kết quả chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng xâu hợp lệ chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "2",
                "explanation": (
                    "Tổng số xâu độ dài 2 từ 26 chữ cái là 26*26 = 676, trong đó số xâu hoàn toàn không có chữ A là 25*25 = 625. "
                    "Trừ phần bù ta nhận được 676 - 625 = 51 xâu chứa ít nhất một chữ A."
                ),
            },
            {
                "input": "3",
                "explanation": (
                    "Với độ dài 3 có 26^3 = 17576 xâu tất cả và 25^3 = 15625 xâu không chứa chữ A nào. "
                    "Suy ra số xâu hợp lệ bằng 17576 - 15625 = 1951."
                ),
            },
        ],
        "steps": [
            "Đọc độ dài N và đặt hằng số MOD = 1000000007.",
            "Áp dụng quy tắc phần bù: tổng số xâu bất kỳ độ dài N là 26^N và số xâu không có chữ 'A' nào là 25^N.",
            "Dùng hàm lũy thừa nhanh theo mô-đun pow(26, N, MOD) và pow(25, N, MOD).",
            "Tính (pow(26, N, MOD) - pow(25, N, MOD)) % MOD rồi in kết quả ra màn hình.",
        ],
        "solution": (
            "# Dùng quy tắc phần bù: tất cả xâu (26^N) trừ các xâu không chứa chữ A (25^N) theo mod 10^9 + 7\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "tat_ca = pow(26, n, mod)\n"
            "khong_a = pow(25, n, mod)\n"
            "ket_qua = (tat_ca - khong_a) % mod\n"
            "print(ket_qua)"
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
            ("100", 2),
            ("10000", 2),
            ("100000000", 2),
            ("123456789012", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },
    # 29. DT080
    {
        "id": "DT080",
        "title": "Đếm nghiệm không âm phương trình 2x cộng 3y bằng N",
        "filename": "NGHIEM2X3Y.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại xưởng đóng gói đồ dùng học tập ở phường Ngũ Hành Sơn, những cây bút chì màu được xếp "
            "vào hai loại hộp nhỏ: hộp đôi chứa 2 cây bút và hộp ba chứa 3 cây bút. "
            "Hôm nay xưởng cần xếp tròn N cây bút vào x hộp đôi và y hộp ba vừa khít không dư cây nào, "
            "tức thỏa mãn 2*x + 3*y = N với x và y là số nguyên không âm. "
            "Khi đơn hàng có N lên đến một nghìn tỷ cây bút, "
            "bạn Chí Dũng muốn tính ngay có bao nhiêu cách chọn cặp hộp (x, y) khác nhau."
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số cặp số nguyên không âm (x, y) thỏa mãn phương trình 2 * x + 3 * y = N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số cặp nghiệm không âm (x, y).",
        "constraints": "2 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "11",
                "explanation": (
                    "Với N = 11 ta tìm được hai cặp nghiệm không âm là (4, 1) vì 2*4 + 3*1 = 11 "
                    "và (1, 3) vì 2*1 + 3*3 = 11. "
                    "Không còn cặp nào khác nên đáp án bằng 2."
                ),
            },
            {
                "input": "18",
                "explanation": (
                    "Số 18 tạo được bốn cặp nghiệm không âm là (9, 0), (6, 2), (3, 4) và (0, 6). "
                    "Do đó tổng số cặp (x, y) thỏa mãn phương trình bằng 4."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và nhận xét để x = (N - 3 * y) / 2 là số nguyên không âm thì 0 <= y <= N // 3 và y phải cùng tính chẵn lẻ với N.",
            "Tính giá trị lớn nhất có thể của y là ymax = N // 3.",
            "Nếu N chẵn thì các giá trị y chẵn trong đoạn [0, ymax] có số lượng là ymax // 2 + 1; nếu N lẻ thì các giá trị y lẻ trong [0, ymax] có số lượng là (ymax + 1) // 2.",
            "In số lượng nghiệm vừa tính được ra màn hình.",
        ],
        "solution": (
            "# Đếm số giá trị nguyên y trong [0, N // 3] có cùng tính chẵn lẻ với N\n"
            "n = int(input())\n"
            "ymax = n // 3\n"
            "if n % 2 == 0:\n"
            "    so_nghiem = ymax // 2 + 1\n"
            "else:\n"
            "    so_nghiem = (ymax + 1) // 2\n"
            "print(so_nghiem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("11", 1),
            ("18", 1),
            ("10000", 1),
            ("10001", 2),
            ("1000000", 2),
            ("12345678901", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
            ("999999999998", 2),
        ],
    },
]
