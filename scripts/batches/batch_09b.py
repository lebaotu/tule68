# -*- coding: utf-8 -*-
"""
Đợt 9b: 28 bài gốc mới cho ngân hàng Tin học trẻ Bảng A (Python)
Gồm 4 chuyên đề (7 bài/chuyên đề):
- day-so: DS046..DS052
- chu-ky: CK046..CK052
- thoi-gian: TG046..TG052
- dem-to-hop: DT046..DT052
"""

PROBLEMS = [
    # =========================================================================
    # NHÓM 1: DÃY SỐ (DS046 .. DS052)
    # =========================================================================
    # 1. DS046
    {
        "id": "DS046",
        "title": "Tổng các bội dương của 5 không vượt quá N",
        "filename": "TONGBOI5.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy, câu lạc bộ Tin học Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê "
            "tổ chức trò chơi đếm sao trên sân trường rợp bóng phượng. Thầy phụ trách xếp các "
            "tấm thẻ ghi số liên tiếp từ 1 đến N dọc theo đường chạy thể dục. Mỗi khi đi qua "
            "tấm thẻ có số chia hết cho 5, bạn Minh Khôi sẽ nhặt lên và ghi lại con số ấy vào "
            "sổ điểm của đội mình. Cuối lượt chơi, cả nhóm cần biết tổng tất cả các số trên "
            "những tấm thẻ Minh Khôi đã thu thập được để so điểm với đội bạn."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tính tổng tất cả các số nguyên dương từ 1 đến N "
            "chia hết cho 5."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng các số từ 1 đến N chia hết cho 5.",
        "constraints": "5 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 5 <= N <= 1 000.",
            "Subtest 2 (60%): 5 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "15",
                "explanation": (
                    "Trong khoảng từ 1 đến 15, các số chia hết cho 5 gồm 5, 10 và 15. "
                    "Cộng ba số này lại ta thu được 5 + 10 + 15 = 30."
                ),
            },
            {
                "input": "23",
                "explanation": (
                    "Từ 1 đến 23 có 4 bội dương của 5 là 5, 10, 15 và 20. "
                    "Tính tổng bốn số này ta nhận được 5 + 10 + 15 + 20 = 50."
                ),
            },
        ],
        "steps": [
            "Tìm số lượng bội dương của 5 không vượt quá N bằng phép chia nguyên M = N // 5.",
            "Các bội của 5 cần cộng là 5 * 1, 5 * 2, ..., 5 * M, nên tổng bằng 5 * (1 + 2 + ... + M).",
            "Áp dụng công thức tổng dãy liên tiếp 1 + 2 + ... + M = M * (M + 1) // 2 rồi nhân với 5 và in kết quả.",
        ],
        "solution": (
            "# Đếm số bội dương của 5 không vượt quá N và áp dụng công thức tổng cấp số cộng\n"
            "n = int(input())\n"
            "so_boi = n // 5\n"
            "tong = 5 * so_boi * (so_boi + 1) // 2\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("15", 1),
            ("23", 1),
            ("1000", 1),
            ("1004", 2),
            ("10000", 2),
            ("123456", 2),
            ("500000", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },
    # 2. DS047
    {
        "id": "DS047",
        "title": "Số hạng thứ N và tổng dãy tăng 3 đơn vị",
        "filename": "CSCBUOC3.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong vườn ươm nhỏ của Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, các bạn lớp 4A "
            "xếp chậu hoa cúc thành từng luống thẳng tắp đón nắng sớm. Luống đầu tiên đặt 1 chậu, "
            "luống thứ hai đặt 4 chậu, luống thứ ba đặt 7 chậu và cứ mỗi luống tiếp theo lại nhiều "
            "hơn luống liền trước đúng 3 chậu. Bạn Ngọc Hân muốn tính nhanh xem luống thứ N có bao "
            "nhiêu chậu hoa, đồng thời cần biết tổng số chậu trên cả N luống để chuẩn bị đủ đất "
            "trồng ngay trong buổi chiều."
        ),
        "requirement": (
            "Cho dãy số cách đều 1, 4, 7, 10, ... trong đó số hạng thứ i bằng 3 * i - 2. "
            "Với số nguyên dương N cho trước, hãy tìm số hạng thứ N và tổng N số hạng đầu tiên."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách: số hạng thứ N và tổng N số hạng đầu tiên.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Bốn số hạng đầu của dãy là 1, 4, 7 và 10 nên số hạng thứ 4 bằng 10. "
                    "Cộng cả bốn số hạng lại ta có 1 + 4 + 7 + 10 = 22."
                ),
            },
            {
                "input": "7",
                "explanation": (
                    "Số hạng thứ 7 của dãy là 3 * 7 - 2 = 19. "
                    "Tổng 7 số hạng đầu bằng 7 * (1 + 19) // 2 = 70."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N từ đầu vào.",
            "Tính số hạng thứ N theo quy luật cấp số cộng: U_N = 3 * N - 2.",
            "Tính tổng N số hạng đầu bằng công thức N * (1 + U_N) // 2 rồi in hai số trên cùng một dòng.",
        ],
        "solution": (
            "# Tính trực tiếp số hạng thứ N và tổng N số hạng đầu của cấp số cộng bước nhảy 3\n"
            "n = int(input())\n"
            "so_hang_n = 3 * n - 2\n"
            "tong_n = n * (1 + so_hang_n) // 2\n"
            "print(so_hang_n, tong_n)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("4", 1),
            ("15", 1),
            ("1000", 1),
            ("1001", 2),
            ("5000", 2),
            ("12345", 2),
            ("50000", 2),
            ("87654", 2),
            ("100000", 2),
        ],
    },
    # 3. DS048
    {
        "id": "DS048",
        "title": "Tổng các số hạng chẵn trong dãy Fibonacci",
        "filename": "TONGFIBCHAN.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Ở góc thư viện xanh Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, cô thủ thư giới "
            "thiệu cho bạn Bảo Nam dãy số Fibonacci quen thuộc bắt đầu bằng 1, 1, 2, 3, 5, 8, ... "
            "Trong đó mỗi số từ vị trí thứ ba trở đi đều bằng tổng hai số đứng ngay trước nó. "
            "Bảo Nam nhận ra rằng cứ cách đều vài vị trí lại xuất hiện một số chẵn rất thú vị. "
            "Cậu muốn tính tổng tất cả các số chẵn xuất hiện trong N số đầu tiên của dãy, sau đó "
            "lấy số dư khi chia cho 10^9 + 7 vì giá trị tăng rất nhanh."
        ),
        "requirement": (
            "Cho dãy Fibonacci với F_1 = 1, F_2 = 1 và F_i = F_(i-1) + F_(i-2) với mọi i >= 3. "
            "Hãy tính tổng tất cả các số hạng chẵn trong N số hạng đầu tiên và in số dư khi chia cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là phần dư của tổng các số Fibonacci chẵn trong N số đầu khi chia cho 10^9 + 7.",
        "constraints": "3 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 30.",
            "Subtest 2 (60%): 3 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Sáu số Fibonacci đầu tiên là 1, 1, 2, 3, 5 và 8. "
                    "Các số hạng chẵn trong đó là F_3 = 2 và F_6 = 8, cho tổng bằng 10."
                ),
            },
            {
                "input": "9",
                "explanation": (
                    "Chín số Fibonacci đầu gồm 1, 1, 2, 3, 5, 8, 13, 21 và 34. "
                    "Ba số hạng chẵn xuất hiện tại vị trí 3, 6 và 9 có tổng 2 + 8 + 34 = 44."
                ),
            },
        ],
        "steps": [
            "Nhận xét tính chẵn lẻ lặp theo chu kỳ 3: lẻ, lẻ, chẵn, nên F_i là số chẵn khi và chỉ khi i chia hết cho 3.",
            "Lưu hai số hạng gần nhất f1, f2 theo modulo 10^9 + 7 để tránh số quá lớn khi N lên tới 10^5.",
            "Duyệt chỉ số i từ 3 đến N, tính f = (f1 + f2) % MOD; nếu i % 3 == 0 thì cộng f vào tổng theo modulo MOD.",
            "Sau vòng lặp, in ra tổng thu được.",
        ],
        "solution": (
            "# Nhận xét: F_i chẵn đúng khi i chia hết cho 3, nên ta kiểm tra i % 3 == 0 sau khi lấy dư MOD\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "f1 = 1\n"
            "f2 = 1\n"
            "tong = 0\n"
            "for i in range(3, n + 1):\n"
            "    f3 = (f1 + f2) % mod\n"
            "    if i % 3 == 0:\n"
            "        tong = (tong + f3) % mod\n"
            "    f1 = f2\n"
            "    f2 = f3\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("6", 1),
            ("9", 1),
            ("30", 1),
            ("31", 2),
            ("100", 2),
            ("1000", 2),
            ("10000", 2),
            ("50000", 2),
            ("100000", 2),
        ],
    },
    # 4. DS049
    {
        "id": "DS049",
        "title": "Kiểm tra tổng hai số chính phương dương",
        "filename": "TONGHAICP.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Giờ thủ công chiều thứ năm tại Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "cô mỹ thuật phát cho mỗi bạn đúng N viên gạch gỗ hình vuông nhỏ bằng nhau để "
            "ghép tranh trang trí lớp. Đề bài sáng tạo yêu cầu bạn Thảo Vy phải chia toàn bộ "
            "N viên gạch đó thành đúng hai tấm hình vuông đặc cạnh a và b nguyên dương, không "
            "được thừa hay thiếu viên nào. Trước khi bắt tay xếp gạch, Thảo Vy cần kiểm tra "
            "xem con số N mình nhận có thể ghép thành hai hình vuông như vậy hay không."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy kiểm tra xem có tồn tại hai số nguyên dương a và b "
            "(a >= 1, b >= 1, có thể bằng nhau) sao cho a^2 + b^2 = N hay không."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N viết được thành tổng hai số chính phương dương, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "13",
                "explanation": (
                    "Ta chọn a = 2 và b = 3 đều là số nguyên dương. "
                    "Khi đó a^2 + b^2 = 4 + 9 = 13 khớp đúng với 13 nên câu trả lời là YES."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Các số chính phương dương nhỏ hơn 15 chỉ gồm 1, 4 và 9. "
                    "Thử mọi cặp hai số trong tập này đều không cho tổng bằng 15 nên kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Tìm số nguyên lớn nhất r sao cho r * r <= N bằng cách lấy int(N ** 0.5) rồi điều chỉnh chính xác.",
            "Đặt hai con trỏ l = 1 và r như trên; lặp khi l <= r và tính tổng s = l * l + r * r.",
            "Nếu s == N thì tìm thấy cặp thỏa mãn và dừng ngay; nếu s < N thì tăng l lên 1, còn nếu s > N thì giảm r đi 1.",
            "In YES nếu tìm thấy ít nhất một cặp (l, r), ngược lại in NO.",
        ],
        "solution": (
            "# Dùng kỹ thuật hai con trỏ trên hai cạnh a, b nguyên dương để tìm a^2 + b^2 = N\n"
            "n = int(input())\n"
            "r = int(n ** 0.5)\n"
            "while (r + 1) * (r + 1) <= n:\n"
            "    r += 1\n"
            "while r * r > n:\n"
            "    r -= 1\n"
            "l = 1\n"
            "tim_thay = False\n"
            "while l <= r:\n"
            "    tong = l * l + r * r\n"
            "    if tong == n:\n"
            "        tim_thay = True\n"
            "        break\n"
            "    elif tong < n:\n"
            "        l += 1\n"
            "    else:\n"
            "        r -= 1\n"
            "if tim_thay:\n"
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
            ("4", 1),
            ("13", 1),
            ("1000", 1),
            ("1001", 2),
            ("20000", 2),
            ("980101", 2),
            ("999983", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },
    # 5. DS050
    {
        "id": "DS050",
        "title": "Tổng các số lẻ trong đoạn cho trước",
        "filename": "TONGLEDOAN.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dọc con đường ven biển Nguyễn Tất Thành thuộc phường Liên Chiểu, các trụ đèn năng "
            "lượng mặt trời được đánh số thứ tự liên tiếp từ 1 trở đi. Trong đợt bảo trì định kỳ "
            "của khu dân cư, đội kỹ thuật chỉ kiểm tra những trụ đèn mang số lẻ nằm trong đoạn từ "
            "trụ L đến trụ R. Bạn Gia Bảo đứng xem bản đồ đánh số của chú kỹ thuật viên và tò mò "
            "muốn cộng dồn toàn bộ số hiệu của các trụ đèn lẻ trong đoạn đó mà không cần cộng "
            "từng số một khi đoạn rất dài."
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R (L <= R). Hãy tính tổng tất cả các số tự nhiên lẻ "
            "nằm trong đoạn [L, R]."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau một dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng các số lẻ trong đoạn [L, R].",
        "constraints": "1 <= L <= R <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^5.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^9.",
        ],
        "examples": [
            {
                "input": "3 9",
                "explanation": (
                    "Trong đoạn từ 3 đến 9, các số lẻ lần lượt là 3, 5, 7 và 9. "
                    "Cộng bốn số lẻ này lại ta thu được 3 + 5 + 7 + 9 = 24."
                ),
            },
            {
                "input": "4 12",
                "explanation": (
                    "Số lẻ đầu tiên không nhỏ hơn 4 là 5 và số lẻ cuối cùng không vượt quá 12 là 11. "
                    "Bốn số lẻ 5, 7, 9, 11 có tổng bằng 4 * (5 + 11) // 2 = 32."
                ),
            },
        ],
        "steps": [
            "Xác định số lẻ đầu tiên trong đoạn: dau = L nếu L lẻ, ngược lại dau = L + 1.",
            "Xác định số lẻ cuối cùng trong đoạn: cuoi = R nếu R lẻ, ngược lại cuoi = R - 1.",
            "Nếu dau > cuoi thì đoạn không chứa số lẻ nào nên tổng bằng 0.",
            "Ngược lại, tính số lượng số lẻ so_luong = (cuoi - dau) // 2 + 1 và tổng bằng so_luong * (dau + cuoi) // 2.",
        ],
        "solution": (
            "# Xác định số lẻ đầu và cuối trong [L, R] rồi dùng công thức cấp số cộng O(1)\n"
            "l, r = map(int, input().split())\n"
            "dau = l if l % 2 == 1 else l + 1\n"
            "cuoi = r if r % 2 == 1 else r - 1\n"
            "if dau > cuoi:\n"
            "    print(0)\n"
            "else:\n"
            "    so_luong = (cuoi - dau) // 2 + 1\n"
            "    tong = so_luong * (dau + cuoi) // 2\n"
            "    print(tong)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1", 1),
            ("4 4", 1),
            ("3 9", 1),
            ("1000 99999", 1),
            ("1 1000000", 2),
            ("100000 200000", 2),
            ("123456 9876543", 2),
            ("500000000 1000000000", 2),
            ("999999998 999999998", 2),
            ("1 1000000000", 2),
        ],
    },
    # 6. DS051
    {
        "id": "DS051",
        "title": "Số hạng thứ N không chia hết cho 3 và 5",
        "filename": "DAYKHONGBOI35.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong trò chơi đếm số vỗ tay ở sân Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "cả lớp ngồi thành vòng tròn và lần lượt đọc các số nguyên dương từ 1 trở đi. "
            "Tuy nhiên, hễ gặp số nào chia hết cho 3 hoặc chia hết cho 5 thì người đến lượt "
            "chỉ vỗ tay chứ không đọc thành tiếng. Do đó những số được đọc to tạo thành dãy "
            "tăng dần 1, 2, 4, 7, 8, 11, 13, 14, 16, ... Bạn Khánh Linh muốn đoán chính xác "
            "con số được đọc lên ở lượt đọc thứ N ngay cả khi N rất lớn."
        ),
        "requirement": (
            "Xét dãy tăng dần tất cả các số nguyên dương không chia hết cho 3 và không chia hết "
            "cho 5: 1, 2, 4, 7, 8, 11, 13, 14, 16, ... Cho số nguyên dương N, hãy tìm số hạng thứ N."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra số hạng thứ N của dãy đã cho.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Năm số đầu tiên không chia hết cho 3 và không chia hết cho 5 là 1, 2, 4, 7 và 8. "
                    "Như vậy số hạng đứng ở vị trí thứ 5 bằng 8."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Trong mỗi khối 15 số liên tiếp có đúng 8 số hợp lệ với số dư lần lượt là 1, 2, 4, 7, 8, 11, 13 và 14. "
                    "Với N = 10, ta vượt qua trọn 1 khối (8 số) và lấy số thứ 2 của khối tiếp theo nên được 15 + 2 = 17."
                ),
            },
        ],
        "steps": [
            "Nhận xét trong mỗi nhóm 15 số liên tiếp luôn có đúng 8 số không chia hết cho 3 và 5, tương ứng các số dư [1, 2, 4, 7, 8, 11, 13, 14].",
            "Đổi chỉ số về bắt đầu từ 0 bằng k = N - 1, sau đó tìm số nhóm trọn vẹn nhom = k // 8 và vị trí trong nhóm du = k % 8.",
            "Số hạng thứ N chính là nhom * 15 + bang_du[du]; tính trong O(1) và in ra màn hình.",
        ],
        "solution": (
            "# Mỗi chu kỳ 15 số nguyên liên tiếp có đúng 8 số không chia hết cho 3 và 5\n"
            "n = int(input())\n"
            "bang_du = [1, 2, 4, 7, 8, 11, 13, 14]\n"
            "nhom = (n - 1) // 8\n"
            "vi_tri = (n - 1) % 8\n"
            "ket_qua = nhom * 15 + bang_du[vi_tri]\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("8", 1),
            ("25", 1),
            ("100000", 1),
            ("100001", 2),
            ("1000000", 2),
            ("123456789", 2),
            ("10000000000", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },
    # 7. DS052
    {
        "id": "DS052",
        "title": "Tìm hàng và vị trí trong tháp số độ dài lẻ",
        "filename": "NHOMSOLUYLE.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Để trang trí góc Toán ở Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, bạn Hoàng Phúc "
            "vẽ một kim tự tháp gồm các ô số nguyên dương viết liên tiếp từ 1 trở đi theo từng "
            "hàng từ trên xuống, từ trái sang phải. Hàng thứ nhất có 1 ô ghi 1, hàng thứ hai "
            "có 3 ô ghi 2, 3, 4, hàng thứ ba có 5 ô ghi 5, 6, 7, 8, 9, cứ thế hàng thứ k "
            "chứa đúng 2k - 1 số. Khi thầy đọc số N bất kỳ, Hoàng Phúc muốn xác định ngay "
            "hàng và vị trí của số đó."
        ),
        "requirement": (
            "Xếp các số nguyên dương 1, 2, 3, ... liên tiếp vào các hàng sao cho hàng thứ k "
            "(k >= 1) chứa 2 * k - 1 số từ trái sang phải. Cho số nguyên dương N, hãy tìm số "
            "thứ tự hàng k và vị trí của N trong hàng đó (đánh số từ 1)."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số thứ tự hàng k và vị trí của N trong hàng.",
        "constraints": "1 <= N <= 10^16.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^16.",
        ],
        "examples": [
            {
                "input": "7",
                "explanation": (
                    "Hàng 1 chứa 1, hàng 2 chứa 2, 3, 4 và hàng 3 chứa năm số 5, 6, 7, 8, 9. "
                    "Quan sát hàng 3 thấy số 7 nằm ở vị trí thứ 3 từ trái sang nên đáp án là 3 3."
                ),
            },
            {
                "input": "14",
                "explanation": (
                    "Tổng số phần tử của 3 hàng đầu là 1 + 3 + 5 = 9, nên hàng 4 bắt đầu từ 10 đến 16. "
                    "Số 14 thuộc hàng 4 và đứng ở vị trí 14 - 9 = 5 nên ta in ra 4 5."
                ),
            },
        ],
        "steps": [
            "Nhận xét tổng số lượng phần tử từ hàng 1 đến hàng k là 1 + 3 + ... + (2k - 1) = k^2.",
            "Do đó N nằm ở hàng k nhỏ nhất thỏa mãn k^2 >= N; dùng tìm kiếm nhị phân trên số nguyên để tìm chính xác k mà không bị sai số dấu phẩy động.",
            "Vì k - 1 hàng đầu có đúng (k - 1)^2 số nên vị trí của N trong hàng k là N - (k - 1)^2.",
            "In ra cặp số k và vị trí tìm được.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân số hàng k nhỏ nhất sao cho k^2 >= N để đảm bảo chính xác tới 10^16\n"
            "n = int(input())\n"
            "trai = 1\n"
            "phai = n\n"
            "while trai < phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    if giua * giua >= n:\n"
            "        phai = giua\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "hang = trai\n"
            "vi_tri = n - (hang - 1) * (hang - 1)\n"
            "print(hang, vi_tri)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("4", 1),
            ("14", 1),
            ("100000", 1),
            ("100001", 2),
            ("1000000", 2),
            ("123456789012", 2),
            ("9999999800000001", 2),
            ("9999999800000002", 2),
            ("10000000000000000", 2),
        ],
    },

    # =========================================================================
    # NHÓM 2: CHU KỲ (CK046 .. CK052)
    # =========================================================================
    # 8. CK046
    {
        "id": "CK046",
        "title": "Màu sắc lá cờ lễ hội thứ N",
        "filename": "CO4MAU.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho lễ hội đua thuyền truyền thống trên sông Hàn gần cầu Rồng, phường An Hải, "
            "các cô chú công nhân giăng một dây cờ tam giác dài rực rỡ dọc lối đi bộ. Các lá cờ "
            "được móc nối tiếp nhau từ lá thứ nhất theo đúng thứ tự bốn màu quen thuộc là DO, VANG, "
            "XANH rồi TIM, sau đó lại lặp từ đầu không đổi. Trên đường đi học về, bạn Yến Nhi đếm "
            "thử vài lá cờ đầu và muốn biết chính xác màu của lá cờ thứ N trên dây."
        ),
        "requirement": (
            "Dây cờ treo tuần hoàn 4 màu DO, VANG, XANH, TIM bắt đầu từ vị trí 1. "
            "Cho số nguyên dương N, hãy xác định màu của lá cờ thứ N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra tên màu của lá cờ thứ N (một trong bốn chuỗi DO, VANG, XANH, TIM).",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Bốn lá cờ đầu tiên có màu DO, VANG, XANH, TIM; sang chu kỳ mới lá thứ 5 màu DO và lá thứ 6 màu VANG. "
                    "Kiểm tra bằng số dư (6 - 1) % 4 = 1 cũng ứng với màu VANG."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Số 12 chia hết cho 4 nên lá cờ thứ 12 nằm ở vị trí cuối cùng của chu kỳ thứ ba. "
                    "Màu cuối cùng trong mỗi chu kỳ bốn lá là TIM."
                ),
            },
        ],
        "steps": [
            "Lưu danh sách bốn màu theo đúng thứ tự chu kỳ: ['DO', 'VANG', 'XANH', 'TIM'].",
            "Tính vị trí trong chu kỳ bằng phép chia lấy dư du = (N - 1) % 4.",
            "Truy cập và in ra phần tử tại chỉ số du của danh sách màu.",
        ],
        "solution": (
            "# Chu kỳ gồm 4 màu lặp lại nên lấy (N - 1) % 4 để tra màu lá cờ thứ N\n"
            "n = int(input())\n"
            "ds_mau = ['DO', 'VANG', 'XANH', 'TIM']\n"
            "print(ds_mau[(n - 1) % 4])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("12", 1),
            ("1000", 1),
            ("1001", 2),
            ("2026", 2),
            ("50003", 2),
            ("123456", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },
    # 9. CK047
    {
        "id": "CK047",
        "title": "Vị trí chú ếch sau K bước nhảy tiến lùi",
        "filename": "NHAYTIENLUI.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Bên bờ hồ sen gần chân núi Kim Sơn thuộc phường Ngũ Hành Sơn, bạn Đăng Khoa vẽ "
            "một trục số dài trên mảnh giấy nháp để mô phỏng trò chơi chú ếch xanh nhảy bậc. "
            "Ban đầu chú ếch ngồi ngay tại mốc 0. Cứ ở bước nhảy thứ nhất, thứ ba, thứ năm "
            "(bước lẻ) chú nhảy tiến về phía trước A đơn vị, còn ở bước nhảy chẵn chú lại nhảy "
            "lùi về sau B đơn vị để lấy đà. Đăng Khoa muốn tìm nhanh tọa độ của chú ếch sau "
            "đúng K bước nhảy."
        ),
        "requirement": (
            "Xuất phát từ mốc 0, một chú ếch thực hiện K bước nhảy: bước lẻ cộng thêm A, "
            "bước chẵn trừ đi B (với B < A). Hãy tính vị trí của chú ếch sau K bước nhảy."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là vị trí của chú ếch sau K bước nhảy.",
        "constraints": "1 <= B < A <= 1 000; 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= B < A <= 100; 1 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= B < A <= 1 000; 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 2 5",
                "explanation": (
                    "Trong 5 bước nhảy có 3 bước lẻ tiến thêm 5 đơn vị và 2 bước chẵn lùi lại 2 đơn vị. "
                    "Vị trí sau cùng là 3 * 5 - 2 * 2 = 15 - 4 = 11."
                ),
            },
            {
                "input": "7 3 6",
                "explanation": (
                    "Sau 6 bước nhảy gồm 3 chu kỳ trọn vẹn, chú ếch tiến 3 lần và lùi 3 lần. "
                    "Mỗi chu kỳ tiến ròng 7 - 3 = 4 đơn vị nên tổng độ dời là 3 * 4 = 12."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương A, B, K trên cùng một dòng.",
            "Tính số bước lẻ là so_tien = (K + 1) // 2 và số bước chẵn là so_lui = K // 2.",
            "Tính tọa độ sau K bước bằng so_tien * A - so_lui * B rồi in kết quả.",
        ],
        "solution": (
            "# Đếm số bước tiến (bước lẻ) và số bước lùi (bước chẵn) trong K bước nhảy\n"
            "a, b, k = map(int, input().split())\n"
            "so_tien = (k + 1) // 2\n"
            "so_lui = k // 2\n"
            "vi_tri = so_tien * a - so_lui * b\n"
            "print(vi_tri)"
        ),
        "starterCode": (
            "a, b, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2 1", 1),
            ("5 2 5", 1),
            ("10 4 100", 1),
            ("100 99 1000", 1),
            ("10 3 1001", 2),
            ("500 200 10000", 2),
            ("1000 1 99999", 2),
            ("850 849 500000", 2),
            ("999 456 999999", 2),
            ("1000 500 1000000", 2),
        ],
    },
    # 10. CK048
    {
        "id": "CK048",
        "title": "Chữ số tận cùng của hai lũy thừa và tổng",
        "filename": "DUOITONGLUY.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt đội tuyển Toán tuổi thơ tại Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Hòa Xuân, thầy giáo đố cả nhóm một bài toán thú vị về quy luật lặp của chữ số hàng "
            "đơn vị khi nhân liên tiếp một số với chính nó. Với bốn số nguyên dương A, N, B, M "
            "khá lớn, việc tính trọn vẹn A^N hay B^M bằng tay là bất khả thi. Bạn Quốc Anh phát "
            "hiện chu kỳ chữ số tận cùng luôn lặp lại sau tối đa 4 lần nhân và muốn tìm nhanh ba "
            "chữ số tận cùng của A^N, B^M và tổng A^N + B^M."
        ),
        "requirement": (
            "Cho bốn số nguyên dương A, N, B và M. Hãy tìm chữ số tận cùng của A^N, chữ số tận "
            "cùng của B^M và chữ số tận cùng của tổng A^N + B^M."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương A, N, B, M cách nhau bởi dấu cách.",
        "outputDesc": "In ra ba chữ số cách nhau một dấu cách lần lượt là chữ số tận cùng của A^N, B^M và A^N + B^M.",
        "constraints": "1 <= A, B, N, M <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, N, M <= 100.",
            "Subtest 2 (60%): 1 <= A, B, N, M <= 10^6.",
        ],
        "examples": [
            {
                "input": "2 5 3 4",
                "explanation": (
                    "Ta có 2^5 = 32 tận cùng bằng 2 và 3^4 = 81 tận cùng bằng 1. "
                    "Tổng 32 + 81 = 113 tận cùng bằng 3 nên ba chữ số cần tìm là 2, 1 và 3."
                ),
            },
            {
                "input": "7 6 8 3",
                "explanation": (
                    "Chu kỳ chữ số tận cùng của 7 là 7, 9, 3, 1 nên 7^6 có chữ số tận cùng giống 7^2 là 9. "
                    "Còn 8^3 = 512 tận cùng bằng 2, và (9 + 2) % 10 = 1 nên kết quả là 9 2 1."
                ),
            },
        ],
        "steps": [
            "Nhận xét chữ số tận cùng của X^K với K >= 1 chỉ phụ thuộc vào X % 10 và lặp theo chu kỳ là ước của 4.",
            "Rút gọn số mũ theo chu kỳ 4: mu1 = (N - 1) % 4 + 1 và mu2 = (M - 1) % 4 + 1.",
            "Tính chữ số tận cùng d1 = ((A % 10) ** mu1) % 10, d2 = ((B % 10) ** mu2) % 10 và d3 = (d1 + d2) % 10.",
            "In ba chữ số d1, d2, d3 trên cùng một dòng.",
        ],
        "solution": (
            "# Mọi chữ số tận cùng của lũy thừa số nguyên dương đều lặp theo chu kỳ chia hết cho 4\n"
            "a, n, b, m = map(int, input().split())\n"
            "mu1 = (n - 1) % 4 + 1\n"
            "mu2 = (m - 1) % 4 + 1\n"
            "duoi1 = ((a % 10) ** mu1) % 10\n"
            "duoi2 = ((b % 10) ** mu2) % 10\n"
            "duoi_tong = (duoi1 + duoi2) % 10\n"
            "print(duoi1, duoi2, duoi_tong)"
        ),
        "starterCode": (
            "a, n, b, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 5 3 4", 1),
            ("7 6 8 3", 1),
            ("10 50 15 99", 1),
            ("99 100 98 100", 1),
            ("123 4567 89 1234", 2),
            ("17 100000 28 100000", 2),
            ("444 999999 777 888888", 2),
            ("2026 654321 1357 246810", 2),
            ("555555 333333 666666 444444", 2),
            ("1000000 1000000 999999 999999", 2),
        ],
    },
    # 11. CK049
    {
        "id": "CK049",
        "title": "Tổng N phần tử đầu của dãy chu kỳ cho trước",
        "filename": "TONGCHUKYCHO.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu tuần mới ở Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, bạn Thanh Trúc lập sổ theo "
            "dõi số bước nhảy dây mỗi ngày theo một thực đơn luyện tập lặp đi lặp lại sau mỗi P "
            "ngày. Ngày đầu chu kỳ nhảy c_1 cái, ngày thứ hai nhảy c_2 cái, ..., ngày thứ P nhảy "
            "c_P cái rồi quay lại từ đầu chu kỳ vào ngày P + 1. Sau đúng N ngày chăm chỉ tập "
            "luyện, Thanh Trúc muốn biết tổng số lần nhảy dây mình đã thực hiện được mà không cần "
            "ghi chép lại toàn bộ bảng dài."
        ),
        "requirement": (
            "Cho mảng gồm P số nguyên dương c_1, c_2, ..., c_P lặp tuần hoàn thành dãy vô hạn. "
            "Hãy tính tổng N phần tử đầu tiên của dãy tuần hoàn đó."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên dương P và N cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa P số nguyên dương c_1, c_2, ..., c_P cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng N phần tử đầu tiên của dãy tuần hoàn.",
        "constraints": "1 <= P <= 10^4; 1 <= c_i <= 10^4; 1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P <= 100; 1 <= c_i <= 1 000; 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= P <= 10^4; 1 <= c_i <= 10^4; 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "4 10\n2 5 1 3",
                "explanation": (
                    "Mỗi chu kỳ 4 số có tổng bằng 2 + 5 + 1 + 3 = 11. "
                    "Mười phần tử đầu gồm 2 chu kỳ đầy đủ và thêm 2 phần tử đầu là 2, 5 nên tổng bằng 2 * 11 + 7 = 29."
                ),
            },
            {
                "input": "3 8\n4 7 2",
                "explanation": (
                    "Chu kỳ 3 số 4, 7, 2 có tổng 13 và 8 = 2 * 3 + 2. "
                    "Cộng 2 lần tổng chu kỳ với hai số dư đầu tiên ta được 2 * 13 + 4 + 7 = 37."
                ),
            },
        ],
        "steps": [
            "Đọc P, N và danh sách P số nguyên của một chu kỳ.",
            "Tính tổng toàn bộ một chu kỳ tong_ck = sum(c), số chu kỳ đầy đủ so_ck = N // P và số phần tử lẻ du = N % P.",
            "Cộng thêm tổng của du phần tử đầu tiên trong danh sách c vào so_ck * tong_ck rồi in kết quả.",
        ],
        "solution": (
            "# Chia N phần tử thành số chu kỳ trọn vẹn và phần dư ở đầu chu kỳ kế tiếp\n"
            "p, n = map(int, input().split())\n"
            "c = list(map(int, input().split()))\n"
            "tong_ck = 0\n"
            "for x in c:\n"
            "    tong_ck += x\n"
            "so_ck = n // p\n"
            "du = n % p\n"
            "tong_du = 0\n"
            "for i in range(du):\n"
            "    tong_du += c[i]\n"
            "print(so_ck * tong_ck + tong_du)"
        ),
        "starterCode": (
            "p, n = map(int, input().split())\n"
            "c = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 50\n7", 1),
            ("4 10\n2 5 1 3", 1),
            ("6 4\n10 20 30 40 50 60", 1),
            ("50 999\n" + " ".join(str((i * 7 + 3) % 100 + 1) for i in range(50)), 1),
            ("5 100000\n1000 2000 3000 4000 5000", 2),
            ("100 123456\n" + " ".join(str(i + 1) for i in range(100)), 2),
            ("500 500000\n" + " ".join(str((i * 13 + 5) % 997 + 1) for i in range(500)), 2),
            ("2000 999999\n" + " ".join(str((i * 11 + 2) % 500 + 1) for i in range(2000)), 2),
            ("5000 1000000\n" + " ".join(str((i * 3 + 1) % 1000 + 1) for i in range(5000)), 2),
            ("10000 987654\n" + " ".join(str(10000 - (i % 10)) for i in range(10000)), 2),
        ],
    },
    # 12. CK050
    {
        "id": "CK050",
        "title": "Đếm số lần xuất hiện giá trị X trong dãy tuần hoàn",
        "filename": "DEMXCHUKY.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại khu vui chơi cáp treo xã Bà Nà, bảng điện tử ở nhà ga trình chiếu lặp đi lặp "
            "lại một chuỗi gồm P mã bản nhạc nền khác nhau theo đúng thứ tự từ bản thứ nhất đến "
            "bản thứ P, hết lượt lại quay về đầu. Hệ thống phát liên tục đủ N lượt nhạc trong suốt "
            "nhiều tháng liền. Bạn Minh Nhật rất thích giai điệu mang mã số X và muốn tính xem "
            "trong N lượt phát đầu tiên, bản nhạc yêu thích ấy vang lên tổng cộng bao nhiêu lần."
        ),
        "requirement": (
            "Cho dãy tuần hoàn độ dài P gồm các số nguyên dương c_1, c_2, ..., c_P, số nguyên "
            "dương N và giá trị X. Hãy đếm số lần giá trị X xuất hiện trong N phần tử đầu tiên "
            "của dãy tuần hoàn."
        ),
        "inputDesc": (
            "Dòng đầu chứa ba số nguyên dương P, N và X cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa P số nguyên dương c_1, c_2, ..., c_P cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số lần X xuất hiện trong N phần tử đầu tiên.",
        "constraints": "1 <= P <= 10^5; 1 <= c_i, X <= 10^9; 1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P <= 1 000; 1 <= c_i, X <= 10^5; 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= P <= 10^5; 1 <= c_i, X <= 10^9; 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "5 13 7\n7 2 7 5 9",
                "explanation": (
                    "Trong một chu kỳ gồm 5 số, giá trị 7 xuất hiện 2 lần tại vị trí 1 và 3. "
                    "Vì 13 = 2 * 5 + 3 nên 2 chu kỳ đủ cho 4 lần, cộng thêm 2 lần trong 3 số đầu chu kỳ mới thành 6."
                ),
            },
            {
                "input": "4 10 3\n1 3 5 3",
                "explanation": (
                    "Chu kỳ 4 phần tử chứa hai số 3, còn đoạn dư gồm 10 % 4 = 2 phần tử đầu (1 và 3) có một số 3. "
                    "Tổng số lần xuất hiện của 3 trong 10 số đầu là 2 * 2 + 1 = 5."
                ),
            },
        ],
        "steps": [
            "Đọc P, N, X và danh sách P số của một chu kỳ.",
            "Tính số chu kỳ trọn vẹn so_ck = N // P và độ dài phần dư du = N % P.",
            "Duyệt qua mảng chu kỳ một lần để đếm dem_ck là số lần X xuất hiện trong cả mảng, đồng thời đếm dem_du trong du vị trí đầu tiên.",
            "Tính và in ra kết quả so_ck * dem_ck + dem_du.",
        ],
        "solution": (
            "# Đếm số lần X xuất hiện trong 1 chu kỳ và trong phần dư N % P trong cùng một vòng lặp\n"
            "p, n, x = map(int, input().split())\n"
            "c = list(map(int, input().split()))\n"
            "so_ck = n // p\n"
            "du = n % p\n"
            "dem_ck = 0\n"
            "dem_du = 0\n"
            "for i in range(p):\n"
            "    if c[i] == x:\n"
            "        dem_ck += 1\n"
            "        if i < du:\n"
            "            dem_du += 1\n"
            "print(so_ck * dem_ck + dem_du)"
        ),
        "starterCode": (
            "p, n, x = map(int, input().split())\n"
            "c = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 13 7\n7 2 7 5 9", 1),
            ("4 3 9\n1 9 2 9", 1),
            ("6 100 8\n1 2 3 4 5 6", 1),
            ("200 99999 42\n" + " ".join(str((i % 20) * 2 + 2) for i in range(200)), 1),
            ("3 1000000000000000 1000000000\n1000000000 5 1000000000", 2),
            ("7 987654321012345 11\n11 22 11 33 11 44 55", 2),
            ("1000 1000000000000 7\n" + " ".join(str((i % 10) + 1) for i in range(1000)), 2),
            ("5000 500000000000000 25\n" + " ".join(str((i * 3) % 30 + 1) for i in range(5000)), 2),
            ("10000 123456789012345 100\n" + " ".join(str((i % 25) * 4 + 4) for i in range(10000)), 2),
            ("20000 999999999999999 999999999\n" + " ".join(str(999999999 if i % 4 == 0 else 123456) for i in range(20000)), 2),
        ],
    },
    # 13. CK051
    {
        "id": "CK051",
        "title": "Tổng các phần tử ở vị trí chia hết cho 3",
        "filename": "CHUKYVICHI3.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên băng chuyền phân loại sách thư viện của Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "cứ bốn kiện sách mang số lượng quyển lần lượt là a0, a1, a2, a3 lại được xếp nối đuôi "
            "nhau lặp đi lặp lại thành một đoàn dài gồm N kiện. Theo lịch kiểm kê nhanh của cô thủ "
            "thư, chỉ những kiện nằm ở vị trí thứ 3, thứ 6, thứ 9 cùng mọi vị trí chia hết cho 3 "
            "mới được cân đếm kiểm tra. Bạn Thiên Ân muốn tính nhanh tổng số sách của tất cả các "
            "kiện nằm ở những vị trí ấy."
        ),
        "requirement": (
            "Cho bốn số nguyên dương a0, a1, a2, a3 lặp tuần hoàn tạo thành dãy vô hạn "
            "d_1 = a0, d_2 = a1, d_3 = a2, d_4 = a3, d_5 = a0, ... Với số nguyên dương N cho trước, "
            "hãy tính tổng các phần tử tại vị trí chia hết cho 3: d_3 + d_6 + d_9 + ... trong N phần tử đầu."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. "
            "Dòng thứ hai chứa bốn số nguyên dương a0, a1, a2, a3 cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng các phần tử ở vị trí chia hết cho 3 trong N phần tử đầu.",
        "constraints": "3 <= N <= 10^12; 1 <= a0, a1, a2, a3 <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 10^5; 1 <= a0, a1, a2, a3 <= 1 000.",
            "Subtest 2 (60%): 3 <= N <= 10^12; 1 <= a0, a1, a2, a3 <= 10^6.",
        ],
        "examples": [
            {
                "input": "10\n2 5 7 4",
                "explanation": (
                    "Mười phần tử đầu là 2, 5, 7, 4, 2, 5, 7, 4, 2, 5. "
                    "Ba vị trí chia hết cho 3 là d_3 = 7, d_6 = 5 và d_9 = 2, có tổng 7 + 5 + 2 = 14."
                ),
            },
            {
                "input": "15\n1 3 6 8",
                "explanation": (
                    "Các vị trí chia hết cho 3 lần lượt chọn a2, a1, a0, a3 rồi lặp lại từ a2. "
                    "Với 15 // 3 = 5 vị trí được chọn, tổng bằng 6 + 3 + 1 + 8 + 6 = 24."
                ),
            },
        ],
        "steps": [
            "Số lượng phần tử ở vị trí chia hết cho 3 trong N phần tử đầu là M = N // 3.",
            "Kiểm tra 4 vị trí đầu chia hết cho 3 là d_3 = a2, d_6 = a1, d_9 = a0, d_12 = a3; cứ sau 12 phần tử (tức 4 lần chọn) thứ tự [a2, a1, a0, a3] lại lặp lại.",
            "Chia M cho 4 để lấy số chu kỳ đủ nhom = M // 4 và phần dư du = M % 4.",
            "Tính tổng bằng nhom * (a0 + a1 + a2 + a3) cộng thêm du phần tử đầu của danh sách [a2, a1, a0, a3].",
        ],
        "solution": (
            "# Các vị trí chia hết cho 3 chọn tuần hoàn theo chu kỳ 4 số: [a2, a1, a0, a3]\n"
            "n = int(input())\n"
            "a0, a1, a2, a3 = map(int, input().split())\n"
            "m = n // 3\n"
            "thu_tu = [a2, a1, a0, a3]\n"
            "nhom = m // 4\n"
            "du = m % 4\n"
            "tong = nhom * (a0 + a1 + a2 + a3)\n"
            "for i in range(du):\n"
            "    tong += thu_tu[i]\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a0, a1, a2, a3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n10 20 30 40", 1),
            ("10\n2 5 7 4", 1),
            ("15\n1 3 6 8", 1),
            ("100000\n100 250 400 999", 1),
            ("1000000\n1000 2000 3000 4000", 2),
            ("123456789\n12345 67890 11111 22222", 2),
            ("10000000000\n999999 888888 777777 666666", 2),
            ("987654321011\n500000 100000 900000 300000", 2),
            ("999999999999\n1000000 999999 999998 999997", 2),
            ("1000000000000\n1000000 1000000 1000000 1000000", 2),
        ],
    },
    # 14. CK052
    {
        "id": "CK052",
        "title": "Theo dõi trạng thái hai bóng đèn nhấp nháy",
        "filename": "HAIDENCHUKY.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Buổi tối cuối tuần, dọc bến du thuyền sông Hàn thuộc phường Hải Châu có hai trụ đèn "
            "trang trí đồng loạt bật sáng từ giây thứ nhất. Đèn thứ nhất sáng liên tục A1 giây rồi "
            "tắt B1 giây và lặp lại đều đặn; đèn thứ hai sáng A2 giây rồi tắt B2 giây và cũng lặp "
            "lại theo nhịp riêng. Bạn Gia Linh ngắm ánh đèn nhấp nháy và muốn biết trong suốt T giây "
            "đầu tiên, có bao nhiêu giây ít nhất một đèn đang sáng và bao nhiêu giây cả hai đèn cùng tắt."
        ),
        "requirement": (
            "Hai bóng đèn cùng bắt đầu hoạt động từ giây thứ 1: đèn 1 sáng A1 giây rồi tắt B1 giây "
            "lặp lại; đèn 2 sáng A2 giây rồi tắt B2 giây lặp lại. Trong T giây đầu tiên, hãy tính số "
            "giây có ít nhất một đèn sáng và số giây cả hai đèn đều tắt."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương T. "
            "Dòng thứ hai chứa bốn số nguyên dương A1, B1, A2, B2 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng 1 in số giây có ít nhất một đèn sáng trong T giây đầu. "
            "Dòng 2 in số giây cả hai đèn cùng tắt trong T giây đầu."
        ),
        "constraints": "1 <= A1, B1, A2, B2 <= 200; 1 <= T <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A1, B1, A2, B2 <= 50; 1 <= T <= 10^5.",
            "Subtest 2 (60%): 1 <= A1, B1, A2, B2 <= 200; 1 <= T <= 10^12.",
        ],
        "examples": [
            {
                "input": "10\n2 2 1 2",
                "explanation": (
                    "Đèn 1 có chu kỳ 4 giây (sáng giây 1, 2, 5, 6, 9, 10), đèn 2 có chu kỳ 3 giây (sáng giây 1, 4, 7, 10). "
                    "Trong 10 giây đầu chỉ có giây 3 và giây 8 là cả hai cùng tắt, nên có 8 giây sáng và 2 giây tắt."
                ),
            },
            {
                "input": "12\n3 2 2 3",
                "explanation": (
                    "Cả hai đèn đều có chu kỳ 5 giây, trong đó 3 giây đầu mỗi chu kỳ có ít nhất một đèn sáng và 2 giây cuối cùng tắt. "
                    "Với 12 = 2 * 5 + 2 giây, số giây sáng là 2 * 3 + 2 = 8 và số giây cả hai tắt là 12 - 8 = 4."
                ),
            },
        ],
        "steps": [
            "Tính chu kỳ từng đèn p1 = A1 + B1, p2 = A2 + B2 và tìm bội chung nhỏ nhất L = BCNN(p1, p2) (tối đa 400 * 400 = 160 000).",
            "Chia T giây thành so_ck = T // L siêu chu kỳ trọn vẹn và du = T % L giây còn lại.",
            "Duyệt một siêu chu kỳ từ 0 đến L - 1 để đếm số giây có ít nhất một đèn sáng trong cả L giây và trong du giây đầu.",
            "Tính tổng số giây sáng tong_sang = so_ck * sang_ck + sang_du, số giây cùng tắt là T - tong_sang rồi in trên hai dòng.",
        ],
        "solution": (
            "# Dùng siêu chu kỳ L = BCNN(A1+B1, A2+B2) <= 160000 để tính cho T tới 10^12\n"
            "t = int(input())\n"
            "a1, b1, a2, b2 = map(int, input().split())\n"
            "p1 = a1 + b1\n"
            "p2 = a2 + b2\n"
            "u = p1\n"
            "v = p2\n"
            "while v != 0:\n"
            "    u, v = v, u % v\n"
            "sieu_ck = (p1 // u) * p2\n"
            "so_ck = t // sieu_ck\n"
            "du = t % sieu_ck\n"
            "sang_ck = 0\n"
            "sang_du = 0\n"
            "r1 = 0\n"
            "r2 = 0\n"
            "for s in range(sieu_ck):\n"
            "    if r1 < a1 or r2 < a2:\n"
            "        sang_ck += 1\n"
            "        if s < du:\n"
            "            sang_du += 1\n"
            "    r1 += 1\n"
            "    if r1 == p1:\n"
            "        r1 = 0\n"
            "    r2 += 1\n"
            "    if r2 == p2:\n"
            "        r2 = 0\n"
            "tong_sang = so_ck * sang_ck + sang_du\n"
            "tong_tat = t - tong_sang\n"
            "print(tong_sang)\n"
            "print(tong_tat)"
        ),
        "starterCode": (
            "t = int(input())\n"
            "a1, b1, a2, b2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10\n2 2 1 2", 1),
            ("12\n3 2 2 3", 1),
            ("1\n1 50 1 50", 1),
            ("100000\n17 23 19 31", 1),
            ("1000000\n100 100 50 150", 2),
            ("123456789\n73 128 89 112", 2),
            ("10000000000\n1 199 1 198", 2),
            ("500000000000\n199 200 200 200", 2),
            ("987654321012\n150 197 120 199", 2),
            ("1000000000000\n199 198 197 200", 2),
        ],
    },

    # =========================================================================
    # NHÓM 3: THỜI GIAN (TG046 .. TG052)
    # =========================================================================
    # 15. TG046
    {
        "id": "TG046",
        "title": "Quy đổi giây ra tuần, ngày, giờ, phút, giây",
        "filename": "DOIGIAYTUAN.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiếc đồng hồ đếm ngược đặt trước cổng Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê "
            "chỉ hiển thị tổng thời gian còn lại đến ngày hội Thể thao học đường bằng đúng S giây. "
            "Nhìn con số hàng trăm nghìn giây nhấp nháy liên tục, bạn Phương Anh thấy rất khó hình "
            "dung còn bao lâu nữa mới tới ngày khai mạc. Cô bé muốn đổi chính xác S giây đó sang "
            "số tuần, số ngày, số giờ, số phút và số giây lẻ để ghi lên bảng kế hoạch của lớp."
        ),
        "requirement": (
            "Cho số nguyên dương S là tổng số giây. Hãy quy đổi S thành 5 số nguyên lần lượt "
            "là số tuần, số ngày, số giờ, số phút và số giây còn dư (biết 1 tuần = 7 ngày, "
            "1 ngày = 24 giờ, 1 giờ = 60 phút, 1 phút = 60 giây)."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương S.",
        "outputDesc": "In ra 5 số nguyên cách nhau bởi dấu cách theo thứ tự: tuần, ngày, giờ, phút, giây.",
        "constraints": "1 <= S <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 10^4.",
            "Subtest 2 (60%): 1 <= S <= 10^6.",
        ],
        "examples": [
            {
                "input": "90061",
                "explanation": (
                    "Vì 1 tuần bằng 604 800 giây nên 90 061 giây có 0 tuần và tách được 1 ngày (86 400 giây), còn dư 3 661 giây. "
                    "Đổi tiếp 3 661 giây ta được 1 giờ, 1 phút và 1 giây nên kết quả là 0 1 1 1 1."
                ),
            },
            {
                "input": "700000",
                "explanation": (
                    "Lấy 700 000 trừ 1 tuần (604 800 giây) còn 95 200 giây, tiếp tục tách 1 ngày (86 400 giây) còn 8 800 giây. "
                    "Trong 8 800 giây có 2 giờ (7 200 giây), 26 phút (1 560 giây) và 40 giây lẻ nên đáp án là 1 1 2 26 40."
                ),
            },
        ],
        "steps": [
            "Xác định số giây của mỗi đơn vị: 1 tuần = 604 800 giây, 1 ngày = 86 400 giây, 1 giờ = 3 600 giây, 1 phút = 60 giây.",
            "Lần lượt chia nguyên S cho 604 800, 86 400, 3 600 và 60 để lấy tuần, ngày, giờ, phút; sau mỗi bước cập nhật S bằng phần dư.",
            "Phần dư cuối cùng là số giây lẻ; in 5 số nguyên cách nhau dấu cách.",
        ],
        "solution": (
            "# Lần lượt chia nguyên và lấy dư theo các mốc giây của tuần, ngày, giờ, phút\n"
            "s = int(input())\n"
            "tuan = s // 604800\n"
            "s %= 604800\n"
            "ngay = s // 86400\n"
            "s %= 86400\n"
            "gio = s // 3600\n"
            "s %= 3600\n"
            "phut = s // 60\n"
            "giay = s % 60\n"
            "print(tuan, ngay, gio, phut, giay)"
        ),
        "starterCode": (
            "s = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("59", 1),
            ("3661", 1),
            ("10000", 1),
            ("86400", 2),
            ("90061", 2),
            ("604800", 2),
            ("700000", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },
    # 16. TG047
    {
        "id": "TG047",
        "title": "Xác định buổi trong ngày theo giờ",
        "filename": "BUOITRONGNGAY.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong dự án nhà thông minh mini của câu lạc bộ STEM Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Hải Châu, bạn Hải Đăng lập trình một chiếc loa chào tự động theo khung giờ "
            "trong ngày. Quy ước của nhóm rất rõ ràng: từ 5 đến 10 giờ là buổi sáng (SANG), từ "
            "11 đến 13 giờ là buổi trưa (TRUA), từ 14 đến 17 giờ là buổi chiều (CHIEU), từ 18 "
            "đến 21 giờ là buổi tối (TOI), các giờ còn lại là buổi khuya (KHUYA). Hải Đăng cần "
            "xác định đúng nhãn buổi ứng với giờ H hiện tại."
        ),
        "requirement": (
            "Cho số nguyên H là giờ trong ngày theo định dạng 24 giờ (0 <= H <= 23). "
            "Hãy phân loại và in ra buổi tương ứng: SANG (5..10), TRUA (11..13), CHIEU (14..17), "
            "TOI (18..21) hoặc KHUYA (22..23 và 0..4)."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên H.",
        "outputDesc": "In ra một từ duy nhất trong năm chuỗi: SANG, TRUA, CHIEU, TOI hoặc KHUYA.",
        "constraints": "0 <= H <= 23.",
        "subtests": [
            "Subtest 1 (40%): 0 <= H <= 18.",
            "Subtest 2 (60%): 0 <= H <= 23.",
        ],
        "examples": [
            {
                "input": "8",
                "explanation": (
                    "Giờ H = 8 nằm trong khoảng từ 5 đến 10 giờ theo bảng quy ước. "
                    "Do đó loa chào sẽ hiển thị buổi SANG."
                ),
            },
            {
                "input": "23",
                "explanation": (
                    "Giờ H = 23 lớn hơn 21 và thuộc khung giờ muộn từ 22 đến 23 giờ. "
                    "Nhãn buổi tương ứng cần in ra là KHUYA."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên H biểu thị giờ hiện tại.",
            "Dùng cấu trúc rẽ nhánh if / elif / else kiểm tra lần lượt các khoảng 5 <= H <= 10, 11 <= H <= 13, 14 <= H <= 17 và 18 <= H <= 21.",
            "Với mỗi khoảng in nhãn tương ứng; trường hợp còn lại (0..4 hoặc 22..23) in KHUYA.",
        ],
        "solution": (
            "# Phân loại giờ H theo 5 khung buổi trong ngày bằng câu lệnh rẽ nhánh\n"
            "h = int(input())\n"
            "if 5 <= h <= 10:\n"
            "    print('SANG')\n"
            "elif 11 <= h <= 13:\n"
            "    print('TRUA')\n"
            "elif 14 <= h <= 17:\n"
            "    print('CHIEU')\n"
            "elif 18 <= h <= 21:\n"
            "    print('TOI')\n"
            "else:\n"
            "    print('KHUYA')"
        ),
        "starterCode": (
            "h = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4", 1),
            ("5", 1),
            ("12", 1),
            ("17", 1),
            ("0", 2),
            ("10", 2),
            ("13", 2),
            ("18", 2),
            ("21", 2),
            ("22", 2),
        ],
    },
    # 17. TG048
    {
        "id": "TG048",
        "title": "Đếm mốc thời gian có hai chữ số phút giống nhau",
        "filename": "PHUTKEP.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiếc đồng hồ điện tử treo ở hành lang Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê "
            "luôn hiện đầy đủ hai chữ số giờ và hai chữ số phút. Bạn Mỹ Duyên thích để ý những "
            "phút có hai chữ số giống hệt nhau là 00, 11, 22, 33, 44 và 55 mỗi khi ngồi ôn bài. "
            "Trong một khoảng thời gian cùng ngày bắt đầu từ mốc H1:M1 và kết thúc ở mốc H2:M2 "
            "(tính cả hai đầu mút), Mỹ Duyên muốn biết đồng hồ hiển thị bao nhiêu lần phút đẹp "
            "như thế."
        ),
        "requirement": (
            "Cho hai mốc thời gian trong cùng một ngày là H1:M1 và H2:M2 (không muộn hơn nhau). "
            "Hãy đếm số mốc phút nằm trong đoạn [H1:M1, H2:M2] có chỉ số phút thuộc tập "
            "{00, 11, 22, 33, 44, 55}."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên H1 và M1 cách nhau dấu cách. "
            "Dòng 2 chứa hai số nguyên H2 và M2 cách nhau dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số mốc phút đẹp xuất hiện trong khoảng đã cho.",
        "constraints": "0 <= H1, H2 <= 23; 0 <= M1, M2 <= 59; H1 * 60 + M1 <= H2 * 60 + M2.",
        "subtests": [
            "Subtest 1 (40%): 0 <= H1, H2 <= 23; H1 = H2; 0 <= M1 <= M2 <= 59.",
            "Subtest 2 (60%): 0 <= H1, H2 <= 23; 0 <= M1, M2 <= 59; H1 * 60 + M1 <= H2 * 60 + M2.",
        ],
        "examples": [
            {
                "input": "8 10\n9 25",
                "explanation": (
                    "Trong giờ 8 từ phút 10 trở đi có năm mốc đẹp là 08:11, 08:22, 08:33, 08:44 và 08:55. "
                    "Sang giờ 9 đến phút 25 có thêm ba mốc 09:00, 09:11 và 09:22 nên tổng cộng có 8 mốc."
                ),
            },
            {
                "input": "14 20\n14 55",
                "explanation": (
                    "Cả hai mốc đều thuộc 14 giờ nên chỉ cần xét các phút từ 20 đến 55. "
                    "Những số phút có hai chữ số giống nhau trong đoạn đó gồm 22, 33, 44 và 55, tức là 4 mốc."
                ),
            },
        ],
        "steps": [
            "Đổi hai mốc thời gian ra tổng số phút tính từ 00:00: t1 = H1 * 60 + M1 và t2 = H2 * 60 + M2.",
            "Duyệt từng phút t từ t1 đến t2 (một ngày chỉ có tối đa 1 440 phút nên vòng lặp chạy tức thì).",
            "Với mỗi t, lấy số phút trong giờ phut = t % 60; nếu phut chia hết cho 11 (tức 0, 11, 22, 33, 44 hoặc 55) thì tăng biến đếm.",
            "In ra giá trị biến đếm sau khi duyệt hết đoạn.",
        ],
        "solution": (
            "# Đổi mốc giờ ra phút từ 00:00 và kiểm tra các phút chia hết cho 11 (00, 11, 22, 33, 44, 55)\n"
            "h1, m1 = map(int, input().split())\n"
            "h2, m2 = map(int, input().split())\n"
            "t1 = h1 * 60 + m1\n"
            "t2 = h2 * 60 + m2\n"
            "dem = 0\n"
            "for t in range(t1, t2 + 1):\n"
            "    if (t % 60) % 11 == 0:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "h1, m1 = map(int, input().split())\n"
            "h2, m2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7 0\n7 59", 1),
            ("14 20\n14 55", 1),
            ("10 12\n10 21", 1),
            ("23 55\n23 55", 1),
            ("8 10\n9 25", 2),
            ("6 56\n7 10", 2),
            ("11 11\n15 44", 2),
            ("18 0\n21 33", 2),
            ("0 1\n23 58", 2),
            ("0 0\n23 59", 2),
        ],
    },
    # 18. TG049
    {
        "id": "TG049",
        "title": "Ngày Chủ Nhật đầu tiên và cuối cùng trong tháng",
        "filename": "CHUNHATTHANG.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Câu lạc bộ Cờ vua thiếu nhi ở phường An Hải mở lịch giao lưu vào mọi ngày Chủ Nhật "
            "trong tháng. Khi nhìn lên tờ lịch treo tường cho tháng M của năm Y, bạn Tấn Phát chỉ "
            "biết thứ W của ngày mùng 1 (quy ước 2 đến 7 là Thứ Hai đến Thứ Bảy, còn 8 là Chủ Nhật). "
            "Để lên lịch tập mở màn và lịch tổng kết tháng, Tấn Phát cần xác định chính xác ngày "
            "Chủ Nhật đầu tiên cùng ngày Chủ Nhật cuối cùng của tháng M năm Y."
        ),
        "requirement": (
            "Cho tháng M, năm Y và thứ W của ngày 1 tháng M năm Y (W thuộc 2..7 ứng với Thứ Hai..Thứ Bảy, "
            "W = 8 ứng với Chủ Nhật). Hãy tìm ngày Chủ Nhật đầu tiên và ngày Chủ Nhật cuối cùng của tháng đó."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương M, Y và W cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau dấu cách là ngày Chủ Nhật đầu tiên và ngày Chủ Nhật cuối cùng của tháng.",
        "constraints": "1 <= M <= 12; 1900 <= Y <= 2500; 2 <= W <= 8.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M <= 12; 2026 <= Y <= 2026; 2 <= W <= 8.",
            "Subtest 2 (60%): 1 <= M <= 12; 1900 <= Y <= 2500; 2 <= W <= 8.",
        ],
        "examples": [
            {
                "input": "5 2026 6",
                "explanation": (
                    "Tháng 5 năm 2026 có 31 ngày và mùng 1 rơi vào Thứ Sáu (W = 6), nên ngày Chủ Nhật đầu tiên là mùng 3. "
                    "Cộng tiếp các bội của 7 ta có các ngày Chủ Nhật 3, 10, 17, 24 và 31, vì vậy kết quả là 3 31."
                ),
            },
            {
                "input": "2 2024 5",
                "explanation": (
                    "Năm 2024 là năm nhuận nên tháng 2 có 29 ngày; mùng 1 là Thứ Năm (W = 5) thì mùng 4 là Chủ Nhật đầu tiên. "
                    "Các ngày Chủ Nhật kế tiếp là 11, 18 và 25 (thêm 7 thành 32 vượt quá 29) nên đáp án là 4 25."
                ),
            },
        ],
        "steps": [
            "Xác định số ngày của tháng M năm Y, lưu ý tháng 2 có 29 ngày nếu năm nhuận (chia hết cho 400, hoặc chia hết cho 4 nhưng không chia hết cho 100) và 28 ngày nếu năm thường.",
            "Tính ngày Chủ Nhật đầu tiên theo công thức dau = 1 + (8 - W) (nếu W = 8 thì dau = 1, nếu W = 2 thì dau = 7).",
            "Bắt đầu từ cuoi = dau, liên tục cộng 7 chừng nào cuoi + 7 <= so_ngay để tìm ngày Chủ Nhật cuối cùng.",
            "In ra cặp số dau và cuoi cách nhau một dấu cách.",
        ],
        "solution": (
            "# Tính số ngày của tháng M năm Y (xét năm nhuận), sau đó tìm Chủ Nhật đầu và cuối\n"
            "m, y, w = map(int, input().split())\n"
            "if m in (1, 3, 5, 7, 8, 10, 12):\n"
            "    so_ngay = 31\n"
            "elif m in (4, 6, 9, 11):\n"
            "    so_ngay = 30\n"
            "else:\n"
            "    if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):\n"
            "        so_ngay = 29\n"
            "    else:\n"
            "        so_ngay = 28\n"
            "dau = 1 + (8 - w)\n"
            "cuoi = dau\n"
            "while cuoi + 7 <= so_ngay:\n"
            "    cuoi += 7\n"
            "print(dau, cuoi)"
        ),
        "starterCode": (
            "m, y, w = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 2026 8", 1),
            ("3 2026 8", 1),
            ("5 2026 6", 1),
            ("8 2026 7", 1),
            ("2 2024 5", 2),
            ("2 1900 5", 2),
            ("2 2000 3", 2),
            ("7 2030 2", 2),
            ("1 2100 6", 2),
            ("12 2500 4", 2),
        ],
    },
    # 19. TG050
    {
        "id": "TG050",
        "title": "Đếm năm tròn thế kỷ không phải năm nhuận",
        "filename": "NAMTHEKY.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong giờ học Lịch sử và Địa lý tại Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, cô giáo "
            "giải thích về quy tắc lịch Gregory: những năm tròn thế kỷ chia hết cho 100 tưởng chừng "
            "đều là năm nhuận nhưng thực ra chỉ những năm chia hết cho 400 mới có ngày 29 tháng 2. "
            "Bạn Bảo Trâm rất hứng thú với ngoại lệ này và muốn đếm xem từ năm A đến năm B (tính cả "
            "hai mốc) có bao nhiêu năm tròn thế kỷ nhưng lại không phải năm nhuận."
        ),
        "requirement": (
            "Cho hai năm nguyên dương A và B (A <= B). Hãy đếm số lượng năm nằm trong đoạn [A, B] "
            "chia hết cho 100 nhưng không chia hết cho 400."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số năm tròn thế kỷ không nhuận trong đoạn [A, B].",
        "constraints": "1 <= A <= B <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= B <= 10^5.",
            "Subtest 2 (60%): 1 <= A <= B <= 10^9.",
        ],
        "examples": [
            {
                "input": "1800 2100",
                "explanation": (
                    "Các năm tròn thế kỷ từ 1800 đến 2100 gồm 1800, 1900, 2000 và 2100. "
                    "Trừ năm 2000 chia hết cho 400 là năm nhuận, còn lại 3 năm thỏa mãn là 1800, 1900 và 2100."
                ),
            },
            {
                "input": "1900 2300",
                "explanation": (
                    "Trong đoạn này có 5 bội của 100 là 1900, 2000, 2100, 2200, 2300 và chỉ duy nhất 2000 chia hết cho 400. "
                    "Do đó số năm tròn thế kỷ không nhuận bằng 5 - 1 = 4."
                ),
            },
        ],
        "steps": [
            "Đếm số bội của 100 trong đoạn [A, B] bằng công thức boi_100 = B // 100 - (A - 1) // 100.",
            "Đếm số bội của 400 trong đoạn [A, B] bằng công thức boi_400 = B // 400 - (A - 1) // 400.",
            "Mọi năm chia hết cho 400 đều chia hết cho 100 nên số năm thỏa yêu cầu chính là boi_100 - boi_400.",
        ],
        "solution": (
            "# Dùng công thức đếm bội trên đoạn [A, B]: số bội của 100 trừ đi số bội của 400\n"
            "a, b = map(int, input().split())\n"
            "truoc = a - 1\n"
            "boi_100 = b // 100 - truoc // 100\n"
            "boi_400 = b // 400 - truoc // 400\n"
            "print(boi_100 - boi_400)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 99", 1),
            ("100 400", 1),
            ("1800 2100", 1),
            ("1 100000", 1),
            ("1900 2300", 2),
            ("2000 2000", 2),
            ("1 1000000", 2),
            ("123456 9876543", 2),
            ("500000000 1000000000", 2),
            ("1 1000000000", 2),
        ],
    },
    # 20. TG051
    {
        "id": "TG051",
        "title": "Cộng K giây rất lớn vào đồng hồ 24 giờ",
        "filename": "CONGKGIAYLON.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong trạm quan trắc thời tiết học đường đặt trên sân thượng Trường Tiểu học "
            "Hòa Minh, phường Liên Chiểu, cảm biến tự động ghi lại thời điểm khởi động máy ở "
            "mốc H giờ M phút S giây. Thiết bị được lập trình chạy liên tục đúng K giây nữa rồi "
            "mới gửi gói dữ liệu tổng hợp về phòng Tin học. Vì K có thể lên đến hàng nghìn tỷ giây, "
            "bạn Quang Minh cần tính nhanh xem khi ấy đã trôi qua bao nhiêu ngày nguyên và đồng hồ "
            "24 giờ chỉ mấy giờ, mấy phút, mấy giây."
        ),
        "requirement": (
            "Cho thời điểm ban đầu gồm giờ H, phút M, giây S theo đồng hồ 24 giờ và số nguyên dương K. "
            "Sau khi cộng thêm K giây, hãy in ra 4 số nguyên: số ngày nguyên đã trôi qua kể từ 00:00:00 "
            "của ngày xuất phát, giờ mới, phút mới và giây mới."
        ),
        "inputDesc": (
            "Dòng 1 chứa ba số nguyên H, M, S cách nhau bởi dấu cách. "
            "Dòng 2 chứa số nguyên dương K."
        ),
        "outputDesc": "In ra 4 số nguyên cách nhau dấu cách: số ngày nguyên đã trôi qua, giờ mới, phút mới, giây mới.",
        "constraints": "0 <= H <= 23; 0 <= M, S <= 59; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 0 <= H <= 23; 0 <= M, S <= 59; 1 <= K <= 10^5.",
            "Subtest 2 (60%): 0 <= H <= 23; 0 <= M, S <= 59; 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "23 59 50\n30",
                "explanation": (
                    "Mốc 23:59:50 tương ứng 86 390 giây kể từ đầu ngày; cộng thêm 30 giây thành 86 420 giây. "
                    "Chia cho 86 400 giây một ngày ta được 1 ngày nguyên và dư 20 giây, tức 0 giờ 0 phút 20 giây."
                ),
            },
            {
                "input": "10 20 30\n100000",
                "explanation": (
                    "Đổi 10:20:30 được 37 230 giây, cộng thêm 100 000 giây thành 137 230 giây. "
                    "Tách ra 1 ngày (86 400 giây) còn dư 50 830 giây, tương ứng 14 giờ 7 phút 10 giây nên đáp án là 1 14 7 10."
                ),
            },
        ],
        "steps": [
            "Quy đổi thời điểm ban đầu ra giây rồi cộng thêm K: tong = H * 3600 + M * 60 + S + K.",
            "Tính số ngày nguyên đã qua ngay = tong // 86400 và số giây còn lại trong ngày mới du = tong % 86400.",
            "Tách du thành giờ mới du // 3600, phút mới (du % 3600) // 60 và giây mới du % 60.",
            "In 4 số ngay, gio, phut, giay trên cùng một dòng.",
        ],
        "solution": (
            "# Đổi toàn bộ sang giây rồi chia cho 86400 để tách ngày nguyên và giờ phút giây mới\n"
            "h, m, s = map(int, input().split())\n"
            "k = int(input())\n"
            "tong = h * 3600 + m * 60 + s + k\n"
            "ngay = tong // 86400\n"
            "du = tong % 86400\n"
            "gio = du // 3600\n"
            "phut = (du % 3600) // 60\n"
            "giay = du % 60\n"
            "print(ngay, gio, phut, giay)"
        ),
        "starterCode": (
            "h, m, s = map(int, input().split())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0 0 0\n1", 1),
            ("23 59 50\n30", 1),
            ("12 30 45\n54321", 1),
            ("10 20 30\n100000", 1),
            ("23 59 59\n864000", 2),
            ("0 0 0\n1000000000", 2),
            ("15 45 20\n9876543210", 2),
            ("8 15 0\n86400000000", 2),
            ("23 59 59\n999999999999", 2),
            ("12 0 0\n1000000000000", 2),
        ],
    },
    # 21. TG052
    {
        "id": "TG052",
        "title": "Đếm thời điểm giờ bằng phút qua nhiều ngày",
        "filename": "GIOPHUTBANG.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chiếc đồng hồ điện tử 24 giờ trên bàn học của bạn Anh Thư ở phường Cẩm Lệ có tính "
            "năng phát tiếng chuông nhỏ mỗi khi số giờ hiển thị trùng khít với số phút, chẳng hạn "
            "00:00, 01:01, ..., 23:23. Như vậy cứ mỗi ngày tròn đồng hồ lại reo đúng 24 lần. "
            "Từ khi bật tính năng này, chiếc đồng hồ đã chạy hết D ngày tròn và sang ngày tiếp "
            "theo nó tiếp tục chạy từ 00:00 đến đúng mốc H:M. Anh Thư muốn biết tổng số lần chuông "
            "đã reo."
        ),
        "requirement": (
            "Một đồng hồ 24 giờ ghi nhận thời điểm đẹp mỗi khi giờ bằng phút (00:00, 01:01, ..., 23:23). "
            "Tính tổng số thời điểm đẹp xuất hiện trong D ngày tròn cộng thêm khoảng từ 00:00 đến H:M "
            "(tính cả hai đầu) của ngày cuối cùng."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên không âm D, H và M cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng số thời điểm đẹp đã xuất hiện.",
        "constraints": "0 <= D <= 10^12; 0 <= H <= 23; 0 <= M <= 59.",
        "subtests": [
            "Subtest 1 (40%): 0 <= D <= 1 000; 0 <= H <= 23; 0 <= M <= 59.",
            "Subtest 2 (60%): 0 <= D <= 10^12; 0 <= H <= 23; 0 <= M <= 59.",
        ],
        "examples": [
            {
                "input": "1 5 10",
                "explanation": (
                    "Một ngày tròn có 24 thời điểm đẹp; ở ngày cuối từ 00:00 đến 05:10 có 6 mốc là 00:00, 01:01, 02:02, 03:03, 04:04 và 05:05. "
                    "Cộng hai phần lại ta thu được 24 + 6 = 30 thời điểm đẹp."
                ),
            },
            {
                "input": "2 10 5",
                "explanation": (
                    "Hai ngày tròn đóng góp 2 * 24 = 48 thời điểm đẹp. "
                    "Trong ngày cuối từ 00:00 đến 10:05 chưa kịp tới 10:10 nên chỉ có 10 mốc từ 00:00 đến 09:09, cho tổng 48 + 10 = 58."
                ),
            },
        ],
        "steps": [
            "Mỗi ngày tròn có đúng 24 thời điểm giờ bằng phút, nên D ngày tròn có D * 24 thời điểm.",
            "Trong ngày cuối từ 00:00 đến H:M, mọi giờ nhỏ hơn H đều đã đi qua mốc giờ bằng phút (cho H lần).",
            "Riêng tại giờ H, mốc H:H chỉ xuất hiện nếu M >= H (cộng thêm 1, ngược lại cộng 0).",
            "Cộng số lần của D ngày tròn với số lần trong ngày cuối và in kết quả.",
        ],
        "solution": (
            "# Mỗi ngày tròn có 24 mốc đẹp; ngày cuối có H mốc trước giờ H và thêm 1 nếu M >= H\n"
            "d, h, m = map(int, input().split())\n"
            "trong_ngay_cuoi = h\n"
            "if m >= h:\n"
            "    trong_ngay_cuoi += 1\n"
            "ket_qua = d * 24 + trong_ngay_cuoi\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "d, h, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0 0 0", 1),
            ("0 2 1", 1),
            ("1 5 10", 1),
            ("1000 23 23", 1),
            ("2 10 5", 2),
            ("1001 0 0", 2),
            ("100000 12 11", 2),
            ("987654321 23 59", 2),
            ("999999999999 20 19", 2),
            ("1000000000000 23 59", 2),
        ],
    },

    # =========================================================================
    # NHÓM 4: ĐẾM TỔ HỢP (DT046 .. DT052)
    # =========================================================================
    # 22. DT046
    {
        "id": "DT046",
        "title": "Chọn hai học sinh thuộc hai lớp khác nhau",
        "filename": "CHON2KHACLOP.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho hội thi Rung chuông vàng cấp trường tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Sơn Trà, cô tổng phụ trách cần chọn một đôi bạn dẫn chương trình gồm đúng hai "
            "học sinh đến từ hai lớp khác nhau trong khối 5. Biết rằng ba lớp 5A, 5B và 5C có sĩ "
            "số lần lượt là A, B và C bạn, tất cả đều sẵn sàng tham gia. Lớp trưởng Bảo Châu muốn "
            "đếm xem nhà trường có tất cả bao nhiêu cách lập cặp dẫn chương trình như vậy."
        ),
        "requirement": (
            "Có ba lớp với số học sinh lần lượt là A, B và C. Hãy đếm số cách chọn ra 2 học sinh "
            "sao cho hai bạn được chọn không thuộc cùng một lớp (không phân biệt thứ tự chọn)."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B và C cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số cách chọn 2 học sinh ở hai lớp khác nhau.",
        "constraints": "1 <= A, B, C <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 100.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^4.",
        ],
        "examples": [
            {
                "input": "2 3 4",
                "explanation": (
                    "Chọn 1 bạn lớp A và 1 bạn lớp B có 2 * 3 = 6 cách, lớp B và C có 3 * 4 = 12 cách, còn lớp C và A có 4 * 2 = 8 cách. "
                    "Cộng cả ba trường hợp rời nhau lại ta thu được 6 + 12 + 8 = 26 cách chọn."
                ),
            },
            {
                "input": "5 6 7",
                "explanation": (
                    "Số cặp lập từ ba cặp lớp tương ứng là 5 * 6 = 30, 6 * 7 = 42 và 7 * 5 = 35. "
                    "Cộng ba giá trị này lại cho kết quả 30 + 42 + 35 = 107 cách."
                ),
            },
        ],
        "steps": [
            "Chia các cặp hợp lệ thành ba trường hợp rời nhau theo hai lớp được chọn: (lớp 1 và lớp 2), (lớp 2 và lớp 3), (lớp 3 và lớp 1).",
            "Theo quy tắc nhân, số cách của từng trường hợp lần lượt là A * B, B * C và C * A.",
            "Theo quy tắc cộng, tính tổng A * B + B * C + C * A rồi in ra màn hình.",
        ],
        "solution": (
            "# Áp dụng quy tắc nhân và quy tắc cộng cho 3 cặp lớp khác nhau\n"
            "a, b, c = map(int, input().split())\n"
            "so_cach = a * b + b * c + c * a\n"
            "print(so_cach)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1 1", 1),
            ("2 3 4", 1),
            ("10 20 30", 1),
            ("100 100 100", 1),
            ("101 200 300", 2),
            ("500 600 700", 2),
            ("1234 2345 3456", 2),
            ("5000 8000 9000", 2),
            ("9999 9998 9997", 2),
            ("10000 10000 10000", 2),
        ],
    },
    # 23. DT047
    {
        "id": "DT047",
        "title": "Đếm số ba chữ số có hàng trăm vượt tổng hai chữ số sau",
        "filename": "SO3CSTONG.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Phòng đọc sách Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê gắn nhãn đánh số "
            "cho các đầu sách thiếu nhi bắt đầu từ mã 100 đến mã N. Bạn Ngọc Ánh tình cờ "
            "thấy những mã sách có chữ số đầu tiên lớn hơn hẳn tổng của hai chữ số còn lại "
            "trông rất dễ nhớ, ví dụ mã 201 vì 2 lớn hơn 0 + 1. Cô bé muốn đếm nhanh xem trên "
            "giá sách từ mã 100 đến mã N có tất cả bao nhiêu mã sách đặc biệt như thế."
        ),
        "requirement": (
            "Cho số nguyên N có ba chữ số (100 <= N <= 999). Hãy đếm số lượng số nguyên từ 100 "
            "đến N mà chữ số hàng trăm lớn hơn chặt tổng chữ số hàng chục và chữ số hàng đơn vị."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên N.",
        "outputDesc": "In ra số lượng số nguyên thỏa mãn yêu cầu trong đoạn từ 100 đến N.",
        "constraints": "100 <= N <= 999.",
        "subtests": [
            "Subtest 1 (40%): 100 <= N <= 300.",
            "Subtest 2 (60%): 100 <= N <= 999.",
        ],
        "examples": [
            {
                "input": "105",
                "explanation": (
                    "Xét các số từ 100 đến 105, số 100 có hàng trăm là 1 lớn hơn 0 + 0 = 0 nên hợp lệ. "
                    "Các số 101 đến 105 đều có tổng hai chữ số cuối từ 1 trở lên nên chỉ có đúng 1 số thỏa mãn."
                ),
            },
            {
                "input": "215",
                "explanation": (
                    "Trong nhóm hàng trăm bằng 1 chỉ có 100 thỏa mãn, còn trong nhóm hàng trăm bằng 2 từ 200 đến 215 có 200, 201 và 210. "
                    "Đếm tất cả các số hợp lệ ta có 1 + 3 = 4 số."
                ),
            },
        ],
        "steps": [
            "Khởi tạo biến đếm dem = 0 và duyệt lần lượt từng số x từ 100 đến N.",
            "Tách ba chữ số của x: tram = x // 100, chuc = (x // 10) % 10 và don_vi = x % 10.",
            "Nếu tram > chuc + don_vi thì tăng dem lên 1; kết thúc vòng lặp in ra dem.",
        ],
        "solution": (
            "# Duyệt mọi số có 3 chữ số từ 100 đến N và kiểm tra hàng trăm > hàng chục + hàng đơn vị\n"
            "n = int(input())\n"
            "dem = 0\n"
            "for x in range(100, n + 1):\n"
            "    tram = x // 100\n"
            "    chuc = (x // 10) % 10\n"
            "    don_vi = x % 10\n"
            "    if tram > chuc + don_vi:\n"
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
            ("215", 1),
            ("300", 1),
            ("301", 2),
            ("450", 2),
            ("600", 2),
            ("789", 2),
            ("950", 2),
            ("999", 2),
        ],
    },
    # 24. DT048
    {
        "id": "DT048",
        "title": "Đếm bộ ba nghiệm nguyên dương của phương trình hệ số 1, 2, 3",
        "filename": "NGHIEM123.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại hội chợ sách gây quỹ ủng hộ bạn nghèo ở Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "gian hàng đổi phiếu có ba loại móc khóa trị giá 1 điểm, 2 điểm và 3 điểm. Bạn Gia Kiệt "
            "tích lũy được đúng N điểm thưởng và muốn tiêu hết sạch số điểm ấy sao cho mỗi loại "
            "móc khóa đều mua ít nhất một chiếc làm kỷ niệm. Gia Kiệt băn khoăn không biết có tất "
            "cả bao nhiêu cách chọn số lượng (x, y, z) cho ba loại móc khóa thỏa mãn điều kiện đó."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm số bộ ba số nguyên dương (x, y, z) (với x >= 1, y >= 1, "
            "z >= 1) thỏa mãn phương trình x + 2 * y + 3 * z = N."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số bộ ba nghiệm nguyên dương (x, y, z) thỏa mãn phương trình.",
        "constraints": "6 <= N <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 6 <= N <= 50.",
            "Subtest 2 (60%): 6 <= N <= 1 000.",
        ],
        "examples": [
            {
                "input": "9",
                "explanation": (
                    "Với z = 1 ta có x + 2y = 6 nên chọn được (4, 1, 1) và (2, 2, 1). "
                    "Với z = 2 ta có x + 2y = 3 nên chỉ có thêm (1, 1, 2), tổng cộng là 3 bộ nghiệm."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Lần lượt thử z = 1, 2, 3 thì phần còn lại x + 2y bằng 9, 6 và 3. "
                    "Số giá trị y nguyên dương tương ứng là 4, 2 và 1 nên tổng số bộ nghiệm là 4 + 2 + 1 = 7."
                ),
            },
        ],
        "steps": [
            "Vì x >= 1 và y >= 1 nên 3 * z <= N - 3, tức z chạy từ 1 đến (N - 3) // 3.",
            "Với mỗi giá trị z cố định, đặt con_lai = N - 3 * z; khi đó x = con_lai - 2 * y >= 1 tương đương 2 * y <= con_lai - 1.",
            "Do vậy số cách chọn y nguyên dương ứng với z đó đúng bằng (con_lai - 1) // 2.",
            "Cộng dồn số cách chọn qua mọi z rồi in tổng thu được.",
        ],
        "solution": (
            "# Cố định z nguyên dương rồi tính trực tiếp số giá trị y nguyên dương sao cho x = N - 3*z - 2*y >= 1\n"
            "n = int(input())\n"
            "dem = 0\n"
            "max_z = (n - 3) // 3\n"
            "for z in range(1, max_z + 1):\n"
            "    con_lai = n - 3 * z\n"
            "    dem += (con_lai - 1) // 2\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6", 1),
            ("9", 1),
            ("25", 1),
            ("50", 1),
            ("51", 2),
            ("100", 2),
            ("250", 2),
            ("500", 2),
            ("888", 2),
            ("1000", 2),
        ],
    },
    # 25. DT049
    {
        "id": "DT049",
        "title": "Đếm cách lát hành lang bằng gạch 1x2 và 2x2",
        "filename": "LATGACH2N.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong đợt chỉnh trang khuôn viên Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "nhà trường lát mới một lối đi hẹp rộng 2 ô và dài N ô dẫn ra khu vườn sinh học. "
            "Các bác thợ sử dụng hai loại gạch men: gạch chữ nhật kích thước 1 x 2 (có thể xoay dọc "
            "hoặc đặt ngang) và gạch hình vuông kích thước 2 x 2. Bạn Đức Anh quan sát cách lát và "
            "muốn đếm xem có tất cả bao nhiêu cách phủ kín lối đi đó, lấy số dư khi chia cho 10^9 + 7."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm số cách lát kín bảng kích thước 2 x N bằng các viên gạch "
            "1 x 2 (đặt ngang hoặc dọc) và gạch 2 x 2 (hai cách khác vị trí hoặc loại gạch được tính "
            "là khác nhau). In kết quả chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra số cách lát hành lang 2 x N sau khi chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Với hành lang 2 x 1 có 1 cách lát và với 2 x 2 có 3 cách (hai viên dọc, hai viên ngang, hoặc một viên 2 x 2). "
                    "Sang 2 x 3, xét cột cuối cùng ta thu được 3 + 2 * 1 = 5 cách lát."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Cột thứ 4 có thể kết thúc bằng 1 viên dọc (5 cách) hoặc kết hợp với cột 3 bằng cặp gạch ngang (3 cách) hay gạch vuông 2 x 2 (3 cách). "
                    "Tổng số cách lát hành lang 2 x 4 là 5 + 2 * 3 = 11."
                ),
            },
        ],
        "steps": [
            "Gọi dp[i] là số cách lát hành lang 2 x i; dễ thấy dp[1] = 1 và dp[2] = 3.",
            "Để lát hành lang 2 x i (i >= 3), ta đặt 1 viên 1 x 2 dọc ở cột cuối (có dp[i - 1] cách), hoặc phủ hai cột cuối bằng 2 viên 1 x 2 ngang hay 1 viên 2 x 2 vuông (mỗi kiểu có dp[i - 2] cách).",
            "Suy ra công thức truy hồi dp[i] = (dp[i - 1] + 2 * dp[i - 2]) % (10^9 + 7).",
            "Chỉ cần giữ hai biến f1, f2 và lặp từ 3 đến N để tính kết quả trong O(N).",
        ],
        "solution": (
            "# Quy hoạch động với công thức truy hồi dp[i] = (dp[i-1] + 2 * dp[i-2]) % MOD\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "if n == 1:\n"
            "    print(1)\n"
            "elif n == 2:\n"
            "    print(3)\n"
            "else:\n"
            "    f1 = 1\n"
            "    f2 = 3\n"
            "    for i in range(3, n + 1):\n"
            "        f3 = (f2 + 2 * f1) % mod\n"
            "        f1 = f2\n"
            "        f2 = f3\n"
            "    print(f2)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("4", 1),
            ("20", 1),
            ("21", 2),
            ("50", 2),
            ("1000", 2),
            ("10000", 2),
            ("50000", 2),
            ("100000", 2),
        ],
    },
    # 26. DT050
    {
        "id": "DT050",
        "title": "Đếm cặp số có hiệu chia hết cho K",
        "filename": "CAPHIEUCHIAK.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên đường chạy công viên 29 Tháng 3 thuộc phường Thanh Khê, ban tổ chức giải việt dã "
            "thiếu nhi cắm N cột mốc được đánh số thứ tự từ 1 đến N cách đều nhau. Trong phần thi "
            "đo sức bền theo trạm, một đoạn chạy hợp lệ nối từ cột mốc i đến cột mốc j (i < j) sao "
            "cho khoảng cách hiệu số j - i là một bội số nguyên dương của K. Bạn Trung Kiên muốn "
            "tính tổng số cặp cột mốc (i, j) hợp lệ trên toàn tuyến đường khi N rất lớn."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K (K <= N). Hãy đếm số cặp số nguyên (i, j) thỏa mãn "
            "1 <= i < j <= N sao cho j - i chia hết cho K."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số cặp (i, j) thỏa mãn điều kiện.",
        "constraints": "1 <= K <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 2 000.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "7 3",
                "explanation": (
                    "Hiệu j - i có thể bằng 3 tạo ra 4 cặp là (1, 4), (2, 5), (3, 6), (4, 7) hoặc bằng 6 tạo ra 1 cặp là (1, 7). "
                    "Tổng cộng có 4 + 1 = 5 cặp số thỏa mãn."
                ),
            },
            {
                "input": "10 4",
                "explanation": (
                    "Với hiệu bằng 4 ta có 10 - 4 = 6 cặp và với hiệu bằng 8 ta có 10 - 8 = 2 cặp. "
                    "Không còn bội nào của 4 nhỏ hơn 10 nên tổng số cặp là 6 + 2 = 8."
                ),
            },
        ],
        "steps": [
            "Mọi hiệu hợp lệ có dạng j - i = t * K với t chạy từ 1 đến q = (N - 1) // K.",
            "Với mỗi giá trị t cố định, chỉ số i có thể nhận từ 1 đến N - t * K nên có đúng N - t * K cặp tương ứng.",
            "Lấy tổng (N - t * K) khi t chạy từ 1 đến q ta thu được công thức O(1): q * N - K * q * (q + 1) // 2.",
            "Tính theo công thức trên và in kết quả.",
        ],
        "solution": (
            "# Đếm theo từng khoảng cách t * K (1 <= t <= (N - 1) // K): mỗi mức t có đúng N - t * K cặp\n"
            "n, k = map(int, input().split())\n"
            "so_buoc = (n - 1) // k\n"
            "tong_buoc = k * so_buoc * (so_buoc + 1) // 2\n"
            "ket_qua = so_buoc * n - tong_buoc\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 5", 1),
            ("7 3", 1),
            ("10 4", 1),
            ("2000 7", 1),
            ("10000 100", 2),
            ("100000 1", 2),
            ("1234567 89", 2),
            ("100000000 1000", 2),
            ("999999999 123456", 2),
            ("1000000000 3", 2),
        ],
    },
    # 27. DT051
    {
        "id": "DT051",
        "title": "Đếm chuỗi nhị phân không có ba số 1 liền nhau",
        "filename": "NHIPHAN3SO1.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đội câu lạc bộ Robotics của Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê thiết kế bộ "
            "mã truyền tín hiệu gồm N xung liên tiếp, mỗi xung mang giá trị 0 hoặc 1. Để mạch "
            "cảm biến không bị quá tải nhiệt, quy ước kỹ thuật cấm xuất hiện ba xung 1 đứng liền "
            "kề nhau trong toàn bộ chuỗi. Bạn Hoàng Nam phụ trách kiểm thử muốn biết có tất cả "
            "bao nhiêu chuỗi tín hiệu nhị phân hợp lệ có độ dài N, chia lấy dư cho 10^9 + 7."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm số chuỗi nhị phân (chỉ gồm hai ký tự 0 và 1) có độ dài N "
            "sao cho không chứa ba ký tự 1 đứng liên tiếp (111). In kết quả chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra số chuỗi nhị phân hợp lệ độ dài N sau khi chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 25.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Với độ dài 3 có tất cả 2^3 = 8 chuỗi nhị phân từ 000 đến 111. "
                    "Chỉ có đúng chuỗi 111 vi phạm quy ước nên còn lại 8 - 1 = 7 chuỗi hợp lệ."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Trong 16 chuỗi nhị phân độ dài 4, những chuỗi chứa 111 gồm 0111, 1110 và 1111 (3 chuỗi). "
                    "Loại bỏ 3 chuỗi này ta thu được 16 - 3 = 13 chuỗi hợp lệ."
                ),
            },
        ],
        "steps": [
            "Phân loại các chuỗi hợp lệ độ dài i theo số ký tự 1 liên tiếp ở cuối: kết thúc bởi 0 (c0), bởi đúng một số 1 (c1), và bởi đúng hai số 1 (c2).",
            "Khi thêm 1 ký tự mới, ta có chuyển trạng thái: c0_moi = c0 + c1 + c2, c1_moi = c0 và c2_moi = c1, biểu diễn bằng ma trận 3 x 3.",
            "Bắt đầu từ độ dài 1 với bộ trạng thái (1, 1, 0), dùng lũy thừa nhanh ma trận để tính M^(N - 1) trong O(log N) theo modulo 10^9 + 7.",
            "Nhân ma trận kết quả với vectơ (1, 1, 0) rồi cộng ba thành phần lại theo modulo 10^9 + 7 và in ra.",
        ],
        "solution": (
            "# Dùng lũy thừa nhanh ma trận 3x3 cho 3 trạng thái kết thúc (0, 1, 11) theo modulo 10^9 + 7\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "res = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]\n"
            "base = [[1, 1, 1], [1, 0, 0], [0, 1, 0]]\n"
            "e = n - 1\n"
            "while e > 0:\n"
            "    if e % 2 == 1:\n"
            "        tam = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]\n"
            "        for i in range(3):\n"
            "            for j in range(3):\n"
            "                s = 0\n"
            "                for k in range(3):\n"
            "                    s += res[i][k] * base[k][j]\n"
            "                tam[i][j] = s % mod\n"
            "        res = tam\n"
            "    tam = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]\n"
            "    for i in range(3):\n"
            "        for j in range(3):\n"
            "            s = 0\n"
            "            for k in range(3):\n"
            "                s += base[i][k] * base[k][j]\n"
            "            tam[i][j] = s % mod\n"
            "    base = tam\n"
            "    e //= 2\n"
            "c0 = (res[0][0] + res[0][1]) % mod\n"
            "c1 = (res[1][0] + res[1][1]) % mod\n"
            "c2 = (res[2][0] + res[2][1]) % mod\n"
            "print((c0 + c1 + c2) % mod)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("4", 1),
            ("25", 1),
            ("26", 2),
            ("100", 2),
            ("1000000", 2),
            ("1000000000", 2),
            ("123456789012345", 2),
            ("1000000000000000", 2),
        ],
    },
    # 28. DT052
    {
        "id": "DT052",
        "title": "Chia kẹo giống nhau cho bốn bạn với mức tối thiểu",
        "filename": "CHIAKEO4BAN.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sau buổi liên hoan tổng kết học kỳ tại Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "cô chủ nhiệm còn lại đúng N viên kẹo trái cây giống hệt nhau để thưởng cho tổ trực "
            "nhật xuất sắc gồm bốn bạn An, Bình, Chi và Dũng. Nhằm bảo đảm công bằng, mỗi bạn "
            "đều phải được nhận ít nhất K viên kẹo, phần còn lại có thể chia tùy ý. Bạn An tò mò "
            "tính thử xem cô giáo có tất cả bao nhiêu phương án chia hết N viên kẹo ấy cho cả bốn bạn."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K (với N >= 4 * K). Hãy đếm số cách chia hết N viên kẹo "
            "giống nhau cho 4 bạn khác nhau sao cho mỗi bạn nhận được ít nhất K viên kẹo."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số cách chia kẹo thỏa mãn điều kiện.",
        "constraints": "1 <= K <= 10^6; 4 * K <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 25; 4 * K <= N <= 100.",
            "Subtest 2 (60%): 1 <= K <= 10^6; 4 * K <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 1",
                "explanation": (
                    "Phát trước cho mỗi bạn 1 viên kẹo thì còn dư M = 6 - 4 = 2 viên để chia tự do cho 4 bạn. "
                    "Có 4 cách đưa cả 2 viên cho cùng một bạn và 6 cách đưa cho hai bạn khác nhau, tổng cộng 10 cách."
                ),
            },
            {
                "input": "11 2",
                "explanation": (
                    "Sau khi chia sẵn 4 * 2 = 8 viên kẹo cho bốn bạn, còn lại M = 3 viên kẹo chia tùy ý. "
                    "Áp dụng công thức chia kẹo Euler ta có (3 + 3) * (3 + 2) * (3 + 1) // 6 = 20 cách."
                ),
            },
        ],
        "steps": [
            "Phát trước K viên kẹo cho mỗi bạn trong 4 bạn, số viên kẹo còn dư là M = N - 4 * K.",
            "Bài toán trở về đếm số nghiệm nguyên không âm của phương trình x1 + x2 + x3 + x4 = M.",
            "Theo bài toán chia kẹo Euler (chọn 3 vách ngăn trong M + 3 vị trí), số cách là C(M + 3, 3) = (M + 3) * (M + 2) * (M + 1) // 6.",
            "Tính trực tiếp công thức trên trong O(1) và in kết quả.",
        ],
        "solution": (
            "# Phát sẵn mỗi bạn K viên, phần dư M = N - 4*K chia tự do cho 4 bạn có C(M+3, 3) cách\n"
            "n, k = map(int, input().split())\n"
            "du = n - 4 * k\n"
            "tich = 1\n"
            "for them in (1, 2, 3):\n"
            "    tich *= du + them\n"
            "print(tich // 6)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 1", 1),
            ("6 1", 1),
            ("11 2", 1),
            ("100 20", 1),
            ("104 25", 2),
            ("1000 100", 2),
            ("50000 5000", 2),
            ("1000000 100000", 2),
            ("500000000 1000000", 2),
            ("1000000000 1", 2),
        ],
    },
]
