# -*- coding: utf-8 -*-
"""
Đợt 14b: 29 bài gốc mới cho ngân hàng Tin học trẻ Bảng A (Python)
Gồm 4 chuyên đề:
- day-so: DS082..DS088 (7 bài)
- chu-ky: CK081..CK088 (8 bài)
- thoi-gian: TG081..TG087 (7 bài)
- dem-to-hop: DT081..DT087 (7 bài)
"""


def _ck084_str(unit, reps, tail=""):
    return unit * reps + tail


def _ck085_graph(n, pre_len, cyc_len):
    # Đường đi từ trạm 1: pre_len đỉnh tiền chu kỳ rồi vào chu trình độ dài cyc_len
    p = [1] * (n + 1)
    total = pre_len + cyc_len
    for i in range(1, total):
        p[i] = i + 1
    p[total] = pre_len + 1
    for i in range(total + 1, n + 1):
        p[i] = ((i * 7 + 3) % n) + 1
    return f"{n}\n" + " ".join(str(p[i]) for i in range(1, n + 1))


def _ck087_case(p_len, n_val, seed, mod_v):
    vals = []
    cur = seed
    for i in range(p_len):
        cur = (cur * 37 + i * 13 + 11) % mod_v + 1
        vals.append(str(cur))
    return f"{p_len} {n_val}\n" + " ".join(vals)


def _ck088_case(n, start, k_steps, pre_len, cyc_len):
    # Xây dựng đồ thị hàm sao cho từ đỉnh start có tiền chu kỳ pre_len và chu trình cyc_len
    p = [1] * (n + 1)
    order = [start]
    for i in range(1, n + 1):
        if i != start:
            order.append(i)
    total = pre_len + cyc_len
    for idx in range(total - 1):
        p[order[idx]] = order[idx + 1]
    p[order[total - 1]] = order[pre_len]
    for idx in range(total, n):
        p[order[idx]] = order[(idx * 5 + 1) % total]
    return f"{n} {start} {k_steps}\n" + " ".join(str(p[i]) for i in range(1, n + 1))


