# -*- coding: utf-8 -*-
"""
Đợt 13c: 28 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Bổ sung đủ 7 bài mới cho mỗi dạng trong 4 dạng cuối:
- luoi-hinh (LH074..LH080)
- mo-phong  (MP074..MP080)
- thuc-te   (TT074..TT080)
- toi-uu    (TU074..TU080)
"""

PROBLEMS = [
    # ==================== NHÓM LUOI-HINH (7 BÀI) ====================

    # 1. LH074
    {
        "id": "LH074",
        "title": "Tổng chu vi các mảnh vườn hình vuông",
        "filename": "TONGCHUVIVUONG.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, câu lạc bộ nông nghiệp nhỏ tại xã Hòa Vang cùng "
            "nhau cải tạo khuôn viên trồng rau sạch phía sau nhà văn hóa thôn. "
            "Khu vườn được chia thành N mảnh đất hình vuông nằm tách rời nhau, "
            "mỗi mảnh có độ dài cạnh đo bằng mét ghi rõ trên bản vẽ tay. Để "
            "ngăn gà vịt vào phá luống rau, cả nhóm dự định căng dây lưới rào "
            "kín xung quanh cả bốn cạnh của từng mảnh đất riêng biệt. Bạn Bảo "
            "Trâm phụ trách mua vật liệu cần biết tổng chiều dài hàng rào cho "
            "cả N mảnh vườn."
        ),
        "requirement": (
            "Cho N mảnh đất hình vuông rời nhau với độ dài cạnh lần lượt là "
            "a_1, a_2, ..., a_N. Tính tổng chu vi của toàn bộ N hình vuông đó."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách là độ dài cạnh từng hình vuông."
        ),
        "outputDesc": "In ra một số nguyên duy nhất là tổng chu vi của cả N hình vuông.",
        "constraints": "1 <= N <= 10^4; 1 <= a_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= a_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "3\n2 5 4",
                "explanation": (
                    "Ba hình vuông lần lượt có chu vi là 2 * 4 = 8, 5 * 4 = 20 và "
                    "4 * 4 = 16 mét. Cộng dồn cả ba mảnh đất lại, tổng chiều dài hàng "
                    "rào cần dùng bằng 8 + 20 + 16 = 44 mét."
                ),
            },
            {
                "input": "4\n10 3 7 6",
                "explanation": (
                    "Tổng độ dài cạnh của bốn mảnh vườn là 10 + 3 + 7 + 6 = 26 mét. "
                    "Mỗi hình vuông gồm bốn cạnh bằng nhau nên tổng chu vi chung đạt "
                    "26 * 4 = 104 mét."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng mảnh đất N ở dòng đầu tiên và danh sách N độ dài cạnh ở dòng thứ hai.",
            "Khởi tạo biến tổng chu vi bằng 0, sau đó duyệt lần lượt từng độ dài cạnh a_i.",
            "Với mỗi mảnh đất, tính chu vi bằng 4 * a_i rồi cộng vào biến tổng và in kết quả sau khi duyệt hết danh sách.",
        ],
        "solution": (
            "# Duyệt từng mảnh đất hình vuông và cộng chu vi 4 * cạnh vào tổng\n"
            "n = int(input())\n"
            "canh = list(map(int, input().split()))\n"
            "tong_chu_vi = 0\n"
            "for i in range(n):\n"
            "    tong_chu_vi += canh[i] * 4\n"
            "print(tong_chu_vi)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "canh = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n2 5 4", 1),
            ("4\n10 3 7 6", 1),
            ("1\n25", 1),
            (
                "50\n" + " ".join(str(10 + (i * 37) % 900) for i in range(50)),
                1,
            ),
            (
                "200\n" + " ".join(str(1 + (i * 53) % 1000) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(1000 + (i * 199) % 4000) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(10000) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1 + (i * 701) % 9999) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(5000 + (i * 41) % 5001) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(1 + (i * 997) % 10000) for i in range(1200)),
                2,
            ),
        ],
    },

    # 2. LH075
    {
        "id": "LH075",
        "title": "Kiểm tra hai đường tròn có điểm chung",
        "filename": "HAITRONGIAO.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Tại lễ hội đèn lồng cuối tuần trên sân rộng phường An Hải, hai "
            "nhóm học sinh tiểu học vẽ hai vòng tròn lớn bằng phấn trắng để "
            "làm đường chạy cho trò chơi kéo mo cau. Mỗi vòng tròn được xác "
            "định bởi tâm và bán kính nguyên ghi trên sơ đồ sân chơi. Cô tổng "
            "phụ trách muốn biết hai đường biên tròn có cắt nhau hay chạm tiếp "
            "xúc tại ít nhất một điểm hay không để tránh hai đội va quệt khi "
            "chạy. Bạn Minh Quân nhận nhiệm vụ kiểm tra nhanh bằng phép tính "
            "số nguyên."
        ),
        "requirement": (
            "Cho hai đường tròn có tâm và bán kính lần lượt là (x1, y1, r1) và "
            "(x2, y2, r2). Kiểm tra xem hai đường biên tròn có ít nhất một điểm "
            "chung (cắt nhau hoặc tiếp xúc trong, tiếp xúc ngoài, trùng nhau) "
            "hay không; in YES nếu có điểm chung, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng 1 ghi ba số nguyên x1, y1, r1. Dòng 2 ghi ba số nguyên "
            "x2, y2, r2 cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra YES nếu hai đường tròn có ít nhất một điểm chung, ngược lại in NO.",
        "constraints": "0 <= x1, y1, x2, y2 <= 10^4; 1 <= r1, r2 <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 0 <= x1, y1, x2, y2 <= 100; 1 <= r1, r2 <= 100.",
            "Subtest 2 (60%): 0 <= x1, y1, x2, y2 <= 10^4; 1 <= r1, r2 <= 10^4.",
        ],
        "examples": [
            {
                "input": "0 0 5\n6 0 3",
                "explanation": (
                    "Bình phương khoảng cách giữa hai tâm là (0 - 6)^2 + (0 - 0)^2 = 36. "
                    "Bình phương hiệu hai bán kính bằng (5 - 3)^2 = 4 và bình phương tổng "
                    "bán kính bằng (5 + 3)^2 = 64. Vì 4 <= 36 <= 64 nên hai đường tròn "
                    "cắt nhau tại hai điểm, đáp án là YES."
                ),
            },
            {
                "input": "1 1 2\n10 10 3",
                "explanation": (
                    "Khoảng cách bình phương giữa hai tâm đạt (1 - 10)^2 + (1 - 10)^2 = 162, "
                    "trong khi bình phương tổng bán kính chỉ là (2 + 3)^2 = 25. Do 162 > 25 "
                    "nên hai đường tròn nằm rời hẳn ngoài nhau, đáp án là NO."
                ),
            },
        ],
        "steps": [
            "Đọc thông số (x1, y1, r1) của đường tròn thứ nhất và (x2, y2, r2) của đường tròn thứ hai.",
            "Tính bình phương khoảng cách hai tâm d2 = (x1 - x2) ** 2 + (y1 - y2) ** 2 để tránh sai số số thực.",
            "Tính hieu2 = (r1 - r2) ** 2 và tong2 = (r1 + r2) ** 2, rồi kiểm tra điều kiện hieu2 <= d2 <= tong2 để in YES hoặc NO.",
        ],
        "solution": (
            "# So sánh bình phương khoảng cách hai tâm với bình phương hiệu và tổng bán kính\n"
            "x1, y1, r1 = map(int, input().split())\n"
            "x2, y2, r2 = map(int, input().split())\n"
            "dx = x1 - x2\n"
            "dy = y1 - y2\n"
            "d2 = dx * dx + dy * dy\n"
            "hieu = r1 - r2\n"
            "tong = r1 + r2\n"
            "if hieu * hieu <= d2 <= tong * tong:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "x1, y1, r1 = map(int, input().split())\n"
            "x2, y2, r2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0 0 5\n6 0 3", 1),
            ("1 1 2\n10 10 3", 1),
            ("5 5 10\n5 5 4", 1),
            ("10 20 15\n25 20 30", 1),
            ("0 0 5000\n10000 0 5000", 2),
            ("0 0 5000\n10000 1 5000", 2),
            ("1000 2000 8000\n1300 2400 7500", 2),
            ("5000 5000 9000\n5100 5100 1000", 2),
            ("1234 5678 4321\n1234 5678 4321", 2),
            ("0 10000 7071\n10000 0 7071", 2),
        ],
    },

    # 3. LH076
    {
        "id": "LH076",
        "title": "Hàng có tổng lớn nhất và hàng có tổng nhỏ nhất",
        "filename": "HANGMAXMIN.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Ở Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, ban tổ chức "
            "hội thu kế hoạch nhỏ xếp thùng giấy vụn của các khối thành một "
            "bảng gọn gàng gồm M hàng và N cột. Mỗi ô trên bảng ghi lại số "
            "ki-lô-gam giấy mà lớp tại vị trí đó quyên góp được trong đợt thi "
            "đua tháng tư. Cô phụ trách đội cần đối chiếu nhanh hàng nào gom "
            "được nhiều giấy nhất và hàng nào gom được ít giấy nhất để phân "
            "bổ xe đẩy vận chuyển. Bạn Gia Huy phụ trách thống kê trên máy tính."
        ),
        "requirement": (
            "Cho bảng số nguyên dương kích thước M hàng, N cột (các hàng đánh "
            "số từ 1 đến M). Tìm và in ra hai số nguyên: chỉ số hàng có tổng "
            "phần tử lớn nhất và chỉ số hàng có tổng phần tử nhỏ nhất. Nếu có "
            "nhiều hàng đạt cùng tổng lớn nhất hoặc nhỏ nhất thì chọn hàng có "
            "chỉ số nhỏ hơn."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng ghi N số nguyên dương là các phần tử "
            "của từng hàng trong bảng."
        ),
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi dấu cách lần lượt "
            "là chỉ số hàng có tổng lớn nhất và chỉ số hàng có tổng nhỏ nhất."
        ),
        "constraints": "2 <= M, N <= 200; 1 <= a_ij <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 10; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 2 <= M, N <= 200; 1 <= a_ij <= 10^5.",
        ],
        "examples": [
            {
                "input": "3 4\n2 5 1 4\n8 3 6 2\n1 2 3 1",
                "explanation": (
                    "Tổng của ba hàng lần lượt là 2 + 5 + 1 + 4 = 12 ở hàng 1, "
                    "8 + 3 + 6 + 2 = 19 ở hàng 2 và 1 + 2 + 3 + 1 = 7 ở hàng 3. "
                    "Hàng 2 đạt tổng lớn nhất bằng 19 và hàng 3 đạt tổng nhỏ nhất bằng 7."
                ),
            },
            {
                "input": "4 3\n5 5 5\n2 3 4\n6 4 5\n1 2 6",
                "explanation": (
                    "Bốn hàng có tổng lần lượt là 15, 9, 15 và 9. Hàng 1 và hàng 3 "
                    "cùng đạt tổng lớn nhất 15 nên ưu tiên chỉ số nhỏ hơn là 1; "
                    "tương tự hàng 2 và hàng 4 cùng có tổng nhỏ nhất 9 nên chọn hàng 2."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước M, N ở dòng đầu tiên và đọc hàng đầu tiên để tính tổng làm mốc ban đầu cho cả tổng lớn nhất và tổng nhỏ nhất.",
            "Duyệt tiếp các hàng từ 2 đến M, với mỗi hàng tính tổng các phần tử trong hàng đó.",
            "Chỉ cập nhật chỉ số hàng lớn nhất khi tổng hiện tại lớn hơn hẳn mốc lớn nhất, và chỉ cập nhật hàng nhỏ nhất khi tổng hiện tại nhỏ hơn hẳn mốc nhỏ nhất.",
            "In ra chỉ số hàng lớn nhất và chỉ số hàng nhỏ nhất cách nhau một dấu cách.",
        ],
        "solution": (
            "# Duyệt từng hàng, tính tổng và giữ chỉ số nhỏ nhất khi bằng nhau\n"
            "m, n = map(int, input().split())\n"
            "hang_dau = list(map(int, input().split()))\n"
            "tong_max = sum(hang_dau)\n"
            "tong_min = tong_max\n"
            "vi_tri_max = 1\n"
            "vi_tri_min = 1\n"
            "for i in range(2, m + 1):\n"
            "    hang = list(map(int, input().split()))\n"
            "    tong = sum(hang)\n"
            "    if tong > tong_max:\n"
            "        tong_max = tong\n"
            "        vi_tri_max = i\n"
            "    if tong < tong_min:\n"
            "        tong_min = tong\n"
            "        vi_tri_min = i\n"
            "print(vi_tri_max, vi_tri_min)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for i in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 4\n2 5 1 4\n8 3 6 2\n1 2 3 1", 1),
            ("4 3\n5 5 5\n2 3 4\n6 4 5\n1 2 6", 1),
            ("2 2\n10 10\n10 10", 1),
            (
                "10 8\n"
                + "\n".join(
                    " ".join(str(1 + ((r * 13 + c * 7) % 90)) for c in range(8))
                    for r in range(10)
                ),
                1,
            ),
            (
                "30 30\n"
                + "\n".join(
                    " ".join(str(100 + ((r * 31 + c * 17) % 5000)) for c in range(30))
                    for r in range(30)
                ),
                2,
            ),
            (
                "50 40\n"
                + "\n".join(
                    " ".join(str(50000 if r == 49 else (10 if r == 0 else 1000)) for c in range(40))
                    for r in range(50)
                ),
                2,
            ),
            (
                "60 50\n"
                + "\n".join(
                    " ".join(str(1 + ((r * 97 + c * 53) % 99999)) for c in range(50))
                    for r in range(60)
                ),
                2,
            ),
            (
                "80 60\n"
                + "\n".join(
                    " ".join(str(99000 - r * 500 + c) for c in range(60))
                    for r in range(80)
                ),
                2,
            ),
            (
                "100 80\n"
                + "\n".join(
                    " ".join(str(1 + ((r * 131 + c * 19) % 80000)) for c in range(80))
                    for r in range(100)
                ),
                2,
            ),
            (
                "120 100\n"
                + "\n".join(
                    " ".join(str(1 + ((r * 73 + c * 41) % 100000)) for c in range(100))
                    for r in range(120)
                ),
                2,
            ),
        ],
    },

    # 4. LH077
    {
        "id": "LH077",
        "title": "Xoay bảng vuông ngược chiều kim đồng hồ 90 độ",
        "filename": "XOAYMTNGUOC90.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trong buổi chuẩn bị triển lãm tranh ghép gạch tại phường Ngũ Hành "
            "Sơn, đội mỹ thuật lớp 5B sắp xếp một khung tranh hình vuông gồm N "
            "hàng và N cột, mỗi viên gạch mang một mã màu nguyên dương. Khi "
            "dựng khung lên tường trưng bày, cô giáo nhận thấy bức tranh bị đặt "
            "lệch ngang nên cần xoay toàn bộ khung ngược chiều kim đồng hồ "
            "đúng một góc 90 độ. Bạn Thảo Vy muốn tính sẵn bảng mã màu sau khi "
            "xoay để các bạn lắp lại từng viên gạch cho thật chính xác."
        ),
        "requirement": (
            "Cho ma trận vuông kích thước N x N gồm các số nguyên dương. Thực "
            "hiện xoay ma trận ngược chiều kim đồng hồ đúng 90 độ và in ra ma "
            "trận kết quả."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. N dòng tiếp theo, mỗi dòng ghi N số "
            "nguyên dương cách nhau bởi dấu cách là các hàng của ma trận ban đầu."
        ),
        "outputDesc": (
            "In ra N dòng, mỗi dòng gồm N số nguyên cách nhau bởi dấu cách là "
            "ma trận sau khi xoay ngược chiều kim đồng hồ 90 độ."
        ),
        "constraints": "2 <= N <= 50; 1 <= a_ij <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 5; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 2 <= N <= 50; 1 <= a_ij <= 10^5.",
        ],
        "examples": [
            {
                "input": "2\n1 2\n3 4",
                "explanation": (
                    "Khi xoay ngược chiều kim đồng hồ 90 độ, cột ngoài cùng bên phải "
                    "(2, 4) chuyển lên thành hàng trên cùng. Cột bên trái (1, 3) chuyển "
                    "xuống thành hàng thứ hai nên bảng mới gồm hai dòng 2 4 và 1 3."
                ),
            },
            {
                "input": "3\n1 2 3\n4 5 6\n7 8 9",
                "explanation": (
                    "Khi xoay ngược chiều kim đồng hồ 90 độ, ta lần lượt đọc các cột "
                    "của bảng cũ từ phải sang trái để xếp thành từng hàng của bảng mới. "
                    "Cột 3 là 3 6 9 chuyển thành hàng 1, cột 2 là 2 5 8 thành hàng 2 "
                    "và cột 1 là 1 4 7 thành hàng 3."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và lưu N hàng của ma trận ban đầu vào danh sách hai chiều a.",
            "Nhận xét rằng khi xoay ngược chiều kim đồng hồ 90 độ, hàng thứ i của ma trận mới chính là cột thứ (N - 1 - i) của ma trận cũ đọc từ trên xuống dưới.",
            "Duyệt chỉ số cột c chạy ngược từ N - 1 về 0; với mỗi cột, gom lần lượt a[r][c] theo r từ 0 đến N - 1 rồi in thành một dòng.",
        ],
        "solution": (
            "# Xoay ngược chiều kim đồng hồ 90 độ: mỗi cột từ phải sang trái thành một hàng mới\n"
            "n = int(input())\n"
            "a = []\n"
            "for i in range(n):\n"
            "    a.append(list(map(int, input().split())))\n"
            "for c in range(n - 1, -1, -1):\n"
            "    hang_moi = []\n"
            "    for r in range(n):\n"
            "        hang_moi.append(str(a[r][c]))\n"
            "    print(' '.join(hang_moi))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = []\n"
            "for i in range(n):\n"
            "    a.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2\n1 2\n3 4", 1),
            ("3\n1 2 3\n4 5 6\n7 8 9", 1),
            ("4\n10 20 30 40\n11 21 31 41\n12 22 32 42\n13 23 33 43", 1),
            (
                "5\n"
                + "\n".join(
                    " ".join(str(1 + r * 5 + c) for c in range(5))
                    for r in range(5)
                ),
                1,
            ),
            (
                "10\n"
                + "\n".join(
                    " ".join(str(100 + r * 17 + c * 9) for c in range(10))
                    for r in range(10)
                ),
                2,
            ),
            (
                "15\n"
                + "\n".join(
                    " ".join(str(1 + ((r * 37 + c * 23) % 5000)) for c in range(15))
                    for r in range(15)
                ),
                2,
            ),
            (
                "20\n"
                + "\n".join(
                    " ".join(str(1 + ((r * 83 + c * 47) % 20000)) for c in range(20))
                    for r in range(20)
                ),
                2,
            ),
            (
                "30\n"
                + "\n".join(
                    " ".join(str(1 + ((r * 113 + c * 61) % 60000)) for c in range(30))
                    for r in range(30)
                ),
                2,
            ),
            (
                "40\n"
                + "\n".join(
                    " ".join(str(1 + ((r * 199 + c * 89) % 90000)) for c in range(40))
                    for r in range(40)
                ),
                2,
            ),
            (
                "50\n"
                + "\n".join(
                    " ".join(str(1 + ((r * 251 + c * 97) % 100000)) for c in range(50))
                    for r in range(50)
                ),
                2,
            ),
        ],
    },

    # 5. LH078
    {
        "id": "LH078",
        "title": "Đếm hình vuông 2x2 toàn ký tự 1",
        "filename": "VUONG2X2TOAN1.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đội khảo sát công viên xanh tại phường Hòa Xuân lập bản đồ ô "
            "vuông kích thước M hàng và N cột mô tả khu đất trống ven sông Cẩm "
            "Lệ. Trên bản đồ dạng lưới ký tự, ô mang ký tự '1' là đất bằng "
            "phẳng có thể dựng chòi gỗ, còn ô mang ký tự '0' là vùng trũng "
            "đọng nước. Mỗi chòi nghỉ chân cần chọn đúng một khối vuông gồm 2 "
            "hàng và 2 cột liền kề đều là đất bằng phẳng. Bạn Đăng Khoa muốn "
            "đếm xem trên toàn bản đồ có tất cả bao nhiêu vị trí đặt chòi hợp lệ."
        ),
        "requirement": (
            "Cho lưới ký tự kích thước M hàng, N cột chỉ gồm hai ký tự '0' và "
            "'1'. Đếm số lượng hình vuông con kích thước 2 x 2 (gồm 4 ô liền "
            "kề nhau) mà cả 4 ô đều mang ký tự '1'."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng là một xâu độ dài N chỉ gồm các ký tự "
            "'0' và '1'."
        ),
        "outputDesc": "In ra một số nguyên duy nhất là số hình vuông 2 x 2 toàn ký tự '1'.",
        "constraints": "2 <= M, N <= 200.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 10.",
            "Subtest 2 (60%): 2 <= M, N <= 200.",
        ],
        "examples": [
            {
                "input": "3 3\n110\n111\n011",
                "explanation": (
                    "Xét mọi góc trên trái (r, c) có thể của khối 2 x 2: tại góc "
                    "(0, 0) gồm bốn ô đều là '1' và tại góc (1, 1) cũng gồm bốn ô đều "
                    "là '1'. Hai góc còn lại (0, 1) và (1, 0) đều dính ô '0', nên có "
                    "đúng 2 hình vuông hợp lệ."
                ),
            },
            {
                "input": "3 4\n1111\n1110\n1100",
                "explanation": (
                    "Ở dải hai hàng đầu có hai khối vuông 2 x 2 toàn '1' bắt đầu tại "
                    "cột 0 và cột 1, còn cột 2 vướng ô '0'. Ở dải hàng 1 và hàng 2 chỉ "
                    "có thêm một khối bắt đầu tại cột 0, nên tổng cộng có 3 khối vuông."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước M, N và đọc M dòng ký tự của lưới vào danh sách luoi.",
            "Duyệt tọa độ góc trên trái (r, c) với r từ 0 đến M - 2 và c từ 0 đến N - 2.",
            "Nếu cả bốn ô luoi[r][c], luoi[r][c + 1], luoi[r + 1][c] và luoi[r + 1][c + 1] đều bằng '1' thì tăng biến đếm thêm 1, sau đó in biến đếm.",
        ],
        "solution": (
            "# Kiểm tra từng khối vuông 2x2 theo tọa độ góc trên trái (r, c)\n"
            "m, n = map(int, input().split())\n"
            "luoi = []\n"
            "for i in range(m):\n"
            "    luoi.append(input().strip())\n"
            "dem = 0\n"
            "for r in range(m - 1):\n"
            "    for c in range(n - 1):\n"
            "        if luoi[r][c] == '1' and luoi[r][c + 1] == '1' and luoi[r + 1][c] == '1' and luoi[r + 1][c + 1] == '1':\n"
            "            dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "luoi = []\n"
            "for i in range(m):\n"
            "    luoi.append(input().strip())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 3\n110\n111\n011", 1),
            ("3 4\n1111\n1110\n1100", 1),
            ("2 2\n10\n01", 1),
            (
                "8 9\n"
                + "\n".join(
                    "".join("1" if (r * 3 + c * 5) % 4 != 0 else "0" for c in range(9))
                    for r in range(8)
                ),
                1,
            ),
            (
                "30 30\n" + "\n".join("1" * 30 for _ in range(30)),
                2,
            ),
            (
                "50 50\n"
                + "\n".join(
                    "".join("1" if (r + c) % 2 == 0 else "0" for c in range(50))
                    for r in range(50)
                ),
                2,
            ),
            (
                "80 70\n"
                + "\n".join(
                    "".join("1" if (r * 7 + c * 11) % 5 != 0 else "0" for c in range(70))
                    for r in range(80)
                ),
                2,
            ),
            (
                "100 100\n"
                + "\n".join(
                    "".join("1" if (r * 13 + c * 3) % 7 != 0 else "0" for c in range(100))
                    for r in range(100)
                ),
                2,
            ),
            (
                "150 140\n"
                + "\n".join(
                    "".join("1" if (r * 17 + c * 19) % 6 != 0 else "0" for c in range(140))
                    for r in range(150)
                ),
                2,
            ),
            (
                "200 200\n"
                + "\n".join(
                    "".join("1" if (r * 23 + c * 29) % 8 != 0 else "0" for c in range(200))
                    for r in range(200)
                ),
                2,
            ),
        ],
    },

    # 6. LH079
    {
        "id": "LH079",
        "title": "Diện tích phần giao chung của N hình chữ nhật",
        "filename": "GIAONHCN.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong dự án lắp đặt trạm phát Wi-Fi học tập miễn phí quanh khu "
            "dân cư phường Hải Châu, ban kỹ thuật vẽ vùng phủ sóng của N trạm "
            "phát dưới dạng các hình chữ nhật có cạnh song song hai trục tọa "
            "độ. Mỗi vùng phủ được mô tả bằng tọa độ góc dưới trái (x1, y1) "
            "và góc trên phải (x2, y2). Để chọn chỗ đặt bàn đo sóng tổng hợp, "
            "nhóm học sinh câu lạc bộ khoa học muốn tính chính xác diện tích "
            "vùng đất được cả N trạm phát đồng thời phủ tới."
        ),
        "requirement": (
            "Cho N hình chữ nhật song song trục tọa độ, hình thứ i được xác "
            "định bởi góc dưới trái (x1, y1) và góc trên phải (x2, y2). Tính "
            "diện tích phần giao chung của tất cả N hình chữ nhật; nếu phần "
            "giao chung rỗng hoặc chỉ là đoạn thẳng, điểm thì in ra 0."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. N dòng tiếp theo, mỗi dòng ghi bốn "
            "số nguyên x1, y1, x2, y2 cách nhau bởi dấu cách mô tả một hình chữ nhật."
        ),
        "outputDesc": "In ra một số nguyên là diện tích phần giao chung của cả N hình chữ nhật.",
        "constraints": "2 <= N <= 10^5; 0 <= x1 < x2 <= 10^9; 0 <= y1 < y2 <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 0 <= x1 < x2 <= 1000; 0 <= y1 < y2 <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 0 <= x1 < x2 <= 10^9; 0 <= y1 < y2 <= 10^9.",
        ],
        "examples": [
            {
                "input": "2\n1 1 6 5\n3 2 8 7",
                "explanation": (
                    "Miền giao chung của hai hình có biên trái là max(1, 3) = 3, "
                    "biên phải là min(6, 8) = 6, biên dưới là max(1, 2) = 2 và biên "
                    "trên là min(5, 7) = 5. Chiều rộng bằng 6 - 3 = 3 và chiều cao "
                    "bằng 5 - 2 = 3 nên diện tích giao bằng 3 * 3 = 9."
                ),
            },
            {
                "input": "3\n0 0 10 10\n2 4 12 9\n5 1 9 8",
                "explanation": (
                    "Lấy biên trái lớn nhất là max(0, 2, 5) = 5 và biên phải nhỏ nhất "
                    "là min(10, 12, 9) = 9 nên bề ngang bằng 4. Biên dưới lớn nhất là "
                    "max(0, 4, 1) = 4 và biên trên nhỏ nhất là min(10, 9, 8) = 8 nên "
                    "chiều cao bằng 4, tạo ra diện tích phần giao chung là 4 * 4 = 16."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng hình chữ nhật N và đọc hình đầu tiên để khởi tạo bốn biên giao chung: trai = x1, duoi = y1, phai = x2, tren = y2.",
            "Duyệt qua N - 1 hình chữ nhật còn lại, cập nhật trai = max(trai, x1), duoi = max(duoi, y1), phai = min(phai, x2), tren = min(tren, y2).",
            "Nếu trai < phai và duoi < tren thì diện tích phần giao chung là (phai - trai) * (tren - duoi), ngược lại kết quả là 0.",
        ],
        "solution": (
            "# Thu hẹp dần bốn biên của hình chữ nhật giao chung trong O(N)\n"
            "n = int(input())\n"
            "trai, duoi, phai, tren = map(int, input().split())\n"
            "for i in range(n - 1):\n"
            "    x1, y1, x2, y2 = map(int, input().split())\n"
            "    if x1 > trai:\n"
            "        trai = x1\n"
            "    if y1 > duoi:\n"
            "        duoi = y1\n"
            "    if x2 < phai:\n"
            "        phai = x2\n"
            "    if y2 < tren:\n"
            "        tren = y2\n"
            "if trai < phai and duoi < tren:\n"
            "    print((phai - trai) * (tren - duoi))\n"
            "else:\n"
            "    print(0)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "hinh = []\n"
            "for i in range(n):\n"
            "    hinh.append(tuple(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2\n1 1 6 5\n3 2 8 7", 1),
            ("3\n0 0 10 10\n2 4 12 9\n5 1 9 8", 1),
            ("3\n0 0 4 4\n4 0 8 4\n2 2 6 6", 1),
            (
                "50\n"
                + "\n".join(
                    f"{(i * 7) % 200} {(i * 11) % 200} {700 + (i * 13) % 300} {750 + (i * 5) % 250}"
                    for i in range(50)
                ),
                1,
            ),
            (
                "200\n"
                + "\n".join(
                    f"{i * 1000} {i * 2000} {1000000000 - i * 1000} {1000000000 - i * 2000}"
                    for i in range(200)
                ),
                2,
            ),
            (
                "300\n"
                + "\n".join(
                    f"{100000000 + (i * 997) % 50000000} {200000000 + (i * 733) % 50000000} {900000000 - (i * 613) % 50000000} {950000000 - (i * 419) % 50000000}"
                    for i in range(300)
                ),
                2,
            ),
            (
                "400\n"
                + "\n".join(
                    f"0 0 1000000000 1000000000" if i < 399 else "500000000 500000000 500000001 500000001"
                    for i in range(400)
                ),
                2,
            ),
            (
                "500\n"
                + "\n".join(
                    f"{i * 1000000} {i * 1000000} {400000000 + i * 1000000} {400000000 + i * 1000000}"
                    for i in range(500)
                ),
                2,
            ),
            (
                "800\n"
                + "\n".join(
                    f"{(i * 123456) % 100000000} {(i * 654321) % 100000000} {800000000 + (i * 11111) % 200000000} {850000000 + (i * 22222) % 150000000}"
                    for i in range(800)
                ),
                2,
            ),
            (
                "1000\n"
                + "\n".join(
                    f"0 0 1000000000 1000000000"
                    for i in range(1000)
                ),
                2,
            ),
        ],
    },

    # 7. LH080
    {
        "id": "LH080",
        "title": "Đếm khối lập phương nhỏ được sơn mặt",
        "filename": "KHOIHOPSONMAT.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Xưởng mộc thủ công tại phường Liên Chiểu vừa gia công một khối gỗ "
            "hình hộp chữ nhật lớn có kích thước dài A, rộng B và cao C đơn vị "
            "để làm đồ chơi xếp hình cho học sinh. Thợ mộc quét sơn đỏ phủ kín "
            "toàn bộ cả 6 mặt bên ngoài của khối gỗ lớn, đợi khô rồi cắt đều "
            "thành các khối lập phương nhỏ cạnh 1 x 1 x 1. Bạn Nhật Minh muốn "
            "phân loại xem sau khi cắt sẽ thu được bao nhiêu khối nhỏ dính sơn "
            "ở đúng 3 mặt, đúng 2 mặt và đúng 1 mặt."
        ),
        "requirement": (
            "Cho ba kích thước nguyên A, B, C (mỗi chiều đều từ 3 trở lên) của "
            "khối hộp chữ nhật được sơn kín 6 mặt ngoài rồi cắt thành các khối "
            "lập phương đơn vị 1 x 1 x 1. Tính và in ra 3 số nguyên: số khối "
            "nhỏ được sơn đúng 3 mặt, đúng 2 mặt và đúng 1 mặt."
        ),
        "inputDesc": "Một dòng duy nhất ghi ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": (
            "In ra ba số nguyên trên một dòng cách nhau bởi dấu cách lần lượt "
            "là số khối lập phương nhỏ được sơn đúng 3 mặt, 2 mặt và 1 mặt."
        ),
        "constraints": "3 <= A, B, C <= 10^7.",
        "subtests": [
            "Subtest 1 (40%): 3 <= A, B, C <= 100.",
            "Subtest 2 (60%): 3 <= A, B, C <= 10^7.",
        ],
        "examples": [
            {
                "input": "3 3 3",
                "explanation": (
                    "Khối lập phương 3 x 3 x 3 có 8 khối ở tám đỉnh được sơn đúng 3 mặt. "
                    "Trên 12 cạnh, mỗi cạnh có 3 - 2 = 1 khối nằm giữa nên có 12 khối sơn "
                    "đúng 2 mặt, và ở tâm 6 mặt ngoài có 6 * (1 * 1) = 6 khối sơn đúng 1 mặt."
                ),
            },
            {
                "input": "3 4 5",
                "explanation": (
                    "Tám góc của khối hộp luôn cho 8 khối sơn đúng 3 mặt. Số khối sơn "
                    "đúng 2 mặt nằm dọc 12 cạnh là 4 * (3 + 4 + 5 - 6) = 24 khối, còn "
                    "số khối sơn đúng 1 mặt ở phần ruột 6 mặt là 2 * (1*2 + 2*3 + 3*1) = 22 khối."
                ),
            },
        ],
        "steps": [
            "Đọc ba kích thước nguyên dương A, B, C của khối hộp chữ nhật.",
            "Vì A, B, C >= 3 nên luôn có đúng 8 khối góc sơn 3 mặt; số khối sơn 2 mặt trên 12 cạnh bằng 4 * ((A - 2) + (B - 2) + (C - 2)).",
            "Số khối sơn 1 mặt ở phần trong của 6 mặt bằng 2 * ((A - 2) * (B - 2) + (B - 2) * (C - 2) + (C - 2) * (A - 2)); in ba kết quả cách nhau một dấu cách.",
        ],
        "solution": (
            "# Áp dụng công thức hình học trực tiếp O(1) cho khối hộp A x B x C\n"
            "a, b, c = map(int, input().split())\n"
            "da = a - 2\n"
            "db = b - 2\n"
            "dc = c - 2\n"
            "son3 = 8\n"
            "son2 = 4 * (da + db + dc)\n"
            "son1 = 2 * (da * db + db * dc + dc * da)\n"
            "print(son3, son2, son1)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 3 3", 1),
            ("3 4 5", 1),
            ("10 10 10", 1),
            ("50 75 100", 1),
            ("1000 2000 3000", 2),
            ("10000 10000 10000", 2),
            ("123456 654321 111111", 2),
            ("1000000 5000000 2500000", 2),
            ("9999999 8888888 7777777", 2),
            ("10000000 10000000 10000000", 2),
        ],
    },

    # ==================== NHÓM MO-PHONG (7 BÀI) ====================

    # 8. MP074
    {
        "id": "MP074",
        "title": "Chuỗi ngày liên tiếp đạt mục tiêu bước chân",
        "filename": "CHUOINGAYDATMUC.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Hưởng ứng phong trào rèn luyện sức khỏe tại phường Sơn Trà, bạn "
            "Khánh Linh đeo đồng hồ đếm bước chân mỗi buổi sáng khi đi bộ dọc "
            "công viên biển. Trong N ngày liên tiếp, bạn ghi chép đầy đủ số "
            "bước chân thực hiện mỗi ngày vào sổ tay tập luyện và tự đặt ra "
            "ngưỡng mục tiêu G bước một ngày. Để nhận huy hiệu kiên trì của "
            "nhóm chạy bộ thiếu nhi, Khánh Linh cần tìm xem đợt dài nhất gồm "
            "những ngày liền nhau đều đạt từ G bước trở lên kéo dài bao nhiêu ngày."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N là số bước chân của "
            "từng ngày và ngưỡng mục tiêu G. Tìm độ dài đoạn ngày liên tiếp "
            "dài nhất sao cho mọi ngày trong đoạn đều có số bước lớn hơn hoặc "
            "bằng G."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và G cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là độ dài chuỗi ngày liên tiếp dài nhất đạt mục tiêu.",
        "constraints": "1 <= N <= 10^4; 1 <= a_i, G <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= a_i, G <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= a_i, G <= 10^5.",
        ],
        "examples": [
            {
                "input": "7 5000\n5200 6100 4800 5000 5500 7000 4200",
                "explanation": (
                    "Hai ngày đầu đạt ngưỡng 5000 tạo chuỗi dài 2 ngày, sang ngày 3 "
                    "chỉ có 4800 bước nên chuỗi bị ngắt. Từ ngày 4 đến ngày 6 có ba "
                    "ngày liền nhau đều từ 5000 bước trở lên nên chuỗi dài nhất bằng 3."
                ),
            },
            {
                "input": "5 3000\n2500 3000 4100 3200 3800",
                "explanation": (
                    "Ngày đầu tiên chỉ đạt 2500 bước nên chưa qua ngưỡng 3000. Bốn "
                    "ngày tiếp theo lần lượt là 3000, 4100, 3200 và 3800 đều đạt yêu "
                    "cầu nên độ dài chuỗi liên tiếp dài nhất là 4 ngày."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, G và danh sách số bước chân a của N ngày.",
            "Khởi tạo biến đếm chuỗi hiện tại dai = 0 và kỷ lục dài nhất kq = 0.",
            "Duyệt từng ngày: nếu a_i >= G thì tăng dai thêm 1 và cập nhật kq = max(kq, dai), ngược lại đặt lại dai = 0; cuối cùng in kq.",
        ],
        "solution": (
            "# Mô phỏng đếm chuỗi ngày liên tiếp có số bước >= G\n"
            "n, g = map(int, input().split())\n"
            "buoc = list(map(int, input().split()))\n"
            "chuoi_ht = 0\n"
            "max_chuoi = 0\n"
            "for x in buoc:\n"
            "    if x >= g:\n"
            "        chuoi_ht += 1\n"
            "        if chuoi_ht > max_chuoi:\n"
            "            max_chuoi = chuoi_ht\n"
            "    else:\n"
            "        chuoi_ht = 0\n"
            "print(max_chuoi)"
        ),
        "starterCode": (
            "n, g = map(int, input().split())\n"
            "buoc = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7 5000\n5200 6100 4800 5000 5500 7000 4200", 1),
            ("5 3000\n2500 3000 4100 3200 3800", 1),
            ("4 10000\n1000 2000 3000 4000", 1),
            (
                "50 5000\n"
                + " ".join(str(4500 + ((i * 733) % 4000)) for i in range(50)),
                1,
            ),
            (
                "200 10000\n"
                + " ".join(str(10000 if i % 17 != 0 else 9999) for i in range(200)),
                2,
            ),
            (
                "400 50000\n"
                + " ".join(str(60000) for i in range(400)),
                2,
            ),
            (
                "600 40000\n"
                + " ".join(str(35000 + ((i * 1997) % 30000)) for i in range(600)),
                2,
            ),
            (
                "800 75000\n"
                + " ".join(str(80000 if (i // 35) % 2 == 0 else 70000) for i in range(800)),
                2,
            ),
            (
                "1000 25000\n"
                + " ".join(str(20000 + ((i * 3571) % 60000)) for i in range(1000)),
                2,
            ),
            (
                "1200 90000\n"
                + " ".join(str(95000 if 300 <= i < 750 else 50000) for i in range(1200)),
                2,
            ),
        ],
    },

    # 9. MP075
    {
        "id": "MP075",
        "title": "Tính điểm trò chơi bắn mục tiêu",
        "filename": "BANMUCTIEU.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Hội chợ trò chơi dân gian của Trường Tiểu học Huỳnh Ngọc Huệ ở phường "
            "Cẩm Lệ có gian hàng ném phi tiêu xốp vào bia tròn nhiều màu. Người "
            "chơi bắt đầu từ 0 điểm và thực hiện lần lượt N lượt ném: ném trúng "
            "tâm bia mang mã 1 được cộng 10 điểm, trúng vòng ngoài mang mã 2 "
            "được cộng 5 điểm, còn ném trượt mang mã 0 bị trừ 2 điểm nhưng "
            "tổng điểm không bao giờ hạ xuống dưới 0. Bạn Quốc Anh muốn ghi "
            "nhanh tổng điểm sau cùng cùng số lượt trúng tâm."
        ),
        "requirement": (
            "Cho dãy N mã kết quả gồm các giá trị 0, 1 hoặc 2 tương ứng với "
            "N lượt bắn mục tiêu (điểm ban đầu bằng 0; mã 1 cộng 10 điểm, mã 2 "
            "cộng 5 điểm, mã 0 trừ 2 điểm nhưng không âm). In ra hai số: tổng "
            "điểm cuối cùng và số lượt đạt mã 1 (trúng tâm)."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên thuộc tập "
            "{0, 1, 2} cách nhau bởi dấu cách là kết quả từng lượt theo thứ tự."
        ),
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi dấu cách lần lượt "
            "là tổng điểm cuối cùng và số lượt trúng tâm."
        ),
        "constraints": "1 <= N <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "6\n0 1 2 0 1 0",
                "explanation": (
                    "Lượt 1 trượt khi điểm là 0 nên điểm vẫn giữ nguyên 0. Các lượt "
                    "sau thay đổi điểm lần lượt: +10 thành 10, +5 thành 15, -2 thành "
                    "13, +10 thành 23 và -2 thành 21; trong đó có đúng 2 lượt trúng tâm."
                ),
            },
            {
                "input": "5\n2 0 0 0 1",
                "explanation": (
                    "Lượt đầu trúng vòng ngoài được 5 điểm, ba lượt trượt liên tiếp "
                    "đưa điểm qua 3, 1 rồi về 0 vì điểm không thể âm. Lượt cuối trúng "
                    "tâm cộng 10 điểm nên kết thúc với 10 điểm và 1 lần trúng tâm."
                ),
            },
        ],
        "steps": [
            "Đọc số lượt N và danh sách N mã kết quả của các lượt ném.",
            "Khởi tạo diem = 0 và trung_tam = 0, sau đó duyệt từng mã kết quả theo đúng thứ tự.",
            "Nếu mã là 1 thì tăng diem thêm 10 và trung_tam thêm 1; nếu mã là 2 thì tăng diem thêm 5; nếu mã là 0 thì giảm diem đi 2 nhưng đặt về 0 nếu bị âm, cuối cùng in diem và trung_tam.",
        ],
        "solution": (
            "# Mô phỏng từng lượt ném theo đúng thứ tự, giữ điểm không âm\n"
            "n = int(input())\n"
            "luot = list(map(int, input().split()))\n"
            "diem = 0\n"
            "trung_tam = 0\n"
            "for ma in luot:\n"
            "    if ma == 1:\n"
            "        diem += 10\n"
            "        trung_tam += 1\n"
            "    elif ma == 2:\n"
            "        diem += 5\n"
            "    else:\n"
            "        diem -= 2\n"
            "        if diem < 0:\n"
            "            diem = 0\n"
            "print(diem, trung_tam)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "luot = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n0 1 2 0 1 0", 1),
            ("5\n2 0 0 0 1", 1),
            ("4\n0 0 0 0", 1),
            (
                "50\n" + " ".join(str((i * 5 + 1) % 3) for i in range(50)),
                1,
            ),
            (
                "200\n" + " ".join(str(1 if i % 2 == 0 else 0) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(0 if i < 300 else 2) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str((i * 7 + i // 10) % 3) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str((i * 11 + 2) % 3) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(0 if i % 4 != 0 else (1 if i % 8 == 0 else 2)) for i in range(1200)),
                2,
            ),
        ],
    },

    # 10. MP076
    {
        "id": "MP076",
        "title": "Mô phỏng soạn thảo chuỗi ký tự",
        "filename": "MOPHONGGOCHU.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong phòng máy tính của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, "
            "các bạn lớp 4 tập gõ mười ngón trên một trình soạn thảo đơn giản "
            "bắt đầu từ màn hình trống. Bộ ghi lịch sử bàn phím lưu lại đúng N "
            "thao tác theo thứ tự thời gian: lệnh 'A c' ghi thêm một chữ cái c "
            "vào cuối dòng, còn lệnh 'B' tương ứng phím xóa lùi bỏ đi ký tự "
            "cuối cùng nếu dòng chữ hiện tại không rỗng. Bạn Bảo Ngọc muốn "
            "khôi phục nguyên vẹn xâu chữ hiện ra trên màn hình sau thao tác cuối."
        ),
        "requirement": (
            "Bắt đầu từ xâu rỗng, thực hiện lần lượt N thao tác gồm hai loại: "
            "'A c' thêm chữ cái c vào cuối xâu, và 'B' xóa ký tự cuối cùng nếu "
            "xâu đang không rỗng (bỏ qua nếu xâu đang rỗng). Dữ liệu đảm bảo "
            "xâu kết quả cuối cùng luôn có ít nhất một ký tự; in ra xâu đó."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. N dòng tiếp theo, mỗi dòng mô tả "
            "một thao tác có dạng 'A c' (với c là một chữ cái in hoa hoặc in "
            "thường) hoặc chỉ gồm ký tự 'B'."
        ),
        "outputDesc": "In ra xâu ký tự thu được sau khi thực hiện hết N thao tác.",
        "constraints": "1 <= N <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "6\nA d\nA a\nB\nA n\nA a\nA g",
                "explanation": (
                    "Hai lệnh đầu tạo ra xâu 'da', lệnh 'B' thứ ba xóa chữ 'a' nên "
                    "còn lại 'd'. Ba lệnh cuối thêm liên tiếp các chữ 'n', 'a', 'g' "
                    "tạo thành xâu kết quả cuối cùng là 'dnag'."
                ),
            },
            {
                "input": "7\nB\nA T\nA H\nA X\nB\nA T\nA A",
                "explanation": (
                    "Lệnh 'B' đầu tiên gặp xâu rỗng nên không làm gì, sau đó lần lượt "
                    "gõ được 'THX'. Lệnh 'B' thứ năm xóa chữ 'X' còn 'TH', rồi hai "
                    "lệnh cuối nối thêm 'T' và 'A' cho ra xâu 'THTA'."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng thao tác N và khởi tạo một danh sách rỗng ky_tu để mô phỏng bộ đệm gõ chữ.",
            "Lặp N lần đọc từng dòng lệnh rồi tách theo dấu cách: nếu lệnh là 'A' thì nối phần tử thứ hai vào cuối danh sách ky_tu.",
            "Nếu lệnh là 'B' và danh sách ky_tu đang không rỗng thì dùng pop() để xóa ký tự cuối; sau vòng lặp ghép danh sách bằng ''.join(ky_tu) rồi in ra.",
        ],
        "solution": (
            "# Dùng danh sách làm ngăn xếp ký tự để thêm và xóa cuối trong O(1)\n"
            "n = int(input())\n"
            "ky_tu = []\n"
            "for i in range(n):\n"
            "    lenh = input().split()\n"
            "    if lenh[0] == 'A':\n"
            "        ky_tu.append(lenh[1])\n"
            "    else:\n"
            "        if len(ky_tu) > 0:\n"
            "            ky_tu.pop()\n"
            "print(''.join(ky_tu))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds_lenh = []\n"
            "for i in range(n):\n"
            "    ds_lenh.append(input().strip())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\nA d\nA a\nB\nA n\nA a\nA g", 1),
            ("7\nB\nA T\nA H\nA X\nB\nA T\nA A", 1),
            ("5\nB\nB\nA Z\nB\nA K", 1),
            (
                "40\n"
                + "\n".join(
                    "B" if i % 4 == 3 else f"A {chr(97 + (i * 7) % 26)}"
                    for i in range(40)
                ),
                1,
            ),
            (
                "200\n"
                + "\n".join(
                    "B" if (i % 5 == 4 and i < 180) else f"A {chr(65 + (i * 3) % 26)}"
                    for i in range(200)
                ),
                2,
            ),
            (
                "400\n"
                + "\n".join(
                    "B" if (100 <= i < 250) else f"A {chr(97 + (i * 11) % 26)}"
                    for i in range(400)
                ),
                2,
            ),
            (
                "600\n"
                + "\n".join(
                    "B" if i % 3 == 2 else f"A {chr(65 + (i * 13) % 26)}"
                    for i in range(600)
                ),
                2,
            ),
            (
                "800\n"
                + "\n".join(
                    "B" if i < 200 else (f"A {chr(97 + (i * 5) % 26)}" if i % 2 == 0 else "B")
                    for i in range(795)
                )
                + "\nA D\nA A\nA N\nA N\nA G",
                2,
            ),
            (
                "1000\n"
                + "\n".join(
                    "B" if i % 7 == 6 else f"A {chr(97 + (i * 17) % 26)}"
                    for i in range(1000)
                ),
                2,
            ),
            (
                "1200\n"
                + "\n".join(
                    "B" if i % 10 in (3, 7, 9) else f"A {chr(65 + (i * 19) % 26)}"
                    for i in range(1200)
                ),
                2,
            ),
        ],
    },

    # 11. MP077
    {
        "id": "MP077",
        "title": "Truyền xu lẻ dọc theo hàng ngang",
        "filename": "TRUYENXULE.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Giờ sinh hoạt sao nhi đồng tại xã Bà Nà, N học sinh đứng xếp "
            "thành một hàng ngang từ vị trí 1 đến vị trí N, mỗi bạn đang giữ "
            "sẵn một số đồng xu đồ chơi màu vàng. Cô giáo phát động đúng một "
            "lượt truyền xu nối tiếp từ bạn đầu hàng đến bạn đứng áp chót: hễ "
            "tới lượt bạn thứ i mà số xu trên tay bạn đó đang là số lẻ thì bạn "
            "liền chuyển 1 xu sang cho bạn thứ i + 1 đứng ngay bên cạnh. Bạn "
            "Hải Đăng muốn biết sau lượt truyền này mỗi bạn cầm bao nhiêu xu."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N là số xu ban đầu của "
            "N bạn. Thực hiện tuần tự với i từ 1 đến N - 1: nếu tại thời điểm "
            "xét đến bạn thứ i, số xu hiện có của bạn i là số lẻ thì giảm số "
            "xu của bạn i đi 1 và tăng số xu của bạn i + 1 thêm 1. In ra số xu "
            "của cả N bạn sau khi kết thúc lượt truyền."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách là số xu ban đầu."
        ),
        "outputDesc": (
            "In ra N số nguyên trên một dòng cách nhau bởi dấu cách là số xu "
            "cuối cùng của N bạn theo đúng thứ tự ban đầu."
        ),
        "constraints": "2 <= N <= 10^4; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 30; 1 <= a_i <= 10^5.",
            "Subtest 2 (60%): 2 <= N <= 10^4; 1 <= a_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "4\n3 4 2 5",
                "explanation": (
                    "Bạn 1 có 3 xu (lẻ) nên chuyển 1 xu cho bạn 2, dãy trở thành "
                    "2 5 2 5. Đến lượt bạn 2 đang có 5 xu (lẻ) nên lại chuyển 1 xu "
                    "sang bạn 3 thành 2 4 3 5, rồi bạn 3 có 3 xu (lẻ) chuyển 1 xu "
                    "cho bạn 4 tạo kết quả cuối là 2 4 2 6."
                ),
            },
            {
                "input": "5\n2 1 3 4 1",
                "explanation": (
                    "Bạn 1 có 2 xu (chẵn) nên giữ nguyên; bạn 2 có 1 xu (lẻ) chuyển "
                    "sang bạn 3 làm bạn 2 còn 0 và bạn 3 thành 4 xu. Vì bạn 3 và bạn "
                    "4 đều đang chẵn nên không ai chuyển thêm, dãy sau cùng là 2 0 4 4 1."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng bạn N và danh sách số xu ban đầu a gồm N phần tử.",
            "Duyệt chỉ số i từ 0 đến N - 2; nếu a[i] chia 2 dư 1 thì giảm a[i] đi 1 và tăng a[i + 1] thêm 1.",
            "Chuyển từng giá trị trong danh sách a sang xâu rồi in ra trên một dòng cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Mô phỏng đúng một lượt truyền xu từ trái sang phải\n"
            "n = int(input())\n"
            "xu = list(map(int, input().split()))\n"
            "for i in range(n - 1):\n"
            "    if xu[i] % 2 == 1:\n"
            "        xu[i] -= 1\n"
            "        xu[i + 1] += 1\n"
            "kq = []\n"
            "for x in xu:\n"
            "    kq.append(str(x))\n"
            "print(' '.join(kq))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "xu = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n3 4 2 5", 1),
            ("5\n2 1 3 4 1", 1),
            ("2\n1 1", 1),
            (
                "30\n" + " ".join(str(1 + (i * 19) % 500) for i in range(30)),
                1,
            ),
            (
                "200\n" + " ".join(str(2 * i + 1) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(2 * i + 2) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(1 if i == 0 else 2) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1 + (i * 97) % 100000) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(99999 - (i % 7)) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(1 + (i * 353) % 99999) for i in range(1200)),
                2,
            ),
        ],
    },

    # 12. MP078
    {
        "id": "MP078",
        "title": "Thời điểm hoàn thành ở hai quầy phục vụ",
        "filename": "HAIQUAYPHUCVU.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng ngày hội sách thiếu nhi tại thư viện phường Hải Châu, ban tổ "
            "chức mở hai quầy mượn sách hoạt động song song và cả hai đều rảnh "
            "từ phút thứ 0. Có N bạn đọc đứng xếp một hàng chung lần lượt bước "
            "lên, bạn thứ i cần t_i phút để hoàn tất thủ tục mượn sách. Theo "
            "quy định điều phối, mỗi bạn luôn vào quầy nào đang có tổng thời "
            "gian phục vụ ít hơn (nếu hai quầy ngang nhau thì vào quầy 1). Cô "
            "thủ thư muốn biết đến phút thứ mấy thì cả hai quầy mới xong hết "
            "mọi bạn đọc."
        ),
        "requirement": (
            "Cho N số nguyên dương t_1, t_2, ..., t_N là thời gian phục vụ của "
            "N khách theo đúng thứ tự. Ban đầu hai quầy có tổng thời gian bằng "
            "0; lần lượt từng khách vào quầy có tổng thời gian nhỏ hơn (bằng "
            "nhau chọn quầy 1) rồi cộng thời gian của mình vào quầy đó. Tính "
            "thời điểm cả hai quầy hoàn thành xong hết mọi khách."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "t_1, t_2, ..., t_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là thời điểm hoàn thành xong toàn bộ N khách.",
        "constraints": "1 <= N <= 10^5; 1 <= t_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= t_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= t_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "5\n4 3 5 2 6",
                "explanation": (
                    "Khách 1 vào quầy 1 (tổng 4), khách 2 vào quầy 2 (tổng 3), khách 3 "
                    "thấy quầy 2 ít hơn nên vào quầy 2 (tổng 8). Tiếp theo khách 4 và "
                    "khách 5 đều vào quầy 1 đưa tổng quầy 1 lên 4 + 2 + 6 = 12, nên "
                    "thời điểm cả hai quầy xong hết là max(12, 8) = 12."
                ),
            },
            {
                "input": "4\n10 2 3 4",
                "explanation": (
                    "Khách 1 có thời gian 10 phút vào quầy 1. Cả ba khách tiếp theo "
                    "đều thấy tổng ở quầy 2 nhỏ hơn 10 nên lần lượt vào quầy 2 tạo "
                    "tổng 2 + 3 + 4 = 9 phút, do đó hai quầy hoàn tất ở phút max(10, 9) = 10."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng khách N và danh sách thời gian phục vụ t của N khách.",
            "Khởi tạo tổng thời gian hai quầy quay1 = 0 và quay2 = 0.",
            "Duyệt từng thời gian x trong danh sách: nếu quay1 <= quay2 thì cộng x vào quay1, ngược lại cộng x vào quay2; cuối cùng in giá trị lớn hơn giữa quay1 và quay2.",
        ],
        "solution": (
            "# Duyệt từng khách và phân vào quầy có tổng thời gian hiện tại nhỏ hơn\n"
            "n = int(input())\n"
            "tg = list(map(int, input().split()))\n"
            "quay1 = 0\n"
            "quay2 = 0\n"
            "for x in tg:\n"
            "    if quay1 <= quay2:\n"
            "        quay1 += x\n"
            "    else:\n"
            "        quay2 += x\n"
            "print(max(quay1, quay2))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "tg = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n4 3 5 2 6", 1),
            ("4\n10 2 3 4", 1),
            ("1\n750", 1),
            (
                "50\n" + " ".join(str(1 + (i * 89) % 500) for i in range(50)),
                1,
            ),
            (
                "200\n" + " ".join(str(10000 if i == 0 else 50) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(10000) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(1 + (i * 211) % 10000) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(10000 - (i * 11) % 9000) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(1 + (i * 577) % 9999) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(5000 + (i * 313) % 5001) for i in range(1200)),
                2,
            ),
        ],
    },

    # 13. MP079
    {
        "id": "MP079",
        "title": "Giá trị sau K bước biến đổi về 1",
        "filename": "NHAYKBUOCVE1.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong giờ câu lạc bộ tin học nâng cao tại phường An Hải, thầy "
            "giáo giới thiệu một trò chơi biến đổi số trên màn hình máy tính. "
            "Bắt đầu từ một số nguyên dương N rất lớn, ở mỗi bước máy tính tự "
            "động kiểm tra tính chẵn lẻ: nếu số hiện tại chẵn thì chia đôi lấy "
            "nguyên, ngược lại nếu lẻ thì cộng thêm 1. Bạn Hoàng Phúc thắc mắc "
            "không biết sau đúng K bước liên tiếp, thậm chí K lên đến hàng "
            "nghìn tỷ, màn hình sẽ dừng lại ở con số nào."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. Bắt đầu từ giá trị x = N, thực "
            "hiện đúng K bước biến đổi: nếu x chẵn thì gán x = x // 2, nếu x "
            "lẻ thì gán x = x + 1. Tìm giá trị cuối cùng của x sau đúng K bước."
        ),
        "inputDesc": "Một dòng duy nhất ghi hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là giá trị nhận được sau đúng K bước biến đổi.",
        "constraints": "1 <= N <= 10^15; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4; 1 <= K <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^15; 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "13 3",
                "explanation": (
                    "Bắt đầu từ 13 là số lẻ nên bước 1 tăng thêm 1 thành 14. Bước 2 "
                    "vì 14 chẵn nên chia đôi còn 7, và bước 3 số 7 lẻ lại tăng thêm 1 "
                    "cho ra kết quả cuối cùng là 8."
                ),
            },
            {
                "input": "6 10",
                "explanation": (
                    "Các bước đầu biến đổi 6 -> 3 -> 4 -> 2 -> 1 mất đúng 4 bước. "
                    "Còn lại 6 bước dư sẽ lặp theo chu kỳ 1 -> 2 -> 1 -> 2, do 6 là "
                    "số chẵn nên sau bước thứ 10 giá trị quay về đúng 1."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương N và K, gán x = N và số bước còn lại con = K.",
            "Nhận xét rằng cứ tối đa 2 bước thì x giảm ít nhất một nửa nên chỉ cần dưới 110 bước là x giảm về 1; dùng vòng lặp while mô phỏng trực tiếp khi con > 0 và x > 1.",
            "Nếu sau khi chạm 1 vẫn còn dư con > 0 bước, nhận thấy dãy lặp mãi 1 -> 2 -> 1 -> 2 nên nếu con lẻ thì x = 2, ngược lại x = 1; cuối cùng in x.",
        ],
        "solution": (
            "# Mô phỏng trực tiếp đến khi hết K bước hoặc chạm 1, rồi xử lý chu kỳ 1 <-> 2\n"
            "n, k = map(int, input().split())\n"
            "x = n\n"
            "con = k\n"
            "while con > 0 and x > 1:\n"
            "    if x % 2 == 0:\n"
            "        x //= 2\n"
            "    else:\n"
            "        x += 1\n"
            "    con -= 1\n"
            "if con > 0:\n"
            "    if con % 2 == 1:\n"
            "        x = 2\n"
            "    else:\n"
            "        x = 1\n"
            "print(x)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("13 3", 1),
            ("6 10", 1),
            ("1 5", 1),
            ("9999 1000", 1),
            ("1000000000000 20", 2),
            ("987654321012345 1000000000000", 2),
            ("987654321012345 999999999999", 2),
            ("1000000000000000 50", 2),
            ("562949953421311 75", 2),
            ("1 999999999999", 2),
        ],
    },

    # 14. MP080
    {
        "id": "MP080",
        "title": "Xếp bóng luân phiên vào hai hộp theo lũy thừa 2",
        "filename": "XEPBONG2HOP2K.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Ở nhà thi đấu thiếu nhi phường Thanh Khê, huấn luyện viên bóng "
            "bàn đặt ra một thử thách thu gom N quả bóng vào hai chiếc hộp A "
            "và B. Lượt 1 bỏ 1 quả vào hộp A, lượt 2 bỏ 2 quả vào hộp B, lượt "
            "3 bỏ 4 quả vào hộp A, cứ thế luân phiên hai hộp và ở lượt thứ k "
            "cần bỏ đúng 2^(k - 1) quả. Nếu số bóng còn lại ít hơn mức quy "
            "định của lượt đó thì dồn hết phần dư vào hộp của lượt đó rồi dừng "
            "lại. Bạn Gia Bảo muốn tính nhanh số bóng cuối cùng trong mỗi hộp."
        ),
        "requirement": (
            "Cho số nguyên dương N là tổng số quả bóng ban đầu. Xếp bóng luân "
            "phiên vào hộp A (lượt lẻ k = 1, 3, 5, ...) và hộp B (lượt chẵn "
            "k = 2, 4, 6, ...), trong đó lượt k bỏ min(số bóng còn lại, 2^(k - 1)) "
            "quả bóng cho đến khi hết sạch bóng. In ra tổng số bóng trong hộp A "
            "và tổng số bóng trong hộp B."
        ),
        "inputDesc": "Một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi dấu cách lần lượt "
            "là số bóng trong hộp A và số bóng trong hộp B."
        ),
        "constraints": "2 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Lượt 1 bỏ 1 quả vào hộp A (còn 11), lượt 2 bỏ 2 quả vào hộp B "
                    "(còn 9), lượt 3 bỏ 4 quả vào hộp A (còn 5). Sang lượt 4 cần 8 quả "
                    "nhưng chỉ còn 5 nên bỏ nốt 5 quả vào hộp B, kết quả hộp A có 5 "
                    "quả và hộp B có 7 quả."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Bốn lượt đầu lần lượt bỏ 1 vào A, 2 vào B, 4 vào A và 8 vào B, "
                    "tổng cộng đã xếp 15 quả và còn dư 5 quả. Lượt 5 đến lượt hộp A "
                    "nhận nốt 5 quả nên sau cùng hộp A có 1 + 4 + 5 = 10 quả và hộp B "
                    "có 2 + 8 = 10 quả."
                ),
            },
        ],
        "steps": [
            "Đọc tổng số bóng N, khởi tạo hop_a = 0, hop_b = 0, con = N, can_bo = 1 và luot = 1.",
            "Trong khi con > 0, tính số bóng bỏ ở lượt này là bo = min(con, can_bo) rồi cộng vào hop_a nếu luot lẻ hoặc hop_b nếu luot chẵn.",
            "Trừ bo khỏi con, nhân đôi can_bo và tăng luot thêm 1; vì can_bo tăng gấp đôi mỗi bước nên vòng lặp chỉ chạy tối đa khoảng 50 lượt, sau đó in hop_a và hop_b.",
        ],
        "solution": (
            "# Mô phỏng theo từng lượt lũy thừa 2 với độ phức tạp O(log N)\n"
            "n = int(input())\n"
            "hop_a = 0\n"
            "hop_b = 0\n"
            "con = n\n"
            "can_bo = 1\n"
            "luot = 1\n"
            "while con > 0:\n"
            "    if con >= can_bo:\n"
            "        bo = can_bo\n"
            "    else:\n"
            "        bo = con\n"
            "    if luot % 2 == 1:\n"
            "        hop_a += bo\n"
            "    else:\n"
            "        hop_b += bo\n"
            "    con -= bo\n"
            "    can_bo *= 2\n"
            "    luot += 1\n"
            "print(hop_a, hop_b)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12", 1),
            ("20", 1),
            ("2", 1),
            ("10000", 1),
            ("1000000", 2),
            ("1048575", 2),
            ("1000000000", 2),
            ("1234567890123", 2),
            ("562949953421311", 2),
            ("1000000000000000", 2),
        ],
    },

    # ==================== NHÓM THUC-TE (7 BÀI) ====================

    # 15. TT074
    {
        "id": "TT074",
        "title": "Tính tiền mua gạch vuông ốp tường phòng học",
        "filename": "MUAGACHOPTUONG.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Dịp hè vừa qua, ban phụ huynh Trường Tiểu học Huỳnh Ngọc Huệ "
            "tại phường Ngũ Hành Sơn cùng nhau sửa sang lại bức tường hành "
            "lang cho sạch đẹp trước năm học mới. Bức tường hình chữ nhật có "
            "chiều ngang W xăng-ti-mét và chiều cao H xăng-ti-mét được dự "
            "kiến ốp kín bằng các viên gạch men hình vuông cạnh A xăng-ti-mét. "
            "Do cửa hàng chỉ bán nguyên viên và phần dư dọc theo cả hai chiều "
            "đều phải mua thêm hàng gạch mới với giá P nghìn đồng mỗi viên, "
            "bạn Thùy Linh muốn giúp bố dự trù tổng chi phí mua gạch."
        ),
        "requirement": (
            "Cho chiều rộng W, chiều cao H của bức tường, cạnh viên gạch vuông "
            "A và giá tiền P nghìn đồng mỗi viên gạch. Số viên gạch theo mỗi "
            "chiều được làm tròn lên thành ceil(W / A) và ceil(H / A). Tính "
            "tổng số tiền (nghìn đồng) cần trả để mua đủ gạch ốp kín tường."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi bốn số nguyên dương W, H, A, P cách nhau "
            "bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng số tiền (nghìn đồng) mua gạch.",
        "constraints": "10 <= W, H <= 10^4; 1 <= A <= 100; 1 <= P <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 10 <= W, H <= 500; 1 <= A <= 100; 1 <= P <= 1000.",
            "Subtest 2 (60%): 10 <= W, H <= 10^4; 1 <= A <= 100; 1 <= P <= 1000.",
        ],
        "examples": [
            {
                "input": "100 70 30 12",
                "explanation": (
                    "Theo chiều ngang dài 100 cm, chia cho cạnh gạch 30 cm làm tròn "
                    "lên cần 4 viên; theo chiều cao 70 cm làm tròn lên cần 3 viên. "
                    "Tổng số gạch cần mua là 4 * 3 = 12 viên, nhân giá 12 nghìn đồng "
                    "mỗi viên thành 144 nghìn đồng."
                ),
            },
            {
                "input": "240 120 40 15",
                "explanation": (
                    "Cả hai chiều đều chia hết cho cạnh gạch 40 cm nên cần 240 // 40 = 6 "
                    "cột và 120 // 40 = 3 hàng gạch. Tổng cộng cần 18 viên gạch với "
                    "chi phí 18 * 15 = 270 nghìn đồng."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên dương W, H, A, P trên cùng một dòng.",
            "Tính số viên gạch theo chiều ngang bằng (W + A - 1) // A và số viên theo chiều cao bằng (H + A - 1) // A.",
            "Nhân số viên chiều ngang, số viên chiều cao và đơn giá P rồi in ra tổng chi phí.",
        ],
        "solution": (
            "# Tính số gạch từng chiều bằng phép chia nguyên và cộng thêm 1 nếu còn dư\n"
            "w, h, a, p = map(int, input().split())\n"
            "so_ngang = w // a\n"
            "if w % a != 0:\n"
            "    so_ngang += 1\n"
            "so_doc = h // a\n"
            "if h % a != 0:\n"
            "    so_doc += 1\n"
            "so_vien = so_ngang * so_doc\n"
            "print(so_vien * p)"
        ),
        "starterCode": (
            "w, h, a, p = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100 70 30 12", 1),
            ("240 120 40 15", 1),
            ("10 10 100 25", 1),
            ("499 499 50 100", 1),
            ("1000 1000 30 20", 2),
            ("2501 1800 45 85", 2),
            ("5000 4000 60 150", 2),
            ("9999 9999 99 500", 2),
            ("10000 10000 1 1000", 2),
            ("8765 4321 37 789", 2),
        ],
    },

    # 16. TT075
    {
        "id": "TT075",
        "title": "Đổi tiền bằng bốn mệnh giá ít tờ nhất",
        "filename": "DOITIEN4MENHGIA.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Cuối buổi bán đồ handmade gây quỹ mùa xuân tại nhà sách thiếu nhi "
            "phường Hòa Xuân, bạn Phương Anh phụ cô giáo đổi số tiền mặt S "
            "nghìn đồng sang các tờ tiền mới cho gọn gàng. Quầy thu ngân đang "
            "có rất nhiều bốn loại mệnh giá là 50 nghìn, 20 nghìn, 5 nghìn và "
            "1 nghìn đồng. Để xếp xấp tiền gọn nhẹ nhất, cô giáo ưu tiên chọn "
            "tối đa số tờ mệnh giá lớn trước rồi mới lấy dần sang các mệnh giá "
            "nhỏ hơn. Phương Anh cần xác định chính xác số tờ của từng loại."
        ),
        "requirement": (
            "Cho số nguyên dương S (nghìn đồng). Áp dụng cách đổi tham lam lần "
            "lượt từ mệnh giá lớn đến nhỏ gồm 50, 20, 5 và 1 nghìn đồng để có "
            "tổng số tờ ít nhất. In ra 4 số nguyên tương ứng là số tờ loại 50, "
            "20, 5 và 1 nghìn đồng."
        ),
        "inputDesc": "Một dòng duy nhất ghi số nguyên dương S.",
        "outputDesc": (
            "In ra 4 số nguyên trên một dòng cách nhau bởi dấu cách lần lượt "
            "là số tờ mệnh giá 50, 20, 5 và 1 nghìn đồng."
        ),
        "constraints": "1 <= S <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 1000.",
            "Subtest 2 (60%): 1 <= S <= 10^6.",
        ],
        "examples": [
            {
                "input": "138",
                "explanation": (
                    "Với 138 nghìn đồng, đổi được 138 // 50 = 2 tờ 50 nghìn và còn "
                    "dư 38 nghìn. Tiếp tục lấy 38 // 20 = 1 tờ 20 nghìn (dư 18), "
                    "18 // 5 = 3 tờ 5 nghìn (dư 3) và 3 tờ 1 nghìn, nên kết quả là 2 1 3 3."
                ),
            },
            {
                "input": "95",
                "explanation": (
                    "Số tiền 95 nghìn đổi trước được 1 tờ 50 nghìn và còn lại 45 nghìn. "
                    "Phần 45 nghìn đổi tiếp thành 2 tờ 20 nghìn (dư 5), thêm 1 tờ 5 nghìn "
                    "và 0 tờ 1 nghìn nên in ra 1 2 1 0."
                ),
            },
        ],
        "steps": [
            "Đọc số tiền nguyên dương S từ dòng đầu vào.",
            "Tính số tờ 50 nghìn là t50 = S // 50 và cập nhật phần dư S = S % 50; làm tương tự lần lượt cho mệnh giá 20 và 5 nghìn.",
            "Phần dư cuối cùng chính là số tờ 1 nghìn t1; in ra bốn giá trị t50, t20, t5, t1 cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Duyệt danh sách bốn mệnh giá từ lớn đến nhỏ để đếm số tờ từng loại\n"
            "s = int(input())\n"
            "menh_gia = [50, 20, 5, 1]\n"
            "so_to = []\n"
            "for mg in menh_gia:\n"
            "    dem = s // mg\n"
            "    s = s % mg\n"
            "    so_to.append(str(dem))\n"
            "print(' '.join(so_to))"
        ),
        "starterCode": (
            "s = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("138", 1),
            ("95", 1),
            ("1", 1),
            ("999", 1),
            ("1234", 2),
            ("5000", 2),
            ("45678", 2),
            ("250049", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 17. TT076
    {
        "id": "TT076",
        "title": "Xếp loại phong trào đọc sách thiếu nhi",
        "filename": "DANHGIADOCSACH.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tháng đọc sách năm nay tại thư viện cộng đồng phường Liên Chiểu "
            "thu hút đông đảo học sinh tiểu học tham gia ghi nhật ký đọc hằng "
            "ngày. Cuối đợt tổng kết, ban tổ chức căn cứ vào hai chỉ số là "
            "tổng số trang P và số quyển sách B mà mỗi bạn đã hoàn thành để "
            "xếp bốn mức khen thưởng từ cao xuống thấp gồm XUAT_SAC, KHA, DAT "
            "và CAN_CO_GANG. Cô thủ thư muốn nhờ bạn Anh Thư kiểm tra nhanh "
            "mức xếp loại của từng bạn theo đúng tiêu chí quy định."
        ),
        "requirement": (
            "Cho hai số nguyên dương P (tổng số trang đã đọc) và B (số quyển "
            "sách đã đọc). Xếp loại theo thứ tự ưu tiên từ trên xuống dưới: "
            "nếu P >= 500 và B >= 5 in XUAT_SAC; ngược lại nếu P >= 300 hoặc "
            "B >= 3 in KHA; ngược lại nếu P >= 100 in DAT; còn lại in CAN_CO_GANG."
        ),
        "inputDesc": "Một dòng duy nhất ghi hai số nguyên dương P và B cách nhau bởi dấu cách.",
        "outputDesc": (
            "In ra đúng một xâu xếp loại trong bốn giá trị: XUAT_SAC, KHA, "
            "DAT hoặc CAN_CO_GANG."
        ),
        "constraints": "1 <= P <= 5000; 1 <= B <= 50.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P <= 1000; 1 <= B <= 50.",
            "Subtest 2 (60%): 1 <= P <= 5000; 1 <= B <= 50.",
        ],
        "examples": [
            {
                "input": "620 6",
                "explanation": (
                    "Học sinh đã đọc 620 trang (>= 500) và hoàn thành 6 quyển (>= 5). "
                    "Cả hai điều kiện của mức cao nhất đều thỏa mãn nên nhận xếp loại XUAT_SAC."
                ),
            },
            {
                "input": "280 4",
                "explanation": (
                    "Số trang 280 chưa đạt ngưỡng 500 nên không thuộc mức XUAT_SAC. "
                    "Tuy nhiên số quyển bằng 4 >= 3 thỏa mãn điều kiện mức thứ hai "
                    "nên kết quả xếp loại là KHA."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương P (số trang) và B (số quyển sách) từ dòng đầu vào.",
            "Kiểm tra điều kiện nghiêm ngặt nhất trước: nếu P >= 500 và B >= 5 thì in XUAT_SAC.",
            "Dùng cấu trúc elif kiểm tra tiếp P >= 300 hoặc B >= 3 để in KHA, rồi P >= 100 để in DAT, trường hợp còn lại in CAN_CO_GANG.",
        ],
        "solution": (
            "# Xét lần lượt bốn mức xếp loại theo đúng thứ tự ưu tiên\n"
            "p, b = map(int, input().split())\n"
            "if p >= 500 and b >= 5:\n"
            "    print('XUAT_SAC')\n"
            "elif p >= 300 or b >= 3:\n"
            "    print('KHA')\n"
            "elif p >= 100:\n"
            "    print('DAT')\n"
            "else:\n"
            "    print('CAN_CO_GANG')"
        ),
        "starterCode": (
            "p, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("620 6", 1),
            ("280 4", 1),
            ("150 2", 1),
            ("80 2", 1),
            ("500 5", 2),
            ("499 4", 2),
            ("1200 2", 2),
            ("99 1", 2),
            ("100 1", 2),
            ("5000 50", 2),
        ],
    },

    # 18. TT077
    {
        "id": "TT077",
        "title": "Tính tổng thu nhập nhân viên giao hàng",
        "filename": "LUONGGIAOHANG.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chú của bạn Bảo Nam giao sách và đồ dùng học tập quanh khu vực "
            "phường Cẩm Lệ. Cuối ngày, ứng dụng quản lý lưu lại quãng đường "
            "d_i (tính bằng ki-lô-mét nguyên) của từng đơn trong tổng số N đơn "
            "chú đã hoàn thành. Đơn dài không quá 3 km có công 15 nghìn đồng, "
            "còn đơn dài hơn 3 km cộng thêm 4 nghìn đồng cho mỗi km vượt quá "
            "3 km; riêng khi đạt từ 20 đơn trở lên sẽ có thêm thưởng 50 nghìn "
            "đồng. Bảo Nam muốn tính tổng thu nhập trong ngày giúp chú."
        ),
        "requirement": (
            "Cho N đơn hàng với quãng đường nguyên dương d_1, d_2, ..., d_N "
            "(km). Tiền công đơn thứ i là 15 nghìn đồng nếu d_i <= 3, ngược lại "
            "là 15 + (d_i - 3) * 4 nghìn đồng. Nếu N >= 20 thì cộng thêm 50 "
            "nghìn đồng tiền thưởng; tính tổng thu nhập (nghìn đồng)."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "d_1, d_2, ..., d_N cách nhau bởi dấu cách là quãng đường từng đơn."
        ),
        "outputDesc": "In ra một số nguyên là tổng thu nhập (nghìn đồng) của nhân viên.",
        "constraints": "1 <= N <= 10^4; 1 <= d_i <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= d_i <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= d_i <= 100.",
        ],
        "examples": [
            {
                "input": "4\n2 3 5 6",
                "explanation": (
                    "Hai đơn đầu 2 km và 3 km đều không quá 3 km nên mỗi đơn nhận 15 "
                    "nghìn đồng. Đơn 5 km nhận 15 + (5 - 3) * 4 = 23 nghìn và đơn 6 km "
                    "nhận 15 + (6 - 3) * 4 = 27 nghìn; vì chỉ có 4 < 20 đơn nên không "
                    "có thưởng, tổng thu nhập là 15 + 15 + 23 + 27 = 80 nghìn đồng."
                ),
            },
            {
                "input": "20\n2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 5",
                "explanation": (
                    "Trong 20 đơn hàng có 19 đơn dài 2 km nhận 19 * 15 = 285 nghìn và "
                    "1 đơn dài 5 km nhận 15 + 2 * 4 = 23 nghìn. Do số đơn đạt đúng 20 "
                    "nên được cộng thêm 50 nghìn tiền thưởng, tổng cộng thành 358 nghìn đồng."
                ),
            },
        ],
        "steps": [
            "Đọc số đơn hàng N và danh sách quãng đường d của N đơn hàng.",
            "Duyệt từng quãng đường x: nếu x <= 3 cộng 15 vào tổng, ngược lại cộng 15 + (x - 3) * 4 vào tổng.",
            "Sau vòng lặp kiểm tra nếu N >= 20 thì cộng thêm 50 nghìn tiền thưởng, cuối cùng in tổng thu nhập.",
        ],
        "solution": (
            "# Tính tiền công từng đơn theo ngưỡng 3 km và xét thưởng khi N >= 20\n"
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "thu_nhap = 0\n"
            "for km in ds:\n"
            "    if km <= 3:\n"
            "        thu_nhap += 15\n"
            "    else:\n"
            "        thu_nhap += 15 + (km - 3) * 4\n"
            "if n >= 20:\n"
            "    thu_nhap += 50\n"
            "print(thu_nhap)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n2 3 5 6", 1),
            ("20\n2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 5", 1),
            ("19\n" + " ".join("3" for _ in range(19)), 1),
            (
                "50\n" + " ".join(str(1 + (i * 7) % 25) for i in range(50)),
                1,
            ),
            (
                "200\n" + " ".join(str(1 + (i * 11) % 50) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(100) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(1 + (i * 19) % 100) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(3 if i % 2 == 0 else 4) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(1 + (i * 37) % 99) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(10 + (i * 23) % 91) for i in range(1200)),
                2,
            ),
        ],
    },

    # 19. TT078
    {
        "id": "TT078",
        "title": "Số thùng nước và số chai dư cho toàn trường",
        "filename": "THUNGNUOCCHOTRUONG.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho ngày hội thể thao học đường tại phường Sơn Trà, nhà "
            "trường cần đặt mua nước suối phát cho toàn thể học sinh của N lớp "
            "tham gia diễu hành, mỗi bạn nhận đúng 1 chai nước mát. Biết sĩ số "
            "của lớp thứ i là s_i học sinh và đại lý nước uống chỉ giao hàng "
            "theo nguyên thùng, mỗi thùng đóng sẵn đúng 24 chai. Bạn Tuấn Kiệt "
            "được cô y tế nhờ tính số thùng tối thiểu cần đặt cho cả trường "
            "cũng như số chai còn dư để dự phòng cho đội cổ vũ."
        ),
        "requirement": (
            "Cho N lớp học với sĩ số lần lượt là s_1, s_2, ..., s_N (mỗi học "
            "sinh cần 1 chai nước, mỗi thùng gồm đúng 24 chai). Tính và in ra "
            "hai số nguyên: số thùng ít nhất cần mua để đủ phát cho toàn bộ "
            "học sinh cả trường và số chai nước còn dư sau khi phát."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "s_1, s_2, ..., s_N cách nhau bởi dấu cách là sĩ số của từng lớp."
        ),
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi dấu cách lần lượt "
            "là số thùng ít nhất cần mua và số chai nước còn dư."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= s_i <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= s_i <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= s_i <= 100.",
        ],
        "examples": [
            {
                "input": "3\n30 28 25",
                "explanation": (
                    "Tổng số học sinh của ba lớp là 30 + 28 + 25 = 83 em. Mua 3 thùng "
                    "chỉ được 72 chai chưa đủ nên cần mua ít nhất 4 thùng gồm 96 chai, "
                    "sau khi phát hết 83 chai sẽ còn dư 96 - 83 = 13 chai."
                ),
            },
            {
                "input": "4\n35 32 34 30",
                "explanation": (
                    "Cả bốn lớp có tổng cộng 35 + 32 + 34 + 30 = 131 học sinh. Chia "
                    "cho 24 chai mỗi thùng và làm tròn lên ta cần 6 thùng tương ứng "
                    "144 chai, vì thế còn dư lại 144 - 131 = 13 chai."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng lớp N và danh sách sĩ số s của N lớp.",
            "Tính tổng số học sinh toàn trường tong_hs = sum(s).",
            "Tính số thùng ít nhất so_thung = (tong_hs + 23) // 24 và số chai còn dư con_du = so_thung * 24 - tong_hs, sau đó in ra hai số này.",
        ],
        "solution": (
            "# Cộng tổng học sinh cả trường rồi làm tròn lên theo mỗi thùng 24 chai\n"
            "n = int(input())\n"
            "si_so = list(map(int, input().split()))\n"
            "tong_hs = sum(si_so)\n"
            "so_thung = (tong_hs + 23) // 24\n"
            "con_du = so_thung * 24 - tong_hs\n"
            "print(so_thung, con_du)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "si_so = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n30 28 25", 1),
            ("4\n35 32 34 30", 1),
            ("2\n24 48", 1),
            (
                "50\n" + " ".join(str(25 + (i * 7) % 20) for i in range(50)),
                1,
            ),
            (
                "200\n" + " ".join(str(30 + (i * 13) % 35) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(48) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(1 + (i * 29) % 100) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(100) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(20 + (i * 17) % 60) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(1 + (i * 43) % 99) for i in range(1200)),
                2,
            ),
        ],
    },

    # 20. TT079
    {
        "id": "TT079",
        "title": "Chọn gói cước 4G tiết kiệm nhất cho N ngày",
        "filename": "GOICUOC4G.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Gia đình bạn Khánh Vy ở xã Hòa Vang lắp một bộ phát mạng 4G phục "
            "vụ camera vườn cây ăn quả cần duy trì kết nối liên tục ít nhất N "
            "ngày. Nhà mạng cung cấp ba loại gói cước có thể mua lặp lại nhiều "
            "lần tùy ý: gói lẻ 1 ngày giá A đồng, gói tuần 7 ngày giá B đồng "
            "và gói tháng 30 ngày giá C đồng. Có thể mua dư ngày hơn N miễn là "
            "tổng số tiền trả ra ít nhất có thể. Khánh Vy muốn tìm mức chi phí "
            "tối thiểu ngay cả khi kế hoạch kéo dài nhiều năm."
        ),
        "requirement": (
            "Cho số ngày cần sử dụng N và giá tiền của ba gói cước: 1 ngày giá "
            "A, 7 ngày giá B và 30 ngày giá C. Mỗi gói có thể mua số lượng tùy "
            "ý sao cho tổng số ngày đạt ít nhất N. Tìm tổng chi phí nhỏ nhất."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi bốn số nguyên dương N, A, B, C cách nhau "
            "bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng chi phí nhỏ nhất để dùng ít nhất N ngày.",
        "constraints": "1 <= N <= 10^12; 1 <= A, B, C <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= A, B, C <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= A, B, C <= 10^6.",
        ],
        "examples": [
            {
                "input": "10 10 50 180",
                "explanation": (
                    "Mua 1 gói tuần 7 ngày giá 50 và 3 gói lẻ 1 ngày giá 30 mất tổng "
                    "cộng 80 đồng. Phương án này rẻ hơn mua 2 gói tuần (100 đồng) hay "
                    "10 gói lẻ (100 đồng) nên chi phí nhỏ nhất bằng 80."
                ),
            },
            {
                "input": "26 10 50 150",
                "explanation": (
                    "Mua 3 gói tuần và 5 gói lẻ tốn 3 * 50 + 5 * 10 = 200 đồng, còn "
                    "mua 4 gói tuần tốn 200 đồng. Ngược lại, mua thẳng 1 gói 30 ngày "
                    "dư 4 ngày chỉ mất 150 đồng nên đáp án tối ưu là 150."
                ),
            },
        ],
        "steps": [
            "Đọc N, A, B, C; nhận xét BCNN(1, 7, 30) = 210 ngày có giá rẻ nhất bằng gia210 = min(210 * A, 30 * B, 7 * C).",
            "Nếu N > 420 thì tách sẵn so_khoi = (N - 420) // 210 khối 210 ngày rẻ nhất và chỉ giữ lại phần dư du = N - so_khoi * 210 (tối đa 629 ngày).",
            "Chạy quy hoạch động trên đoạn 0..du với dp[i] là chi phí nhỏ nhất để dùng ít nhất i ngày: dp[i] = min(dp[i - 1] + A, dp[max(0, i - 7)] + B, dp[max(0, i - 30)] + C).",
            "Cộng so_khoi * gia210 với dp[du] rồi in ra tổng chi phí nhỏ nhất.",
        ],
        "solution": (
            "# Tách các khối 210 ngày = BCNN(7, 30) rẻ nhất rồi quy hoạch động phần dư <= 629\n"
            "n, a, b, c = map(int, input().split())\n"
            "gia210 = min(210 * a, 30 * b, 7 * c)\n"
            "if n > 420:\n"
            "    so_khoi = (n - 420) // 210\n"
            "    du = n - so_khoi * 210\n"
            "else:\n"
            "    so_khoi = 0\n"
            "    du = n\n"
            "dp = [0] * (du + 1)\n"
            "for i in range(1, du + 1):\n"
            "    p1 = dp[i - 1] + a\n"
            "    p7 = dp[i - 7] + b if i >= 7 else b\n"
            "    p30 = dp[i - 30] + c if i >= 30 else c\n"
            "    nho = p1\n"
            "    if p7 < nho:\n"
            "        nho = p7\n"
            "    if p30 < nho:\n"
            "        nho = p30\n"
            "    dp[i] = nho\n"
            "print(so_khoi * gia210 + dp[du])"
        ),
        "starterCode": (
            "n, a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 10 50 180", 1),
            ("26 10 50 150", 1),
            ("44 20 110 490", 1),
            ("199 15 95 410", 1),
            ("1000 100 650 2800", 2),
            ("100000 50 400 1600", 2),
            ("999999 1000 6000 25000", 2),
            ("1000000000 100 700 2999", 2),
            ("123456789012 99999 699990 299999", 2),
            ("1000000000000 1000000 999999 999998", 2),
        ],
    },

    # 21. TT080
    {
        "id": "TT080",
        "title": "Số năm trồng rừng đạt chỉ tiêu phủ xanh",
        "filename": "TRONGRUNGTHUONGNIEN.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chiến dịch phủ xanh đồi trọc tại xã Bà Nà hiện đang quản lý một "
            "khu rừng phòng hộ có sẵn S cây trưởng thành. Để mở rộng diện tích "
            "rừng đạt tối thiểu M cây, mỗi năm địa phương đều tăng quy mô trồng "
            "mới: riêng năm thứ k sẽ trồng thêm A + (k - 1) * D cây non, nhưng "
            "trung bình mỗi năm cũng có B cây già bị khô héo (luôn đảm bảo "
            "B < A). Bạn Quang Minh muốn tính chính xác cần ít nhất bao nhiêu "
            "năm để tổng số cây trong rừng đạt từ M cây trở lên."
        ),
        "requirement": (
            "Cho số cây ban đầu S, mục tiêu M (S < M) cùng các tham số nguyên "
            "dương A, B, D (B < A). Trong năm thứ k (k = 1, 2, ...), số cây "
            "tăng thêm ròng là A + (k - 1) * D - B. Tìm số năm nguyên dương k "
            "nhỏ nhất sao cho tổng số cây sau k năm lớn hơn hoặc bằng M."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên S và M cách nhau bởi dấu cách. Dòng 2 "
            "ghi ba số nguyên dương A, B, D cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên dương là số năm ít nhất để khu rừng đạt từ M cây trở lên.",
        "constraints": "0 <= S <= 10^9; S < M <= 10^15; 1 <= B < A <= 10^6; 1 <= D <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 0 <= S < M <= 10^5; 1 <= B < A <= 1000; 1 <= D <= 1000.",
            "Subtest 2 (60%): 0 <= S <= 10^9; S < M <= 10^15; 1 <= B < A <= 10^6; 1 <= D <= 10^6.",
        ],
        "examples": [
            {
                "input": "100 130\n12 5 4",
                "explanation": (
                    "Năm 1 trồng 12 và héo 5 nên tăng ròng 7 cây, tổng lên 107 cây. "
                    "Năm 2 tăng ròng 16 - 5 = 11 cây thành 118 cây, và năm 3 tăng "
                    "ròng 20 - 5 = 15 cây thành 133 >= 130 nên cần ít nhất 3 năm."
                ),
            },
            {
                "input": "50 200\n20 10 10",
                "explanation": (
                    "Lượng cây tăng ròng qua từng năm lần lượt là 10, 20, 30, 40 và "
                    "50 cây. Cộng dồn sau 5 năm ta có 50 + (10 + 20 + 30 + 40 + 50) = 200 "
                    "cây, chạm đúng mục tiêu 200 cây ở năm thứ 5."
                ),
            },
        ],
        "steps": [
            "Đọc S, M ở dòng 1 và A, B, D ở dòng 2.",
            "Thiết lập công thức tổng số cây sau k năm là S + k * (A - B) + k * (k - 1) // 2 * D, nhận thấy hàm này tăng chặt theo k.",
            "Tìm kiếm nhị phân số năm k trong đoạn [1, 10^8]: với mỗi mốc giữa mid, nếu tổng số cây sau mid năm >= M thì lưu đáp án và thu hẹp về bên trái, ngược lại tăng cận dưới lên mid + 1.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân số năm k theo công thức tổng cấp số cộng O(log M)\n"
            "s, m = map(int, input().split())\n"
            "a, b, d = map(int, input().split())\n"
            "lo = 1\n"
            "hi = 100000000\n"
            "kq = hi\n"
            "while lo <= hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    tong_cay = s + mid * (a - b) + (mid * (mid - 1) // 2) * d\n"
            "    if tong_cay >= m:\n"
            "        kq = mid\n"
            "        hi = mid - 1\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "s, m = map(int, input().split())\n"
            "a, b, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100 130\n12 5 4", 1),
            ("50 200\n20 10 10", 1),
            ("0 5\n10 5 1", 1),
            ("1000 100000\n50 40 3", 1),
            ("0 1000000000\n100 99 1", 2),
            ("500000000 1000000000000\n1000 500 200", 2),
            ("1000000000 1000000000000000\n1000000 999999 1000000", 2),
            ("0 1000000000000000\n2 1 1", 2),
            ("123456789 987654321012345\n50000 12345 777", 2),
            ("999999999 1000000000000000\n2000 1999 5", 2),
        ],
    },

    # ==================== NHÓM TOI-UU (7 BÀI) ====================

    # 22. TU074
    {
        "id": "TU074",
        "title": "Tổng lẻ lớn nhất của hai phần tử",
        "filename": "TONGLELONNHAT2SO.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong vòng thi đấu trí của câu lạc bộ toán tuổi thơ tại phường "
            "Hải Châu, mỗi đội được phát một khay gồm N tấm thẻ ghi các số "
            "nguyên dương, đảm bảo trong khay luôn có cả thẻ mang số chẵn lẫn "
            "thẻ mang số lẻ. Luật chơi yêu cầu chọn đúng 2 tấm thẻ ở hai vị "
            "trí khác nhau sao cho tổng hai số trên thẻ phải là một số lẻ và "
            "đạt giá trị càng cao càng tốt. Bạn Bảo Châu muốn tìm nhanh tổng "
            "điểm cao nhất mà đội mình có thể ghi được."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N (đảm bảo có ít nhất "
            "1 số chẵn và 1 số lẻ). Tìm tổng lớn nhất có thể của hai phần tử "
            "ở hai vị trí khác nhau sao cho tổng của chúng là một số lẻ."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng lẻ lớn nhất của hai phần tử trong dãy.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n4 9 6 11 8",
                "explanation": (
                    "Để tổng hai số là số lẻ thì phải ghép đúng một số chẵn với một "
                    "số lẻ. Số chẵn lớn nhất trong dãy là 8 và số lẻ lớn nhất là 11, "
                    "ghép lại cho tổng lẻ cao nhất bằng 8 + 11 = 19."
                ),
            },
            {
                "input": "4\n20 14 7 15",
                "explanation": (
                    "Trong các phần tử chẵn {20, 14} số lớn nhất là 20, còn trong các "
                    "phần tử lẻ {7, 15} số lớn nhất là 15. Tổng lẻ lớn nhất tạo thành "
                    "từ hai thẻ khác nhau là 20 + 15 = 35."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng phần tử N và danh sách N số nguyên dương a.",
            "Nhận xét tổng hai số là số lẻ khi và chỉ khi một số là chẵn và một số là lẻ; khởi tạo max_chan = 0 và max_le = 0.",
            "Duyệt qua từng phần tử x của dãy để cập nhật số chẵn lớn nhất max_chan và số lẻ lớn nhất max_le, rồi in ra max_chan + max_le.",
        ],
        "solution": (
            "# Tổng lẻ lớn nhất chính bằng số chẵn lớn nhất cộng số lẻ lớn nhất\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "max_chan = 0\n"
            "max_le = 0\n"
            "for x in a:\n"
            "    if x % 2 == 0:\n"
            "        if x > max_chan:\n"
            "            max_chan = x\n"
            "    else:\n"
            "        if x > max_le:\n"
            "            max_le = x\n"
            "print(max_chan + max_le)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n4 9 6 11 8", 1),
            ("4\n20 14 7 15", 1),
            ("2\n1 2", 1),
            (
                "100\n" + " ".join(str(1 + (i * 97) % 10000) for i in range(100)),
                1,
            ),
            (
                "200\n" + " ".join(str(1000000 if i == 0 else (999999 if i == 199 else 2 * i + 2)) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(1 + (i * 3571) % 1000000) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(2 * i + 1 if i < 599 else 500000) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1000000 - i) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(1 + (i * 7919) % 999999) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(999998 if i == 600 else (1 + (i * 2) % 999997)) for i in range(1200)),
                2,
            ),
        ],
    },

    # 23. TU075
    {
        "id": "TU075",
        "title": "Tổng lớn nhất và nhỏ nhất khi bỏ đúng một hộp",
        "filename": "BO1HOPMAXMIN.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Đội tình nguyện thiếu nhi phường An Hải chuẩn bị N thùng quà trung "
            "thu xếp dọc hành lang nhà sinh hoạt cộng đồng, mỗi thùng chứa một "
            "số lượng bánh kẹo ghi sẵn ngoài vỏ. Vì xe tải nhỏ chỉ chở vừa đúng "
            "N - 1 thùng trong chuyến đầu tiên nên bắt buộc phải để lại đúng "
            "1 thùng bất kỳ cho chuyến sau. Bạn Đức Anh muốn tính trước cả hai "
            "khả năng cực đại và cực tiểu cho tổng số bánh kẹo mang theo trên "
            "chuyến xe đầu."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N là giá trị của N hộp "
            "quà. Khi bỏ đi đúng 1 hộp bất kỳ và giữ lại N - 1 hộp còn lại, "
            "tính và in ra hai số nguyên: tổng giá trị lớn nhất có thể và tổng "
            "giá trị nhỏ nhất có thể."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi dấu cách lần lượt "
            "là tổng lớn nhất có thể và tổng nhỏ nhất có thể của N - 1 hộp."
        ),
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n4 10 3 7 6",
                "explanation": (
                    "Tổng giá trị cả 5 hộp là 4 + 10 + 3 + 7 + 6 = 30. Để phần còn "
                    "lại lớn nhất ta bỏ hộp nhỏ nhất là 3 được 30 - 3 = 27; để phần "
                    "còn lại nhỏ nhất ta bỏ hộp lớn nhất là 10 được 30 - 10 = 20."
                ),
            },
            {
                "input": "4\n15 15 8 22",
                "explanation": (
                    "Cả bốn hộp có tổng bằng 60, trong đó giá trị nhỏ nhất là 8 và "
                    "giá trị lớn nhất là 22. Sau khi bỏ đúng một hộp, tổng lớn nhất "
                    "đạt 60 - 8 = 52 và tổng nhỏ nhất đạt 60 - 22 = 38."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng hộp N và danh sách giá trị a gồm N số nguyên dương.",
            "Tính tổng toàn bộ dãy tong = sum(a), giá trị nhỏ nhất nho_nhat = min(a) và giá trị lớn nhất lon_nhat = max(a).",
            "Tổng lớn nhất khi bỏ 1 hộp là tong - nho_nhat, tổng nhỏ nhất là tong - lon_nhat; in hai kết quả cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Bỏ phần tử nhỏ nhất được tổng lớn nhất, bỏ phần tử lớn nhất được tổng nhỏ nhất\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = sum(a)\n"
            "nho = min(a)\n"
            "lon = max(a)\n"
            "print(tong - nho, tong - lon)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n4 10 3 7 6", 1),
            ("4\n15 15 8 22", 1),
            ("2\n100 100", 1),
            (
                "100\n" + " ".join(str(50 + (i * 131) % 9000) for i in range(100)),
                1,
            ),
            (
                "200\n" + " ".join(str(1000000) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(1 + (i * 4999) % 1000000) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(1000000 - i * 1000) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1 + (i * 12347) % 999999) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(500000 + ((i * 773) % 500001)) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(1 + (i * 8887) % 1000000) for i in range(1200)),
                2,
            ),
        ],
    },

    # 24. TU076
    {
        "id": "TU076",
        "title": "Đổi đúng số tiền S bằng ít đồng xu nhất",
        "filename": "DOIXUITNHAT_DP.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Gian hàng trò chơi toán học trong ngày hội STEM tại Trường Tiểu "
            "học Hoàng Diệu ở phường Thanh Khê sử dụng một bộ gồm M loại đồng "
            "xu lưu niệm mang các mệnh giá tùy chọn (trong đó luôn có sẵn đồng "
            "xu mệnh giá 1 để chắc chắn đổi được mọi số tiền). Mỗi loại đồng "
            "xu đều có số lượng không giới hạn. Bạn Trung Kiên muốn tìm cách "
            "ghép sao cho tổng mệnh giá bằng đúng S nhưng số đồng xu phải dùng "
            "ít nhất, bởi cách chọn tham lam chưa chắc đã tối ưu."
        ),
        "requirement": (
            "Cho M loại mệnh giá xu c_1, c_2, ..., c_M (luôn chứa mệnh giá 1, "
            "mỗi loại dùng không giới hạn số lượng) và số tiền nguyên dương S. "
            "Tìm số lượng đồng xu ít nhất cần dùng để tổng mệnh giá bằng đúng S."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và S cách nhau bởi dấu cách. "
            "Dòng 2 ghi M số nguyên dương c_1, c_2, ..., c_M cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số đồng xu ít nhất để đổi đúng S đồng.",
        "constraints": "1 <= M <= 20; 1 <= c_i <= 1000; 1 <= S <= 5000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M <= 20; 1 <= c_i <= 200; 1 <= S <= 200.",
            "Subtest 2 (60%): 1 <= M <= 20; 1 <= c_i <= 1000; 1 <= S <= 5000.",
        ],
        "examples": [
            {
                "input": "3 6\n1 3 4",
                "explanation": (
                    "Nếu chọn tham lam đồng xu 4 trước sẽ phải thêm hai đồng 1 thành "
                    "3 đồng xu (4 + 1 + 1). Tuy nhiên dùng hai đồng xu mệnh giá 3 "
                    "(3 + 3 = 6) chỉ tốn đúng 2 đồng xu nên đáp án tối ưu là 2."
                ),
            },
            {
                "input": "4 17\n1 5 6 9",
                "explanation": (
                    "Nếu chọn tham lam đồng 9 rồi đồng 6 sẽ còn dư 2 phải dùng thêm "
                    "hai đồng 1, mất tổng cộng 4 đồng xu. Ngược lại, ghép hai đồng 6 "
                    "và một đồng 5 tạo đúng 6 + 6 + 5 = 17 chỉ tốn 3 đồng xu."
                ),
            },
        ],
        "steps": [
            "Đọc số loại xu M, số tiền cần đổi S và danh sách M mệnh giá xu.",
            "Tạo mảng quy hoạch động dp độ dài S + 1 với dp[0] = 0 và các phần tử còn lại khởi tạo bằng S + 1 (đại diện cho vô cực), trong đó dp[x] là số xu ít nhất để đổi đúng x đồng.",
            "Duyệt từng mệnh giá c và cập nhật x từ c đến S: nếu dp[x - c] + 1 < dp[x] thì gán dp[x] = dp[x - c] + 1; sau cùng in dp[S].",
        ],
        "solution": (
            "# Quy hoạch động 1 chiều O(M * S) tìm số đồng xu ít nhất đổi đúng S\n"
            "m, s = map(int, input().split())\n"
            "xu = list(map(int, input().split()))\n"
            "dp = [s + 1] * (s + 1)\n"
            "dp[0] = 0\n"
            "for c in xu:\n"
            "    for x in range(c, s + 1):\n"
            "        if dp[x - c] + 1 < dp[x]:\n"
            "            dp[x] = dp[x - c] + 1\n"
            "print(dp[s])"
        ),
        "starterCode": (
            "m, s = map(int, input().split())\n"
            "xu = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 6\n1 3 4", 1),
            ("4 17\n1 5 6 9", 1),
            ("3 24\n1 9 10", 1),
            ("6 197\n1 7 13 29 53 97", 1),
            ("5 500\n1 12 19 37 73", 2),
            ("8 1234\n1 4 9 16 25 49 81 121", 2),
            ("10 2500\n1 7 15 28 45 77 111 233 377 610", 2),
            ("12 3789\n1 6 13 27 41 68 95 144 217 349 512 777", 2),
            ("15 4444\n1 3 8 17 29 44 67 99 131 193 257 383 521 719 997", 2),
            ("20 5000\n1 5 11 19 31 47 64 89 113 157 211 277 353 431 523 619 733 829 911 991", 2),
        ],
    },

    # 25. TU077
    {
        "id": "TU077",
        "title": "Cắt thanh gỗ thu tổng giá bán lớn nhất",
        "filename": "CATGOGIAMAX.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Ở xưởng chế tác đồ dùng học tập tại xã Hòa Tiến, bác thợ mộc có "
            "một thanh gỗ dài nguyên vẹn đúng N mét muốn cắt thành các đoạn "
            "dài số nguyên mét để bán làm thước kẻ và khung bảng. Bảng giá niêm "
            "yết ghi rõ mức giá p_k của đoạn gỗ dài k mét cho từng độ dài từ "
            "1 đến N mét, có thể giữ nguyên không cắt hoặc chia thành bao nhiêu "
            "đoạn tùy ý. Bạn Gia Hân muốn tìm phương án cắt thanh gỗ sao cho "
            "tổng số tiền thu về là lớn nhất."
        ),
        "requirement": (
            "Cho độ dài thanh gỗ N (mét) và bảng giá p_1, p_2, ..., p_N trong "
            "đó p_k là giá bán một đoạn gỗ dài k mét. Tìm tổng số tiền lớn nhất "
            "có thể thu được khi cắt thanh gỗ thành một hoặc nhiều đoạn có độ "
            "dài nguyên dương tổng bằng N."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "p_1, p_2, ..., p_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng giá bán lớn nhất có thể thu được.",
        "constraints": "1 <= N <= 1000; 1 <= p_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20; 1 <= p_i <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 1000; 1 <= p_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "4\n1 5 8 9",
                "explanation": (
                    "Nếu giữ nguyên thanh dài 4 mét chỉ bán được 9, còn cắt thành "
                    "đoạn 1 mét và 3 mét bán được 1 + 8 = 9. Cắt thành hai đoạn dài "
                    "2 mét thu được 5 + 5 = 10, đây là giá trị lớn nhất có thể."
                ),
            },
            {
                "input": "5\n2 5 9 10 11",
                "explanation": (
                    "Cắt thanh 5 mét thành đoạn 3 mét (giá 9) và đoạn 2 mét (giá 5) "
                    "thu được 9 + 5 = 14. Phương án này vượt trội hơn giữ nguyên (11) "
                    "hay cắt năm đoạn 1 mét (10) nên kết quả là 14."
                ),
            },
        ],
        "steps": [
            "Đọc độ dài N và bảng giá p gồm N số nguyên dương (đoạn dài k có giá p[k - 1]).",
            "Tạo mảng quy hoạch động dp kích thước N + 1 với dp[0] = 0, trong đó dp[d] lưu tổng tiền lớn nhất có thể thu được từ thanh gỗ dài d mét.",
            "Với mỗi độ dài d từ 1 đến N, thử mọi nhát cắt đầu tiên dài k từ 1 đến d để cập nhật dp[d] = max(dp[d], p[k - 1] + dp[d - k]), cuối cùng in dp[N].",
        ],
        "solution": (
            "# Quy hoạch động bài toán cắt thanh gỗ (Rod Cutting) O(N^2)\n"
            "n = int(input())\n"
            "gia = list(map(int, input().split()))\n"
            "dp = [0] * (n + 1)\n"
            "for dai in range(1, n + 1):\n"
            "    tot = 0\n"
            "    for cat in range(1, dai + 1):\n"
            "        val = gia[cat - 1] + dp[dai - cat]\n"
            "        if val > tot:\n"
            "            tot = val\n"
            "    dp[dai] = tot\n"
            "print(dp[n])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "gia = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n1 5 8 9", 1),
            ("5\n2 5 9 10 11", 1),
            ("1\n42", 1),
            (
                "20\n" + " ".join(str((i + 1) * 10 + ((i * 17) % 25)) for i in range(20)),
                1,
            ),
            (
                "100\n" + " ".join(str((i + 1) * 50 + ((i * 73) % 120)) for i in range(100)),
                2,
            ),
            (
                "200\n" + " ".join(str(1000 if i == 6 else (i + 1) * 100) for i in range(200)),
                2,
            ),
            (
                "300\n" + " ".join(str(500 + ((i * 199) % 5000)) for i in range(300)),
                2,
            ),
            (
                "400\n" + " ".join(str((i + 1) * 200 + ((i * 313) % 900)) for i in range(400)),
                2,
            ),
            (
                "500\n" + " ".join(str(100000 if i == 0 else (i + 1) * 150) for i in range(500)),
                2,
            ),
            (
                "600\n" + " ".join(str((i + 1) * 120 + ((i * 577) % 1500)) for i in range(600)),
                2,
            ),
        ],
    },

    # 26. TU078
    {
        "id": "TU078",
        "title": "Leo cầu thang đến bậc cuối với chi phí nhỏ nhất",
        "filename": "CAUTHANGCHIPHIMIN.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Lối đi bộ lên đài quan sát nhỏ gần danh thắng phường Ngũ Hành Sơn "
            "có N bậc đá đánh số từ 1 đến N. Trong trò chơi vượt chướng ngại "
            "vật cùng câu lạc bộ thể chất, mỗi bậc đá thứ i được gắn một điểm "
            "năng lượng tiêu hao c_i. Xuất phát từ mặt đất, người chơi được "
            "bước lên bậc 1 hoặc nhảy thẳng lên bậc 2; sau đó từ bất kỳ bậc "
            "nào đều có thể tiến 1 hoặc 2 bậc cho tới khi đặt chân đúng lên "
            "bậc N. Bạn Hữu Nghĩa muốn tìm hành trình tốn ít năng lượng nhất."
        ),
        "requirement": (
            "Cho N bậc cầu thang (N >= 2) với chi phí bước lên bậc thứ i là "
            "c_i. Từ mặt đất có thể bước lên bậc 1 hoặc bậc 2; từ mỗi bậc có "
            "thể tiến thêm 1 hoặc 2 bậc và kết thúc tại đúng bậc N (phải trả "
            "cả chi phí c_N). Tìm tổng chi phí nhỏ nhất để lên tới bậc N."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "c_1, c_2, ..., c_N cách nhau bởi dấu cách là chi phí của từng bậc."
        ),
        "outputDesc": "In ra một số nguyên là tổng chi phí nhỏ nhất để đặt chân lên bậc N.",
        "constraints": "2 <= N <= 10^5; 1 <= c_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 20; 1 <= c_i <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= c_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "3\n10 15 20",
                "explanation": (
                    "Đi từ mặt đất lên bậc 1 tốn 10, rồi nhảy 2 bậc thẳng lên bậc 3 "
                    "tốn thêm 20 thành tổng 30. Phương án này rẻ hơn đi qua bậc 2 "
                    "(15 + 20 = 35) hay đi đủ ba bậc (45) nên chi phí nhỏ nhất là 30."
                ),
            },
            {
                "input": "5\n4 12 3 9 5",
                "explanation": (
                    "Lộ trình tối ưu bước lên bậc 1 (4), nhảy lên bậc 3 (thêm 3 thành "
                    "7) rồi nhảy thẳng lên bậc 5 (thêm 5 thành 12). Không có đường đi "
                    "nào khác tới bậc 5 tốn ít hơn 12 nên đáp án là 12."
                ),
            },
        ],
        "steps": [
            "Đọc số bậc N và danh sách chi phí c gồm N phần tử (chỉ số 0 ứng với bậc 1, chỉ số N - 1 ứng với bậc N).",
            "Khởi tạo hai biến trạng thái: truoc2 = c[0] là chi phí nhỏ nhất tới bậc 1 và truoc1 = c[1] là chi phí nhỏ nhất tới bậc 2 (vì từ mặt đất nhảy thẳng lên bậc 2 luôn rẻ hơn đi qua bậc 1).",
            "Duyệt chỉ số i từ 2 đến N - 1, tính hien_tai = c[i] + min(truoc1, truoc2) rồi dịch hai biến truoc2 = truoc1, truoc1 = hien_tai; cuối cùng in truoc1.",
        ],
        "solution": (
            "# Quy hoạch động tối ưu bộ nhớ O(1) với hai biến lưu hai bậc liền trước\n"
            "n = int(input())\n"
            "c = list(map(int, input().split()))\n"
            "truoc2 = c[0]\n"
            "truoc1 = c[1]\n"
            "for i in range(2, n):\n"
            "    nho = truoc1 if truoc1 < truoc2 else truoc2\n"
            "    hien_tai = c[i] + nho\n"
            "    truoc2 = truoc1\n"
            "    truoc1 = hien_tai\n"
            "print(truoc1)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "c = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n10 15 20", 1),
            ("5\n4 12 3 9 5", 1),
            ("2\n500 200", 1),
            (
                "20\n" + " ".join(str(10 + ((i * 73) % 900)) for i in range(20)),
                1,
            ),
            (
                "200\n" + " ".join(str(1000000000 if i % 2 == 0 else 1) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(1000000000) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(1 + ((i * 9876543) % 1000000000)) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1000000000 - i * 1000000) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(500000000 + ((i * 1234567) % 500000000)) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(1 + ((i * 31415927) % 999999999)) for i in range(1200)),
                2,
            ),
        ],
    },

    # 27. TU079
    {
        "id": "TU079",
        "title": "Tổng giá trị lớn nhất khi ghép cặp hai dãy",
        "filename": "TONGMAXGHEP2MANG.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong vòng chung kết giải đấu cờ vua đồng đội của học sinh tiểu "
            "học phường Hòa Xuân, có N bạn thuộc đội Áo Xanh mang điểm kỹ năng "
            "a_1..a_N và N bạn thuộc đội Áo Đỏ mang điểm kỹ năng b_1..b_N. Ban "
            "tổ chức ghép mỗi bạn đội Áo Xanh với đúng một bạn đội Áo Đỏ thành "
            "N cặp thi đấu biểu diễn, mỗi cặp được cộng điểm hào hứng bằng giá "
            "trị lớn hơn trong hai điểm kỹ năng của cặp đó. Bạn Minh Trí muốn "
            "xếp lịch ghép cặp sao cho tổng điểm hào hứng của N cặp đạt cực đại."
        ),
        "requirement": (
            "Cho hai dãy cùng độ dài N gồm các số nguyên dương a_1..a_N và "
            "b_1..b_N. Cần ghép một-một mỗi phần tử của dãy A với đúng một "
            "phần tử của dãy B thành N cặp; giá trị của mỗi cặp là số lớn hơn "
            "trong hai phần tử. Tìm tổng giá trị lớn nhất có thể của N cặp."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương của "
            "dãy A. Dòng 3 ghi N số nguyên dương của dãy B, các số cách nhau "
            "bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng N giá trị lớn nhất sau khi ghép cặp.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i, b_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i, b_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i, b_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "3\n2 8 5\n6 3 9",
                "explanation": (
                    "Sắp dãy A tăng dần thành [2, 5, 8] và dãy B giảm dần thành "
                    "[9, 6, 3]. Ghép tương ứng từng vị trí ta được ba cặp (2, 9), "
                    "(5, 6) và (8, 3) có giá trị lớn hơn lần lượt là 9, 6 và 8, tạo "
                    "tổng tối đa 9 + 6 + 8 = 23."
                ),
            },
            {
                "input": "4\n10 4 7 1\n5 12 2 8",
                "explanation": (
                    "Sau khi sắp A tăng dần [1, 4, 7, 10] và B giảm dần [12, 8, 5, 2], "
                    "bốn cặp thu được là (1, 12), (4, 8), (7, 5) và (10, 2). Lấy giá "
                    "trị lớn hơn ở từng cặp rồi cộng lại cho tổng 12 + 8 + 7 + 10 = 37."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng N cùng hai danh sách a và b.",
            "Sắp xếp danh sách a theo thứ tự tăng dần và danh sách b theo thứ tự giảm dần để tránh lãng phí hai số cùng lớn ghép chung một cặp.",
            "Duyệt chỉ số i từ 0 đến N - 1, cộng max(a[i], b[i]) vào biến tổng rồi in kết quả.",
        ],
        "solution": (
            "# Sắp A tăng dần và B giảm dần rồi cộng max(a[i], b[i]) trong O(N log N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "a.sort()\n"
            "b.sort(reverse=True)\n"
            "tong = 0\n"
            "for i in range(n):\n"
            "    if a[i] >= b[i]:\n"
            "        tong += a[i]\n"
            "    else:\n"
            "        tong += b[i]\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n2 8 5\n6 3 9", 1),
            ("4\n10 4 7 1\n5 12 2 8", 1),
            ("1\n45\n78", 1),
            (
                "100\n"
                + " ".join(str(1 + ((i * 197) % 10000)) for i in range(100))
                + "\n"
                + " ".join(str(1 + ((i * 313) % 10000)) for i in range(100)),
                1,
            ),
            (
                "200\n"
                + " ".join(str(1000000000 - i * 100000) for i in range(200))
                + "\n"
                + " ".join(str(1000000000 - i * 100000) for i in range(200)),
                2,
            ),
            (
                "400\n"
                + " ".join(str(1 + ((i * 9876543) % 1000000000)) for i in range(400))
                + "\n"
                + " ".join(str(1 + ((i * 7654321) % 1000000000)) for i in range(400)),
                2,
            ),
            (
                "600\n"
                + " ".join(str(1000000000) for i in range(600))
                + "\n"
                + " ".join(str(1) for i in range(600)),
                2,
            ),
            (
                "800\n"
                + " ".join(str(1 + ((i * 12345679) % 999999999)) for i in range(800))
                + "\n"
                + " ".join(str(1 + ((i * 23456789) % 999999999)) for i in range(800)),
                2,
            ),
            (
                "1000\n"
                + " ".join(str(500000000 + ((i * 456789) % 500000000)) for i in range(1000))
                + "\n"
                + " ".join(str(100000000 + ((i * 987654) % 900000000)) for i in range(1000)),
                2,
            ),
            (
                "1200\n"
                + " ".join(str(1 + ((i * 55555553) % 1000000000)) for i in range(1200))
                + "\n"
                + " ".join(str(1 + ((i * 33333337) % 1000000000)) for i in range(1200)),
                2,
            ),
        ],
    },

    # 28. TU080
    {
        "id": "TU080",
        "title": "Chia dãy thành hai đoạn có tổng cân bằng nhất",
        "filename": "CHIAMANGCANBANG.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên tuyến phố đi bộ tại phường Hải Châu, ban tổ chức lễ hội đèn "
            "hoa đặt N cụm tiểu cảnh nối tiếp nhau, cụm thứ i tiêu thụ lượng "
            "điện a_i oát. Để hai máy phát điện chia tải đều nhất, kỹ thuật "
            "viên chọn một vị trí ngắt k (1 <= k <= N - 1) sao cho máy đầu "
            "cấp điện cho đoạn từ cụm 1 đến k và máy sau cấp cho đoạn từ cụm "
            "k + 1 đến N. Bạn Nhật Anh muốn tìm độ chênh lệch công suất nhỏ "
            "nhất giữa hai máy."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N (N >= 2). Chọn một "
            "vị trí chia k (1 <= k <= N - 1) tách dãy thành hai đoạn liên tiếp "
            "không rỗng [1..k] và [k + 1..N] sao cho giá trị tuyệt đối hiệu "
            "tổng hai đoạn là nhỏ nhất có thể; in ra giá trị chênh lệch nhỏ nhất đó."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là hiệu tuyệt đối nhỏ nhất giữa tổng hai đoạn.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5\n3 1 2 4 3",
                "explanation": (
                    "Tổng toàn dãy bằng 13; lần lượt thử các vị trí chia từ k = 1 đến "
                    "k = 4 ta có các cặp tổng (3, 10), (4, 9), (6, 7) và (10, 3). "
                    "Tại k = 3 hiệu tuyệt đối là |6 - 7| = 1, nhỏ nhất trong mọi cách chia."
                ),
            },
            {
                "input": "4\n10 4 2 1",
                "explanation": (
                    "Ba vị trí chia tạo ra các cặp tổng (10, 7), (14, 3) và (16, 1) "
                    "với độ chênh lệch lần lượt là 3, 11 và 15. Cách chia ngay sau "
                    "phần tử đầu tiên đạt độ lệch nhỏ nhất bằng 3."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng phần tử N và danh sách a, sau đó tính tổng toàn bộ dãy tong = sum(a).",
            "Khởi tạo tổng đoạn trái trai = 0 và đáp án ban đầu kq = tong.",
            "Duyệt chỉ số i từ 0 đến N - 2: cộng a[i] vào trai, suy ra tổng đoạn phải phai = tong - trai, tính chenh = abs(trai - phai) và cập nhật kq nếu chenh < kq; cuối cùng in kq.",
        ],
        "solution": (
            "# Duyệt một lượt cộng dồn tổng trái và lấy tổng phải = tổng - trái trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = sum(a)\n"
            "trai = 0\n"
            "kq = tong\n"
            "for i in range(n - 1):\n"
            "    trai += a[i]\n"
            "    phai = tong - trai\n"
            "    chenh = abs(trai - phai)\n"
            "    if chenh < kq:\n"
            "        kq = chenh\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n3 1 2 4 3", 1),
            ("4\n10 4 2 1", 1),
            ("4\n5 5 5 5", 1),
            (
                "200\n" + " ".join(str(1 + ((i * 173) % 10000)) for i in range(200)),
                1,
            ),
            (
                "200\n" + " ".join(str(1000000000 if i == 0 else 1000000) for i in range(200)),
                2,
            ),
            (
                "400\n" + " ".join(str(1000000000) for i in range(400)),
                2,
            ),
            (
                "600\n" + " ".join(str(1 + ((i * 9999991) % 1000000000)) for i in range(600)),
                2,
            ),
            (
                "800\n" + " ".join(str(1000000000 - i * 1000000) for i in range(800)),
                2,
            ),
            (
                "1000\n" + " ".join(str(500000000 + ((i * 7654321) % 500000000)) for i in range(1000)),
                2,
            ),
            (
                "1200\n" + " ".join(str(1 + ((i * 44444443) % 999999999)) for i in range(1200)),
                2,
            ),
        ],
    },
]
