# -*- coding: utf-8 -*-
"""
Đợt 12c: 28 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Bổ sung đủ 7 bài mới cho mỗi dạng trong 4 dạng cuối:
- luoi-hinh (LH067..LH073)
- mo-phong  (MP067..MP073)
- thuc-te   (TT067..TT073)
- toi-uu    (TU067..TU073)
"""

PROBLEMS = [
    # ==================== NHÓM LUOI-HINH (7 BÀI) ====================

    # 1. LH067
    {
        "id": "LH067",
        "title": "Khoảng cách Manhattan và Chebyshev giữa hai ô tọa độ",
        "filename": "HAILOAIKC.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ bảy, câu lạc bộ rô-bốt tại Trung tâm Văn hóa phường Hải "
            "Châu tổ chức thực hành xe tự hành trên sân ô vuông có sẵn tọa độ "
            "nguyên. Hai chú rô-bốt cùng xuất phát từ trạm (x1, y1) để đi tới "
            "trạm (x2, y2). Xe thứ nhất chỉ đi ngang hoặc dọc từng ô nên quãng "
            "đường là khoảng cách Manhattan. Xe thứ hai có thể đi cả đường chéo "
            "nên số bước ít nhất bằng khoảng cách Chebyshev. Bạn Bảo Khang muốn "
            "tính cả hai khoảng cách này để so sánh hai chiếc xe."
        ),
        "requirement": (
            "Cho tọa độ nguyên không âm của hai điểm (x1, y1) và (x2, y2). "
            "Tính và in ra hai số: khoảng cách Manhattan |x1 - x2| + |y1 - y2| "
            "và khoảng cách Chebyshev max(|x1 - x2|, |y1 - y2|)."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên không âm x1, y1. Dòng 2 ghi hai số nguyên "
            "không âm x2, y2 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi dấu cách lần lượt "
            "là khoảng cách Manhattan và khoảng cách Chebyshev."
        ),
        "constraints": "0 <= x1, y1, x2, y2 <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 0 <= x1, y1, x2, y2 <= 100.",
            "Subtest 2 (60%): 0 <= x1, y1, x2, y2 <= 10^5.",
        ],
        "examples": [
            {
                "input": "2 3\n7 6",
                "explanation": (
                    "Độ lệch theo chiều ngang là |2 - 7| = 5 và độ lệch theo chiều "
                    "dọc là |3 - 6| = 3. Khoảng cách Manhattan bằng tổng 5 + 3 = 8, "
                    "còn khoảng cách Chebyshev là giá trị lớn hơn giữa 5 và 3 nên bằng 5."
                ),
            },
            {
                "input": "10 2\n4 10",
                "explanation": (
                    "Hai điểm lệch nhau |10 - 4| = 6 đơn vị theo trục hoành và "
                    "|2 - 10| = 8 đơn vị theo trục tung. Cộng hai độ lệch ta có "
                    "khoảng cách Manhattan bằng 14, còn khoảng cách Chebyshev đạt max(6, 8) = 8."
                ),
            },
        ],
        "steps": [
            "Đọc tọa độ điểm thứ nhất (x1, y1) ở dòng 1 và tọa độ điểm thứ hai (x2, y2) ở dòng 2.",
            "Tính hiệu tuyệt đối theo hai trục: dx = abs(x1 - x2) và dy = abs(y1 - y2).",
            "Tính khoảng cách Manhattan là dx + dy và khoảng cách Chebyshev là max(dx, dy), rồi in hai giá trị này cách nhau một dấu cách.",
        ],
        "solution": (
            "# Tính hiệu tuyệt đối theo từng trục rồi suy ra hai khoảng cách\n"
            "x1, y1 = map(int, input().split())\n"
            "x2, y2 = map(int, input().split())\n"
            "dx = abs(x1 - x2)\n"
            "dy = abs(y1 - y2)\n"
            "manhattan = dx + dy\n"
            "chebyshev = max(dx, dy)\n"
            "print(manhattan, chebyshev)"
        ),
        "starterCode": (
            "x1, y1 = map(int, input().split())\n"
            "x2, y2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3\n7 6", 1),
            ("10 2\n4 10", 1),
            ("15 15\n15 15", 1),
            ("0 99\n100 12", 1),
            ("120 450\n890 450", 2),
            ("5000 1234\n5000 9876", 2),
            ("0 0\n100000 100000", 2),
            ("99999 12345\n54321 88888", 2),
            ("100000 0\n0 100000", 2),
            ("43210 87654\n98765 12345", 2),
        ],
    },

    # 2. LH068
    {
        "id": "LH068",
        "title": "Kiểm tra ma trận vuông đối xứng qua đường chéo chính",
        "filename": "MATRANDOIXUNG.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong giờ câu lạc bộ toán vui tại Trường Tiểu học Huỳnh Ngọc Huệ, phường An "
            "Hải, cô giáo phát cho mỗi tổ một bảng vuông kích thước N hàng và N "
            "cột ghi đầy các mã số trang trí. Để tạo thành tấm thảm họa tiết cân "
            "đối tuyệt đẹp, mọi ô nằm ở hàng i cột j bắt buộc phải mang cùng "
            "một giá trị với ô đối xứng qua đường chéo chính ở hàng j cột i. "
            "Tổ trưởng Hoàng Nam vừa nhập bảng số vào máy tính và muốn kiểm tra "
            "thật nhanh xem tấm thảm của tổ mình có đạt chuẩn đối xứng hay chưa."
        ),
        "requirement": (
            "Cho ma trận vuông kích thước N x N gồm các số nguyên dương a_ij "
            "(đánh chỉ số hàng i và cột j từ 0 đến N - 1). Kiểm tra xem a[i][j] "
            "có bằng a[j][i] với mọi cặp chỉ số (i, j) hay không; in YES nếu "
            "đối xứng, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. N dòng tiếp theo, mỗi dòng ghi N số "
            "nguyên dương cách nhau bởi dấu cách mô tả một hàng của bảng vuông."
        ),
        "outputDesc": "In ra YES nếu bảng đối xứng qua đường chéo chính, ngược lại in NO.",
        "constraints": "2 <= N <= 200; 1 <= a_ij <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 2 <= N <= 200; 1 <= a_ij <= 10^5.",
        ],
        "examples": [
            {
                "input": "3\n1 5 9\n5 2 7\n9 7 4",
                "explanation": (
                    "So sánh từng cặp ô đối xứng qua đường chéo chính: a[0][1] = a[1][0] = 5, "
                    "a[0][2] = a[2][0] = 9 và a[1][2] = a[2][1] = 7. Toàn bộ các cặp "
                    "đều trùng khớp hoàn toàn nên bảng vuông đối xứng, in YES."
                ),
            },
            {
                "input": "3\n4 2 8\n2 6 3\n8 5 1",
                "explanation": (
                    "Tuy các cặp (0, 1) và (0, 2) khớp nhau nhưng tại hàng 1 cột 2 có "
                    "giá trị 3 trong khi hàng 2 cột 1 lại bằng 5. Chỉ cần một cặp lệch "
                    "nhau là bảng mất tính đối xứng nên câu trả lời là NO."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước N và lưu toàn bộ N hàng của bảng vuông vào danh sách hai chiều bang.",
            "Khởi tạo biến cờ doi_xung = True rồi duyệt hàng i từ 0 đến N - 1 và cột j từ i + 1 đến N - 1.",
            "Nếu phát hiện bang[i][j] != bang[j][i] thì gán doi_xung = False và dừng sớm vòng lặp.",
            "Cuối cùng kiểm tra biến doi_xung để in ra YES hoặc NO.",
        ],
        "solution": (
            "# Duyệt phần tam giác trên đường chéo chính để đối chiếu từng cặp đối xứng\n"
            "n = int(input())\n"
            "bang = []\n"
            "for i in range(n):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "doi_xung = True\n"
            "for i in range(n):\n"
            "    for j in range(i + 1, n):\n"
            "        if bang[i][j] != bang[j][i]:\n"
            "            doi_xung = False\n"
            "            break\n"
            "    if not doi_xung:\n"
            "        break\n"
            "if doi_xung:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "bang = []\n"
            "for i in range(n):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n1 5 9\n5 2 7\n9 7 4", 1),
            ("3\n4 2 8\n2 6 3\n8 5 1", 1),
            ("2\n7 3\n3 9", 1),
            (
                "8\n"
                + "\n".join(
                    " ".join(str(((i + j) * 7 + min(i, j) * 3) % 90 + 1) for j in range(8))
                    for i in range(8)
                ),
                1,
            ),
            (
                "25\n"
                + "\n".join(
                    " ".join(str(((i * j) + (i + j) * 19 + 5) % 50000 + 1) for j in range(25))
                    for i in range(25)
                ),
                2,
            ),
            (
                "40\n"
                + "\n".join(
                    " ".join(
                        str(99999 if (i == 38 and j == 39) else ((i + j) * 31 + i * j) % 80000 + 1)
                        for j in range(40)
                    )
                    for i in range(40)
                ),
                2,
            ),
            (
                "60\n"
                + "\n".join(
                    " ".join(str((abs(i - j) * 101 + (i + j) * 17 + 9) % 90000 + 1) for j in range(60))
                    for i in range(60)
                ),
                2,
            ),
            (
                "80\n"
                + "\n".join(
                    " ".join(
                        str(12345 if (i == 0 and j == 79) else ((i * j + i + j) * 13) % 100000 + 1)
                        for j in range(80)
                    )
                    for i in range(80)
                ),
                2,
            ),
            (
                "100\n"
                + "\n".join(
                    " ".join(str((max(i, j) * 37 + min(i, j) * 53 + 11) % 100000 + 1) for j in range(100))
                    for i in range(100)
                ),
                2,
            ),
            (
                "120\n"
                + "\n".join(
                    " ".join(
                        str(77777 if (i == 118 and j == 119) else (min(i, j) * 97 + max(i, j) * 41 + 1) % 100000 + 1)
                        for j in range(120)
                    )
                    for i in range(120)
                ),
                2,
            ),
        ],
    },

    # 3. LH069
    {
        "id": "LH069",
        "title": "Đếm số ô đỉnh cao trên bản đồ độ cao lưới",
        "filename": "ODINHLUOI.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong chuyến dã ngoại tìm hiểu đồi núi gần xã Bà Nà, nhóm học sinh "
            "Trường Tiểu học Huỳnh Ngọc Huệ lập một bản đồ chia thành M hàng và "
            "N cột ô vuông. Mỗi ô ghi độ cao trung bình tính bằng mét của khu "
            "vực đó. Một ô được gọi là đỉnh cao khi độ cao của nó lớn hơn hẳn "
            "tất cả các ô kề chung cạnh xung quanh (2, 3 hoặc 4 ô tùy vị trí "
            "góc, viền hay bên trong). Bạn Gia Bảo thắc mắc trên toàn bản đồ có "
            "tất cả bao nhiêu ô đỉnh cao?"
        ),
        "requirement": (
            "Cho bảng số kích thước M x N gồm các số nguyên dương a_ij. Đếm số "
            "lượng ô có giá trị lớn hơn chặt tất cả các ô kề cạnh với nó "
            "(trên, dưới, trái, phải nếu tồn tại trong bảng)."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N. M dòng tiếp theo, mỗi dòng "
            "ghi N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là số lượng ô đỉnh cao trên bảng.",
        "constraints": "2 <= M, N <= 200; 1 <= a_ij <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 10; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 2 <= M, N <= 200; 1 <= a_ij <= 10^5.",
        ],
        "examples": [
            {
                "input": "3 3\n9 4 5\n3 8 6\n7 2 10",
                "explanation": (
                    "Ô góc (1, 1) mang giá trị 9 lớn hơn cả hai ô kề là 4 và 3 nên là "
                    "đỉnh cao. Ô chính giữa (2, 2) bằng 8 lớn hơn cả bốn ô kề 4, 3, 6, 2; "
                    "ô góc (3, 1) bằng 7 lớn hơn 3 và 2; ô góc (3, 3) bằng 10 lớn hơn 6 "
                    "và 2. Tổng cộng bảng có 4 ô đỉnh cao."
                ),
            },
            {
                "input": "2 3\n5 5 2\n4 9 3",
                "explanation": (
                    "Hai ô giá trị 5 nằm kề cạnh nhau nên không ô nào lớn hơn chặt ô "
                    "còn lại. Duy nhất ô ở hàng 2 cột 2 có giá trị 9 lớn hơn hẳn ba ô "
                    "kề là 5, 4 và 3, do đó toàn bảng chỉ có 1 ô đỉnh cao."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước M, N và lưu bảng số gồm M hàng vào danh sách hai chiều a.",
            "Khởi tạo dem = 0 rồi duyệt lần lượt từng ô (i, j) với 0 <= i < M và 0 <= j < N.",
            "Đặt cờ la_dinh = True và lần lượt kiểm tra tối đa 4 ô kề hợp lệ (trên, dưới, trái, phải); nếu tồn tại ô kề lớn hơn hoặc bằng a[i][j] thì đặt la_dinh = False.",
            "Sau khi kiểm tra các hướng kề, nếu la_dinh vẫn đúng thì tăng dem thêm 1, cuối cùng in dem.",
        ],
        "solution": (
            "# Kiểm tra từng ô so với các ô kề cạnh hợp lệ (trên, dưới, trái, phải)\n"
            "m, n = map(int, input().split())\n"
            "a = []\n"
            "for i in range(m):\n"
            "    a.append(list(map(int, input().split())))\n"
            "dem = 0\n"
            "for i in range(m):\n"
            "    for j in range(n):\n"
            "        v = a[i][j]\n"
            "        la_dinh = True\n"
            "        if i > 0 and a[i - 1][j] >= v:\n"
            "            la_dinh = False\n"
            "        if la_dinh and i + 1 < m and a[i + 1][j] >= v:\n"
            "            la_dinh = False\n"
            "        if la_dinh and j > 0 and a[i][j - 1] >= v:\n"
            "            la_dinh = False\n"
            "        if la_dinh and j + 1 < n and a[i][j + 1] >= v:\n"
            "            la_dinh = False\n"
            "        if la_dinh:\n"
            "            dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "a = []\n"
            "for i in range(m):\n"
            "    a.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 3\n9 4 5\n3 8 6\n7 2 10", 1),
            ("2 3\n5 5 2\n4 9 3", 1),
            ("3 3\n7 7 7\n7 7 7\n7 7 7", 1),
            (
                "8 9\n"
                + "\n".join(
                    " ".join(str((i * 17 + j * 29 + i * j * 3) % 95 + 1) for j in range(9))
                    for i in range(8)
                ),
                1,
            ),
            (
                "20 25\n"
                + "\n".join(
                    " ".join(str(500 if (i + j) % 2 == 0 else 100) for j in range(25))
                    for i in range(20)
                ),
                2,
            ),
            (
                "40 40\n"
                + "\n".join(
                    " ".join(str((i * 73 + j * 131 + i * j * 7) % 10000 + 1) for j in range(40))
                    for i in range(40)
                ),
                2,
            ),
            (
                "60 70\n"
                + "\n".join(
                    " ".join(str((i * 997 + j * 613 + (i ^ j) * 19) % 50000 + 1) for j in range(70))
                    for i in range(60)
                ),
                2,
            ),
            (
                "80 80\n"
                + "\n".join(
                    " ".join(str((i * 100 + j + 1)) for j in range(80))
                    for i in range(80)
                ),
                2,
            ),
            (
                "100 90\n"
                + "\n".join(
                    " ".join(str((i * 1237 + j * 2341 + i * j * 11) % 99999 + 1) for j in range(90))
                    for i in range(100)
                ),
                2,
            ),
            (
                "120 120\n"
                + "\n".join(
                    " ".join(str((i * 4093 + j * 7919 + (i + 3) * (j + 5)) % 100000 + 1) for j in range(120))
                    for i in range(120)
                ),
                2,
            ),
        ],
    },

    # 4. LH070
    {
        "id": "LH070",
        "title": "Truy vấn tổng hình chữ nhật bằng mảng cộng dồn 2D",
        "filename": "TRUYVANHCN2D.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Khu vườn ươm cây giống của hợp tác xã nông nghiệp ở xã Hòa Tiến "
            "được chia thành lưới chữ nhật gồm M hàng và N cột luống đất, đánh "
            "số từ 1. Mỗi luống ghi rõ số lượng cây con đang phát triển khỏe "
            "mạnh. Trong buổi tổng kết cuối tuần, cô kỹ thuật viên liên tục đưa "
            "ra Q yêu cầu kiểm kê tổng số cây nằm trọn trong từng khu vực hình "
            "chữ nhật xác định bởi góc trên trái (r1, c1) và góc dưới phải "
            "(r2, c2). Bạn Nhật Minh cần tính nhanh kết quả cho cả Q khu vực "
            "trên mà không phải đếm lặp từng luống."
        ),
        "requirement": (
            "Cho bảng số kích thước M x N (đánh chỉ số từ 1) và Q truy vấn, "
            "mỗi truy vấn gồm bốn số r1, c1, r2, c2 (1 <= r1 <= r2 <= M; "
            "1 <= c1 <= c2 <= N). Tính tổng các phần tử thuộc hình chữ nhật con "
            "từ hàng r1 đến r2 và từ cột c1 đến c2 cho từng truy vấn."
        ),
        "inputDesc": (
            "Dòng 1 ghi ba số nguyên dương M, N, Q. M dòng tiếp theo, mỗi dòng "
            "ghi N số nguyên dương a_ij. Q dòng cuối cùng, mỗi dòng ghi bốn số "
            "nguyên dương r1, c1, r2, c2 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Gồm Q dòng, dòng thứ k in một số nguyên là tổng các ô trong hình "
            "chữ nhật của truy vấn thứ k."
        ),
        "constraints": "2 <= M, N <= 200; 2 <= Q <= 10^4; 1 <= a_ij <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 10; 2 <= Q <= 10; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 2 <= M, N <= 200; 2 <= Q <= 10^4; 1 <= a_ij <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 3 2\n1 2 3\n4 5 6\n7 8 9\n1 1 2 2\n2 2 3 3",
                "explanation": (
                    "Truy vấn 1 lấy bốn ô góc trên trái gồm 1, 2, 4 và 5 nên có tổng "
                    "bằng 1 + 2 + 4 + 5 = 12. Truy vấn 2 lấy bốn ô góc dưới phải gồm "
                    "5, 6, 8 và 9 cho tổng bằng 5 + 6 + 8 + 9 = 28."
                ),
            },
            {
                "input": "2 4 3\n3 1 4 2\n6 5 2 8\n1 2 2 3\n1 1 1 4\n2 4 2 4",
                "explanation": (
                    "Hình chữ nhật từ hàng 1 đến 2, cột 2 đến 3 chứa các số 1, 4, 5, 2 "
                    "có tổng là 12. Toàn bộ hàng 1 cộng lại bằng 3 + 1 + 4 + 2 = 10, "
                    "còn riêng ô đơn lẻ ở hàng 2 cột 4 có giá trị đúng bằng 8."
                ),
            },
        ],
        "steps": [
            "Đọc M, N, Q và khởi tạo bảng tổng tiền tố hai chiều ps kích thước (M + 1) x (N + 1) ban đầu toàn số 0.",
            "Khi đọc từng hàng i (từ 1 đến M) và cột j (từ 1 đến N), tính ps[i][j] = ps[i - 1][j] + ps[i][j - 1] - ps[i - 1][j - 1] + hang[j - 1].",
            "Với mỗi truy vấn (r1, c1, r2, c2), áp dụng công thức bao hàm loại trừ: tong = ps[r2][c2] - ps[r1 - 1][c2] - ps[r2][c1 - 1] + ps[r1 - 1][c1 - 1] trong O(1).",
            "Gom các kết quả lại và in mỗi truy vấn trên một dòng riêng.",
        ],
        "solution": (
            "# Dựng bảng tổng tiền tố 2D O(M*N) rồi trả lời mỗi truy vấn trong O(1)\n"
            "m, n, q = map(int, input().split())\n"
            "ps = []\n"
            "for i in range(m + 1):\n"
            "    ps.append([0] * (n + 1))\n"
            "for i in range(1, m + 1):\n"
            "    hang = list(map(int, input().split()))\n"
            "    tong_hang = 0\n"
            "    for j in range(1, n + 1):\n"
            "        tong_hang += hang[j - 1]\n"
            "        ps[i][j] = ps[i - 1][j] + tong_hang\n"
            "ket_qua = []\n"
            "for k in range(q):\n"
            "    r1, c1, r2, c2 = map(int, input().split())\n"
            "    ans = ps[r2][c2] - ps[r1 - 1][c2] - ps[r2][c1 - 1] + ps[r1 - 1][c1 - 1]\n"
            "    ket_qua.append(str(ans))\n"
            "print('\\n'.join(ket_qua))"
        ),
        "starterCode": (
            "m, n, q = map(int, input().split())\n"
            "bang = []\n"
            "for i in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 3 2\n1 2 3\n4 5 6\n7 8 9\n1 1 2 2\n2 2 3 3", 1),
            ("2 4 3\n3 1 4 2\n6 5 2 8\n1 2 2 3\n1 1 1 4\n2 4 2 4", 1),
            ("4 4 4\n2 2 2 2\n2 2 2 2\n2 2 2 2\n2 2 2 2\n1 1 4 4\n2 2 3 3\n1 1 1 1\n3 1 4 4", 1),
            (
                "8 8 6\n"
                + "\n".join(
                    " ".join(str((i * 11 + j * 7 + 3) % 90 + 1) for j in range(8))
                    for i in range(8)
                )
                + "\n1 1 8 8\n2 3 6 7\n1 4 4 8\n5 1 8 4\n3 3 3 3\n2 2 7 7",
                1,
            ),
            (
                "25 30 40\n"
                + "\n".join(
                    " ".join(str((i * 23 + j * 41 + 5) % 500 + 1) for j in range(30))
                    for i in range(25)
                )
                + "\n"
                + "\n".join(
                    f"{(k * 3) % 12 + 1} {(k * 5) % 14 + 1} {25 - (k % 10)} {30 - (k % 12)}"
                    for k in range(40)
                ),
                2,
            ),
            (
                "40 40 80\n"
                + "\n".join(
                    " ".join(str((i * 53 + j * 29 + 7) % 2000 + 1) for j in range(40))
                    for i in range(40)
                )
                + "\n"
                + "\n".join(
                    f"{(k * 7) % 18 + 1} {(k * 11) % 18 + 1} {40 - (k * 3) % 18} {40 - (k * 5) % 18}"
                    for k in range(80)
                ),
                2,
            ),
            (
                "60 50 120\n"
                + "\n".join(
                    " ".join(str((i * 71 + j * 97 + 13) % 5000 + 1) for j in range(50))
                    for i in range(60)
                )
                + "\n"
                + "\n".join(
                    f"{(k * 5) % 25 + 1} {(k * 7) % 20 + 1} {60 - (k * 3) % 25} {50 - (k * 4) % 20}"
                    for k in range(120)
                ),
                2,
            ),
            (
                "80 80 180\n"
                + "\n".join(
                    " ".join(str((i * 101 + j * 137 + 17) % 8000 + 1) for j in range(80))
                    for i in range(80)
                )
                + "\n"
                + "\n".join(
                    f"{(k * 9) % 35 + 1} {(k * 13) % 35 + 1} {80 - (k * 5) % 35} {80 - (k * 7) % 35}"
                    for k in range(180)
                ),
                2,
            ),
            (
                "100 100 240\n"
                + "\n".join(
                    " ".join(str((i * 193 + j * 257 + 19) % 10000 + 1) for j in range(100))
                    for i in range(100)
                )
                + "\n"
                + "\n".join(
                    f"{(k * 11) % 45 + 1} {(k * 17) % 45 + 1} {100 - (k * 7) % 45} {100 - (k * 9) % 45}"
                    for k in range(240)
                ),
                2,
            ),
            (
                "120 100 300\n"
                + "\n".join(
                    " ".join(str(10000) for j in range(100))
                    for i in range(120)
                )
                + "\n"
                + "\n".join(
                    f"{(k * 13) % 55 + 1} {(k * 19) % 45 + 1} {120 - (k * 11) % 55} {100 - (k * 7) % 45}"
                    for k in range(300)
                ),
                2,
            ),
        ],
    },

    # 5. LH071
    {
        "id": "LH071",
        "title": "Tìm khung chữ nhật nhỏ nhất bao trọn mọi ô số 1",
        "filename": "KHUNGBAOO1.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại phòng trưng bày khoa học Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Thanh Khê, màn hình đèn LED gồm M hàng và N cột đang chiếu một "
            "biểu tượng số hóa. Mỗi ô trên màn hình ghi ký tự '1' nếu đèn đang "
            "bật sáng và ký tự '0' nếu đèn tắt. Để cắt gọn biểu tượng làm ảnh "
            "bìa cho tập san lớp mà không làm mất bất kỳ bóng đèn sáng nào, bạn "
            "Khánh Vy cần xác định khung hình chữ nhật nhỏ nhất song song các "
            "cạnh màn hình bao trọn toàn bộ các ô '1'. Tọa độ hai góc đối diện "
            "của khung đó là bao nhiêu?"
        ),
        "requirement": (
            "Cho lưới ký tự kích thước M x N chỉ gồm '0' và '1' (đánh số hàng "
            "từ 1 đến M, cột từ 1 đến N, đảm bảo có ít nhất một ô '1'). Tìm "
            "hình chữ nhật nhỏ nhất song song các trục chứa tất cả ô '1' và in "
            "ra bốn số r_min, c_min, r_max, c_max."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N. M dòng tiếp theo, mỗi dòng "
            "là một xâu độ dài đúng N chỉ chứa các ký tự '0' và '1'."
        ),
        "outputDesc": (
            "In ra bốn số nguyên dương r_min, c_min, r_max, c_max cách nhau bởi "
            "dấu cách lần lượt là hàng trên cùng, cột trái nhất, hàng dưới cùng "
            "và cột phải nhất của khung bao."
        ),
        "constraints": "2 <= M, N <= 200; lưới có ít nhất một ký tự '1'.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 10.",
            "Subtest 2 (60%): 2 <= M, N <= 200.",
        ],
        "examples": [
            {
                "input": "4 5\n00000\n01010\n00100\n00000",
                "explanation": (
                    "Các ô chứa ký tự '1' xuất hiện tại vị trí (2, 2), (2, 4) và (3, 3). "
                    "Hàng nhỏ nhất là 2, hàng lớn nhất là 3, cột nhỏ nhất là 2 và cột "
                    "lớn nhất là 4 nên khung bao gọn nhất là 2 2 3 4."
                ),
            },
            {
                "input": "3 4\n0010\n0000\n0001",
                "explanation": (
                    "Lưới chỉ có hai ô mang ký tự '1' nằm ở (1, 3) và (3, 4). Khung "
                    "chữ nhật bao trọn hai ô này kéo dài từ hàng 1 tới hàng 3 và từ "
                    "cột 3 tới cột 4, tức bốn tọa độ 1 3 3 4."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước M, N và khởi tạo bốn biên r_min = M + 1, c_min = N + 1, r_max = 0, c_max = 0.",
            "Duyệt từng hàng r từ 1 đến M, đọc xâu ký tự s độ dài N của hàng đó.",
            "Với mỗi vị trí cột c từ 1 đến N, nếu s[c - 1] == '1' thì cập nhật r_min, c_min nhỏ nhất và r_max, c_max lớn nhất.",
            "Sau khi quét hết toàn bộ lưới, in ra bốn số r_min, c_min, r_max, c_max trên một dòng.",
        ],
        "solution": (
            "# Quét toàn bộ lưới để tìm chỉ số hàng, cột nhỏ nhất và lớn nhất có ký tự '1'\n"
            "m, n = map(int, input().split())\n"
            "r_min = m + 1\n"
            "c_min = n + 1\n"
            "r_max = 0\n"
            "c_max = 0\n"
            "for r in range(1, m + 1):\n"
            "    s = input().strip()\n"
            "    for c in range(1, n + 1):\n"
            "        if s[c - 1] == '1':\n"
            "            if r < r_min:\n"
            "                r_min = r\n"
            "            if r > r_max:\n"
            "                r_max = r\n"
            "            if c < c_min:\n"
            "                c_min = c\n"
            "            if c > c_max:\n"
            "                c_max = c\n"
            "print(r_min, c_min, r_max, c_max)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "luoi = []\n"
            "for i in range(m):\n"
            "    luoi.append(input().strip())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 5\n00000\n01010\n00100\n00000", 1),
            ("3 4\n0010\n0000\n0001", 1),
            ("3 3\n000\n010\n000", 1),
            ("6 7\n1000000\n0000000\n0001000\n0000000\n0000000\n0000001", 1),
            (
                "30 30\n"
                + "\n".join(
                    "".join("1" if (5 <= i <= 22 and 7 <= j <= 24 and (i + j) % 5 == 0) else "0" for j in range(30))
                    for i in range(30)
                ),
                2,
            ),
            (
                "50 60\n"
                + "\n".join(
                    "".join("1" if (i == 24 and j == 35) else "0" for j in range(60))
                    for i in range(50)
                ),
                2,
            ),
            (
                "80 80\n"
                + "\n".join(
                    "".join("1" if (i in (10, 65) and j in (12, 71)) else "0" for j in range(80))
                    for i in range(80)
                ),
                2,
            ),
            (
                "100 100\n"
                + "\n".join(
                    "".join("1" if (i == j and 15 <= i <= 84) else "0" for j in range(100))
                    for i in range(100)
                ),
                2,
            ),
            (
                "120 110\n"
                + "\n".join("1" * 110 for i in range(120)),
                2,
            ),
            (
                "150 150\n"
                + "\n".join(
                    "".join("1" if (i == 3 and j == 148) or (i == 146 and j == 2) else "0" for j in range(150))
                    for i in range(150)
                ),
                2,
            ),
        ],
    },

    # 6. LH072
    {
        "id": "LH072",
        "title": "Tính tổng số ô được sơn khi tô kín hàng và cột",
        "filename": "TOHANGCOT.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sân chơi thể chất của nhà thiếu nhi phường Cẩm Lệ được lát gạch "
            "thành một bảng chữ nhật khổng lồ gồm M hàng ngang và N cột dọc. "
            "Để trang trí cho lễ hội mùa hè, đội mỹ thuật dùng máy lăn sơn tô "
            "kín màu vàng toàn bộ R hàng ngang khác nhau, sau đó tiếp tục sơn "
            "kín toàn bộ C cột dọc khác nhau. Những ô nằm ở giao điểm giữa hàng "
            "được sơn và cột được sơn bị quét đè hai lượt nhưng vẫn chỉ tính là "
            "một ô đã sơn. Tổng cộng có bao nhiêu ô gạch trên sân đã có màu sơn?"
        ),
        "requirement": (
            "Trên lưới chữ nhật kích thước M x N, người ta tô kín R hàng phân "
            "biệt và C cột phân biệt. Tính tổng số ô khác nhau đã được tô màu "
            "trên lưới."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi bốn số nguyên M, N, R, C cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là tổng số ô đã được sơn màu.",
        "constraints": "1 <= M, N <= 10^9; 0 <= R <= M; 0 <= C <= N.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 1000; 0 <= R <= M; 0 <= C <= N.",
            "Subtest 2 (60%): 1 <= M, N <= 10^9; 0 <= R <= M; 0 <= C <= N.",
        ],
        "examples": [
            {
                "input": "4 5 1 2",
                "explanation": (
                    "Tô 1 hàng ngang có 1 x 5 = 5 ô và tô 2 cột dọc có 2 x 4 = 8 ô. "
                    "Phần giao giữa 1 hàng và 2 cột gồm đúng 1 x 2 = 2 ô bị tính trùng "
                    "hai lần nên số ô thực sự được sơn là 5 + 8 - 2 = 11 ô."
                ),
            },
            {
                "input": "6 6 2 3",
                "explanation": (
                    "Hai hàng ngang phủ 2 x 6 = 12 ô và ba cột dọc phủ 3 x 6 = 18 ô. "
                    "Trừ đi 2 x 3 = 6 ô giao nhau giữa các hàng và cột đã tô, tổng số "
                    "ô mang màu sơn bằng 12 + 18 - 6 = 24."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên M, N, R, C trên cùng một dòng.",
            "Sơn kín R hàng đầu tiên phủ được R * N ô. Trên phần còn lại gồm M - R hàng chưa sơn, mỗi cột trong C cột được sơn sẽ bổ sung thêm đúng M - R ô mới.",
            "Cộng hai phần lại: da_to = R * N + C * (M - R) (tương đương công thức bù trừ R * N + C * M - R * C) rồi in kết quả trong O(1).",
        ],
        "solution": (
            "# Tính số ô từ R hàng trước rồi cộng thêm phần ô mới trên C cột (O(1))\n"
            "m, n, r, c = map(int, input().split())\n"
            "tu_hang = r * n\n"
            "tu_cot_moi = c * (m - r)\n"
            "print(tu_hang + tu_cot_moi)"
        ),
        "starterCode": (
            "m, n, r, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 5 1 2", 1),
            ("6 6 2 3", 1),
            ("10 20 0 0", 1),
            ("500 800 123 456", 1),
            ("10000 20000 10000 0", 2),
            ("100000 100000 1 1", 2),
            ("500000000 300000000 123456789 98765432", 2),
            ("1000000000 1000000000 500000000 400000000", 2),
            ("1000000000 1000000000 1000000000 1000000000", 2),
            ("999999999 888888888 777777777 666666666", 2),
        ],
    },

    # 7. LH073
    {
        "id": "LH073",
        "title": "Diện tích mảnh vườn lớn nhất với chu vi và cạnh giới hạn",
        "filename": "HCNCHUVIGIOIHAN.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Bác nông dân ở xã Hòa Vang chuẩn bị một cuộn lưới rào dài tối đa P "
            "mét để quây thành một mảnh vườn trồng hoa hình chữ nhật có chiều "
            "dài và chiều rộng đều là số nguyên dương mét. Do địa thế khu đất bị "
            "giới hạn bởi con mương xung quanh, mỗi cạnh của mảnh vườn không thể "
            "dài quá K mét. Chu vi hình chữ nhật không được vượt quá chiều dài P "
            "của cuộn lưới. Diện tích lớn nhất mà mảnh vườn hoa này có thể đạt "
            "được là bao nhiêu mét vuông?"
        ),
        "requirement": (
            "Cho hai số nguyên dương P và K. Tìm hai số nguyên dương a, b thỏa "
            "mãn 1 <= a, b <= K và 2 * (a + b) <= P sao cho diện tích a * b đạt "
            "giá trị lớn nhất có thể."
        ),
        "inputDesc": "Một dòng duy nhất ghi hai số nguyên dương P và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên dương duy nhất là diện tích lớn nhất tìm được.",
        "constraints": "4 <= P <= 10^9; 1 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 4 <= P <= 1000; 1 <= K <= 1000.",
            "Subtest 2 (60%): 4 <= P <= 10^9; 1 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "14 5",
                "explanation": (
                    "Nửa chu vi tối đa là 14 // 2 = 7 mét, nhỏ hơn giới hạn 2 x 5 = 10. "
                    "Để tích hai cạnh lớn nhất khi tổng bằng 7, ta chọn hai cạnh gần "
                    "nhau nhất là 3 mét và 4 mét (đều không vượt quá 5), cho diện tích 12."
                ),
            },
            {
                "input": "25 4",
                "explanation": (
                    "Cuộn lưới cho phép nửa chu vi tới 25 // 2 = 12 mét, nhưng mỗi cạnh "
                    "chỉ được dài tối đa 4 mét nên tổng hai cạnh không thể vượt 8 mét. "
                    "Chọn mảnh vườn hình vuông 4 x 4 đạt diện tích lớn nhất bằng 16."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương P và K, rồi tính nửa chu vi tối đa s = P // 2.",
            "Nếu s >= 2 * K thì cả hai cạnh đều có thể đạt mức tối đa K, diện tích lớn nhất là K * K.",
            "Ngược lại khi s < 2 * K, để tích a * b cực đại ta chia đều tổng s thành a = s // 2 và b = s - a (cả hai đều đảm bảo không quá K), rồi in a * b.",
        ],
        "solution": (
            "# Chia đều tổng hai cạnh tối đa min(P // 2, 2 * K) để diện tích cực đại O(1)\n"
            "p, k = map(int, input().split())\n"
            "s = p // 2\n"
            "if s >= 2 * k:\n"
            "    dien_tich = k * k\n"
            "else:\n"
            "    a = s // 2\n"
            "    b = s - a\n"
            "    dien_tich = a * b\n"
            "print(dien_tich)"
        ),
        "starterCode": (
            "p, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("14 5", 1),
            ("25 4", 1),
            ("4 1", 1),
            ("999 300", 1),
            ("10000 2000", 2),
            ("123456 50000", 2),
            ("1000000000 1000000000", 2),
            ("1000000000 200000000", 2),
            ("999999999 500000000", 2),
            ("999999997 249999999", 2),
        ],
    },

    # ==================== NHÓM MO-PHONG (7 BÀI) ====================

    # 8. MP067
    {
        "id": "MP067",
        "title": "Đếm thời gian chiếu sáng của đèn pin hai chế độ",
        "filename": "DENPIN2CHEDO.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Buổi tối cắm trại cùng lớp bên bờ biển phường Sơn Trà, bạn Minh "
            "Triết mang theo một chiếc đèn pin sạc tích trữ sẵn E đơn vị năng "
            "lượng. Đèn có hai chế độ chiếu sáng: chế độ 1 (ánh sáng dịu) tiêu "
            "hao P1 đơn vị mỗi phút, còn chế độ 2 (ánh sáng mạnh) tiêu hao P2 "
            "đơn vị mỗi phút. Minh Triết lập sẵn lịch bật đèn cho N phút liên "
            "tiếp. Tới phút nào nếu pin còn đủ thì đèn sáng hết phút đó và trừ "
            "pin, ngược lại đèn tắt hẳn luôn không chạy các phút sau. Đèn sáng "
            "được bao nhiêu phút?"
        ),
        "requirement": (
            "Cho năng lượng ban đầu E, mức tiêu hao P1, P2 của hai chế độ và "
            "dãy N phút dự kiến (mỗi phần tử là 1 hoặc 2). Mô phỏng quá trình "
            "sử dụng cho đến khi hết lịch hoặc không đủ pin cho phút hiện tại, "
            "rồi đếm tổng số phút đèn chiếu sáng được."
        ),
        "inputDesc": (
            "Dòng 1 ghi bốn số nguyên dương N, E, P1, P2. Dòng 2 ghi N số nguyên "
            "chỉ nhận giá trị 1 hoặc 2, cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là tổng số phút đèn pin sáng được.",
        "constraints": "1 <= N <= 10^4; 1 <= E <= 10^6; 1 <= P1, P2 <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= E <= 1000; 1 <= P1, P2 <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= E <= 10^6; 1 <= P1, P2 <= 10^4.",
        ],
        "examples": [
            {
                "input": "5 10 2 5\n1 2 1 2 1",
                "explanation": (
                    "Pin ban đầu có 10 đơn vị. Sau ba phút đầu ở các chế độ 1, 2, 1, "
                    "năng lượng lần lượt giảm còn 8, 3 và 1 đơn vị. Tới phút thứ tư "
                    "cần 5 đơn vị nhưng pin chỉ còn 1 nên đèn tắt ngay, sáng được 3 phút."
                ),
            },
            {
                "input": "4 15 3 4\n2 1 2 2",
                "explanation": (
                    "Bốn phút trong lịch lần lượt dùng 4, 3, 4 và 4 đơn vị năng lượng. "
                    "Lượng pin còn lại sau từng phút là 11, 8, 4 và 0 đơn vị nên đèn "
                    "chiếu sáng trọn vẹn cả 4 phút."
                ),
            },
        ],
        "steps": [
            "Đọc N, E, P1, P2 ở dòng đầu và danh sách N chế độ bật đèn ở dòng thứ hai.",
            "Khởi tạo biến đếm so_phut = 0 để ghi nhận số phút đèn sáng.",
            "Duyệt lần lượt từng chế độ che_do trong danh sách: xác định mức tiêu hao ton = P1 nếu che_do == 1, ngược lại ton = P2.",
            "Nếu E >= ton thì trừ E đi ton và tăng so_phut thêm 1; ngược lại dừng ngay vòng lặp bằng break rồi in so_phut.",
        ],
        "solution": (
            "# Mô phỏng tiêu thụ pin từng phút, dừng ngay khi năng lượng không đủ\n"
            "n, e, p1, p2 = map(int, input().split())\n"
            "lich = list(map(int, input().split()))\n"
            "so_phut = 0\n"
            "for che_do in lich:\n"
            "    if che_do == 1:\n"
            "        ton = p1\n"
            "    else:\n"
            "        ton = p2\n"
            "    if e >= ton:\n"
            "        e -= ton\n"
            "        so_phut += 1\n"
            "    else:\n"
            "        break\n"
            "print(so_phut)"
        ),
        "starterCode": (
            "n, e, p1, p2 = map(int, input().split())\n"
            "lich = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 10 2 5\n1 2 1 2 1", 1),
            ("4 15 3 4\n2 1 2 2", 1),
            ("3 4 5 8\n1 2 1", 1),
            ("40 250 5 12\n" + " ".join(str(1 if i % 3 != 0 else 2) for i in range(40)), 1),
            ("200 10000 35 80\n" + " ".join(str(1 if i % 2 == 0 else 2) for i in range(200)), 2),
            ("500 1000000 100 500\n" + " ".join(str(2 if i % 4 == 0 else 1) for i in range(500)), 2),
            ("800 250000 400 900\n" + " ".join(str(1 if (i * 7) % 5 < 3 else 2) for i in range(800)), 2),
            ("1000 500000 2000 500\n" + " ".join(str(2 if i % 3 == 0 else 1) for i in range(1000)), 2),
            ("1200 999999 750 1250\n" + " ".join(str(1 if i % 2 == 1 else 2) for i in range(1200)), 2),
            ("1500 50000 10000 10000\n" + " ".join(str(1 if i % 5 == 0 else 2) for i in range(1500)), 2),
        ],
    },

    # 9. MP068
    {
        "id": "MP068",
        "title": "Giám sát trạng thái ngưỡng nhiệt độ kho bảo quản",
        "filename": "GIAMSATNHIETDO.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Kho bảo quản sữa học đường đặt tại phường Hòa Xuân luôn phải giữ "
            "nhiệt độ ổn định trong khoảng an toàn từ L đến R độ. Mỗi ngày, cảm "
            "biến tự động ghi lại N lần đo nhiệt độ liên tiếp t_1, t_2, ..., t_N. "
            "Nếu tất cả lần đo đều nằm gọn trong đoạn [L, R] thì hệ thống báo "
            "ANTOAN; nếu chỉ có lần vượt trên R thì báo NONG; nếu chỉ có lần "
            "thấp dưới L thì báo LANH; còn nếu xảy ra cả hai lỗi thì báo CANHBAO. "
            "Hôm nay cảm biến sẽ phát ra tín hiệu nào?"
        ),
        "requirement": (
            "Cho N lần đo nhiệt độ t_i và ngưỡng chuẩn [L, R]. Phân loại nhật "
            "ký nhiệt độ theo bốn trạng thái: ANTOAN (mọi t_i thuộc [L, R]), "
            "NONG (chỉ vượt R), LANH (chỉ nhỏ hơn L), hoặc CANHBAO (vừa có số "
            "nhỏ hơn L vừa có số lớn hơn R)."
        ),
        "inputDesc": (
            "Dòng 1 ghi ba số nguyên dương N, L, R. Dòng 2 ghi N số nguyên dương "
            "t_1, t_2, ..., t_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra đúng một xâu trong bốn trạng thái: ANTOAN, NONG, LANH hoặc CANHBAO.",
        "constraints": "1 <= N <= 10^4; 1 <= L <= R <= 100; 1 <= t_i <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= L <= R <= 100; 1 <= t_i <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= L <= R <= 100; 1 <= t_i <= 100.",
        ],
        "examples": [
            {
                "input": "5 18 24\n19 22 26 24 20",
                "explanation": (
                    "Không có lần đo nào xuống thấp hơn ngưỡng 18, nhưng lần đo thứ ba "
                    "đạt 26 vượt trên mức 24. Vì chỉ xuất hiện hiện tượng vượt trần "
                    "nhiệt độ nên hệ thống in thông báo NONG."
                ),
            },
            {
                "input": "6 15 20\n16 14 18 22 19 15",
                "explanation": (
                    "Nhật ký vừa ghi nhận mức 14 thấp hơn ngưỡng 15 vừa có mức 22 cao "
                    "hơn ngưỡng 20. Do cả hai biên an toàn đều bị vi phạm, trạng thái "
                    "phát ra phải là CANHBAO."
                ),
            },
        ],
        "steps": [
            "Đọc N, L, R ở dòng đầu và danh sách N giá trị nhiệt độ ở dòng thứ hai.",
            "Khởi tạo hai biến cờ co_thap = False và co_cao = False để đánh dấu việc vi phạm hai đầu ngưỡng.",
            "Duyệt từng giá trị t trong danh sách: nếu t < L thì gán co_thap = True, còn nếu t > R thì gán co_cao = True.",
            "Dựa vào tổ hợp của co_thap và co_cao để in ra CANHBAO, NONG, LANH hoặc ANTOAN.",
        ],
        "solution": (
            "# Đánh dấu xem có lần đo nào thấp dưới L hoặc cao trên R hay không\n"
            "n, l, r = map(int, input().split())\n"
            "nhiet = list(map(int, input().split()))\n"
            "co_thap = False\n"
            "co_cao = False\n"
            "for t in nhiet:\n"
            "    if t < l:\n"
            "        co_thap = True\n"
            "    elif t > r:\n"
            "        co_cao = True\n"
            "if co_thap and co_cao:\n"
            "    print('CANHBAO')\n"
            "elif co_cao:\n"
            "    print('NONG')\n"
            "elif co_thap:\n"
            "    print('LANH')\n"
            "else:\n"
            "    print('ANTOAN')"
        ),
        "starterCode": (
            "n, l, r = map(int, input().split())\n"
            "nhiet = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 18 24\n19 22 26 24 20", 1),
            ("6 15 20\n16 14 18 22 19 15", 1),
            ("4 10 20\n10 15 20 12", 1),
            ("5 20 30\n25 19 20 30 22", 1),
            ("250 10 50\n" + " ".join(str(10 + (i * 7) % 41) for i in range(250)), 2),
            ("500 20 60\n" + " ".join(str(20 + (i * 11) % 40 if i != 499 else 61) for i in range(500)), 2),
            ("800 30 70\n" + " ".join(str(30 + (i * 13) % 40 if i != 400 else 29) for i in range(800)), 2),
            ("1000 25 75\n" + " ".join(str(1 if i == 10 else (100 if i == 990 else 50)) for i in range(1000)), 2),
            ("1200 45 45\n" + " ".join("45" for i in range(1200)), 2),
            ("1500 15 85\n" + " ".join(str(10 if i == 1499 else 15 + (i % 71)) for i in range(1500)), 2),
        ],
    },

    # 10. MP069
    {
        "id": "MP069",
        "title": "Rót nước từ bình lớn lần lượt vào dãy N cốc",
        "filename": "ROTNUOCNCOC.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Giờ ra chơi sau tiết thể dục tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Ngũ Hành Sơn, lớp 5A có một bình nước chanh dung tích đúng "
            "W mi-li-lít. Bạn lớp phó chuẩn bị sẵn một hàng gồm N chiếc cốc có "
            "dung tích lần lượt là c_1, c_2, ..., c_N mi-li-lít. Nước được rót "
            "tuần tự từ cốc đầu tiên trở đi, phải rót thật đầy chiếc cốc hiện "
            "tại rồi mới chuyển sang cốc kế tiếp cho đến khi bình cạn hoặc đã "
            "đầy hết cả hàng. Có bao nhiêu cốc đầy hẳn và bao nhiêu cốc đã có nước?"
        ),
        "requirement": (
            "Cho lượng nước ban đầu W ml và dung tích N chiếc cốc c_1, c_2, ..., "
            "c_N. Rót lần lượt từ cốc 1 đến cốc N sao cho mỗi cốc đầy hẳn mới "
            "rót sang cốc tiếp theo. In ra hai số: số cốc được rót đầy hoàn toàn "
            "và tổng số cốc có ít nhất 1 ml nước."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và W. Dòng 2 ghi N số nguyên dương "
            "c_1, c_2, ..., c_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra hai số nguyên trên một dòng cách nhau bởi dấu cách: số cốc đầy "
            "hoàn toàn và số cốc có ít nhất 1 ml nước."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= W <= 10^6; 1 <= c_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= W <= 1000; 1 <= c_i <= 200.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= W <= 10^6; 1 <= c_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "4 10\n3 4 5 2",
                "explanation": (
                    "Bình 10 ml rót đầy cốc 1 (3 ml) còn 7 ml, rót đầy tiếp cốc 2 "
                    "(4 ml) còn lại 3 ml. Lượng 3 ml cuối cùng đổ vào cốc 3 chưa đủ "
                    "đầy 5 ml nên có 2 cốc đầy hẳn và tổng cộng 3 cốc chứa nước."
                ),
            },
            {
                "input": "3 12\n4 4 4",
                "explanation": (
                    "Tổng dung tích của ba chiếc cốc đúng bằng 4 + 4 + 4 = 12 ml, khớp "
                    "với lượng nước trong bình. Cả 3 chiếc cốc đều được rót đầy hoàn "
                    "toàn nên hai con số cần tìm đều là 3 và 3."
                ),
            },
        ],
        "steps": [
            "Đọc N, W ở dòng đầu và danh sách dung tích N cốc ở dòng thứ hai.",
            "Khởi tạo so_day = 0 và co_nuoc = 0 để đếm số cốc đầy hẳn và số cốc có nước.",
            "Duyệt từng dung tích c: nếu nước còn lại W == 0 thì dừng; nếu W >= c thì trừ W đi c và tăng cả so_day lẫn co_nuoc thêm 1; ngược lại tăng co_nuoc thêm 1, đặt W = 0 rồi dừng.",
            "In ra hai giá trị so_day và co_nuoc cách nhau một dấu cách.",
        ],
        "solution": (
            "# Mô phỏng rót nước tuần tự từng cốc cho tới khi cạn bình hoặc hết cốc\n"
            "n, w = map(int, input().split())\n"
            "coc = list(map(int, input().split()))\n"
            "so_day = 0\n"
            "co_nuoc = 0\n"
            "for c in coc:\n"
            "    if w == 0:\n"
            "        break\n"
            "    if w >= c:\n"
            "        w -= c\n"
            "        so_day += 1\n"
            "        co_nuoc += 1\n"
            "    else:\n"
            "        co_nuoc += 1\n"
            "        w = 0\n"
            "        break\n"
            "print(so_day, co_nuoc)"
        ),
        "starterCode": (
            "n, w = map(int, input().split())\n"
            "coc = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 10\n3 4 5 2", 1),
            ("3 12\n4 4 4", 1),
            ("5 2\n10 5 5 5 5", 1),
            ("30 950\n" + " ".join(str(20 + (i * 7) % 40) for i in range(30)), 1),
            ("200 1000000\n" + " ".join(str(100 + (i * 19) % 500) for i in range(200)), 2),
            ("500 250000\n" + " ".join(str(500 + (i * 37) % 1000) for i in range(500)), 2),
            ("800 500000\n" + " ".join(str(1000 + (i * 53) % 2000) for i in range(800)), 2),
            ("1000 999999\n" + " ".join(str(1000) for i in range(1000)), 2),
            ("1200 600000\n" + " ".join(str(250 + (i * 101) % 750) for i in range(1200)), 2),
            ("1500 1\n" + " ".join(str(100000) for i in range(1500)), 2),
        ],
    },

    # 11. MP070
    {
        "id": "MP070",
        "title": "Đảo ngược thứ tự đoạn toa tàu sau nhiều lệnh",
        "filename": "DAODOANTOA.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại câu lạc bộ mô hình đường sắt gần ga Đà Nẵng thuộc phường Thanh "
            "Khê, bạn Đức Anh lắp một đoàn tàu đồ chơi gồm N toa được đánh số "
            "thứ tự ban đầu lần lượt từ 1 đến N. Trong buổi biểu diễn điều phối "
            "toa xe, hệ thống phát ra liên tiếp Q lệnh đảo chiều; mỗi lệnh gồm "
            "hai vị trí l và r yêu cầu xoay ngược toàn bộ đoạn toa đang đứng từ "
            "vị trí thứ l đến vị trí thứ r. Sau khi hoàn tất cả Q lệnh, thứ tự "
            "số hiệu các toa tàu từ đầu đến cuối sẽ ra sao?"
        ),
        "requirement": (
            "Cho dãy ban đầu gồm N số nguyên 1, 2, ..., N và Q thao tác (l, r) "
            "với 1 <= l <= r <= N. Mỗi thao tác đảo ngược đoạn phần tử từ vị trí "
            "l đến vị trí r (đánh số từ 1). In ra dãy số sau khi thực hiện hết Q thao tác."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và Q. Q dòng tiếp theo, mỗi dòng "
            "ghi hai số nguyên dương l và r cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra N số nguyên trên một dòng cách nhau bởi dấu cách là thứ tự "
            "các toa tàu sau Q lệnh đảo."
        ),
        "constraints": "2 <= N <= 1000; 1 <= Q <= 1000; 1 <= l <= r <= N.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 30; 1 <= Q <= 20.",
            "Subtest 2 (60%): 2 <= N <= 1000; 1 <= Q <= 1000.",
        ],
        "examples": [
            {
                "input": "5 2\n2 4\n1 3",
                "explanation": (
                    "Đoàn tàu khởi đầu là [1, 2, 3, 4, 5]. Sau lệnh đảo từ vị trí 2 "
                    "đến 4, dãy trở thành [1, 4, 3, 2, 5]. Thực hiện tiếp lệnh đảo từ "
                    "vị trí 1 đến 3 cho ra thứ tự cuối cùng là 3 4 1 2 5."
                ),
            },
            {
                "input": "4 2\n1 4\n2 3",
                "explanation": (
                    "Lệnh đầu tiên đảo toàn bộ 4 toa nên dãy [1, 2, 3, 4] chuyển thành "
                    "[4, 3, 2, 1]. Lệnh thứ hai đảo hai toa ở giữa tại vị trí 2 và 3, "
                    "tạo thành kết quả 4 2 3 1."
                ),
            },
        ],
        "steps": [
            "Đọc N, Q và tạo danh sách toa gồm các số nguyên từ 1 đến N bằng list(range(1, N + 1)).",
            "Lặp Q lần: mỗi lần đọc cặp vị trí l và r (1-based), đổi sang chỉ số 0-based là trai = l - 1 và phai = r - 1.",
            "Dùng vòng lặp while trai < phai để hoán đổi từng cặp đối xứng toa[trai] và toa[phai], sau đó tăng trai lên 1 và giảm phai đi 1.",
            "Kết thúc Q lệnh, in toàn bộ danh sách toa cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Khởi tạo dãy 1..N rồi mô phỏng từng lệnh đảo đoạn bằng hai con trỏ\n"
            "n, q = map(int, input().split())\n"
            "toa = list(range(1, n + 1))\n"
            "for k in range(q):\n"
            "    l, r = map(int, input().split())\n"
            "    trai = l - 1\n"
            "    phai = r - 1\n"
            "    while trai < phai:\n"
            "        tam = toa[trai]\n"
            "        toa[trai] = toa[phai]\n"
            "        toa[phai] = tam\n"
            "        trai += 1\n"
            "        phai -= 1\n"
            "print(*toa)"
        ),
        "starterCode": (
            "n, q = map(int, input().split())\n"
            "toa = list(range(1, n + 1))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2\n2 4\n1 3", 1),
            ("4 2\n1 4\n2 3", 1),
            ("6 3\n3 3\n1 6\n1 6", 1),
            (
                "25 15\n"
                + "\n".join(
                    f"{min((i * 5) % 25 + 1, (i * 11 + 7) % 25 + 1)} {max((i * 5) % 25 + 1, (i * 11 + 7) % 25 + 1)}"
                    for i in range(15)
                ),
                1,
            ),
            (
                "60 40\n"
                + "\n".join(
                    f"{min((i * 7) % 60 + 1, (i * 19 + 13) % 60 + 1)} {max((i * 7) % 60 + 1, (i * 19 + 13) % 60 + 1)}"
                    for i in range(40)
                ),
                2,
            ),
            (
                "120 80\n"
                + "\n".join(
                    f"{min((i * 13) % 120 + 1, (i * 37 + 23) % 120 + 1)} {max((i * 13) % 120 + 1, (i * 37 + 23) % 120 + 1)}"
                    for i in range(80)
                ),
                2,
            ),
            (
                "200 120\n"
                + "\n".join(
                    f"{min((i * 17) % 200 + 1, (i * 53 + 29) % 200 + 1)} {max((i * 17) % 200 + 1, (i * 53 + 29) % 200 + 1)}"
                    for i in range(120)
                ),
                2,
            ),
            (
                "300 180\n"
                + "\n".join(
                    f"{min((i * 23) % 300 + 1, (i * 71 + 41) % 300 + 1)} {max((i * 23) % 300 + 1, (i * 71 + 41) % 300 + 1)}"
                    for i in range(180)
                ),
                2,
            ),
            (
                "400 220\n"
                + "\n".join(
                    f"{min((i * 31) % 400 + 1, (i * 89 + 17) % 400 + 1)} {max((i * 31) % 400 + 1, (i * 89 + 17) % 400 + 1)}"
                    for i in range(220)
                ),
                2,
            ),
            (
                "500 250\n"
                + "\n".join(
                    f"{min((i * 43) % 500 + 1, (i * 113 + 7) % 500 + 1)} {max((i * 43) % 500 + 1, (i * 113 + 7) % 500 + 1)}"
                    for i in range(250)
                ),
                2,
            ),
        ],
    },

    # 12. MP071
    {
        "id": "MP071",
        "title": "Đếm số lượt có đổi chỗ trong sắp xếp nổi bọt",
        "filename": "SOLUOTNOIBOT.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong tiết tin học sáng nay ở Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Liên Chiểu, thầy giáo hướng dẫn cả lớp cách sắp xếp nổi bọt trên "
            "một hàng gồm N thẻ số dương. Ở mỗi lượt, học sinh đi từ đầu hàng "
            "đến cuối hàng, hễ gặp hai thẻ đứng cạnh nhau mà thẻ trước lớn hơn "
            "thẻ sau thì đổi chỗ chúng ngay. Thuật toán dừng lại ngay khi trải "
            "qua trọn một lượt mà không cần đổi chỗ bất kỳ cặp nào. Bạn Thiên "
            "Phúc muốn biết chính xác có bao nhiêu lượt thực sự xảy ra việc đổi chỗ."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Mô phỏng thuật "
            "toán sắp xếp nổi bọt tăng dần (mỗi lượt duyệt từ trái sang phải "
            "đổi chỗ các cặp kề có a[i] > a[i + 1], dừng khi hết một lượt không "
            "có phép đổi chỗ nào). Đếm số lượt có ít nhất một lần đổi chỗ."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương a_1, "
            "a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là số lượt có ít nhất một lần đổi chỗ.",
        "constraints": "2 <= N <= 500; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 30; 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 500; 1 <= a_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n3 1 4 2 5",
                "explanation": (
                    "Lượt 1 đổi chỗ (3, 1) và (4, 2) đưa dãy về [1, 3, 2, 4, 5]. Lượt 2 "
                    "tiếp tục đổi chỗ (3, 2) thành [1, 2, 3, 4, 5]. Tới lượt 3 không "
                    "còn cặp nào ngược thứ tự nên thuật toán dừng, tổng cộng có 2 lượt đổi chỗ."
                ),
            },
            {
                "input": "4\n4 3 2 1",
                "explanation": (
                    "Dãy giảm dần hoàn toàn nên lượt 1 tạo [3, 2, 1, 4], lượt 2 tạo "
                    "[2, 1, 3, 4] và lượt 3 hoàn tất [1, 2, 3, 4]. Sau lượt kiểm tra thứ "
                    "tư không có đổi chỗ nào nên số lượt thực sự đổi chỗ bằng 3."
                ),
            },
        ],
        "steps": [
            "Đọc số phần tử N và danh sách số nguyên dương a.",
            "Khởi tạo so_luot = 0 và giới hạn cuối duyet_den = N - 1.",
            "Lặp liên tục: đặt cờ co_doi = False, duyệt i từ 0 đến duyet_den - 1; nếu a[i] > a[i + 1] thì đổi chỗ hai phần tử này và gán co_doi = True.",
            "Nếu co_doi là True thì tăng so_luot thêm 1 và giảm duyet_den đi 1; ngược lại dừng vòng lặp bằng break rồi in so_luot.",
        ],
        "solution": (
            "# Mô phỏng từng lượt sắp xếp nổi bọt và đếm các lượt có ít nhất một đổi chỗ\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "so_luot = 0\n"
            "cuoi = n - 1\n"
            "while cuoi > 0:\n"
            "    co_doi = False\n"
            "    for i in range(cuoi):\n"
            "        if a[i] > a[i + 1]:\n"
            "            tam = a[i]\n"
            "            a[i] = a[i + 1]\n"
            "            a[i + 1] = tam\n"
            "            co_doi = True\n"
            "    if co_doi:\n"
            "        so_luot += 1\n"
            "        cuoi -= 1\n"
            "    else:\n"
            "        break\n"
            "print(so_luot)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n3 1 4 2 5", 1),
            ("4\n4 3 2 1", 1),
            ("6\n1 2 2 5 7 9", 1),
            ("25\n" + " ".join(str((i * 19 + 7) % 100 + 1) for i in range(25)), 1),
            ("60\n" + " ".join(str(60 - i) for i in range(60)), 2),
            ("100\n" + " ".join(str((i * 37 + 13) % 5000 + 1) for i in range(100)), 2),
            ("150\n" + " ".join(str(i + 1 if i != 149 else 1) for i in range(150)), 2),
            ("200\n" + " ".join(str((i * 97 + 41) % 20000 + 1) for i in range(200)), 2),
            ("250\n" + " ".join(str(100000 - i * 200) for i in range(250)), 2),
            ("300\n" + " ".join(str((i * 173 + 59) % 100000 + 1) for i in range(300)), 2),
        ],
    },

    # 13. MP072
    {
        "id": "MP072",
        "title": "Đếm số giây biến đổi số nguyên về 1 theo chẵn lẻ",
        "filename": "BIENDOICHANLE1.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên bảng điện tử của phòng thí nghiệm toán học phường Hải Châu "
            "đang hiển thị một số nguyên dương X rất lớn. Cứ mỗi giây trôi qua, "
            "chiếc máy tự động biến đổi số đang hiện theo đúng hai quy tắc đơn "
            "giản: nếu số hiện tại là số chẵn thì chia đôi lấy thương nguyên, "
            "còn nếu là số lẻ thì cộng thêm 1 đơn vị. Máy sẽ ngừng hoạt động "
            "ngay lập tức vào thời điểm màn hình hiện đúng số 1. Quá trình biến "
            "đổi này cần tổng cộng bao nhiêu giây?"
        ),
        "requirement": (
            "Cho số nguyên dương X >= 2. Mỗi bước nếu X chẵn thì gán X = X // 2, "
            "nếu X lẻ thì gán X = X + 1, lặp lại cho tới khi X == 1. Tính tổng "
            "số bước biến đổi cần thực hiện."
        ),
        "inputDesc": "Một dòng duy nhất ghi số nguyên dương X.",
        "outputDesc": "In ra một số nguyên dương là tổng số giây để X giảm về đúng 1.",
        "constraints": "2 <= X <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 2 <= X <= 10^4.",
            "Subtest 2 (60%): 2 <= X <= 10^15.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Bắt đầu từ 5 là số lẻ nên cộng 1 thành 6, rồi chia đôi liên tiếp "
                    "ra 3, cộng 1 thành 4, chia đôi ra 2 và chia đôi lần nữa về 1. "
                    "Toàn bộ dãy 5 -> 6 -> 3 -> 4 -> 2 -> 1 gồm đúng 5 giây."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Số 10 chẵn nên giảm về 5 ở giây đầu tiên. Năm giây tiếp theo đưa "
                    "5 qua các giá trị 6, 3, 4, 2 rồi chạm đích 1, nâng tổng thời gian "
                    "biến đổi lên 6 giây."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương X và khởi tạo bộ đếm giay = 0.",
            "Lặp chừng nào X > 1: kiểm tra tính chẵn lẻ bằng X % 2.",
            "Nếu X % 2 == 0 thì gán X = X // 2, ngược lại gán X = X + 1; sau mỗi phép biến đổi tăng giay thêm 1.",
            "Do sau mỗi bước lẻ chắc chắn là một bước chia đôi nên vòng lặp chỉ tốn tối đa khoảng 2 * log2(X) bước; in ra giay.",
        ],
        "solution": (
            "# Mô phỏng trực tiếp biến đổi chẵn chia đôi, lẻ cộng 1 trong O(log X)\n"
            "x = int(input())\n"
            "giay = 0\n"
            "while x > 1:\n"
            "    if x % 2 == 0:\n"
            "        x //= 2\n"
            "    else:\n"
            "        x += 1\n"
            "    giay += 1\n"
            "print(giay)"
        ),
        "starterCode": (
            "x = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("10", 1),
            ("2", 1),
            ("9999", 1),
            ("65536", 2),
            ("1048575", 2),
            ("1000000007", 2),
            ("562949953421312", 2),
            ("999999999999999", 2),
            ("1000000000000000", 2),
        ],
    },

    # 14. MP073
    {
        "id": "MP073",
        "title": "Tổng tiếng chuông tích lũy của tháp đồng hồ sau N giờ",
        "filename": "CHUONGTICHLUY.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Tại quảng trường ven sông phường An Hải, chiếc tháp đồng hồ cổ "
            "điểm chuông đều đặn vào mỗi đầu giờ theo chu kỳ 12 giờ quen thuộc. "
            "Bắt đầu tính từ giờ thứ 1, tháp điểm 1 tiếng; giờ thứ 2 điểm 2 "
            "tiếng; cứ thế tăng dần tới giờ thứ 12 điểm đúng 12 tiếng, rồi sang "
            "giờ thứ 13 lại quay về 1 tiếng và lặp lại mãi mãi. Bạn Tường Vy "
            "muốn biết sau đúng N giờ liên tục, tháp đã vang lên tất cả bao "
            "nhiêu tiếng chuông và riêng giờ thứ N điểm mấy tiếng?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Giờ thứ k (từ 1 đến N) tháp đồng hồ điểm "
            "đúng (k - 1) % 12 + 1 tiếng chuông. Tính tổng số tiếng chuông đã "
            "điểm qua cả N giờ và số tiếng chuông điểm riêng ở giờ thứ N."
        ),
        "inputDesc": "Một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": (
            "In ra hai số nguyên dương cách nhau bởi dấu cách: tổng số tiếng "
            "chuông qua N giờ và số tiếng chuông ở riêng giờ thứ N."
        ),
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Năm giờ đầu tiên tháp lần lượt điểm 1, 2, 3, 4 và 5 tiếng chuông. "
                    "Tổng cộng có 1 + 2 + 3 + 4 + 5 = 15 tiếng chuông, và riêng giờ "
                    "thứ 5 vang lên đúng 5 tiếng."
                ),
            },
            {
                "input": "14",
                "explanation": (
                    "Trong 12 giờ trọn một vòng đầu tiên, tháp điểm tổng cộng "
                    "1 + 2 + ... + 12 = 78 tiếng. Hai giờ lẻ tiếp theo (giờ 13 và 14) "
                    "điểm thêm 1 và 2 tiếng nên tổng bằng 81, còn giờ thứ 14 điểm 2 tiếng."
                ),
            },
        ],
        "steps": [
            "Đọc số giờ N và tách thành số chu kỳ đầy đủ 12 giờ là chu_ky = N // 12 cùng số giờ lẻ du = N % 12.",
            "Mỗi chu kỳ 12 giờ điểm đúng 1 + 2 + ... + 12 = 78 tiếng, còn du giờ lẻ điểm thêm du * (du + 1) // 2 tiếng.",
            "Tính tổng tiếng chuông tong = chu_ky * 78 + du * (du + 1) // 2 và số tiếng giờ cuối gio_cuoi = 12 nếu du == 0 ngược lại bằng du, rồi in hai số này.",
        ],
        "solution": (
            "# Tận dụng chu kỳ 12 giờ (mỗi chu kỳ 78 tiếng) để tính trực tiếp trong O(1)\n"
            "n = int(input())\n"
            "chu_ky = n // 12\n"
            "du = n % 12\n"
            "tong = chu_ky * 78 + du * (du + 1) // 2\n"
            "if du == 0:\n"
            "    gio_cuoi = 12\n"
            "else:\n"
            "    gio_cuoi = du\n"
            "print(tong, gio_cuoi)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("14", 1),
            ("12", 1),
            ("999", 1),
            ("12000", 2),
            ("123456", 2),
            ("1000000000", 2),
            ("987654321012", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },

    # ==================== NHÓM THUC-TE (7 BÀI) ====================

    # 15. TT067
    {
        "id": "TT067",
        "title": "Tính tiền vé tham quan ưu đãi cứ 10 người tặng 1 vé",
        "filename": "VEDULICH10TANG1.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối năm học, liên đội Trường Tiểu học Huỳnh Ngọc Huệ tổ chức cho đoàn "
            "gồm N học sinh ở xã Hòa Vang đi tham quan bảo tàng sinh vật biển. "
            "Giá niêm yết mỗi chiếc vé vào cổng là P nghìn đồng. Nhằm khuyến "
            "khích các đoàn học sinh đi đông, ban quản lý áp dụng chương trình "
            "ưu đãi: cứ mỗi đủ 10 người trong đoàn thì được miễn phí đúng 1 vé "
            "(số vé miễn phí bằng phần nguyên của N chia cho 10). Cô tổng phụ "
            "trách cần chuẩn bị bao nhiêu nghìn đồng để mua vé cho cả đoàn?"
        ),
        "requirement": (
            "Cho số người N trong đoàn tham quan và giá một vé P nghìn đồng. "
            "Biết đoàn được miễn phí N // 10 vé, tính tổng số tiền vé (nghìn "
            "đồng) cần thanh toán cho N - N // 10 vé còn lại."
        ),
        "inputDesc": "Một dòng duy nhất ghi hai số nguyên dương N và P cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên dương là tổng số tiền vé (tính theo nghìn đồng).",
        "constraints": "1 <= N <= 10^4; 1 <= P <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= P <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= P <= 10^4.",
        ],
        "examples": [
            {
                "input": "12 50",
                "explanation": (
                    "Đoàn gồm 12 người có 12 // 10 = 1 vé được miễn phí. Số vé phải "
                    "trả tiền còn lại là 12 - 1 = 11 vé, nhân với đơn giá 50 nghìn "
                    "đồng thu được tổng chi phí 550 nghìn đồng."
                ),
            },
            {
                "input": "25 40",
                "explanation": (
                    "Với 25 thành viên, đoàn nhận được 25 // 10 = 2 vé miễn phí và chỉ "
                    "cần thanh toán cho 23 vé. Nhân 23 với 40 nghìn đồng ra đúng 920."
                ),
            },
        ],
        "steps": [
            "Đọc số thành viên N và giá vé P trên cùng một dòng.",
            "Tính số vé được miễn phí là mien_phi = N // 10 và số vé phải trả tiền là phai_tra = N - mien_phi.",
            "Nhân phai_tra với P để ra tổng số tiền cần thanh toán rồi in kết quả.",
        ],
        "solution": (
            "# Trừ số vé miễn phí (N // 10) rồi nhân số vé còn lại với giá P\n"
            "n, p = map(int, input().split())\n"
            "mien_phi = n // 10\n"
            "tong_tien = (n - mien_phi) * p\n"
            "print(tong_tien)"
        ),
        "starterCode": (
            "n, p = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12 50", 1),
            ("25 40", 1),
            ("9 100", 1),
            ("50 200", 1),
            ("100 350", 2),
            ("249 125", 2),
            ("1000 500", 2),
            ("3456 789", 2),
            ("9999 9999", 2),
            ("10000 10000", 2),
        ],
    },

    # 16. TT068
    {
        "id": "TT068",
        "title": "Chia đội bóng đá mini và tính số bóng phát cùng bạn dự bị",
        "filename": "CHIADOIBONG.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy, câu lạc bộ bóng đá thiếu nhi ở sân cỏ phường Cẩm Lệ "
            "đón N bạn nhỏ đến tập luyện. Huấn luyện viên dự định chia các bạn "
            "thành càng nhiều đội hoàn chỉnh càng tốt sao cho mỗi đội có đúng K "
            "cầu thủ; những bạn chưa đủ lập thêm một đội sẽ làm cổ động viên dự "
            "bị. Để mọi đội đều tập sút thuận lợi, huấn luyện viên phát cho mỗi "
            "đội lập được đúng M quả bóng. Cần biết số đội lập được, tổng số "
            "bóng cần phát và số bạn dự bị còn lại."
        ),
        "requirement": (
            "Cho số học sinh N, sĩ số mỗi đội K và số bóng phát cho mỗi đội M. "
            "Tính và in ra ba số: số đội hoàn chỉnh lập được, tổng số quả bóng "
            "cần phát và số bạn dự bị còn dư."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi ba số nguyên dương N, K, M cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra ba số nguyên không âm trên một dòng cách nhau bởi dấu cách "
            "lần lượt là số đội, tổng số bóng cần phát và số bạn dự bị."
        ),
        "constraints": "2 <= N <= 10^5; 2 <= K <= 100; 1 <= M <= 20.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 2 <= K <= 20; 1 <= M <= 10.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 2 <= K <= 100; 1 <= M <= 20.",
        ],
        "examples": [
            {
                "input": "23 5 2",
                "explanation": (
                    "Chia 23 bạn thành các đội 5 người tạo được 23 // 5 = 4 đội hoàn "
                    "chỉnh và còn dư 23 % 5 = 3 bạn dự bị. Mỗi đội nhận 2 quả bóng "
                    "nên tổng số bóng cần phát là 4 x 2 = 8 quả."
                ),
            },
            {
                "input": "30 6 3",
                "explanation": (
                    "Tổng số 30 bạn chia hết cho 6 nên lập được vừa tròn 5 đội và "
                    "không còn bạn nào dự bị (0 bạn). Với 3 quả bóng mỗi đội, huấn "
                    "luyện viên phát tổng cộng 5 x 3 = 15 quả bóng."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương N, K, M từ dòng dữ liệu vào.",
            "Tính số đội lập được là so_doi = N // K và số bạn dự bị là du_bi = N % K.",
            "Tính tổng số quả bóng cần phát tong_bong = so_doi * M rồi in ba số so_doi, tong_bong, du_bi.",
        ],
        "solution": (
            "# Tính số đội hoàn chỉnh, tổng quả bóng phát và số bạn dự bị còn lại\n"
            "du_lieu = input().split()\n"
            "n = int(du_lieu[0])\n"
            "k = int(du_lieu[1])\n"
            "m = int(du_lieu[2])\n"
            "so_doi = n // k\n"
            "du_bi = n - so_doi * k\n"
            "tong_bong = so_doi * m\n"
            "print(so_doi, tong_bong, du_bi)"
        ),
        "starterCode": (
            "n, k, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("23 5 2", 1),
            ("30 6 3", 1),
            ("4 7 5", 1),
            ("199 11 9", 1),
            ("500 25 12", 2),
            ("1234 15 8", 2),
            ("9999 100 20", 2),
            ("50000 50 15", 2),
            ("99999 97 19", 2),
            ("100000 3 20", 2),
        ],
    },

    # 17. TT069
    {
        "id": "TT069",
        "title": "Kiểm tra cân nặng và kích thước hành lý xách tay",
        "filename": "HANHLYXACHTAY.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trước giờ lên máy bay tại sân bay Đà Nẵng thuộc phường Hải Châu "
            "để dự vòng chung kết Tin học trẻ toàn quốc, gia đình bạn Phương "
            "Linh mang chiếc vali xách tay lên bàn kiểm tra. Quy định hãng bay "
            "nêu rõ hành lý đạt chuẩn khi cân nặng W không quá 7 ki-lô-gam và "
            "tổng ba kích thước chiều dài A, chiều rộng B, chiều cao C không quá "
            "115 xăng-ti-mét. Dựa vào thông số đo được, nhân viên mặt đất sẽ "
            "dán nhãn HOP_LE, QUA_CAN, QUA_CO hay QUA_CA_HAI cho vali này?"
        ),
        "requirement": (
            "Cho bốn số nguyên dương W, A, B, C lần lượt là cân nặng (kg) và "
            "ba kích thước (cm) của vali. Kiểm tra điều kiện W <= 7 và "
            "A + B + C <= 115 rồi in ra một trong bốn nhãn: HOP_LE, QUA_CAN, "
            "QUA_CO hoặc QUA_CA_HAI."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi bốn số nguyên dương W, A, B, C cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra đúng một xâu nhãn phân loại: HOP_LE, QUA_CAN, QUA_CO hoặc QUA_CA_HAI.",
        "constraints": "1 <= W <= 30; 1 <= A, B, C <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= W <= 15; 1 <= A, B, C <= 100.",
            "Subtest 2 (60%): 1 <= W <= 30; 1 <= A, B, C <= 100.",
        ],
        "examples": [
            {
                "input": "7 50 35 30",
                "explanation": (
                    "Cân nặng bằng đúng ngưỡng 7 kg và tổng ba chiều là 50 + 35 + 30 "
                    "= 115 cm, vừa khít giới hạn cho phép. Cả hai tiêu chuẩn đều đạt "
                    "nên chiếc vali được dán nhãn HOP_LE."
                ),
            },
            {
                "input": "9 45 30 25",
                "explanation": (
                    "Tổng ba kích thước bằng 45 + 30 + 25 = 100 cm nằm gọn dưới mức "
                    "115 cm, nhưng cân nặng 9 kg đã vượt trần 7 kg. Do chỉ vi phạm cân "
                    "nặng, kết luận tương ứng là QUA_CAN."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên dương W, A, B, C trên một dòng.",
            "Kiểm tra hai điều kiện vượt chuẩn: nang = (W > 7) và to = (A + B + C > 115).",
            "Nếu cả nang và to đều đúng thì in QUA_CA_HAI; nếu chỉ nang đúng thì in QUA_CAN; nếu chỉ to đúng thì in QUA_CO; ngược lại in HOP_LE.",
        ],
        "solution": (
            "# Đối chiếu cân nặng với 7 kg và tổng ba chiều với 115 cm để phân loại\n"
            "w, a, b, c = map(int, input().split())\n"
            "nang = w > 7\n"
            "to = (a + b + c) > 115\n"
            "if nang and to:\n"
            "    print('QUA_CA_HAI')\n"
            "elif nang:\n"
            "    print('QUA_CAN')\n"
            "elif to:\n"
            "    print('QUA_CO')\n"
            "else:\n"
            "    print('HOP_LE')"
        ),
        "starterCode": (
            "w, a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7 50 35 30", 1),
            ("9 45 30 25", 1),
            ("6 55 40 21", 1),
            ("12 60 40 30", 1),
            ("1 1 1 1", 2),
            ("8 50 35 30", 2),
            ("7 50 36 30", 2),
            ("25 30 30 30", 2),
            ("5 80 50 20", 2),
            ("30 100 100 100", 2),
        ],
    },

    # 18. TT070
    {
        "id": "TT070",
        "title": "Tính tiền mua quà khi giảm giá cho khoản thành tiền lớn hơn",
        "filename": "GIAMGIATONGLON.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho lễ tri ân thầy cô ở Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Thanh Khê, ban đại diện học sinh đặt mua hai loại phần quà: "
            "A phần quà loại 1 có đơn giá P1 đồng và B phần quà loại 2 có đơn "
            "giá P2 đồng. Cửa hàng tặng kèm một phiếu ưu đãi giảm G phần trăm "
            "(số tiền giảm làm tròn xuống thành số nguyên) nhưng chỉ cho phép áp "
            "dụng cho duy nhất loại quà nào có tổng thành tiền lớn hơn. Nếu hai "
            "khoản bằng nhau thì áp cho một loại. Tổng số tiền cần thanh toán là "
            "bao nhiêu đồng?"
        ),
        "requirement": (
            "Cho số lượng và đơn giá hai loại quà (A, P1) và (B, P2) cùng mức "
            "giảm G phần trăm. Áp dụng mức giảm tien * G // 100 cho đúng một "
            "loại quà có thành tiền lớn hơn (tức max(A * P1, B * P2)), rồi tính "
            "tổng số tiền cuối cùng phải trả."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương A và P1. Dòng 2 ghi hai số nguyên "
            "dương B và P2. Dòng 3 ghi số nguyên dương G."
        ),
        "outputDesc": "In ra một số nguyên dương là tổng số tiền cần thanh toán sau khi giảm giá.",
        "constraints": "1 <= A, B <= 10^4; 1 <= P1, P2 <= 10^4; 1 <= G <= 50.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 100; 1 <= P1, P2 <= 1000; 1 <= G <= 50.",
            "Subtest 2 (60%): 1 <= A, B <= 10^4; 1 <= P1, P2 <= 10^4; 1 <= G <= 50.",
        ],
        "examples": [
            {
                "input": "4 25\n3 40\n10",
                "explanation": (
                    "Thành tiền loại 1 là 4 x 25 = 100 đồng và loại 2 là 3 x 40 = 120 "
                    "đồng. Phiếu giảm 10% áp vào khoản lớn hơn 120 đồng giúp bớt "
                    "120 x 10 // 100 = 12 đồng, nên tổng tiền trả bằng 100 + 120 - 12 = 208."
                ),
            },
            {
                "input": "5 35\n2 50\n15",
                "explanation": (
                    "Loại 1 hết 5 x 35 = 175 đồng, lớn hơn mức 2 x 50 = 100 đồng của "
                    "loại 2. Số tiền được giảm là 175 x 15 // 100 = 26 đồng (làm tròn "
                    "xuống), do đó tổng thanh toán còn 175 + 100 - 26 = 249 đồng."
                ),
            },
        ],
        "steps": [
            "Đọc A, P1 ở dòng 1, B, P2 ở dòng 2 và phần trăm giảm giá G ở dòng 3.",
            "Tính thành tiền từng loại quà: tien1 = A * P1 và tien2 = B * P2.",
            "Chọn khoản lớn hơn lon = max(tien1, tien2) và tính số tiền được giảm giam = lon * G // 100.",
            "In ra tổng thanh toán là tien1 + tien2 - giam.",
        ],
        "solution": (
            "# Tính thành tiền hai loại quà, áp giảm giá làm tròn xuống cho khoản lớn hơn\n"
            "a, p1 = map(int, input().split())\n"
            "b, p2 = map(int, input().split())\n"
            "g = int(input())\n"
            "tien1 = a * p1\n"
            "tien2 = b * p2\n"
            "lon = max(tien1, tien2)\n"
            "giam = lon * g // 100\n"
            "print(tien1 + tien2 - giam)"
        ),
        "starterCode": (
            "a, p1 = map(int, input().split())\n"
            "b, p2 = map(int, input().split())\n"
            "g = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 25\n3 40\n10", 1),
            ("5 35\n2 50\n15", 1),
            ("10 20\n4 50\n25", 1),
            ("99 999\n88 777\n33", 1),
            ("500 1200\n600 1000\n12", 2),
            ("1234 5678\n4321 1234\n17", 2),
            ("5000 5000\n2500 10000\n50", 2),
            ("1 1\n10000 10000\n49", 2),
            ("9876 5432\n8765 6543\n7", 2),
            ("10000 10000\n10000 10000\n50", 2),
        ],
    },

    # 19. TT071
    {
        "id": "TT071",
        "title": "Thống kê doanh thu theo ba ca và tìm ngày cao điểm",
        "filename": "DOANHTHUTHEOCA.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Tiệm bánh mì gia đình của bạn Anh Thư nằm trên tuyến phố đông vui "
            "ở phường Sơn Trà mở cửa bán hàng đủ ba ca sáng, chiều và tối mỗi "
            "ngày. Trong suốt N ngày vừa qua, mẹ Anh Thư ghi lại cẩn thận doanh "
            "thu từng ca của mỗi ngày là s_i, c_i, t_i nghìn đồng. Cuối đợt, "
            "Anh Thư giúp mẹ cộng dồn tổng doanh thu riêng cho từng ca suốt N "
            "ngày, đồng thời tìm ra ngày đạt tổng doanh thu cả ngày cao nhất "
            "(nếu nhiều ngày bằng nhau thì lấy ngày sớm nhất)."
        ),
        "requirement": (
            "Cho doanh thu ba ca sáng (s_i), chiều (c_i), tối (t_i) trong N "
            "ngày liên tiếp (đánh số từ 1 đến N). Tính tổng doanh thu của từng "
            "ca qua cả N ngày và xác định số thứ tự ngày sớm nhất có tổng doanh "
            "thu cả ngày lớn nhất."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. N dòng tiếp theo, dòng thứ i ghi ba "
            "số nguyên dương s_i, c_i, t_i cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng 1 in ba số nguyên dương là tổng doanh thu ca sáng, ca chiều, "
            "ca tối. Dòng 2 in số thứ tự ngày (từ 1 đến N) có tổng cả ngày cao nhất."
        ),
        "constraints": "2 <= N <= 10^4; 1 <= s_i, c_i, t_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50; 1 <= s_i, c_i, t_i <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 10^4; 1 <= s_i, c_i, t_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "3\n10 20 15\n25 15 20\n20 20 20",
                "explanation": (
                    "Cộng theo từng ca ta được ca sáng 10 + 25 + 20 = 55, ca chiều "
                    "20 + 15 + 20 = 55 và ca tối 15 + 20 + 20 = 55. Doanh thu ba ngày "
                    "lần lượt là 45, 60 và 60 nên ngày cao điểm sớm nhất là ngày 2."
                ),
            },
            {
                "input": "2\n40 30 25\n20 15 35",
                "explanation": (
                    "Tổng doanh thu ba ca lần lượt bằng 40 + 20 = 60, 30 + 15 = 45 và "
                    "25 + 35 = 60. Ngày 1 thu 95 nghìn đồng, cao hơn mức 70 nghìn đồng "
                    "của ngày 2 nên dòng thứ hai in số 1."
                ),
            },
        ],
        "steps": [
            "Đọc số ngày N và khởi tạo các biến cộng dồn tong_s = 0, tong_c = 0, tong_t = 0 cùng max_ngay = -1, ngay_tot = 1.",
            "Lặp chỉ số ngay từ 1 đến N, đọc ba số s, c, t của ngày đó rồi cộng tương ứng vào tong_s, tong_c, tong_t.",
            "Tính tổng ngày hom_nay = s + c + t; chỉ khi hom_nay > max_ngay (dấu lớn hơn chặt để ưu tiên ngày sớm nhất) mới cập nhật max_ngay và ngay_tot.",
            "In tong_s, tong_c, tong_t ở dòng 1 và ngay_tot ở dòng 2.",
        ],
        "solution": (
            "# Cộng dồn doanh thu từng ca và theo dõi ngày có tổng cao nhất sớm nhất\n"
            "n = int(input())\n"
            "tong_s = 0\n"
            "tong_c = 0\n"
            "tong_t = 0\n"
            "max_ngay = -1\n"
            "ngay_tot = 1\n"
            "for ngay in range(1, n + 1):\n"
            "    s, c, t = map(int, input().split())\n"
            "    tong_s += s\n"
            "    tong_c += c\n"
            "    tong_t += t\n"
            "    hom_nay = s + c + t\n"
            "    if hom_nay > max_ngay:\n"
            "        max_ngay = hom_nay\n"
            "        ngay_tot = ngay\n"
            "print(tong_s, tong_c, tong_t)\n"
            "print(ngay_tot)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n10 20 15\n25 15 20\n20 20 20", 1),
            ("2\n40 30 25\n20 15 35", 1),
            ("4\n50 50 50\n50 50 50\n50 50 50\n50 50 50", 1),
            (
                "30\n"
                + "\n".join(
                    f"{(i * 17 + 13) % 800 + 50} {(i * 29 + 7) % 800 + 50} {(i * 43 + 19) % 800 + 50}"
                    for i in range(30)
                ),
                1,
            ),
            (
                "200\n"
                + "\n".join(
                    f"{(i * 73 + 11) % 20000 + 1} {(i * 101 + 23) % 20000 + 1} {(i * 137 + 31) % 20000 + 1}"
                    for i in range(200)
                ),
                2,
            ),
            (
                "400\n"
                + "\n".join(
                    "100000 100000 100000" if i == 399 else f"{i + 1} {i + 2} {i + 3}"
                    for i in range(400)
                ),
                2,
            ),
            (
                "600\n"
                + "\n".join(
                    "90000 80000 70000" if i in (123, 456) else f"{(i * 53) % 50000 + 1} {(i * 67) % 50000 + 1} {(i * 89) % 50000 + 1}"
                    for i in range(600)
                ),
                2,
            ),
            (
                "800\n"
                + "\n".join(
                    f"{(i * 311 + 17) % 90000 + 100} {(i * 521 + 29) % 90000 + 100} {(i * 709 + 41) % 90000 + 100}"
                    for i in range(800)
                ),
                2,
            ),
            (
                "1000\n"
                + "\n".join(
                    f"{100000 - i * 10} {100000 - i * 20} {100000 - i * 30}"
                    for i in range(1000)
                ),
                2,
            ),
            (
                "1200\n"
                + "\n".join(
                    f"{(i * 997 + 1) % 100000 + 1} {(i * 1231 + 7) % 100000 + 1} {(i * 1543 + 13) % 100000 + 1}"
                    for i in range(1200)
                ),
                2,
            ),
        ],
    },

    # 20. TT072
    {
        "id": "TT072",
        "title": "Tính thời gian tải tệp tin khi băng thông đổi tốc độ",
        "filename": "TAITEPBANGTHONG.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Phòng học trực tuyến của nhà văn hóa phường Liên Chiểu cần tải về "
            "một bộ video bài giảng có dung lượng S mê-ga-bai. Theo gói cước "
            "mạng đang dùng, trong đúng T1 giây đầu tiên đường truyền đạt tốc độ "
            "cao V1 mê-ga-bai mỗi giây. Kể từ giây thứ T1 + 1 trở đi, hệ thống "
            "hạ băng thông xuống mức ổn định V2 mê-ga-bai mỗi giây (V2 < V1). "
            "Hỏi cần ít nhất bao nhiêu giây nguyên để máy tính tải hoàn chỉnh "
            "toàn bộ bộ bài giảng dung lượng S đó?"
        ),
        "requirement": (
            "Cho dung lượng tệp S (MB), thời gian tốc độ cao T1 (giây) và hai "
            "tốc độ tải V1, V2 (MB/giây, V2 < V1). Tìm số giây nguyên ít nhất "
            "để tổng dung lượng tải được đạt tối thiểu S."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi bốn số nguyên dương S, T1, V1, V2 cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên dương là số giây ít nhất để tải xong tệp.",
        "constraints": "1 <= S <= 10^15; 1 <= T1 <= 10^9; 1 <= V2 < V1 <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 10^5; 1 <= T1 <= 1000; 1 <= V2 < V1 <= 1000.",
            "Subtest 2 (60%): 1 <= S <= 10^15; 1 <= T1 <= 10^9; 1 <= V2 < V1 <= 10^6.",
        ],
        "examples": [
            {
                "input": "100 5 12 8",
                "explanation": (
                    "Trong 5 giây đầu ở tốc độ 12 MB/giây, máy tải được 5 x 12 = 60 MB, "
                    "còn thiếu 40 MB. Phần còn lại tải với tốc độ 8 MB/giây mất thêm "
                    "40 / 8 = 5 giây nữa, nâng tổng thời gian lên 10 giây."
                ),
            },
            {
                "input": "45 6 10 4",
                "explanation": (
                    "Sáu giây đầu có thể tải tối đa 6 x 10 = 60 MB, thừa sức chứa tệp "
                    "45 MB nên chưa bị giảm tốc độ. Tải 45 MB với tốc độ 10 MB/giây "
                    "cần làm tròn lên (45 + 9) // 10 = 5 giây."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên dương S, T1, V1, V2 trên cùng một dòng.",
            "Tính dung lượng tối đa tải được trong giai đoạn tốc độ cao là dau = T1 * V1.",
            "Nếu S <= dau thì chỉ cần giai đoạn đầu với thời gian làm tròn lên (S + V1 - 1) // V1; ngược lại tính phần thiếu con = S - dau và cộng thêm (con + V2 - 1) // V2 vào T1 rồi in kết quả.",
        ],
        "solution": (
            "# Xét trường hợp tải xong trong T1 giây đầu hay phải chuyển sang tốc độ V2 O(1)\n"
            "s, t1, v1, v2 = map(int, input().split())\n"
            "if s <= t1 * v1:\n"
            "    giay = s // v1\n"
            "    if s % v1 != 0:\n"
            "        giay += 1\n"
            "else:\n"
            "    thieu = s - t1 * v1\n"
            "    them = thieu // v2\n"
            "    if thieu % v2 != 0:\n"
            "        them += 1\n"
            "    giay = t1 + them\n"
            "print(giay)"
        ),
        "starterCode": (
            "s, t1, v1, v2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100 5 12 8", 1),
            ("45 6 10 4", 1),
            ("60 5 12 7", 1),
            ("61 5 12 7", 1),
            ("1000000 100 5000 1000", 2),
            ("1000000000000 1000000 1000000 500000", 2),
            ("1000000000001 1000000 1000000 500000", 2),
            ("1000000000000000 1000000000 1000000 999999", 2),
            ("1000000000000000 500000000 1000000 1", 2),
            ("987654321012345 123456789 987654 123456", 2),
        ],
    },

    # 21. TT073
    {
        "id": "TT073",
        "title": "Số tháng tiết kiệm ống heo có thưởng cuối mỗi năm",
        "filename": "TIETKIEMTHUONGNAM.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Để tự mua bộ kính thiên văn quan sát bầu trời đêm tại phường Hòa "
            "Xuân, bạn Quang Huy đặt mục tiêu dành dụm được ít nhất M đồng. Đều "
            "đặn mỗi tháng Quang Huy bỏ vào chú heo đất đúng X đồng tiền tiêu "
            "vặt. Thấy con kiên trì, bố mẹ hứa cứ hoàn thành tròn mỗi 12 tháng "
            "liên tiếp (vào cuối các tháng 12, 24, 36, ...) sẽ thưởng thêm ngay "
            "B đồng vào ống heo. Hỏi Quang Huy cần tiết kiệm ít nhất bao nhiêu "
            "tháng để chạm mục tiêu M đồng?"
        ),
        "requirement": (
            "Cho số tiền tiết kiệm mỗi tháng X, khoản thưởng B sau mỗi đủ 12 "
            "tháng và mục tiêu M đồng. Tìm số nguyên dương t nhỏ nhất sao cho "
            "tổng tiền t * X + (t // 12) * B >= M."
        ),
        "inputDesc": (
            "Một dòng duy nhất ghi ba số nguyên dương X, B, M cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên dương là số tháng ít nhất để đạt ít nhất M đồng.",
        "constraints": "1 <= X, B <= 10^6; 1 <= M <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= X, B <= 1000; 1 <= M <= 10^5.",
            "Subtest 2 (60%): 1 <= X, B <= 10^6; 1 <= M <= 10^15.",
        ],
        "examples": [
            {
                "input": "10 50 150",
                "explanation": (
                    "Hết 11 tháng đầu Quang Huy chỉ tích góp được 11 x 10 = 110 đồng, "
                    "chưa đủ 150 đồng. Sang tháng thứ 12 vừa bỏ thêm 10 đồng vừa nhận "
                    "thưởng năm 50 đồng, nâng tổng lên 170 đồng nên đáp án là 12 tháng."
                ),
            },
            {
                "input": "10 50 200",
                "explanation": (
                    "Sau tròn 12 tháng đầu tổng tiền đạt 12 x 10 + 50 = 170 đồng, còn "
                    "thiếu 30 đồng. Ba tháng tiếp theo mỗi tháng thêm 10 đồng vừa đủ "
                    "cán mốc 200 đồng tại tháng thứ 15."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương X, B, M trên một dòng.",
            "Nhận xét rằng hàm tổng tiền f(t) = t * X + (t // 12) * B tăng dần theo t nên có thể dùng tìm kiếm nhị phân trên đáp án.",
            "Đặt bất biến lo = 0 (chưa đủ M) và hi = M (chắc chắn đủ M vì X >= 1).",
            "Lặp khi hi - lo > 1: tính mid = (lo + hi) // 2; nếu mid * X + (mid // 12) * B >= M thì hạ hi = mid, ngược lại nâng lo = mid; cuối cùng in hi.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân theo bất biến: lo chưa đủ M, hi đã đạt ít nhất M O(log M)\n"
            "x, b, m = map(int, input().split())\n"
            "lo = 0\n"
            "hi = m\n"
            "while hi - lo > 1:\n"
            "    mid = (lo + hi) // 2\n"
            "    nam = mid // 12\n"
            "    if mid * x + nam * b >= m:\n"
            "        hi = mid\n"
            "    else:\n"
            "        lo = mid\n"
            "print(hi)"
        ),
        "starterCode": (
            "x, b, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 50 150", 1),
            ("10 50 200", 1),
            ("100 500 80", 1),
            ("250 1000 99999", 1),
            ("1000 12000 24000", 2),
            ("1000 12000 24001", 2),
            ("1 1000000 1000000000000", 2),
            ("500000 1000000 1000000000000000", 2),
            ("1000000 1 1000000000000000", 2),
            ("123456 654321 987654321098765", 2),
        ],
    },

    # ==================== NHÓM TOI-UU (7 BÀI) ====================

    # 22. TU067
    {
        "id": "TU067",
        "title": "Nhân đôi đúng một phần tử để tối đa hóa tổng dãy",
        "filename": "NHANDOIMOTSO.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong trò chơi thu thập thẻ sao ở lễ hội trăng rằm phường Ngũ Hành "
            "Sơn, đội của bạn Ngọc Hân sưu tầm được N chiếc thẻ mang số điểm "
            "nguyên dương a_1, a_2, ..., a_N. Trước lúc tổng kết trao giải, ban "
            "tổ chức tặng mỗi đội đúng một chiếc thẻ phép thuật nhân đôi: đội "
            "được chọn tùy ý duy nhất một chiếc thẻ trong tay để giá trị của nó "
            "tăng gấp đôi. Nếu chọn chiếc thẻ khéo léo nhất, tổng điểm lớn nhất "
            "cả đội đạt được là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N. Được phép chọn đúng "
            "một phần tử trong dãy và nhân giá trị của nó với 2. Tìm tổng lớn "
            "nhất có thể của toàn bộ dãy sau thao tác này."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương a_1, "
            "a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên dương duy nhất là tổng lớn nhất đạt được.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n3 7 2 5",
                "explanation": (
                    "Tổng ban đầu của bốn chiếc thẻ là 3 + 7 + 2 + 5 = 17 điểm. Chọn "
                    "thẻ lớn nhất có giá trị 7 để nhân đôi lên 14 giúp tổng tăng thêm "
                    "7 điểm, đạt mức cao nhất bằng 24."
                ),
            },
            {
                "input": "5\n10 4 10 6 1",
                "explanation": (
                    "Năm thẻ ban đầu cộng lại được 31 điểm và giá trị lớn nhất là 10. "
                    "Nhân đôi một trong hai chiếc thẻ 10 điểm sẽ cho tổng tối đa bằng "
                    "31 + 10 = 41 điểm."
                ),
            },
        ],
        "steps": [
            "Đọc số phần tử N và danh sách N số nguyên dương a.",
            "Nhận xét rằng khi nhân đôi phần tử a_i, tổng cả dãy tăng thêm đúng a_i, nên cách tối ưu là nhân đôi phần tử lớn nhất.",
            "Duyệt một vòng qua danh sách a để đồng thời tính tổng tất cả phần tử tong và giá trị lớn nhất lon_nhat, sau đó in ra tong + lon_nhat.",
        ],
        "solution": (
            "# Nhân đôi phần tử lớn nhất giúp tổng dãy tăng thêm đúng bằng giá trị lớn nhất\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = 0\n"
            "lon_nhat = 0\n"
            "for x in a:\n"
            "    tong += x\n"
            "    if x > lon_nhat:\n"
            "        lon_nhat = x\n"
            "print(tong + lon_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n3 7 2 5", 1),
            ("5\n10 4 10 6 1", 1),
            ("2\n1 1", 1),
            ("80\n" + " ".join(str((i * 37 + 19) % 900 + 10) for i in range(80)), 1),
            ("250\n" + " ".join(str((i * 997 + 13) % 50000 + 1) for i in range(250)), 2),
            ("500\n" + " ".join(str(1000000 if i == 250 else 5) for i in range(500)), 2),
            ("800\n" + " ".join(str((i * 1237 + 71) % 500000 + 1) for i in range(800)), 2),
            ("1000\n" + " ".join("1000000" for i in range(1000)), 2),
            ("1200\n" + " ".join(str((i * 4099 + 29) % 999999 + 1) for i in range(1200)), 2),
            ("1500\n" + " ".join(str((i * 7919 + 11) % 1000000 + 1) for i in range(1500)), 2),
        ],
    },

    # 23. TU068
    {
        "id": "TU068",
        "title": "Chọn ít bạn nhất để tổng sức mang đạt tải trọng kiện hàng",
        "filename": "CHONITBANNHAT.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Hoạt động quyên góp sách cũ gửi tặng thư viện xã Hòa Tiến có một "
            "kiện sách nặng đúng W ki-lô-gam cần chuyển lên xe tải. Trong sân "
            "trường hiện có N bạn tình nguyện viên đứng chờ, bạn thứ i có thể "
            "khiêng tối đa a_i ki-lô-gam (tổng sức mang cả nhóm luôn đủ cho "
            "kiện hàng). Để các bạn khác rảnh tay tiếp tục phân loại vở, anh "
            "phụ trách muốn gọi ra ít bạn nhất sao cho tổng sức mang đạt tối "
            "thiểu W. Cần gọi mấy bạn và tổng sức mang của họ là bao nhiêu?"
        ),
        "requirement": (
            "Cho N học sinh với sức mang a_1, a_2, ..., a_N và khối lượng kiện "
            "hàng W (đảm bảo W không vượt tổng các a_i). Chọn số lượng học sinh "
            "ít nhất để tổng sức mang đạt từ W trở lên (nếu cùng số bạn ít nhất "
            "thì chọn các bạn khỏe nhất). In ra số bạn đã chọn và tổng sức mang đó."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và W. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra hai số nguyên dương cách nhau bởi dấu cách là số bạn ít nhất "
            "cần chọn và tổng sức mang của các bạn đó."
        ),
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^5; 1 <= W <= tổng các a_i.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 1000; 1 <= W <= tổng các a_i.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^5; 1 <= W <= tổng các a_i.",
        ],
        "examples": [
            {
                "input": "5 14\n3 8 2 7 5",
                "explanation": (
                    "Sắp sức mang theo chiều giảm dần được [8, 7, 5, 3, 2]. Chỉ cần "
                    "chọn hai bạn khỏe nhất có sức mang 8 và 7 là tổng đạt 15 >= 14, "
                    "nên kết quả là 2 bạn với tổng sức mang 15."
                ),
            },
            {
                "input": "4 18\n6 4 9 5",
                "explanation": (
                    "Thứ tự sức mang từ lớn đến nhỏ là [9, 6, 5, 4]. Chọn hai bạn đầu "
                    "chỉ đạt 15 chưa đủ 18 nên phải gọi thêm bạn thứ ba sức mang 5, "
                    "tạo thành 3 bạn với tổng sức mang 20."
                ),
            },
        ],
        "steps": [
            "Đọc N, W và danh sách sức mang a gồm N phần tử.",
            "Sắp xếp danh sách a theo thứ tự giảm dần bằng a.sort(reverse=True) để luôn ưu tiên chọn những bạn khỏe nhất trước.",
            "Khởi tạo so_ban = 0 và tong_suc = 0; duyệt từng giá trị x trong a, cộng dồn tong_suc += x và tăng so_ban += 1 cho tới khi tong_suc >= W thì dừng.",
            "In ra hai số so_ban và tong_suc cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Tham lam sắp xếp sức mang giảm dần rồi cộng dồn cho đến khi đạt >= W\n"
            "n, w = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort(reverse=True)\n"
            "so_ban = 0\n"
            "tong_suc = 0\n"
            "for x in a:\n"
            "    tong_suc += x\n"
            "    so_ban += 1\n"
            "    if tong_suc >= w:\n"
            "        break\n"
            "print(so_ban, tong_suc)"
        ),
        "starterCode": (
            "n, w = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 14\n3 8 2 7 5", 1),
            ("4 18\n6 4 9 5", 1),
            ("3 5\n2 10 3", 1),
            ("50 15000\n" + " ".join(str(100 + (i * 37) % 800) for i in range(50)), 1),
            ("250 1000000\n" + " ".join(str(2000 + (i * 199) % 8000) for i in range(250)), 2),
            ("500 50000000\n" + " ".join("100000" for i in range(500)), 2),
            ("800 15000000\n" + " ".join(str(10000 + (i * 997) % 80000) for i in range(800)), 2),
            ("1000 50000\n" + " ".join(str(100 + (i * 521) % 90000) for i in range(1000)), 2),
            ("1200 40000000\n" + " ".join(str(5000 + (i * 1543) % 95000) for i in range(1200)), 2),
            ("1500 60000000\n" + " ".join(str(20000 + (i * 2347) % 80000) for i in range(1500)), 2),
        ],
    },

    # 24. TU069
    {
        "id": "TU069",
        "title": "Chia kẹo thành hai nhóm sao cho độ chênh lệch nhỏ nhất",
        "filename": "CHIACANBANG2NHOM.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Liên hoan kết thúc học kỳ ở Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "An Hải, cô giáo có một túi gồm N gói kẹo với số viên kẹo từng gói "
            "lần lượt là a_1, a_2, ..., a_N. Cô muốn chia nguyên vẹn cả N gói "
            "kẹo đó (không xé lẻ bất kỳ gói nào) cho hai tổ thi đua sao cho số "
            "viên kẹo chênh lệch giữa hai tổ là ít nhất có thể. Theo cách chia "
            "công bằng nhất, hai tổ sẽ lệch nhau bao nhiêu viên kẹo?"
        ),
        "requirement": (
            "Cho N số nguyên dương a_1, a_2, ..., a_N. Chia toàn bộ N phần tử "
            "thành hai tập hợp không giao nhau sao cho hiệu tuyệt đối giữa tổng "
            "các phần tử của hai tập đạt giá trị nhỏ nhất có thể."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. Dòng 2 ghi N số nguyên dương a_1, "
            "a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là độ chênh lệch nhỏ nhất giữa hai nhóm.",
        "constraints": "2 <= N <= 30; 1 <= a_i <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 12; 1 <= a_i <= 100.",
            "Subtest 2 (60%): 2 <= N <= 30; 1 <= a_i <= 1000.",
        ],
        "examples": [
            {
                "input": "4\n3 7 4 5",
                "explanation": (
                    "Tổng tất cả bốn gói là 19 viên kẹo. Nếu chia gói 4 và gói 5 vào "
                    "một nhóm (tổng 9 viên) còn gói 3 và gói 7 vào nhóm kia (tổng 10 "
                    "viên) thì hai nhóm chỉ lệch nhau đúng |10 - 9| = 1 viên."
                ),
            },
            {
                "input": "4\n10 2 3 2",
                "explanation": (
                    "Gói lớn nhất có 10 viên trong khi ba gói còn lại gộp chung mới "
                    "đạt 2 + 3 + 2 = 7 viên. Cách chia cân bằng nhất là để riêng gói "
                    "10 với ba gói kia, cho độ chênh lệch nhỏ nhất bằng 10 - 7 = 3."
                ),
            },
        ],
        "steps": [
            "Đọc N, danh sách a và tính tổng toàn bộ tong = sum(a).",
            "Dùng một số nguyên Python mask làm tập bit đánh dấu các tổng tập con tạo được: khởi đầu mask = 1 (tạo được tổng 0).",
            "Với mỗi phần tử x trong a, cập nhật mask |= mask << x để bổ sung mọi tổng mới có thêm x.",
            "Tìm giá trị s lớn nhất không vượt tong // 2 sao cho bit thứ s của mask bằng 1, rồi in độ chênh lệch nhỏ nhất là tong - 2 * s.",
        ],
        "solution": (
            "# Dùng số nguyên lớn làm bitmask đánh dấu mọi tổng tập con có thể tạo được\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = sum(a)\n"
            "mask = 1\n"
            "for x in a:\n"
            "    mask |= mask << x\n"
            "s = tong // 2\n"
            "while s > 0 and ((mask >> s) & 1) == 0:\n"
            "    s -= 1\n"
            "print(tong - 2 * s)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n3 7 4 5", 1),
            ("4\n10 2 3 2", 1),
            ("6\n5 5 5 5 5 5", 1),
            ("12\n13 27 41 19 8 35 22 14 31 17 29 11", 1),
            ("18\n500 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36", 2),
            ("20\n" + " ".join(str((i * 73 + 19) % 400 + 10) for i in range(20)), 2),
            ("24\n" + " ".join(str((i * 137 + 41) % 700 + 50) for i in range(24)), 2),
            ("28\n" + " ".join(str((i * 251 + 83) % 900 + 100) for i in range(28)), 2),
            ("30\n" + " ".join(str(1000 if i == 0 else 30) for i in range(30)), 2),
            ("30\n" + " ".join(str((i * 317 + 127) % 1000 + 1) for i in range(30)), 2),
        ],
    },

    # 25. TU070
    {
        "id": "TU070",
        "title": "Xếp đồ vào ba lô dã ngoại tối đa tổng giá trị",
        "filename": "BALO01COBAN.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trước chuyến đi thực tế khám phá rừng sinh thái ở xã Bà Nà, bạn "
            "Tuấn Kiệt chuẩn bị một chiếc ba lô du lịch chịu được tải trọng tối "
            "đa W ki-lô-gam. Trước mặt Tuấn Kiệt có N món đồ dùng học tập và "
            "dã ngoại khác nhau; món thứ i nặng w_i ki-lô-gam và mang lại mức "
            "hữu ích v_i điểm. Vì mỗi món chỉ có đúng một chiếc nên hoặc mang "
            "theo hoặc để ở nhà. Tổng điểm hữu ích lớn nhất Tuấn Kiệt có thể "
            "xếp gọn vào ba lô là bao nhiêu?"
        ),
        "requirement": (
            "Cho N món đồ (món i có khối lượng w_i và giá trị v_i) cùng sức "
            "chứa tối đa W của ba lô. Chọn một tập con các món đồ (mỗi món lấy "
            "tối đa 1 lần) có tổng khối lượng không vượt quá W sao cho tổng giá "
            "trị thu được là lớn nhất."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và W. N dòng tiếp theo, dòng thứ "
            "i ghi hai số nguyên dương w_i và v_i cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là tổng giá trị lớn nhất mang được.",
        "constraints": "1 <= N <= 100; 1 <= W <= 5000; 1 <= w_i <= 500; 1 <= v_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 15; 1 <= W <= 200; 1 <= w_i <= 100; 1 <= v_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 100; 1 <= W <= 5000; 1 <= w_i <= 500; 1 <= v_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 7\n3 6\n4 7\n5 10",
                "explanation": (
                    "Nếu chọn món thứ ba nặng 5 kg thì không xếp thêm được món nào và "
                    "chỉ được 10 điểm. Thay vào đó, chọn hai món đầu nặng 3 + 4 = 7 kg "
                    "vừa khít sức chứa ba lô và đạt tổng giá trị cao nhất là 6 + 7 = 13."
                ),
            },
            {
                "input": "4 10\n6 30\n3 14\n4 16\n2 9",
                "explanation": (
                    "Kết hợp món 1 (nặng 6, giá trị 30) với món 3 (nặng 4, giá trị 16) "
                    "dùng vừa hết 10 kg tải trọng và mang lại 46 điểm. Mọi cách ghép "
                    "khác không vượt 10 kg đều có tổng điểm thấp hơn 46."
                ),
            },
        ],
        "steps": [
            "Đọc N, W và khởi tạo mảng quy hoạch động dp độ dài W + 1 toàn số 0, trong đó dp[c] là tổng giá trị lớn nhất với tải trọng tối đa c.",
            "Lặp N lần đọc từng món (w, v): nếu w <= W thì duyệt ngược tải trọng cap từ W xuống w.",
            "Tại mỗi mức cap, so sánh phương án không lấy món này (dp[cap]) với phương án lấy món này (dp[cap - w] + v) để cập nhật dp[cap] lớn hơn.",
            "Duyệt ngược đảm bảo mỗi món chỉ dùng tối đa một lần; sau khi xử lý đủ N món, in ra dp[W].",
        ],
        "solution": (
            "# Quy hoạch động 1 chiều duyệt ngược sức chứa cho bài toán ba lô 0-1 O(N * W)\n"
            "n, w_max = map(int, input().split())\n"
            "dp = [0] * (w_max + 1)\n"
            "for i in range(n):\n"
            "    w, v = map(int, input().split())\n"
            "    if w <= w_max:\n"
            "        for cap in range(w_max, w - 1, -1):\n"
            "            moi = dp[cap - w] + v\n"
            "            if moi > dp[cap]:\n"
            "                dp[cap] = moi\n"
            "print(dp[w_max])"
        ),
        "starterCode": (
            "n, w_max = map(int, input().split())\n"
            "ds = []\n"
            "for i in range(n):\n"
            "    w, v = map(int, input().split())\n"
            "    ds.append((w, v))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 7\n3 6\n4 7\n5 10", 1),
            ("4 10\n6 30\n3 14\n4 16\n2 9", 1),
            ("3 5\n8 100\n9 200\n10 300", 1),
            (
                "12 120\n"
                + "\n".join(
                    f"{10 + (i * 13) % 35} {50 + (i * 71) % 300}"
                    for i in range(12)
                ),
                1,
            ),
            (
                "30 400\n"
                + "\n".join(
                    f"{15 + (i * 17) % 80} {100 + (i * 193) % 2000}"
                    for i in range(30)
                ),
                2,
            ),
            (
                "50 800\n"
                + "\n".join(
                    f"{20 + (i * 29) % 150} {200 + (i * 317) % 5000}"
                    for i in range(50)
                ),
                2,
            ),
            (
                "65 1200\n"
                + "\n".join(
                    f"{25 + (i * 41) % 200} {500 + (i * 523) % 8000}"
                    for i in range(65)
                ),
                2,
            ),
            (
                "80 1500\n"
                + "\n".join(
                    f"{30 + (i * 53) % 300} {300 + (i * 719) % 9500}"
                    for i in range(80)
                ),
                2,
            ),
            (
                "90 1800\n"
                + "\n".join(
                    f"{40 + (i * 67) % 450} {1000 + (i * 881) % 9000}"
                    for i in range(90)
                ),
                2,
            ),
            (
                "100 2000\n"
                + "\n".join(
                    f"{50 + (i * 79) % 450} {500 + (i * 997) % 9500}"
                    for i in range(100)
                ),
                2,
            ),
        ],
    },

    # 26. TU071
    {
        "id": "TU071",
        "title": "Xếp lịch công việc trên nhiều máy song song tối thiểu tổng thời điểm xong",
        "filename": "XEPMAYSONGSONG.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Phòng in tài liệu ôn tập ở phường Hải Châu có M máy in giống hệt "
            "nhau hoạt động song song ngay từ thời điểm 0. Nhân viên nhận in N "
            "tập đề cương với thời gian in mỗi tập lần lượt là t_1, t_2, ..., "
            "t_N giây. Mỗi tập được giao trọn cho một máy và máy in nối tiếp "
            "nhau không nghỉ. Thời điểm hoàn thành của một tập đề tính từ lúc 0 "
            "đến khi tập đó in xong. Làm sao phân bổ thứ tự in để tổng thời điểm "
            "hoàn thành của tất cả N tập đề là nhỏ nhất?"
        ),
        "requirement": (
            "Cho N công việc có thời gian xử lý t_1, t_2, ..., t_N và M máy "
            "giống hệt nhau chạy song song từ thời điểm 0. Tìm cách phân phối "
            "và xếp thứ tự các công việc lên M máy sao cho tổng thời điểm hoàn "
            "thành của tất cả N công việc là nhỏ nhất."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và M. Dòng 2 ghi N số nguyên dương "
            "t_1, t_2, ..., t_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra một số nguyên dương là tổng thời điểm hoàn thành nhỏ nhất "
            "của cả N công việc."
        ),
        "constraints": "2 <= N <= 10^5; 1 <= M <= 100; 1 <= t_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= M <= 10; 1 <= t_i <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= M <= 100; 1 <= t_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "5 2\n4 1 5 2 3",
                "explanation": (
                    "Sắp tăng dần thời gian in thành [1, 2, 3, 4, 5] rồi chia vòng "
                    "lên 2 máy. Máy 1 nhận các tập 1, 3, 5 nên xong lần lượt ở giây "
                    "1, 4, 9 (tổng 14); máy 2 nhận 2, 4 xong ở giây 2, 6 (tổng 8), "
                    "cho tổng nhỏ nhất là 14 + 8 = 22."
                ),
            },
            {
                "input": "4 3\n6 2 5 3",
                "explanation": (
                    "Sau khi sắp tăng [2, 3, 5, 6], ba tập đầu chạy song song trên ba "
                    "máy xong ở các giây 2, 3 và 5. Tập cuối dài 6 giây nối tiếp lên "
                    "máy rảnh sớm nhất (máy 1) xong tại giây 8, nên tổng bằng 2 + 3 + 5 + 8 = 18."
                ),
            },
        ],
        "steps": [
            "Đọc N, M và danh sách thời gian xử lý t gồm N công việc.",
            "Sắp xếp danh sách t tăng dần để các công việc ngắn luôn được chạy trước, hạn chế thời gian chờ tích lũy.",
            "Khởi tạo mảng may = [0] * M lưu thời điểm hiện tại của từng máy và tong = 0.",
            "Duyệt chỉ số i từ 0 đến N - 1: giao việc t[i] cho máy k = i % M, cập nhật may[k] += t[i] và cộng may[k] vào tong; cuối cùng in tong.",
        ],
        "solution": (
            "# Sắp thời gian tăng dần rồi chia đều theo vòng tròn i % M lên M máy O(N log N)\n"
            "n, m = map(int, input().split())\n"
            "t = list(map(int, input().split()))\n"
            "t.sort()\n"
            "may = [0] * m\n"
            "tong = 0\n"
            "for i in range(n):\n"
            "    k = i % m\n"
            "    may[k] += t[i]\n"
            "    tong += may[k]\n"
            "print(tong)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "t = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2\n4 1 5 2 3", 1),
            ("4 3\n6 2 5 3", 1),
            ("4 1\n5 2 8 3", 1),
            ("60 7\n" + " ".join(str((i * 19 + 5) % 90 + 1) for i in range(60)), 1),
            ("200 5\n" + " ".join(str((i * 73 + 11) % 2000 + 1) for i in range(200)), 2),
            ("400 100\n" + " ".join(str((i * 131 + 29) % 5000 + 1) for i in range(400)), 2),
            ("50 100\n" + " ".join(str((i * 47 + 3) % 10000 + 1) for i in range(50)), 2),
            ("800 17\n" + " ".join(str((i * 523 + 41) % 9000 + 1) for i in range(800)), 2),
            ("1200 1\n" + " ".join(str(10000 - i * 5) for i in range(1200)), 2),
            ("1500 45\n" + " ".join(str((i * 997 + 17) % 10000 + 1) for i in range(1500)), 2),
        ],
    },

    # 27. TU072
    {
        "id": "TU072",
        "title": "Lập tối đa đội ba học sinh có độ lệch kỹ năng cho phép",
        "filename": "LAPNHOM3BAN.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị cho hội thi sáng tạo khoa học kỹ thuật phường Cẩm Lệ, "
            "câu lạc bộ lập trình có N học sinh đăng ký với điểm kỹ năng lần "
            "lượt là a_1, a_2, ..., a_N. Ban huấn luyện muốn ghép các bạn thành "
            "nhiều đội thi gồm đúng 3 thành viên nhất (mỗi học sinh chỉ tham gia "
            "tối đa một đội). Để các thành viên phối hợp ăn ý, trong mỗi đội hiệu "
            "giữa điểm cao nhất và điểm thấp nhất không được vượt quá D. Có thể "
            "lập tối đa bao nhiêu đội hợp lệ?"
        ),
        "requirement": (
            "Cho dãy N điểm kỹ năng a_1, a_2, ..., a_N và độ chênh lệch tối đa "
            "D. Tìm số lượng lớn nhất các đội gồm đúng 3 học sinh (không trùng "
            "người giữa các đội) sao cho trong mỗi đội hiệu giữa điểm lớn nhất "
            "và nhỏ nhất <= D."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên N và D. Dòng 2 ghi N số nguyên dương "
            "a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là số đội 3 người tối đa lập được.",
        "constraints": "3 <= N <= 10^5; 0 <= D <= 10^9; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 0 <= D <= 10^4; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 0 <= D <= 10^9; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "7 3\n1 2 4 8 9 10 15",
                "explanation": (
                    "Sau khi sắp tăng dần, ba bạn đầu (1, 2, 4) có chênh lệch 4 - 1 = 3 "
                    "đạt chuẩn nên ghép thành đội 1. Ba bạn tiếp theo (8, 9, 10) chênh "
                    "nhau 2 lập thành đội 2, còn bạn điểm 15 dư ra nên tối đa có 2 đội."
                ),
            },
            {
                "input": "6 2\n1 5 6 7 12 20",
                "explanation": (
                    "Bạn điểm 1 cách quá xa hai bạn kế tiếp (6 - 1 = 5 > 2) nên phải "
                    "bỏ qua. Ba bạn tiếp theo (5, 6, 7) chênh nhau 7 - 5 = 2 hợp lệ "
                    "tạo thành đúng 1 đội duy nhất."
                ),
            },
        ],
        "steps": [
            "Đọc N, D và sắp xếp danh sách điểm kỹ năng a theo thứ tự tăng dần.",
            "Khởi tạo chỉ số i = 0 và biến đếm so_doi = 0.",
            "Duyệt vòng lặp while i + 2 < N: kiểm tra ba bạn liền kề a[i], a[i + 1], a[i + 2].",
            "Nếu a[i + 2] - a[i] <= D thì ghép ngay một đội (tăng so_doi thêm 1 và nhảy i += 3); ngược lại bỏ qua bạn i bằng i += 1 rồi cuối cùng in so_doi.",
        ],
        "solution": (
            "# Sắp xếp tăng dần rồi tham lam ghép 3 bạn liên tiếp ngay khi đủ điều kiện O(N log N)\n"
            "n, d = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "so_doi = 0\n"
            "i = 0\n"
            "while i + 2 < n:\n"
            "    if a[i + 2] - a[i] <= d:\n"
            "        so_doi += 1\n"
            "        i += 3\n"
            "    else:\n"
            "        i += 1\n"
            "print(so_doi)"
        ),
        "starterCode": (
            "n, d = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7 3\n1 2 4 8 9 10 15", 1),
            ("6 2\n1 5 6 7 12 20", 1),
            ("5 0\n4 4 7 7 7", 1),
            ("60 500\n" + " ".join(str((i * 197 + 13) % 8000 + 1) for i in range(60)), 1),
            ("250 100000\n" + " ".join(str((i * 54321 + 17) % 10000000 + 1) for i in range(250)), 2),
            ("500 0\n" + " ".join(str((i // 3) * 1000000 + 5) for i in range(500)), 2),
            ("800 5000000\n" + " ".join(str((i * 9876543 + 29) % 1000000000 + 1) for i in range(800)), 2),
            ("1000 10\n" + " ".join(str(i * 1000 + 1) for i in range(1000)), 2),
            ("1200 1000000000\n" + " ".join(str((i * 1234567 + 7) % 1000000000 + 1) for i in range(1200)), 2),
            ("1500 25000000\n" + " ".join(str((i * 19876543 + 43) % 1000000000 + 1) for i in range(1500)), 2),
        ],
    },

    # 28. TU073
    {
        "id": "TU073",
        "title": "Vượt tối đa thử thách để tích lũy năng lượng nhân vật",
        "filename": "VUOTTHUTHACHMAX.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong trò chơi phiêu lưu trí tuệ do câu lạc bộ tin học phường Hòa "
            "Xuân tự thiết kế, nhân vật của bạn Gia Huy khởi đầu với S điểm năng "
            "lượng. Trên bản đồ có N thử thách ở nhiều vùng đất khác nhau; thử "
            "thách thứ i yêu cầu nhân vật đang có ít nhất req_i năng lượng mới "
            "tham gia được, và hễ vượt qua sẽ được thưởng cộng thêm ngay bonus_i "
            "năng lượng. Gia Huy được tự do chọn thứ tự chinh phục các thử thách "
            "(mỗi thử thách tối đa một lần). Nhân vật có thể vượt qua tối đa bao "
            "nhiêu thử thách?"
        ),
        "requirement": (
            "Cho năng lượng ban đầu S và N thử thách, mỗi thử thách có yêu cầu "
            "tối thiểu req_i và điểm thưởng dương bonus_i. Chọn thứ tự thực hiện "
            "tối ưu (mỗi thử thách nhiều nhất một lần) để đếm số thử thách lớn "
            "nhất nhân vật có thể vượt qua."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và S. N dòng tiếp theo, dòng thứ "
            "i ghi hai số nguyên dương req_i và bonus_i cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là số thử thách tối đa vượt qua được.",
        "constraints": "1 <= N <= 10^5; 1 <= S, req_i, bonus_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= S, req_i, bonus_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= S, req_i, bonus_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "4 10\n15 5\n8 4\n12 6\n25 10",
                "explanation": (
                    "Bắt đầu từ 10 năng lượng, nhân vật chinh phục lần lượt các thử "
                    "thách yêu cầu thấp trước: vượt (8, 4) lên 14, vượt (12, 6) lên "
                    "20, vượt (15, 5) lên 25 rồi vượt nốt (25, 10). Cả 4 thử thách đều hoàn thành."
                ),
            },
            {
                "input": "4 5\n12 10\n4 3\n8 2\n20 5",
                "explanation": (
                    "Với 5 năng lượng ban đầu, nhân vật vượt thử thách (4, 3) nâng "
                    "mức lên 8 rồi vượt tiếp (8, 2) đạt 10 năng lượng. Thử thách nhẹ "
                    "nhất còn lại cần tới 12 nên nhân vật dừng lại sau khi qua 2 thử thách."
                ),
            },
        ],
        "steps": [
            "Đọc N, S và lưu N cặp (req_i, bonus_i) vào danh sách ds.",
            "Vì mọi bonus_i đều dương, hoàn thành bất kỳ thử thách nào cũng giúp năng lượng tăng thêm nên luôn tối ưu khi thử các thử thách theo req_i tăng dần.",
            "Sắp xếp danh sách ds tăng dần bằng ds.sort() và khởi tạo biến đếm vuot = 0.",
            "Duyệt từng cặp (req, bonus) trong ds: nếu S >= req thì cộng S += bonus và tăng vuot += 1, ngược lại dừng vòng lặp ngay rồi in vuot.",
        ],
        "solution": (
            "# Sắp xếp thử thách theo yêu cầu req tăng dần rồi chinh phục tham lam O(N log N)\n"
            "n, s = map(int, input().split())\n"
            "ds = []\n"
            "for i in range(n):\n"
            "    req, bonus = map(int, input().split())\n"
            "    ds.append((req, bonus))\n"
            "ds.sort()\n"
            "vuot = 0\n"
            "for req, bonus in ds:\n"
            "    if s >= req:\n"
            "        s += bonus\n"
            "        vuot += 1\n"
            "    else:\n"
            "        break\n"
            "print(vuot)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "ds = []\n"
            "for i in range(n):\n"
            "    req, bonus = map(int, input().split())\n"
            "    ds.append((req, bonus))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 10\n15 5\n8 4\n12 6\n25 10", 1),
            ("4 5\n12 10\n4 3\n8 2\n20 5", 1),
            ("3 5\n10 5\n20 5\n30 5", 1),
            (
                "50 100\n"
                + "\n".join(
                    f"{50 + (i * 173) % 4000} {40 + (i * 97) % 300}"
                    for i in range(50)
                ),
                1,
            ),
            (
                "200 10000\n"
                + "\n".join(
                    f"{10000 + (199 - i) * 5000} {5000}"
                    for i in range(200)
                ),
                2,
            ),
            (
                "400 500000\n"
                + "\n".join(
                    f"{100000 + (i * 9973) % 5000000} {20000 + (i * 313) % 50000}"
                    for i in range(400)
                ),
                2,
            ),
            (
                "600 1000000000\n"
                + "\n".join(
                    f"{1000000000} {1000000000}"
                    for i in range(600)
                ),
                2,
            ),
            (
                "800 1000\n"
                + "\n".join(
                    f"{1000 + i * 1000000} {1000000}"
                    for i in range(800)
                ),
                2,
            ),
            (
                "1000 50000000\n"
                + "\n".join(
                    f"{10000000 + (i * 1234567) % 900000000} {1000000 + (i * 54321) % 5000000}"
                    for i in range(1000)
                ),
                2,
            ),
            (
                "1200 100000000\n"
                + "\n".join(
                    f"{100000000 + ((1199 - i) * 750000)} {750000 if i != 600 else 100}"
                    for i in range(1200)
                ),
                2,
            ),
        ],
    },
]
