# -*- coding: utf-8 -*-
"""
Đợt 14c: 28 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A1 (Python)
Bổ sung đủ 7 bài mới cho mỗi dạng trong 4 dạng cuối:
- luoi-hinh (LH081..LH087)
- mo-phong  (MP081..MP087)
- thuc-te   (TT081..TT087)
- toi-uu    (TU081..TU087)
"""

PROBLEMS = [
    # ==================== NHÓM LUOI-HINH (7 BÀI) ====================

    # 1. LH081
    {
        "id": "LH081",
        "title": "Chênh lệch tổng giữa hàng lẻ và hàng chẵn",
        "filename": "HIEUHANGCHANLE.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu, học sinh lớp năm tại phường Hải Châu cùng thầy "
            "phụ trách vườn sinh học kiểm kê số chậu cây đặt trên giàn sắt "
            "ngoài hành lang. Giàn cây có M tầng đánh số từ 1 đến M, mỗi tầng "
            "chia thành N ô vuông ghi rõ số bầu đất hiện có. Nhóm chăm sóc "
            "phân công hai tổ tưới xen kẽ: tổ một lo các tầng mang số lẻ, tổ "
            "hai lo các tầng mang số chẵn. Bạn Khánh An cần tính độ chênh "
            "lệch số bầu đất giữa hai tổ để chia bình tưới hợp lý."
        ),
        "requirement": (
            "Cho bảng số nguyên dương kích thước M x N gồm M hàng (đánh số từ "
            "1 đến M) và N cột. Tính giá trị tuyệt đối của hiệu giữa tổng các "
            "phần tử nằm ở các hàng lẻ (1, 3, 5, ...) và tổng các phần tử nằm "
            "ở các hàng chẵn (2, 4, 6, ...)."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng ghi N số nguyên dương là các phần tử "
            "của từng hàng trong bảng."
        ),
        "outputDesc": (
            "In ra một số nguyên không âm duy nhất là giá trị tuyệt đối của "
            "hiệu tổng các hàng lẻ và tổng các hàng chẵn."
        ),
        "constraints": "2 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 10; 1 <= a_ij <= 10^4.",
            "Subtest 2 (60%): 2 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 3\n2 4 1\n5 3 2\n6 1 3",
                "explanation": (
                    "Hàng 1 có tổng 2 + 4 + 1 = 7 và hàng 3 có tổng 6 + 1 + 3 = 10, "
                    "nên tổng các hàng lẻ bằng 17. Hàng chẵn duy nhất là hàng 2 có "
                    "tổng 5 + 3 + 2 = 10. Giá trị tuyệt đối của hiệu hai tổng là "
                    "|17 - 10| = 7."
                ),
            },
            {
                "input": "4 2\n3 5\n8 9\n2 4\n7 6",
                "explanation": (
                    "Tổng các hàng lẻ (hàng 1 và hàng 3) bằng (3 + 5) + (2 + 4) = 14. "
                    "Tổng các hàng chẵn (hàng 2 và hàng 4) bằng (8 + 9) + (7 + 6) = 30. "
                    "Chênh lệch giữa hai nhóm hàng là |14 - 30| = 16."
                ),
            },
        ],
        "steps": [
            "Đọc hai kích thước M, N ở dòng đầu tiên và khởi tạo hai biến tong_le = 0, tong_chan = 0.",
            "Duyệt chỉ số hàng i từ 1 đến M, đọc dòng gồm N số nguyên của hàng hiện tại và tính tổng hàng đó.",
            "Nếu i lẻ thì cộng tổng hàng vào tong_le, ngược lại cộng vào tong_chan.",
            "Sau khi duyệt hết M hàng, in ra giá trị abs(tong_le - tong_chan).",
        ],
        "solution": (
            "# Cộng dồn tổng các hàng mang chỉ số lẻ và các hàng mang chỉ số chẵn\n"
            "m, n = map(int, input().split())\n"
            "tong_le = 0\n"
            "tong_chan = 0\n"
            "for hang in range(1, m + 1):\n"
            "    dong = list(map(int, input().split()))\n"
            "    tong_hang = 0\n"
            "    for x in dong:\n"
            "        tong_hang += x\n"
            "    if hang % 2 == 1:\n"
            "        tong_le += tong_hang\n"
            "    else:\n"
            "        tong_chan += tong_hang\n"
            "print(abs(tong_le - tong_chan))"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for i in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 3\n2 4 1\n5 3 2\n6 1 3", 1),
            ("4 2\n3 5\n8 9\n2 4\n7 6", 1),
            ("2 5\n10 20 30 40 50\n15 25 35 45 55", 1),
            (
                "8 9\n" + "\n".join(
                    " ".join(str(10 + (r * 17 + c * 13) % 90) for c in range(9))
                    for r in range(8)
                ),
                1,
            ),
            (
                "20 25\n" + "\n".join(
                    " ".join(str(100 + (r * 31 + c * 19) % 500) for c in range(25))
                    for r in range(20)
                ),
                2,
            ),
            (
                "31 30\n" + "\n".join(
                    " ".join(str(500 + (r * 43 + c * 29) % 2000) for c in range(30))
                    for r in range(31)
                ),
                2,
            ),
            (
                "40 40\n" + "\n".join(
                    " ".join(str(9999 if r % 2 == 0 else 1) for c in range(40))
                    for r in range(40)
                ),
                2,
            ),
            (
                "50 45\n" + "\n".join(
                    " ".join(str(1 + (r * 97 + c * 53) % 10000) for c in range(45))
                    for r in range(50)
                ),
                2,
            ),
            (
                "60 50\n" + "\n".join(
                    " ".join(str(3000 + (r * 71 + c * 83) % 7000) for c in range(50))
                    for r in range(60)
                ),
                2,
            ),
            (
                "75 60\n" + "\n".join(
                    " ".join(str(1 + (r * 131 + c * 107) % 9999) for c in range(60))
                    for r in range(75)
                ),
                2,
            ),
        ],
    },

    # 2. LH082
    {
        "id": "LH082",
        "title": "Đặt đĩa tròn lọt khung chữ nhật",
        "filename": "TRONTRONGHCN.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy, câu lạc bộ thủ công mỹ nghệ ở phường Thanh Khê tổ "
            "chức làm đồng hồ treo tường tái chế từ bìa cứng để trưng bày trong "
            "ngày hội sách. Mỗi nhóm đã cắt sẵn một mặt đồng hồ hình tròn có "
            "bán kính R mi-li-mét và chọn một hộp trưng bày hình chữ nhật rộng "
            "A mi-li-mét, dài B mi-li-mét. Mặt đồng hồ chỉ đóng gói gọn gàng "
            "khi đặt phẳng nằm lọt hoàn toàn bên trong lòng hộp, cho phép mép "
            "tròn chạm vừa khít thành hộp. Bạn Thảo Nhi kiểm tra nhanh giúp "
            "từng nhóm xem chiếc hộp có đủ rộng hay không."
        ),
        "requirement": (
            "Cho hình tròn có bán kính R và khung hình chữ nhật kích thước A x B. "
            "Kiểm tra xem hình tròn có thể đặt lọt hoàn toàn vào bên trong khung "
            "hình chữ nhật (được phép chạm cạnh khung) hay không; in YES nếu đặt "
            "lọt, ngược lại in NO."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi ba số nguyên dương R, A và B cách nhau bởi "
            "dấu cách."
        ),
        "outputDesc": (
            "In ra YES nếu hình tròn đặt lọt hoàn toàn trong khung chữ nhật, "
            "ngược lại in ra NO."
        ),
        "constraints": "1 <= R, A, B <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= R, A, B <= 100.",
            "Subtest 2 (60%): 1 <= R, A, B <= 10^5.",
        ],
        "examples": [
            {
                "input": "5 10 14",
                "explanation": (
                    "Hình tròn bán kính 5 có đường kính bằng 2 * 5 = 10. Cả hai "
                    "kích thước của khung là 10 và 14 đều lớn hơn hoặc bằng 10 nên "
                    "đặt lọt hoàn toàn và kết quả là YES."
                ),
            },
            {
                "input": "6 15 11",
                "explanation": (
                    "Đường kính của hình tròn là 2 * 6 = 12, vượt quá cạnh ngắn "
                    "hơn của khung chữ nhật có độ dài 11. Vì vậy mặt tròn không "
                    "thể nằm lọt trong khung nên in NO."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương R, A, B trên cùng một dòng.",
            "Tính đường kính của hình tròn bằng công thức duong_kinh = 2 * R.",
            "So sánh đồng thời duong_kinh <= A và duong_kinh <= B; nếu cả hai điều kiện đều đúng thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Hình tròn đặt lọt khung chữ nhật khi đường kính không vượt quá cả hai cạnh\n"
            "r, a, b = map(int, input().split())\n"
            "duong_kinh = 2 * r\n"
            "if duong_kinh <= a and duong_kinh <= b:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "r, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 10 14", 1),
            ("6 15 11", 1),
            ("1 2 2", 1),
            ("49 98 100", 1),
            ("500 999 2000", 2),
            ("1234 2468 5000", 2),
            ("25000 50000 50000", 2),
            ("25001 50000 60000", 2),
            ("49999 99998 100000", 2),
            ("50000 100000 99999", 2),
        ],
    },

    # 3. LH083
    {
        "id": "LH083",
        "title": "Hình vuông toàn số 1 lớn nhất trên lưới",
        "filename": "HINHVUONG1MAX.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi thiết kế sân chơi thiếu nhi mới tại phường Sơn Trà, cô "
            "giáo mỹ thuật trải bản đồ ô vuông kích thước M hàng, N cột mô tả "
            "mặt bằng bãi đất. Mỗi ô ghi ký tự '1' nếu nền đất bằng phẳng và "
            "ghi '0' nếu vướng gốc cây hoặc hố thoát nước. Ban tổ chức dự "
            "định đặt một nhà phao đáy hình vuông diện tích lớn nhất có thể, "
            "nằm trọn trên các ô đất bằng phẳng. Bạn Gia Huy cần xác định "
            "diện tích tối đa của khu vực lắp đặt này."
        ),
        "requirement": (
            "Cho lưới nhị phân kích thước M x N gồm các ký tự '0' và '1' (luôn "
            "có ít nhất một ô '1'). Tìm diện tích (tổng số ô) của hình vuông "
            "con lớn nhất nằm trong lưới mà mọi ô thuộc hình vuông đều là '1'."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng là một xâu độ dài N chỉ gồm hai ký tự "
            "'0' và '1'."
        ),
        "outputDesc": (
            "In ra một số nguyên dương là diện tích (số ô) của hình vuông con "
            "toàn '1' lớn nhất."
        ),
        "constraints": "2 <= M, N <= 200; lưới chỉ gồm ký tự '0' và '1', có ít nhất một ô '1'.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 10.",
            "Subtest 2 (60%): 2 <= M, N <= 200.",
        ],
        "examples": [
            {
                "input": "4 5\n10100\n10111\n11111\n10010",
                "explanation": (
                    "Từ hàng 2 đến hàng 3 và cột 3 đến cột 4 (hoặc cột 4 đến cột 5) "
                    "tạo thành hình vuông cạnh 2 gồm toàn ký tự '1'. Không tồn tại "
                    "hình vuông cạnh 3 nào toàn '1', nên diện tích lớn nhất là 2 * 2 = 4."
                ),
            },
            {
                "input": "4 4\n0111\n1111\n0111\n1101",
                "explanation": (
                    "Các ô thuộc ba hàng đầu và ba cột cuối ghép thành hình vuông "
                    "cạnh 3 toàn ký tự '1'. Hình vuông kích thước 4 x 4 có chứa ô "
                    "'0', do đó diện tích lớn nhất đạt 3 * 3 = 9."
                ),
            },
        ],
        "steps": [
            "Đọc M, N và M dòng xâu nhị phân biểu diễn lưới ô vuông.",
            "Khởi tạo bảng quy hoạch động dp kích thước M x N toàn số 0, trong đó dp[i][j] là độ dài cạnh hình vuông toàn '1' lớn nhất có góc dưới phải tại ô (i, j).",
            "Duyệt từng ô (i, j): nếu ô là '1', với hàng đầu hoặc cột đầu gán dp[i][j] = 1, ngược lại gán dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]), đồng thời cập nhật cạnh lớn nhất canh_max.",
            "In ra diện tích lớn nhất bằng canh_max * canh_max.",
        ],
        "solution": (
            "# Quy hoạch động 2 chiều tìm cạnh hình vuông toàn '1' lớn nhất\n"
            "m, n = map(int, input().split())\n"
            "luoi = []\n"
            "for i in range(m):\n"
            "    luoi.append(input().strip())\n"
            "dp = []\n"
            "for i in range(m):\n"
            "    dp.append([0] * n)\n"
            "canh_max = 0\n"
            "for i in range(m):\n"
            "    for j in range(n):\n"
            "        if luoi[i][j] == '1':\n"
            "            if i == 0 or j == 0:\n"
            "                dp[i][j] = 1\n"
            "            else:\n"
            "                nho = dp[i - 1][j]\n"
            "                if dp[i][j - 1] < nho:\n"
            "                    nho = dp[i][j - 1]\n"
            "                if dp[i - 1][j - 1] < nho:\n"
            "                    nho = dp[i - 1][j - 1]\n"
            "                dp[i][j] = nho + 1\n"
            "            if dp[i][j] > canh_max:\n"
            "                canh_max = dp[i][j]\n"
            "print(canh_max * canh_max)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "luoi = []\n"
            "for i in range(m):\n"
            "    luoi.append(input().strip())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 5\n10100\n10111\n11111\n10010", 1),
            ("4 4\n0111\n1111\n0111\n1101", 1),
            ("3 3\n101\n010\n101", 1),
            ("7 8\n11110111\n11111111\n11111111\n11111111\n01111110\n11111111\n11011111", 1),
            (
                "20 20\n" + "\n".join(
                    "".join("0" if (r * 7 + c * 11) % 13 == 0 else "1" for c in range(20))
                    for r in range(20)
                ),
                2,
            ),
            (
                "30 35\n" + "\n".join(
                    "".join("1" if (5 <= r < 17 and 8 <= c < 20) or (r + c) % 3 != 0 else "0" for c in range(35))
                    for r in range(30)
                ),
                2,
            ),
            (
                "40 40\n" + "\n".join(
                    "".join("1" for c in range(40))
                    for r in range(40)
                ),
                2,
            ),
            (
                "45 50\n" + "\n".join(
                    "".join("0" if (r == 20 and c == 25) or (r * 13 + c * 17) % 29 == 0 else "1" for c in range(50))
                    for r in range(45)
                ),
                2,
            ),
            (
                "55 55\n" + "\n".join(
                    "".join("1" if (10 <= r < 35 and 15 <= c < 40) else ("1" if (r * 5 + c * 3) % 4 != 0 else "0") for c in range(55))
                    for r in range(55)
                ),
                2,
            ),
            (
                "60 65\n" + "\n".join(
                    "".join("0" if (r * 19 + c * 23) % 17 == 0 else "1" for c in range(65))
                    for r in range(60)
                ),
                2,
            ),
        ],
    },

    # 4. LH084
    {
        "id": "LH084",
        "title": "Điền bảng số xoắn ốc theo chiều kim đồng hồ",
        "filename": "MATRANXOANOC.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Cuối tuần này, lớp tin học trẻ tại phường An Hải tổ chức trò chơi "
            "mê cung số học trên sân lát gạch vuông cỡ N x N viên. Thầy giáo "
            "đánh số thứ tự liên tiếp từ 1 đến N bình phương lên từng viên "
            "gạch, khởi đầu ở ô góc trên bên trái rồi đi vòng theo chiều kim "
            "đồng hồ cuộn dần vào tâm sân. Các đội chơi phải đứng đúng vị trí "
            "được gọi tên để giải mật thư đồng đội. Bạn Đức Thịnh muốn lập sẵn "
            "bảng sơ đồ hoàn chỉnh của cả ma trận số trước giờ thi."
        ),
        "requirement": (
            "Cho số nguyên dương N. Tạo và in ra ma trận vuông kích thước N x N "
            "chứa các số nguyên từ 1 đến N^2 được điền liên tiếp theo đường "
            "xoắn ốc cùng chiều kim đồng hồ, bắt đầu từ ô góc trên bên trái."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "In ra N dòng, mỗi dòng gồm N số nguyên cách nhau bởi một dấu cách "
            "biểu diễn ma trận xoắn ốc kích thước N x N."
        ),
        "constraints": "2 <= N <= 30.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 5.",
            "Subtest 2 (60%): 2 <= N <= 30.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Hàng trên cùng điền 1, 2, 3 từ trái sang phải, sau đó đi xuống "
                    "cột cuối với 4, 5 và sang trái hàng cuối với 6, 7. Tiếp theo "
                    "đi lên ô giữa cột đầu là 8 rồi kết thúc tại tâm bảng mang số 9."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Vòng viền ngoài của bảng 4 x 4 chứa 12 số từ 1 đến 12 chạy "
                    "liên tiếp theo chiều kim đồng hồ quanh bốn cạnh. Bốn ô ở lõi "
                    "trong cùng lần lượt nhận các giá trị 13, 14 ở hàng 2 và 16, 15 "
                    "ở hàng 3."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và tạo bảng a kích thước N x N gồm toàn số 0.",
            "Dùng bốn biên thu hẹp dần: tren = 0, duoi = N - 1, trai = 0, phai = N - 1 cùng biến đếm gia_tri = 1.",
            "Trong khi gia_tri <= N * N, lần lượt điền hàng trên từ trái sang phải, cột phải từ trên xuống dưới, hàng dưới từ phải sang trái và cột trái từ dưới lên trên, thu hẹp biên tương ứng sau mỗi cạnh.",
            "Sau khi điền đủ N * N ô, in từng hàng của ma trận trên một dòng riêng biệt.",
        ],
        "solution": (
            "# Thu hẹp dần bốn biên trên, phải, dưới, trái để điền ma trận xoắn ốc\n"
            "n = int(input())\n"
            "a = []\n"
            "for i in range(n):\n"
            "    a.append([0] * n)\n"
            "tren = 0\n"
            "duoi = n - 1\n"
            "trai = 0\n"
            "phai = n - 1\n"
            "so = 1\n"
            "while tren <= duoi and trai <= phai:\n"
            "    for c in range(trai, phai + 1):\n"
            "        a[tren][c] = so\n"
            "        so += 1\n"
            "    tren += 1\n"
            "    for r in range(tren, duoi + 1):\n"
            "        a[r][phai] = so\n"
            "        so += 1\n"
            "    phai -= 1\n"
            "    if tren <= duoi:\n"
            "        for c in range(phai, trai - 1, -1):\n"
            "            a[duoi][c] = so\n"
            "            so += 1\n"
            "        duoi -= 1\n"
            "    if trai <= phai:\n"
            "        for r in range(duoi, tren - 1, -1):\n"
            "            a[r][trai] = so\n"
            "            so += 1\n"
            "        trai += 1\n"
            "for r in range(n):\n"
            "    print(\" \".join(map(str, a[r])))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("4", 1),
            ("2", 1),
            ("5", 1),
            ("6", 2),
            ("9", 2),
            ("12", 2),
            ("17", 2),
            ("24", 2),
            ("30", 2),
        ],
    },

    # 5. LH085
    {
        "id": "LH085",
        "title": "Đếm ô số 1 đứng cô lập và có ô kề",
        "filename": "O1COLAPVALIEN.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ khoa học vui tại nhà văn hóa phường Cẩm Lệ, các bạn "
            "nhỏ lắp ghép đèn LED siêu nhỏ lên một bảng mạch lỗ vuông cỡ M "
            "hàng, N cột. Mỗi vị trí có cắm bóng đèn sáng được ghi nhận bằng "
            "ký tự '1', còn vị trí để trống ghi ký tự '0'. Thầy hướng dẫn "
            "giải thích rằng hai bóng đèn đặt kề chung cạnh sẽ truyền nhiệt "
            "cho nhau, còn bóng đứng một mình giữa các lỗ trống thì tỏa nhiệt "
            "riêng rẽ. Bạn Quang Minh cần thống kê riêng số bóng đứng cô lập "
            "và số bóng có ít nhất một bóng khác đặt sát cạnh."
        ),
        "requirement": (
            "Cho lưới nhị phân kích thước M x N gồm các ký tự '0' và '1'. Hai "
            "ô được gọi là kề cạnh nếu chúng chung một cạnh (trên, dưới, trái "
            "hoặc phải). Đếm số ô '1' đứng cô lập (không có ô '1' nào kề cạnh) "
            "và số ô '1' có ít nhất một ô '1' kề cạnh."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng là một xâu độ dài N chỉ gồm hai ký tự "
            "'0' và '1'."
        ),
        "outputDesc": (
            "In ra hai số nguyên cách nhau bởi một dấu cách: số ô '1' cô lập "
            "và số ô '1' có ít nhất một ô '1' kề cạnh."
        ),
        "constraints": "2 <= M, N <= 200; lưới chỉ gồm ký tự '0' và '1'.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 10.",
            "Subtest 2 (60%): 2 <= M, N <= 200.",
        ],
        "examples": [
            {
                "input": "3 4\n1010\n0011\n1000",
                "explanation": (
                    "Hai ô '1' ở góc trên trái (1, 1) và góc dưới trái (3, 1) "
                    "không chạm cạnh với ô '1' nào khác nên có 2 ô cô lập. Ba ô "
                    "'1' tại (1, 3), (2, 3) và (2, 4) đều có ít nhất một ô '1' "
                    "kề cạnh nên in ra 2 3."
                ),
            },
            {
                "input": "4 4\n1101\n0000\n0101\n0110",
                "explanation": (
                    "Các ô '1' ở vị trí (1, 4) và (3, 4) đứng tách rời hoàn toàn "
                    "với mọi ô '1' xung quanh, tạo thành 2 ô cô lập. Năm ô '1' "
                    "còn lại thuộc hai cụm kề cạnh gồm cụm 2 ô ở hàng 1 và cụm 3 "
                    "ô góc dưới trái, nên kết quả là 2 5."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước M, N và lưu M dòng xâu nhị phân vào danh sách luoi.",
            "Khởi tạo hai biến đếm co_lap = 0 và co_ke = 0.",
            "Duyệt qua từng ô (i, j) có giá trị '1'; kiểm tra tối đa 4 ô kề cạnh (trên, dưới, trái, phải) nằm trong biên lưới xem có ô nào mang ký tự '1' hay không.",
            "Nếu tìm thấy ít nhất một ô kề là '1' thì tăng co_ke lên 1, ngược lại tăng co_lap lên 1; cuối cùng in co_lap và co_ke.",
        ],
        "solution": (
            "# Duyệt từng ô '1' và kiểm tra bốn hướng kề cạnh trong phạm vi lưới\n"
            "m, n = map(int, input().split())\n"
            "luoi = []\n"
            "for i in range(m):\n"
            "    luoi.append(input().strip())\n"
            "co_lap = 0\n"
            "co_ke = 0\n"
            "for i in range(m):\n"
            "    for j in range(n):\n"
            "        if luoi[i][j] == '1':\n"
            "            lien = False\n"
            "            if i > 0 and luoi[i - 1][j] == '1':\n"
            "                lien = True\n"
            "            if i + 1 < m and luoi[i + 1][j] == '1':\n"
            "                lien = True\n"
            "            if j > 0 and luoi[i][j - 1] == '1':\n"
            "                lien = True\n"
            "            if j + 1 < n and luoi[i][j + 1] == '1':\n"
            "                lien = True\n"
            "            if lien:\n"
            "                co_ke += 1\n"
            "            else:\n"
            "                co_lap += 1\n"
            "print(co_lap, co_ke)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "luoi = []\n"
            "for i in range(m):\n"
            "    luoi.append(input().strip())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 4\n1010\n0011\n1000", 1),
            ("4 4\n1101\n0000\n0101\n0110", 1),
            ("2 2\n10\n01", 1),
            ("6 7\n1011010\n0001001\n1100010\n0010100\n1000110\n0101001", 1),
            (
                "20 20\n" + "\n".join(
                    "".join("1" if (r + c) % 2 == 0 else "0" for c in range(20))
                    for r in range(20)
                ),
                2,
            ),
            (
                "25 30\n" + "\n".join(
                    "".join("1" if (r * 7 + c * 11) % 5 == 0 else "0" for c in range(30))
                    for r in range(25)
                ),
                2,
            ),
            (
                "35 35\n" + "\n".join(
                    "".join("1" if (r * 13 + c * 17) % 4 == 0 else "0" for c in range(35))
                    for r in range(35)
                ),
                2,
            ),
            (
                "45 40\n" + "\n".join(
                    "".join("1" for c in range(40))
                    for r in range(45)
                ),
                2,
            ),
            (
                "50 50\n" + "\n".join(
                    "".join("1" if (r * 29 + c * 31) % 7 < 2 else "0" for c in range(50))
                    for r in range(50)
                ),
                2,
            ),
            (
                "60 60\n" + "\n".join(
                    "".join("1" if (r * 19 + c * 23) % 6 == 1 or (r == c) else "0" for c in range(60))
                    for r in range(60)
                ),
                2,
            ),
        ],
    },

    # 6. LH086
    {
        "id": "LH086",
        "title": "Đặt trạm giao sách tổng quãng đường nhỏ nhất",
        "filename": "TRUNGTAMMANHATTAN.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Mạng lưới đường phố bàn cờ mới quy hoạch ở phường Liên Chiểu có "
            "N tủ sách cộng đồng đặt tại các nút giao mang tọa độ nguyên "
            "(x_i, y_i). Để vận chuyển truyện thiếu nhi đến mọi tủ sách nhanh "
            "chóng, thư viện dự định xây dựng một trạm tập kết trung tâm tại "
            "vị trí (X, Y) bất kỳ trên bản đồ. Quãng đường đi từ trạm đến mỗi "
            "tủ sách tính theo đường phố vuông góc bằng |x_i - X| + |y_i - Y|. "
            "Bạn Nhật Minh tìm hiểu xem tổng khoảng cách từ trạm đến cả N tủ "
            "sách có thể đạt nhỏ nhất bằng bao nhiêu."
        ),
        "requirement": (
            "Cho N điểm có tọa độ nguyên (x_i, y_i) trên mặt phẳng. Chọn một "
            "điểm trạm (X, Y) sao cho tổng khoảng cách Manhattan "
            "sum(|x_i - X| + |y_i - Y|) đến toàn bộ N điểm là nhỏ nhất có thể, "
            "và in ra tổng khoảng cách nhỏ nhất đó."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. N dòng tiếp theo, mỗi dòng ghi hai "
            "số nguyên không âm x_i và y_i cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra một số nguyên không âm duy nhất là tổng khoảng cách "
            "Manhattan nhỏ nhất từ điểm trạm tối ưu đến cả N điểm."
        ),
        "constraints": "1 <= N <= 10^5; 0 <= x_i, y_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 0 <= x_i, y_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= x_i, y_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "3\n1 2\n4 6\n7 3",
                "explanation": (
                    "Sắp xếp riêng hoành độ được [1, 4, 7] nên trung vị là X = 4; "
                    "sắp xếp tung độ được [2, 3, 6] nên trung vị là Y = 3. Chọn "
                    "trạm tại (4, 3), tổng khoảng cách đến ba điểm lần lượt là "
                    "(3 + 1) + (0 + 3) + (3 + 0) = 10."
                ),
            },
            {
                "input": "4\n0 0\n0 10\n10 0\n10 10",
                "explanation": (
                    "Hoành độ sắp tăng dần là [0, 0, 10, 10] và tung độ cũng là "
                    "[0, 0, 10, 10], nên mọi điểm trạm trong hình vuông [0, 10] x [0, 10] "
                    "đều đạt tối ưu. Tại trạm (0, 0), tổng khoảng cách đến bốn góc "
                    "bằng 0 + 10 + 10 + 20 = 40."
                ),
            },
        ],
        "steps": [
            "Đọc số điểm N và tách riêng danh sách hoành độ xs cùng danh sách tung độ ys.",
            "Nhận xét rằng trục X và trục Y độc lập nhau; tổng |x_i - X| đạt nhỏ nhất khi X là phần tử trung vị của dãy xs sau khi sắp xếp tăng dần, tương tự cho Y với dãy ys.",
            "Sắp xếp tăng dần cả hai danh sách xs và ys, lấy trung vị x_giua = xs[N // 2] và y_giua = ys[N // 2].",
            "Tính tổng abs(xs[i] - x_giua) + abs(ys[i] - y_giua) với mọi i từ 0 đến N - 1 rồi in kết quả.",
        ],
        "solution": (
            "# Tách độc lập hai trục tọa độ và chọn trung vị trên từng trục\n"
            "n = int(input())\n"
            "xs = []\n"
            "ys = []\n"
            "for i in range(n):\n"
            "    x, y = map(int, input().split())\n"
            "    xs.append(x)\n"
            "    ys.append(y)\n"
            "xs.sort()\n"
            "ys.sort()\n"
            "tx = xs[n // 2]\n"
            "ty = ys[n // 2]\n"
            "tong = 0\n"
            "for i in range(n):\n"
            "    tong += abs(xs[i] - tx) + abs(ys[i] - ty)\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "xs = []\n"
            "ys = []\n"
            "for i in range(n):\n"
            "    x, y = map(int, input().split())\n"
            "    xs.append(x)\n"
            "    ys.append(y)\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n1 2\n4 6\n7 3", 1),
            ("4\n0 0\n0 10\n10 0\n10 10", 1),
            ("1\n500 320", 1),
            (
                "60\n" + "\n".join(
                    f"{(i * 37 + 11) % 1000} {(i * 59 + 23) % 1000}"
                    for i in range(60)
                ),
                1,
            ),
            (
                "200\n" + "\n".join(
                    f"{(i * 1234567 + 89) % 1000000000} {(i * 7654321 + 41) % 1000000000}"
                    for i in range(200)
                ),
                2,
            ),
            (
                "400\n" + "\n".join(
                    f"{1000000000 if i % 2 == 0 else 0} {500000000 if i % 3 == 0 else 1000000000}"
                    for i in range(400)
                ),
                2,
            ),
            (
                "600\n" + "\n".join(
                    f"{(i * 999983) % 1000000000} {(i * 444443) % 1000000000}"
                    for i in range(600)
                ),
                2,
            ),
            (
                "800\n" + "\n".join(
                    f"{i * 1000000} {900000000 - i * 1000000}"
                    for i in range(800)
                ),
                2,
            ),
            (
                "1000\n" + "\n".join(
                    f"{(i * 1000003 + 777) % 1000000000} {(i * 2000003 + 333) % 1000000000}"
                    for i in range(1000)
                ),
                2,
            ),
            (
                "1200\n" + "\n".join(
                    f"{(i * 314159 + 271828) % 1000000000} {(i * 271828 + 314159) % 1000000000}"
                    for i in range(1200)
                ),
                2,
            ),
        ],
    },

    # 7. LH087
    {
        "id": "LH087",
        "title": "Đếm điểm nguyên nằm ngoài vùng lõi vuông",
        "filename": "DIEMNGOAILOIK.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhóm nghiên cứu địa chất nhí ở phường Ngũ Hành Sơn lập mô hình "
            "khu vực cắm cọc đo gió trên lưới tọa độ nguyên dương (x, y) với "
            "x >= 1 và y >= 1. Toàn bộ vùng khảo sát bao gồm các vị trí thỏa "
            "mãn tổng tọa độ x + y không vượt quá ngưỡng R cho trước. Tuy "
            "nhiên, phần lõi hình vuông chứa các điểm có đồng thời x <= K và "
            "y <= K là bãi đá bảo tồn nên không được phép cắm cọc. Bạn Hoài "
            "Nam cần tính nhanh tổng số vị trí hợp lệ nằm bên ngoài vùng lõi "
            "bảo tồn này."
        ),
        "requirement": (
            "Cho hai số nguyên dương K và R (K < R). Đếm số cặp tọa độ nguyên "
            "dương (x, y) thỏa mãn đồng thời x >= 1, y >= 1, x + y <= R và nằm "
            "ngoài hình vuông lõi [1..K] x [1..K] (tức là x > K hoặc y > K)."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi hai số nguyên dương K và R cách nhau bởi "
            "dấu cách."
        ),
        "outputDesc": (
            "In ra một số nguyên không âm là số lượng điểm nguyên dương thỏa "
            "mãn điều kiện đề bài."
        ),
        "constraints": "1 <= K < R <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K < R <= 300.",
            "Subtest 2 (60%): 1 <= K < R <= 10^9.",
        ],
        "examples": [
            {
                "input": "2 5",
                "explanation": (
                    "Miền tam giác x >= 1, y >= 1 và x + y <= 5 có tất cả "
                    "5 * 4 // 2 = 10 điểm nguyên. Vì R = 5 >= 2 * K = 4 nên toàn "
                    "bộ 2 * 2 = 4 điểm của hình vuông lõi [1..2] x [1..2] đều nằm "
                    "trong tam giác, còn lại 10 - 4 = 6 điểm hợp lệ."
                ),
            },
            {
                "input": "4 6",
                "explanation": (
                    "Do K = 4 và R = 6 < 2 * K, không có điểm nào thỏa đồng thời "
                    "x > 4 và y > 4. Nhánh x > 4 chỉ gồm duy nhất điểm (5, 1), còn "
                    "nhánh y > 4 chỉ gồm điểm (1, 5), tổng cộng có (6 - 4) * (6 - 5) = 2 điểm."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương K và R trên cùng một dòng.",
            "Nhận xét tổng số điểm nguyên dương thỏa x + y <= R bằng R * (R - 1) // 2.",
            "Xét hai trường hợp theo mối quan hệ giữa R và 2 * K: nếu R >= 2 * K thì toàn bộ K * K điểm của hình vuông lõi nằm trong tam giác nên kết quả bằng R * (R - 1) // 2 - K * K.",
            "Ngược lại khi K < R < 2 * K, hai phần x > K và y > K hoàn toàn rời nhau và mỗi phần có đúng (R - K) * (R - K - 1) // 2 điểm, nên tổng cộng có (R - K) * (R - K - 1) điểm.",
        ],
        "solution": (
            "# Áp dụng công thức đếm trực tiếp theo hai trường hợp R >= 2*K và R < 2*K\n"
            "k, r = map(int, input().split())\n"
            "if r >= 2 * k:\n"
            "    ket_qua = r * (r - 1) // 2 - k * k\n"
            "else:\n"
            "    d = r - k\n"
            "    ket_qua = d * (d - 1)\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "k, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 5", 1),
            ("4 6", 1),
            ("5 6", 1),
            ("120 295", 1),
            ("1000 1500", 2),
            ("50000 120000", 2),
            ("400000 799999", 2),
            ("500000000 1000000000", 2),
            ("600000000 950000000", 2),
            ("123456789 987654321", 2),
        ],
    },

    # ==================== NHÓM MO-PHONG (7 BÀI) ====================

    # 8. MP081
    {
        "id": "MP081",
        "title": "Đếm khách mua nước ở máy bán hàng tự động",
        "filename": "MAYBANHANGTU.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trước cổng công viên thiếu nhi tại phường Hòa Xuân vừa đặt một "
            "máy bán nước tự động phục vụ các bạn nhỏ đi tập thể dục sáng. "
            "Mỗi chai nước giá P nghìn đồng, còn ngăn tiền thối ban đầu nạp "
            "sẵn C nghìn đồng tiền lẻ. Có N khách lần lượt đưa tờ tiền a_i "
            "nghìn đồng vào khe nhận tiền riêng, không cộng vào ngăn thối. "
            "Nếu ngăn lẻ còn đủ a_i - P nghìn để thối thì khách mua thành "
            "công, ngược lại máy hoàn tiền lại ngay."
        ),
        "requirement": (
            "Cho số lượng khách N, giá mỗi chai nước P, lượng tiền thối ban "
            "đầu C và dãy số tiền a_1, a_2, ..., a_N mà từng khách lần lượt "
            "đưa. Đếm số khách mua nước thành công."
        ),
        "inputDesc": (
            "Dòng 1 ghi ba số nguyên N, P và C cách nhau bởi dấu cách. Dòng 2 "
            "ghi N số nguyên dương a_1, a_2, ..., a_N là số tiền mỗi khách đưa."
        ),
        "outputDesc": "In ra một số nguyên duy nhất là số khách mua hàng thành công.",
        "constraints": "1 <= N <= 10^4; 1 <= P <= 100; 0 <= C <= 10^5; P <= a_i <= 500.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= P <= 100; 0 <= C <= 10^5; P <= a_i <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= P <= 100; 0 <= C <= 10^5; P <= a_i <= 500.",
        ],
        "examples": [
            {
                "input": "5 10 25\n20 10 50 20 15",
                "explanation": (
                    "Khách 1 cần thối 10 nghìn (còn 15), khách 2 đưa vừa đủ nên "
                    "thối 0 nghìn (vẫn còn 15), khách 3 cần thối 40 nghìn nhưng "
                    "không đủ nên bị từ chối. Tiếp theo khách 4 cần thối 10 (còn 5) "
                    "và khách 5 cần thối 5 (còn 0), tổng cộng có 4 khách mua thành công."
                ),
            },
            {
                "input": "4 15 10\n20 50 15 20",
                "explanation": (
                    "Khách 1 được thối 5 nghìn làm ngăn lẻ còn 5 nghìn, khách 2 "
                    "cần thối 35 nghìn nên không mua được. Khách 3 đưa đúng 15 "
                    "nghìn và khách 4 cần thối 5 nghìn đều thành công, đạt 3 lượt mua."
                ),
            },
        ],
        "steps": [
            "Đọc ba số N, P, C ở dòng đầu tiên và danh sách N mệnh giá tiền ở dòng thứ hai.",
            "Khởi tạo biến đếm thanh_cong = 0 và biến tien_thoi = C.",
            "Duyệt lần lượt từng số tiền x của khách: tính phần cần thối can_thoi = x - P; nếu can_thoi <= tien_thoi thì trừ tien_thoi đi can_thoi và tăng thanh_cong lên 1.",
            "Sau khi duyệt hết hàng đợi, in ra giá trị thanh_cong.",
        ],
        "solution": (
            "# Mô phỏng ngăn xu thối của máy bán hàng qua từng lượt khách\n"
            "n, p, c = map(int, input().split())\n"
            "khach = list(map(int, input().split()))\n"
            "thanh_cong = 0\n"
            "for tien in khach:\n"
            "    can_thoi = tien - p\n"
            "    if can_thoi <= c:\n"
            "        c -= can_thoi\n"
            "        thanh_cong += 1\n"
            "print(thanh_cong)"
        ),
        "starterCode": (
            "n, p, c = map(int, input().split())\n"
            "khach = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 10 25\n20 10 50 20 15", 1),
            ("4 15 10\n20 50 15 20", 1),
            ("5 20 0\n20 50 20 100 20", 1),
            (
                "45 12 300\n" + " ".join(str(12 + (i * 19) % 40) for i in range(45)),
                1,
            ),
            (
                "200 15 1500\n" + " ".join(str(15 + (i * 23) % 85) for i in range(200)),
                2,
            ),
            (
                "400 25 4000\n" + " ".join(str(25 + (i * 37) % 100) for i in range(400)),
                2,
            ),
            (
                "600 50 10000\n" + " ".join(str(50 + (i * 41) % 200) for i in range(600)),
                2,
            ),
            (
                "800 30 5000\n" + " ".join(str(30 if i % 4 == 0 else 30 + (i * 53) % 150) for i in range(800)),
                2,
            ),
            (
                "1000 100 50000\n" + " ".join(str(100 + (i * 97) % 401) for i in range(1000)),
                2,
            ),
            (
                "1200 10 80000\n" + " ".join(str(10 + (i * 67) % 490) for i in range(1200)),
                2,
            ),
        ],
    },

    # 9. MP082
    {
        "id": "MP082",
        "title": "Thống kê số chặng dẫn đầu cuộc đua rùa",
        "filename": "CUOCDUARUA.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật nắng đẹp ở khu sinh thái xã Hòa Vang, câu lạc bộ "
            "thiên nhiên nhí theo dõi cuộc thi bò vượt chướng ngại vật giữa "
            "hai chú rùa Xanh và Vàng trên đường chạy thẳng. Hành trình chia "
            "thành N chặng thời gian bằng nhau và ghi lại quãng đường mỗi chú "
            "rùa đi thêm sau từng chặng bằng xăng-ti-mét. Kết thúc mỗi chặng, "
            "trọng tài so sánh tổng quãng đường tích lũy xem chú nào đang đi "
            "xa hơn. Bạn Bảo Long cần đếm số chặng mỗi chú rùa giữ vị trí dẫn "
            "trước."
        ),
        "requirement": (
            "Cho N chặng đua cùng hai dãy số nguyên dương a_1, ..., a_N và "
            "b_1, ..., b_N là quãng đường rùa 1 và rùa 2 đi thêm ở từng chặng. "
            "Tính số chặng mà kết thúc chặng đó tổng quãng đường tích lũy của "
            "rùa 1 lớn hơn chặt rùa 2, và số chặng mà rùa 2 lớn hơn chặt rùa 1."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương a_1, ..., a_N "
            "của rùa 1. Dòng 3 ghi N số nguyên dương b_1, ..., b_N của rùa 2."
        ),
        "outputDesc": (
            "In ra hai số nguyên cách nhau bởi dấu cách: số chặng rùa 1 dẫn "
            "trước và số chặng rùa 2 dẫn trước."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= a_i, b_i <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= a_i, b_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= a_i, b_i <= 1000.",
        ],
        "examples": [
            {
                "input": "5\n10 5 8 4 12\n8 7 10 3 6",
                "explanation": (
                    "Tổng tích lũy của hai chú rùa sau 5 chặng lần lượt là "
                    "(10, 8), (15, 15), (23, 25), (27, 28) và (39, 34). Rùa 1 dẫn "
                    "trước ở chặng 1 và 5 (2 chặng), rùa 2 dẫn trước ở chặng 3 và 4 "
                    "(2 chặng), còn chặng 2 hòa nhau nên in ra 2 2."
                ),
            },
            {
                "input": "4\n6 4 9 5\n9 2 6 8",
                "explanation": (
                    "Quãng đường cộng dồn qua bốn chặng lần lượt là (6, 9), (10, 11), "
                    "(19, 17) và (24, 25). Rùa 1 chỉ vượt lên ở chặng 3 (1 chặng), "
                    "trong khi rùa 2 dẫn đầu ở các chặng 1, 2 và 4 (3 chặng), cho "
                    "kết quả 1 3."
                ),
            },
        ],
        "steps": [
            "Đọc số chặng N và hai danh sách quãng đường a, b của hai chú rùa.",
            "Khởi tạo hai tổng tích lũy s1 = 0, s2 = 0 và hai biến đếm dan1 = 0, dan2 = 0.",
            "Duyệt chỉ số chặng i từ 0 đến N - 1: cộng a[i] vào s1, cộng b[i] vào s2; nếu s1 > s2 tăng dan1, nếu s2 > s1 tăng dan2 (bằng nhau thì không tăng biến nào).",
            "In ra dan1 và dan2 cách nhau một dấu cách.",
        ],
        "solution": (
            "# Cộng dồn quãng đường hai chú rùa sau từng chặng và đếm lượt dẫn trước\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "s1 = 0\n"
            "s2 = 0\n"
            "dan1 = 0\n"
            "dan2 = 0\n"
            "for i in range(n):\n"
            "    s1 += a[i]\n"
            "    s2 += b[i]\n"
            "    if s1 > s2:\n"
            "        dan1 += 1\n"
            "    elif s2 > s1:\n"
            "        dan2 += 1\n"
            "print(dan1, dan2)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n10 5 8 4 12\n8 7 10 3 6", 1),
            ("4\n6 4 9 5\n9 2 6 8", 1),
            ("3\n5 5 5\n5 5 5", 1),
            (
                "40\n"
                + " ".join(str(10 + (i * 29) % 80) for i in range(40))
                + "\n"
                + " ".join(str(12 + (i * 23) % 75) for i in range(40)),
                1,
            ),
            (
                "200\n"
                + " ".join(str(20 + (i * 37) % 100) for i in range(200))
                + "\n"
                + " ".join(str(20 + (i * 41) % 100) for i in range(200)),
                2,
            ),
            (
                "400\n"
                + " ".join(str(50 + (i * 53) % 200) for i in range(400))
                + "\n"
                + " ".join(str(55 + (i * 47) % 190) for i in range(400)),
                2,
            ),
            (
                "600\n"
                + " ".join(str(100 if i < 300 else 50) for i in range(600))
                + "\n"
                + " ".join(str(50 if i < 300 else 100) for i in range(600)),
                2,
            ),
            (
                "800\n"
                + " ".join(str(1 + (i * 97) % 1000) for i in range(800))
                + "\n"
                + " ".join(str(1 + (i * 89) % 1000) for i in range(800)),
                2,
            ),
            (
                "1000\n"
                + " ".join(str(200 + (i * 71) % 500) for i in range(1000))
                + "\n"
                + " ".join(str(205 + (i * 67) % 490) for i in range(1000)),
                2,
            ),
            (
                "1200\n"
                + " ".join(str(1 + (i * 131) % 999) for i in range(1200))
                + "\n"
                + " ".join(str(1 + (i * 127) % 999) for i in range(1200)),
                2,
            ),
        ],
    },

    # 10. MP083
    {
        "id": "MP083",
        "title": "Xóa liên tiếp các cặp số kề nhau bằng nhau",
        "filename": "XOACAPSOKE.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Giờ ra chơi tại sân trường tiểu học ở xã Hòa Tiến, các bạn lớp "
            "bốn bày trò xếp thẻ số thành một hàng dài để luyện trí nhớ. Luật "
            "chơi quy định rằng hễ có hai thẻ mang cùng giá trị nằm sát cạnh "
            "nhau thì cả hai thẻ đó lập tức được nhấc ra khỏi hàng. Sau mỗi "
            "lần nhấc thẻ, các thẻ bên phải dồn khít sang trái nên có thể lại "
            "tạo ra cặp thẻ trùng nhau mới cần loại tiếp. Bạn Minh Khôi muốn "
            "biết thứ tự dãy thẻ còn lại trên bàn khi không thể xóa thêm cặp "
            "nào nữa."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương. Thực hiện liên tục thao tác xóa bỏ "
            "mọi cặp hai số đứng kề nhau có giá trị bằng nhau cho đến khi "
            "không còn cặp kề nào giống nhau nữa (đảm bảo dãy còn lại luôn có "
            "ít nhất 2 phần tử). In ra dãy số còn lại theo đúng thứ tự."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra các phần tử còn lại của dãy trên một dòng, cách nhau bởi "
            "một dấu cách."
        ),
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6; dãy thu gọn luôn còn ít nhất 2 số.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "7\n4 2 5 5 2 8 3",
                "explanation": (
                    "Đầu tiên cặp (5, 5) đứng cạnh nhau bị xóa làm dãy còn 4 2 2 8 3. "
                    "Tiếp theo cặp (2, 2) dồn sát nhau lại bị xóa tiếp, để lại dãy "
                    "cuối cùng là 4 8 3 không còn cặp kề trùng nhau."
                ),
            },
            {
                "input": "6\n9 7 7 7 3 3",
                "explanation": (
                    "Trong ba số 7 liên tiếp, cặp hai số 7 đầu tiên bị loại bỏ nên "
                    "vẫn còn một số 7 đứng sau số 9, đồng thời cặp (3, 3) ở cuối "
                    "cũng bị xóa. Sau khi thu gọn hoàn toàn, trên bàn còn lại hai "
                    "số là 9 7."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng phần tử N và danh sách các số nguyên dương a.",
            "Khởi tạo một ngăn xếp rỗng ngan_xep = [] để lưu các phần tử sau khi thu gọn dần từ trái sang phải.",
            "Duyệt từng số x trong dãy a: nếu ngăn xếp khác rỗng và phần tử trên đỉnh ngan_xep[-1] bằng x thì xóa đỉnh bằng pop(), ngược lại đưa x vào ngăn xếp bằng append().",
            "Sau khi duyệt xong toàn bộ dãy, in các phần tử trong ngan_xep cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Dùng ngăn xếp loại bỏ ngay cặp hai số kề nhau bằng nhau trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "ngan_xep = []\n"
            "for x in a:\n"
            "    if len(ngan_xep) > 0 and ngan_xep[-1] == x:\n"
            "        ngan_xep.pop()\n"
            "    else:\n"
            "        ngan_xep.append(x)\n"
            "print(\" \".join(map(str, ngan_xep)))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7\n4 2 5 5 2 8 3", 1),
            ("6\n9 7 7 7 3 3", 1),
            ("2\n10 20", 1),
            ("12\n1 2 3 4 4 3 2 5 6 6 7 8", 1),
            (
                "202\n100 200 " + " ".join(str(i + 1) for i in range(100)) + " " + " ".join(str(100 - i) for i in range(100)),
                2,
            ),
            (
                "300\n" + " ".join(str(1 + (i // 2) % 7 if i % 5 != 0 else 999 + i) for i in range(300)),
                2,
            ),
            (
                "500\n" + " ".join(str(10 + (i * 13) % 5) for i in range(500)),
                2,
            ),
            (
                "700\n" + " ".join(str(1000000 - (i % 4) * 100 if i % 3 != 0 else 500000 + i) for i in range(700)),
                2,
            ),
            (
                "1002\n77 88 " + " ".join(str((i % 250) + 1 if i < 500 else (499 - i) % 250 + 1) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(1 + (i * 37) % 11) for i in range(1200)),
                2,
            ),
        ],
    },

    # 11. MP084
    {
        "id": "MP084",
        "title": "Mô phỏng robot quay hướng trên sân lưới",
        "filename": "ROBOTQUAYHUONG.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tại phòng STEM của trường tiểu học ở xã Bà Nà, nhóm bạn Anh Thư "
            "chạy thử xe robot đồ chơi trên tấm thảm lưới M hàng (Bắc xuống "
            "Nam) và N cột (Tây sang Đông). Ban đầu robot đứng ở ô (1, 1) và "
            "quay mặt hướng Đông (E). Khi đọc chuỗi lệnh gồm L quay trái 90 "
            "độ, R quay phải 90 độ và F tiến một ô, robot giữ nguyên vị trí "
            "nếu bước tiến chạm ra ngoài biên thảm. Cả nhóm cần xác định tọa "
            "độ và hướng cuối của xe."
        ),
        "requirement": (
            "Trên lưới M x N (hàng 1..M từ Bắc xuống Nam, cột 1..N từ Tây sang "
            "Đông), robot xuất phát tại ô (1, 1) quay mặt hướng Đông (E) và "
            "thực hiện lần lượt từng ký tự trong xâu lệnh S gồm L (quay trái "
            "90 độ), R (quay phải 90 độ), F (tiến 1 ô, đụng biên thì giữ nguyên "
            "vị trí). In tọa độ hàng, cột và hướng cuối dạng 'r c dir' với dir "
            "thuộc {N, E, S, W}."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "Dòng 2 ghi xâu lệnh S chỉ gồm các chữ cái in hoa L, R và F."
        ),
        "outputDesc": (
            "In ra một dòng duy nhất gồm ba thành phần r, c và dir cách nhau "
            "bởi dấu cách là hàng, cột và hướng cuối cùng của robot."
        ),
        "constraints": "2 <= M, N <= 100; 1 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 100; 1 <= |S| <= 100.",
            "Subtest 2 (60%): 2 <= M, N <= 100; 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "4 5\nFFRFFLF",
                "explanation": (
                    "Từ (1, 1) hướng E, hai lệnh FF đưa robot tới (1, 3), sau đó "
                    "lệnh R đổi sang hướng S và hai lệnh FF đưa xuống (3, 3). Cuối "
                    "cùng lệnh L quay lại hướng E và lệnh F tiến tới (3, 4), nên "
                    "kết quả là 3 4 E."
                ),
            },
            {
                "input": "3 3\nLFFRFFFRF",
                "explanation": (
                    "Lệnh L quay lên hướng N khiến hai lệnh FF đụng mép trên và "
                    "robot vẫn đứng ở (1, 1). Lệnh R quay sang E rồi ba lệnh FFF "
                    "chỉ đi tới mép phải (1, 3), tiếp theo R quay hướng S và F "
                    "tiến xuống (2, 3), cho kết quả 2 3 S."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước lưới M, N ở dòng 1 và chuỗi lệnh S ở dòng 2.",
            "Lưu danh sách bốn hướng theo chiều kim đồng hồ huong = ['N', 'E', 'S', 'W'] cùng hai mảng bước đi dr = [-1, 0, 1, 0], dc = [0, 1, 0, -1]; khởi tạo r = 1, c = 1, d = 1 (hướng E).",
            "Duyệt từng ký tự lenh trong S: nếu là 'R' cập nhật d = (d + 1) % 4; nếu là 'L' cập nhật d = (d + 3) % 4; nếu là 'F' tính ô kế (nr, nc) và chỉ di chuyển khi 1 <= nr <= M và 1 <= nc <= N.",
            "Sau khi thực hiện hết xâu S, in ra r, c và huong[d].",
        ],
        "solution": (
            "# Mô phỏng tọa độ và hướng quay theo chiều kim đồng hồ N -> E -> S -> W\n"
            "m, n = map(int, input().split())\n"
            "s = input().strip()\n"
            "ten_huong = ['N', 'E', 'S', 'W']\n"
            "dr = [-1, 0, 1, 0]\n"
            "dc = [0, 1, 0, -1]\n"
            "r = 1\n"
            "c = 1\n"
            "d = 1\n"
            "for ch in s:\n"
            "    if ch == 'R':\n"
            "        d = (d + 1) % 4\n"
            "    elif ch == 'L':\n"
            "        d = (d + 3) % 4\n"
            "    elif ch == 'F':\n"
            "        nr = r + dr[d]\n"
            "        nc = c + dc[d]\n"
            "        if 1 <= nr <= m and 1 <= nc <= n:\n"
            "            r = nr\n"
            "            c = nc\n"
            "print(r, c, ten_huong[d])"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 5\nFFRFFLF", 1),
            ("3 3\nLFFRFFFRF", 1),
            ("2 2\nFRFRFRFR", 1),
            ("10 12\nFFFFRFFFFLFFFRFFFFLFFRFF", 1),
            ("25 30\n" + "FFRFFLFRFF" * 30, 2),
            ("50 40\n" + "FFFFRFFFLFFRFL" * 40, 2),
            ("60 60\n" + "FFFFFFFRFFFFFFFRFFFFL" * 35, 2),
            ("80 75\n" + "FFRFFFRFFLFFFR" * 70, 2),
            ("100 100\n" + "FFFFFRFFFFLFFFRFFFL" * 60, 2),
            ("100 95\n" + "LFFRFFFRFFLFFFFRFF" * 80, 2),
        ],
    },

    # 12. MP085
    {
        "id": "MP085",
        "title": "Thời điểm xong kiện hàng thứ K trên máy đóng gói",
        "filename": "ROUNDROBINHOPK.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại trạm đóng gói quà trung thu thiện nguyện của phường Hải Châu, "
            "có N thùng quà xếp thành một hàng đợi đánh số từ 1 đến N chờ đi "
            "qua máy dán băng keo tự động. Thùng thứ i cần tổng cộng a_i giây "
            "để hoàn thiện, nhưng để các nhóm tình nguyện không phải chờ quá "
            "lâu, mỗi lượt máy chỉ xử lý tối đa Q giây cho thùng đứng đầu hàng. "
            "Nếu thùng đó chưa xong thì lập tức chuyển xuống cuối hàng chờ lượt "
            "kế tiếp. Bạn Lan Phương phụ trách thùng số K muốn biết chính xác "
            "giây thứ mấy thùng của mình hoàn thành."
        ),
        "requirement": (
            "Có N kiện hàng xếp theo thứ tự 1..N cần thời gian xử lý lần lượt "
            "là a_1, ..., a_N giây. Mỗi lượt máy xử lý tối đa Q giây cho kiện "
            "đầu hàng rồi đẩy về cuối hàng nếu chưa xong. Tìm tổng thời gian "
            "tính từ lúc bắt đầu (giây 0) cho đến khi kiện hàng thứ K hoàn tất."
        ),
        "inputDesc": (
            "Dòng 1 ghi ba số nguyên dương N, K và Q cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N là thời gian cần "
            "thiết của từng kiện hàng."
        ),
        "outputDesc": (
            "In ra một số nguyên dương là thời điểm hoàn thành của kiện hàng "
            "thứ K."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= K <= N; 1 <= Q <= 1000; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= K <= N; 1 <= Q <= 1000; 1 <= a_i <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= K <= N; 1 <= Q <= 1000; 1 <= a_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "4 2 3\n5 7 2 4",
                "explanation": (
                    "Kiện thứ 2 cần 7 giây với mỗi lượt tối đa 3 giây nên phải "
                    "qua 3 lượt mới xong. Kiện 1 đứng trước kiện 2 chạy tối đa "
                    "min(5, 9) = 5 giây, kiện 3 và kiện 4 đứng sau kiện 2 chạy tối "
                    "đa min(2, 6) = 2 giây và min(4, 6) = 4 giây trước lượt cuối "
                    "của kiện 2, tổng thời gian là 5 + 7 + 2 + 4 = 18 giây."
                ),
            },
            {
                "input": "3 1 4\n6 10 8",
                "explanation": (
                    "Kiện số 1 cần 6 giây nên hoàn tất ở vòng thứ 2. Trước vòng "
                    "thứ 2 đó, kiện 2 và kiện 3 mỗi kiện chỉ mới chạy 1 vòng bằng "
                    "4 giây; cộng thêm 6 giây của chính kiện 1 ta thu được 6 + 4 + 4 = 14 giây."
                ),
            },
        ],
        "steps": [
            "Đọc ba số N, K, Q ở dòng 1 và danh sách thời gian a gồm N phần tử ở dòng 2.",
            "Tính số vòng kiện thứ K (chỉ số K - 1) cần chạy bằng so_vong = (a[K - 1] + Q - 1) // Q.",
            "Nhận xét trước khi kiện K hoàn thành ở lượt thứ so_vong: mọi kiện i đứng trước K được xử lý tối đa so_vong * Q giây, mọi kiện i đứng sau K được xử lý tối đa (so_vong - 1) * Q giây, còn kiện K chạy đủ a[K - 1] giây.",
            "Duyệt i từ 0 đến N - 1 cộng dồn thời gian đóng góp tương ứng rồi in tổng thời gian.",
        ],
        "solution": (
            "# Tính trực tiếp thời gian đóng góp của từng kiện hàng trước khi kiện K xong\n"
            "n, k, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "idx = k - 1\n"
            "so_vong = (a[idx] + q - 1) // q\n"
            "truoc = so_vong * q\n"
            "sau = (so_vong - 1) * q\n"
            "tong = a[idx]\n"
            "for i in range(n):\n"
            "    if i < idx:\n"
            "        if a[i] < truoc:\n"
            "            tong += a[i]\n"
            "        else:\n"
            "            tong += truoc\n"
            "    elif i > idx:\n"
            "        if a[i] < sau:\n"
            "            tong += a[i]\n"
            "        else:\n"
            "            tong += sau\n"
            "print(tong)"
        ),
        "starterCode": (
            "n, k, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 2 3\n5 7 2 4", 1),
            ("3 1 4\n6 10 8", 1),
            ("1 1 10\n37", 1),
            (
                "40 17 25\n" + " ".join(str(50 + (i * 43) % 500) for i in range(40)),
                1,
            ),
            (
                "200 100 10\n" + " ".join(str(100 + (i * 37) % 1000) for i in range(200)),
                2,
            ),
            (
                "400 1 50\n" + " ".join(str(500 + (i * 61) % 5000) for i in range(400)),
                2,
            ),
            (
                "600 600 100\n" + " ".join(str(1000 + (i * 89) % 20000) for i in range(600)),
                2,
            ),
            (
                "800 350 7\n" + " ".join(str(20000 + (i * 199) % 80000) for i in range(800)),
                2,
            ),
            (
                "1000 500 1000\n" + " ".join(str(100000 - (i * 73) % 90000) for i in range(1000)),
                2,
            ),
            (
                "1200 789 1\n" + " ".join(str(1000 + (i * 521) % 99000) for i in range(1200)),
                2,
            ),
        ],
    },

    # 13. MP086
    {
        "id": "MP086",
        "title": "Số pháo hoa bắn ở phút cuối cùng",
        "filename": "PHAOHUATANGDAN.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đêm lễ hội pháo hoa bên bờ sông tại phường An Hải, đội kỹ thuật "
            "chuẩn bị kho dự trữ gồm N quả pháo hoa cho màn trình diễn tăng "
            "dần kịch tính. Phút đầu tiên giàn pháo khai hỏa đúng A quả, và cứ "
            "mỗi phút tiếp theo số quả bắn ra tăng thêm đúng D quả so với phút "
            "liền trước. Đến một phút mà lượng pháo còn lại trong kho không đủ "
            "định mức, giàn sẽ bắn hết toàn bộ số pháo còn lại rồi khép lại "
            "màn trình diễn. Bạn Hoàng Nam muốn tính trước số quả pháo hoa sẽ "
            "bay lên ở phút cuối cùng."
        ),
        "requirement": (
            "Kho có N quả pháo hoa. Phút thứ k (k = 1, 2, ...) cần bắn "
            "A + (k - 1) * D quả; nếu số pháo còn lại ít hơn định mức thì bắn "
            "hết số còn lại và kết thúc. Tìm số quả pháo bắn ra trong phút "
            "cuối cùng."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi ba số nguyên dương N, A và D cách nhau bởi "
            "dấu cách."
        ),
        "outputDesc": (
            "In ra một số nguyên dương là số quả pháo hoa được bắn ở phút cuối "
            "cùng."
        ),
        "constraints": "1 <= N <= 10^15; 1 <= A, D <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4; 1 <= A, D <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^15; 1 <= A, D <= 10^6.",
        ],
        "examples": [
            {
                "input": "20 3 2",
                "explanation": (
                    "Ba phút đầu lần lượt bắn 3, 5 và 7 quả, tổng cộng hết "
                    "3 + 5 + 7 = 15 quả. Sang phút thứ 4 cần 9 quả nhưng kho chỉ "
                    "còn đúng 20 - 15 = 5 quả nên bắn hết 5 quả đó và kết thúc."
                ),
            },
            {
                "input": "24 3 2",
                "explanation": (
                    "Bốn phút đầu tiên bắn lần lượt 3, 5, 7 và 9 quả, có tổng "
                    "đúng bằng 24 quả vừa khít lượng pháo trong kho. Do đó phút "
                    "cuối cùng là phút thứ 4 với 9 quả pháo được bắn lên."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương N, A, D trên cùng một dòng.",
            "Nhận xét tổng số pháo bắn trong m phút trọn vẹn đầu tiên là S(m) = m * (2 * A + (m - 1) * D) // 2, đây là hàm đồng biến theo m.",
            "Dùng tìm kiếm nhị phân trên đoạn [0, N] để tìm số phút trọn vẹn lớn nhất m sao cho S(m) <= N.",
            "Tính da_ban = S(m): nếu da_ban == N thì phút cuối chính là phút m với A + (m - 1) * D quả, ngược lại phút cuối bắn hết phần dư N - da_ban.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân số phút bắn trọn vẹn lớn nhất có tổng không vượt quá N\n"
            "n, a, d = map(int, input().split())\n"
            "lo = 0\n"
            "hi = n\n"
            "while lo < hi:\n"
            "    mid = (lo + hi + 1) // 2\n"
            "    tong = mid * (2 * a + (mid - 1) * d) // 2\n"
            "    if tong <= n:\n"
            "        lo = mid\n"
            "    else:\n"
            "        hi = mid - 1\n"
            "da_ban = lo * (2 * a + (lo - 1) * d) // 2\n"
            "if da_ban == n:\n"
            "    print(a + (lo - 1) * d)\n"
            "else:\n"
            "    print(n - da_ban)"
        ),
        "starterCode": (
            "n, a, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("20 3 2", 1),
            ("24 3 2", 1),
            ("5 10 3", 1),
            ("9876 17 13", 1),
            ("1000000 50 7", 2),
            ("1000000000 100 25", 2),
            ("500000000000 1 1", 2),
            ("1000000000000000 1 1", 2),
            ("999999999999999 1000000 1000000", 2),
            ("500000500000000 1000 1000", 2),
        ],
    },

    # 14. MP087
    {
        "id": "MP087",
        "title": "Tổng số kẹo của bạn thứ P khi chia tăng dần",
        "filename": "CHIAKEOTANGDANP.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi sinh hoạt đội thiếu niên tại phường Sơn Trà, cô phụ "
            "trách mang hộp gồm N viên kẹo trái cây chia vui cho K bạn ngồi "
            "vòng tròn đánh số từ 1 đến K. Cô phát tăng dần theo từng lượt: "
            "lượt 1 tặng 1 viên cho bạn 1, lượt 2 tặng 2 viên cho bạn 2, hết "
            "bạn K lại quay về bạn 1 và lượt t tặng t viên. Nếu hộp còn ít "
            "hơn t viên thì cô tặng hết phần dư cho bạn đến lượt rồi dừng. "
            "Bạn thứ P muốn tính nhanh tổng số kẹo mình nhận được."
        ),
        "requirement": (
            "Chia N viên kẹo cho K bạn đánh số 1..K theo vòng lặp: lượt thứ t "
            "(t = 1, 2, ...) phát t viên cho bạn có số hiệu (t - 1) % K + 1; "
            "nếu số kẹo còn lại ít hơn t thì phát hết cho bạn đến lượt và kết "
            "thúc. Tính tổng số kẹo mà bạn thứ P nhận được."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi ba số nguyên dương N, K và P cách nhau bởi "
            "dấu cách."
        ),
        "outputDesc": (
            "In ra một số nguyên không âm là tổng số kẹo bạn thứ P nhận được."
        ),
        "constraints": "1 <= N <= 10^12; 2 <= K <= 10^5; 1 <= P <= K.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 5000; 2 <= K <= 50; 1 <= P <= K.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 2 <= K <= 10^5; 1 <= P <= K.",
        ],
        "examples": [
            {
                "input": "11 3 2",
                "explanation": (
                    "Bốn lượt trọn vẹn đầu phát 1 + 2 + 3 + 4 = 10 viên lần lượt "
                    "cho các bạn 1, 2, 3, 1 và còn dư đúng 1 viên. Viên dư cuối "
                    "cùng thuộc về bạn số 2 ở lượt 5, nên tổng kẹo của bạn số 2 "
                    "là 2 + 1 = 3 viên."
                ),
            },
            {
                "input": "25 4 1",
                "explanation": (
                    "Sáu lượt trọn vẹn đầu dùng hết 1 + 2 + 3 + 4 + 5 + 6 = 21 "
                    "viên, còn dư 4 viên phát cho bạn số 3 ở lượt 7. Bạn số 1 "
                    "nhận kẹo ở lượt 1 (1 viên) và lượt 5 (5 viên), tổng cộng 6 viên."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương N, K và P trên cùng một dòng.",
            "Dùng tìm kiếm nhị phân tìm số lượt phát trọn vẹn lớn nhất t sao cho t * (t + 1) // 2 <= N, rồi tính lượng kẹo dư du = N - t * (t + 1) // 2.",
            "Tính số vòng trọn vẹn r = t // K và số lượt lẻ ở vòng cuối le = t % K; trong r vòng trọn vẹn, bạn P nhận tổng cấp số cộng r * P + K * r * (r - 1) // 2.",
            "Nếu P <= le thì bạn P nhận thêm lượt đầy r * K + P; nếu P == le + 1 thì bạn P nhận phần kẹo dư du; in tổng kết quả.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân số lượt trọn vẹn và cộng cấp số cộng theo vòng K bạn\n"
            "n, k, p = map(int, input().split())\n"
            "lo = 0\n"
            "hi = n\n"
            "while lo < hi:\n"
            "    mid = (lo + hi + 1) // 2\n"
            "    if mid * (mid + 1) // 2 <= n:\n"
            "        lo = mid\n"
            "    else:\n"
            "        hi = mid - 1\n"
            "du = n - lo * (lo + 1) // 2\n"
            "vong = lo // k\n"
            "le = lo % k\n"
            "ket_qua = vong * p + k * vong * (vong - 1) // 2\n"
            "if p <= le:\n"
            "    ket_qua += vong * k + p\n"
            "elif p == le + 1:\n"
            "    ket_qua += du\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n, k, p = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("11 3 2", 1),
            ("25 4 1", 1),
            ("1 5 3", 1),
            ("4950 37 19", 1),
            ("100000 100 50", 2),
            ("100000000 1000 1000", 2),
            ("500000000000 99991 12345", 2),
            ("1000000000000 100000 1", 2),
            ("999999999999 7 4", 2),
            ("123456789012 54321 54321", 2),
        ],
    },

    # ==================== NHÓM THUC-TE (7 BÀI) ====================

    # 15. TT081
    {
        "id": "TT081",
        "title": "Tính tiền mua xấp giấy kiểm tra cho học sinh",
        "filename": "MUAGIAYKIEMTRA.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu tháng này, trường tiểu học tại phường Thanh Khê chuẩn bị tổ "
            "chức kỳ kiểm tra định kỳ cuối học kỳ cho toàn bộ N học sinh các "
            "khối lớp. Để đảm bảo đủ giấy làm bài và giấy nháp, nhà trường dự "
            "kiến cấp phát cho mỗi em đúng K tờ giấy kiểm tra kẻ ngang. Tuy "
            "nhiên, cửa hàng văn phòng phẩm gần trường chỉ bán giấy theo từng "
            "xấp nguyên đóng gói sẵn đúng 100 tờ với đơn giá P nghìn đồng một "
            "xấp, không xé lẻ. Cô văn thư cần tính tổng số tiền ít nhất phải "
            "chi để mua đủ số giấy cho cả trường."
        ),
        "requirement": (
            "Trường có N học sinh, mỗi học sinh cần K tờ giấy kiểm tra. Giấy "
            "được bán theo xấp nguyên gồm 100 tờ với giá P nghìn đồng mỗi xấp. "
            "Tính số tiền ít nhất (đơn vị nghìn đồng) để mua đủ giấy."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi ba số nguyên dương N, K và P cách nhau bởi "
            "dấu cách."
        ),
        "outputDesc": (
            "In ra một số nguyên dương là tổng chi phí ít nhất (nghìn đồng) "
            "cần dùng để mua giấy."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= K <= 20; 1 <= P <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= K <= 20; 1 <= P <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= K <= 20; 1 <= P <= 1000.",
        ],
        "examples": [
            {
                "input": "35 4 45",
                "explanation": (
                    "Tổng số tờ giấy cần chuẩn bị cho 35 học sinh là 35 * 4 = 140 tờ. "
                    "Do mỗi xấp có 100 tờ nên phải mua ít nhất 2 xấp, tốn số tiền "
                    "2 * 45 = 90 nghìn đồng."
                ),
            },
            {
                "input": "50 6 38",
                "explanation": (
                    "Nhà trường cần tổng cộng 50 * 6 = 300 tờ giấy kiểm tra. Số "
                    "lượng này vừa tròn đúng 3 xấp nguyên nên tổng chi phí cần "
                    "trả là 3 * 38 = 114 nghìn đồng."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương N, K và P trên cùng một dòng.",
            "Tính tổng số tờ giấy cần dùng tong_to = N * K.",
            "Tính số xấp nguyên tối thiểu cần mua theo công thức làm tròn lên so_xap = (tong_to + 99) // 100.",
            "Nhân so_xap với đơn giá P rồi in ra tổng chi phí.",
        ],
        "solution": (
            "# Tính tổng số tờ cần phát, làm tròn lên theo xấp 100 tờ rồi nhân đơn giá\n"
            "n, k, p = map(int, input().split())\n"
            "tong_to = n * k\n"
            "so_xap = (tong_to + 99) // 100\n"
            "chi_phi = so_xap * p\n"
            "print(chi_phi)"
        ),
        "starterCode": (
            "n, k, p = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("35 4 45", 1),
            ("50 6 38", 1),
            ("1 1 25", 1),
            ("99 17 640", 1),
            ("250 8 55", 2),
            ("401 5 120", 2),
            ("1234 9 350", 2),
            ("5000 12 780", 2),
            ("9999 19 999", 2),
            ("10000 20 1000", 2),
        ],
    },

    # 16. TT082
    {
        "id": "TT082",
        "title": "Tính tổng điểm quy đổi và điểm trung bình học kỳ",
        "filename": "DIEMHESO123.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Kết thúc học kỳ một tại câu lạc bộ tin học phường Cẩm Lệ, thầy "
            "giáo tổng kết điểm rèn luyện của từng học sinh theo thang điểm "
            "100. Mỗi em có ba cột điểm gồm điểm thường xuyên A (hệ số 1), "
            "điểm giữa kỳ B (hệ số 2) và điểm cuối kỳ C (hệ số 3). Để in "
            "phiếu báo gửi phụ huynh, thầy cần ghi cả tổng điểm quy đổi lẫn "
            "điểm trung bình nguyên làm tròn xuống. Bạn Gia Bảo giúp lớp lập "
            "công thức tính nhanh hai chỉ số này cho từng bạn."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B, C lần lượt là điểm thường xuyên (hệ "
            "số 1), điểm giữa kỳ (hệ số 2) và điểm cuối kỳ (hệ số 3). Tính "
            "tổng điểm quy đổi A + 2 * B + 3 * C và điểm trung bình làm tròn "
            "xuống (A + 2 * B + 3 * C) // 6."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi ba số nguyên dương A, B và C cách nhau bởi "
            "dấu cách."
        ),
        "outputDesc": (
            "In ra hai số nguyên cách nhau bởi dấu cách: tổng điểm quy đổi và "
            "điểm trung bình làm tròn xuống."
        ),
        "constraints": "1 <= A, B, C <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 50.",
            "Subtest 2 (60%): 1 <= A, B, C <= 100.",
        ],
        "examples": [
            {
                "input": "80 85 90",
                "explanation": (
                    "Tổng điểm quy đổi theo ba hệ số 1, 2, 3 là "
                    "80 + 2 * 85 + 3 * 90 = 80 + 170 + 270 = 520. Chia lấy phần "
                    "nguyên cho tổng hệ số 6 ta được 520 // 6 = 86, nên in 520 86."
                ),
            },
            {
                "input": "42 36 48",
                "explanation": (
                    "Tổng điểm sau khi nhân hệ số bằng 42 + 2 * 36 + 3 * 48 = 258. "
                    "Vì 258 chia hết cho 6 được đúng 43 nên điểm trung bình làm "
                    "tròn xuống là 43 và kết quả là 258 43."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên A, B, C trên một dòng.",
            "Tính tổng điểm quy đổi theo hệ số bằng tong = A + 2 * B + 3 * C.",
            "Tính điểm trung bình làm tròn xuống bằng trung_binh = tong // 6 rồi in tong và trung_binh.",
        ],
        "solution": (
            "# Nhân từng cột điểm với hệ số 1, 2, 3 rồi chia lấy phần nguyên cho 6\n"
            "a, b, c = map(int, input().split())\n"
            "tong = a + 2 * b + 3 * c\n"
            "tb = tong // 6\n"
            "print(tong, tb)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("42 36 48", 1),
            ("15 20 25", 1),
            ("1 1 1", 1),
            ("49 50 47", 1),
            ("80 85 90", 2),
            ("60 72 81", 2),
            ("95 88 92", 2),
            ("100 100 100", 2),
            ("55 99 63", 2),
            ("77 84 91", 2),
        ],
    },

    # 17. TT083
    {
        "id": "TT083",
        "title": "Chọn phương án mua nước suối tiết kiệm nhất",
        "filename": "CHONPANUOC.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho hội khỏe Phù Đổng cấp trường tại phường Liên Chiểu, "
            "ban hậu cần cần đặt mua ít nhất N chai nước khoáng để phát cho "
            "các vận động viên nhí. Siêu thị gần trường đưa ra ba gói bán hàng "
            "riêng biệt và chỉ áp dụng đúng một hình thức cho cả đơn hàng: "
            "phương án A mua lẻ từng chai giá P1 nghìn, phương án B mua nguyên "
            "lốc 6 chai giá P2 nghìn và phương án C mua nguyên thùng 24 chai "
            "giá P3 nghìn. Nếu nhiều phương án cùng thấp nhất thì ưu tiên chọn "
            "theo thứ tự A rồi đến B."
        ),
        "requirement": (
            "Cần mua ít nhất N chai nước theo duy nhất một trong ba phương án: "
            "A (mua lẻ 1 chai giá P1), B (mua nguyên lốc 6 chai giá P2), hoặc "
            "C (mua nguyên thùng 24 chai giá P3). Xác định và in tên phương án "
            "(A, B hoặc C) có tổng chi phí nhỏ nhất, bằng giá ưu tiên A rồi B."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi bốn số nguyên dương N, P1, P2 và P3 cách "
            "nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra một chữ cái duy nhất là A, B hoặc C tương ứng với phương "
            "án tiết kiệm nhất."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= P1, P2, P3 <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= P1, P2, P3 <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= P1, P2, P3 <= 10^5.",
        ],
        "examples": [
            {
                "input": "10 5 24 95",
                "explanation": (
                    "Phương án A mua 10 chai tốn 10 * 5 = 50 nghìn; phương án B "
                    "cần mua 2 lốc 6 chai tốn 2 * 24 = 48 nghìn; phương án C mua "
                    "1 thùng 24 chai tốn 95 nghìn. Chi phí nhỏ nhất là 48 nghìn "
                    "ứng với phương án B."
                ),
            },
            {
                "input": "20 6 30 90",
                "explanation": (
                    "Mua lẻ theo phương án A tốn 20 * 6 = 120 nghìn, mua 4 lốc "
                    "theo phương án B tốn 4 * 30 = 120 nghìn, còn mua 1 thùng "
                    "theo phương án C chỉ tốn đúng 90 nghìn. Do đó chọn phương án C."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên dương N, P1, P2 và P3 trên cùng một dòng.",
            "Tính chi phí của từng phương án: gia_a = N * P1, gia_b = ((N + 5) // 6) * P2 và gia_c = ((N + 23) // 24) * P3.",
            "Khởi tạo phương án tốt nhất là 'A' với mức giá gia_a; chỉ cập nhật sang 'B' khi gia_b nhỏ hơn chặt giá tốt nhất hiện tại, và chỉ cập nhật sang 'C' khi gia_c nhỏ hơn chặt giá tốt nhất hiện tại.",
            "In ra tên phương án tối ưu.",
        ],
        "solution": (
            "# Tính tổng chi phí làm tròn lên cho từng phương án và so sánh theo thứ tự A, B, C\n"
            "n, p1, p2, p3 = map(int, input().split())\n"
            "gia_a = n * p1\n"
            "gia_b = ((n + 5) // 6) * p2\n"
            "gia_c = ((n + 23) // 24) * p3\n"
            "chon = 'A'\n"
            "min_gia = gia_a\n"
            "if gia_b < min_gia:\n"
            "    min_gia = gia_b\n"
            "    chon = 'B'\n"
            "if gia_c < min_gia:\n"
            "    min_gia = gia_c\n"
            "    chon = 'C'\n"
            "print(chon)"
        ),
        "starterCode": (
            "n, p1, p2, p3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 5 24 95", 1),
            ("20 6 30 90", 1),
            ("6 5 30 120", 1),
            ("120 4 22 88", 1),
            ("500 10 55 210", 2),
            ("1000 8 49 200", 2),
            ("2401 5 28 115", 2),
            ("10000 12 72 288", 2),
            ("54321 7 40 160", 2),
            ("100000 1000 5800 23000", 2),
        ],
    },

    # 18. TT084
    {
        "id": "TT084",
        "title": "Tính tổng cước vận chuyển hàng theo ba bậc cân nặng",
        "filename": "CUOCVANCHUYEN3BAC.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tuần này, trạm sách yêu thương đặt tại phường Ngũ Hành Sơn "
            "đóng gói N thùng sách giáo khoa cũ gửi tặng các bạn nhỏ vùng núi. "
            "Đơn vị chuyển phát áp dụng biểu phí ba bậc lũy tiến tính riêng "
            "cho từng thùng hàng theo số ki-lô-gam nguyên w_i: hai ki-lô-gam "
            "đầu tiên thu trọn gói 20 nghìn đồng (kể cả thùng chỉ nặng 1 kg), "
            "từ ki-lô-gam thứ 3 đến thứ 10 tính thêm 8 nghìn đồng mỗi ki-lô-gam, "
            "và từ ki-lô-gam thứ 11 trở đi tính thêm 5 nghìn đồng mỗi ki-lô-gam. "
            "Nhóm tình nguyện muốn cộng nhanh tổng cước phí cho cả N thùng sách."
        ),
        "requirement": (
            "Cho N kiện hàng có cân nặng nguyên dương lần lượt là w_1, ..., w_N "
            "(kg). Cước phí từng kiện tính theo 3 bậc: 2 kg đầu cố định 20 "
            "nghìn (dù nặng 1 hay 2 kg), từ kg thứ 3 đến kg thứ 10 thêm 8 nghìn/kg, "
            "từ kg thứ 11 trở đi thêm 5 nghìn/kg. Tính tổng tiền cước cả N kiện."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "w_1, w_2, ..., w_N cách nhau bởi dấu cách là cân nặng từng kiện."
        ),
        "outputDesc": (
            "In ra một số nguyên dương là tổng tiền cước vận chuyển (nghìn "
            "đồng) của toàn bộ N kiện hàng."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= w_i <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= w_i <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= w_i <= 100.",
        ],
        "examples": [
            {
                "input": "3\n1 5 12",
                "explanation": (
                    "Kiện nặng 1 kg chịu phí cố định 20 nghìn; kiện nặng 5 kg tốn "
                    "20 + (5 - 2) * 8 = 44 nghìn; kiện nặng 12 kg tốn "
                    "20 + 8 * 8 + (12 - 10) * 5 = 94 nghìn. Tổng cước phí của cả "
                    "ba kiện là 20 + 44 + 94 = 158 nghìn đồng."
                ),
            },
            {
                "input": "4\n2 10 11 3",
                "explanation": (
                    "Bốn kiện hàng có mức cước lần lượt là 20 nghìn (2 kg), "
                    "20 + 8 * 8 = 84 nghìn (10 kg), 84 + 1 * 5 = 89 nghìn (11 kg) "
                    "và 20 + 1 * 8 = 28 nghìn (3 kg). Cộng cả bốn khoản lại được "
                    "20 + 84 + 89 + 28 = 221 nghìn đồng."
                ),
            },
        ],
        "steps": [
            "Đọc số kiện hàng N ở dòng 1 và danh sách cân nặng w ở dòng 2.",
            "Khởi tạo biến tong_cuoc = 0 và duyệt lần lượt từng cân nặng x trong danh sách.",
            "Nếu x <= 2 thì cước là 20; nếu 3 <= x <= 10 thì cước là 20 + (x - 2) * 8; nếu x >= 11 thì cước là 84 + (x - 10) * 5.",
            "Cộng cước từng kiện vào tong_cuoc và in ra kết quả cuối cùng.",
        ],
        "solution": (
            "# Áp dụng biểu giá 3 bậc cho từng kiện hàng rồi cộng dồn tổng cước\n"
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "tong_cuoc = 0\n"
            "for w in ds:\n"
            "    if w <= 2:\n"
            "        cuoc = 20\n"
            "    elif w <= 10:\n"
            "        cuoc = 20 + (w - 2) * 8\n"
            "    else:\n"
            "        cuoc = 84 + (w - 10) * 5\n"
            "    tong_cuoc += cuoc\n"
            "print(tong_cuoc)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n1 5 12", 1),
            ("4\n2 10 11 3", 1),
            ("1\n100", 1),
            (
                "40\n" + " ".join(str(1 + (i * 17) % 100) for i in range(40)),
                1,
            ),
            (
                "200\n" + " ".join(str(1 + (i * 7) % 15) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(1 + (i * 23) % 100) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(100 if i % 3 == 0 else (2 if i % 3 == 1 else 10)) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1 + (i * 37) % 50) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(1 + (i * 53) % 100) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(11 + (i * 41) % 90) for i in range(1200)),
                2,
            ),
        ],
    },

    # 19. TT085
    {
        "id": "TT085",
        "title": "Thống kê khen thưởng và tìm lớp dẫn đầu toàn trường",
        "filename": "THONGKEKHENTHUONG.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Cuối năm học, ban thi đua trường tiểu học tại phường Hòa Xuân "
            "tổng hợp danh sách khen thưởng từ tất cả N lớp học đánh số từ 1 "
            "đến N để in giấy khen kịp lễ bế giảng. Lớp thứ i báo cáo có đúng "
            "a_i bạn đạt danh hiệu học sinh xuất sắc và b_i bạn đạt danh hiệu "
            "học sinh tiêu biểu. Ban giám hiệu vừa cần biết tổng số giấy khen "
            "mỗi loại của toàn trường, vừa muốn tuyên dương mã lớp có tổng số "
            "bạn được khen thưởng cao nhất, ưu tiên mã lớp nhỏ hơn nếu nhiều "
            "lớp cùng đạt mức cao nhất."
        ),
        "requirement": (
            "Cho N lớp học (đánh số từ 1 đến N), lớp thứ i có a_i học sinh "
            "xuất sắc và b_i học sinh tiêu biểu. Tính tổng số học sinh xuất "
            "sắc toàn trường, tổng số học sinh tiêu biểu toàn trường và mã lớp "
            "(1-based) có tổng a_i + b_i lớn nhất (nếu bằng nhau chọn mã lớp "
            "nhỏ nhất)."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. N dòng tiếp theo, dòng thứ i ghi "
            "hai số nguyên dương a_i và b_i cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng 1 ghi hai số nguyên là tổng số bạn xuất sắc và tổng số bạn "
            "tiêu biểu toàn trường. Dòng 2 ghi mã lớp có tổng số bạn được khen "
            "thưởng lớn nhất."
        ),
        "constraints": "2 <= N <= 10^4; 1 <= a_i, b_i <= 100.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50; 1 <= a_i, b_i <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^4; 1 <= a_i, b_i <= 100.",
        ],
        "examples": [
            {
                "input": "3\n12 8\n15 10\n14 11",
                "explanation": (
                    "Tổng số bạn xuất sắc là 12 + 15 + 14 = 41 và tổng số bạn "
                    "tiêu biểu là 8 + 10 + 11 = 29. Tổng khen thưởng của ba lớp "
                    "lần lượt là 20, 25 và 25; hai lớp 2 và 3 cùng cao nhất bằng "
                    "25 nên chọn mã lớp nhỏ hơn là 2."
                ),
            },
            {
                "input": "4\n10 5\n8 9\n13 12\n11 9",
                "explanation": (
                    "Toàn trường có 10 + 8 + 13 + 11 = 42 bạn xuất sắc và "
                    "5 + 9 + 12 + 9 = 35 bạn tiêu biểu. Lớp 3 có tổng số bạn "
                    "được khen thưởng là 13 + 12 = 25, cao nhất trong bốn lớp nên "
                    "dòng hai in 3."
                ),
            },
        ],
        "steps": [
            "Đọc số lớp N và khởi tạo tong_xs = 0, tong_tb = 0, max_lop = -1, ma_lop = 1.",
            "Duyệt chỉ số lớp i từ 1 đến N: đọc cặp số a, b của lớp đó, cộng a vào tong_xs và b vào tong_tb.",
            "Tính tong_hien_tai = a + b; chỉ cập nhật max_lop và ma_lop = i khi tong_hien_tai > max_lop (so sánh lớn hơn chặt để giữ mã lớp nhỏ nhất khi bằng nhau).",
            "In tong_xs và tong_tb trên dòng 1, rồi in ma_lop trên dòng 2.",
        ],
        "solution": (
            "# Cộng dồn hai loại danh hiệu và cập nhật lớp dẫn đầu bằng so sánh lớn hơn chặt\n"
            "n = int(input())\n"
            "tong_xs = 0\n"
            "tong_tb = 0\n"
            "max_tong = -1\n"
            "lop_max = 1\n"
            "for i in range(1, n + 1):\n"
            "    a, b = map(int, input().split())\n"
            "    tong_xs += a\n"
            "    tong_tb += b\n"
            "    if a + b > max_tong:\n"
            "        max_tong = a + b\n"
            "        lop_max = i\n"
            "print(tong_xs, tong_tb)\n"
            "print(lop_max)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = []\n"
            "for i in range(n):\n"
            "    a, b = map(int, input().split())\n"
            "    ds.append((a, b))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n12 8\n15 10\n14 11", 1),
            ("4\n10 5\n8 9\n13 12\n11 9", 1),
            ("2\n20 20\n20 20", 1),
            (
                "35\n" + "\n".join(
                    f"{5 + (i * 13) % 30} {4 + (i * 17) % 25}"
                    for i in range(35)
                ),
                1,
            ),
            (
                "200\n" + "\n".join(
                    f"{10 + (i * 29) % 80} {10 + (i * 31) % 80}"
                    for i in range(200)
                ),
                2,
            ),
            (
                "400\n" + "\n".join(
                    f"{100 if i == 399 else 1 + (i * 19) % 90} {100 if i == 399 else 1 + (i * 23) % 90}"
                    for i in range(400)
                ),
                2,
            ),
            (
                "600\n" + "\n".join(
                    f"{50 + (i * 37) % 50} {50 + (i * 41) % 50}"
                    for i in range(600)
                ),
                2,
            ),
            (
                "800\n" + "\n".join(
                    f"{1 + (i * 53) % 100} {1 + (i * 47) % 100}"
                    for i in range(800)
                ),
                2,
            ),
            (
                "1000\n" + "\n".join(
                    f"{95 if i in (123, 456, 789) else 1 + (i * 11) % 80} {95 if i in (123, 456, 789) else 1 + (i * 13) % 80}"
                    for i in range(1000)
                ),
                2,
            ),
            (
                "1200\n" + "\n".join(
                    f"{1 + (i * 71) % 100} {1 + (i * 83) % 100}"
                    for i in range(1200)
                ),
                2,
            ),
        ],
    },

    # 20. TT086
    {
        "id": "TT086",
        "title": "Tính tiền thuê hội trường phân biệt ngày thường và cuối tuần",
        "filename": "THUEHOINGHIWEEKEND.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trung tâm văn hóa thiếu nhi tại xã Hòa Vang mở đợt triển lãm "
            "tranh vẽ và mô hình sáng tạo kéo dài suốt N ngày liên tiếp, bắt "
            "đầu từ ngày thứ W trong tuần (quy ước từ 2 ứng với Thứ Hai đến "
            "8 ứng với Chủ Nhật). Ban quản lý hội trường tính giá thuê theo "
            "hai khung riêng: mỗi ngày thường từ Thứ Hai đến Thứ Sáu có mức "
            "giá A nghìn đồng, còn hai ngày cuối tuần Thứ Bảy và Chủ Nhật có "
            "mức giá B nghìn đồng. Cô phụ trách tài chính cần tính nhanh tổng "
            "chi phí thuê hội trường cho cả kỳ triển lãm."
        ),
        "requirement": (
            "Thuê hội trường trong N ngày liên tiếp bắt đầu từ thứ W (2 <= W <= 8, "
            "trong đó 2..6 là ngày thường giá A nghìn/ngày, 7..8 là cuối tuần "
            "giá B nghìn/ngày). Tính tổng số tiền thuê hội trường phải trả."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi bốn số nguyên dương N, W, A và B cách nhau "
            "bởi dấu cách."
        ),
        "outputDesc": (
            "In ra một số nguyên dương là tổng chi phí thuê hội trường (nghìn "
            "đồng)."
        ),
        "constraints": "1 <= N <= 10^12; 2 <= W <= 8; 1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000; 2 <= W <= 8; 1 <= A, B <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 2 <= W <= 8; 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 6 100 150",
                "explanation": (
                    "Năm ngày liên tiếp bắt đầu từ Thứ Sáu (6) gồm: Thứ Sáu (6), "
                    "Thứ Bảy (7), Chủ Nhật (8), Thứ Hai (2) và Thứ Ba (3). Trong "
                    "đó có 3 ngày thường và 2 ngày cuối tuần, nên tổng tiền là "
                    "3 * 100 + 2 * 150 = 600 nghìn đồng."
                ),
            },
            {
                "input": "10 7 200 300",
                "explanation": (
                    "Trong 10 ngày có 1 tuần trọn vẹn (5 ngày thường, 2 ngày cuối "
                    "tuần) và 3 ngày lẻ bắt đầu từ Thứ Bảy gồm Thứ Bảy (7), Chủ "
                    "Nhật (8) và Thứ Hai (2). Tổng cộng có 6 ngày thường và 4 ngày "
                    "cuối tuần, chi phí đạt 6 * 200 + 4 * 300 = 2400 nghìn đồng."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên dương N, W, A và B trên một dòng.",
            "Tách N ngày thành so_tuan = N // 7 tuần trọn vẹn và ngay_le = N % 7 ngày lẻ còn dư; mỗi tuần trọn vẹn luôn có đúng 2 ngày cuối tuần nên khởi tạo cuoi_tuan = so_tuan * 2.",
            "Duyệt ngay_le ngày lẻ (tối đa 6 ngày) bằng chỉ số i từ 0 đến ngay_le - 1, xác định thứ trong tuần là thu = (W - 2 + i) % 7 + 2; nếu thu >= 7 thì tăng cuoi_tuan thêm 1.",
            "Tính ngay_thuong = N - cuoi_tuan rồi in tổng chi phí ngay_thuong * A + cuoi_tuan * B.",
        ],
        "solution": (
            "# Đếm số ngày cuối tuần qua chu kỳ 7 ngày trọn vẹn cộng tối đa 6 ngày lẻ\n"
            "n, w, a, b = map(int, input().split())\n"
            "so_tuan = n // 7\n"
            "ngay_le = n % 7\n"
            "cuoi_tuan = so_tuan * 2\n"
            "for i in range(ngay_le):\n"
            "    thu = (w - 2 + i) % 7 + 2\n"
            "    if thu >= 7:\n"
            "        cuoi_tuan += 1\n"
            "ngay_thuong = n - cuoi_tuan\n"
            "print(ngay_thuong * a + cuoi_tuan * b)"
        ),
        "starterCode": (
            "n, w, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 6 100 150", 1),
            ("10 7 200 300", 1),
            ("1 8 500 900", 1),
            ("999 4 1234 5678", 1),
            ("100000 2 500 800", 2),
            ("1000000000 5 1000 2500", 2),
            ("999999999999 8 750000 950000", 2),
            ("1000000000000 7 1000000 1000000", 2),
            ("123456789013 3 432100 876500", 2),
            ("700000000006 6 999999 123456", 2),
        ],
    },

    # 21. TT087
    {
        "id": "TT087",
        "title": "Thời gian ngắn nhất để N máy làm đủ K sản phẩm",
        "filename": "NCONGNHANSX.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Một xưởng in huy hiệu kỷ niệm ngày hội thiếu nhi tại xã Hòa Tiến "
            "vận hành đồng thời N chiếc máy ép nhựa đánh số từ 1 đến N. Do đời "
            "máy khác nhau nên máy thứ i cần đúng t_i phút liên tục mới hoàn "
            "thiện xong một chiếc huy hiệu, không tính sản phẩm dở dang khi "
            "chưa đủ chu kỳ. Tất cả các máy cùng khởi động từ thời điểm 0 để "
            "kịp giao đơn hàng gồm ít nhất K chiếc huy hiệu cho trường học. "
            "Quản đốc xưởng cần tìm số phút nguyên nhỏ nhất để đạt chỉ tiêu."
        ),
        "requirement": (
            "Có N máy chạy song song từ thời điểm 0, máy thứ i cần t_i phút "
            "để sản xuất 1 sản phẩm (trong T phút máy i làm được T // t_i sản "
            "phẩm). Tìm số phút nguyên dương T nhỏ nhất sao cho tổng số sản "
            "phẩm của cả N máy đạt ít nhất K."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số nguyên dương t_1, t_2, ..., t_N là thời gian hoàn "
            "thành một sản phẩm của từng máy."
        ),
        "outputDesc": (
            "In ra một số nguyên dương là số phút ít nhất cần thiết để sản xuất "
            "được ít nhất K sản phẩm."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= K <= 10^9; 1 <= t_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20; 1 <= K <= 200; 1 <= t_i <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= K <= 10^9; 1 <= t_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "3 7\n3 2 5",
                "explanation": (
                    "Sau 7 phút, ba máy làm được 7 // 3 + 7 // 2 + 7 // 5 = 2 + 3 + 1 = 6 "
                    "sản phẩm, chưa đủ 7. Sang phút thứ 8, tổng sản lượng tăng lên "
                    "8 // 3 + 8 // 2 + 8 // 5 = 2 + 4 + 1 = 7 sản phẩm, vừa đạt yêu cầu."
                ),
            },
            {
                "input": "2 10\n4 6",
                "explanation": (
                    "Ở phút 23, hai máy sản xuất được 23 // 4 + 23 // 6 = 5 + 3 = 8 "
                    "sản phẩm. Đến phút 24, máy một hoàn thành 6 sản phẩm và máy hai "
                    "hoàn thành 4 sản phẩm, tổng đúng 10 sản phẩm nên đáp án là 24."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, K và danh sách thời gian t gồm N phần tử.",
            "Nhận xét khi thời gian T tăng thì tổng sản lượng sum(T // t_i) không giảm, do đó có thể dùng tìm kiếm nhị phân theo kết quả T.",
            "Đặt khoảng tìm kiếm lo = 1 và hi = min(t) * K (vì riêng máy nhanh nhất chạy trong min(t) * K phút chắc chắn làm đủ K sản phẩm).",
            "Ở mỗi bước chọn mid = (lo + hi) // 2, duyệt danh sách cộng dồn mid // x (có thể dừng sớm khi đạt K); nếu đủ K thì thu hẹp hi = mid, ngược lại nâng lo = mid + 1; cuối cùng in lo.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân theo thời gian T để tổng sản lượng đạt ít nhất K\n"
            "n, k = map(int, input().split())\n"
            "ds = list(map(int, input().split()))\n"
            "lo = 1\n"
            "hi = min(ds) * k\n"
            "while lo < hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    lam_duoc = 0\n"
            "    for t in ds:\n"
            "        lam_duoc += mid // t\n"
            "        if lam_duoc >= k:\n"
            "            break\n"
            "    if lam_duoc >= k:\n"
            "        hi = mid\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "print(lo)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 7\n3 2 5", 1),
            ("2 10\n4 6", 1),
            ("1 50\n17", 1),
            (
                "15 180\n" + " ".join(str(5 + (i * 11) % 30) for i in range(15)),
                1,
            ),
            (
                "200 100000\n" + " ".join(str(10 + (i * 19) % 100) for i in range(200)),
                2,
            ),
            (
                "400 50000000\n" + " ".join(str(50 + (i * 37) % 500) for i in range(400)),
                2,
            ),
            (
                "600 1000000000\n" + " ".join(str(1000 + (i * 131) % 10000) for i in range(600)),
                2,
            ),
            (
                "800 999999999\n" + " ".join(str(1000000 if i > 0 else 1000) for i in range(800)),
                2,
            ),
            (
                "1000 500000000\n" + " ".join(str(1 + (i * 997) % 1000000) for i in range(1000)),
                2,
            ),
            (
                "1200 1000000000\n" + " ".join(str(500000 + (i * 401) % 500000) for i in range(1200)),
                2,
            ),
        ],
    },

    # ==================== NHÓM TOI-UU (7 BÀI) ====================

    # 22. TU081
    {
        "id": "TU081",
        "title": "Chọn hai thẻ có tổng chẵn lớn nhất",
        "filename": "TONGCHANMAX2SO.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại buổi sinh hoạt câu lạc bộ toán vui ở xã Bà Nà, cô giáo bày "
            "trên bàn N tấm thẻ mang các số nguyên dương a_1, a_2, ..., a_N "
            "để các bạn lớp năm thi ghép cặp. Mỗi người chơi được chọn đúng "
            "hai tấm thẻ nằm ở hai vị trí khác nhau sao cho tổng điểm ghi trên "
            "hai tấm thẻ phải là một số chẵn mới được tính thưởng. Với bộ thẻ "
            "có ít nhất ba tấm, luôn tồn tại cách chọn hợp lệ theo quy tắc "
            "chẵn lẻ. Bạn Ngọc Diệp muốn tìm tổng điểm chẵn cao nhất có thể."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương (N >= 3, luôn tồn tại cặp có tổng "
            "chẵn). Tìm tổng lớn nhất của hai phần tử ở hai vị trí khác nhau "
            "sao cho tổng của chúng là một số chẵn."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra một số nguyên dương là tổng chẵn lớn nhất của hai phần tử "
            "khác vị trí."
        ),
        "constraints": "3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n4 9 6 7 2",
                "explanation": (
                    "Tổng của hai số là số chẵn khi cả hai đều chẵn hoặc cả hai "
                    "đều lẻ. Hai số chẵn lớn nhất là 6 và 4 có tổng 10, còn hai "
                    "số lẻ lớn nhất là 9 và 7 có tổng 16, nên kết quả lớn nhất là 16."
                ),
            },
            {
                "input": "4\n12 5 18 10",
                "explanation": (
                    "Trong dãy chỉ có một số lẻ là 5 nên không ghép được cặp lẻ, "
                    "còn ba số chẵn là 12, 18 và 10. Hai số chẵn lớn nhất là 18 "
                    "và 12 cho tổng chẵn cao nhất bằng 18 + 12 = 30."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng phần tử N và danh sách số nguyên dương a.",
            "Nhận xét tổng hai số là chẵn khi và chỉ khi cả hai cùng chẵn hoặc cả hai cùng lẻ.",
            "Duyệt một vòng qua dãy a để tìm hai số chẵn lớn nhất (chan1 >= chan2) và hai số lẻ lớn nhất (le1 >= le2), khởi tạo các biến bằng -1.",
            "So sánh chan1 + chan2 (nếu chan2 > 0) và le1 + le2 (nếu le2 > 0), lấy giá trị lớn hơn rồi in ra.",
        ],
        "solution": (
            "# Tìm hai số chẵn lớn nhất và hai số lẻ lớn nhất trong một lượt duyệt O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "chan1 = -1\n"
            "chan2 = -1\n"
            "le1 = -1\n"
            "le2 = -1\n"
            "for x in a:\n"
            "    if x % 2 == 0:\n"
            "        if x >= chan1:\n"
            "            chan2 = chan1\n"
            "            chan1 = x\n"
            "        elif x > chan2:\n"
            "            chan2 = x\n"
            "    else:\n"
            "        if x >= le1:\n"
            "            le2 = le1\n"
            "            le1 = x\n"
            "        elif x > le2:\n"
            "            le2 = x\n"
            "ket_qua = 0\n"
            "if chan2 != -1 and chan1 + chan2 > ket_qua:\n"
            "    ket_qua = chan1 + chan2\n"
            "if le2 != -1 and le1 + le2 > ket_qua:\n"
            "    ket_qua = le1 + le2\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n4 9 6 7 2", 1),
            ("4\n12 5 18 10", 1),
            ("3\n99 100 101", 1),
            (
                "50\n" + " ".join(str(10 + (i * 37) % 500) for i in range(50)),
                1,
            ),
            (
                "200\n" + " ".join(str(2 * ((i * 53) % 10000 + 1)) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(2 * ((i * 71) % 50000) + 1) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(1 + (i * 997) % 1000000) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1000000 if i in (100, 500) else 1 + (i * 17) % 999999) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(999999 if i in (250, 750) else 2 + (i * 38) % 999990) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(1 + (i * 12347) % 1000000) for i in range(1200)),
                2,
            ),
        ],
    },

    # 23. TU082
    {
        "id": "TU082",
        "title": "Làm được nhiều bài tập nhất và thời gian còn dư",
        "filename": "LAMNHIEUVIECDU.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ bảy, bạn Quốc Anh tại phường Hải Châu ngồi vào bàn ôn "
            "tập với danh sách N bài luyện tập toán rời rạc đã ghi sẵn thời "
            "lượng làm bài a_i phút cho từng bài. Trước giờ đi tập bơi, Quốc "
            "Anh chỉ còn quỹ thời gian đúng T phút và muốn hoàn thành được số "
            "lượng bài tập nhiều nhất có thể. Bằng cách ưu tiên giải các bài "
            "ngắn trước theo thứ tự thời gian tăng dần, bạn vừa hoàn thành tối "
            "đa bài tập vừa giữ lại nhiều phút nghỉ ngơi nhất. Quốc Anh cần "
            "biết số bài làm xong cùng số phút còn dư sau đó."
        ),
        "requirement": (
            "Cho N bài tập với thời gian làm lần lượt là a_1, ..., a_N phút và "
            "quỹ thời gian T phút. Khi ưu tiên chọn các bài tốn ít thời gian "
            "nhất theo thứ tự tăng dần để làm được nhiều bài nhất, tính số bài "
            "tối đa làm được và số phút còn dư tương ứng."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và T cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N là thời gian hoàn "
            "thành từng bài tập."
        ),
        "outputDesc": (
            "In ra hai số nguyên cách nhau bởi dấu cách: số bài tập tối đa làm "
            "được và số phút còn dư lớn nhất."
        ),
        "constraints": "2 <= N <= 10^5; 1 <= T <= 10^6; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= T <= 10^6; 1 <= a_i <= 10^5.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= T <= 10^6; 1 <= a_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "5 20\n12 4 7 5 9",
                "explanation": (
                    "Sắp xếp thời gian tăng dần được [4, 5, 7, 9, 12]. Ba bài "
                    "ngắn nhất tốn 4 + 5 + 7 = 16 phút, không đủ thêm bài thứ tư "
                    "tốn 9 phút, nên làm được tối đa 3 bài và còn dư 20 - 16 = 4 phút."
                ),
            },
            {
                "input": "4 35\n15 8 10 14",
                "explanation": (
                    "Thứ tự thời gian tăng dần là [8, 10, 14, 15]. Ba bài đầu "
                    "tiêu tốn 8 + 10 + 14 = 32 phút nằm trong quỹ 35 phút, còn "
                    "bài cuối vượt hạn nên làm tối đa 3 bài và dư 35 - 32 = 3 phút."
                ),
            },
        ],
        "steps": [
            "Đọc N, T ở dòng 1 và danh sách thời gian a ở dòng 2.",
            "Sắp xếp danh sách a theo thứ tự tăng dần để luôn ưu tiên làm bài ngắn nhất trước.",
            "Khởi tạo so_bai = 0 và da_dung = 0; duyệt lần lượt từng thời gian x trong danh sách đã sắp xếp, nếu da_dung + x <= T thì cộng x vào da_dung và tăng so_bai lên 1, ngược lại dừng vòng lặp.",
            "In ra so_bai và thời gian dư T - da_dung.",
        ],
        "solution": (
            "# Sắp xếp thời gian làm bài tăng dần rồi chọn tham lam cho đến khi hết quỹ T\n"
            "n, t = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "so_bai = 0\n"
            "da_dung = 0\n"
            "for x in a:\n"
            "    if da_dung + x <= t:\n"
            "        da_dung += x\n"
            "        so_bai += 1\n"
            "    else:\n"
            "        break\n"
            "print(so_bai, t - da_dung)"
        ),
        "starterCode": (
            "n, t = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 20\n12 4 7 5 9", 1),
            ("4 35\n15 8 10 14", 1),
            ("3 5\n10 20 30", 1),
            (
                "40 500\n" + " ".join(str(5 + (i * 23) % 60) for i in range(40)),
                1,
            ),
            (
                "200 2500\n" + " ".join(str(10 + (i * 37) % 100) for i in range(200)),
                2,
            ),
            (
                "400 10000\n" + " ".join(str(20 + (i * 53) % 200) for i in range(400)),
                2,
            ),
            (
                "600 50000\n" + " ".join(str(100 + (i * 71) % 500) for i in range(600)),
                2,
            ),
            (
                "800 200000\n" + " ".join(str(50 + (i * 97) % 1000) for i in range(800)),
                2,
            ),
            (
                "1000 1000000\n" + " ".join(str(500 + (i * 199) % 5000) for i in range(1000)),
                2,
            ),
            (
                "1200 750000\n" + " ".join(str(1000 + (i * 313) % 20000) for i in range(1200)),
                2,
            ),
        ],
    },

    # 24. TU083
    {
        "id": "TU083",
        "title": "Xếp ba lô không giới hạn số lượng từng loại vật phẩm",
        "filename": "BALOVOHAN.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trước chuyến dã ngoại cắm trại cuối tuần tại bán đảo thuộc phường "
            "Sơn Trà, đội thiếu niên được chọn các túi thực phẩm dinh dưỡng từ "
            "N loại khác nhau tại kho tiếp tế. Mỗi gói thuộc loại thứ i có cân "
            "nặng w_i gam và cung cấp giá trị năng lượng v_i điểm, đồng thời "
            "kho có sẵn rất nhiều gói nên mỗi loại được phép lấy bao nhiêu gói "
            "tùy thích. Chiếc ba lô chung của đội chịu tải tối đa đúng W gam. "
            "Đội trưởng Thanh Trúc muốn chọn cách xếp đồ sao cho tổng điểm "
            "năng lượng mang theo đạt lớn nhất."
        ),
        "requirement": (
            "Có N loại vật phẩm, loại thứ i nặng w_i và có giá trị v_i (mỗi "
            "loại có thể chọn nhiều lần không giới hạn). Với chiếc ba lô có "
            "sức chứa tối đa W, tìm tổng giá trị lớn nhất của các vật phẩm "
            "xếp vào ba lô."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và W cách nhau bởi dấu cách. "
            "N dòng tiếp theo, mỗi dòng ghi hai số nguyên dương w_i và v_i là "
            "khối lượng và giá trị của loại vật phẩm thứ i."
        ),
        "outputDesc": (
            "In ra một số nguyên không âm là tổng giá trị lớn nhất có thể mang "
            "theo trong ba lô."
        ),
        "constraints": "1 <= N <= 100; 1 <= W <= 5000; 1 <= w_i <= 500; 1 <= v_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 15; 1 <= W <= 200; 1 <= w_i <= 500; 1 <= v_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 100; 1 <= W <= 5000; 1 <= w_i <= 500; 1 <= v_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 10\n3 7\n4 10\n6 14",
                "explanation": (
                    "Với sức chứa 10, phương án chọn hai gói loại 1 (nặng 6, giá "
                    "trị 14) cùng một gói loại 2 (nặng 4, giá trị 10) dùng vừa "
                    "khít 10 đơn vị cân nặng. Tổng điểm năng lượng đạt 14 + 10 = 24, "
                    "cao hơn mọi cách ghép khác như chọn một gói loại 3 và một gói "
                    "loại 2."
                ),
            },
            {
                "input": "2 11\n3 8\n5 13",
                "explanation": (
                    "Chọn hai gói loại 1 và một gói loại 2 cho tổng khối lượng "
                    "3 + 3 + 5 = 11 và tổng giá trị 8 + 8 + 13 = 29. Các tổ hợp "
                    "khác như ba gói loại 1 (24) hay hai gói loại 2 (26) đều thấp "
                    "hơn nên đáp án là 29."
                ),
            },
        ],
        "steps": [
            "Đọc số loại vật phẩm N, sức chứa ba lô W và danh sách N cặp (w_i, v_i).",
            "Khởi tạo mảng quy hoạch động dp kích thước W + 1 toàn số 0, với dp[c] là tổng giá trị lớn nhất đạt được khi dùng sức chứa tối đa c.",
            "Duyệt từng loại vật phẩm (w, v): duyệt sức chứa c theo chiều xuôi từ w đến W (duyệt xuôi cho phép dùng lại cùng một loại nhiều lần) và cập nhật dp[c] = max(dp[c], dp[c - w] + v).",
            "Sau khi xét hết N loại vật phẩm, in ra giá trị dp[W].",
        ],
        "solution": (
            "# Quy hoạch động ba lô vô hạn theo từng mức sức chứa từ 1 đến W\n"
            "n, cap = map(int, input().split())\n"
            "can_nang = []\n"
            "gia_tri = []\n"
            "for i in range(n):\n"
            "    w, v = map(int, input().split())\n"
            "    can_nang.append(w)\n"
            "    gia_tri.append(v)\n"
            "dp = [0] * (cap + 1)\n"
            "for c in range(1, cap + 1):\n"
            "    tot_nhat = dp[c - 1]\n"
            "    for i in range(n):\n"
            "        w = can_nang[i]\n"
            "        if w <= c:\n"
            "            thu = dp[c - w] + gia_tri[i]\n"
            "            if thu > tot_nhat:\n"
            "                tot_nhat = thu\n"
            "    dp[c] = tot_nhat\n"
            "print(dp[cap])"
        ),
        "starterCode": (
            "n, cap = map(int, input().split())\n"
            "vat = []\n"
            "for i in range(n):\n"
            "    w, v = map(int, input().split())\n"
            "    vat.append((w, v))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 10\n3 7\n4 10\n6 14", 1),
            ("2 11\n3 8\n5 13", 1),
            ("2 5\n10 50\n8 40", 1),
            (
                "12 180\n" + "\n".join(
                    f"{7 + (i * 11) % 35} {15 + (i * 29) % 120}"
                    for i in range(12)
                ),
                1,
            ),
            (
                "30 600\n" + "\n".join(
                    f"{10 + (i * 17) % 80} {50 + (i * 73) % 400}"
                    for i in range(30)
                ),
                2,
            ),
            (
                "40 1000\n" + "\n".join(
                    f"{15 + (i * 23) % 120} {100 + (i * 131) % 900}"
                    for i in range(40)
                ),
                2,
            ),
            (
                "50 1500\n" + "\n".join(
                    f"{20 + (i * 31) % 200} {200 + (i * 197) % 2000}"
                    for i in range(50)
                ),
                2,
            ),
            (
                "60 2000\n" + "\n".join(
                    f"{25 + (i * 43) % 300} {500 + (i * 311) % 5000}"
                    for i in range(60)
                ),
                2,
            ),
            (
                "70 2500\n" + "\n".join(
                    f"{30 + (i * 59) % 400} {1000 + (i * 419) % 8000}"
                    for i in range(70)
                ),
                2,
            ),
            (
                "80 3000\n" + "\n".join(
                    f"{11 + (i * 67) % 480} {800 + (i * 521) % 9200}"
                    for i in range(80)
                ),
                2,
            ),
        ],
    },

    # 25. TU084
    {
        "id": "TU084",
        "title": "Đường đi có tổng trọng số nhỏ nhất qua bảng ô vuông",
        "filename": "DUONGDITONGMIN.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, câu lạc bộ khoa học phường An Hải thử nghiệm xe "
            "tự hành mini đi qua bãi sỏi mô phỏng dạng bảng M hàng và N cột. "
            "Mỗi ô (i, j) ghi số nguyên dương a_ij biểu thị mức pin tiêu hao "
            "khi xe chạy qua đó. Xe xuất phát từ góc trên trái (1, 1) đến góc "
            "dưới phải (M, N), mỗi bước chỉ được rẽ sang phải hoặc đi xuống "
            "dưới. Bạn Trung Hiếu cần tìm tổng mức tiêu hao pin ít nhất trên "
            "hành trình hợp lệ."
        ),
        "requirement": (
            "Cho bảng số nguyên dương kích thước M x N. Xuất phát từ ô (1, 1) "
            "và kết thúc tại ô (M, N), mỗi bước chỉ được đi sang phải hoặc đi "
            "xuống dưới. Tìm tổng nhỏ nhất của tất cả các ô trên đường đi (bao "
            "gồm cả ô đầu và ô cuối)."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng ghi N số nguyên dương cách nhau bởi "
            "dấu cách là giá trị các ô của từng hàng."
        ),
        "outputDesc": (
            "In ra một số nguyên dương duy nhất là tổng nhỏ nhất của các ô "
            "trên đường đi từ (1, 1) đến (M, N)."
        ),
        "constraints": "1 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 10; 1 <= a_ij <= 10^4.",
            "Subtest 2 (60%): 1 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 3\n1 3 1\n1 5 1\n4 2 1",
                "explanation": (
                    "Đi theo lộ trình (1, 1) -> (1, 2) -> (1, 3) -> (2, 3) -> (3, 3) "
                    "thu được tổng các ô là 1 + 3 + 1 + 1 + 1 = 7. Mọi đường đi "
                    "khác như qua ô (2, 2) hay (3, 1) đều có tổng lớn hơn nên đáp "
                    "án là 7."
                ),
            },
            {
                "input": "2 4\n5 2 8 1\n3 4 1 2",
                "explanation": (
                    "Đường đi tối ưu là (1, 1) -> (1, 2) -> (2, 2) -> (2, 3) -> (2, 4) "
                    "với tổng giá trị 5 + 2 + 4 + 1 + 2 = 14. Đi thẳng xuống từ ô "
                    "đầu tốn 5 + 3 + 4 + 1 + 2 = 15, lớn hơn nên kết quả là 14."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước M, N và mảng hai chiều a gồm M hàng, mỗi hàng N số nguyên dương.",
            "Khởi tạo bảng quy hoạch động dp kích thước M x N, trong đó dp[i][j] là tổng nhỏ nhất khi đi từ ô (0, 0) tới ô (i, j).",
            "Tính giá trị cơ sở: dp[0][0] = a[0][0], dọc hàng đầu chỉ đến được từ trái nên dp[0][j] = dp[0][j - 1] + a[0][j], dọc cột đầu chỉ đến được từ trên nên dp[i][0] = dp[i - 1][0] + a[i][0].",
            "Với mọi ô (i, j) còn lại (i >= 1, j >= 1), tính dp[i][j] = min(dp[i - 1][j], dp[i][j - 1]) + a[i][j]; cuối cùng in dp[M - 1][N - 1].",
        ],
        "solution": (
            "# Quy hoạch động 2 chiều tìm đường đi tổng nhỏ nhất chỉ đi phải hoặc xuống\n"
            "m, n = map(int, input().split())\n"
            "a = []\n"
            "for i in range(m):\n"
            "    a.append(list(map(int, input().split())))\n"
            "dp = []\n"
            "for i in range(m):\n"
            "    dp.append([0] * n)\n"
            "dp[0][0] = a[0][0]\n"
            "for j in range(1, n):\n"
            "    dp[0][j] = dp[0][j - 1] + a[0][j]\n"
            "for i in range(1, m):\n"
            "    dp[i][0] = dp[i - 1][0] + a[i][0]\n"
            "for i in range(1, m):\n"
            "    for j in range(1, n):\n"
            "        if dp[i - 1][j] < dp[i][j - 1]:\n"
            "            dp[i][j] = dp[i - 1][j] + a[i][j]\n"
            "        else:\n"
            "            dp[i][j] = dp[i][j - 1] + a[i][j]\n"
            "print(dp[m - 1][n - 1])"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "a = []\n"
            "for i in range(m):\n"
            "    a.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 3\n1 3 1\n1 5 1\n4 2 1", 1),
            ("2 4\n5 2 8 1\n3 4 1 2", 1),
            ("1 5\n10 20 30 40 50", 1),
            (
                "8 8\n" + "\n".join(
                    " ".join(str(1 + (r * 19 + c * 23) % 50) for c in range(8))
                    for r in range(8)
                ),
                1,
            ),
            (
                "20 20\n" + "\n".join(
                    " ".join(str(10 + (r * 31 + c * 17) % 200) for c in range(20))
                    for r in range(20)
                ),
                2,
            ),
            (
                "30 35\n" + "\n".join(
                    " ".join(str(1 + (r * 43 + c * 29) % 1000) for c in range(35))
                    for r in range(30)
                ),
                2,
            ),
            (
                "40 40\n" + "\n".join(
                    " ".join(str(1 if r == c or r == c + 1 else 5000) for c in range(40))
                    for r in range(40)
                ),
                2,
            ),
            (
                "50 50\n" + "\n".join(
                    " ".join(str(1 + (r * 97 + c * 53) % 10000) for c in range(50))
                    for r in range(50)
                ),
                2,
            ),
            (
                "60 55\n" + "\n".join(
                    " ".join(str(100 + (r * 71 + c * 83) % 9000) for c in range(55))
                    for r in range(60)
                ),
                2,
            ),
            (
                "70 70\n" + "\n".join(
                    " ".join(str(1 + (r * 131 + c * 107) % 9999) for c in range(70))
                    for r in range(70)
                ),
                2,
            ),
        ],
    },

    # 26. TU085
    {
        "id": "TU085",
        "title": "Mua được nhiều gói kẹo nhất trong ngân sách M",
        "filename": "MUAKIEUNHIEULOAI.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhân dịp liên hoan cuối học kỳ, lớp 5C tại phường Thanh Khê cử "
            "đại diện mang quỹ lớp gồm đúng M đồng ra cửa hàng bánh kẹo gần "
            "trường mua quà phát cho các bạn. Cửa hàng hiện bày bán N loại "
            "kẹo khác nhau, trong đó loại thứ i niêm yết giá p_i đồng mỗi gói "
            "và trên kệ chỉ còn tối đa c_i gói có sẵn. Không phân biệt hương "
            "vị, ban cán sự lớp muốn mua về tổng số lượng gói kẹo nhiều nhất "
            "có thể mà tổng tiền không vượt quá M đồng. Bạn Thùy Trang cần "
            "tính ngay số gói tối đa có thể mua."
        ),
        "requirement": (
            "Cửa hàng có N loại kẹo, loại thứ i có giá p_i đồng/gói và số "
            "lượng tồn kho là c_i gói. Với ngân sách M đồng, tìm tổng số gói "
            "kẹo nhiều nhất có thể mua."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và M cách nhau bởi dấu cách. "
            "N dòng tiếp theo, mỗi dòng ghi hai số nguyên dương p_i và c_i là "
            "giá mỗi gói và số gói có sẵn của loại thứ i."
        ),
        "outputDesc": (
            "In ra một số nguyên không âm là tổng số gói kẹo nhiều nhất có "
            "thể mua."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= M <= 10^15; 1 <= p_i, c_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= M <= 10^5; 1 <= p_i, c_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= M <= 10^15; 1 <= p_i, c_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "3 25\n8 4\n3 5\n5 3",
                "explanation": (
                    "Ưu tiên mua loại rẻ nhất trước: lấy hết 5 gói giá 3 đồng hết "
                    "15 đồng (còn 10 đồng), sau đó mua thêm 2 gói giá 5 đồng hết "
                    "đúng 10 đồng. Tổng cộng mua được tối đa 5 + 2 = 7 gói kẹo."
                ),
            },
            {
                "input": "4 62\n12 5\n4 3\n7 4\n20 2",
                "explanation": (
                    "Lần lượt mua hết 3 gói giá 4 đồng (tốn 12 đồng, còn 50 đồng) "
                    "và 4 gói giá 7 đồng (tốn 28 đồng, còn 22 đồng). Với 22 đồng "
                    "còn lại chỉ mua thêm được 1 gói giá 12 đồng, nên tổng số gói "
                    "mua được tối đa là 3 + 4 + 1 = 8 gói."
                ),
            },
        ],
        "steps": [
            "Đọc N, ngân sách M và lưu N cặp (p_i, c_i) vào danh sách ke_hang.",
            "Sắp xếp danh sách ke_hang tăng dần theo giá p_i để luôn mua loại kẹo rẻ nhất trước.",
            "Duyệt từng cặp (gia, ton) trong danh sách: số gói mua được tối đa cho loại này là mua = min(ton, M // gia), cộng mua vào tong_goi và trừ M đi mua * gia.",
            "Nếu số tiền còn lại M < gia thì có thể dừng sớm vòng lặp; cuối cùng in tong_goi.",
        ],
        "solution": (
            "# Sắp xếp các loại kẹo theo đơn giá tăng dần rồi mua tham lam từng loại\n"
            "n, m = map(int, input().split())\n"
            "ke_hang = []\n"
            "for i in range(n):\n"
            "    p, c = map(int, input().split())\n"
            "    ke_hang.append((p, c))\n"
            "ke_hang.sort()\n"
            "tong_goi = 0\n"
            "for gia, ton in ke_hang:\n"
            "    if m < gia:\n"
            "        break\n"
            "    co_the = m // gia\n"
            "    if co_the > ton:\n"
            "        co_the = ton\n"
            "    tong_goi += co_the\n"
            "    m -= co_the * gia\n"
            "print(tong_goi)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "ke_hang = []\n"
            "for i in range(n):\n"
            "    p, c = map(int, input().split())\n"
            "    ke_hang.append((p, c))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 25\n8 4\n3 5\n5 3", 1),
            ("4 62\n12 5\n4 3\n7 4\n20 2", 1),
            ("2 5\n10 3\n20 4", 1),
            (
                "40 50000\n" + "\n".join(
                    f"{50 + (i * 137) % 900} {5 + (i * 19) % 40}"
                    for i in range(40)
                ),
                1,
            ),
            (
                "200 10000000000\n" + "\n".join(
                    f"{1000 + (i * 997) % 100000} {100 + (i * 53) % 5000}"
                    for i in range(200)
                ),
                2,
            ),
            (
                "400 1000000000000\n" + "\n".join(
                    f"{50000 + (i * 12347) % 10000000} {1000 + (i * 701) % 100000}"
                    for i in range(400)
                ),
                2,
            ),
            (
                "600 1000000000000000\n" + "\n".join(
                    f"{1000000 + (i * 99991) % 100000000} {100000 + (i * 401) % 1000000}"
                    for i in range(600)
                ),
                2,
            ),
            (
                "800 500000000000000\n" + "\n".join(
                    f"{1 + (i * 777773) % 1000000000} {1000000 + (i * 333331) % 100000000}"
                    for i in range(800)
                ),
                2,
            ),
            (
                "1000 999999999999999\n" + "\n".join(
                    f"{1000000000 if i % 5 == 0 else 100 + (i * 100003) % 10000000} {1000000000 if i % 7 == 0 else 5000 + (i * 809) % 500000}"
                    for i in range(1000)
                ),
                2,
            ),
            (
                "1200 250000000000000\n" + "\n".join(
                    f"{500 + (i * 524287) % 50000000} {10000 + (i * 65537) % 2000000}"
                    for i in range(1200)
                ),
                2,
            ),
        ],
    },

    # 27. TU086
    {
        "id": "TU086",
        "title": "Chọn bánh tổng giá trị lớn nhất không có ba chiếc kề nhau",
        "filename": "CHONKHONG3KE.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên khay gỗ dài trong hội chợ ẩm thực thiếu nhi tại phường Cẩm "
            "Lệ bày sẵn N chiếc bánh ngọt xếp thành một hàng thẳng, chiếc thứ "
            "i mang điểm ngon a_i. Trò chơi thưởng bánh đặt ra quy định thú vị "
            "để tránh ăn quá nhiều đồ ngọt cùng lúc: người chơi được tự do lấy "
            "một số chiếc bánh nhưng tuyệt đối không được chọn cả ba chiếc "
            "đứng liên tiếp nhau trên khay (được phép chọn hai chiếc nằm sát "
            "cạnh nhau). Bạn Phương Thảo muốn tìm tổng điểm ngon lớn nhất mà "
            "một người chơi có thể đạt được."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Hãy chọn một "
            "tập con các phần tử sao cho không có 3 phần tử nào ở 3 vị trí "
            "liên tiếp cùng được chọn (vẫn được chọn 2 phần tử kề nhau) và "
            "tổng giá trị các phần tử được chọn là lớn nhất."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra một số nguyên dương là tổng giá trị lớn nhất có thể đạt "
            "được."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20; 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5\n6 5 10 8 7",
                "explanation": (
                    "Nếu bỏ chiếc bánh thứ ba (giá trị 10) và chọn hai cặp còn "
                    "lại là (6, 5) cùng (8, 7), ta không vi phạm quy tắc 3 chiếc "
                    "liền kề và nhận được 6 + 5 + 8 + 7 = 26 điểm. Mọi cách chọn "
                    "hợp lệ khác như chọn các vị trí 1, 3, 4 (tổng 24) hoặc 1, 2, "
                    "4 (tổng 19) đều nhỏ hơn, nên kết quả là 26."
                ),
            },
            {
                "input": "4\n10 20 15 30",
                "explanation": (
                    "Do không được lấy cả ba chiếc liên tiếp, ta cần bỏ ít nhất "
                    "một chiếc trong bốn chiếc bánh. Phương án bỏ chiếc thứ ba "
                    "(giá trị 15) để lấy các chiếc ở vị trí 1, 2 và 4 cho tổng "
                    "điểm cao nhất bằng 10 + 20 + 30 = 60."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng phần tử N và dãy giá trị a.",
            "Dùng quy hoạch động ba trạng thái tại mỗi bước: dp0 là tổng lớn nhất khi không chọn phần tử hiện tại, dp1 là tổng lớn nhất khi chọn phần tử hiện tại và bỏ phần tử ngay trước, dp2 là tổng lớn nhất khi chọn cả phần tử hiện tại lẫn phần tử ngay trước.",
            "Khởi tạo dp0 = 0, dp1 = 0, dp2 = 0; với mỗi giá trị x trong dãy, tính mới: moi0 = max(dp0, dp1, dp2), moi1 = dp0 + x, moi2 = dp1 + x rồi gán lại.",
            "Sau khi duyệt hết N phần tử, in ra max(dp0, dp1, dp2).",
        ],
        "solution": (
            "# Quy hoạch động 3 trạng thái dp0, dp1, dp2 bằng mảng trạng thái độ dài 3\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dp = [0, 0, 0]\n"
            "for i in range(n):\n"
            "    x = a[i]\n"
            "    bo_qua = max(dp[0], dp[1], dp[2])\n"
            "    chon_1 = dp[0] + x\n"
            "    chon_2 = dp[1] + x\n"
            "    dp[0] = bo_qua\n"
            "    dp[1] = chon_1\n"
            "    dp[2] = chon_2\n"
            "print(max(dp[0], dp[1], dp[2]))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n6 5 10 8 7", 1),
            ("4\n10 20 15 30", 1),
            ("1\n500", 1),
            ("14\n12 45 23 89 34 67 90 11 56 78 43 21 65 88", 1),
            (
                "200\n" + " ".join(str(100000 + (i * 9973) % 1000000) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(1000000000 if i % 3 != 2 else 1) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(500000000 + (i * 1234567) % 500000000) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1000000000) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(1 + (i * 9876543) % 1000000000) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(1 + (i * 3141593) % 1000000000) for i in range(1200)),
                2,
            ),
        ],
    },

    # 28. TU087
    {
        "id": "TU087",
        "title": "Ghép cặp học sinh sao cho tổng hành lý lớn nhất là nhỏ nhất",
        "filename": "GHEPCAPTONGMAXMIN.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sáng sớm trước chuyến tham quan làng nghề tại phường Liên Chiểu, "
            "cô chủ nhiệm chia N học sinh (N là số chẵn) thành đúng N // 2 "
            "cặp bạn cùng chung một ngăn chứa hành lý trên xe buýt. Mỗi em "
            "mang theo túi đồ có khối lượng a_i gam đã cân sẵn tại sân trường. "
            "Để các ngăn chứa chịu tải đồng đều nhất và không có ngăn nào quá "
            "nặng, cô giáo muốn ghép cặp sao cho tổng khối lượng hành lý của "
            "cặp nặng nhất là nhỏ nhất có thể. Bạn Hải Đăng tính nhanh mức tải "
            "tối ưu của cặp nặng nhất."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, ..., a_N với N chẵn. Hãy ghép "
            "N phần tử thành đúng N // 2 cặp đôi một rời nhau sao cho giá trị "
            "lớn nhất trong các tổng của từng cặp đạt nhỏ nhất có thể, và in "
            "ra giá trị đó."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương chẵn N. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra một số nguyên dương là tổng lớn nhất nhỏ nhất có thể của "
            "một cặp sau khi ghép tối ưu."
        ),
        "constraints": "2 <= N <= 10^5 (N chẵn); 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "4\n3 5 2 3",
                "explanation": (
                    "Sắp xếp tăng dần được [2, 3, 3, 5]. Ghép phần tử nhỏ nhất "
                    "với lớn nhất tạo thành hai cặp (2, 5) có tổng 7 và (3, 3) "
                    "có tổng 6, nên cặp nặng nhất có tổng tối ưu bằng 7."
                ),
            },
            {
                "input": "6\n10 4 7 12 3 9",
                "explanation": (
                    "Sau khi sắp xếp tăng dần thành [3, 4, 7, 9, 10, 12], ta lần "
                    "lượt ghép đầu với cuối thành ba cặp (3, 12) tổng 15, (4, 10) "
                    "tổng 14 và (7, 9) tổng 16. Giá trị lớn nhất trong ba cặp "
                    "bằng 16 và không có cách ghép nào cho kết quả nhỏ hơn."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên chẵn N và danh sách khối lượng hành lý a.",
            "Sắp xếp danh sách a theo thứ tự tăng dần để dễ ghép người nhẹ nhất với người nặng nhất.",
            "Duyệt chỉ số i từ 0 đến N // 2 - 1, tính tổng từng cặp đối xứng tong_cap = a[i] + a[N - 1 - i] và cập nhật giá trị lớn nhất max_cap.",
            "Sau vòng lặp, in ra kết quả max_cap.",
        ],
        "solution": (
            "# Sắp xếp tăng dần rồi ghép đối xứng phần tử nhỏ nhất với lớn nhất\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "max_cap = 0\n"
            "nua = n // 2\n"
            "for i in range(nua):\n"
            "    tong_cap = a[i] + a[n - 1 - i]\n"
            "    if tong_cap > max_cap:\n"
            "        max_cap = tong_cap\n"
            "print(max_cap)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n3 5 2 3", 1),
            ("6\n10 4 7 12 3 9", 1),
            ("2\n150 320", 1),
            (
                "40\n" + " ".join(str(100 + (i * 197) % 9000) for i in range(40)),
                1,
            ),
            (
                "200\n" + " ".join(str(1000 + (i * 9973) % 1000000) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(1000000000 if i < 200 else 1) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(1 + (i * 1234567) % 1000000000) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1000000000) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(1 + (i * 7654321) % 1000000000) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(500000000 + (i * 999983) % 500000000) for i in range(1200)),
                2,
            ),
        ],
    },
]