def _tg081_case(n, start_m, max_gap, gap_pos):
    # Sinh N mốc thời gian không giảm trong một ngày có khoảng nghỉ lớn nhất đúng bằng max_gap
    lines = [str(n)]
    cur = start_m
    for i in range(n):
        lines.append(f"{cur // 60} {cur % 60}")
        if i + 1 == gap_pos:
            cur += max_gap
        elif cur < 1439 and (i % max(1, n // 400) == 0):
            cur += 1
            if cur > 1439:
                cur = 1439
    return "\n".join(lines)


def _dt083_case(n, seed, max_val):
    vals = []
    cur = seed
    for i in range(n):
        cur = (cur * 1103515245 + 12345 + i) % max_val + 1
        vals.append(str(cur))
    return f"{n}\n" + " ".join(vals)


PROBLEMS = [
    # =========================================================================
    # NHÓM 1: DÃY SỐ (DS082 .. DS088)
    # =========================================================================
    # 1. DS082
    {
        "id": "DS082",
        "title": "Tổng lập phương N số lẻ dương đầu tiên",
        "filename": "TONGLAPLE.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy tại xưởng thủ công Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "câu lạc bộ STEM tổ chức ghép các khối gỗ lập phương thành tháp trưng bày. "
            "Khối đầu tiên có cạnh 1 xăng-ti-mét, khối thứ hai có cạnh 3 xăng-ti-mét, "
            "khối thứ ba có cạnh 5 xăng-ti-mét và các khối sau mang cạnh là các số lẻ tăng dần. "
            "Nhóm bạn Đăng Khoa dự định ghép đủ N khối gỗ đầu tiên đặt trên bàn triển lãm. "
            "Đăng Khoa cần tính tổng thể tích của cả N khối lập phương này trước khi mua gỗ."
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính tổng lập phương của N số lẻ dương đầu tiên: "
            "S = 1^3 + 3^3 + 5^3 + ... + (2*N - 1)^3."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng lập phương của N số lẻ dương đầu tiên.",
        "constraints": "1 <= N <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Ba số lẻ dương đầu tiên là 1, 3 và 5 có lập phương tương ứng là 1, 27 và 125. "
                    "Cộng ba giá trị đó lại ta nhận được 1 + 27 + 125 = 153."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Bốn số lẻ dương đầu tiên gồm 1, 3, 5 và 7 với các lập phương là 1, 27, 125 và 343. "
                    "Tổng của bốn lập phương này bằng 1 + 27 + 125 + 343 = 496."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N từ đầu vào.",
            "Áp dụng công thức rút gọn 1^3 + 3^3 + ... + (2*N - 1)^3 = N^2 * (2*N^2 - 1), hoặc dùng vòng lặp cộng dồn lập phương từng số lẻ.",
            "Tính giá trị tổng S và in kết quả ra màn hình.",
        ],
        "solution": (
            "# Tính tổng lập phương N số lẻ dương đầu tiên bằng công thức N^2 * (2*N^2 - 1)\n"
            "n = int(input())\n"
            "binh_phuong = n * n\n"
            "tong = binh_phuong * (2 * binh_phuong - 1)\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("10", 1),
            ("50", 1),
            ("100", 2),
            ("500", 2),
            ("1234", 2),
            ("4567", 2),
            ("8000", 2),
            ("10000", 2),
        ],
    },
    # 2. DS083
    {
        "id": "DS083",
        "title": "Số hạng và tổng dãy k^2 + k + 1",
        "filename": "DAYK2K1.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ tư tại thư viện Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô phụ trách đố cả lớp về một dãy số quen thuộc bắt đầu bằng 3, 7, 13, 21, 31. "
            "Bạn Bảo Trâm quan sát kỹ và nhận ra phần tử thứ k luôn bằng tích k nhân với k + 1 rồi cộng thêm 1 đơn vị. "
            "Mỗi ngày đọc sách, nhóm của Bảo Trâm ghi nhận điểm thưởng theo đúng quy luật tăng dần thú vị ấy. "
            "Sau N ngày thi đua liên tiếp, Bảo Trâm muốn biết điểm thưởng riêng của ngày thứ N cùng tổng số điểm tích lũy được."
        ),
        "requirement": (
            "Xét dãy số có số hạng thứ k là a_k = k^2 + k + 1 (3, 7, 13, 21, 31, ...). "
            "Cho số nguyên dương N, tính số hạng thứ N và tổng N số hạng đầu tiên của dãy."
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
                "input": "3",
                "explanation": (
                    "Ba số hạng đầu tiên của dãy là a_1 = 3, a_2 = 7 và a_3 = 13 nên số hạng thứ ba bằng 13. "
                    "Tổng của ba số hạng này là 3 + 7 + 13 = 23."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Năm số hạng đầu lần lượt là 3, 7, 13, 21 và 31 nên phần tử thứ năm có giá trị 31. "
                    "Cộng cả năm số hạng lại ta được 3 + 7 + 13 + 21 + 31 = 75."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N.",
            "Tính trực tiếp số hạng thứ N theo công thức so_hang = N * N + N + 1.",
            "Áp dụng công thức tổng dãy tong = N * (N + 1) * (N + 2) // 3 + N để chạy tức thì với N lớn.",
            "In ra so_hang và tong trên cùng một dòng cách nhau một dấu cách.",
        ],
        "solution": (
            "# Tính trực tiếp số hạng thứ N và tổng N số hạng đầu của dãy a_k = k^2 + k + 1\n"
            "n = int(input())\n"
            "so_hang = n * n + n + 1\n"
            "tong = n * (n + 1) * (n + 2) // 3 + n\n"
            "print(so_hang, tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("50", 1),
            ("1000", 1),
            ("2500", 2),
            ("10000", 2),
            ("25000", 2),
            ("50000", 2),
            ("87654", 2),
            ("100000", 2),
        ],
    },
    # 3. DS084
    {
        "id": "DS084",
        "title": "Số hạng thứ N của dãy Recaman",
        "filename": "DAYRECAMAN.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ sinh hoạt Toán vui tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "thầy giáo giới thiệu trò chơi nhảy bước trên trục số bắt đầu từ vạch số 0. "
            "Ở bước thứ k, người chơi ưu tiên lùi k đơn vị nếu vị trí mới lớn hơn 0 và chưa từng ghé thăm. "
            "Nếu không lùi được, người chơi bước tiến thêm k đơn vị rồi đánh dấu lại vạch vừa dừng. "
            "Bạn Gia Hưng rất tò mò muốn biết sau đúng N bước nhảy theo quy tắc ấy thì người chơi sẽ đứng ở vạch số nào."
        ),
        "requirement": (
            "Xét dãy Recaman khởi đầu a_0 = 0. Với mỗi k từ 1 đến N: nếu a_{k-1} - k > 0 và giá trị này chưa từng xuất hiện "
            "trong các số hạng trước đó thì a_k = a_{k-1} - k, ngược lại a_k = a_{k-1} + k. Tìm giá trị a_N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là giá trị của số hạng a_N.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Bắt đầu từ a_0 = 0, ba bước đầu không lùi được nên lần lượt tiến tới a_1 = 1, a_2 = 3 và a_3 = 6. "
                    "Ở bước thứ tư có 6 - 4 = 2 > 0 chưa xuất hiện nên a_4 = 2, sau đó bước năm phải tiến thành a_5 = 2 + 5 = 7."
                ),
            },
            {
                "input": "8",
                "explanation": (
                    "Tiếp nối từ a_5 = 7, bước sáu cho 7 - 6 = 1 đã có nên a_6 = 13 và bước bảy có 13 - 7 = 6 đã xuất hiện nên a_7 = 20. "
                    "Đến bước tám, 20 - 8 = 12 là số dương chưa từng gặp nên a_8 = 12."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N, khởi tạo vị trí hiện tại cur = 0 và tập hợp da_co = {0} để tra cứu nhanh.",
            "Duyệt k từ 1 đến N: tính thử lui = cur - k.",
            "Nếu lui > 0 và lui không nằm trong da_co thì gán cur = lui, ngược lại gán cur = cur + k, rồi thêm cur vào da_co.",
            "Kết thúc vòng lặp, in ra giá trị cur chính là a_N.",
        ],
        "solution": (
            "# Mô phỏng dãy Recaman trong O(N) bằng tập hợp set để kiểm tra giá trị đã xuất hiện\n"
            "n = int(input())\n"
            "da_co = {0}\n"
            "cur = 0\n"
            "for k in range(1, n + 1):\n"
            "    lui = cur - k\n"
            "    if lui > 0 and lui not in da_co:\n"
            "        cur = lui\n"
            "    else:\n"
            "        cur = cur + k\n"
            "    da_co.add(cur)\n"
            "print(cur)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("5", 1),
            ("10", 1),
            ("50", 1),
            ("200", 2),
            ("1000", 2),
            ("10000", 2),
            ("35000", 2),
            ("75000", 2),
            ("100000", 2),
        ],
    },
    # 4. DS085
    {
        "id": "DS085",
        "title": "Kiểm tra hiệu hai số chính phương dương",
        "filename": "HIEUHAICP.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong sân vườn Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, đội mỹ thuật muốn lát một khung viền hình vuông "
            "bằng đúng N viên gạch vuông kích thước bằng nhau. "
            "Khung viền được tạo thành bằng cách xếp một hình vuông lớn cạnh a viên gạch rồi khoét bỏ ở giữa "
            "một ô vuông trống cạnh b viên gạch sao cho cả hai cạnh đều là số nguyên dương và a lớn hơn b. "
            "Trước khi mang gạch ra xếp thử, bạn Minh Triết cần kiểm tra xem số viên gạch N hiện có "
            "có đủ để tạo nên một khung viền đẹp như vậy hay không."
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem có tồn tại hai số nguyên dương a và b (a > b >= 1) "
            "sao cho a^2 - b^2 = N hay không. In YES nếu tồn tại, ngược lại in NO."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N biểu diễn được thành hiệu hai số chính phương dương, ngược lại in NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Chọn hai cạnh nguyên dương a = 4 và b = 2 ta có 4^2 - 2^2 = 16 - 4 = 12. "
                    "Vì tìm được cặp (a, b) thỏa mãn a > b >= 1 nên câu trả lời là YES."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Muốn a^2 - b^2 = 4 với a, b nguyên không âm thì chỉ có cặp a = 2, b = 0, không thỏa mãn b >= 1. "
                    "Do không tồn tại hai số chính phương dương có hiệu bằng 4 nên kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N.",
            "Phân tích a^2 - b^2 = (a - b)*(a + b): hai thừa số cùng tính chẵn lẻ và thừa số lớn hơn chặt thừa số nhỏ.",
            "Suy ra N biểu diễn được khi và chỉ khi N là số lẻ từ 3 trở lên, hoặc N chia hết cho 4 và từ 8 trở lên.",
            "Kiểm tra điều kiện đó rồi in YES hoặc NO.",
        ],
        "solution": (
            "# N = a^2 - b^2 (a > b >= 1) <=> N lẻ >= 3 hoặc N chia hết cho 4 và >= 8\n"
            "n = int(input())\n"
            "if (n % 2 == 1 and n >= 3) or (n % 4 == 0 and n >= 8):\n"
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
            ("4", 1),
            ("12", 1),
            ("998", 1),
            ("1001", 2),
            ("2026", 2),
            ("40000", 2),
            ("123456", 2),
            ("500002", 2),
            ("999999", 2),
        ],
    },
    # 5. DS086
    {
        "id": "DS086",
        "title": "Tổng các tích cặp lẻ chẵn liên tiếp",
        "filename": "TONGTICHLECHAN.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Cuối tuần ở Trung tâm Văn hóa phường Cẩm Lệ, các bạn nhỏ chơi trò xếp thảm hình chữ nhật "
            "thành một dãy dài dọc sân khấu. "
            "Tấm thảm thứ nhất rộng 1 x 2 mét vuông, tấm thứ hai rộng 3 x 4 mét vuông, "
            "tấm thứ ba rộng 5 x 6 mét vuông và tấm thứ k có kích thước (2*k - 1) x (2*k) mét vuông. "
            "Với số lượng thảm N rất lớn trong bài mô phỏng, "
            "bạn Hoàng Phúc muốn tìm phần dư của tổng diện tích N tấm thảm đầu tiên khi chia cho 10^9 + 7."
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính giá trị tổng S = 1*2 + 3*4 + 5*6 + ... + (2*N - 1)*(2*N) "
            "chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra phần dư của tổng S khi chia cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Ba số hạng đầu tiên của tổng lần lượt là 1*2 = 2, 3*4 = 12 và 5*6 = 30. "
                    "Cộng cả ba số hạng lại được 2 + 12 + 30 = 44, chia cho 10^9 + 7 vẫn dư 44."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Ngoài ba số hạng 2, 12, 30 ở trên, số hạng thứ tư là 7*8 = 56. "
                    "Tổng bốn số hạng bằng 44 + 56 = 100 và số dư khi chia cho 10^9 + 7 là 100."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và đặt hằng số MOD = 1000000007.",
            "Rút gọn tổng 1*2 + 3*4 + ... + (2*N - 1)*(2*N) = 4*sum(k^2) - 2*sum(k) = N*(N + 1)*(4*N - 1) // 3.",
            "Vì Python hỗ trợ số nguyên lớn, tính trực tiếp biểu thức rồi lấy phần dư cho MOD.",
            "In kết quả thu được ra màn hình.",
        ],
        "solution": (
            "# Áp dụng công thức rút gọn O(1): sum((2k-1)*2k) = N*(N+1)*(4*N-1)//3\n"
            "MOD = 1000000007\n"
            "n = int(input())\n"
            "tong = n * (n + 1) * (4 * n - 1) // 3\n"
            "print(tong % MOD)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("100", 1),
            ("10000", 1),
            ("100000", 2),
            ("1000000", 2),
            ("123456789", 2),
            ("1000000000", 2),
            ("987654321012", 2),
            ("1000000000000", 2),
        ],
    },
    # 6. DS087
    {
        "id": "DS087",
        "title": "Bội thứ N của A không chia hết cho B",
        "filename": "BOIAKHONGBTHUN.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong hội trại thiếu nhi ở phường Liên Chiểu, ban tổ chức đánh số liên tiếp cho các cọc cắm cờ "
            "từ 1 trở đi dọc theo con đường ven biển. "
            "Đội của bạn Thảo Vy phụ trách treo dải ruy-băng tại mọi cọc có số hiệu chia hết cho A, "
            "nhưng phải bỏ qua những cọc có số hiệu chia hết cho B vì đó là vị trí đặt loa phát thanh. "
            "Các vị trí hợp lệ được liệt kê theo thứ tự tăng dần từ nhỏ đến lớn. "
            "Thảo Vy muốn xác định ngay số hiệu của chiếc cọc thứ N mà đội mình cần treo ruy-băng."
        ),
        "requirement": (
            "Xếp tăng dần tất cả các số nguyên dương chia hết cho A nhưng không chia hết cho B "
            "(biết A không chia hết cho B). Tìm số hạng đứng ở vị trí thứ N trong dãy đó."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số hạng thứ N của dãy thỏa mãn yêu cầu.",
        "constraints": "1 <= A, B <= 10^5; 1 <= N <= 10^12; A không chia hết cho B.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 100; 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= A, B <= 10^5; 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "2 6 5",
                "explanation": (
                    "Các số chia hết cho 2 nhưng không chia hết cho 6 theo thứ tự tăng dần là 2, 4, 8, 10, 14, 16, ... "
                    "Bỏ qua các bội của 6 như 6 và 12, số hạng đứng ở vị trí thứ năm là 14."
                ),
            },
            {
                "input": "3 4 4",
                "explanation": (
                    "Dãy bội của 3 không chia hết cho 4 mở đầu bằng 3, 6, 9, 15, 18 vì số 12 chia hết cho 4 bị loại. "
                    "Như vậy phần tử thứ tư của dãy bằng 15."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương A, B và N.",
            "Tìm ước chung lớn nhất g của A và B bằng thuật toán Euclid, rồi tính bội chung nhỏ nhất L = A // g * B.",
            "Trong mỗi chu kỳ độ dài L có đúng m = L // A - 1 số chia hết cho A mà không chia hết cho B.",
            "Tính số chu kỳ trọn vẹn q = (N - 1) // m và vị trí dư r = (N - 1) % m + 1, khi đó kết quả là q * L + r * A.",
        ],
        "solution": (
            "# Trong mỗi chu kỳ L = BCNN(A, B) có đúng m = L // A - 1 số hợp lệ\n"
            "a, b, n = map(int, input().split())\n"
            "x = a\n"
            "y = b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "bcnn = a // x * b\n"
            "so_moi_ck = bcnn // a - 1\n"
            "nhom = (n - 1) // so_moi_ck\n"
            "du = (n - 1) % so_moi_ck + 1\n"
            "print(nhom * bcnn + du * a)"
        ),
        "starterCode": (
            "a, b, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 6 5", 1),
            ("3 4 4", 1),
            ("15 10 25", 1),
            ("7 12 10000", 1),
            ("6 15 100000", 2),
            ("100 150 999999", 2),
            ("12345 67890 1000000000", 2),
            ("99991 99989 100000000000", 2),
            ("50000 75000 500000000000", 2),
            ("100000 99999 1000000000000", 2),
        ],
    },
    # 7. DS088
    {
        "id": "DS088",
        "title": "Số hạng Tribonacci thứ N với N rất lớn",
        "filename": "TRIBONACCILON.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại buổi giao lưu học sinh giỏi Tin học ở phường Ngũ Hành Sơn, thầy huấn luyện viên đưa ra bài toán "
            "về đàn ong thợ xây tổ theo quy luật Tribonacci. "
            "Ba ngày đầu tiên, số ô mật mới xây lần lượt là 1, 1 và 2 ô. "
            "Từ ngày thứ tư trở đi, số ô mật mới xây trong mỗi ngày luôn bằng tổng số ô mật của ba ngày liền trước cộng lại. "
            "Vì số ngày N rất lớn nên số ô mật tăng cực nhanh, bạn Tuấn Kiệt cần tính phần dư của số ô mật "
            "vào ngày thứ N khi chia cho 10^9 + 7."
        ),
        "requirement": (
            "Xét dãy Tribonacci xác định bởi T_1 = 1, T_2 = 1, T_3 = 2 và T_k = T_{k-1} + T_{k-2} + T_{k-3} với k >= 4. "
            "Cho số nguyên dương N, tính T_N chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra phần dư của số hạng T_N khi chia cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Sáu số hạng đầu của dãy lần lượt là T_1 = 1, T_2 = 1, T_3 = 2, T_4 = 4, T_5 = 7 và T_6 = 2 + 4 + 7 = 13. "
                    "Số dư của 13 khi chia cho 10^9 + 7 chính là 13."
                ),
            },
            {
                "input": "8",
                "explanation": (
                    "Từ T_6 = 13 ta tính tiếp T_7 = 4 + 7 + 13 = 24 rồi T_8 = 7 + 13 + 24 = 44. "
                    "Do đó giá trị cần in là 44."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N; nếu N <= 2 in 1, nếu N == 3 in 2.",
            "Biểu diễn bước chuyển [T_k, T_{k-1}, T_{k-2}] bằng ma trận 3x3 gồm các hàng [1, 1, 1], [1, 0, 0], [0, 1, 0].",
            "Dùng lũy thừa nhị phân trên ma trận 3x3 (chia lấy dư 10^9 + 7) để tính M^(N - 3) trong O(log N).",
            "Nhân hàng đầu của ma trận kết quả với bộ khởi đầu (2, 1, 1) rồi lấy dư 10^9 + 7 và in ra.",
        ],
        "solution": (
            "# Lũy thừa nhanh ma trận 3x3 trong O(log N) để tìm số Tribonacci thứ N mod 10^9+7\n"
            "MOD = 1000000007\n"
            "n = int(input())\n"
            "if n <= 2:\n"
            "    print(1)\n"
            "elif n == 3:\n"
            "    print(2)\n"
            "else:\n"
            "    kq = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]\n"
            "    co_so = [[1, 1, 1], [1, 0, 0], [0, 1, 0]]\n"
            "    mu = n - 3\n"
            "    while mu > 0:\n"
            "        if mu % 2 == 1:\n"
            "            tam = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]\n"
            "            for i in range(3):\n"
            "                for j in range(3):\n"
            "                    s = 0\n"
            "                    for k in range(3):\n"
            "                        s += kq[i][k] * co_so[k][j]\n"
            "                    tam[i][j] = s % MOD\n"
            "            kq = tam\n"
            "        tam2 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]\n"
            "        for i in range(3):\n"
            "            for j in range(3):\n"
            "                s = 0\n"
            "                for k in range(3):\n"
            "                    s += co_so[i][k] * co_so[k][j]\n"
            "                tam2[i][j] = s % MOD\n"
            "        co_so = tam2\n"
            "        mu //= 2\n"
            "    dap_an = (kq[0][0] * 2 + kq[0][1] * 1 + kq[0][2] * 1) % MOD\n"
            "    print(dap_an)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("6", 1),
            ("25", 1),
            ("10000", 1),
            ("100000", 2),
            ("1000000", 2),
            ("1000000000", 2),
            ("123456789012", 2),
            ("99999999999999", 2),
            ("1000000000000000", 2),
        ],
    },
    # =========================================================================
    # NHÓM 2: CHU KỲ (CK081 .. CK088)
    # =========================================================================
    # 8. CK081
    {
        "id": "CK081",
        "title": "Màu đèn sân khấu đổi mỗi 2 giây",
        "filename": "DEN6MAU2GIAY.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tối thứ sáu tại sân khấu văn nghệ Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cột đèn trang trí tự động đổi lần lượt qua sáu màu quen thuộc là DO, CAM, VANG, LUC, LAM và TIM. "
            "Mỗi màu giữ sáng đúng 2 giây liên tục rồi chuyển sang màu kế tiếp, hết màu TIM lại quay về màu DO "
            "tạo thành một vòng lặp đều đặn kéo dài 12 giây. "
            "Nhóm múa của bạn Khánh Ngân muốn canh đúng thời điểm ra sân khấu theo sắc đèn yêu thích. "
            "Khánh Ngân cần xác định tên màu đèn đang chiếu sáng vào đúng giây thứ N."
        ),
        "requirement": (
            "Đèn sân khấu sáng lặp lại theo chu kỳ 6 màu DO, CAM, VANG, LUC, LAM, TIM, mỗi màu kéo dài đúng 2 giây "
            "(giây 1 và 2 sáng DO, giây 3 và 4 sáng CAM, ..., giây 11 và 12 sáng TIM, rồi lặp lại). "
            "Cho giây thứ N, in ra tên màu đèn tại thời điểm đó."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một trong sáu chuỗi DO, CAM, VANG, LUC, LAM hoặc TIM.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Trong chu kỳ 12 giây đầu tiên, giây 1 và 2 là màu DO, giây 3 và 4 là màu CAM. "
                    "Sang giây thứ 5 đèn vừa chuyển sang màu VANG nên kết quả là VANG."
                ),
            },
            {
                "input": "24",
                "explanation": (
                    "Vì 24 chia hết cho 12 nên giây thứ 24 nằm ở giây cuối cùng của chu kỳ thứ hai. "
                    "Hai giây cuối mỗi chu kỳ luôn là màu TIM nên đèn sáng màu TIM."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và tạo danh sách sáu màu theo thứ tự DO, CAM, VANG, LUC, LAM, TIM.",
            "Tìm vị trí trong chu kỳ 12 giây bằng phép chia dư pos = (N - 1) % 12.",
            "Chia nguyên pos cho 2 để xác định chỉ số màu tương ứng rồi in tên màu ra màn hình.",
        ],
        "solution": (
            "# Chu kỳ đèn dài 12 giây, mỗi màu sáng 2 giây nên chỉ số màu là ((N - 1) % 12) // 2\n"
            "n = int(input())\n"
            "mau = [\"DO\", \"CAM\", \"VANG\", \"LUC\", \"LAM\", \"TIM\"]\n"
            "chi_so = ((n - 1) % 12) // 2\n"
            "print(mau[chi_so])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("5", 1),
            ("24", 1),
            ("99", 1),
            ("120", 2),
            ("503", 2),
            ("12345", 2),
            ("250000", 2),
            ("999998", 2),
            ("1000000", 2),
        ],
    },
    # 9. CK082
    {
        "id": "CK082",
        "title": "Số chuyến khứ hồi và hướng tàu du lịch",
        "filename": "TAUKHUHOI.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật ở khu sinh thái tại xã Hòa Vang, một chiếc tàu gỗ chở khách chạy khứ hồi "
            "liên tục giữa bến A và bến B mà không nghỉ. "
            "Mỗi lượt đi từ A sang B mất đúng T1 phút, còn lượt quay từ B về A mất đúng T2 phút. "
            "Tàu rời bến A lúc 0 phút và lặp đều đặn hành trình đó suốt cả ngày. "
            "Sau đúng M phút kể từ lúc khởi hành, bạn Gia Bảo muốn biết tàu đã xong bao nhiêu chuyến khứ hồi trọn vẹn "
            "và đang di chuyển theo hướng nào."
        ),
        "requirement": (
            "Tàu chạy khứ hồi liên tục: lượt đi A -> B mất T1 phút, lượt về B -> A mất T2 phút. "
            "Sau M phút, tính số chuyến khứ hồi trọn vẹn đã hoàn thành và hướng đang chạy "
            "(in 1 nếu phần dư của M khi chia cho T1 + T2 nhỏ hơn T1, ngược lại in 2)."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương T1, T2 và M cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số chuyến khứ hồi trọn vẹn và mã hướng (1 hoặc 2).",
        "constraints": "1 <= T1, T2 <= 10^4; T1 + T2 <= M <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T1, T2 <= 200; T1 + T2 <= M <= 1 000.",
            "Subtest 2 (60%): 1 <= T1, T2 <= 10^4; T1 + T2 <= M <= 10^6.",
        ],
        "examples": [
            {
                "input": "10 15 55",
                "explanation": (
                    "Một chuyến khứ hồi trọn vẹn kéo dài 10 + 15 = 25 phút nên sau 55 phút tàu đi xong 2 chuyến tròn và dư 5 phút. "
                    "Vì 5 < 10 nên tàu đang ở lượt đi từ A sang B, do đó in 2 và 1."
                ),
            },
            {
                "input": "12 18 75",
                "explanation": (
                    "Mỗi vòng khứ hồi tốn 12 + 18 = 30 phút nên trong 75 phút tàu hoàn tất 2 chuyến trọn vẹn và dư 15 phút. "
                    "Do 15 >= 12 nên tàu đã qua bến B và đang quay về bến A, kết quả là 2 và 2."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương T1, T2 và M.",
            "Tính thời gian một chuyến khứ hồi chu_ky = T1 + T2.",
            "Số chuyến khứ hồi trọn vẹn là M // chu_ky, phần thời gian dư là du = M % chu_ky.",
            "Nếu du < T1 thì gán hướng bằng 1, ngược lại gán bằng 2, rồi in cả hai số.",
        ],
        "solution": (
            "# Mỗi chuyến khứ hồi tốn T1 + T2 phút; so sánh phần dư với T1 để biết hướng chạy\n"
            "t1, t2, m = map(int, input().split())\n"
            "chu_ky = t1 + t2\n"
            "so_chuyen = m // chu_ky\n"
            "du = m % chu_ky\n"
            "if du < t1:\n"
            "    huong = 1\n"
            "else:\n"
            "    huong = 2\n"
            "print(so_chuyen, huong)"
        ),
        "starterCode": (
            "t1, t2, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 15 55", 1),
            ("12 18 75", 1),
            ("20 20 80", 1),
            ("150 200 950", 1),
            ("100 150 5000", 2),
            ("350 450 24350", 2),
            ("1234 2345 100000", 2),
            ("5000 5000 500000", 2),
            ("7500 9000 999999", 2),
            ("10000 10000 1000000", 2),
        ],
    },
    # 10. CK083
    {
        "id": "CK083",
        "title": "Đếm bit 1 trên đoạn trong chuỗi bit tuần hoàn",
        "filename": "BIT1DOANCHUKY.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong phòng Tin học Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, nhóm thực hành lập trình bảng đèn LED "
            "chạy dòng tín hiệu nhị phân vô tận. "
            "Tín hiệu lặp lại theo khuôn gồm A bit 1 nối tiếp bởi B bit 0, "
            "tạo thành chuỗi dài đánh số vị trí từ 1 trở đi. "
            "Khi kiểm tra màn hình từ vị trí L đến R, mỗi bit 1 ứng với một bóng đèn đang sáng. "
            "Bạn Bảo Ngọc cần đếm nhanh có bao nhiêu bit 1 xuất hiện trong đoạn vị trí từ L đến R."
        ),
        "requirement": (
            "Cho chuỗi bit lặp vô hạn gồm A bit '1' nối tiếp bởi B bit '0', đánh số vị trí từ 1. "
            "Đếm số lượng bit '1' nằm trong đoạn vị trí [L, R] (tính cả hai đầu mút)."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương A, B, L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số lượng bit '1' trong đoạn [L, R].",
        "constraints": "1 <= A, B <= 10^4; 1 <= L <= R <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 100; 1 <= L <= R <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^4; 1 <= L <= R <= 10^6.",
        ],
        "examples": [
            {
                "input": "2 3 2 7",
                "explanation": (
                    "Chuỗi lặp mở đầu là 1100011000 nên đoạn từ vị trí 2 đến vị trí 7 gồm các ký tự 1, 0, 0, 0, 1 và 1. "
                    "Đếm trong đoạn này có đúng 3 bit '1'."
                ),
            },
            {
                "input": "3 2 1 12",
                "explanation": (
                    "Chu kỳ dài 5 gồm 11100 nên 12 ký tự đầu là 111001110011. "
                    "Hai chu kỳ đầy đủ đóng góp 6 bit '1' và 2 vị trí cuối đều là '1' nên tổng cộng có 8 bit '1'."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên dương A, B, L, R và tính độ dài một chu kỳ chu_ky = A + B.",
            "Tính số bit '1' từ vị trí 1 đến R bằng công thức (R // chu_ky) * A + min(R % chu_ky, A).",
            "Tính tương tự số bit '1' từ vị trí 1 đến L - 1.",
            "Lấy kết quả tại R trừ đi kết quả tại L - 1 rồi in ra màn hình.",
        ],
        "solution": (
            "# Đếm số bit 1 trong [1, R] trừ đi số bit 1 trong [1, L - 1]\n"
            "a, b, l, r = map(int, input().split())\n"
            "chu_ky = a + b\n"
            "dem_r = (r // chu_ky) * a + min(r % chu_ky, a)\n"
            "truoc_l = l - 1\n"
            "dem_l = (truoc_l // chu_ky) * a + min(truoc_l % chu_ky, a)\n"
            "print(dem_r - dem_l)"
        ),
        "starterCode": (
            "a, b, l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 2 7", 1),
            ("3 2 1 12", 1),
            ("5 5 11 45", 1),
            ("30 70 100 1000", 1),
            ("100 200 500 5000", 2),
            ("123 456 789 98765", 2),
            ("1000 1000 1 250000", 2),
            ("3456 6544 12345 654321", 2),
            ("9999 1 10000 999999", 2),
            ("5000 10000 1 1000000", 2),
        ],
    },
    # 11. CK084
    {
        "id": "CK084",
        "title": "Chu kỳ ngắn nhất sinh ra xâu S",
        "filename": "CHUKYNGANNHATKMP.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều thứ năm ở câu lạc bộ mỹ thuật tại xã Bà Nà, các em nhỏ in một băng rôn dài "
            "chứa dãy ký hiệu chữ cái thường S để trang trí quanh hàng rào vườn hoa. "
            "Cô giáo cho biết băng rôn này được in bằng một con dấu ngắn gồm p chữ cái đầu tiên của S "
            "đóng lặp đi lặp lại liên tiếp rồi cắt bỏ phần thừa ở cuối. "
            "Để tiết kiệm chi phí khắc con dấu mới cho năm sau, bạn Thiên Ân muốn tìm độ dài p nhỏ nhất "
            "có thể tạo ra đúng toàn bộ băng rôn S hiện tại."
        ),
        "requirement": (
            "Cho xâu S gồm các chữ cái tiếng Anh in thường. Tìm số nguyên dương p nhỏ nhất (1 <= p <= |S|) "
            "sao cho S là tiền tố của xâu lặp vô hạn S[:p], tức S[i] = S[i - p] với mọi i từ p đến |S| - 1."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu ký tự chữ cái thường S.",
        "outputDesc": "In ra một số nguyên là độ dài chu kỳ nhỏ nhất p.",
        "constraints": "2 <= |S| <= 10^5; S chỉ gồm các chữ cái thường từ 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abcabca",
                "explanation": (
                    "Lặp đoạn đầu \"abc\" độ dài 3 ta được \"abcabcabc...\" chứa đúng \"abcabca\" ở bảy ký tự đầu. "
                    "Các độ dài 1 và 2 không khớp hết xâu nên chu kỳ ngắn nhất là 3."
                ),
            },
            {
                "input": "ababab",
                "explanation": (
                    "Đoạn \"ab\" độ dài 2 lặp ba lần tạo thành đúng xâu \"ababab\". "
                    "Vì các ký tự không giống nhau hoàn toàn nên chu kỳ 1 không hợp lệ và đáp án là 2."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và tính độ dài n = len(S).",
            "Xây dựng mảng tiền tố KMP pi độ dài n, trong đó pi[i] là độ dài tiền tố thực sự dài nhất của S[:i+1] trùng với hậu tố của nó.",
            "Nhận xét rằng chu kỳ nhỏ nhất của xâu S luôn bằng n - pi[n - 1].",
            "In giá trị n - pi[n - 1] ra màn hình.",
        ],
        "solution": (
            "# Tính mảng tiền tố KMP pi trong O(|S|); chu kỳ nhỏ nhất là len(S) - pi[-1]\n"
            "s = input().strip()\n"
            "n = len(s)\n"
            "pi = [0] * n\n"
            "j = 0\n"
            "for i in range(1, n):\n"
            "    while j > 0 and s[i] != s[j]:\n"
            "        j = pi[j - 1]\n"
            "    if s[i] == s[j]:\n"
            "        j += 1\n"
            "    pi[i] = j\n"
            "print(n - pi[n - 1])"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abcabca", 1),
            ("ababab", 1),
            ("aaaaa", 1),
            (_ck084_str("abacaba", 25, "aba"), 1),
            ("abcdefg", 2),
            (_ck084_str("xyzuv", 1000, "xy"), 2),
            (_ck084_str("a" * 99 + "b", 100, "a" * 50), 2),
            (_ck084_str("danang", 5000, "dan"), 2),
            (_ck084_str("abacabad", 10000, "abac"), 2),
            (_ck084_str("abcdefghij", 10000, ""), 2),
        ],
    },
    # 12. CK085
    {
        "id": "CK085",
        "title": "Độ dài tiền chu kỳ và chu trình trạm mũi tên",
        "filename": "TIENCHUKYVACHU.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật trong công viên tại phường Hải Châu, ban tổ chức trò chơi truy tìm kho báu "
            "đặt N trạm dừng đánh số từ 1 đến N. "
            "Tại mỗi trạm i có đúng một biển mũi tên chỉ dẫn người chơi đi thẳng đến trạm kế tiếp mang số hiệu p_i. "
            "Xuất phát từ trạm 1 và đi mãi theo mũi tên, hành trình chắc chắn sẽ có lúc quay lại một trạm cũ "
            "rồi xoay vòng vĩnh viễn trong một chu trình khép kín. "
            "Bạn Bảo Long muốn xác định độ dài đoạn đường đi trước khi bước vào chu trình cùng số trạm nằm trong chu trình ấy."
        ),
        "requirement": (
            "Có N trạm đánh số từ 1 đến N, từ trạm i có mũi tên trỏ sang trạm p_i. "
            "Bắt đầu từ trạm 1, tính độ dài phần tiền chu kỳ (số trạm đi qua trước khi gặp trạm vào chu trình) "
            "và độ dài chu trình lặp vô hạn."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương p_1, p_2, ..., p_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là độ dài tiền chu kỳ và độ dài chu trình.",
        "constraints": "2 <= N <= 10^5; 1 <= p_i <= N.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4\n2 3 4 2",
                "explanation": (
                    "Đi từ trạm 1 theo mũi tên ta có dãy trạm 1 -> 2 -> 3 -> 4 -> 2 -> ... "
                    "Trạm 2 lặp lại đầu tiên sau 1 bước đi qua trạm 1 nên tiền chu kỳ dài 1 và chu trình (2, 3, 4) dài 3."
                ),
            },
            {
                "input": "6\n2 3 4 5 6 3",
                "explanation": (
                    "Hành trình xuất phát từ 1 đi qua 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 3 -> ... "
                    "Có 2 trạm trước khi vào chu trình (trạm 1 và 2) và chu trình gồm 4 trạm (3, 4, 5, 6) nên in 2 và 4."
                ),
            },
        ],
        "steps": [
            "Đọc số N và mảng mũi tên p (đánh chỉ số từ 1 đến N).",
            "Tạo mảng buoc gồm N + 1 phần tử khởi tạo bằng -1 để lưu thời điểm đầu tiên ghé thăm từng trạm.",
            "Bắt đầu từ trạm u = 1 với biến dem = 0, lặp khi buoc[u] == -1: ghi buoc[u] = dem, chuyển u = p[u] và tăng dem.",
            "Khi gặp lại trạm u đã thăm, độ dài tiền chu kỳ là buoc[u] và độ dài chu trình là dem - buoc[u].",
        ],
        "solution": (
            "# Ghi lại thời điểm thăm từng trạm từ trạm 1 để tách tiền chu kỳ và chu trình trong O(N)\n"
            "n = int(input())\n"
            "p = [0] + list(map(int, input().split()))\n"
            "buoc = [-1] * (n + 1)\n"
            "u = 1\n"
            "dem = 0\n"
            "while buoc[u] == -1:\n"
            "    buoc[u] = dem\n"
            "    u = p[u]\n"
            "    dem += 1\n"
            "tien_ck = buoc[u]\n"
            "chu_trinh = dem - tien_ck\n"
            "print(tien_ck, chu_trinh)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "p = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n2 3 4 2", 1),
            ("6\n2 3 4 5 6 3", 1),
            ("5\n2 3 4 5 1", 1),
            (_ck085_graph(80, 15, 42), 1),
            (_ck085_graph(300, 70, 120), 2),
            (_ck085_graph(600, 0, 450), 2),
            (_ck085_graph(900, 312, 415), 2),
            (_ck085_graph(1200, 500, 1), 2),
            (_ck085_graph(1600, 620, 810), 2),
            (_ck085_graph(2000, 750, 1100), 2),
        ],
    },
    # 13. CK086
    {
        "id": "CK086",
        "title": "Thời điểm đầu tiên hai đèn cùng bật sáng",
        "filename": "THOIDIEMCUNGSANG.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Buổi tối bên bờ biển thuộc phường Sơn Trà, hai ngọn đèn tín hiệu đặt trên mũi đá "
            "chớp sáng đều đặn theo hai nhịp khác nhau. "
            "Đèn thứ nhất chớp sáng lần đầu vào giây thứ R1 rồi cứ cách đều A giây lại chớp một lần. "
            "Đèn thứ hai chớp sáng lần đầu vào giây thứ R2 rồi cứ cách đều B giây lại chớp tiếp. "
            "Biết rằng hai ngọn đèn chắc chắn sẽ có lúc chớp sáng đồng thời cùng một giây. "
            "Bạn Nhật Minh đứng quan sát từ giây thứ 1 muốn biết giây đầu tiên cả hai ngọn đèn cùng sáng là giây nào."
        ),
        "requirement": (
            "Đèn 1 bật vào các giây R1, R1 + A, R1 + 2*A, ... và đèn 2 bật vào các giây R2, R2 + B, R2 + 2*B, ... "
            "Cho A, R1, B, R2 (đảm bảo (R1 - R2) chia hết cho ước chung lớn nhất của A và B). "
            "Tìm giây nguyên dương nhỏ nhất hai đèn cùng bật sáng."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương A, R1, B, R2 cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là giây đầu tiên hai đèn cùng bật sáng.",
        "constraints": "2 <= A, B <= 10^4; 1 <= R1 <= A; 1 <= R2 <= B; (R1 - R2) chia hết cho UCLN(A, B).",
        "subtests": [
            "Subtest 1 (40%): 2 <= A, B <= 100.",
            "Subtest 2 (60%): 2 <= A, B <= 10^4.",
        ],
        "examples": [
            {
                "input": "4 2 6 4",
                "explanation": (
                    "Đèn 1 chớp vào các giây 2, 6, 10, 14 và đèn 2 chớp vào các giây 4, 10, 16. "
                    "Giây đầu tiên xuất hiện ở cả hai dãy thời điểm là giây thứ 10."
                ),
            },
            {
                "input": "5 3 7 6",
                "explanation": (
                    "Các mốc chớp đầu tiên của đèn 1 là 3, 8, 13, 18 và của đèn 2 là 6, 13, 20, 27. "
                    "Do đó hai đèn cùng chớp sáng lần đầu tiên ở giây thứ 13."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên dương A, R1, B, R2.",
            "Nhận xét rằng thời điểm cần tìm luôn nằm trong khoảng từ 1 đến A * B nên chỉ cần thử k từ 0 đến B - 1.",
            "Với mỗi k, tính mốc sáng của đèn 1 là t = R1 + k * A và kiểm tra điều kiện t >= R2 cùng (t - R2) % B == 0.",
            "Ngay khi gặp giá trị t đầu tiên thỏa mãn thì in t và dừng vòng lặp.",
        ],
        "solution": (
            "# Duyệt các lần sáng t = R1 + k * A (k = 0..B-1) và kiểm tra t khớp lịch đèn 2\n"
            "a, r1, b, r2 = map(int, input().split())\n"
            "for k in range(b):\n"
            "    t = r1 + k * a\n"
            "    if t >= r2 and (t - r2) % b == 0:\n"
            "        print(t)\n"
            "        break"
        ),
        "starterCode": (
            "a, r1, b, r2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 2 6 4", 1),
            ("5 3 7 6", 1),
            ("12 5 18 11", 1),
            ("97 50 89 40", 1),
            ("200 15 300 115", 2),
            ("997 123 991 456", 2),
            ("2500 100 3500 600", 2),
            ("5003 2500 4999 1000", 2),
            ("9973 9973 9967 9967", 2),
            ("10000 3 9999 9998", 2),
        ],
    },
    # 14. CK087
    {
        "id": "CK087",
        "title": "Tổng phần tử ở vị trí lẻ trong dãy tuần hoàn",
        "filename": "TONGVITRILECHUKY.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại phòng STEM Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "máy đóng gói tự động thả lần lượt các hộp quà có khối lượng lặp theo chu kỳ P số nguyên dương "
            "c_1, c_2, ..., c_P trên băng chuyền dài. "
            "Cảm biến chỉ cân những hộp quà đứng ở vị trí lẻ như 1, 3, 5, 7 "
            "nhằm tính lượng hàng cho ca sản xuất gồm N hộp đầu tiên. "
            "Khi N rất lớn, bạn Phương Linh cần tính chính xác tổng khối lượng các hộp ở vị trí lẻ."
        ),
        "requirement": (
            "Cho dãy tuần hoàn vô hạn có chu kỳ P phần tử c_1, c_2, ..., c_P (đánh số vị trí từ 1). "
            "Tính tổng các phần tử đứng ở vị trí lẻ (1, 3, 5, ...) trong N phần tử đầu tiên của dãy."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên dương P và N cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa P số nguyên dương c_1, c_2, ..., c_P."
        ),
        "outputDesc": "In ra một số nguyên là tổng các phần tử đứng ở vị trí lẻ trong N phần tử đầu tiên.",
        "constraints": "1 <= P <= 10^5; 1 <= N <= 10^15; 1 <= c_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P <= 100; 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= P <= 10^5; 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "3 7\n10 20 30",
                "explanation": (
                    "Bảy phần tử đầu của dãy là 10, 20, 30, 10, 20, 30, 10 ứng với các vị trí từ 1 đến 7. "
                    "Các phần tử ở vị trí lẻ 1, 3, 5 và 7 lần lượt là 10, 30, 20 và 10 nên tổng bằng 70."
                ),
            },
            {
                "input": "4 9\n5 8 2 6",
                "explanation": (
                    "Chín phần tử đầu tiên là 5, 8, 2, 6, 5, 8, 2, 6, 5. "
                    "Chọn các vị trí lẻ 1, 3, 5, 7 và 9 ta thu được 5 + 2 + 5 + 2 + 5 = 19."
                ),
            },
        ],
        "steps": [
            "Đọc P, N và danh sách c gồm P phần tử.",
            "Nếu P là số lẻ, nhân đôi thành siêu chu kỳ chu_ky = c + c để độ dài L luôn là số chẵn; ngược lại giữ nguyên chu_ky = c.",
            "Tính tổng các vị trí chỉ số chẵn (0, 2, 4, ...) trong một chu kỳ L (tong_1ck) và trong phần dư du = N % L (tong_du).",
            "Tính kết quả cuối cùng bằng (N // L) * tong_1ck + tong_du rồi in ra màn hình.",
        ],
        "solution": (
            "# Nếu P lẻ thì ghép thành siêu chu kỳ dài 2*P (luôn chẵn) rồi tính tổng vị trí lẻ trong O(P)\n"
            "p, n = map(int, input().split())\n"
            "c = list(map(int, input().split()))\n"
            "if p % 2 == 1:\n"
            "    chu_ky = c + c\n"
            "else:\n"
            "    chu_ky = c\n"
            "do_dai = len(chu_ky)\n"
            "tong_1ck = 0\n"
            "for i in range(0, do_dai, 2):\n"
            "    tong_1ck += chu_ky[i]\n"
            "so_ck = n // do_dai\n"
            "du = n % do_dai\n"
            "tong_du = 0\n"
            "for i in range(0, du, 2):\n"
            "    tong_du += chu_ky[i]\n"
            "print(so_ck * tong_1ck + tong_du)"
        ),
        "starterCode": (
            "p, n = map(int, input().split())\n"
            "c = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 7\n10 20 30", 1),
            ("4 9\n5 8 2 6", 1),
            ("1 15\n7", 1),
            (_ck087_case(55, 9999, 17, 1000), 1),
            (_ck087_case(100, 1000000, 23, 50000), 2),
            (_ck087_case(333, 1000000000, 31, 100000), 2),
            (_ck087_case(600, 123456789012, 41, 500000), 2),
            (_ck087_case(999, 50000000000000, 53, 900000), 2),
            (_ck087_case(1499, 999999999999999, 67, 1000000), 2),
            (_ck087_case(2000, 1000000000000000, 79, 1000000), 2),
        ],
    },
    # 15. CK088
    {
        "id": "CK088",
        "title": "Vị trí dừng sau K bước nhảy lớn",
        "filename": "NHAYHOANVIK.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong ngày hội khoa học của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "câu lạc bộ Robot xây dựng một bản đồ gồm N ô số từ 1 đến N. "
            "Mỗi ô i được gắn một thẻ lệnh cố định buộc robot khi đứng ở ô i phải nhảy sang đúng ô p_i ở bước tiếp theo. "
            "Bắt đầu đặt robot tại ô S, các bạn cho máy tính mô phỏng tới K bước nhảy liên tiếp, "
            "trong đó K có thể lên đến một nghìn tỷ bước. "
            "Bạn Đức Mạnh cần tìm nhanh số hiệu ô mà robot dừng lại sau đúng K bước nhảy."
        ),
        "requirement": (
            "Cho mảng bước nhảy p_1, p_2, ..., p_N (1 <= p_i <= N), vị trí bắt đầu S và số bước nhảy K. "
            "Mỗi bước từ vị trí u robot chuyển sang vị trí p_u. Tìm vị trí của robot sau đúng K bước nhảy."
        ),
        "inputDesc": (
            "Dòng đầu chứa ba số nguyên dương N, S và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương p_1, p_2, ..., p_N."
        ),
        "outputDesc": "In ra một số nguyên là vị trí dừng của robot sau đúng K bước nhảy.",
        "constraints": "2 <= N <= 10^5; 1 <= S <= N; 1 <= K <= 10^12; 1 <= p_i <= N.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= K <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "4 1 5\n2 3 4 2",
                "explanation": (
                    "Xuất phát từ ô 1, hành trình qua từng bước lần lượt là 1 -> 2 -> 3 -> 4 -> 2 -> 3. "
                    "Sau đúng 5 bước nhảy robot dừng lại ở ô số 3."
                ),
            },
            {
                "input": "5 2 8\n3 4 5 1 3",
                "explanation": (
                    "Từ ô 2 robot đi theo dãy 2 -> 4 -> 1 -> 3 -> 5 -> 3 -> 5 -> 3 -> 5. "
                    "Kể từ bước thứ 3 trở đi robot lặp chu trình (3, 5) dài 2 nên sau 8 bước robot đứng tại ô 5."
                ),
            },
        ],
        "steps": [
            "Đọc N, S, K và mảng p đánh chỉ số từ 1 đến N.",
            "Đi từ S, lưu danh sách các ô đã đi qua hanh_trinh và đánh dấu chỉ số bước của mỗi ô trong mảng buoc cho tới khi gặp lại ô cũ u.",
            "Nếu K nhỏ hơn số ô trong hanh_trinh thì đáp án chính là hanh_trinh[K].",
            "Ngược lại đặt tien = buoc[u] và chu_trinh = len(hanh_trinh) - tien, rồi in hanh_trinh[tien + (K - tien) % chu_trinh].",
        ],
        "solution": (
            "# Tìm tiền chu kỳ và chu trình từ vị trí S trong O(N), rồi nhảy phần dư K trong O(1)\n"
            "n, s, k = map(int, input().split())\n"
            "p = [0] + list(map(int, input().split()))\n"
            "buoc = [-1] * (n + 1)\n"
            "hanh_trinh = []\n"
            "u = s\n"
            "while buoc[u] == -1:\n"
            "    buoc[u] = len(hanh_trinh)\n"
            "    hanh_trinh.append(u)\n"
            "    u = p[u]\n"
            "if k < len(hanh_trinh):\n"
            "    print(hanh_trinh[k])\n"
            "else:\n"
            "    tien = buoc[u]\n"
            "    chu_trinh = len(hanh_trinh) - tien\n"
            "    vi_tri = tien + (k - tien) % chu_trinh\n"
            "    print(hanh_trinh[vi_tri])"
        ),
        "starterCode": (
            "n, s, k = map(int, input().split())\n"
            "p = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 1 5\n2 3 4 2", 1),
            ("5 2 8\n3 4 5 1 3", 1),
            ("6 1 2\n2 3 4 5 6 4", 1),
            (_ck088_case(80, 17, 9999, 12, 35), 1),
            (_ck088_case(250, 60, 1000000, 40, 130), 2),
            (_ck088_case(500, 1, 987654321, 0, 337), 2),
            (_ck088_case(900, 412, 10000000000, 250, 456), 2),
            (_ck088_case(1200, 345, 500000000000, 400, 622), 2),
            (_ck088_case(1600, 777, 10000, 600, 500), 2),
            (_ck088_case(2000, 1999, 1000000000000, 666, 888), 2),
        ],
    },
    # =========================================================================
    # NHÓM 3: THỜI GIAN (TG081 .. TG087)
    # =========================================================================
    # 16. TG081
    {
        "id": "TG081",
        "title": "Khoảng nghỉ dài nhất giữa hai mốc thời gian",
        "filename": "KHOANGNGHIDAINHAT.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Thứ bảy tại nhà thi đấu Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "câu lạc bộ cờ vua tổ chức ngày thi đấu giao hữu với N mốc bấm giờ diễn ra trong cùng một ngày. "
            "Các mốc thời gian được ghi lại theo đúng thứ tự không giảm từ sáng sớm cho đến chiều tối. "
            "Khoảng thời gian trống giữa hai mốc liên tiếp là lúc trọng tài sắp xếp lại bàn cờ và cho thí sinh nghỉ ngơi. "
            "Bạn Hải Đăng muốn tìm khoảng nghỉ dài nhất tính bằng phút giữa hai mốc liên tiếp trong lịch thi đấu."
        ),
        "requirement": (
            "Cho N mốc thời gian H_i M_i trong cùng một ngày đã được sắp xếp theo thứ tự không giảm. "
            "Tìm khoảng thời gian lớn nhất (tính bằng phút) giữa hai mốc liên tiếp."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. "
            "N dòng tiếp theo, mỗi dòng chứa hai số nguyên H_i và M_i biểu thị giờ và phút của mốc thứ i."
        ),
        "outputDesc": "In ra một số nguyên là khoảng thời gian dài nhất tính bằng phút giữa hai mốc liên tiếp.",
        "constraints": "2 <= N <= 10^4; 0 <= H_i <= 23; 0 <= M_i <= 59; các mốc theo thứ tự không giảm.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50.",
            "Subtest 2 (60%): 2 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "4\n7 30\n8 15\n10 0\n10 40",
                "explanation": (
                    "Đổi các mốc sang phút từ đầu ngày ta được 450, 495, 600 và 640 phút. "
                    "Ba khoảng cách liên tiếp lần lượt là 45, 105 và 40 phút nên khoảng nghỉ dài nhất là 105 phút."
                ),
            },
            {
                "input": "3\n9 10\n9 55\n12 20",
                "explanation": (
                    "Từ 09:10 đến 09:55 cách nhau 45 phút, còn từ 09:55 đến 12:20 cách nhau 145 phút. "
                    "Khoảng thời gian lớn nhất giữa hai mốc kề nhau bằng 145 phút."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và đọc mốc đầu tiên, đổi sang phút truoc = H_1 * 60 + M_1.",
            "Khởi tạo biến lon_nhat = 0 để ghi nhận khoảng nghỉ lớn nhất.",
            "Lặp qua N - 1 mốc tiếp theo: đổi sang phút hien_tai = H_i * 60 + M_i, cập nhật lon_nhat = max(lon_nhat, hien_tai - truoc) và gán truoc = hien_tai.",
            "In ra giá trị lon_nhat.",
        ],
        "solution": (
            "# Đổi từng mốc giờ phút sang tổng số phút từ 00:00 và tìm hiệu liên tiếp lớn nhất\n"
            "n = int(input())\n"
            "h, m = map(int, input().split())\n"
            "truoc = h * 60 + m\n"
            "lon_nhat = 0\n"
            "for _ in range(n - 1):\n"
            "    h, m = map(int, input().split())\n"
            "    hien_tai = h * 60 + m\n"
            "    khoang = hien_tai - truoc\n"
            "    if khoang > lon_nhat:\n"
            "        lon_nhat = khoang\n"
            "    truoc = hien_tai\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n7 30\n8 15\n10 0\n10 40", 1),
            ("3\n9 10\n9 55\n12 20", 1),
            ("2\n0 0\n23 59", 1),
            (_tg081_case(45, 300, 180, 20), 1),
            (_tg081_case(200, 120, 240, 100), 2),
            (_tg081_case(1000, 60, 315, 500), 2),
            (_tg081_case(3000, 10, 420, 1500), 2),
            (_tg081_case(5000, 0, 500, 2500), 2),
            (_tg081_case(8000, 30, 600, 4000), 2),
            (_tg081_case(10000, 0, 725, 5000), 2),
        ],
    },
    # 17. TG082
    {
        "id": "TG082",
        "title": "Chia đoạn phim thành các clip đều nhau",
        "filename": "CHIADOANVIDEO.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sau buổi tham quan bảo tàng tại phường Liên Chiểu, nhóm truyền thông học đường quay được "
            "một đoạn phim tư liệu dài đúng S giây về các mô hình lịch sử. "
            "Để đăng lên bảng tin của trường cho dễ theo dõi, bạn Bảo Châu cắt đoạn phim thành nhiều clip ngắn "
            "nối tiếp nhau, mỗi clip dài đúng K giây. "
            "Nếu phần phim còn lại ở cuối không đủ K giây thì gộp hết phần dư ấy thành clip cuối cùng. "
            "Bảo Châu cần tính tổng số clip tạo ra cùng thời lượng tính bằng giây của clip cuối cùng đó."
        ),
        "requirement": (
            "Một đoạn phim dài S giây được cắt thành các clip liên tiếp dài K giây, clip cuối chứa phần còn lại. "
            "Tính tổng số clip tạo ra và độ dài (tính bằng giây) của clip cuối cùng."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương S và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng số clip và độ dài clip cuối cùng.",
        "constraints": "10 <= S <= 10^5; 1 <= K <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 10 <= S <= 1 000; 1 <= K <= 1 000.",
            "Subtest 2 (60%): 10 <= S <= 10^5; 1 <= K <= 1 000.",
        ],
        "examples": [
            {
                "input": "100 30",
                "explanation": (
                    "Đoạn phim 100 giây cắt thành 3 clip đầu dài 30 giây (tổng 90 giây) và còn thừa 10 giây làm clip thứ tư. "
                    "Như vậy có tất cả 4 clip và clip cuối cùng dài 10 giây."
                ),
            },
            {
                "input": "120 40",
                "explanation": (
                    "Vì 120 chia hết cho 40 nên đoạn phim được chia tròn thành đúng 3 clip có độ dài bằng nhau. "
                    "Khi đó tổng số clip là 3 và clip cuối cùng dài đủ 40 giây."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương S và K.",
            "Tính tổng số clip bằng công thức làm tròn lên so_clip = (S + K - 1) // K.",
            "Tính phần dư cuoi = S % K; nếu cuoi == 0 nghĩa là chia hết nên clip cuối dài đúng K giây.",
            "In ra so_clip và cuoi trên cùng một dòng.",
        ],
        "solution": (
            "# Tổng số clip là ceil(S / K); nếu S chia hết cho K thì clip cuối dài K giây\n"
            "s, k = map(int, input().split())\n"
            "so_clip = (s + k - 1) // k\n"
            "cuoi = s % k\n"
            "if cuoi == 0:\n"
            "    cuoi = k\n"
            "print(so_clip, cuoi)"
        ),
        "starterCode": (
            "s, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100 30", 1),
            ("120 40", 1),
            ("15 20", 1),
            ("1000 33", 1),
            ("2500 60", 2),
            ("10000 100", 2),
            ("34567 123", 2),
            ("60000 1000", 2),
            ("99999 777", 2),
            ("100000 999", 2),
        ],
    },
    # 18. TG083
    {
        "id": "TG083",
        "title": "Chuyển đổi đồng hồ 12 giờ sang 24 giờ",
        "filename": "DOI12SANG24GIO.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Sáng thứ hai tại thư viện ngoại ngữ thuộc phường Ngũ Hành Sơn, nhóm học sinh lớp 5 "
            "cùng xem lịch chiếu phim khoa học in theo đồng hồ 12 giờ có kèm ký hiệu AM hoặc PM. "
            "Để đồng bộ với bảng thời khóa biểu 24 giờ quen thuộc ở trường học Việt Nam, "
            "các bạn cần đổi từng mốc giờ sang dạng hai chữ số giờ và hai chữ số phút cách nhau bằng dấu hai chấm. "
            "Bạn Gia Hân cẩn thận ghi nhớ quy ước đặc biệt của mốc 12 giờ sáng và 12 giờ trưa "
            "để chuyển đổi thật chính xác mọi lịch chiếu."
        ),
        "requirement": (
            "Cho thời điểm ở định dạng 12 giờ gồm giờ H (1..12), phút M (0..59) và buổi AP (AM hoặc PM). "
            "Đổi thời điểm đó sang định dạng 24 giờ dạng HH:MM (lưu ý 12:xx AM thành 00:xx và 12:xx PM thành 12:xx)."
        ),
        "inputDesc": "Gồm một dòng chứa H, M và chuỗi AP (AM hoặc PM) cách nhau bởi dấu cách.",
        "outputDesc": "In ra chuỗi định dạng 24 giờ HH:MM gồm đúng 5 ký tự.",
        "constraints": "1 <= H <= 12; 0 <= M <= 59; AP thuộc {AM, PM}.",
        "subtests": [
            "Subtest 1 (40%): AP là PM.",
            "Subtest 2 (60%): AP là AM hoặc PM.",
        ],
        "examples": [
            {
                "input": "7 5 PM",
                "explanation": (
                    "Mốc 7 giờ 5 phút buổi chiều (PM) được cộng thêm 12 giờ thành 19 giờ 5 phút. "
                    "Định dạng đủ hai chữ số cho cả giờ và phút ta thu được chuỗi 19:05."
                ),
            },
            {
                "input": "12 15 AM",
                "explanation": (
                    "Theo quy ước đồng hồ 12 giờ, 12:15 AM là 15 phút sau nửa đêm nên giờ đổi thành 00. "
                    "Ghép với 15 phút ta được kết quả 00:15."
                ),
            },
        ],
        "steps": [
            "Đọc một dòng dữ liệu và tách thành ba phần: giờ H, phút M và chuỗi buổi AP.",
            "Nếu AP là AM và H == 12 thì đổi H = 0; nếu AP là PM và H != 12 thì cộng H thêm 12.",
            "Định dạng giờ và phút thành đúng hai chữ số (thêm số 0 phía trước nếu nhỏ hơn 10) rồi in HH:MM.",
        ],
        "solution": (
            "# Đổi mốc 12 giờ (H M AM/PM) sang 24 giờ dạng HH:MM\n"
            "ds = input().split()\n"
            "h = int(ds[0])\n"
            "m = int(ds[1])\n"
            "buoi = ds[2]\n"
            "if buoi == \"AM\":\n"
            "    if h == 12:\n"
            "        h = 0\n"
            "else:\n"
            "    if h != 12:\n"
            "        h += 12\n"
            "print(f\"{h:02d}:{m:02d}\")"
        ),
        "starterCode": (
            "ds = input().split()\n"
            "h = int(ds[0])\n"
            "m = int(ds[1])\n"
            "buoi = ds[2]\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7 5 PM", 1),
            ("12 30 PM", 1),
            ("1 0 PM", 1),
            ("11 59 PM", 1),
            ("12 15 AM", 2),
            ("12 0 AM", 2),
            ("1 5 AM", 2),
            ("9 45 AM", 2),
            ("11 59 AM", 2),
            ("6 40 PM", 2),
        ],
    },
    # 19. TG084
    {
        "id": "TG084",
        "title": "Đếm ngày chẵn trong đoạn thời gian cùng năm",
        "filename": "NGAYCHANTRONGDOAN.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong vườn rau học sinh của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "nhóm chăm sóc cây xanh tưới phân hữu cơ vào tất cả những ngày có số ngày trong tháng là số chẵn "
            "như ngày 2, ngày 4, ngày 6 cho đến cuối tháng. "
            "Cô phụ trách lập kế hoạch theo dõi mùa vụ kéo dài từ ngày D1 tháng M1 đến hết ngày D2 tháng M2 "
            "trong cùng một năm Y. "
            "Bạn Tường Vy muốn đếm trước có bao nhiêu ngày tưới phân trong khoảng thời gian đó, "
            "kể cả khi năm Y là năm nhuận có tháng Hai dài 29 ngày."
        ),
        "requirement": (
            "Cho hai ngày hợp lệ D1/M1/Y và D2/M2/Y trong cùng năm Y (mốc đầu không sau mốc cuối). "
            "Đếm số ngày trong đoạn từ D1/M1/Y đến D2/M2/Y (tính cả hai đầu mút) có số thứ tự ngày trong tháng là số chẵn."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên D1, M1. Dòng 2 chứa hai số nguyên D2, M2. "
            "Dòng 3 chứa số nguyên dương Y."
        ),
        "outputDesc": "In ra một số nguyên là số lượng ngày chẵn nằm trong đoạn thời gian đã cho.",
        "constraints": "1900 <= Y <= 2500; hai ngày hợp lệ trong năm Y và mốc 1 không sau mốc 2.",
        "subtests": [
            "Subtest 1 (40%): M1 = M2 (hai mốc nằm trong cùng một tháng).",
            "Subtest 2 (60%): M1 <= M2 (có thể khác tháng và thuộc năm nhuận).",
        ],
        "examples": [
            {
                "input": "1 3\n10 3\n2025",
                "explanation": (
                    "Trong đoạn từ ngày 1 đến ngày 10 tháng 3 năm 2025, các ngày mang số chẵn gồm 2, 4, 6, 8 và 10. "
                    "Đếm tất cả có đúng 5 ngày chẵn."
                ),
            },
            {
                "input": "26 2\n5 3\n2024",
                "explanation": (
                    "Năm 2024 là năm nhuận nên tháng 2 có 29 ngày, từ 26 đến 29 có hai ngày chẵn là 26 và 28. "
                    "Sang tháng 3 từ ngày 1 đến ngày 5 có thêm hai ngày chẵn là 2 và 4, tổng cộng được 4 ngày."
                ),
            },
        ],
        "steps": [
            "Đọc D1, M1 ở dòng 1, D2, M2 ở dòng 2 và năm Y ở dòng 3.",
            "Kiểm tra năm Y có nhuận không (chia hết cho 400, hoặc chia hết cho 4 và không chia hết cho 100) để xác định bảng số ngày 12 tháng.",
            "Duyệt từng tháng m từ M1 đến M2, xác định ngày đầu dau và ngày cuối cuoi trong tháng đó.",
            "Cộng thêm số lượng số chẵn trong đoạn [dau, cuoi] bằng công thức cuoi // 2 - (dau - 1) // 2 rồi in tổng.",
        ],
        "solution": (
            "# Xác định số ngày từng tháng (có xét năm nhuận) và đếm số chẵn trên từng tháng từ M1 đến M2\n"
            "d1, m1 = map(int, input().split())\n"
            "d2, m2 = map(int, input().split())\n"
            "y = int(input())\n"
            "nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "ngay_thang = [0, 31, 29 if nhuan else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "tong = 0\n"
            "for m in range(m1, m2 + 1):\n"
            "    dau = d1 if m == m1 else 1\n"
            "    cuoi = d2 if m == m2 else ngay_thang[m]\n"
            "    tong += cuoi // 2 - (dau - 1) // 2\n"
            "print(tong)"
        ),
        "starterCode": (
            "d1, m1 = map(int, input().split())\n"
            "d2, m2 = map(int, input().split())\n"
            "y = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 3\n10 3\n2025", 1),
            ("2 5\n2 5\n2025", 1),
            ("3 8\n29 8\n2023", 1),
            ("1 2\n29 2\n2024", 1),
            ("26 2\n5 3\n2024", 2),
            ("26 2\n5 3\n2025", 2),
            ("15 1\n15 4\n1900", 2),
            ("1 1\n31 12\n2000", 2),
            ("10 6\n25 11\n2026", 2),
            ("1 1\n31 12\n2500", 2),
        ],
    },
    # 20. TG085
    {
        "id": "TG085",
        "title": "Thời gian chờ và giờ tàu điện kế tiếp",
        "filename": "CHOTAUKEPTIEP.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Cuối tuần ở khu đô thị mới tại xã Hòa Vang, gia đình bạn Phúc An trải nghiệm tuyến tàu điện "
            "phục vụ khách tham quan từ 06:00 sáng cho tới 22:00 tối. "
            "Chuyến đầu tiên rời bến đúng 06:00 và cứ đều đặn mỗi P phút lại có một chuyến tiếp theo khởi hành. "
            "Khi đến sân ga vào đúng thời điểm H giờ M phút, nếu vừa trùng giờ tàu chạy thì hành khách lên tàu ngay "
            "không cần đợi phút nào. "
            "Phúc An muốn tính nhanh số phút phải chờ chuyến kế tiếp cùng giờ và phút chuyến tàu đó lăn bánh."
        ),
        "requirement": (
            "Tàu điện chạy từ 06:00 đến 22:00, cứ P phút có một chuyến. Hành khách đến ga lúc H:M "
            "(đảm bảo vẫn còn chuyến không muộn hơn 22:00). Tính số phút phải chờ (bằng 0 nếu vừa kịp giờ tàu chạy), "
            "cùng giờ và phút chuyến tàu kế tiếp rời bến."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên P, H và M cách nhau bởi dấu cách.",
        "outputDesc": "In ra ba số nguyên cách nhau bởi dấu cách là số phút chờ, giờ khởi hành và phút khởi hành.",
        "constraints": "5 <= P <= 60; 6 <= H <= 21; 0 <= M <= 59; đảm bảo vẫn còn chuyến <= 22:00.",
        "subtests": [
            "Subtest 1 (40%): P = 15.",
            "Subtest 2 (60%): 5 <= P <= 60.",
        ],
        "examples": [
            {
                "input": "15 7 20",
                "explanation": (
                    "Cứ 15 phút từ 06:00 có một chuyến nên trong khung 7 giờ tàu chạy lúc 07:00, 07:15, 07:30 và 07:45. "
                    "Đến ga lúc 07:20 phải chờ 10 phút để lên chuyến 07:30, do đó in 10 7 30."
                ),
            },
            {
                "input": "20 8 45",
                "explanation": (
                    "Với chu kỳ 20 phút kể từ 06:00, chuyến gần nhất trước 08:45 là 08:40 và chuyến tiếp theo là 09:00. "
                    "Hành khách phải đợi đúng 15 phút để bắt chuyến 09:00 nên kết quả là 15 9 0."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên P, H, M và đổi giờ mở tuyến cùng giờ đến ga sang tổng số phút từ 00:00.",
            "Tính khoảng thời gian từ 06:00 đến lúc đến ga: le = (den - 360) % P.",
            "Nếu le == 0 thì số phút chờ bằng 0, ngược lại số phút chờ là P - le.",
            "Cộng số phút chờ vào thời điểm đến ga để lấy thời điểm tàu chạy rồi đổi ngược ra giờ và phút.",
        ],
        "solution": (
            "# Đổi sang phút kể từ 06:00 (360 phút) để tính số phút chờ và mốc tàu rời bến\n"
            "p, h, m = map(int, input().split())\n"
            "den = h * 60 + m\n"
            "le = (den - 360) % p\n"
            "if le == 0:\n"
            "    cho = 0\n"
            "else:\n"
            "    cho = p - le\n"
            "di = den + cho\n"
            "print(cho, di // 60, di % 60)"
        ),
        "starterCode": (
            "p, h, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("15 7 20", 1),
            ("15 6 0", 1),
            ("15 12 45", 1),
            ("15 21 50", 1),
            ("20 8 45", 2),
            ("7 6 10", 2),
            ("35 14 20", 2),
            ("45 21 30", 2),
            ("60 19 1", 2),
            ("5 21 59", 2),
        ],
    },
    # 21. TG086
    {
        "id": "TG086",
        "title": "Đếm số lần qua mốc giờ tròn trong K giây",
        "filename": "DEMGIOTRONLON.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại tháp đồng hồ mới dựng gần quảng trường xã Hòa Tiến, chiếc chuông tự động ngân lên đúng một hồi "
            "mỗi khi đồng hồ điểm sang mốc giờ tròn có phút và giây đều bằng 00. "
            "Kỹ sư bắt đầu theo dõi chiếc đồng hồ điện tử từ đúng thời điểm H giờ M phút S giây "
            "và để hệ thống chạy thử liên tục trong K giây tiếp theo, có thể kéo dài nhiều năm liền. "
            "Không tính tiếng chuông nếu có ngay tại giây xuất phát, nhưng có tính mốc kết thúc sau đúng K giây, "
            "bạn Quang Huy muốn biết chuông sẽ ngân tổng cộng bao nhiêu lần."
        ),
        "requirement": (
            "Từ thời điểm ban đầu H:M:S, xét khoảng thời gian K giây tiếp theo (không tính mốc xuất phát t = 0, "
            "có tính mốc kết thúc t = K). Đếm số lần đồng hồ đi qua mốc giờ tròn dạng xx:00:00."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên H, M, S và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số lần đồng hồ đi qua mốc giờ tròn.",
        "constraints": "0 <= H <= 23; 0 <= M, S <= 59; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 10^5.",
            "Subtest 2 (60%): 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "7 50 0 1200",
                "explanation": (
                    "Bắt đầu từ 07:50:00 và cộng thêm 1200 giây (20 phút) sẽ dừng ở 08:10:00. "
                    "Trong khoảng đó đồng hồ đi qua đúng 1 mốc giờ tròn là 08:00:00."
                ),
            },
            {
                "input": "23 30 0 9000",
                "explanation": (
                    "Từ 23:30:00 cộng thêm 9000 giây (2 giờ 30 phút) sẽ kết thúc đúng tại 02:00:00 hôm sau. "
                    "Đồng hồ đi qua 3 mốc giờ tròn gồm 00:00:00, 01:00:00 và 02:00:00 nên đáp án là 3."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên H, M, S và K.",
            "Quy đổi thời điểm ban đầu sang tổng số giây từ 00:00:00 bằng t0 = H * 3600 + M * 60 + S.",
            "Số mốc giờ tròn trong nửa khoảng (t0, t0 + K] đúng bằng số bội của 3600 trong đoạn đó: (t0 + K) // 3600 - t0 // 3600.",
            "In trực tiếp kết quả phép trừ ra màn hình.",
        ],
        "solution": (
            "# Số bội của 3600 trong nửa khoảng (t0, t0 + K] bằng (t0 + K) // 3600 - t0 // 3600\n"
            "h, m, s, k = map(int, input().split())\n"
            "t0 = h * 3600 + m * 60 + s\n"
            "so_lan = (t0 + k) // 3600 - t0 // 3600\n"
            "print(so_lan)"
        ),
        "starterCode": (
            "h, m, s, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7 50 0 1200", 1),
            ("23 30 0 9000", 1),
            ("8 0 0 3599", 1),
            ("12 0 0 100000", 1),
            ("0 0 1 360000", 2),
            ("15 45 30 10000000", 2),
            ("23 59 59 1000000000", 2),
            ("6 15 0 86400000000", 2),
            ("18 0 0 999999999999", 2),
            ("0 0 0 1000000000000", 2),
        ],
    },
    # 22. TG087
    {
        "id": "TG087",
        "title": "Đếm ngày Thứ Bảy và Chủ Nhật trong N ngày",
        "filename": "DEMT7CNLON.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Ở thư viện cộng đồng xã Bà Nà, câu lạc bộ đọc sách mở cửa đặc biệt vào mọi ngày Thứ Bảy "
            "và tổ chức vẽ tranh ngoài trời vào mọi ngày Chủ Nhật. "
            "Khi lập thống kê cho kế hoạch kéo dài suốt N ngày liên tiếp, "
            "bạn Kim Ngân biết ngày đầu tiên rơi vào thứ W trong tuần "
            "(2 đến 6 là Thứ Hai đến Thứ Sáu, 7 là Thứ Bảy và 8 là Chủ Nhật). "
            "Kim Ngân muốn tính nhanh số ngày Thứ Bảy và số ngày Chủ Nhật trong chuỗi N ngày đó."
        ),
        "requirement": (
            "Cho số ngày liên tiếp N và thứ W của ngày đầu tiên (2..6 ứng với Thứ Hai..Thứ Sáu, 7 là Thứ Bảy, 8 là Chủ Nhật). "
            "Tính tổng số ngày Thứ Bảy và tổng số ngày Chủ Nhật trong N ngày liên tiếp đó."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và W cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số ngày Thứ Bảy và số ngày Chủ Nhật.",
        "constraints": "1 <= N <= 10^12; 2 <= W <= 8.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4; 2 <= W <= 8.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 2 <= W <= 8.",
        ],
        "examples": [
            {
                "input": "10 6",
                "explanation": (
                    "Bắt đầu từ Thứ Sáu (6), 10 ngày gồm 1 tuần trọn vẹn (có 1 Thứ Bảy, 1 Chủ Nhật) và 3 ngày dư là Thứ Sáu, Thứ Bảy, Chủ Nhật. "
                    "Cộng cả hai phần ta có 2 ngày Thứ Bảy và 2 ngày Chủ Nhật."
                ),
            },
            {
                "input": "8 7",
                "explanation": (
                    "Xuất phát từ Thứ Bảy (7), 7 ngày đầu có 1 Thứ Bảy và 1 Chủ Nhật, còn ngày thứ 8 quay lại đúng Thứ Bảy. "
                    "Do đó tổng cộng có 2 ngày Thứ Bảy và 1 ngày Chủ Nhật."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương N và W.",
            "Tách N thành số tuần trọn vẹn tuan = N // 7 và số ngày dư du = N % 7; mỗi tuần tròn luôn có 1 Thứ Bảy và 1 Chủ Nhật.",
            "Duyệt qua tối đa 6 ngày dư với thứ được tính là (W - 2 + i) % 7 + 2, cộng thêm 1 nếu rơi vào 7 hoặc 8.",
            "In ra tổng số ngày Thứ Bảy và tổng số ngày Chủ Nhật.",
        ],
        "solution": (
            "# Mỗi tuần tròn có 1 Thứ Bảy và 1 Chủ Nhật; chỉ cần kiểm tra thêm tối đa 6 ngày dư\n"
            "n, w = map(int, input().split())\n"
            "tuan = n // 7\n"
            "du = n % 7\n"
            "t7 = tuan\n"
            "cn = tuan\n"
            "for i in range(du):\n"
            "    thu = (w - 2 + i) % 7 + 2\n"
            "    if thu == 7:\n"
            "        t7 += 1\n"
            "    elif thu == 8:\n"
            "        cn += 1\n"
            "print(t7, cn)"
        ),
        "starterCode": (
            "n, w = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 6", 1),
            ("8 7", 1),
            ("1 8", 1),
            ("10000 2", 1),
            ("100000 5", 2),
            ("1000000 8", 2),
            ("123456789 4", 2),
            ("70000000000 3", 2),
            ("987654321011 7", 2),
            ("1000000000000 6", 2),
        ],
    },
    # =========================================================================
    # NHÓM 4: ĐẾM TỔ HỢP (DT081 .. DT087)
    # =========================================================================
    # 23. DT081
    {
        "id": "DT081",
        "title": "Đếm số 4 chữ số cân bằng không vượt quá N",
        "filename": "SO4CSCANBANG.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng thứ năm tại hội chợ sách thiếu nhi ở phường Hải Châu, ban tổ chức phát vé bốc thăm may mắn "
            "được đánh số liên tiếp từ 1000 cho đến N. "
            "Một tấm vé có bốn chữ số được gọi là vé cân bằng nếu tổng hai chữ số đầu tiên (hàng nghìn và hàng trăm) "
            "bằng đúng tổng hai chữ số cuối cùng (hàng chục và hàng đơn vị). "
            "Bạn Bảo Hân phụ trách chuẩn bị quà cho các tấm vé đặc biệt này nên muốn đếm trước "
            "xem trong toàn bộ xấp vé từ 1000 đến N có bao nhiêu vé cân bằng."
        ),
        "requirement": (
            "Cho số nguyên dương N có 4 chữ số. Đếm xem trong đoạn từ 1000 đến N có bao nhiêu số tự nhiên "
            "có tổng hai chữ số đầu bằng tổng hai chữ số cuối."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng số 4 chữ số cân bằng trong đoạn [1000, N].",
        "constraints": "1000 <= N <= 9999.",
        "subtests": [
            "Subtest 1 (40%): 1000 <= N <= 2000.",
            "Subtest 2 (60%): 1000 <= N <= 9999.",
        ],
        "examples": [
            {
                "input": "1010",
                "explanation": (
                    "Trong đoạn từ 1000 đến 1010 chỉ có hai số thỏa mãn là 1001 (1 + 0 = 0 + 1) và 1010 (1 + 0 = 1 + 0). "
                    "Vậy tổng cộng có 2 số cân bằng."
                ),
            },
            {
                "input": "1120",
                "explanation": (
                    "Ngoài 1001 và 1010, các số cân bằng tiếp theo không vượt quá 1120 gồm 1102, 1111 và 1120 đều có tổng mỗi nửa bằng 2. "
                    "Đếm đủ cả đoạn [1000, 1120] ta được 5 số."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo biến đếm dem = 0.",
            "Duyệt từng số nguyên x từ 1000 đến N.",
            "Tách bốn chữ số của x thành nghìn, trăm, chục, đơn vị bằng phép chia nguyên và chia dư.",
            "Nếu nghìn + trăm == chục + đơn vị thì tăng dem thêm 1; cuối cùng in ra dem.",
        ],
        "solution": (
            "# Duyệt x từ 1000 đến N và kiểm tra tổng hai chữ số đầu bằng tổng hai chữ số cuối\n"
            "n = int(input())\n"
            "dem = 0\n"
            "for x in range(1000, n + 1):\n"
            "    nghin = x // 1000\n"
            "    tram = (x // 100) % 10\n"
            "    chuc = (x // 10) % 10\n"
            "    don_vi = x % 10\n"
            "    if nghin + tram == chuc + don_vi:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1000", 1),
            ("1010", 1),
            ("1120", 1),
            ("2000", 1),
            ("3500", 2),
            ("5000", 2),
            ("6789", 2),
            ("8000", 2),
            ("9500", 2),
            ("9999", 2),
        ],
    },
    # 24. DT082
    {
        "id": "DT082",
        "title": "Thống kê học sinh thích hai môn thể thao",
        "filename": "HAIMONTHETHAO.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Đầu học kỳ mới tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô giáo chủ nhiệm khảo sát sở thích thể thao của học sinh để phân chia câu lạc bộ ngoại khóa. "
            "Kết quả thu được cho biết có A bạn thích môn bóng đá, B bạn thích môn cầu lông, "
            "trong đó có C bạn thích cả hai môn cùng lúc và D bạn không thích môn nào trong hai môn ấy. "
            "Bạn lớp trưởng Gia Minh cần tổng hợp nhanh tổng sĩ số cả lớp "
            "và số lượng bạn chỉ thích đúng một trong hai môn thể thao này."
        ),
        "requirement": (
            "Cho bốn số nguyên A, B, C, D lần lượt là số học sinh thích bóng đá, thích cầu lông, "
            "thích cả hai môn và không thích môn nào. Tính tổng sĩ số lớp và số học sinh chỉ thích đúng một môn."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên A, B, C, D cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng sĩ số lớp và số bạn chỉ thích đúng một môn.",
        "constraints": "0 <= C <= min(A, B); 1 <= A, B <= 10^4; 0 <= D <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 100; 0 <= C <= min(A, B); 0 <= D <= 100.",
            "Subtest 2 (60%): 1 <= A, B <= 10^4; 0 <= C <= min(A, B); 0 <= D <= 10^4.",
        ],
        "examples": [
            {
                "input": "18 15 6 4",
                "explanation": (
                    "Số bạn thích ít nhất một môn là 18 + 15 - 6 = 27 nên tổng sĩ số cả lớp là 27 + 4 = 31 bạn. "
                    "Có 12 bạn chỉ thích bóng đá và 9 bạn chỉ thích cầu lông nên số bạn chỉ thích đúng một môn bằng 21."
                ),
            },
            {
                "input": "20 14 5 3",
                "explanation": (
                    "Áp dụng quy tắc bù trừ, sĩ số lớp bằng 20 + 14 - 5 + 3 = 32 học sinh. "
                    "Loại bỏ hai lần phần giao của hai tập hợp ta được số bạn thích đúng một môn là 20 + 14 - 2*5 = 24."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên A, B, C, D.",
            "Áp dụng nguyên lý bù trừ: số bạn thích ít nhất một môn là A + B - C, cộng thêm D sẽ ra tổng sĩ số lớp.",
            "Số bạn chỉ thích đúng một môn bằng (A - C) + (B - C) = A + B - 2*C.",
            "In ra tổng sĩ số và số bạn chỉ thích đúng một môn trên cùng một dòng.",
        ],
        "solution": (
            "# Áp dụng nguyên lý bù trừ cho hai tập hợp để tính sĩ số và số bạn thích đúng một môn\n"
            "a, b, c, d = map(int, input().split())\n"
            "si_so = a + b - c + d\n"
            "mot_mon = a + b - 2 * c\n"
            "print(si_so, mot_mon)"
        ),
        "starterCode": (
            "a, b, c, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("18 15 6 4", 1),
            ("20 14 5 3", 1),
            ("10 10 10 0", 1),
            ("80 90 25 15", 1),
            ("200 150 0 50", 2),
            ("500 600 120 80", 2),
            ("1234 2345 678 90", 2),
            ("5000 4000 3000 1000", 2),
            ("9000 8500 4200 750", 2),
            ("10000 10000 2500 10000", 2),
        ],
    },
    # 25. DT083
    {
        "id": "DT083",
        "title": "Đếm cặp phần tử có cùng tổng chữ số",
        "filename": "CAPCUNGTONGCS.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "các bạn nhỏ chơi trò ghép đôi thẻ số để nhận huy hiệu câu lạc bộ Toán học. "
            "Trên bàn có N tấm thẻ xếp thành hàng ngang, mỗi tấm thẻ ghi một số nguyên dương a_i. "
            "Hai tấm thẻ ở vị trí khác nhau được xem là một cặp ăn ý nếu tổng các chữ số của chúng bằng nhau. "
            "Để biết trước trò chơi có phong phú không, bạn Thảo Nhi muốn đếm nhanh "
            "tổng số cặp chỉ số khác nhau tạo thành cặp thẻ ăn ý."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. "
            "Đếm số cặp chỉ số (i, j) với 1 <= i < j <= N sao cho a_i và a_j có cùng tổng các chữ số."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số cặp chỉ số có cùng tổng các chữ số.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n12 21 30 14 23",
                "explanation": (
                    "Ba số 12, 21 và 30 đều có tổng chữ số bằng 3 nên ghép được 3*2/2 = 3 cặp. "
                    "Hai số 14 và 23 cùng có tổng chữ số bằng 5 tạo thêm 1 cặp nữa, tổng cộng có 4 cặp."
                ),
            },
            {
                "input": "4\n18 27 36 45",
                "explanation": (
                    "Cả bốn số trong dãy đều có tổng các chữ số bằng 9 nên bất kỳ hai vị trí nào cũng ghép thành một cặp hợp lệ. "
                    "Số cặp tạo được là 4*3/2 = 6 cặp."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và danh sách N số nguyên dương.",
            "Tạo mảng tần suất dem dài 60 (vì số tối đa 10^6 có tổng chữ số không quá 54).",
            "Với mỗi số x trong dãy, tính tổng các chữ số s bằng cách tách từng chữ số hàng đơn vị đến hàng triệu rồi tăng dem[s] thêm 1.",
            "Duyệt qua từng giá trị c trong mảng dem, cộng c * (c - 1) // 2 vào kết quả và in ra.",
        ],
        "solution": (
            "# Đếm tần suất xuất hiện của từng tổng chữ số (tối đa 54) rồi cộng C(c, 2)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = [0] * 60\n"
            "for x in a:\n"
            "    s = (x % 10 + (x // 10) % 10 + (x // 100) % 10 + (x // 1000) % 10\n"
            "         + (x // 10000) % 10 + (x // 100000) % 10 + x // 1000000)\n"
            "    dem[s] += 1\n"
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
            ("5\n12 21 30 14 23", 1),
            ("4\n18 27 36 45", 1),
            ("5\n1 2 3 4 5", 1),
            (_dt083_case(200, 17, 10000), 1),
            (_dt083_case(400, 29, 50000), 2),
            (_dt083_case(800, 43, 100000), 2),
            (_dt083_case(1200, 59, 500000), 2),
            (_dt083_case(1500, 71, 999999), 2),
            (_dt083_case(1800, 83, 1000000), 2),
            (_dt083_case(2000, 97, 1000000), 2),
        ],
    },
    # 26. DT084
    {
        "id": "DT084",
        "title": "Đếm cách robot nhảy lên bậc N theo tập bước",
        "filename": "NHAYTAPBUOC.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại phòng câu lạc bộ sáng tạo Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "nhóm học sinh lập trình một chú robot nhí nhảy từ bậc thang số 0 lên đúng bậc thang số N. "
            "Chú robot chỉ được cài sẵn M kiểu bước nhảy có độ dài khác nhau d_1, d_2, ..., d_M bậc. "
            "Hai hành trình được coi là khác nhau nếu trình tự chọn các bước nhảy khác nhau. "
            "Vì số phương án có thể rất lớn, bạn Minh Quân muốn đếm số cách đưa robot lên đúng bậc N "
            "rồi lấy phần dư khi chia cho 10^9 + 7."
        ),
        "requirement": (
            "Robot đứng ở bậc 0 cần nhảy lên đúng bậc N, mỗi bước chọn một độ dài thuộc tập M số nguyên dương "
            "đôi một phân biệt d_1, d_2, ..., d_M. Đếm số cách đi (có phân biệt thứ tự bước) chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên dương N và M cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa M số nguyên dương đôi một phân biệt d_1, d_2, ..., d_M."
        ),
        "outputDesc": "In ra số cách nhảy lên đúng bậc N chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^4; 1 <= M <= 10; mỗi phần tử d_i thỏa 1 <= d_i <= 20.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "4 2\n1 2",
                "explanation": (
                    "Với hai độ dài bước 1 và 2, các chuỗi bước có tổng bằng 4 là 1+1+1+1, 1+1+2, 1+2+1, 2+1+1 và 2+2. "
                    "Tất cả có 5 cách đi lên đúng bậc 4."
                ),
            },
            {
                "input": "5 3\n1 3 4",
                "explanation": (
                    "Các cách nhảy lên bậc 5 gồm 1+1+1+1+1, 1+1+3, 1+3+1, 3+1+1, 1+4 và 4+1. "
                    "Đếm đầy đủ ta thu được 6 cách khác nhau."
                ),
            },
        ],
        "steps": [
            "Đọc N, M và danh sách M độ dài bước nhảy buoc, đặt MOD = 1000000007.",
            "Tạo mảng quy hoạch động dp gồm N + 1 phần tử khởi tạo bằng 0, riêng dp[0] = 1 (có 1 cách đứng yên tại bậc 0).",
            "Duyệt từng bậc i từ 1 đến N: với mỗi độ dài d trong buoc, nếu i >= d thì cộng dp[i - d] vào tổng, rồi gán dp[i] = tong % MOD.",
            "In giá trị dp[N] ra màn hình.",
        ],
        "solution": (
            "# Quy hoạch động 1 chiều O(N * M): dp[i] = tổng dp[i - d] với mọi bước d <= i\n"
            "MOD = 1000000007\n"
            "n, m = map(int, input().split())\n"
            "buoc = list(map(int, input().split()))\n"
            "dp = [0] * (n + 1)\n"
            "dp[0] = 1\n"
            "for i in range(1, n + 1):\n"
            "    tong = 0\n"
            "    for d in buoc:\n"
            "        if i >= d:\n"
            "            tong += dp[i - d]\n"
            "    dp[i] = tong % MOD\n"
            "print(dp[n])"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "buoc = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 2\n1 2", 1),
            ("5 3\n1 3 4", 1),
            ("7 2\n2 4", 1),
            ("20 4\n1 2 3 5", 1),
            ("100 3\n2 3 5", 2),
            ("500 5\n1 2 4 6 8", 2),
            ("2000 6\n1 3 5 7 9 11", 2),
            ("5000 8\n2 3 5 7 11 13 17 19", 2),
            ("8000 10\n1 2 3 4 5 6 7 8 9 10", 2),
            ("10000 10\n1 2 4 6 8 10 12 15 18 20", 2),
        ],
    },
    # 27. DT085
    {
        "id": "DT085",
        "title": "Đếm tam giác không cân có chu vi bằng N",
        "filename": "TAMGIACKHONGCAN.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong tiết thủ công ở Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, "
            "cô giáo phát mỗi tổ một sợi dây kẽm dài đúng N xăng-ti-mét để uốn thành khung tam giác. "
            "Nhóm bạn Bảo An chỉ chọn uốn những tam giác không cân có ba cạnh nguyên dương khác nhau đôi một. "
            "Hai tam giác cùng bộ ba độ dài cạnh chỉ được tính là một kiểu duy nhất. "
            "Bảo An muốn đếm xem từ sợi dây dài N xăng-ti-mét có thể tạo ra bao nhiêu kiểu tam giác không cân."
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số bộ ba số nguyên dương (a, b, c) thỏa mãn a < b < c, "
            "a + b > c và a + b + c = N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng tam giác không cân có chu vi bằng N.",
        "constraints": "9 <= N <= 2 000.",
        "subtests": [
            "Subtest 1 (40%): 9 <= N <= 50.",
            "Subtest 2 (60%): 9 <= N <= 2 000.",
        ],
        "examples": [
            {
                "input": "9",
                "explanation": (
                    "Với chu vi bằng 9 và ba cạnh nguyên dương tăng dần a < b < c, chỉ có duy nhất bộ (2, 3, 4) thỏa mãn 2 + 3 > 4. "
                    "Do đó chỉ tạo được 1 tam giác không cân."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Liệt kê các bộ ba cạnh phân biệt có tổng 15 và thỏa bất đẳng thức tam giác ta có (2, 6, 7), (3, 5, 7) và (4, 5, 6). "
                    "Như vậy có tất cả 3 tam giác không cân có chu vi 15."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo biến đếm kq = 0.",
            "Duyệt cạnh nhỏ nhất a từ 1 đến (N - 3) // 3.",
            "Từ hai điều kiện a + b > N - a - b và b < N - a - b, suy ra cận dưới b_min = max(a + 1, (N - 2*a) // 2 + 1) và cận trên b_max = (N - a - 1) // 2.",
            "Nếu b_max >= b_min thì cộng b_max - b_min + 1 vào kq, cuối cùng in ra kq.",
        ],
        "solution": (
            "# Duyệt cạnh nhỏ nhất a và tính trực tiếp số giá trị b hợp lệ trong O(N)\n"
            "n = int(input())\n"
            "kq = 0\n"
            "for a in range(1, (n - 3) // 3 + 1):\n"
            "    b_min = max(a + 1, (n - 2 * a) // 2 + 1)\n"
            "    b_max = (n - a - 1) // 2\n"
            "    if b_max >= b_min:\n"
            "        kq += b_max - b_min + 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("9", 1),
            ("12", 1),
            ("15", 1),
            ("50", 1),
            ("100", 2),
            ("255", 2),
            ("600", 2),
            ("1001", 2),
            ("1500", 2),
            ("2000", 2),
        ],
    },
    # 28. DT086
    {
        "id": "DT086",
        "title": "Đếm xâu độ dài N chứa đủ ba chữ cái A, B, C",
        "filename": "XAUDU3CHUABC.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi chuẩn bị hội diễn văn nghệ tại phường Liên Chiểu, các lớp dùng ba loại thẻ màu "
            "ký hiệu A, B và C để xếp thành một dãy dài gồm N thẻ cổ vũ trên khán đài. "
            "Để khán đài rực rỡ đủ cả ba sắc màu chủ đạo, cô tổng phụ trách quy định mỗi cách xếp hợp lệ "
            "phải có ít nhất một thẻ A, ít nhất một thẻ B và ít nhất một thẻ C. "
            "Với độ dài dãy N có thể cực lớn, bạn Gia Khang muốn tính tổng số cách xếp hợp lệ "
            "sau khi chia lấy dư cho 10^9 + 7."
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số lượng xâu độ dài N chỉ gồm các chữ cái A, B, C "
            "sao cho cả ba chữ cái A, B và C đều xuất hiện ít nhất một lần, chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số lượng xâu hợp lệ chia lấy dư cho 10^9 + 7.",
        "constraints": "3 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 10.",
            "Subtest 2 (60%): 3 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Xâu độ dài 3 chứa đủ cả ba chữ cái A, B, C chính là các hoán vị của bộ ba ký tự đó: ABC, ACB, BAC, BCA, CAB và CBA. "
                    "Tổng cộng có đúng 6 xâu hợp lệ."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Có tất cả 3^4 = 81 xâu độ dài 4, trừ đi 3*2^4 = 48 xâu thiếu ít nhất một chữ cái rồi cộng bù 3 xâu chỉ gồm một loại chữ cái. "
                    "Kết quả thu được bằng 81 - 48 + 3 = 36 xâu."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và đặt hằng số MOD = 1000000007.",
            "Áp dụng nguyên lý bù trừ: tổng số xâu là 3^N, trừ đi 3 * 2^N xâu vắng ít nhất 1 chữ cái, cộng lại 3 xâu chỉ gồm 1 chữ cái.",
            "Dùng hàm pow(co_so, N, MOD) để tính lũy thừa nhanh theo mô-đun trong O(log N).",
            "Tính (pow(3, N, MOD) - 3 * pow(2, N, MOD) + 3) % MOD và in ra màn hình.",
        ],
        "solution": (
            "# Nguyên lý bù trừ: 3^N - 3 * 2^N + 3 chia lấy dư 10^9 + 7 bằng pow nhanh\n"
            "MOD = 1000000007\n"
            "n = int(input())\n"
            "kq = (pow(3, n, MOD) - 3 * pow(2, n, MOD) + 3) % MOD\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("4", 1),
            ("6", 1),
            ("10", 1),
            ("50", 2),
            ("1000", 2),
            ("100000", 2),
            ("1000000000", 2),
            ("123456789012", 2),
            ("1000000000000", 2),
        ],
    },
    # 29. DT087
    {
        "id": "DT087",
        "title": "Đếm bộ bốn số có chặn dưới và tổng không vượt quá N",
        "filename": "BO4TONGKHOQUAN.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại buổi phát quà trung thu ở phường Ngũ Hành Sơn, nhà tài trợ chuẩn bị tối đa N cuốn vở "
            "để chia cho bốn chi đội trong liên đội nhà trường. "
            "Theo quy định tối thiểu, bốn chi đội lần lượt phải nhận ít nhất A, B, C và D cuốn vở, "
            "phần vở chưa phát hết có thể cất lại kho dự phòng của trường. "
            "Hai phương án chia quà được coi là khác nhau nếu có ít nhất một chi đội nhận số vở khác nhau. "
            "Bạn Bảo Lâm muốn tính số phương án chia quà hợp lệ chia lấy dư cho 10^9 + 7."
        ),
        "requirement": (
            "Cho năm số nguyên dương A, B, C, D và N. Đếm số bộ bốn số nguyên (x, y, z, t) thỏa mãn "
            "x >= A, y >= B, z >= C, t >= D và x + y + z + t <= N, chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên dương A, B, C, D và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra số bộ bốn hợp lệ chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= A, B, C, D <= 10^6; A + B + C + D <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C, D <= 10; A + B + C + D <= N <= 50.",
            "Subtest 2 (60%): 1 <= A, B, C, D <= 10^6; A + B + C + D <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "1 1 1 1 5",
                "explanation": (
                    "Sau khi chia trước mỗi chi đội 1 cuốn vở thì còn dư tối đa 1 cuốn để phát thêm hoặc giữ lại kho. "
                    "Có 1 cách không phát thêm và 4 cách phát thêm cho một trong bốn chi đội, tổng cộng 5 phương án."
                ),
            },
            {
                "input": "2 1 3 2 10",
                "explanation": (
                    "Tổng mức tối thiểu là 2 + 1 + 3 + 2 = 8 nên còn dư M = 10 - 8 = 2 cuốn vở để phân bổ tự do cho bốn chi đội và kho. "
                    "Số cách chia bằng tổ hợp C(2 + 4, 4) = 6*5*4*3/24 = 15 phương án."
                ),
            },
        ],
        "steps": [
            "Đọc năm số nguyên dương A, B, C, D, N và đặt MOD = 1000000007.",
            "Đổi biến số vở dư sau khi đảm bảo mức tối thiểu: M = N - A - B - C - D.",
            "Số nghiệm nguyên không âm của x' + y' + z' + t' <= M đúng bằng tổ hợp C(M + 4, 4) = (M + 4)*(M + 3)*(M + 2)*(M + 1) // 24.",
            "Tính giá trị biểu thức rồi lấy phần dư cho MOD và in kết quả.",
        ],
        "solution": (
            "# Đặt M = N - A - B - C - D; đáp án là tổ hợp C(M + 4, 4) chia lấy dư 10^9 + 7\n"
            "MOD = 1000000007\n"
            "a, b, c, d, n = map(int, input().split())\n"
            "m = n - a - b - c - d\n"
            "so_cach = (m + 4) * (m + 3) * (m + 2) * (m + 1) // 24\n"
            "print(so_cach % MOD)"
        ),
        "starterCode": (
            "a, b, c, d, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1 1 1 5", 1),
            ("2 1 3 2 10", 1),
            ("5 5 5 5 20", 1),
            ("10 8 7 5 50", 1),
            ("10 20 30 40 200", 2),
            ("100 200 300 400 5000", 2),
            ("1000 2000 3000 4000 100000", 2),
            ("50000 60000 70000 80000 10000000", 2),
            ("100000 200000 300000 400000 500000000", 2),
            ("1000000 1000000 1000000 1000000 1000000000", 2),
        ],
    },
]
