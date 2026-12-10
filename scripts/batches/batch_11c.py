# -*- coding: utf-8 -*-
"""
Đợt 11c: 28 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Bổ sung đủ 7 bài mới cho mỗi dạng trong 4 dạng cuối:
- luoi-hinh (LH060..LH066)
- mo-phong  (MP060..MP066)
- thuc-te   (TT060..TT066)
- toi-uu    (TU060..TU066)
"""

PROBLEMS = [
    # ==================== NHÓM LUOI-HINH (7 BÀI) ====================

    # 1. LH060
    {
        "id": "LH060",
        "title": "Kiểm tra điểm nằm trong hình tròn",
        "filename": "DIEMTHUOCTRON.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, câu lạc bộ khoa học nhí Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Hải Châu tổ chức trò chơi tìm kho báu trên sân gạch vuông. "
            "Thầy phụ trách vẽ một vòng tròn an toàn có tâm tại tọa độ nguyên "
            "(CX, CY) và bán kính R mét. Bé Minh Khôi cầm la bàn đi tới vị trí "
            "(X, Y) rồi dừng lại chờ trọng tài xác nhận. Theo luật chơi, mọi "
            "điểm nằm gọn bên trong hoặc chạm đúng đường biên vòng tròn đều hợp "
            "lệ. Liệu vị trí của Minh Khôi có được công nhận hợp lệ hay không?"
        ),
        "requirement": (
            "Cho năm số nguyên không âm CX, CY, R, X, Y lần lượt là tọa độ tâm "
            "đường tròn, bán kính đường tròn và tọa độ điểm cần kiểm tra. In ra "
            "YES nếu điểm (X, Y) nằm trong hoặc trên đường tròn, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng 1 ghi ba số nguyên CX, CY, R. Dòng 2 ghi hai số nguyên X, Y "
            "(các số trên cùng một dòng cách nhau bởi dấu cách)."
        ),
        "outputDesc": "In ra YES nếu điểm thuộc hình tròn (kể cả đường biên), ngược lại in NO.",
        "constraints": "0 <= CX, CY, X, Y, R <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 0 <= CX, CY, X, Y, R <= 100.",
            "Subtest 2 (60%): 0 <= CX, CY, X, Y, R <= 10^4.",
        ],
        "examples": [
            {
                "input": "5 5 5\n8 9",
                "explanation": (
                    "Khoảng cách bình phương từ tâm (5, 5) đến điểm (8, 9) là "
                    "(8 - 5)^2 + (9 - 5)^2 = 9 + 16 = 25. Giá trị này bằng đúng "
                    "bình phương bán kính 5^2 = 25 nên điểm nằm ngay trên đường tròn. "
                    "Bởi vậy câu trả lời hợp lệ là YES."
                ),
            },
            {
                "input": "10 10 4\n13 13",
                "explanation": (
                    "Hiệu hoành độ là 13 - 10 = 3 và hiệu tung độ là 13 - 10 = 3, "
                    "nên bình phương khoảng cách bằng 3^2 + 3^2 = 18. Vì 18 lớn hơn "
                    "bình phương bán kính 4^2 = 16, điểm đã ra ngoài phạm vi vòng tròn. "
                    "Trọng tài sẽ báo kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Đọc tọa độ tâm (cx, cy), bán kính r ở dòng đầu và tọa độ điểm (x, y) ở dòng thứ hai.",
            "Tính hiệu hoành độ dx = x - cx và hiệu tung độ dy = y - cy.",
            "So sánh bình phương khoảng cách dx * dx + dy * dy với r * r để tránh sai số số thực, nếu nhỏ hơn hoặc bằng thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# So sánh bình phương khoảng cách từ điểm đến tâm với bình phương bán kính\n"
            "cx, cy, r = map(int, input().split())\n"
            "x, y = map(int, input().split())\n"
            "dx = x - cx\n"
            "dy = y - cy\n"
            "if dx * dx + dy * dy <= r * r:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "cx, cy, r = map(int, input().split())\n"
            "x, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 5 5\n8 9", 1),
            ("10 10 4\n13 13", 1),
            ("0 0 0\n0 0", 1),
            ("50 60 25\n65 80", 1),
            ("1000 2000 500\n1300 2400", 2),
            ("1000 2000 500\n1301 2400", 2),
            ("5000 5000 10000\n0 0", 2),
            ("0 0 10000\n7071 7071", 2),
            ("0 0 10000\n7072 7071", 2),
            ("9999 9999 100\n9900 9980", 2),
        ],
    },

    # 2. LH061
    {
        "id": "LH061",
        "title": "Cắt hình vuông lớn nhất từ tấm bìa",
        "filename": "CATVUONGLON.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ thủ công lớp 4B Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Thanh Khê, bạn Bảo Ngọc được phát một tấm bìa màu hình chữ nhật "
            "có chiều dài A xăng-ti-mét và chiều rộng B xăng-ti-mét. Để gấp "
            "chiếc hạc giấy thật to trang trí lớp học, Bảo Ngọc cần cắt ra đúng "
            "một hình vuông có cạnh lớn nhất có thể từ tấm bìa ấy. Phần bìa còn "
            "thừa sau nhát cắt thẳng sẽ được bạn giữ lại làm thẻ đánh dấu trang "
            "sách. Bảo Ngọc muốn tính nhanh độ dài cạnh hình vuông cắt được cùng "
            "diện tích phần bìa thừa."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B là kích thước hai cạnh của tấm bìa "
            "hình chữ nhật. Tính độ dài cạnh của hình vuông lớn nhất có thể cắt "
            "ra và diện tích phần bìa còn thừa sau khi cắt."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách là cạnh hình vuông lớn nhất và diện tích phần thừa.",
        "constraints": "1 <= A, B <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 100.",
            "Subtest 2 (60%): 1 <= A, B <= 10^5.",
        ],
        "examples": [
            {
                "input": "12 7",
                "explanation": (
                    "Giữa hai cạnh 12 và 7, hình vuông lớn nhất cắt được chỉ có thể "
                    "mang cạnh bằng cạnh ngắn hơn là 7 xăng-ti-mét. Diện tích tấm bìa "
                    "gốc bằng 12 * 7 = 84 và hình vuông chiếm 7 * 7 = 49 nên phần thừa "
                    "còn 84 - 49 = 35 xăng-ti-mét vuông. Hai số cần tìm là 7 và 35."
                ),
            },
            {
                "input": "9 15",
                "explanation": (
                    "Cạnh ngắn hơn của tấm bìa 9 nhân 15 là 9 nên hình vuông lớn nhất "
                    "có cạnh bằng 9. Diện tích phần bìa còn thừa tính theo 9 * 15 - 9 * 9 "
                    "= 135 - 81 = 54. Cặp số in ra lần lượt là 9 và 54."
                ),
            },
        ],
        "steps": [
            "Đọc hai kích thước nguyên dương a và b của tấm bìa hình chữ nhật.",
            "Xác định cạnh hình vuông lớn nhất là canh = min(a, b).",
            "Tính diện tích phần bìa thừa là thua = a * b - canh * canh rồi in ra canh và thua.",
        ],
        "solution": (
            "# Cạnh hình vuông lớn nhất bằng cạnh ngắn hơn; phần thừa là hiệu hai diện tích\n"
            "a, b = map(int, input().split())\n"
            "if a < b:\n"
            "    canh = a\n"
            "else:\n"
            "    canh = b\n"
            "thua = a * b - canh * canh\n"
            "print(canh, thua)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12 7", 1),
            ("9 15", 1),
            ("10 10", 1),
            ("100 63", 1),
            ("500 1200", 2),
            ("10000 1", 2),
            ("45678 12345", 2),
            ("70000 70000", 2),
            ("99999 100000", 2),
            ("100000 54321", 2),
        ],
    },

    # 3. LH062
    {
        "id": "LH062",
        "title": "Tổng các ô trên đường chéo phụ",
        "filename": "DUONGCHEOPHU.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại hội chợ STEM của Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, cô "
            "giáo bày một bảng vuông kích thước N hàng nhân N cột chứa các thẻ "
            "điểm thưởng. Các bạn học sinh phải ghép mảnh nam châm dọc theo đường "
            "chéo phụ chạy từ góc trên bên phải xuống góc dưới bên trái của bảng "
            "để mở khóa chiếc hộp bí mật. Mỗi ô trên bảng ghi sẵn một số nguyên "
            "dương đại diện cho số điểm thưởng ở ô đó. Bạn Gia Hưng đang ghi chép "
            "lại từng hàng số để tìm xem tổng điểm dọc đường chéo phụ bằng bao nhiêu."
        ),
        "requirement": (
            "Cho ma trận vuông kích thước N x N gồm các số nguyên dương a_ij "
            "(đánh chỉ số hàng i và cột j từ 0 đến N - 1). Tính tổng tất cả các "
            "phần tử nằm trên đường chéo phụ (thỏa mãn i + j = N - 1)."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N. N dòng tiếp theo, mỗi dòng chứa N "
            "số nguyên dương cách nhau bởi dấu cách biểu thị một hàng của ma trận."
        ),
        "outputDesc": "In ra một số nguyên duy nhất là tổng các phần tử trên đường chéo phụ.",
        "constraints": "1 <= N <= 200; 1 <= a_ij <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 1 <= N <= 200; 1 <= a_ij <= 10^4.",
        ],
        "examples": [
            {
                "input": "3\n2 5 8\n4 7 1\n6 3 9",
                "explanation": (
                    "Với bảng 3 x 3, ba ô thuộc đường chéo phụ nằm ở hàng 0 cột 2, "
                    "hàng 1 cột 1 và hàng 2 cột 0. Các giá trị tương ứng lần lượt "
                    "là 8, 7 và 6. Cộng ba số này lại ta thu được tổng bằng 8 + 7 + 6 = 21."
                ),
            },
            {
                "input": "4\n1 2 3 10\n4 5 20 6\n7 30 8 9\n40 11 12 13",
                "explanation": (
                    "Bốn phần tử trên đường chéo phụ từ góc trên phải xuống góc dưới "
                    "trái lần lượt là 10, 20, 30 và 40. Tổng của chúng bằng "
                    "10 + 20 + 30 + 40 = 100."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước N của bảng vuông và khởi tạo biến tong = 0.",
            "Duyệt chỉ số hàng i từ 0 đến N - 1, mỗi bước đọc danh sách N số của hàng thứ i.",
            "Ở hàng i, phần tử thuộc đường chéo phụ nằm đúng tại vị trí cột N - 1 - i; cộng hang[N - 1 - i] vào tong rồi in tong.",
        ],
        "solution": (
            "# Duyệt từng hàng i và cộng đúng phần tử tại cột N - 1 - i\n"
            "n = int(input())\n"
            "tong = 0\n"
            "for i in range(n):\n"
            "    hang = list(map(int, input().split()))\n"
            "    tong += hang[n - 1 - i]\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "bang = []\n"
            "for i in range(n):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n2 5 8\n4 7 1\n6 3 9", 1),
            ("4\n1 2 3 10\n4 5 20 6\n7 30 8 9\n40 11 12 13", 1),
            ("1\n42", 1),
            (
                "8\n"
                + "\n".join(
                    " ".join(str((i * 7 + j * 11 + 3) % 90 + 1) for j in range(8))
                    for i in range(8)
                ),
                1,
            ),
            (
                "15\n"
                + "\n".join(
                    " ".join(str((i * 19 + j * 23 + 5) % 500 + 1) for j in range(15))
                    for i in range(15)
                ),
                2,
            ),
            (
                "30\n"
                + "\n".join(
                    " ".join(str((i * 31 + j * 17 + 1) % 2000 + 1) for j in range(30))
                    for i in range(30)
                ),
                2,
            ),
            (
                "50\n"
                + "\n".join(
                    " ".join(str((i * 41 + j * 37 + 9) % 5000 + 1) for j in range(50))
                    for i in range(50)
                ),
                2,
            ),
            (
                "80\n"
                + "\n".join(
                    " ".join(str((i * 53 + j * 29 + 7) % 9000 + 1) for j in range(80))
                    for i in range(80)
                ),
                2,
            ),
            (
                "120\n"
                + "\n".join(
                    " ".join(str((i * 61 + j * 43 + 11) % 10000 + 1) for j in range(120))
                    for i in range(120)
                ),
                2,
            ),
            (
                "150\n"
                + "\n".join(
                    " ".join(str((i * 13 + j * 97 + 1) % 10000 + 1) for j in range(150))
                    for i in range(150)
                ),
                2,
            ),
        ],
    },

    # 4. LH063
    {
        "id": "LH063",
        "title": "Lật ngang bảng mã tranh ô vuông",
        "filename": "LATNGANGMT.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trong phòng máy tính Trường Tiểu học Huỳnh Ngọc Huệ, phường An "
            "Hải, nhóm thiết kế tranh điểm ảnh vừa vẽ xong một bức tranh nhỏ biểu "
            "diễn bằng bảng số gồm M hàng và N cột, mỗi số tương ứng một mã màu. "
            "Khi in thử lên giấy dán cửa kính, bạn Thảo Nguyên phát hiện hình bị "
            "ngược chiều trái phải so với mẫu trang trí bên kia hành lang. Để "
            "sửa thật nhanh mà không phải vẽ lại từ đầu, Thảo Nguyên cần đảo "
            "ngược thứ tự từng hàng số từ phải sang trái. Bảng mã màu mới sau "
            "khi lật ngang sẽ trông ra sao?"
        ),
        "requirement": (
            "Cho ma trận gồm M hàng và N cột chứa các số nguyên dương a_ij. "
            "Thực hiện phép lật ngang toàn bộ ma trận (đảo ngược thứ tự các phần "
            "tử trên mỗi hàng từ phải sang trái) rồi in ra ma trận kết quả."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N. M dòng tiếp theo, mỗi dòng "
            "ghi N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra M dòng, mỗi dòng gồm N số nguyên cách nhau bởi dấu cách là ma trận sau khi lật ngang.",
        "constraints": "2 <= M, N <= 50; 1 <= a_ij <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 5; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 2 <= M, N <= 50; 1 <= a_ij <= 10^5.",
        ],
        "examples": [
            {
                "input": "2 3\n1 2 3\n4 5 6",
                "explanation": (
                    "Hàng thứ nhất ban đầu là 1 2 3, khi lật ngược từ phải sang trái "
                    "trở thành 3 2 1. Hàng thứ hai 4 5 6 sau khi đảo ngược trở thành "
                    "6 5 4. Bảng mới vẫn giữ nguyên thứ tự trên dưới giữa hai hàng."
                ),
            },
            {
                "input": "3 4\n10 20 30 40\n5 6 7 8\n9 11 13 15",
                "explanation": (
                    "Lần lượt đảo ngược từng hàng: hàng 1 thành 40 30 20 10, hàng 2 "
                    "thành 8 7 6 5 và hàng 3 thành 15 13 11 9. Mỗi hàng giữ đủ bốn "
                    "mã màu theo đúng chiều ngược lại."
                ),
            },
        ],
        "steps": [
            "Đọc hai số M và N cho biết số hàng và số cột của bảng mã màu.",
            "Với mỗi hàng trong M hàng, đọc danh sách N phần tử của hàng đó.",
            "Đảo ngược danh sách hàng bằng cách duyệt từ chỉ số N - 1 về 0 (hoặc dùng cắt lát hang[::-1]) và in các phần tử cách nhau bằng dấu cách.",
        ],
        "solution": (
            "# Đọc từng hàng của ma trận rồi đảo ngược thứ tự từ phải sang trái\n"
            "m, n = map(int, input().split())\n"
            "for i in range(m):\n"
            "    hang = input().split()\n"
            "    hang_moi = []\n"
            "    for j in range(n - 1, -1, -1):\n"
            "        hang_moi.append(hang[j])\n"
            "    print(' '.join(hang_moi))"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for i in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3\n1 2 3\n4 5 6", 1),
            ("3 4\n10 20 30 40\n5 6 7 8\n9 11 13 15", 1),
            ("2 2\n7 9\n9 7", 1),
            ("5 5\n" + "\n".join(" ".join(str(i * 10 + j + 1) for j in range(5)) for i in range(5)), 1),
            ("8 10\n" + "\n".join(" ".join(str((i * 17 + j * 9 + 2) % 500 + 1) for j in range(10)) for i in range(8)), 2),
            ("15 12\n" + "\n".join(" ".join(str((i * 29 + j * 13 + 7) % 3000 + 1) for j in range(12)) for i in range(15)), 2),
            ("25 20\n" + "\n".join(" ".join(str((i * 37 + j * 23 + 11) % 20000 + 1) for j in range(20)) for i in range(25)), 2),
            ("35 30\n" + "\n".join(" ".join(str((i * 41 + j * 19 + 5) % 50000 + 1) for j in range(30)) for i in range(35)), 2),
            ("45 40\n" + "\n".join(" ".join(str((i * 53 + j * 31 + 3) % 90000 + 1) for j in range(40)) for i in range(45)), 2),
            ("50 50\n" + "\n".join(" ".join(str((i * 71 + j * 67 + 1) % 100000 + 1) for j in range(50)) for i in range(50)), 2),
        ],
    },

    # 5. LH064
    {
        "id": "LH064",
        "title": "Đếm số hàng vượt mức trung bình của bảng",
        "filename": "HANGVUOTTB.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối học kỳ một, Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê tổng "
            "kết phong trào thi đua đọc sách của M lớp khối năm qua N tuần học "
            "liên tiếp. Cô tổng phụ trách lập một bảng điểm gồm M hàng và N cột, "
            "trong đó mỗi ô ghi số quyển sách một lớp đọc được trong tuần tương "
            "ứng. Nhà trường quyết định trao cờ tuyên dương cho những lớp có "
            "tổng số sách đọc được lớn hơn hẳn mức trung bình cộng của cả M lớp. "
            "Cô tổng phụ trách cần biết trước số lượng cờ cần chuẩn bị."
        ),
        "requirement": (
            "Cho bảng số kích thước M x N gồm các số nguyên dương a_ij. Đếm xem "
            "có bao nhiêu hàng có tổng các phần tử lớn hơn chặt trung bình cộng "
            "tổng của tất cả M hàng."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N. M dòng tiếp theo, mỗi dòng "
            "chứa N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số hàng có tổng lớn hơn chặt mức trung bình.",
        "constraints": "2 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 10; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 2 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 3\n1 2 3\n5 5 5\n2 4 3",
                "explanation": (
                    "Tổng ba hàng lần lượt là 6, 15 và 9, nên tổng toàn bảng là 30 "
                    "và trung bình mỗi hàng là 10. Chỉ có hàng thứ hai đạt tổng 15 "
                    "lớn hơn hẳn 10 (vì 15 * 3 = 45 > 30). Như vậy chỉ có 1 hàng đạt chuẩn."
                ),
            },
            {
                "input": "4 2\n10 5\n2 3\n8 9\n4 4",
                "explanation": (
                    "Tổng bốn hàng lần lượt bằng 15, 5, 17 và 8, suy ra tổng cả bảng "
                    "là 45. So sánh tong_hang * 4 với 45 thấy hàng 1 (60 > 45) và "
                    "hàng 3 (68 > 45) vượt mức trung bình. Có tất cả 2 hàng thỏa mãn."
                ),
            },
        ],
        "steps": [
            "Đọc M và N, sau đó duyệt từng hàng để tính tổng của hàng đó và lưu vào danh sách tong_cac_hang.",
            "Cộng dồn tất cả phần tử trong tong_cac_hang để được tổng toàn bảng tong_toan_bang.",
            "Duyệt lại từng giá trị t trong tong_cac_hang; thay vì chia lấy số thực, kiểm tra điều kiện t * M > tong_toan_bang và tăng biến đếm.",
            "In ra số lượng hàng vượt mức trung bình.",
        ],
        "solution": (
            "# Lưu tổng từng hàng rồi so sánh nguyên t * M > tong_toan_bang để không dùng số thực\n"
            "m, n = map(int, input().split())\n"
            "ds_tong = []\n"
            "tong_bang = 0\n"
            "for i in range(m):\n"
            "    hang = list(map(int, input().split()))\n"
            "    t = 0\n"
            "    for x in hang:\n"
            "        t += x\n"
            "    ds_tong.append(t)\n"
            "    tong_bang += t\n"
            "dem = 0\n"
            "for t in ds_tong:\n"
            "    if t * m > tong_bang:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for i in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 3\n1 2 3\n5 5 5\n2 4 3", 1),
            ("4 2\n10 5\n2 3\n8 9\n4 4", 1),
            ("3 2\n5 5\n5 5\n5 5", 1),
            ("8 6\n" + "\n".join(" ".join(str((i * 9 + j * 5 + 2) % 95 + 1) for j in range(6)) for i in range(8)), 1),
            ("15 12\n" + "\n".join(" ".join(str((i * 19 + j * 11 + 3) % 500 + 1) for j in range(12)) for i in range(15)), 2),
            ("30 25\n" + "\n".join(" ".join(str((i * 31 + j * 17 + 7) % 2000 + 1) for j in range(25)) for i in range(30)), 2),
            ("50 40\n" + "\n".join(" ".join(str((i * 23 + j * 43 + 1) % 5000 + 1) for j in range(40)) for i in range(50)), 2),
            ("80 60\n" + "\n".join(" ".join(str((i * 13 + j * 29 + 5) % 8000 + 1) for j in range(60)) for i in range(80)), 2),
            ("100 100\n" + "\n".join(" ".join(str((i * 47 + j * 37 + 9) % 10000 + 1) for j in range(100)) for i in range(100)), 2),
            ("120 120\n" + "\n".join(" ".join(str((i * 7 + j * 53 + 11) % 10000 + 1) for j in range(120)) for i in range(120)), 2),
        ],
    },

    # 6. LH065
    {
        "id": "LH065",
        "title": "Đếm điểm lưới có tổng tọa độ không quá K",
        "filename": "DIEMTONGKHONGQUAK.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhóm nghiên cứu rô-bốt mini Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Liên Chiểu thiết kế một bản đồ sân tập hình chữ nhật với các điểm "
            "giao lưới có tọa độ nguyên (x, y) thỏa mãn x từ 0 đến A và y từ 0 "
            "đến B. Từ trạm sạc đặt ngay gốc tọa độ (0, 0), rô-bốt chỉ đi dọc "
            "theo các đường kẻ ngang dọc nên cần đúng x + y bước để tới điểm "
            "(x, y). Với dung lượng pin đủ cho tối đa K bước di chuyển, có tất "
            "cả bao nhiêu điểm giao lưới trên sân tập mà rô-bốt có thể ghé tới?"
        ),
        "requirement": (
            "Cho ba số nguyên A, B và K. Hãy đếm số lượng cặp số nguyên (x, y) "
            "thỏa mãn đồng thời 0 <= x <= A, 0 <= y <= B và x + y <= K."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên A, B, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số điểm lưới thỏa mãn điều kiện.",
        "constraints": "1 <= A, B <= 10^9; 0 <= K <= A + B (tối đa 2 x 10^9).",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 300; 0 <= K <= A + B (tối đa 600).",
            "Subtest 2 (60%): 1 <= A, B <= 10^9; 0 <= K <= A + B (tối đa 2 x 10^9).",
        ],
        "examples": [
            {
                "input": "2 3 3",
                "explanation": (
                    "Trong lưới x thuộc [0, 2] và y thuộc [0, 3], xét các giá trị x: "
                    "khi x = 0 có y thuộc {0, 1, 2, 3} gồm 4 điểm; khi x = 1 có y "
                    "thuộc {0, 1, 2} gồm 3 điểm; khi x = 2 có y thuộc {0, 1} gồm 2 điểm. "
                    "Tổng cộng rô-bốt tới được 4 + 3 + 2 = 9 điểm lưới."
                ),
            },
            {
                "input": "4 2 4",
                "explanation": (
                    "Tổng số cặp không âm có x + y <= 4 là 5 * 6 // 2 = 15. Cần loại "
                    "đi các cặp vượt giới hạn y >= 3 (tức x + (y - 3) <= 1, có 2 * 3 // 2 = 3 cặp). "
                    "Số điểm hợp lệ còn lại là 15 - 3 = 12."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên A, B, K. Nhận xét số cặp nguyên không âm (x, y) có x + y <= t bằng T(t) = (t + 1) * (t + 2) // 2 nếu t >= 0, ngược lại bằng 0.",
            "Áp dụng nguyên lý bù trừ: lấy toàn bộ cặp có x + y <= K là T(K), trừ đi số cặp vi phạm x >= A + 1 là T(K - A - 1) và vi phạm y >= B + 1 là T(K - B - 1).",
            "Cộng bù lại phần giao vi phạm cả hai điều kiện là T(K - A - B - 2) (nếu K - A - B - 2 >= 0).",
            "In ra kết quả tính được trong thời gian O(1).",
        ],
        "solution": (
            "# Áp dụng nguyên lý bù trừ với số tam giác T(t) = (t + 1) * (t + 2) // 2 trong O(1)\n"
            "a, b, k = map(int, input().split())\n"
            "ket_qua = (k + 1) * (k + 2) // 2\n"
            "t1 = k - a - 1\n"
            "if t1 >= 0:\n"
            "    ket_qua -= (t1 + 1) * (t1 + 2) // 2\n"
            "t2 = k - b - 1\n"
            "if t2 >= 0:\n"
            "    ket_qua -= (t2 + 1) * (t2 + 2) // 2\n"
            "t3 = k - a - b - 2\n"
            "if t3 >= 0:\n"
            "    ket_qua += (t3 + 1) * (t3 + 2) // 2\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "a, b, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 3", 1),
            ("4 2 4", 1),
            ("10 10 0", 1),
            ("300 250 400", 1),
            ("1000 2000 1500", 2),
            ("50000 30000 80000", 2),
            ("1000000 2000000 1500000", 2),
            ("1000000000 1000000000 1000000000", 2),
            ("1000000000 500000000 1200000000", 2),
            ("1000000000 1000000000 2000000000", 2),
        ],
    },

    # 7. LH066
    {
        "id": "LH066",
        "title": "Đếm gạch đen và gạch trắng trên sân bàn cờ",
        "filename": "OCODENTRANG.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Ban giám hiệu Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê dự "
            "kiến lát lại khoảng sân chơi hình chữ nhật kích thước M hàng nhân "
            "N cột ô gạch vuông theo họa tiết bàn cờ xen kẽ hai màu đen và trắng. "
            "Theo bản vẽ của kiến trúc sư, ô góc trên bên trái ở hàng 1 cột 1 "
            "luôn lát gạch màu đen, còn bất kỳ hai ô nào chung cạnh sẽ khác màu "
            "nhau. Trước khi đặt hàng từ xưởng gạch đá địa phương, bác bảo vệ "
            "cần biết chính xác tổng số viên gạch đen và tổng số viên gạch trắng."
        ),
        "requirement": (
            "Cho hai số nguyên dương M và N là số hàng và số cột của sân hình "
            "chữ nhật lát kiểu bàn cờ với ô (1, 1) màu đen. Tính tổng số ô màu "
            "đen và tổng số ô màu trắng trên toàn bộ sân."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương M và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách lần lượt là số ô màu đen và số ô màu trắng.",
        "constraints": "2 <= M, N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 1000.",
            "Subtest 2 (60%): 2 <= M, N <= 10^9.",
        ],
        "examples": [
            {
                "input": "3 3",
                "explanation": (
                    "Sân 3 x 3 có tất cả 9 ô vuông xếp xen kẽ bắt đầu bằng màu đen "
                    "ở ô (1, 1). Hàng 1 và hàng 3 mỗi hàng có 2 ô đen 1 ô trắng, "
                    "hàng 2 có 1 ô đen 2 ô trắng. Tổng số ô đen là 5 và ô trắng là 4."
                ),
            },
            {
                "input": "4 5",
                "explanation": (
                    "Toàn bộ sân gồm 4 * 5 = 20 ô vuông, đây là số chẵn nên hai màu "
                    "gạch chia đều bằng nhau. Mỗi màu có đúng 20 // 2 = 10 viên gạch. "
                    "Hai số cần in ra là 10 và 10."
                ),
            },
        ],
        "steps": [
            "Đọc hai kích thước nguyên dương m và n của sân hình chữ nhật.",
            "Tính tổng số ô vuông trên toàn bộ sân là tong_o = m * n.",
            "Vì ô đầu tiên màu đen nên khi tong_o chẵn hai màu bằng nhau, còn khi tong_o lẻ số ô đen nhiều hơn ô trắng đúng 1; do đó so_den = (tong_o + 1) // 2 và so_trang = tong_o // 2.",
        ],
        "solution": (
            "# Sân M x N lát xen kẽ bắt đầu từ đen có (M*N + 1)//2 ô đen và (M*N)//2 ô trắng\n"
            "m, n = map(int, input().split())\n"
            "tong_o = m * n\n"
            "so_den = (tong_o + 1) // 2\n"
            "so_trang = tong_o // 2\n"
            "print(so_den, so_trang)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 3", 1),
            ("4 5", 1),
            ("2 2", 1),
            ("999 999", 1),
            ("1001 2003", 2),
            ("50000 40000", 2),
            ("1234567 7654321", 2),
            ("999999999 999999999", 2),
            ("1000000000 999999999", 2),
            ("1000000000 1000000000", 2),
        ],
    },

    # ==================== NHÓM MO-PHONG (7 BÀI) ====================

    # 8. MP060
    {
        "id": "MP060",
        "title": "Đếm số lần rót đầy bình nước cá nhân",
        "filename": "ROTBINHNUOC.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trời Đà Nẵng đầu hạ oi bức nên bạn Khánh Linh lớp 4C Trường Tiểu "
            "học Trần Đại Nghĩa, phường Hòa Xuân mang theo bình nước dung tích "
            "V mi-li-lít đã rót đầy từ nhà. Trong ngày học có N tiết, sau tiết "
            "thứ i bạn uống hết a_i mi-li-lít. Hễ lượng nước còn lại trong bình "
            "nhỏ hơn mức L mi-li-lít thì Khánh Linh lập tức ra máy lọc rót đầy "
            "lại mức V mi-li-lít, kể cả sau tiết học cuối. Tổng cộng cả ngày "
            "Khánh Linh phải đi rót đầy bình bao nhiêu lần?"
        ),
        "requirement": (
            "Cho ba số nguyên N, V, L cùng dãy N số nguyên dương a_1, a_2, ..., "
            "a_N là lượng nước uống sau từng tiết. Bình khởi đầu có V mi-li-lít; "
            "sau mỗi lần uống, nếu lượng nước còn lại nhỏ hơn chặt L thì rót "
            "đầy lại đúng V mi-li-lít. Đếm tổng số lần rót đầy lại."
        ),
        "inputDesc": (
            "Dòng 1 ghi ba số nguyên dương N, V, L cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng số lần phải rót đầy lại bình nước.",
        "constraints": "1 <= N <= 10^4; 100 <= V <= 10^5; 1 <= a_i <= L < V.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 100 <= V <= 1000; 1 <= a_i <= L < V.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 100 <= V <= 10^5; 1 <= a_i <= L < V.",
        ],
        "examples": [
            {
                "input": "5 500 200\n150 180 120 190 150",
                "explanation": (
                    "Bắt đầu từ 500 ml: sau tiết 1 còn 350 ml; sau tiết 2 còn 170 ml "
                    "nhỏ hơn 200 nên rót đầy lần 1 về 500 ml. Tiếp theo tiết 3 còn 380 ml, "
                    "tiết 4 còn 190 ml nhỏ hơn 200 nên rót đầy lần 2 về 500 ml, tiết 5 còn "
                    "350 ml. Cả ngày cần rót đầy lại đúng 2 lần."
                ),
            },
            {
                "input": "6 350 150\n120 100 140 130 120 140",
                "explanation": (
                    "Bình bắt đầu ở mức 350 ml: sau tiết 1 còn 230 ml, sau tiết 2 còn "
                    "130 ml (< 150) nên rót lần 1 về 350 ml. Tiếp tục sau tiết 3 còn "
                    "210 ml, tiết 4 còn 80 ml (< 150) nên rót lần 2 về 350 ml. Sau tiết "
                    "5 còn 230 ml, tiết 6 còn 90 ml (< 150) nên vẫn rót lần 3 ở tiết cuối; "
                    "tổng cộng có 3 lần rót đầy lại."
                ),
            },
        ],
        "steps": [
            "Đọc số tiết N, dung tích bình V, ngưỡng tối thiểu L và danh sách lượng nước uống từng tiết.",
            "Khởi tạo lượng nước hiện tại con_lai = V và số lần rót so_lan = 0.",
            "Duyệt qua từng giá trị x trong dãy lượng nước uống: trừ x khỏi con_lai; nếu con_lai < L thì tăng so_lan thêm 1 và đặt lại con_lai = V.",
            "In ra tổng số lần rót so_lan.",
        ],
        "solution": (
            "# Mô phỏng lượng nước còn lại sau từng tiết và đếm mỗi khi tụt xuống dưới L\n"
            "n, v, l = map(int, input().split())\n"
            "ds = list(map(int, input().split()))\n"
            "con_lai = v\n"
            "so_lan = 0\n"
            "for x in ds:\n"
            "    con_lai -= x\n"
            "    if con_lai < l:\n"
            "        so_lan += 1\n"
            "        con_lai = v\n"
            "print(so_lan)"
        ),
        "starterCode": (
            "n, v, l = map(int, input().split())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 500 200\n150 180 120 190 150", 1),
            ("6 350 150\n120 100 140 130 120 140", 1),
            ("3 500 100\n50 50 50", 1),
            ("40 600 200\n" + " ".join(str((i * 37 + 50) % 190 + 10) for i in range(40)), 1),
            ("200 1000 300\n" + " ".join(str((i * 53 + 25) % 290 + 10) for i in range(200)), 2),
            ("400 2500 800\n" + " ".join(str((i * 97 + 100) % 750 + 50) for i in range(400)), 2),
            ("600 10000 3500\n" + " ".join(str((i * 313 + 200) % 3400 + 100) for i in range(600)), 2),
            ("800 50000 15000\n" + " ".join(str((i * 1237 + 500) % 14500 + 500) for i in range(800)), 2),
            ("1000 80000 30000\n" + " ".join(str((i * 2341 + 1000) % 29000 + 1000) for i in range(1000)), 2),
            ("1200 100000 45000\n" + " ".join(str((i * 4127 + 2000) % 44000 + 1000) for i in range(1200)), 2),
        ],
    },

    # 9. MP061
    {
        "id": "MP061",
        "title": "Hành trình tàu hỏa qua hai chế độ tốc độ",
        "filename": "TAUHOA2TOCDO.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Kỳ nghỉ lễ, bạn Đức Minh ở xã Hòa Vang theo bố ra ga Đà Nẵng đi "
            "chuyến tàu du lịch di sản dọc đèo ven biển. Chuyến tàu đi qua N "
            "chặng đường liên tiếp dài d_1, d_2, ..., d_N ki-lô-mét. Theo quy "
            "định an toàn, chặng có chiều dài không vượt quá K ki-lô-mét tàu "
            "chạy nhanh mất 1 phút mỗi ki-lô-mét; chặng dài hơn K ki-lô-mét "
            "phải chạy chậm mất 2 phút mỗi ki-lô-mét. Đức Minh tò mò muốn biết "
            "tàu chạy nhanh mấy chặng và tổng thời gian toàn hành trình là bao nhiêu."
        ),
        "requirement": (
            "Cho hai số nguyên dương N, K và dãy N chiều dài chặng d_i. Chặng "
            "có d_i <= K tốn d_i phút (chế độ nhanh), chặng có d_i > K tốn "
            "2 * d_i phút (chế độ chậm). Tính số chặng đi nhanh và tổng thời "
            "gian toàn hành trình."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương N và K. Dòng 2 chứa N số nguyên "
            "dương d_1, d_2, ..., d_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách là số chặng đi nhanh và tổng thời gian (tính bằng phút).",
        "constraints": "1 <= N <= 10^4; 1 <= K, d_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= K, d_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= K, d_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "5 10\n6 12 10 15 4",
                "explanation": (
                    "Các chặng có độ dài không quá 10 là 6, 10 và 4 (3 chặng đi nhanh), "
                    "tốn lần lượt 6, 10 và 4 phút. Hai chặng dài hơn 10 là 12 và 15 "
                    "đi chậm nên tốn 24 và 30 phút. Tổng thời gian bằng 6 + 24 + 10 + 30 + 4 = 74 phút."
                ),
            },
            {
                "input": "4 8\n9 5 11 10",
                "explanation": (
                    "Chỉ có đúng 1 chặng dài 5 không vượt quá 8 nên chạy nhanh mất 5 phút. "
                    "Ba chặng còn lại là 9, 11 và 10 đều lớn hơn 8 nên tốn lần lượt 18, "
                    "22 và 20 phút. Toàn hành trình tốn 5 + 18 + 22 + 20 = 65 phút."
                ),
            },
        ],
        "steps": [
            "Đọc số chặng N, ngưỡng chiều dài K và danh sách chiều dài các chặng.",
            "Khởi tạo biến dem_nhanh = 0 và tong_phut = 0.",
            "Duyệt từng chặng d trong danh sách: nếu d <= K thì tăng dem_nhanh thêm 1 và cộng d vào tong_phut; ngược lại cộng 2 * d vào tong_phut.",
            "In ra dem_nhanh và tong_phut trên cùng một dòng.",
        ],
        "solution": (
            "# Duyệt từng chặng để phân loại đi nhanh (d <= K) hay đi chậm (d > K)\n"
            "n, k = map(int, input().split())\n"
            "ds = list(map(int, input().split()))\n"
            "dem_nhanh = 0\n"
            "tong_phut = 0\n"
            "for d in ds:\n"
            "    if d <= k:\n"
            "        dem_nhanh += 1\n"
            "        tong_phut += d\n"
            "    else:\n"
            "        tong_phut += 2 * d\n"
            "print(dem_nhanh, tong_phut)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 10\n6 12 10 15 4", 1),
            ("4 8\n9 5 11 10", 1),
            ("3 5\n6 7 8", 1),
            ("40 500\n" + " ".join(str((i * 73 + 19) % 990 + 10) for i in range(40)), 1),
            ("200 1500\n" + " ".join(str((i * 131 + 45) % 3000 + 1) for i in range(200)), 2),
            ("400 3000\n" + " ".join(str((i * 257 + 91) % 6000 + 1) for i in range(400)), 2),
            ("600 5000\n" + " ".join(str((i * 419 + 17) % 10000 + 1) for i in range(600)), 2),
            ("800 10000\n" + " ".join(str((i * 613 + 33) % 10000 + 1) for i in range(800)), 2),
            ("1000 1\n" + " ".join(str((i * 709 + 2) % 9999 + 1) for i in range(1000)), 2),
            ("1200 4500\n" + " ".join(str((i * 887 + 71) % 10000 + 1) for i in range(1200)), 2),
        ],
    },

    # 10. MP062
    {
        "id": "MP062",
        "title": "Điều khiển quân cờ chạy trên băng ô số",
        "filename": "QUANCOTRENBANG.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Giờ ra chơi ở Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, bạn Nhật "
            "Minh bày trò điều khiển quân cờ trên băng giấy N ô đánh số từ 1 "
            "đến N. Quân cờ xuất phát tại ô 1 rồi nhận từng lệnh trong xâu S: "
            "chữ L lùi 1 ô nhưng chặn ở 1, chữ R tiến 1 ô nhưng chặn ở N, còn "
            "chữ J nhảy tiến 2 ô cũng chặn ở N. Sau hết xâu lệnh, quân cờ dừng "
            "tại ô nào và đã dừng ở ô biên (ô 1 hoặc N) mấy lần?"
        ),
        "requirement": (
            "Cho số ô N và xâu lệnh S chỉ gồm ba ký tự L, R, J. Quân cờ xuất "
            "phát ở ô 1 và thực hiện từng lệnh theo thứ tự (luôn giữ vị trí "
            "trong đoạn [1, N]). In ra vị trí cuối cùng và số lần sau khi thực "
            "hiện xong một lệnh mà quân cờ đang ở ô 1 hoặc ô N."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi xâu lệnh S không chứa dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách: vị trí cuối cùng của quân cờ và số lần chạm biên sau lệnh.",
        "constraints": "3 <= N <= 10^4; 1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 50; 1 <= |S| <= 200.",
            "Subtest 2 (60%): 3 <= N <= 10^4; 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\nJRJLL",
                "explanation": (
                    "Xuất phát ở ô 1: lệnh J tới ô 3; lệnh R tới ô 4; lệnh J tới ô 5 "
                    "(chạm biên lần 1); lệnh L về ô 4; lệnh L về ô 3. Sau toàn bộ xâu "
                    "lệnh, quân cờ đứng tại ô 3 và có 1 lần nằm ở ô biên."
                ),
            },
            {
                "input": "4\nLJRRLJ",
                "explanation": (
                    "Xuất phát ở ô 1: L giữ ở ô 1 (biên 1); J tới ô 3; R tới ô 4 "
                    "(biên 2); R giữ ở ô 4 (biên 3); L về ô 3; J chạm tới ô 4 (biên 4). "
                    "Quân cờ kết thúc ở ô 4 với tổng cộng 4 lần dừng ở ô biên."
                ),
            },
        ],
        "steps": [
            "Đọc số ô N và xâu lệnh S (nhớ loại bỏ khoảng trắng thừa ở hai đầu bằng strip()).",
            "Khởi tạo vị trí vi_tri = 1 và biến đếm so_lan_bien = 0.",
            "Duyệt từng ký tự lenh trong S: cập nhật vi_tri theo L (lùi 1, chặn ở 1), R (tiến 1, chặn ở N), J (tiến 2, chặn ở N); ngay sau đó nếu vi_tri == 1 hoặc vi_tri == N thì tăng so_lan_bien thêm 1.",
            "In ra vi_tri và so_lan_bien.",
        ],
        "solution": (
            "# Mô phỏng từng bước di chuyển trên băng ô [1, N] và đếm lần dừng tại biên 1 hoặc N\n"
            "n = int(input())\n"
            "s = input().strip()\n"
            "vi_tri = 1\n"
            "dem_bien = 0\n"
            "for ch in s:\n"
            "    if ch == 'L':\n"
            "        if vi_tri > 1:\n"
            "            vi_tri -= 1\n"
            "    elif ch == 'R':\n"
            "        if vi_tri < n:\n"
            "            vi_tri += 1\n"
            "    else:\n"
            "        vi_tri += 2\n"
            "        if vi_tri > n:\n"
            "            vi_tri = n\n"
            "    if vi_tri == 1 or vi_tri == n:\n"
            "        dem_bien += 1\n"
            "print(vi_tri, dem_bien)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\nJRJLL", 1),
            ("4\nLJRRLJ", 1),
            ("10\nLLLLRRRJJJ", 1),
            ("35\n" + "".join("LRJ"[(i * 7 + 2) % 3] for i in range(150)), 1),
            ("100\n" + "".join("RJLLJ"[(i * 11 + 3) % 5] for i in range(400)), 2),
            ("250\n" + "".join("JJLRL"[(i * 13 + 1) % 5] for i in range(700)), 2),
            ("500\n" + "".join("LLRJL"[(i * 17 + 4) % 5] for i in range(900)), 2),
            ("1200\n" + "".join("JRJLLR"[(i * 19 + 5) % 6] for i in range(1100)), 2),
            ("5000\n" + "J" * 600 + "L" * 600, 2),
            ("10000\n" + "".join("LRJJR"[(i * 23 + 2) % 5] for i in range(1400)), 2),
        ],
    },

    # 11. MP063
    {
        "id": "MP063",
        "title": "Xếp kiện hàng vào thùng theo quy tắc chọn sớm nhất",
        "filename": "XEPTHUNGFIRSTFIT.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Chuẩn bị chuyến thiện nguyện tặng sách học sinh vùng cao xã Bà Nà, "
            "đội tình nguyện nhí đóng gói lần lượt N kiện sách nặng w_1, w_2, "
            "..., w_N gam vào các thùng giống nhau chịu tối đa C gam. Với mỗi "
            "kiện lấy ra, nhóm chọn chiếc thùng mở sớm nhất còn đủ chỗ chứa; "
            "nếu không thùng nào đủ chỗ thì mở thêm thùng mới. Cuối cùng nhóm "
            "đã mở bao nhiêu thùng và mỗi thùng nặng bao nhiêu gam?"
        ),
        "requirement": (
            "Cho số kiện hàng N, sức chứa mỗi thùng C và dãy khối lượng w_i. "
            "Xếp lần lượt từng kiện theo thứ tự từ 1 đến N theo quy tắc First-Fit "
            "(chọn thùng mở sớm nhất còn đủ chỗ, không có thì mở thùng mới). In "
            "tổng số thùng đã mở và khối lượng hiện có trong từng thùng."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và C. Dòng 2 ghi N số nguyên dương "
            "w_1, w_2, ..., w_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng 1 in tổng số thùng đã mở. Dòng 2 in khối lượng hàng trong từng "
            "thùng theo đúng thứ tự mở, các số cách nhau bởi dấu cách."
        ),
        "constraints": "2 <= N <= 500; 1 <= w_i <= C <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 30; 1 <= w_i <= C <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 500; 1 <= w_i <= C <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 10\n4 8 5 1 7 2",
                "explanation": (
                    "Kiện 4 mở thùng 1 (còn 6). Kiện 8 không vừa thùng 1 nên mở thùng 2 "
                    "(nặng 8); kiện 5 vừa thùng 1 nên thùng 1 thành 9; kiện 1 vừa thùng 1 "
                    "thành 10; kiện 7 mở thùng 3 (nặng 7); kiện 2 vừa thùng 2 thành 10. "
                    "Tổng cộng mở 3 thùng với khối lượng lần lượt 10 10 7."
                ),
            },
            {
                "input": "5 12\n7 6 5 4 3",
                "explanation": (
                    "Kiện 7 mở thùng 1; kiện 6 mở thùng 2; kiện 5 ghép vừa thùng 1 "
                    "(7 + 5 = 12); kiện 4 ghép vừa thùng 2 (6 + 4 = 10); kiện 3 không "
                    "vừa hai thùng đầu nên mở thùng 3. Cuối cùng có 3 thùng mang khối lượng 12 10 3."
                ),
            },
        ],
        "steps": [
            "Đọc N, sức chứa C và danh sách khối lượng N kiện hàng.",
            "Khởi tạo danh sách rỗng thung để lưu tổng khối lượng hiện tại của từng thùng đã mở.",
            "Với mỗi kiện w: duyệt từ đầu đến cuối danh sách thung, nếu thấy thùng j thỏa thung[j] + w <= C thì cộng w vào thung[j] và dừng tìm; nếu không có thùng nào vừa thì thêm một thùng mới có giá trị w vào cuối danh sách.",
            "Dòng 1 in độ dài danh sách thung, dòng 2 in các phần tử trong thung cách nhau bằng dấu cách.",
        ],
        "solution": (
            "# Mô phỏng xếp thùng First-Fit: ưu tiên thùng mở sớm nhất còn đủ sức chứa\n"
            "n, c = map(int, input().split())\n"
            "ds = list(map(int, input().split()))\n"
            "thung = []\n"
            "for w in ds:\n"
            "    da_xep = False\n"
            "    for j in range(len(thung)):\n"
            "        if thung[j] + w <= c:\n"
            "            thung[j] += w\n"
            "            da_xep = True\n"
            "            break\n"
            "    if not da_xep:\n"
            "        thung.append(w)\n"
            "print(len(thung))\n"
            "chuoi = []\n"
            "for x in thung:\n"
            "    chuoi.append(str(x))\n"
            "print(' '.join(chuoi))"
        ),
        "starterCode": (
            "n, c = map(int, input().split())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 10\n4 8 5 1 7 2", 1),
            ("5 12\n7 6 5 4 3", 1),
            ("4 100\n100 100 100 100", 1),
            ("25 500\n" + " ".join(str((i * 67 + 41) % 450 + 30) for i in range(25)), 1),
            ("60 1000\n" + " ".join(str((i * 113 + 79) % 900 + 50) for i in range(60)), 2),
            ("120 5000\n" + " ".join(str((i * 389 + 211) % 4800 + 100) for i in range(120)), 2),
            ("200 10000\n" + " ".join(str((i * 751 + 409) % 9500 + 200) for i in range(200)), 2),
            ("300 25000\n" + " ".join(str((i * 1543 + 997) % 24000 + 500) for i in range(300)), 2),
            ("400 50000\n" + " ".join(str((i * 3191 + 1237) % 49000 + 500) for i in range(400)), 2),
            ("500 100000\n" + " ".join(str((i * 6133 + 2503) % 98000 + 1000) for i in range(500)), 2),
        ],
    },

    # 12. MP064
    {
        "id": "MP064",
        "title": "Đấu bài rút thẻ tính điểm hiệu",
        "filename": "RUTTHEHIEU.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sau buổi học cờ vua ở Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "hai bạn An và Bình chơi trò lật thẻ số. Mỗi bạn cầm một chồng N lá "
            "thẻ xếp sẵn, ban đầu cả hai có 0 điểm. Mỗi lượt thứ i, hai bạn lật "
            "lá thứ i: ai lớn hơn cộng hiệu hai lá vào điểm của mình, còn nếu "
            "bằng nhau cả hai bị trừ 1 điểm nhưng không dưới 0. Sau N lượt, "
            "chênh lệch điểm cuối cùng giữa hai bạn là bao nhiêu?"
        ),
        "requirement": (
            "Cho số lượt N cùng hai dãy số nguyên dương a_1..a_N và b_1..b_N "
            "biểu thị giá trị lá thẻ của hai bạn qua từng lượt. Tính điểm cuối "
            "cùng của mỗi bạn theo đúng luật chơi rồi in ra hiệu tuyệt đối giữa "
            "hai số điểm đó."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương của bạn "
            "thứ nhất. Dòng 3 ghi N số nguyên dương của bạn thứ hai."
        ),
        "outputDesc": "In ra một số nguyên không âm là hiệu tuyệt đối điểm cuối cùng của hai bạn.",
        "constraints": "1 <= N <= 10^4; 1 <= a_i, b_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= a_i, b_i <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= a_i, b_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "4\n7 5 4 9\n4 5 8 6",
                "explanation": (
                    "Lượt 1 bạn A hơn 3 nên điểm (3, 0). Lượt 2 hòa 5 nên cả hai trừ 1 "
                    "(nhưng không dưới 0) thành (2, 0). Lượt 3 bạn B hơn 4 thành (2, 4) "
                    "và lượt 4 bạn A hơn 3 thành (5, 4); hiệu tuyệt đối là |5 - 4| = 1."
                ),
            },
            {
                "input": "5\n10 6 3 8 2\n2 6 3 4 9",
                "explanation": (
                    "Qua năm lượt, điểm thay đổi lần lượt: (8, 0), hòa thành (7, 0), "
                    "hòa nữa thành (6, 0), A cộng 4 thành (10, 0), rồi B cộng 7 thành "
                    "(10, 7). Chênh lệch cuối cùng giữa hai bạn bằng |10 - 7| = 3."
                ),
            },
        ],
        "steps": [
            "Đọc số lượt N và hai danh sách thẻ a, b.",
            "Khởi tạo diem_a = 0 và diem_b = 0.",
            "Duyệt chỉ số i từ 0 đến N - 1: nếu a[i] > b[i] cộng a[i] - b[i] vào diem_a; nếu b[i] > a[i] cộng b[i] - a[i] vào diem_b; ngược lại giảm mỗi biến đi 1 nếu biến đó lớn hơn 0.",
            "Tính và in ra giá trị tuyệt đối abs(diem_a - diem_b).",
        ],
        "solution": (
            "# Mô phỏng lần lượt N lượt lật thẻ và cập nhật điểm kèm luật phạt khi hòa\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "diem_a = 0\n"
            "diem_b = 0\n"
            "for i in range(n):\n"
            "    if a[i] > b[i]:\n"
            "        diem_a += a[i] - b[i]\n"
            "    elif b[i] > a[i]:\n"
            "        diem_b += b[i] - a[i]\n"
            "    else:\n"
            "        if diem_a > 0:\n"
            "            diem_a -= 1\n"
            "        if diem_b > 0:\n"
            "            diem_b -= 1\n"
            "print(abs(diem_a - diem_b))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n7 5 4 9\n4 5 8 6", 1),
            ("5\n10 6 3 8 2\n2 6 3 4 9", 1),
            ("3\n5 5 5\n5 5 5", 1),
            (
                "35\n"
                + " ".join(str((i * 19 + 7) % 90 + 1) for i in range(35))
                + "\n"
                + " ".join(str((i * 23 + 7) % 90 + 1) for i in range(35)),
                1,
            ),
            (
                "200\n"
                + " ".join(str((i * 37 + 11) % 500 + 1) for i in range(200))
                + "\n"
                + " ".join(str((i * 41 + 11) % 500 + 1) for i in range(200)),
                2,
            ),
            (
                "400\n"
                + " ".join(str((i * 101 + 5) % 2000 + 1) for i in range(400))
                + "\n"
                + " ".join(str((i * 103 + 5) % 2000 + 1) for i in range(400)),
                2,
            ),
            (
                "600\n"
                + " ".join(str((i * 211 + 13) % 5000 + 1) for i in range(600))
                + "\n"
                + " ".join(str((i * 211 + 13) % 5000 + 1 if i % 4 == 0 else (i * 173 + 9) % 5000 + 1) for i in range(600)),
                2,
            ),
            (
                "800\n"
                + " ".join(str((i * 331 + 17) % 9000 + 1) for i in range(800))
                + "\n"
                + " ".join(str((i * 347 + 29) % 9000 + 1) for i in range(800)),
                2,
            ),
            (
                "1000\n"
                + " ".join(str((i * 503 + 31) % 10000 + 1) for i in range(1000))
                + "\n"
                + " ".join(str((i * 509 + 19) % 10000 + 1) for i in range(1000)),
                2,
            ),
            (
                "1200\n"
                + " ".join(str((i * 617 + 43) % 10000 + 1) for i in range(1200))
                + "\n"
                + " ".join(str((i * 617 + 43) % 10000 + 1 if i % 3 == 0 else (i * 499 + 7) % 10000 + 1) for i in range(1200)),
                2,
            ),
        ],
    },

    # 13. MP065
    {
        "id": "MP065",
        "title": "Vị trí quả bóng nảy giữa hai bức tường",
        "filename": "BONGNAYHAITUONG.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong phòng thí nghiệm vật lý vui ở Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Thanh Khê, thầy giáo lắp một rãnh trượt thẳng dài đúng L "
            "đơn vị có hai tấm chắn nảy đặt ở hai đầu tọa độ 0 và L. Một quả "
            "bóng nhựa nhỏ xuất phát tại mốc 0 và lăn đều sang phải với vận tốc "
            "1 đơn vị mỗi giây; hễ chạm vách L nó bật ngược sang trái, còn chạm "
            "vách 0 nó lại bật sang phải không ngừng nghỉ. Sau đúng T giây trôi "
            "qua, quả bóng đang nằm tại mốc tọa độ nào trên rãnh trượt?"
        ),
        "requirement": (
            "Cho chiều dài rãnh trượt L và thời gian T. Quả bóng xuất phát tại "
            "0 theo chiều tăng tọa độ với tốc độ 1 đơn vị/giây và đổi chiều mỗi "
            "khi chạm 0 hoặc L. Xác định tọa độ của quả bóng sau đúng T giây."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và T cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tọa độ của quả bóng sau T giây.",
        "constraints": "2 <= L <= 10^9; 1 <= T <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= L <= 100; 1 <= T <= 10^4.",
            "Subtest 2 (60%): 2 <= L <= 10^9; 1 <= T <= 10^12.",
        ],
        "examples": [
            {
                "input": "6 15",
                "explanation": (
                    "Một vòng khứ hồi đi từ 0 đến 6 rồi quay về 0 mất 2 * 6 = 12 giây. "
                    "Lấy 15 chia 12 dư 3 giây, vì 3 <= 6 nên quả bóng đang trên lượt đi "
                    "từ 0 sang phải và đứng đúng tại mốc 3."
                ),
            },
            {
                "input": "5 8",
                "explanation": (
                    "Chu kỳ khứ hồi của bóng là 2 * 5 = 10 giây, lấy 8 chia 10 vẫn dư 8. "
                    "Vì 8 lớn hơn 5, bóng đã chạm tường 5 ở giây thứ 5 và đi ngược lại "
                    "thêm 3 giây nên đứng tại tọa độ 2 * 5 - 8 = 2."
                ),
            },
        ],
        "steps": [
            "Đọc chiều dài rãnh L và thời gian T.",
            "Nhận xét chuyển động của quả bóng lặp lại theo đúng chu kỳ 2 * L giây, do đó chỉ cần xét phần dư r = T % (2 * L).",
            "Nếu r <= L thì bóng đang ở lượt đi từ 0 sang L nên tọa độ là r; ngược lại bóng đang ở lượt về nên tọa độ là 2 * L - r.",
        ],
        "solution": (
            "# Chuyển động tuần hoàn theo chu kỳ 2 * L giây, dùng phép chia lấy dư trong O(1)\n"
            "l, t = map(int, input().split())\n"
            "chu_ky = 2 * l\n"
            "r = t % chu_ky\n"
            "if r <= l:\n"
            "    print(r)\n"
            "else:\n"
            "    print(chu_ky - r)"
        ),
        "starterCode": (
            "l, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 15", 1),
            ("5 8", 1),
            ("10 20", 1),
            ("80 9999", 1),
            ("1000 1000000", 2),
            ("123456 987654321", 2),
            ("500000000 750000000", 2),
            ("1000000000 1000000000", 2),
            ("1000000000 999999999999", 2),
            ("987654321 1000000000000", 2),
        ],
    },

    # 14. MP066
    {
        "id": "MP066",
        "title": "Số viên bi lấy ra vào ngày cuối cùng",
        "filename": "NGAYCUOIBI.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Bạn Hoàng Phúc học sinh lớp 5D Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Sơn Trà sưu tầm một hộp gỗ chứa đúng N viên bi thủy tinh. "
            "Mỗi ngày Phúc rút bi theo quy luật tăng dần: ngày 1 lấy 1 viên, "
            "ngày 2 lấy 2 viên, ngày 3 lấy 3 viên và cứ thế tiếp diễn. Tới ngày "
            "mà số bi còn lại ít hơn số thứ tự của ngày đó, Phúc lấy hết phần "
            "còn lại rồi kết thúc. Vào ngày cuối cùng ấy, Hoàng Phúc lấy được "
            "bao nhiêu viên bi?"
        ),
        "requirement": (
            "Cho số nguyên dương N là tổng số viên bi ban đầu. Ngày thứ k lấy "
            "đúng k viên nếu trong hộp còn đủ, ngược lại lấy hết số bi còn lại "
            "và kết thúc. Tìm số viên bi lấy được trong ngày cuối cùng."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là số viên bi lấy được ở ngày cuối cùng.",
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Ngày 1 lấy 1 viên, ngày 2 lấy 2 viên, ngày 3 lấy 3 viên và ngày 4 "
                    "lấy 4 viên; tổng cộng 1 + 2 + 3 + 4 = 10 viên vừa hết hộp. "
                    "Vì vậy ngày cuối cùng là ngày 4 với đúng 4 viên bi."
                ),
            },
            {
                "input": "13",
                "explanation": (
                    "Bốn ngày đầu lấy hết 1 + 2 + 3 + 4 = 10 viên bi, trong hộp chỉ còn "
                    "dư 3 viên. Sang ngày 5 cần 5 viên nhưng không đủ nên Phúc lấy trọn "
                    "3 viên còn lại và kết thúc. Đáp số cần tìm là 3."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N (có thể lên tới 10^15 nên không thể mô phỏng từng ngày).",
            "Dùng tìm kiếm nhị phân tìm số nguyên dương k lớn nhất sao cho tổng k ngày đủ k * (k + 1) // 2 <= N.",
            "Tính phần dư con_lai = N - k * (k + 1) // 2; nếu con_lai == 0 thì ngày cuối lấy đủ k viên, ngược lại ngày cuối lấy đúng con_lai viên.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân số ngày lấy đủ k lớn nhất sao cho k*(k+1)//2 <= N\n"
            "n = int(input())\n"
            "trai = 1\n"
            "phai = 200000000\n"
            "k = 1\n"
            "while trai <= phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    if giua * (giua + 1) // 2 <= n:\n"
            "        k = giua\n"
            "        trai = giua + 1\n"
            "    else:\n"
            "        phai = giua - 1\n"
            "du = n - k * (k + 1) // 2\n"
            "if du == 0:\n"
            "    print(k)\n"
            "else:\n"
            "    print(du)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("13", 1),
            ("1", 1),
            ("9999", 1),
            ("100000", 2),
            ("500000500000", 2),
            ("1000000000000", 2),
            ("500000000000000", 2),
            ("999999999999999", 2),
            ("1000000000000000", 2),
        ],
    },

    # ==================== NHÓM THUC-TE (7 BÀI) ====================

    # 15. TT060
    {
        "id": "TT060",
        "title": "Tính tiền gửi xe ô tô theo giờ",
        "filename": "GUIXEOTO.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tuần, gia đình bạn Tuấn Kiệt ở phường An Hải lái xe ô tô đến "
            "tham quan bảo tàng bên bờ sông Hàn và gửi xe tại bãi đỗ tự động. "
            "Bảng niêm yết giá ngay cổng ghi rõ quy định tính phí theo từng giờ "
            "nguyên: giờ đầu tiên thu A nghìn đồng, còn mỗi giờ tiếp theo kể từ "
            "giờ thứ hai trở đi thu đều đặn B nghìn đồng. Trước khi đi lấy xe "
            "ra về sau tổng cộng T giờ gửi, bố đố Tuấn Kiệt nhẩm nhanh tổng số "
            "tiền gửi xe phải thanh toán là bao nhiêu nghìn đồng."
        ),
        "requirement": (
            "Cho ba số nguyên dương T, A và B lần lượt là tổng số giờ gửi xe, "
            "phí giờ đầu tiên và phí mỗi giờ tiếp theo (đơn vị nghìn đồng). Tính "
            "tổng số tiền gửi xe phải trả."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương T, A, B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng tiền gửi xe (tính bằng nghìn đồng).",
        "constraints": "1 <= T <= 1000; 1 <= A, B <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T <= 24; 1 <= A, B <= 100.",
            "Subtest 2 (60%): 1 <= T <= 1000; 1 <= A, B <= 10^4.",
        ],
        "examples": [
            {
                "input": "4 25 15",
                "explanation": (
                    "Giờ đầu tiên tốn 25 nghìn đồng, còn lại 4 - 1 = 3 giờ tiếp theo "
                    "mỗi giờ tốn 15 nghìn đồng nên hết thêm 3 * 15 = 45 nghìn đồng. "
                    "Tổng tiền gửi xe là 25 + 45 = 70 nghìn đồng."
                ),
            },
            {
                "input": "1 30 12",
                "explanation": (
                    "Gia đình chỉ gửi xe đúng 1 giờ nên không phát sinh giờ tiếp theo. "
                    "Số tiền phải thanh toán đúng bằng mức phí giờ đầu là 30 nghìn đồng."
                ),
            },
        ],
        "steps": [
            "Đọc số giờ gửi xe T cùng hai mức giá A (giờ đầu) và B (mỗi giờ sau).",
            "Tính số giờ phụ trội sau giờ đầu tiên là T - 1.",
            "Tính tổng tiền theo công thức tong_tien = A + (T - 1) * B rồi in kết quả.",
        ],
        "solution": (
            "# Phí giờ đầu là A, các giờ tiếp theo có T - 1 giờ với đơn giá B\n"
            "t, a, b = map(int, input().split())\n"
            "gio_them = t - 1\n"
            "tong_tien = a + gio_them * b\n"
            "print(tong_tien)"
        ),
        "starterCode": (
            "t, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 25 15", 1),
            ("1 30 12", 1),
            ("10 20 10", 1),
            ("24 50 30", 1),
            ("48 100 80", 2),
            ("100 500 250", 2),
            ("365 1000 400", 2),
            ("500 2500 1500", 2),
            ("999 8000 5000", 2),
            ("1000 10000 10000", 2),
        ],
    },

    # 16. TT061
    {
        "id": "TT061",
        "title": "Pha nước cam cho gian hàng hội xuân",
        "filename": "PHANUOCCAM.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Hội chợ xuân Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê năm nay "
            "rất nhộn nhịp, lớp 5C mở gian hàng nước cam tươi gây quỹ ủng hộ "
            "thư viện xanh. Các bạn đã mua sẵn N quả cam sành mọng nước và thống "
            "nhất công thức pha chuẩn: mỗi cốc nước cam cần vắt đúng K quả cam "
            "rồi thêm S gam đường cát trắng. Để kịp báo cô giáo chuẩn bị thêm "
            "túi đường và cốc giấy, lớp trưởng Minh Thư cần tính xem pha được "
            "tối đa bao nhiêu cốc, còn dư mấy quả cam và dùng hết bao nhiêu gam đường."
        ),
        "requirement": (
            "Cho ba số nguyên dương N, K, S lần lượt là tổng số quả cam, số quả "
            "cam cần cho một cốc và số gam đường cho một cốc. Tính số cốc nước "
            "cam pha được nhiều nhất, số quả cam còn dư và tổng lượng đường cần dùng."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương N, K, S cách nhau bởi dấu cách.",
        "outputDesc": "In ra ba số nguyên cách nhau bởi dấu cách: số cốc pha được, số cam còn dư và tổng số gam đường.",
        "constraints": "1 <= N <= 10^5; 1 <= K <= 20; 1 <= S <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= K <= 20; 1 <= S <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= K <= 20; 1 <= S <= 100.",
        ],
        "examples": [
            {
                "input": "25 4 15",
                "explanation": (
                    "Với 25 quả cam và mỗi cốc cần 4 quả, ta chia nguyên 25 // 4 = 6 "
                    "cốc nước cam và còn dư 25 % 4 = 1 quả cam. Tổng số gam đường "
                    "cần dùng cho 6 cốc là 6 * 15 = 90 gam. Ba số in ra là 6 1 90."
                ),
            },
            {
                "input": "30 5 20",
                "explanation": (
                    "30 quả cam chia hết cho 5 nên pha được đúng 30 // 5 = 6 cốc và "
                    "không dư quả nào (dư 0). Lượng đường dùng cho 6 cốc là 6 * 20 = 120 gam. "
                    "Ba số tương ứng là 6 0 120."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương N (tổng cam), K (cam mỗi cốc) và S (gam đường mỗi cốc).",
            "Tính số cốc pha được bằng phép chia nguyên so_coc = N // K và số cam dư bằng cam_du = N % K.",
            "Tính tổng lượng đường tong_duong = so_coc * S rồi in cả ba số trên cùng một dòng.",
        ],
        "solution": (
            "# Đọc N, K, S rồi tính số cốc bằng chia nguyên, số cam dư bằng hiệu phần đã dùng\n"
            "dong = input().split()\n"
            "n = int(dong[0])\n"
            "k = int(dong[1])\n"
            "s = int(dong[2])\n"
            "so_coc = n // k\n"
            "cam_da_dung = so_coc * k\n"
            "cam_du = n - cam_da_dung\n"
            "tong_duong = so_coc * s\n"
            "print(so_coc, cam_du, tong_duong)"
        ),
        "starterCode": (
            "n, k, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("25 4 15", 1),
            ("30 5 20", 1),
            ("7 10 25", 1),
            ("199 7 35", 1),
            ("500 6 18", 2),
            ("2345 12 40", 2),
            ("10000 15 55", 2),
            ("45678 19 80", 2),
            ("99999 20 99", 2),
            ("100000 3 100", 2),
        ],
    },

    # 17. TT062
    {
        "id": "TT062",
        "title": "Kiểm tra tải trọng an toàn của thang máy",
        "filename": "TAITHANGMAY.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy, câu lạc bộ sách ở một khu chung cư tại phường Cẩm Lệ "
            "chuyển N thùng sách mới quyên góp từ tầng trệt lên phòng sinh hoạt "
            "cộng đồng ở tầng năm. Chiếc thang máy chở hàng của tòa nhà có biển "
            "cảnh báo chịu tải tối đa W ki-lô-gam cho mỗi chuyến đi. Bạn Hải "
            "Đăng đã cân sẵn từng kiện hàng với khối lượng lần lượt là a_1, a_2, "
            "..., a_N ki-lô-gam. Liệu có thể xếp gọn toàn bộ N kiện hàng này vào "
            "đúng một chuyến thang máy mà vẫn đảm bảo an toàn hay không?"
        ),
        "requirement": (
            "Cho số kiện hàng N, tải trọng tối đa W và dãy khối lượng a_i của "
            "từng kiện hàng. In ra YES nếu tổng khối lượng tất cả các kiện không "
            "vượt quá W, ngược lại in ra NO."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương N và W. Dòng 2 chứa N số nguyên "
            "dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra YES nếu tổng khối lượng <= W, ngược lại in ra NO.",
        "constraints": "1 <= N <= 1000; 1 <= a_i, W <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 30; 1 <= a_i, W <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 1000; 1 <= a_i, W <= 10^6.",
        ],
        "examples": [
            {
                "input": "4 100\n20 35 15 30",
                "explanation": (
                    "Tổng khối lượng bốn kiện hàng bằng 20 + 35 + 15 + 30 = 100 ki-lô-gam. "
                    "Con số này bằng đúng mức tải trọng tối đa 100 ki-lô-gam nên thang "
                    "máy vận hành an toàn. Chương trình in ra YES."
                ),
            },
            {
                "input": "5 120\n25 30 40 15 20",
                "explanation": (
                    "Cộng năm kiện hàng lại ta có 25 + 30 + 40 + 15 + 20 = 130 ki-lô-gam. "
                    "Do 130 vượt quá tải trọng cho phép 120 ki-lô-gam nên không thể chở "
                    "hết trong một chuyến. Chương trình in ra NO."
                ),
            },
        ],
        "steps": [
            "Đọc số kiện hàng N, tải trọng tối đa W và danh sách khối lượng các kiện.",
            "Tính tổng khối lượng toàn bộ các kiện hàng bằng vòng lặp cộng dồn.",
            "So sánh tổng khối lượng với W: nếu nhỏ hơn hoặc bằng W thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Tính tổng khối lượng N kiện hàng rồi đối chiếu với tải trọng tối đa W\n"
            "n, w = map(int, input().split())\n"
            "ds = list(map(int, input().split()))\n"
            "tong_kg = 0\n"
            "for x in ds:\n"
            "    tong_kg += x\n"
            "if tong_kg <= w:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n, w = map(int, input().split())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 100\n20 35 15 30", 1),
            ("5 120\n25 30 40 15 20", 1),
            ("1 50\n50", 1),
            ("25 999\n" + " ".join(str((i * 17 + 11) % 50 + 10) for i in range(25)), 1),
            ("100 50000\n" + " ".join(str((i * 73 + 29) % 800 + 100) for i in range(100)), 2),
            ("200 100000\n" + " ".join(str((i * 97 + 41) % 900 + 100) for i in range(200)), 2),
            ("400 300000\n" + " ".join(str((i * 151 + 63) % 1200 + 150) for i in range(400)), 2),
            ("600 900000\n" + " ".join(str((i * 211 + 87) % 2500 + 200) for i in range(600)), 2),
            ("800 500000\n" + " ".join(str((i * 317 + 13) % 1500 + 300) for i in range(800)), 2),
            ("1000 1000000\n" + " ".join(str(1000) for i in range(1000)), 2),
        ],
    },

    # 18. TT063
    {
        "id": "TT063",
        "title": "Đổi sách cũ lấy bộ bút kèm quà khuyến mãi",
        "filename": "DOISACHBUT.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Ngày hội đổi sách cũ lấy dụng cụ học tập diễn ra sôi nổi tại nhà "
            "văn hóa phường Liên Chiểu. Mỗi cuốn truyện tranh được quy đổi 3 "
            "điểm xanh, còn mỗi cuốn sách giáo khoa được 5 điểm xanh. Cứ đủ P "
            "điểm sẽ đổi được 1 bộ bút màu; ngoài ra, cứ đổi đủ 3 bộ bút thì "
            "quầy tặng thưởng thêm 1 bộ bút khuyến mãi. Mang A truyện tranh và "
            "B sách giáo khoa đi đổi, bạn Bảo Trâm nhận về tổng cộng bao nhiêu "
            "bộ bút?"
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B và P. Tính tổng điểm 3 * A + 5 * B, "
            "suy ra số bộ bút đổi trực tiếp bằng tổng điểm chia nguyên cho P, "
            "sau đó cộng thêm số bộ bút thưởng (cứ 3 bộ đổi trực tiếp được "
            "thưởng 1 bộ). In ra tổng số bộ bút nhận được."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, P cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng số bộ bút nhận được (gồm cả phần khuyến mãi).",
        "constraints": "1 <= A, B <= 10^5; 1 <= P <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 100; 1 <= P <= 100.",
            "Subtest 2 (60%): 1 <= A, B <= 10^5; 1 <= P <= 1000.",
        ],
        "examples": [
            {
                "input": "10 6 10",
                "explanation": (
                    "Tổng điểm xanh từ 10 truyện tranh và 6 sách giáo khoa là "
                    "10 * 3 + 6 * 5 = 60 điểm. Với 10 điểm mỗi bộ, Bảo Trâm đổi trực "
                    "tiếp được 60 // 10 = 6 bộ bút và được tặng thêm 6 // 3 = 2 bộ "
                    "khuyến mãi. Tổng cộng nhận được 6 + 2 = 8 bộ bút."
                ),
            },
            {
                "input": "8 5 12",
                "explanation": (
                    "Tổng điểm tích lũy bằng 8 * 3 + 5 * 5 = 49 điểm, đủ đổi trực "
                    "tiếp 49 // 12 = 4 bộ bút. Trong 4 bộ đó có 4 // 3 = 1 nhóm đủ "
                    "3 bộ nên được thưởng thêm 1 bộ. Toàn bộ mang về 4 + 1 = 5 bộ bút."
                ),
            },
        ],
        "steps": [
            "Đọc số truyện tranh A, số sách giáo khoa B và số điểm cần cho một bộ bút P.",
            "Tính tổng số điểm xanh tong_diem = 3 * A + 5 * B.",
            "Tính số bộ bút đổi trực tiếp bo_doi = tong_diem // P và số bộ thưởng bo_thuong = bo_doi // 3.",
            "Cộng bo_doi + bo_thuong rồi in ra kết quả.",
        ],
        "solution": (
            "# Quy đổi tổng điểm sang số bộ bút trực tiếp rồi cộng phần thưởng cứ 3 tặng 1\n"
            "a, b, p = map(int, input().split())\n"
            "tong_diem = 3 * a + 5 * b\n"
            "bo_doi = tong_diem // p\n"
            "bo_thuong = bo_doi // 3\n"
            "print(bo_doi + bo_thuong)"
        ),
        "starterCode": (
            "a, b, p = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 6 10", 1),
            ("8 5 12", 1),
            ("2 1 50", 1),
            ("100 100 15", 1),
            ("500 400 25", 2),
            ("2500 1500 100", 2),
            ("10000 20000 333", 2),
            ("50000 50000 1000", 2),
            ("99999 88888 7", 2),
            ("100000 100000 1", 2),
        ],
    },

    # 19. TT064
    {
        "id": "TT064",
        "title": "Đặt in tờ rơi tối ưu theo bậc giảm giá",
        "filename": "INTOROIGIAMGIA.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Để quảng bá đêm văn nghệ từ thiện Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Ngũ Hành Sơn, ban tổ chức cần in ít nhất N tờ rơi. Tiệm in "
            "áp dụng ba mức giá trọn đơn: dưới 100 tờ giá P1 đồng mỗi tờ, từ "
            "100 đến 499 tờ giá P2 đồng mỗi tờ, từ 500 tờ trở lên giá P3 đồng "
            "mỗi tờ (P3 < P2 < P1). Vì đặt dư lên mốc 100 hoặc 500 đôi khi lại "
            "rẻ hơn, bạn Phương Anh muốn chọn số tờ ít nhất có tổng chi phí nhỏ nhất."
        ),
        "requirement": (
            "Cho bốn số nguyên dương N, P1, P2, P3 (với P3 < P2 < P1). Cần đặt "
            "in X tờ rơi sao cho X >= N. Đơn giá trọn đơn là P1 nếu X < 100, P2 "
            "nếu 100 <= X <= 499, và P3 nếu X >= 500. Tìm số tờ X và tổng chi "
            "phí nhỏ nhất (nếu nhiều mức X cho cùng chi phí nhỏ nhất thì chọn X nhỏ hơn)."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương N, P1, P2, P3 cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách là số tờ nên đặt in và tổng chi phí nhỏ nhất.",
        "constraints": "1 <= N <= 10^4; 1 <= P3 < P2 < P1 <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 600; 1 <= P3 < P2 < P1 <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= P3 < P2 < P1 <= 10^4.",
        ],
        "examples": [
            {
                "input": "90 1000 800 500",
                "explanation": (
                    "Nếu đặt đúng 90 tờ sẽ tốn 90 * 1000 = 90000 đồng. Nếu tăng lên "
                    "đặt 100 tờ để hưởng giá bậc hai thì chỉ tốn 100 * 800 = 80000 đồng, "
                    "còn đặt 500 tờ tốn 250000 đồng. Phương án rẻ nhất là in 100 tờ với 80000 đồng."
                ),
            },
            {
                "input": "450 900 700 600",
                "explanation": (
                    "Đặt đúng 450 tờ thuộc bậc hai nên tốn 450 * 700 = 315000 đồng. "
                    "Nếu chủ động đặt tròn 500 tờ theo bậc ba chỉ tốn 500 * 600 = 300000 đồng, "
                    "rẻ hơn 15000 đồng. Do đó nên đặt 500 tờ với tổng tiền 300000 đồng."
                ),
            },
        ],
        "steps": [
            "Đọc số tờ tối thiểu N cùng ba mức đơn giá P1, P2, P3.",
            "Xác định chi phí khi đặt đúng N tờ theo bậc tương ứng của N, gán đó làm phương án tốt nhất ban đầu (tot_to, tot_tien).",
            "Nếu N < 100 thì kiểm tra phương án đặt 100 tờ với chi phí 100 * P2; nếu N < 500 thì kiểm tra thêm phương án đặt 500 tờ với chi phí 500 * P3. Chỉ cập nhật khi chi phí mới nhỏ hơn chặt tot_tien để ưu tiên số tờ ít hơn nếu bằng tiền.",
            "In ra tot_to và tot_tien.",
        ],
        "solution": (
            "# Xét phương án đặt đúng N tờ và so sánh với việc đẩy lên mốc 100 hoặc 500 tờ\n"
            "n, p1, p2, p3 = map(int, input().split())\n"
            "if n < 100:\n"
            "    tot_to = n\n"
            "    tot_tien = n * p1\n"
            "elif n < 500:\n"
            "    tot_to = n\n"
            "    tot_tien = n * p2\n"
            "else:\n"
            "    tot_to = n\n"
            "    tot_tien = n * p3\n"
            "if n < 100:\n"
            "    tien_100 = 100 * p2\n"
            "    if tien_100 < tot_tien:\n"
            "        tot_tien = tien_100\n"
            "        tot_to = 100\n"
            "if n < 500:\n"
            "    tien_500 = 500 * p3\n"
            "    if tien_500 < tot_tien:\n"
            "        tot_tien = tien_500\n"
            "        tot_to = 500\n"
            "print(tot_to, tot_tien)"
        ),
        "starterCode": (
            "n, p1, p2, p3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("90 1000 800 500", 1),
            ("450 900 700 600", 1),
            ("80 500 400 300", 1),
            ("50 1000 200 10", 1),
            ("99 10000 9900 1980", 2),
            ("200 5000 3000 1200", 2),
            ("400 8000 5000 4000", 2),
            ("500 9000 6000 3000", 2),
            ("2500 7000 4500 2100", 2),
            ("10000 10000 8000 5000", 2),
        ],
    },

    # 20. TT065
    {
        "id": "TT065",
        "title": "Sản xuất bánh trên hai dây chuyền lệch giờ",
        "filename": "HAIDAYCHUYENBANH.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị cho lễ hội trung thu thiếu nhi tại phường Hòa Xuân, một "
            "xưởng bánh gia đình nhận đơn đặt hàng làm ít nhất N chiếc bánh "
            "nướng. Xưởng có hai dây chuyền đóng gói tự động: dây chuyền thứ "
            "nhất làm đều đặn A chiếc mỗi giờ và bắt đầu chạy ngay từ thời điểm "
            "0 giờ, còn dây chuyền thứ hai có năng suất B chiếc mỗi giờ nhưng "
            "phải bảo trì nên chỉ khởi động sau khi dây chuyền một đã chạy xong "
            "đúng D giờ. Xưởng cần tối thiểu bao nhiêu giờ nguyên kể từ lúc mở "
            "máy để hoàn thành đủ ít nhất N chiếc bánh?"
        ),
        "requirement": (
            "Cho bốn số nguyên N, A, B và D. Dây chuyền 1 chạy từ giờ 0 với "
            "năng suất A bánh/giờ; dây chuyền 2 chạy từ sau giờ thứ D với năng "
            "suất B bánh/giờ. Tìm số giờ nguyên dương T nhỏ nhất để tổng số "
            "bánh làm được đạt ít nhất N."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên N, A, B, D cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên dương là số giờ ít nhất để hoàn thành đơn hàng.",
        "constraints": "1 <= N <= 10^15; 1 <= A, B <= 10^6; 0 <= D <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 1 <= A, B <= 1000; 0 <= D <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^15; 1 <= A, B <= 10^6; 0 <= D <= 10^6.",
        ],
        "examples": [
            {
                "input": "100 10 20 3",
                "explanation": (
                    "Trong 3 giờ đầu chỉ có dây chuyền 1 hoạt động, làm được 3 * 10 = 30 "
                    "chiếc bánh, còn thiếu 70 chiếc. Từ giờ thứ 4 cả hai dây chuyền cùng "
                    "chạy đạt 10 + 20 = 30 bánh mỗi giờ nên cần thêm 3 giờ nữa (90 >= 70). "
                    "Tổng thời gian ít nhất là 3 + 3 = 6 giờ."
                ),
            },
            {
                "input": "25 10 50 5",
                "explanation": (
                    "Trong 5 giờ chờ dây chuyền 2, riêng dây chuyền 1 đã sản xuất được "
                    "tới 5 * 10 = 50 chiếc bánh, vượt xa nhu cầu 25 chiếc. Do đó chỉ cần "
                    "tính riêng trên dây chuyền 1: (25 + 10 - 1) // 10 = 3 giờ."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên N, A, B, D.",
            "Tính sản lượng riêng của dây chuyền 1 trong D giờ đầu là rieng_1 = D * A.",
            "Nếu rieng_1 >= N thì đơn hàng hoàn thành trước hoặc ngay lúc dây chuyền 2 khởi động, đáp án là phép chia làm tròn lên (N + A - 1) // A.",
            "Ngược lại, tính phần bánh còn thiếu con_thieu = N - rieng_1 và chia làm tròn lên cho tổng năng suất (A + B), sau đó cộng thêm D giờ đầu.",
        ],
        "solution": (
            "# Xét xem đơn hàng xong trong D giờ đầu hay cần cả hai dây chuyền chạy chung\n"
            "n, a, b, d = map(int, input().split())\n"
            "san_luong_dau = d * a\n"
            "if san_luong_dau >= n:\n"
            "    gio = (n + a - 1) // a\n"
            "else:\n"
            "    thieu = n - san_luong_dau\n"
            "    tong_ns = a + b\n"
            "    gio = d + (thieu + tong_ns - 1) // tong_ns\n"
            "print(gio)"
        ),
        "starterCode": (
            "n, a, b, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100 10 20 3", 1),
            ("25 10 50 5", 1),
            ("60 15 15 0", 1),
            ("99999 300 450 80", 1),
            ("1000000 500 700 1000", 2),
            ("50000000000 100000 200000 50000", 2),
            ("1000000000000 1000000 1 1000000", 2),
            ("999999999999999 500000 500000 1000000", 2),
            ("1000000000000000 1 1 0", 2),
            ("1000000000000000 1000000 1000000 999999", 2),
        ],
    },

    # 21. TT066
    {
        "id": "TT066",
        "title": "Tính chi phí thuê gian hàng hội chợ bậc thang",
        "filename": "THUEGIANHANG.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hội chợ sách và sản phẩm học sinh kéo dài nhiều ngày tại công viên "
            "bờ biển phường Sơn Trà thu hút rất nhiều trường học đăng ký gian "
            "hàng giới thiệu. Ban quản lý áp dụng biểu phí thuê mặt bằng giảm "
            "dần theo thời gian: trong 7 ngày đầu tiên thu P1 nghìn đồng mỗi "
            "ngày, từ ngày thứ 8 đến hết ngày thứ 30 thu P2 nghìn đồng mỗi ngày, "
            "và từ ngày thứ 31 trở đi thu P3 nghìn đồng mỗi ngày. Nếu một nhà "
            "sách đăng ký thuê trọn N ngày liên tiếp thì tổng chi phí phải trả "
            "là bao nhiêu nghìn đồng?"
        ),
        "requirement": (
            "Cho bốn số nguyên dương N, P1, P2, P3. Tính tổng chi phí thuê gian "
            "hàng trong N ngày theo ba bậc giá: ngày 1 đến 7 giá P1/ngày, ngày 8 "
            "đến 30 giá P2/ngày, từ ngày 31 trở đi giá P3/ngày."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương N, P1, P2, P3 cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng chi phí thuê gian hàng (đơn vị nghìn đồng).",
        "constraints": "1 <= N <= 10^9; 1 <= P1, P2, P3 <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000; 1 <= P1, P2, P3 <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^9; 1 <= P1, P2, P3 <= 10^6.",
        ],
        "examples": [
            {
                "input": "12 100 80 50",
                "explanation": (
                    "Trong 12 ngày thuê, 7 ngày đầu chịu mức giá 100 nghìn/ngày tốn "
                    "7 * 100 = 700 nghìn đồng, còn 5 ngày từ ngày 8 đến ngày 12 chịu "
                    "giá 80 nghìn/ngày tốn 5 * 80 = 400 nghìn đồng. Tổng chi phí là 1100 nghìn đồng."
                ),
            },
            {
                "input": "35 100 80 60",
                "explanation": (
                    "7 ngày đầu tốn 7 * 100 = 700; 23 ngày tiếp theo (từ ngày 8 đến "
                    "ngày 30) tốn 23 * 80 = 1840; 5 ngày cuối (từ ngày 31 đến ngày 35) "
                    "tốn 5 * 60 = 300. Cộng ba bậc giá lại được 700 + 1840 + 300 = 2840."
                ),
            },
        ],
        "steps": [
            "Đọc tổng số ngày thuê N cùng ba mức giá P1, P2, P3.",
            "Tách N ngày vào ba khung thời gian: khung 1 có tối đa 7 ngày là min(N, 7), khung 2 có tối đa 23 ngày (từ ngày 8 đến 30), và khung 3 là phần còn lại từ ngày 31 trở đi.",
            "Nhân số ngày ở mỗi khung với đơn giá tương ứng rồi cộng tổng và in kết quả trong O(1).",
        ],
        "solution": (
            "# Chia N ngày vào ba khung bậc giá (1..7, 8..30, >=31) để tính trực tiếp O(1)\n"
            "n, p1, p2, p3 = map(int, input().split())\n"
            "if n <= 7:\n"
            "    tong = n * p1\n"
            "elif n <= 30:\n"
            "    tong = 7 * p1 + (n - 7) * p2\n"
            "else:\n"
            "    tong = 7 * p1 + 23 * p2 + (n - 30) * p3\n"
            "print(tong)"
        ),
        "starterCode": (
            "n, p1, p2, p3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12 100 80 50", 1),
            ("35 100 80 60", 1),
            ("5 200 150 100", 1),
            ("1000 500 400 300", 1),
            ("30 10000 8000 5000", 2),
            ("31 10000 8000 5000", 2),
            ("100000 50000 40000 30000", 2),
            ("10000000 100000 80000 60000", 2),
            ("999999999 500000 300000 200000", 2),
            ("1000000000 1000000 1000000 1000000", 2),
        ],
    },

    # ==================== NHÓM TOI-UU (7 BÀI) ====================

    # 22. TU060
    {
        "id": "TU060",
        "title": "Chọn mua hai cây bút rẻ nhất cửa hàng",
        "filename": "MUA2BUTRE.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu năm học mới, bạn Minh Quân ở xã Hòa Vang theo mẹ ghé nhà sách "
            "để mua sắm đồ dùng học tập. Trên kệ văn phòng phẩm bày sẵn N cây "
            "bút máy đặt ở các ngăn riêng biệt với giá bán lần lượt là a_1, a_2, "
            "..., a_N nghìn đồng. Minh Quân muốn mua đúng hai cây bút khác nhau "
            "cho mình và em gái sao cho số tiền bỏ ra càng ít càng tốt để còn "
            "dành tiền mua thêm vở ô ly. Với bảng giá trên kệ, tổng số tiền ít "
            "nhất Minh Quân cần chuẩn bị là bao nhiêu nghìn đồng?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N là giá của N cây "
            "bút. Hãy tìm tổng giá trị nhỏ nhất của hai phần tử nằm ở hai vị trí "
            "khác nhau trong dãy."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương a_1, "
            "a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng tiền nhỏ nhất để mua đúng hai cây bút.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n18 9 14 7 12",
                "explanation": (
                    "Trong năm mức giá 18, 9, 14, 7, 12, hai cây bút có giá thấp nhất "
                    "là cây giá 7 nghìn đồng và cây giá 9 nghìn đồng. Chọn mua cặp bút "
                    "này chỉ tốn tổng cộng 7 + 9 = 16 nghìn đồng."
                ),
            },
            {
                "input": "4\n10 6 15 6",
                "explanation": (
                    "Trên kệ có hai cây bút ở vị trí thứ hai và thứ tư cùng mang giá "
                    "thấp nhất là 6 nghìn đồng. Vì hai cây nằm ở hai vị trí khác nhau "
                    "nên Minh Quân mua cả hai với tổng tiền 6 + 6 = 12 nghìn đồng."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng bút N và danh sách giá a gồm N số.",
            "Khởi tạo hai biến nho_nhat và nho_nhi từ hai phần tử đầu tiên a[0], a[1] sao cho nho_nhat <= nho_nhi.",
            "Duyệt phần còn lại từ chỉ số 2 đến N - 1: nếu a[i] < nho_nhat thì đẩy nho_nhat sang nho_nhi và cập nhật nho_nhat = a[i]; ngược lại nếu a[i] < nho_nhi thì cập nhật nho_nhi = a[i].",
            "In ra tổng nho_nhat + nho_nhi trong thời gian O(N).",
        ],
        "solution": (
            "# Duyệt một lượt O(N) để duy trì hai giá trị nhỏ nhất ở hai vị trí phân biệt\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "if a[0] <= a[1]:\n"
            "    nho1 = a[0]\n"
            "    nho2 = a[1]\n"
            "else:\n"
            "    nho1 = a[1]\n"
            "    nho2 = a[0]\n"
            "for i in range(2, n):\n"
            "    x = a[i]\n"
            "    if x < nho1:\n"
            "        nho2 = nho1\n"
            "        nho1 = x\n"
            "    elif x < nho2:\n"
            "        nho2 = x\n"
            "print(nho1 + nho2)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n18 9 14 7 12", 1),
            ("4\n10 6 15 6", 1),
            ("2\n500 300", 1),
            ("80\n" + " ".join(str((i * 89 + 37) % 950 + 20) for i in range(80)), 1),
            ("300\n" + " ".join(str((i * 251 + 73) % 5000 + 10) for i in range(300)), 2),
            ("500\n" + " ".join(str((i * 521 + 19) % 20000 + 1) for i in range(500)), 2),
            ("800\n" + " ".join(str((i * 1237 + 91) % 100000 + 5) for i in range(800)), 2),
            ("1000\n" + " ".join(str((i * 4093 + 17) % 500000 + 1) for i in range(1000)), 2),
            ("1200\n" + " ".join(str(1000000 - i * 100) for i in range(1200)), 2),
            ("1500\n" + " ".join(str((i * 9973 + 53) % 1000000 + 1) for i in range(1500)), 2),
        ],
    },

    # 23. TU061
    {
        "id": "TU061",
        "title": "Tổng nhỏ nhất và lớn nhất của K món đồ",
        "filename": "TONGKMINMAX.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong gian hàng trao đổi đồ chơi cũ tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Hải Châu có N món đồ chơi ghi rõ số phiếu điểm đổi quà là "
            "a_1, a_2, ..., a_N. Nhóm bạn lớp 5B dự định chọn mua đúng K món đồ "
            "bất kỳ để trưng bày trong góc sinh hoạt cuối tuần. Để dự trù ngân "
            "sách phiếu điểm thật chu đáo, lớp phó tài chính Gia Bảo muốn tính "
            "trước hai mức: tổng điểm ít nhất nếu chọn K món rẻ nhất và tổng "
            "điểm nhiều nhất nếu chọn K món đắt nhất. Hai mức tổng đó bằng bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N và số nguyên dương K "
            "(1 <= K <= N). Tính tổng nhỏ nhất của K phần tử bất kỳ và tổng lớn "
            "nhất của K phần tử bất kỳ trong dãy."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và K. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách lần lượt là tổng nhỏ nhất và tổng lớn nhất của K phần tử.",
        "constraints": "1 <= K <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 100; 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 3\n8 3 10 2 6",
                "explanation": (
                    "Sắp xếp dãy tăng dần ta được 2, 3, 6, 8, 10. Ba phần tử nhỏ nhất "
                    "có tổng bằng 2 + 3 + 6 = 11, còn ba phần tử lớn nhất có tổng bằng "
                    "6 + 8 + 10 = 24. Hai mức tổng thu được lần lượt là 11 và 24."
                ),
            },
            {
                "input": "4 2\n15 4 9 12",
                "explanation": (
                    "Sau khi sắp xếp tăng dần thành 4, 9, 12, 15, tổng hai số nhỏ nhất "
                    "là 4 + 9 = 13 và tổng hai số lớn nhất là 12 + 15 = 27. Hai số in "
                    "ra lần lượt là 13 và 27."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, K và danh sách gồm N phần tử.",
            "Sắp xếp danh sách theo thứ tự tăng dần bằng a.sort() trong thời gian O(N log N).",
            "Cộng K phần tử đầu tiên để được tong_nho và cộng K phần tử cuối cùng để được tong_lon.",
            "In ra tong_nho và tong_lon trên cùng một dòng.",
        ],
        "solution": (
            "# Sắp xếp dãy tăng dần rồi cộng K phần tử đầu và K phần tử cuối\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "tong_nho = 0\n"
            "tong_lon = 0\n"
            "for i in range(k):\n"
            "    tong_nho += a[i]\n"
            "    tong_lon += a[n - 1 - i]\n"
            "print(tong_nho, tong_lon)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 3\n8 3 10 2 6", 1),
            ("4 2\n15 4 9 12", 1),
            ("5 5\n4 7 2 9 1", 1),
            ("80 25\n" + " ".join(str((i * 71 + 13) % 980 + 10) for i in range(80)), 1),
            ("250 100\n" + " ".join(str((i * 193 + 27) % 5000 + 1) for i in range(250)), 2),
            ("500 1\n" + " ".join(str((i * 401 + 59) % 20000 + 1) for i in range(500)), 2),
            ("750 300\n" + " ".join(str((i * 887 + 11) % 100000 + 1) for i in range(750)), 2),
            ("1000 500\n" + " ".join(str((i * 1999 + 31) % 500000 + 1) for i in range(1000)), 2),
            ("1200 1200\n" + " ".join(str((i * 3571 + 7) % 900000 + 1) for i in range(1200)), 2),
            ("1500 700\n" + " ".join(str((i * 7919 + 43) % 1000000 + 1) for i in range(1500)), 2),
        ],
    },

    # 24. TU062
    {
        "id": "TU062",
        "title": "Đặt ít trạm phát Wi-Fi nhất phủ kín dãy nhà",
        "filename": "TRAMWIFIPHU.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Hỗ trợ học sinh học trực tuyến dọc tuyến đường thẳng tắp ở xã Hòa "
            "Tiến, đội kỹ thuật lắp các bộ phát Wi-Fi cộng đồng miễn phí. Có N "
            "ngôi nhà ở tọa độ x_1, x_2, ..., x_N mét tính từ đầu đường. Mỗi "
            "trạm Wi-Fi phủ kín một đoạn dài đúng L mét (từ mốc p đến p + L). "
            "Để mọi ngôi nhà trên tuyến đường đều bắt được sóng ổn định, đội kỹ "
            "thuật cần lắp ít nhất bao nhiêu trạm phát Wi-Fi?"
        ),
        "requirement": (
            "Cho số ngôi nhà N, độ dài vùng phủ L của mỗi trạm và dãy tọa độ "
            "không âm x_i của các ngôi nhà trên trục thẳng. Tìm số lượng trạm "
            "ít nhất sao cho mỗi ngôi nhà đều thuộc ít nhất một đoạn [p, p + L]."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và L. Dòng 2 ghi N số nguyên không "
            "âm x_1, x_2, ..., x_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên dương là số trạm Wi-Fi ít nhất cần lắp đặt.",
        "constraints": "1 <= N <= 10^5; 0 <= x_i <= 10^6; 1 <= L <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 0 <= x_i <= 1000; 1 <= L <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= x_i <= 10^6; 1 <= L <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 4\n10 1 6 11 3",
                "explanation": (
                    "Sắp xếp tọa độ các ngôi nhà tăng dần thành 1, 3, 6, 10, 11. "
                    "Trạm 1 phủ đoạn [1, 5] che được nhà 1 và 3; trạm 2 phủ đoạn "
                    "[6, 10] che được nhà 6 và 10; trạm 3 phủ đoạn [11, 15] che nhà 11. "
                    "Cần ít nhất 3 trạm Wi-Fi."
                ),
            },
            {
                "input": "6 5\n0 2 5 8 12 13",
                "explanation": (
                    "Trạm thứ nhất bắt đầu từ mốc 0 phủ đoạn [0, 5] bao trọn ba ngôi "
                    "nhà 0, 2 và 5. Ngôi nhà chưa phủ tiếp theo là 8 nên đặt trạm thứ "
                    "hai phủ đoạn [8, 13], che luôn cả 8, 12 và 13. Tổng cộng chỉ cần 2 trạm."
                ),
            },
        ],
        "steps": [
            "Đọc số ngôi nhà N, độ dài phủ sóng L và danh sách tọa độ các ngôi nhà.",
            "Sắp xếp danh sách tọa độ tăng dần để xử lý các ngôi nhà từ trái sang phải.",
            "Dùng chiến lược tham lam: giữ biến phu_den = -1 là mốc xa nhất đã được phủ sóng; duyệt từng tọa độ x, nếu x > phu_den thì đặt thêm 1 trạm mới bắt đầu ngay tại x để kéo vùng phủ xa nhất tới x + L.",
            "In ra tổng số trạm đã đặt.",
        ],
        "solution": (
            "# Sắp xếp tọa độ tăng dần rồi tham lam đặt vùng phủ [x, x + L] tại nhà chưa phủ đầu tiên\n"
            "n, l = map(int, input().split())\n"
            "x = list(map(int, input().split()))\n"
            "x.sort()\n"
            "so_tram = 0\n"
            "phu_den = -1\n"
            "for pos in x:\n"
            "    if pos > phu_den:\n"
            "        so_tram += 1\n"
            "        phu_den = pos + l\n"
            "print(so_tram)"
        ),
        "starterCode": (
            "n, l = map(int, input().split())\n"
            "x = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 4\n10 1 6 11 3", 1),
            ("6 5\n0 2 5 8 12 13", 1),
            ("1 10\n0", 1),
            ("80 50\n" + " ".join(str((i * 37 + 19) % 990) for i in range(80)), 1),
            ("250 1000\n" + " ".join(str((i * 173 + 29) % 20000) for i in range(250)), 2),
            ("500 5000\n" + " ".join(str((i * 613 + 47) % 100000) for i in range(500)), 2),
            ("800 1000000\n" + " ".join(str((i * 1231 + 11) % 1000000) for i in range(800)), 2),
            ("1000 1\n" + " ".join(str(i * 3) for i in range(1000)), 2),
            ("1200 15000\n" + " ".join(str((i * 3571 + 83) % 800000) for i in range(1200)), 2),
            ("1500 25000\n" + " ".join(str((i * 7919 + 5) % 1000000) for i in range(1500)), 2),
        ],
    },

    # 25. TU063
    {
        "id": "TU063",
        "title": "Đường đi thu gom nhiều đồng xu nhất trên lưới",
        "filename": "DUONGDITONGMAX.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành lập trình tại Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "An Hải, bạn Quốc Bảo thiết kế mê cung lưới kích thước M hàng nhân "
            "N cột. Mỗi ô (i, j) chứa số nguyên dương a_ij là số đồng xu vàng "
            "nhân vật nhặt được khi đi qua. Nhân vật xuất phát từ ô (1, 1) đến "
            "ô (M, N), mỗi bước chỉ đi sang phải 1 ô hoặc đi xuống 1 ô. Lộ trình "
            "tối ưu nhất giúp nhân vật thu gom tối đa bao nhiêu đồng xu vàng?"
        ),
        "requirement": (
            "Cho lưới số nguyên dương kích thước M x N gồm các giá trị a_ij. "
            "Xuất phát từ ô (1, 1) đến ô (M, N), mỗi bước chỉ đi sang phải hoặc "
            "đi xuống dưới. Tìm tổng số xu lớn nhất thu được dọc theo một đường đi."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N. M dòng tiếp theo, mỗi dòng "
            "chứa N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng số xu lớn nhất thu được.",
        "constraints": "1 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 10; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 1 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 3\n1 3 1\n1 5 1\n4 2 1",
                "explanation": (
                    "Đi theo lộ trình (1,1) -> (1,2) -> (2,2) -> (2,3) -> (3,3) "
                    "thu được 1 + 3 + 5 + 1 + 1 = 11 xu. Nếu đi xuống (3,1) rồi sang "
                    "phải thu được 1 + 1 + 4 + 2 + 1 = 9 xu, còn đi qua (2,2) -> (3,2) "
                    "-> (3,3) thu được 1 + 3 + 5 + 2 + 1 = 12 xu. Tổng lớn nhất là 12."
                ),
            },
            {
                "input": "2 4\n5 1 2 8\n3 9 4 1",
                "explanation": (
                    "Lộ trình tối ưu đi từ (1,1) xuống (2,1), sang (2,2), sang (2,3) "
                    "rồi tới (2,4) thu được 5 + 3 + 9 + 4 + 1 = 22 xu. Mọi đường đi "
                    "khác như rẽ sang (1,2) sớm hơn đều cho tổng nhỏ hơn 22."
                ),
            },
        ],
        "steps": [
            "Đọc M, N và bảng giá trị a kích thước M x N.",
            "Tạo bảng quy hoạch động dp kích thước M x N, trong đó dp[i][j] là tổng số xu lớn nhất khi đi từ ô (0, 0) tới ô (i, j).",
            "Tính từng ô theo thứ tự từ trên xuống dưới, từ trái sang phải: ở hàng 0 chỉ đi từ trái sang, ở cột 0 chỉ đi từ trên xuống, còn các ô khác lấy a[i][j] + max(dp[i - 1][j], dp[i][j - 1]).",
            "In ra kết quả nằm tại ô đích dp[M - 1][N - 1].",
        ],
        "solution": (
            "# Quy hoạch động 2 chiều: dp[i][j] = a[i][j] + max(từ trên xuống, từ trái sang)\n"
            "m, n = map(int, input().split())\n"
            "dp = []\n"
            "for i in range(m):\n"
            "    hang = list(map(int, input().split()))\n"
            "    dp_hang = [0] * n\n"
            "    for j in range(n):\n"
            "        if i == 0 and j == 0:\n"
            "            dp_hang[j] = hang[j]\n"
            "        elif i == 0:\n"
            "            dp_hang[j] = dp_hang[j - 1] + hang[j]\n"
            "        elif j == 0:\n"
            "            dp_hang[j] = dp[i - 1][j] + hang[j]\n"
            "        else:\n"
            "            tren = dp[i - 1][j]\n"
            "            trai = dp_hang[j - 1]\n"
            "            if tren > trai:\n"
            "                dp_hang[j] = tren + hang[j]\n"
            "            else:\n"
            "                dp_hang[j] = trai + hang[j]\n"
            "    dp.append(dp_hang)\n"
            "print(dp[m - 1][n - 1])"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for i in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 3\n1 3 1\n1 5 1\n4 2 1", 1),
            ("2 4\n5 1 2 8\n3 9 4 1", 1),
            ("1 1\n77", 1),
            ("8 8\n" + "\n".join(" ".join(str((i * 11 + j * 7 + 3) % 95 + 1) for j in range(8)) for i in range(8)), 1),
            ("15 20\n" + "\n".join(" ".join(str((i * 23 + j * 17 + 5) % 500 + 1) for j in range(20)) for i in range(15)), 2),
            ("30 30\n" + "\n".join(" ".join(str((i * 31 + j * 29 + 1) % 2000 + 1) for j in range(30)) for i in range(30)), 2),
            ("50 40\n" + "\n".join(" ".join(str((i * 41 + j * 37 + 9) % 5000 + 1) for j in range(40)) for i in range(50)), 2),
            ("80 60\n" + "\n".join(" ".join(str((i * 53 + j * 19 + 7) % 8000 + 1) for j in range(60)) for i in range(80)), 2),
            ("100 100\n" + "\n".join(" ".join(str((i * 61 + j * 47 + 11) % 10000 + 1) for j in range(100)) for i in range(100)), 2),
            ("120 120\n" + "\n".join(" ".join(str((i * 13 + j * 89 + 3) % 10000 + 1) for j in range(120)) for i in range(120)), 2),
        ],
    },

    # 26. TU064
    {
        "id": "TU064",
        "title": "Tăng tối thiểu để biến dãy thành không giảm",
        "filename": "TANGDAYKHONGGIAM.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Để chuẩn bị đội hình đồng diễn thể dục cho lễ khai giảng tại Trường "
            "Tiểu học Hoàng Diệu, phường Cẩm Lệ, thầy thể dục xếp N bục gỗ thành "
            "một hàng ngang từ trái sang phải có độ cao lần lượt là a_1, a_2, "
            "..., a_N xăng-ti-mét. Muốn hàng bục trông đều đẹp theo bậc thang "
            "không giảm từ trái sang phải, thầy dùng các tấm ván mỏng dày đúng "
            "1 xăng-ti-mét để kê cao thêm cho bất kỳ chiếc bục nào cần thiết. "
            "Cần kê thêm ít nhất tổng cộng bao nhiêu tấm ván 1 xăng-ti-mét để "
            "chiều cao dãy bục trở thành không giảm?"
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Mỗi thao tác "
            "được chọn một phần tử bất kỳ và tăng giá trị của nó thêm 1 đơn vị. "
            "Tìm tổng số thao tác ít nhất để dãy trở thành không giảm "
            "(a_1 <= a_2 <= ... <= a_N)."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N. Dòng 2 chứa N số nguyên dương a_1, "
            "a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng số thao tác tăng tối thiểu.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5\n3 2 5 1 7",
                "explanation": (
                    "Đi từ trái sang phải: bục 1 giữ nguyên 3; bục 2 là 2 nhỏ hơn 3 "
                    "nên tăng thêm 1 thành 3; bục 3 là 5 giữ nguyên; bục 4 là 1 nhỏ "
                    "hơn 5 nên tăng thêm 4 thành 5; bục 5 là 7 giữ nguyên. Tổng số "
                    "thao tác tối thiểu là 1 + 4 = 5."
                ),
            },
            {
                "input": "4\n10 6 8 5",
                "explanation": (
                    "Bục 1 cao 10 nên mọi bục đứng sau đều phải đạt tối thiểu 10. "
                    "Cần tăng bục 2 thêm 4, bục 3 thêm 2 và bục 4 thêm 5 để được "
                    "dãy 10, 10, 10, 10. Tổng cộng tốn 4 + 2 + 5 = 11 thao tác."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng phần tử N và dãy số a.",
            "Khởi tạo mức cao hiện tại muc = a[0] và tổng số thao tác tong_tang = 0.",
            "Duyệt từ phần tử thứ hai đến cuối dãy: nếu a[i] < muc thì cần nâng a[i] lên đúng bằng muc (cộng muc - a[i] vào tong_tang); ngược lại cập nhật muc = a[i].",
            "In ra tong_tang trong thời gian O(N).",
        ],
        "solution": (
            "# Duyệt từ trái sang phải, luôn giữ mức lớn nhất tiền tố và bù phần thiếu\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "muc = a[0]\n"
            "tong_tang = 0\n"
            "for i in range(1, n):\n"
            "    if a[i] < muc:\n"
            "        tong_tang += muc - a[i]\n"
            "    else:\n"
            "        muc = a[i]\n"
            "print(tong_tang)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n3 2 5 1 7", 1),
            ("4\n10 6 8 5", 1),
            ("5\n1 2 3 4 5", 1),
            ("120\n" + " ".join(str((i * 197 + 41) % 9000 + 1) for i in range(120)), 1),
            ("300\n" + " ".join(str((i * 12347 + 53) % 1000000 + 1) for i in range(300)), 2),
            ("500\n" + " ".join(str(1000000000 - i * 1000) for i in range(500)), 2),
            ("800\n" + " ".join(str((i * 9876543 + 17) % 1000000000 + 1) for i in range(800)), 2),
            ("1000\n" + " ".join(str(1000000000 if i == 0 else 1) for i in range(1000)), 2),
            ("1200\n" + " ".join(str((i * 1234567 + 89) % 500000000 + 1) for i in range(1200)), 2),
            ("1500\n" + " ".join(str((i * 9999991 + 7) % 1000000000 + 1) for i in range(1500)), 2),
        ],
    },

    # 27. TU065
    {
        "id": "TU065",
        "title": "Mua nhiên liệu rẻ nhất qua N chặng đường",
        "filename": "MUAXANGRE.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuyến xe chở học sinh Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê "
            "đi tham quan phải qua N chặng đường dài d_1, d_2, ..., d_N ki-lô-mét. "
            "Đầu mỗi chặng thứ i có trạm nhiên liệu bán với giá p_i đồng mỗi "
            "ki-lô-mét chạy xe. Nhờ bình chứa dự phòng không giới hạn dung tích, "
            "bác tài có thể mua trữ sẵn ở các trạm giá rẻ cho những chặng sau. "
            "Tổng chi phí nhiên liệu ít nhất để đi trọn N chặng là bao nhiêu đồng?"
        ),
        "requirement": (
            "Cho số chặng N, dãy độ dài d_1..d_N và dãy đơn giá nhiên liệu "
            "p_1..p_N tại đầu mỗi chặng (bình chứa không giới hạn). Tính tổng "
            "chi phí nhỏ nhất để đi hết cả N chặng đường."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương d_1..d_N. "
            "Dòng 3 ghi N số nguyên dương p_1..p_N (các số cách nhau bởi dấu cách)."
        ),
        "outputDesc": "In ra một số nguyên là tổng chi phí nhiên liệu nhỏ nhất.",
        "constraints": "1 <= N <= 10^5; 1 <= d_i, p_i <= 10^7.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= d_i, p_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= d_i, p_i <= 10^7.",
        ],
        "examples": [
            {
                "input": "4\n3 5 2 4\n10 8 12 6",
                "explanation": (
                    "Chặng 1 dài 3 km mua giá 10 tốn 30; chặng 2 gặp giá rẻ hơn là 8 "
                    "nên mua cho chặng 2 (5 km) và trữ luôn cho chặng 3 (2 km) vì trạm "
                    "3 đắt hơn (12 > 8), tốn 7 * 8 = 56; chặng 4 có giá rẻ nhất 6 tốn "
                    "4 * 6 = 24. Tổng chi phí ít nhất bằng 30 + 56 + 24 = 110."
                ),
            },
            {
                "input": "3\n4 6 5\n5 9 7",
                "explanation": (
                    "Trạm đầu tiên bán giá 5 đồng/km là rẻ nhất trong cả ba trạm, do "
                    "bình chứa không giới hạn nên bác tài mua đủ cho cả 4 + 6 + 5 = 15 km "
                    "ngay từ đầu. Tổng chi phí tối ưu là 15 * 5 = 75 đồng."
                ),
            },
        ],
        "steps": [
            "Đọc số chặng N, danh sách chiều dài d và danh sách đơn giá p.",
            "Nhận xét rằng nhiên liệu cho chặng thứ i nên được mua tại trạm có giá rẻ nhất trong số các trạm từ đầu chặng 1 đến đầu chặng i.",
            "Khởi tạo gia_min = p[0] và tong_chi = 0; duyệt i từ 0 đến N - 1, cập nhật gia_min = min(gia_min, p[i]) rồi cộng gia_min * d[i] vào tong_chi.",
            "In ra tong_chi trong thời gian O(N).",
        ],
        "solution": (
            "# Tham lam O(N): mỗi chặng i trả theo đơn giá nhỏ nhất từng đi qua từ 0 đến i\n"
            "n = int(input())\n"
            "d = list(map(int, input().split()))\n"
            "p = list(map(int, input().split()))\n"
            "gia_min = p[0]\n"
            "tong_chi = 0\n"
            "for i in range(n):\n"
            "    if p[i] < gia_min:\n"
            "        gia_min = p[i]\n"
            "    tong_chi += gia_min * d[i]\n"
            "print(tong_chi)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "d = list(map(int, input().split()))\n"
            "p = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n3 5 2 4\n10 8 12 6", 1),
            ("3\n4 6 5\n5 9 7", 1),
            ("1\n100\n250", 1),
            (
                "80\n"
                + " ".join(str((i * 31 + 17) % 900 + 10) for i in range(80))
                + "\n"
                + " ".join(str((i * 53 + 97) % 900 + 50) for i in range(80)),
                1,
            ),
            (
                "250\n"
                + " ".join(str((i * 197 + 13) % 50000 + 100) for i in range(250))
                + "\n"
                + " ".join(str(50000 - i * 150 + (i % 7) * 500) for i in range(250)),
                2,
            ),
            (
                "500\n"
                + " ".join(str((i * 709 + 29) % 500000 + 1000) for i in range(500))
                + "\n"
                + " ".join(str((i * 1301 + 7) % 1000000 + 100) for i in range(500)),
                2,
            ),
            (
                "800\n"
                + " ".join(str(10000000) for i in range(800))
                + "\n"
                + " ".join(str(10000000 - i * 1000) for i in range(800)),
                2,
            ),
            (
                "1000\n"
                + " ".join(str((i * 4093 + 19) % 5000000 + 1) for i in range(1000))
                + "\n"
                + " ".join(str((i * 7919 + 3) % 8000000 + 1) for i in range(1000)),
                2,
            ),
            (
                "1200\n"
                + " ".join(str((i * 9973 + 41) % 10000000 + 1) for i in range(1200))
                + "\n"
                + " ".join(str(10000000 - i * 5000) for i in range(1200)),
                2,
            ),
            (
                "1500\n"
                + " ".join(str((i * 6551 + 73) % 10000000 + 1) for i in range(1500))
                + "\n"
                + " ".join(str((i * 104729 + 11) % 10000000 + 1) for i in range(1500)),
                2,
            ),
        ],
    },

    # 28. TU066
    {
        "id": "TU066",
        "title": "Tối đa lợi nhuận mua bán bánh qua nhiều ngày",
        "filename": "LOINHUANNHIEUNGAY.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong trò chơi mô phỏng kinh doanh nhí tại câu lạc bộ kỹ năng sống "
            "phường Liên Chiểu, bạn Quỳnh Chi được xem trước bảng giá mua bán "
            "một chiếc bánh đặc sản trong suốt N ngày liên tiếp là p_1, p_2, ..., "
            "p_N đồng. Luật chơi cho phép Quỳnh Chi thực hiện nhiều lần mua vào "
            "và bán ra trong N ngày, nhưng tại mỗi thời điểm chỉ được giữ tối đa "
            "đúng một chiếc bánh trong tay (phải bán chiếc đang giữ mới được mua "
            "chiếc mới). Nếu giao dịch khéo léo nhất, tổng số tiền lãi lớn nhất "
            "Quỳnh Chi thu về là bao nhiêu đồng?"
        ),
        "requirement": (
            "Cho dãy giá bánh trong N ngày p_1, p_2, ..., p_N. Tại mỗi thời điểm "
            "chỉ được giữ tối đa một chiếc bánh và có thể mua bán nhiều lần. Tìm "
            "tổng lợi nhuận lớn nhất có thể đạt được sau N ngày."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương p_1, "
            "p_2, ..., p_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là tổng lợi nhuận lớn nhất.",
        "constraints": "2 <= N <= 10^5; 1 <= p_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= p_i <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= p_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "6\n7 1 5 3 6 4",
                "explanation": (
                    "Mua ngày 2 giá 1 rồi bán ngày 3 giá 5 thu lãi 4 đồng. Tiếp tục "
                    "mua ngày 4 giá 3 rồi bán ngày 5 giá 6 thu thêm lãi 3 đồng. "
                    "Tổng lợi nhuận lớn nhất đạt 4 + 3 = 7 đồng."
                ),
            },
            {
                "input": "5\n2 4 9 6 10",
                "explanation": (
                    "Mua ngày 1 giá 2 và bán ngày 3 giá 9 lãi 7 đồng (tương đương "
                    "cộng hai nhịp tăng 4 - 2 = 2 và 9 - 4 = 5). Sau đó mua ngày 4 "
                    "giá 6 bán ngày 5 giá 10 lãi thêm 4 đồng, tổng lãi bằng 11 đồng."
                ),
            },
        ],
        "steps": [
            "Đọc số ngày N và danh sách giá bánh p gồm N phần tử.",
            "Nhận xét rằng bất kỳ đợt tăng giá liên tục nào từ đáy tới đỉnh cũng bằng tổng các chênh lệch tăng giữa hai ngày liên tiếp.",
            "Khởi tạo loi_nhuan = 0, duyệt i từ 1 đến N - 1: hễ thấy p[i] > p[i - 1] thì cộng p[i] - p[i - 1] vào loi_nhuan.",
            "In ra loi_nhuan trong thời gian O(N).",
        ],
        "solution": (
            "# Cộng mọi khoảng tăng dương giữa hai ngày liên tiếp để thu lợi nhuận tối đa O(N)\n"
            "n = int(input())\n"
            "p = list(map(int, input().split()))\n"
            "loi_nhuan = 0\n"
            "for i in range(1, n):\n"
            "    if p[i] > p[i - 1]:\n"
            "        loi_nhuan += p[i] - p[i - 1]\n"
            "print(loi_nhuan)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "p = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n7 1 5 3 6 4", 1),
            ("5\n2 4 9 6 10", 1),
            ("4\n10 8 5 2", 1),
            ("80\n" + " ".join(str((i * 73 + 29) % 900 + 10) for i in range(80)), 1),
            ("250\n" + " ".join(str((i * 1999 + 17) % 100000 + 1) for i in range(250)), 2),
            ("500\n" + " ".join(str((i * 50000 + 1) if i % 2 == 0 else (i * 50000 + 40000)) for i in range(500)), 2),
            ("800\n" + " ".join(str(1 if i % 2 == 0 else 1000000000) for i in range(800)), 2),
            ("1000\n" + " ".join(str(1000000000 - i * 10000) for i in range(1000)), 2),
            ("1200\n" + " ".join(str((i * 1234567 + 43) % 900000000 + 1) for i in range(1200)), 2),
            ("1500\n" + " ".join(str((i * 9876541 + 11) % 1000000000 + 1) for i in range(1500)), 2),
        ],
    },
]
