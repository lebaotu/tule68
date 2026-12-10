# -*- coding: utf-8 -*-
"""
Đợt 10c: 28 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Bổ sung đủ 7 bài mới cho mỗi dạng trong 4 dạng cuối:
- luoi-hinh (LH053..LH059)
- mo-phong  (MP053..MP059)
- thuc-te   (TT053..TT059)
- toi-uu    (TU053..TU059)
"""

PROBLEMS = [
    # ==================== NHÓM LUOI-HINH (7 BÀI) ====================

    # 1. LH053
    {
        "id": "LH053",
        "title": "Chu vi và diện tích tấm bìa hình chữ L",
        "filename": "HINHCHUL.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu, nhóm mỹ thuật lớp 5A Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Thanh Khê chuẩn bị làm bảng tin góc học tập từ một tấm bìa "
            "cứng hình chữ nhật có chiều rộng W và chiều cao H xăng-ti-mét. "
            "Để chừa chỗ gắn hộp phấn ở góc trên bên phải, bạn Quỳnh Anh dùng "
            "kéo cắt bỏ gọn gàng một góc hình chữ nhật nhỏ kích thước a nhân b "
            "xăng-ti-mét, tạo nên tấm bìa hình chữ L cân đối. Trước khi mua "
            "dây ruy-băng viền mép và giấy màu dán mặt, Quỳnh Anh cần biết "
            "chính xác chu vi và diện tích phần bìa còn lại."
        ),
        "requirement": (
            "Cho bốn số nguyên dương W, H, a và b (với a < W và b < H) biểu "
            "thị kích thước tấm bìa chữ nhật ban đầu và phần góc chữ nhật bị "
            "cắt bỏ. Hãy tính chu vi và diện tích của hình chữ L thu được."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương W, H, a, b cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách lần lượt là chu vi và diện tích hình chữ L.",
        "constraints": "1 <= a < W <= 10^4; 1 <= b < H <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= a < W <= 100; 1 <= b < H <= 100.",
            "Subtest 2 (60%): 1 <= a < W <= 10^4; 1 <= b < H <= 10^4.",
        ],
        "examples": [
            {
                "input": "10 8 3 4",
                "explanation": (
                    "Khi cắt góc 3 x 4 khỏi tấm bìa 10 x 8, hai đoạn mép ngoài bị mất được thay đúng bằng hai đoạn mép lõm vào trong có cùng độ dài nên chu vi vẫn bằng 2 * (10 + 8) = 36. "
                    "Diện tích phần bìa còn lại là 10 * 8 - 3 * 4 = 80 - 12 = 68. "
                    "Hai số thu được là 36 và 68."
                ),
            },
            {
                "input": "12 9 5 2",
                "explanation": (
                    "Chu vi hình chữ L giữ nguyên bằng chu vi hình chữ nhật gốc là 2 * (12 + 9) = 42. "
                    "Diện tích ban đầu là 12 * 9 = 108, trừ đi phần góc cắt bỏ 5 * 2 = 10 còn lại 98. "
                    "Đáp án gồm hai số 42 và 98."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên dương W, H, a, b từ một dòng nhập.",
            "Nhận xét rằng đẩy hai cạnh lõm của góc cắt ra ngoài sẽ khớp đúng thành hình chữ nhật ban đầu, do đó chu vi hình chữ L bằng 2 * (W + H).",
            "Tính diện tích còn lại bằng hiệu diện tích hình chữ nhật lớn trừ hình chữ nhật nhỏ là W * H - a * b rồi in cả hai số.",
        ],
        "solution": (
            "# Chu vi hình chữ L bằng chu vi hình chữ nhật gốc; diện tích bằng hiệu hai hình chữ nhật\n"
            "w, h, a, b = map(int, input().split())\n"
            "chu_vi = 2 * (w + h)\n"
            "dien_tich = w * h - a * b\n"
            "print(chu_vi, dien_tich)"
        ),
        "starterCode": (
            "w, h, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 8 3 4", 1),
            ("12 9 5 2", 1),
            ("2 2 1 1", 1),
            ("100 95 40 30", 1),
            ("250 180 75 60", 2),
            ("1000 500 999 499", 2),
            ("3456 2345 1234 1111", 2),
            ("7500 6200 1 1", 2),
            ("9999 9998 5000 4000", 2),
            ("10000 10000 9999 9999", 2),
        ],
    },

    # 2. LH054
    {
        "id": "LH054",
        "title": "Kiểm tra ba cột mốc thẳng hàng",
        "filename": "BADIEMTHANGHANG.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong buổi ngoại khóa đo đạc sân vận động tại Trường Tiểu học "
            "Lê Quý Đôn, phường Hải Châu, cô giáo hướng dẫn học sinh căng dây "
            "làm vạch đường chạy tiếp sức. Bạn Hoàng Nam đánh dấu vị trí ba "
            "cọc gỗ cắm xuống mặt sân bằng các cặp tọa độ nguyên không âm trên "
            "sơ đồ lưới ô vuông. Muốn sợi dây căng qua đúng tâm cả ba cọc mà "
            "không bị gấp khúc, ba điểm đánh dấu bắt buộc phải cùng nằm trên "
            "một đường thẳng. Hoàng Nam cần một cách kiểm tra chính xác hoàn "
            "toàn bằng phép tính số nguyên."
        ),
        "requirement": (
            "Cho tọa độ nguyên không âm của ba điểm (x1, y1), (x2, y2) và "
            "(x3, y3) trên mặt phẳng tọa độ. Hãy kiểm tra xem ba điểm này có "
            "thẳng hàng hay không; in YES nếu thẳng hàng, ngược lại in NO."
        ),
        "inputDesc": (
            "Gồm ba dòng, dòng thứ i ghi hai số nguyên không âm x_i và y_i "
            "cách nhau bởi dấu cách biểu thị tọa độ điểm thứ i."
        ),
        "outputDesc": "In ra YES nếu ba điểm cùng nằm trên một đường thẳng, ngược lại in NO.",
        "constraints": "0 <= x1, y1, x2, y2, x3, y3 <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 0 <= x1, y1, x2, y2, x3, y3 <= 100.",
            "Subtest 2 (60%): 0 <= x1, y1, x2, y2, x3, y3 <= 10^5.",
        ],
        "examples": [
            {
                "input": "1 2\n3 6\n5 10",
                "explanation": (
                    "Ta tính hai hiệu hoành độ và tung độ từ điểm đầu đến hai điểm còn lại: (3 - 1, 6 - 2) = (2, 4) và (5 - 1, 10 - 2) = (4, 8). "
                    "So sánh hai tích chéo thấy 2 * 8 = 16 bằng đúng 4 * 4 = 16. "
                    "Ba cột mốc cùng nằm trên một đường thẳng nên in YES."
                ),
            },
            {
                "input": "0 0\n2 3\n4 5",
                "explanation": (
                    "Hiệu tọa độ từ điểm (0, 0) đến (2, 3) là (2, 3) và đến (4, 5) là (4, 5). "
                    "Tích chéo thứ nhất là 2 * 5 = 10, còn tích chéo thứ hai là 3 * 4 = 12, hai số này khác nhau. "
                    "Ba điểm không thẳng hàng nên đáp án là NO."
                ),
            },
        ],
        "steps": [
            "Đọc lần lượt ba cặp tọa độ (x1, y1), (x2, y2) và (x3, y3) trên ba dòng.",
            "Tính hai tích chéo ve_trai = (x2 - x1) * (y3 - y1) và ve_phai = (y2 - y1) * (x3 - x1) để tránh chia số thực bị sai số.",
            "Nếu ve_trai bằng ve_phai thì ba điểm thẳng hàng và in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Dùng tích chéo số nguyên để kiểm tra 3 điểm thẳng hàng không cần chia\n"
            "x1, y1 = map(int, input().split())\n"
            "x2, y2 = map(int, input().split())\n"
            "x3, y3 = map(int, input().split())\n"
            "ve_trai = (x2 - x1) * (y3 - y1)\n"
            "ve_phai = (y2 - y1) * (x3 - x1)\n"
            "if ve_trai == ve_phai:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "x1, y1 = map(int, input().split())\n"
            "x2, y2 = map(int, input().split())\n"
            "x3, y3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 2\n3 6\n5 10", 1),
            ("0 0\n2 3\n4 5", 1),
            ("7 4\n7 25\n7 99", 1),
            ("15 80\n40 80\n90 80", 1),
            ("1000 2000\n4000 8000\n9000 18000", 2),
            ("0 1\n50000 50001\n100000 100000", 2),
            ("12345 23456\n34567 45678\n56789 67900", 2),
            ("100 200\n100000 99999\n50050 50100", 2),
            ("99999 0\n66666 33333\n33333 66666", 2),
            ("100000 100000\n50000 50000\n0 1", 2),
        ],
    },

    # 3. LH055
    {
        "id": "LH055",
        "title": "Đếm ô bàn cờ chẵn chứa số lẻ",
        "filename": "OCHANGIATRILE.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Giờ ra chơi tại Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "câu lạc bộ Cờ vua tổ chức trò chơi giải mật thư trên một bảng "
            "lưới ô vuông kích thước M hàng và N cột, đánh số hàng từ 1 đến M "
            "và cột từ 1 đến N. Trên mỗi ô, ban tổ chức ghi một con số nguyên "
            "dương bí mật. Để mở chiếc hộp kho báu nhỏ, bạn Thảo Vy phải đếm "
            "đúng bao nhiêu ô vừa có tổng chỉ số hàng cộng chỉ số cột là số "
            "chẵn, vừa mang bên trong một giá trị là số lẻ."
        ),
        "requirement": (
            "Cho bảng số nguyên dương gồm M hàng và N cột (hàng r từ 1 đến M, "
            "cột c từ 1 đến N). Hãy đếm số lượng ô (r, c) thỏa mãn đồng thời "
            "hai điều kiện: r + c là số chẵn và giá trị a[r][c] là số lẻ."
        ),
        "inputDesc": (
            "Dòng đầu ghi hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng gồm N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số ô thỏa mãn cả hai điều kiện.",
        "constraints": "1 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 10; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 1 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        ],
        "examples": [
            {
                "input": "2 3\n5 4 7\n3 9 2",
                "explanation": (
                    "Các ô có tổng hàng cộng cột chẵn là (1, 1) mang số 5, (1, 3) mang số 7 và (2, 2) mang số 9. "
                    "Cả ba giá trị 5, 7 và 9 đều là số lẻ nên đều đạt yêu cầu. "
                    "Tổng số ô đếm được bằng 3."
                ),
            },
            {
                "input": "3 2\n4 7\n5 8\n9 3",
                "explanation": (
                    "Những vị trí có r + c chẵn gồm (1, 1) chứa 4, (2, 2) chứa 8 và (3, 1) chứa 9. "
                    "Trong ba ô này chỉ duy nhất ô (3, 1) mang số lẻ là 9, hai ô còn lại là số chẵn. "
                    "Vì vậy số ô hợp lệ bằng 1."
                ),
            },
        ],
        "steps": [
            "Đọc hai kích thước M, N và khởi tạo biến dem = 0.",
            "Duyệt từng hàng r từ 1 đến M, đọc danh sách N phần tử của hàng đó.",
            "Với mỗi cột c từ 1 đến N, kiểm tra đồng thời (r + c) % 2 == 0 và giá trị phần tử chia 2 dư 1; nếu đúng thì tăng dem thêm 1.",
            "Kết thúc vòng lặp, in ra tổng số ô dem.",
        ],
        "solution": (
            "# Duyệt từng ô (r, c) theo chỉ số từ 1 và đếm ô có r + c chẵn, giá trị lẻ\n"
            "m, n = map(int, input().split())\n"
            "dem = 0\n"
            "for r in range(1, m + 1):\n"
            "    hang = list(map(int, input().split()))\n"
            "    for c in range(1, n + 1):\n"
            "        if (r + c) % 2 == 0 and hang[c - 1] % 2 == 1:\n"
            "            dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for _ in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3\n5 4 7\n3 9 2", 1),
            ("3 2\n4 7\n5 8\n9 3", 1),
            ("1 1\n2", 1),
            (
                "5 6\n"
                + "\n".join(
                    " ".join(str((i * 11 + j * 5 + 3) % 90 + 1) for j in range(6))
                    for i in range(5)
                ),
                1,
            ),
            (
                "15 18\n"
                + "\n".join(
                    " ".join(str((i * 7 + j * 13 + 1) % 500 + 1) for j in range(18))
                    for i in range(15)
                ),
                2,
            ),
            (
                "25 25\n"
                + "\n".join(
                    " ".join(str(2 * ((i + j) % 100 + 1)) for j in range(25))
                    for i in range(25)
                ),
                2,
            ),
            (
                "30 20\n"
                + "\n".join(
                    " ".join(str((i * 19 + j * 23) % 9999 + 1) for j in range(20))
                    for i in range(30)
                ),
                2,
            ),
            (
                "35 35\n"
                + "\n".join(
                    " ".join(str(9999) for j in range(35))
                    for i in range(35)
                ),
                2,
            ),
            (
                "40 30\n"
                + "\n".join(
                    " ".join(str((i * 31 + j * 17 + 7) % 10000 + 1) for j in range(30))
                    for i in range(40)
                ),
                2,
            ),
            (
                "45 40\n"
                + "\n".join(
                    " ".join(str((i * 41 + j * 29 + 2) % 10000 + 1) for j in range(40))
                    for i in range(45)
                ),
                2,
            ),
        ],
    },

    # 4. LH056
    {
        "id": "LH056",
        "title": "Tâm chữ thập năm ô có tổng lớn nhất",
        "filename": "CHUTHAP5OMAX.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Vườn rau thực nghiệm sau sân Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê được "
            "chia gọn gàng thành M luống ngang và N ô dọc tạo thành bảng chữ nhật M nhân N ô đất. "
            "Mỗi ô ghi lại số cây cải xanh vừa nảy mầm sau đợt mưa xuân. Thầy giáo muốn đặt một "
            "vòi phun sương tự động tại một ô nằm hoàn toàn bên trong bảng để tưới đồng thời ô tâm "
            "và bốn ô kề trên, dưới, trái, phải tạo hình chữ thập năm ô. Vị trí nào đạt tổng số cây "
            "được tưới lớn nhất?"
        ),
        "requirement": (
            "Cho bảng kích thước M x N (M, N >= 3) gồm các số nguyên dương a_ij. Xét các ô tâm (r, c) "
            "với 2 <= r <= M - 1 và 2 <= c <= N - 1, tổng chữ thập của ô là tổng 5 ô gồm chính nó và "
            "4 ô kề cạnh. Tìm tổng lớn nhất cùng tọa độ (r, c) đạt tổng đó (bằng nhau ưu tiên r nhỏ, rồi c nhỏ)."
        ),
        "inputDesc": (
            "Dòng đầu ghi hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng gồm N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra ba số nguyên trên một dòng: tổng lớn nhất, chỉ số hàng r và chỉ số cột c (đánh số từ 1).",
        "constraints": "3 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 3 <= M, N <= 10; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 3 <= M, N <= 200; 1 <= a_ij <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 3\n1 2 3\n4 5 6\n7 8 9",
                "explanation": (
                    "Bảng 3 x 3 chỉ có duy nhất một ô tâm hợp lệ nằm ở hàng 2, cột 2 mang giá trị 5. "
                    "Bốn ô kề cạnh của nó là 2, 8, 4 và 6 nên tổng hình chữ thập bằng 5 + 2 + 8 + 4 + 6 = 25. "
                    "Kết quả in ra là 25 2 2."
                ),
            },
            {
                "input": "3 4\n2 9 1 3\n4 8 7 6\n1 5 9 2",
                "explanation": (
                    "Ô tâm (2, 2) có tổng chữ thập là 8 + 9 + 5 + 4 + 7 = 33, còn ô tâm (2, 3) có tổng 7 + 1 + 9 + 8 + 6 = 31. "
                    "Tổng lớn nhất đạt 33 tại hàng 2, cột 2 nên đáp án là 33 2 2."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước M, N và lưu toàn bộ bảng vào danh sách hai chiều bang.",
            "Khởi tạo tổng lớn nhất best = -1 cùng tọa độ tối ưu best_r = 1, best_c = 1.",
            "Duyệt từng ô bên trong theo thứ tự hàng i từ 1 đến M - 2 và cột j từ 1 đến N - 2 để tự động ưu tiên hàng nhỏ rồi cột nhỏ.",
            "Tính tổng 5 ô chữ thập bang[i][j] + bang[i-1][j] + bang[i+1][j] + bang[i][j-1] + bang[i][j+1], cập nhật khi lớn hơn chặt rồi in best, best_r, best_c.",
        ],
        "solution": (
            "# Duyệt mọi ô bên trong (không thuộc viền) để tìm chữ thập 5 ô có tổng lớn nhất\n"
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for _ in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "best = -1\n"
            "best_r = 2\n"
            "best_c = 2\n"
            "for i in range(1, m - 1):\n"
            "    for j in range(1, n - 1):\n"
            "        tong = bang[i][j] + bang[i - 1][j] + bang[i + 1][j] + bang[i][j - 1] + bang[i][j + 1]\n"
            "        if tong > best:\n"
            "            best = tong\n"
            "            best_r = i + 1\n"
            "            best_c = j + 1\n"
            "print(best, best_r, best_c)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for _ in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 3\n1 2 3\n4 5 6\n7 8 9", 1),
            ("3 4\n2 9 1 3\n4 8 7 6\n1 5 9 2", 1),
            ("4 4\n5 5 5 5\n5 9 5 5\n5 5 9 5\n5 5 5 5", 1),
            (
                "6 6\n"
                + "\n".join(
                    " ".join(str((i * 13 + j * 7 + 5) % 95 + 1) for j in range(6))
                    for i in range(6)
                ),
                1,
            ),
            (
                "15 15\n"
                + "\n".join(
                    " ".join(str((i * 29 + j * 17 + 3) % 1000 + 1) for j in range(15))
                    for i in range(15)
                ),
                2,
            ),
            (
                "20 25\n"
                + "\n".join(
                    " ".join(str((i * 37 + j * 41 + 9) % 5000 + 1) for j in range(25))
                    for i in range(20)
                ),
                2,
            ),
            (
                "30 30\n"
                + "\n".join(
                    " ".join(str((i * 53 + j * 19 + 11) % 9999 + 1) for j in range(30))
                    for i in range(30)
                ),
                2,
            ),
            (
                "35 25\n"
                + "\n".join(
                    " ".join(str(10000 if (i == 12 and j == 14) else (i + j) % 500 + 1) for j in range(25))
                    for i in range(35)
                ),
                2,
            ),
            (
                "40 40\n"
                + "\n".join(
                    " ".join(str((i * 71 + j * 67 + 1) % 10000 + 1) for j in range(40))
                    for i in range(40)
                ),
                2,
            ),
            (
                "45 35\n"
                + "\n".join(
                    " ".join(str((i * 89 + j * 43 + 7) % 10000 + 1) for j in range(35))
                    for i in range(45)
                ),
                2,
            ),
        ],
    },

    # 5. LH057
    {
        "id": "LH057",
        "title": "Lật ngược bảng số theo chiều dọc",
        "filename": "LATDOCMT.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Câu lạc bộ Tin học Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê đang "
            "xây dựng mô phỏng gương phản chiếu mặt nước sông Hàn cho ngày hội "
            "STEM cấp trường. Bức tranh điểm ảnh đơn giản được biểu diễn bằng "
            "một bảng gồm M hàng và N cột, mỗi ô lưu một mã màu là số nguyên "
            "dương. Khi nhìn ảnh phản chiếu xuống mặt nước phía dưới, hàng cuối "
            "cùng của bức tranh sẽ đảo lên đầu tiên và hàng đầu tiên sẽ chuyển "
            "xuống cuối cùng, còn thứ tự các cột trong từng hàng vẫn giữ nguyên. "
            "Bạn Bảo Châu cần tạo nhanh bảng mã màu sau khi lật dọc."
        ),
        "requirement": (
            "Cho bảng số kích thước M x N. Hãy lật ngược bảng theo chiều dọc "
            "(đảo thứ tự các hàng từ dưới lên trên, giữ nguyên thứ tự các số "
            "trong mỗi hàng) và in ra bảng kết quả."
        ),
        "inputDesc": (
            "Dòng đầu ghi hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng gồm N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra M dòng, mỗi dòng gồm N số nguyên dương của bảng sau khi lật dọc.",
        "constraints": "2 <= M, N <= 50; 1 <= a_ij <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 5; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 2 <= M, N <= 50; 1 <= a_ij <= 10^5.",
        ],
        "examples": [
            {
                "input": "2 3\n1 2 3\n4 5 6",
                "explanation": (
                    "Bảng ban đầu có hàng 1 là 1 2 3 và hàng 2 là 4 5 6. "
                    "Khi lật dọc từ dưới lên trên, hàng 2 được đưa lên dòng đầu còn hàng 1 chuyển xuống dòng cuối. "
                    "Kết quả in ra lần lượt là 4 5 6 và 1 2 3."
                ),
            },
            {
                "input": "3 2\n10 20\n30 40\n50 60",
                "explanation": (
                    "Ba hàng của bảng gốc theo thứ tự là (10, 20), (30, 40) và (50, 60). "
                    "Đảo ngược thứ tự hàng sẽ giữ hàng giữa (30, 40) ở nguyên vị trí và hoán đổi hàng đầu với hàng cuối. "
                    "Bảng mới gồm ba dòng 50 60, 30 40 và 10 20."
                ),
            },
        ],
        "steps": [
            "Đọc hai kích thước M, N và lưu lần lượt M hàng vào danh sách bang.",
            "Duyệt chỉ số hàng i lùi từ M - 1 về 0 bằng range(m - 1, -1, -1).",
            "Với mỗi hàng bang[i], chuyển từng số sang xâu bằng map(str, ...) rồi nối bằng dấu cách và in ra màn hình.",
        ],
        "solution": (
            "# Lưu toàn bộ các hàng rồi in ngược từ hàng cuối lên hàng đầu\n"
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for _ in range(m):\n"
            "    hang = list(map(int, input().split()))\n"
            "    bang.append(hang)\n"
            "for i in range(m - 1, -1, -1):\n"
            "    print(' '.join(map(str, bang[i])))"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for _ in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3\n1 2 3\n4 5 6", 1),
            ("3 2\n10 20\n30 40\n50 60", 1),
            ("4 4\n1 2 3 4\n5 6 7 8\n9 10 11 12\n13 14 15 16", 1),
            ("5 3\n9 8 7\n6 5 4\n3 2 1\n10 20 30\n40 50 60", 1),
            (
                "8 6\n"
                + "\n".join(
                    " ".join(str((i * 17 + j * 9 + 1) % 500 + 1) for j in range(6))
                    for i in range(8)
                ),
                2,
            ),
            (
                "12 10\n"
                + "\n".join(
                    " ".join(str((i * 31 + j * 13 + 2) % 2000 + 1) for j in range(10))
                    for i in range(12)
                ),
                2,
            ),
            (
                "20 15\n"
                + "\n".join(
                    " ".join(str((i * 47 + j * 29 + 5) % 10000 + 1) for j in range(15))
                    for i in range(20)
                ),
                2,
            ),
            (
                "25 25\n"
                + "\n".join(
                    " ".join(str((i * 61 + j * 37 + 11) % 50000 + 1) for j in range(25))
                    for i in range(25)
                ),
                2,
            ),
            (
                "35 20\n"
                + "\n".join(
                    " ".join(str((i * 73 + j * 41 + 3) % 99999 + 1) for j in range(20))
                    for i in range(35)
                ),
                2,
            ),
            (
                "40 30\n"
                + "\n".join(
                    " ".join(str((i * 97 + j * 53 + 7) % 100000 + 1) for j in range(30))
                    for i in range(40)
                ),
                2,
            ),
        ],
    },

    # 6. LH058
    {
        "id": "LH058",
        "title": "Đếm điểm nguyên trên đường chéo trong hình chữ nhật",
        "filename": "OHCNDUONGCHEO.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên tấm bản đồ quy hoạch khu đô thị sinh thái gần sông Cổ Cò "
            "tại phường Hòa Xuân, bạn Nhật Minh cùng anh trai nghiên cứu một "
            "hệ trục tọa độ ô lưới rất lớn. Một khu công viên hình chữ nhật "
            "bao gồm mọi điểm có hoành độ x nằm từ X1 đến X2 và tung độ y nằm "
            "từ Y1 đến Y2. Có một tuyến đường đi bộ lát đá chạy thẳng xuyên "
            "chéo qua tất cả các mốc nguyên có hoành độ đúng bằng tung độ. "
            "Nhật Minh muốn xác định nhanh có bao nhiêu cột đèn mốc nguyên "
            "nằm đồng thời trên tuyến đường chéo ấy và bên trong công viên."
        ),
        "requirement": (
            "Cho hình chữ nhật nguyên gồm các điểm (x, y) thỏa mãn "
            "X1 <= x <= X2 và Y1 <= y <= Y2. Hãy đếm số điểm có tọa độ nguyên "
            "thuộc hình chữ nhật và nằm đúng trên đường chéo chính x = y."
        ),
        "inputDesc": (
            "Dòng đầu ghi hai số nguyên không âm X1, X2. "
            "Dòng thứ hai ghi hai số nguyên không âm Y1, Y2."
        ),
        "outputDesc": "In ra một số nguyên là số điểm nguyên (x, x) nằm trong hình chữ nhật.",
        "constraints": "0 <= X1 <= X2 <= 10^12; 0 <= Y1 <= Y2 <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 0 <= X1 <= X2 <= 1000; 0 <= Y1 <= Y2 <= 1000.",
            "Subtest 2 (60%): 0 <= X1 <= X2 <= 10^12; 0 <= Y1 <= Y2 <= 10^12.",
        ],
        "examples": [
            {
                "input": "2 8\n5 10",
                "explanation": (
                    "Điểm (x, x) thuộc hình chữ nhật khi x vừa nằm trong đoạn [2, 8] vừa nằm trong đoạn [5, 10]. "
                    "Phần giao của hai đoạn này là đoạn [5, 8], gồm bốn giá trị nguyên là 5, 6, 7 và 8. "
                    "Do đó có đúng 4 điểm nguyên thỏa mãn."
                ),
            },
            {
                "input": "1 6\n2 4",
                "explanation": (
                    "Đoạn [2, 4] nằm trọn bên trong đoạn [1, 6] nên giao của chúng là [2, 4]. "
                    "Các điểm trên đường chéo thuộc hình chữ nhật là (2, 2), (3, 3) và (4, 4). "
                    "Số lượng điểm đếm được bằng 4 - 2 + 1 = 3."
                ),
            },
        ],
        "steps": [
            "Đọc hai đoạn tọa độ [X1, X2] và [Y1, Y2].",
            "Nhận xét điểm (x, x) thuộc hình chữ nhật khi và chỉ khi x thuộc cả [X1, X2] lẫn [Y1, Y2], tức nằm trong đoạn giao [max(X1, Y1), min(X2, Y2)].",
            "Tính dau = max(X1, Y1) và cuoi = min(X2, Y2); nếu dau <= cuoi thì kết quả là cuoi - dau + 1, ngược lại là 0.",
        ],
        "solution": (
            "# Giao hai đoạn [X1, X2] và [Y1, Y2] để đếm trực tiếp trong O(1)\n"
            "x1, x2 = map(int, input().split())\n"
            "y1, y2 = map(int, input().split())\n"
            "dau = max(x1, y1)\n"
            "cuoi = min(x2, y2)\n"
            "if dau <= cuoi:\n"
            "    print(cuoi - dau + 1)\n"
            "else:\n"
            "    print(0)"
        ),
        "starterCode": (
            "x1, x2 = map(int, input().split())\n"
            "y1, y2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 8\n5 10", 1),
            ("1 6\n2 4", 1),
            ("0 50\n60 100", 1),
            ("500 500\n500 500", 1),
            ("0 1000000000000\n0 1000000000000", 2),
            ("123456789012 987654321098\n500000000000 999999999999", 2),
            ("10000000000 20000000000\n20000000001 30000000000", 2),
            ("300000000000 700000000000\n100000000000 300000000000", 2),
            ("456789123456 856789123456\n556789123456 756789123456", 2),
            ("999999999990 1000000000000\n999999999995 1000000000000", 2),
        ],
    },

    # 7. LH059
    {
        "id": "LH059",
        "title": "Diện tích hình vuông nhỏ nhất bao trọn các điểm",
        "filename": "HINHVUONGBAO.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại khu vườn ươm sinh học gần chân núi ở xã Hòa Vang, đoàn học "
            "sinh lớp 5 tham quan mô hình nhà kính thông minh. Có N cây giống "
            "quý được trồng tại các vị trí nguyên (x_i, y_i) trên khu đất rộng "
            "lớn. Để che chắn gió mùa đồng đều, ban quản lý dự định dựng một "
            "mái vòm hình vuông có bốn cạnh song song với hai trục Đông - Tây "
            "và Nam - Bắc sao cho toàn bộ N gốc cây đều nằm bên trong hoặc "
            "ngay trên viền mái vòm. Bạn Phúc Khang muốn tìm diện tích nhỏ "
            "nhất có thể của mái vòm hình vuông ấy."
        ),
        "requirement": (
            "Cho tọa độ nguyên (x_i, y_i) của N điểm trên mặt phẳng. Hãy tìm "
            "diện tích nhỏ nhất của một hình vuông có các cạnh song song với "
            "hai trục tọa độ chứa toàn bộ N điểm đã cho."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "N dòng tiếp theo, dòng thứ i ghi hai số nguyên không âm x_i và y_i."
        ),
        "outputDesc": "In ra một số nguyên là diện tích nhỏ nhất của hình vuông bao phủ.",
        "constraints": "2 <= N <= 10^5; 0 <= x_i, y_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 0 <= x_i, y_i <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 0 <= x_i, y_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "3\n1 2\n4 6\n3 3",
                "explanation": (
                    "Hoành độ trải từ 1 đến 4 nên cần chiều ngang ít nhất là 4 - 1 = 3. "
                    "Tung độ trải từ 2 đến 6 nên cần chiều dọc ít nhất là 6 - 2 = 4. "
                    "Vì mái vòm là hình vuông, độ dài cạnh tối thiểu là max(3, 4) = 4 và diện tích bằng 4 * 4 = 16."
                ),
            },
            {
                "input": "4\n2 5\n9 5\n5 8\n4 2",
                "explanation": (
                    "Khoảng trải theo trục hoành là 9 - 2 = 7, còn theo trục tung là 8 - 2 = 6. "
                    "Để bao trọn cả hai chiều, cạnh hình vuông nhỏ nhất phải bằng 7. "
                    "Diện tích hình vuông tương ứng là 7 * 7 = 49."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng điểm N và đọc tọa độ điểm đầu tiên để khởi tạo min_x, max_x, min_y, max_y.",
            "Duyệt lần lượt N - 1 điểm còn lại, cập nhật giá trị nhỏ nhất và lớn nhất cho cả hoành độ x lẫn tung độ y.",
            "Tính độ trải ngang rong = max_x - min_x và độ trải dọc cao = max_y - min_y.",
            "Lấy cạnh hình vuông canh = max(rong, cao) rồi in diện tích canh * canh.",
        ],
        "solution": (
            "# Tìm khung chữ nhật bao nhỏ nhất rồi lấy cạnh lớn hơn bình phương\n"
            "n = int(input())\n"
            "x0, y0 = map(int, input().split())\n"
            "min_x = x0\n"
            "max_x = x0\n"
            "min_y = y0\n"
            "max_y = y0\n"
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
            "canh = max(max_x - min_x, max_y - min_y)\n"
            "print(canh * canh)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "diem = []\n"
            "for _ in range(n):\n"
            "    x, y = map(int, input().split())\n"
            "    diem.append((x, y))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n1 2\n4 6\n3 3", 1),
            ("4\n2 5\n9 5\n5 8\n4 2", 1),
            ("2\n50 50\n50 50", 1),
            (
                "20\n"
                + "\n".join(
                    f"{(i * 47 + 13) % 900} {(i * 83 + 29) % 950}"
                    for i in range(20)
                ),
                1,
            ),
            ("2\n0 0\n1000000000 0", 2),
            ("3\n100000000 200000000\n900000000 250000000\n400000000 950000000", 2),
            (
                "200\n"
                + "\n".join(
                    f"{(i * 1234567 + 11) % 1000000000} {(i * 7654321 + 37) % 1000000000}"
                    for i in range(200)
                ),
                2,
            ),
            (
                "500\n"
                + "\n".join(
                    f"{(i * 999983 + 5) % 900000000 + 50000000} {(i * 555557 + 19) % 400000000}"
                    for i in range(500)
                ),
                2,
            ),
            (
                "800\n"
                + "\n".join(
                    f"{1000000000 - i * 1000} {i * 1200000}"
                    for i in range(800)
                ),
                2,
            ),
            (
                "1200\n"
                + "\n".join(
                    f"{(i * 888887 + 101) % 1000000001} {(i * 777773 + 202) % 1000000001}"
                    for i in range(1200)
                ),
                2,
            ),
        ],
    },

    # ==================== NHÓM MO-PHONG (7 BÀI) ====================

    # 8. MP053
    {
        "id": "MP053",
        "title": "Theo dõi phần trăm pin máy tính bảng",
        "filename": "PINDIENTHOAI.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, bạn Ngọc Hân ở phường Liên Chiểu dùng chiếc máy "
            "tính bảng học trực tuyến với mức pin đầy 100 phần trăm ngay lúc "
            "bật máy. Trong cả ngày diễn ra N phiên hoạt động nối tiếp nhau: "
            "phiên ký hiệu D là lúc dùng máy làm pin giảm x phần trăm nhưng "
            "không bao giờ tụt xuống dưới 0, còn phiên ký hiệu S là lúc cắm "
            "sạc giúp pin tăng thêm x phần trăm nhưng không bao giờ vượt quá "
            "100. Cuối ngày, Ngọc Hân muốn kiểm tra lại mức pin hiện còn của "
            "chiếc máy tính bảng."
        ),
        "requirement": (
            "Biết mức pin ban đầu là 100. Qua N phiên có dạng 'D x' (giảm x, "
            "tối thiểu là 0) hoặc 'S x' (tăng x, tối đa là 100), hãy tính mức "
            "pin còn lại sau khi kết thúc tất cả N phiên."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "N dòng tiếp theo, mỗi dòng gồm một ký tự D hoặc S và một số nguyên dương x cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên từ 0 đến 100 là mức pin cuối cùng.",
        "constraints": "1 <= N <= 10^4; 1 <= x <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= x <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= x <= 100.",
        ],
        "examples": [
            {
                "input": "4\nD 35\nD 40\nS 20\nD 10",
                "explanation": (
                    "Bắt đầu từ 100, sau hai phiên dùng 35 và 40 thì pin giảm xuống còn 65 rồi 25. "
                    "Phiên sạc thêm 20 đưa pin lên 45, sau đó phiên dùng 10 giảm pin về 35. "
                    "Mức pin cuối ngày là 35."
                ),
            },
            {
                "input": "3\nD 60\nS 80\nD 25",
                "explanation": (
                    "Từ 100 dùng mất 60 thì pin còn 40. "
                    "Tiếp theo sạc thêm 80 sẽ lên 120 nhưng máy đầy tối đa ở 100 nên pin dừng tại 100. "
                    "Cuối cùng dùng thêm 25 nên pin còn lại 75."
                ),
            },
        ],
        "steps": [
            "Đọc số phiên N và khởi tạo biến pin = 100.",
            "Lặp N lần: đọc ký tự hành động loai và số phần trăm x trên mỗi dòng.",
            "Nếu loai là 'D' thì trừ x và đặt pin = 0 nếu bị âm; nếu loai là 'S' thì cộng x và đặt pin = 100 nếu vượt 100.",
            "Sau N phiên, in ra giá trị cuối cùng của biến pin.",
        ],
        "solution": (
            "# Mô phỏng mức pin ban đầu 100 và chặn trong đoạn [0, 100] sau mỗi phiên\n"
            "n = int(input())\n"
            "pin = 100\n"
            "for _ in range(n):\n"
            "    phan = input().split()\n"
            "    loai = phan[0]\n"
            "    x = int(phan[1])\n"
            "    if loai == 'D':\n"
            "        pin -= x\n"
            "        if pin < 0:\n"
            "            pin = 0\n"
            "    else:\n"
            "        pin += x\n"
            "        if pin > 100:\n"
            "            pin = 100\n"
            "print(pin)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "phien = []\n"
            "for _ in range(n):\n"
            "    phan = input().split()\n"
            "    phien.append((phan[0], int(phan[1])))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\nD 35\nD 40\nS 20\nD 10", 1),
            ("3\nD 60\nS 80\nD 25", 1),
            ("3\nD 80\nD 50\nS 15", 1),
            ("2\nD 100\nD 20", 1),
            (
                "100\n"
                + "\n".join(
                    f"{'D' if i % 3 != 0 else 'S'} {(i * 17 + 9) % 45 + 1}"
                    for i in range(100)
                ),
                2,
            ),
            (
                "250\n"
                + "\n".join(
                    f"{'S' if i % 2 == 0 else 'D'} {(i * 23 + 11) % 60 + 5}"
                    for i in range(250)
                ),
                2,
            ),
            (
                "500\n"
                + "\n".join(
                    f"{'D' if i % 4 != 3 else 'S'} {(i * 13 + 7) % 80 + 1}"
                    for i in range(500)
                ),
                2,
            ),
            (
                "800\n"
                + "\n".join(
                    f"{'D' if i % 2 == 0 else 'S'} {(i * 31 + 3) % 100 + 1}"
                    for i in range(800)
                ),
                2,
            ),
            (
                "1000\n"
                + "\n".join(
                    f"{'S' if i == 999 else 'D'} {50 if i < 999 else 37}"
                    for i in range(1000)
                ),
                2,
            ),
            (
                "1500\n"
                + "\n".join(
                    f"{'D' if i % 5 in (0, 2, 4) else 'S'} {(i * 29 + 19) % 90 + 1}"
                    for i in range(1500)
                ),
                2,
            ),
        ],
    },

    # 9. MP054
    {
        "id": "MP054",
        "title": "Tính tổng điểm thi đấu bài số",
        "filename": "SODIEMHAIBAN.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Giờ sinh hoạt lớp 4B Trường Tiểu học Huỳnh Ngọc Huệ, phường Ngũ Hành "
            "Sơn, hai bạn An và Bình cùng tham gia trò chơi rút thẻ bài điểm "
            "gồm N ván đấu liên tiếp. Ở ván thứ i, thẻ của An ghi số nguyên "
            "dương a_i còn thẻ của Bình ghi số nguyên dương b_i. Theo luật "
            "chơi cô giáo đặt ra, bạn nào rút được số lớn hơn sẽ cộng 2 điểm "
            "vào bảng thành tích, nếu hai số bằng nhau thì mỗi bạn được cộng "
            "1 điểm. Sau N ván sôi nổi, cả lớp muốn biết tổng điểm chung cuộc "
            "của An và Bình."
        ),
        "requirement": (
            "Cho N cặp số nguyên dương (a_i, b_i) là điểm rút thẻ của An và "
            "Bình qua N ván. Mỗi ván ai lớn hơn được 2 điểm, hòa thì mỗi bạn "
            "được 1 điểm. Hãy tính tổng điểm cuối cùng của An và của Bình."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "N dòng tiếp theo, dòng thứ i ghi hai số nguyên dương a_i và b_i cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách là tổng điểm của An và tổng điểm của Bình.",
        "constraints": "1 <= N <= 10^4; 1 <= a_i, b_i <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= a_i, b_i <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= a_i, b_i <= 1000.",
        ],
        "examples": [
            {
                "input": "4\n8 5\n4 4\n3 9\n7 2",
                "explanation": (
                    "An thắng ở ván 1 (8 > 5) và ván 4 (7 > 2) nên được 4 điểm, hòa ở ván 2 (4 = 4) thêm 1 điểm thành 5 điểm. "
                    "Bình thắng ở ván 3 (9 > 3) được 2 điểm và hòa ở ván 2 thêm 1 điểm thành 3 điểm. "
                    "Tổng điểm chung cuộc của hai bạn là 5 và 3."
                ),
            },
            {
                "input": "3\n6 9\n5 5\n7 8",
                "explanation": (
                    "Ở ván 1 và ván 3, Bình đều có số lớn hơn nên thu về 2 + 2 = 4 điểm. "
                    "Ván 2 hai bạn rút cùng số 5 nên mỗi người cộng thêm 1 điểm. "
                    "Kết thúc ba ván, An được 1 điểm còn Bình được 5 điểm."
                ),
            },
        ],
        "steps": [
            "Đọc số ván đấu N và khởi tạo diem_an = 0, diem_binh = 0.",
            "Lặp N lần, đọc cặp giá trị a, b của từng ván.",
            "So sánh a và b: nếu a > b cộng 2 cho An, nếu a < b cộng 2 cho Bình, ngược lại cộng 1 cho cả hai bạn.",
            "In ra diem_an và diem_binh cách nhau bởi một dấu cách.",
        ],
        "solution": (
            "# Duyệt từng ván và cộng điểm thắng (+2) hoặc hòa (+1) cho hai bạn\n"
            "n = int(input())\n"
            "diem_an = 0\n"
            "diem_binh = 0\n"
            "for _ in range(n):\n"
            "    a, b = map(int, input().split())\n"
            "    if a > b:\n"
            "        diem_an += 2\n"
            "    elif a < b:\n"
            "        diem_binh += 2\n"
            "    else:\n"
            "        diem_an += 1\n"
            "        diem_binh += 1\n"
            "print(diem_an, diem_binh)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "van = []\n"
            "for _ in range(n):\n"
            "    a, b = map(int, input().split())\n"
            "    van.append((a, b))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n8 5\n4 4\n3 9\n7 2", 1),
            ("3\n6 9\n5 5\n7 8", 1),
            ("1\n50 50", 1),
            (
                "20\n"
                + "\n".join(
                    f"{(i * 11 + 5) % 90 + 1} {(i * 17 + 3) % 90 + 1}"
                    for i in range(20)
                ),
                1,
            ),
            (
                "100\n"
                + "\n".join(
                    f"{(i * 29 + 7) % 1000 + 1} {(i * 31 + 13) % 1000 + 1}"
                    for i in range(100)
                ),
                2,
            ),
            (
                "300\n"
                + "\n".join(
                    f"{(i * 43 + 1) % 500 + 1} {(i * 43 + 1) % 500 + 1 if i % 4 == 0 else (i * 19 + 9) % 500 + 1}"
                    for i in range(300)
                ),
                2,
            ),
            (
                "500\n"
                + "\n".join(
                    f"{1000 - i} {i + 1}"
                    for i in range(500)
                ),
                2,
            ),
            (
                "800\n"
                + "\n".join(
                    f"{(i * 53 + 11) % 1000 + 1} {(i * 61 + 17) % 1000 + 1}"
                    for i in range(800)
                ),
                2,
            ),
            (
                "1000\n"
                + "\n".join(
                    f"{(i * 7 + 1) % 20 + 1} {(i * 13 + 3) % 20 + 1}"
                    for i in range(1000)
                ),
                2,
            ),
            (
                "1500\n"
                + "\n".join(
                    f"{(i * 97 + 23) % 1000 + 1} {(i * 89 + 41) % 1000 + 1}"
                    for i in range(1500)
                ),
                2,
            ),
        ],
    },

    # 10. MP055
    {
        "id": "MP055",
        "title": "So sánh lượt đi lên và đi xuống của thang máy",
        "filename": "LENXUONGTHANG.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Chiều thứ bảy, bạn Gia Khánh theo mẹ đến thư viện tòa nhà văn "
            "hóa mới ở phường Hải Châu và rất thích thú quan sát bảng đèn báo "
            "tầng của chiếc thang máy tự động. Lúc bắt đầu ghi chép, thang máy "
            "đang dừng ngay tại tầng 1. Trong suốt một giờ tiếp theo, thang "
            "máy lần lượt di chuyển thẳng đến N tầng theo danh sách yêu cầu "
            "t_1, t_2, ..., t_N (nếu tầng yêu cầu trùng tầng hiện tại thì "
            "thang đứng yên không tính lượt). Gia Khánh muốn so sánh xem số "
            "lượt đi lên hay số lượt đi xuống nhiều hơn."
        ),
        "requirement": (
            "Thang máy bắt đầu ở tầng 1 và lần lượt di chuyển tới N tầng "
            "t_1, t_2, ..., t_N. Hãy đếm số lượt đi lên (t_i > tầng hiện tại) "
            "và số lượt đi xuống (t_i < tầng hiện tại). In LEN nếu đi lên "
            "nhiều hơn, XUONG nếu đi xuống nhiều hơn, hoặc BANG nếu bằng nhau."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "Dòng thứ hai ghi N số nguyên dương t_1, ..., t_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra đúng một từ: LEN, XUONG hoặc BANG.",
        "constraints": "1 <= N <= 10^4; 1 <= t_i <= 50.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= t_i <= 20.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= t_i <= 50.",
        ],
        "examples": [
            {
                "input": "5\n4 7 5 9 6",
                "explanation": (
                    "Xuất phát từ tầng 1, thang máy đi lên ở các bước 1->4, 4->7, 5->9 (3 lượt lên) "
                    "và đi xuống ở các bước 7->5, 9->6 (2 lượt xuống). "
                    "Do 3 lớn hơn 2 nên đáp án là LEN."
                ),
            },
            {
                "input": "4\n8 5 3 1",
                "explanation": (
                    "Thang máy chỉ đi lên đúng 1 lượt từ tầng 1 lên tầng 8. "
                    "Sau đó thang đi xuống liên tiếp 3 lượt là 8->5, 5->3 và 3->1. "
                    "Số lượt xuống nhiều hơn số lượt lên nên in XUONG."
                ),
            },
        ],
        "steps": [
            "Đọc số yêu cầu N và danh sách tầng t.",
            "Khởi tạo vị trí hiện tại tang_hien_tai = 1 cùng hai biến đếm len_cnt = 0 và xuong_cnt = 0.",
            "Duyệt từng tầng đích x trong danh sách: nếu x > tang_hien_tai tăng len_cnt, nếu x < tang_hien_tai tăng xuong_cnt, sau đó cập nhật tang_hien_tai = x.",
            "So sánh len_cnt và xuong_cnt để in ra LEN, XUONG hoặc BANG.",
        ],
        "solution": (
            "# Theo dõi tầng hiện tại bắt đầu từ tầng 1 và đếm số lượt lên, lượt xuống\n"
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "hien_tai = 1\n"
            "dem_len = 0\n"
            "dem_xuong = 0\n"
            "for tang in ds:\n"
            "    if tang > hien_tai:\n"
            "        dem_len += 1\n"
            "    elif tang < hien_tai:\n"
            "        dem_xuong += 1\n"
            "    hien_tai = tang\n"
            "if dem_len > dem_xuong:\n"
            "    print('LEN')\n"
            "elif dem_len < dem_xuong:\n"
            "    print('XUONG')\n"
            "else:\n"
            "    print('BANG')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n4 7 5 9 6", 1),
            ("4\n8 5 3 1", 1),
            ("5\n5 5 2 8 3", 1),
            ("3\n1 1 1", 1),
            ("200\n" + " ".join(str((i * 7 + 3) % 50 + 1) for i in range(200)), 2),
            ("300\n" + " ".join(str(50 - (i % 50)) for i in range(300)), 2),
            ("400\n" + " ".join(str((i % 25) + 1) for i in range(400)), 2),
            ("600\n" + " ".join(str(10 if i % 2 == 0 else 5) for i in range(600)), 2),
            ("1000\n" + " ".join(str((i * 19 + 11) % 50 + 1) for i in range(1000)), 2),
            ("1500\n" + " ".join(str((i * 37 + 13) % 50 + 1) for i in range(1500)), 2),
        ],
    },

    # 11. MP056
    {
        "id": "MP056",
        "title": "Đếm số khách rút tiền thành công tại máy ATM",
        "filename": "MAYATM.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu giờ sáng tại phố đi bộ bên sông Hàn thuộc phường An Hải, "
            "chiếc máy ATM vừa được nạp sẵn M nghìn đồng tiền mặt để phục vụ "
            "người dân và phụ huynh đi chợ. Trước máy có N vị khách xếp hàng "
            "theo thứ tự từ 1 đến N, vị khách thứ i muốn rút đúng a_i nghìn "
            "đồng. Khi đến lượt ai, nếu số tiền còn trong máy đủ lớn hơn hoặc "
            "bằng a_i thì máy trả tiền và trừ đi a_i, ngược lại vị khách đó "
            "ra về tay không để người sau tiếp tục giao dịch. Bạn Anh Khoa "
            "muốn tính tổng số khách rút tiền thành công."
        ),
        "requirement": (
            "Cho lượng tiền ban đầu M (nghìn đồng) trong máy ATM và dãy N số "
            "nguyên dương a_1, ..., a_N là số tiền từng khách lần lượt muốn "
            "rút. Nếu tiền còn đủ thì phát tiền và trừ vào M, ngược lại bỏ "
            "qua khách đó. Hãy đếm số khách rút thành công."
        ),
        "inputDesc": (
            "Dòng đầu ghi hai số nguyên dương N và M cách nhau bởi dấu cách. "
            "Dòng thứ hai ghi N số nguyên dương a_1, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số lượng khách hàng rút tiền thành công.",
        "constraints": "1 <= N <= 10^5; 1 <= M, a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= M, a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= M, a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 100\n40 70 35 50 20",
                "explanation": (
                    "Khách 1 rút 40 thành công, máy còn 60 nên khách 2 muốn rút 70 bị bỏ qua. "
                    "Khách 3 rút 35 thành công, máy còn 25 nên khách 4 rút 50 không được, sau đó khách 5 rút 20 thành công và máy còn 5. "
                    "Tổng cộng có 3 khách rút được tiền."
                ),
            },
            {
                "input": "4 50\n30 25 20 10",
                "explanation": (
                    "Khách 1 rút 30 làm máy còn 20, khách 2 cần 25 không đủ nên ra về. "
                    "Khách 3 rút vừa tròn 20 làm máy hết sạch tiền, nên khách 4 không rút được. "
                    "Số khách rút thành công là 2."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, M và danh sách yêu cầu rút tiền a.",
            "Khởi tạo biến tien_con = M và biến thanh_cong = 0.",
            "Duyệt lần lượt từng số tiền x trong danh sách: nếu x <= tien_con thì trừ x khỏi tien_con và tăng thanh_cong thêm 1.",
            "Sau khi duyệt hết N khách, in ra giá trị thanh_cong.",
        ],
        "solution": (
            "# Mô phỏng từng khách theo đúng thứ tự xếp hàng, chỉ trừ tiền khi máy còn đủ\n"
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "tien_con = m\n"
            "thanh_cong = 0\n"
            "for rut in a:\n"
            "    if rut <= tien_con:\n"
            "        tien_con -= rut\n"
            "        thanh_cong += 1\n"
            "print(thanh_cong)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 100\n40 70 35 50 20", 1),
            ("4 50\n30 25 20 10", 1),
            ("3 10\n20 30 40", 1),
            ("30 1500\n" + " ".join(str((i * 73 + 25) % 400 + 10) for i in range(30)), 1),
            ("200 50000\n" + " ".join(str((i * 997 + 100) % 5000 + 50) for i in range(200)), 2),
            ("500 1000000\n" + " ".join(str((i * 1237 + 500) % 10000 + 100) for i in range(500)), 2),
            ("800 500000\n" + " ".join(str(1000000 if i % 3 == 0 else (i * 313 + 7) % 3000 + 1) for i in range(800)), 2),
            ("1000 100000\n" + " ".join(str(1000 - i) for i in range(1000)), 2),
            ("1200 250000\n" + " ".join(str((i * 4099 + 19) % 20000 + 1) for i in range(1200)), 2),
            ("1500 999999\n" + " ".join(str((i * 7919 + 41) % 8000 + 1) for i in range(1500)), 2),
        ],
    },

    # 12. MP057
    {
        "id": "MP057",
        "title": "Gập đôi dãy số từ hai đầu vào giữa",
        "filename": "GAPDOIMANG.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong tiết thực hành thủ công sáng thứ tư ở Trường Tiểu học Huỳnh Ngọc Huệ "
            "Đằng, phường Thanh Khê, cô giáo phát cho mỗi tổ một băng giấy "
            "dài chia thành N ô bằng nhau với N là số chẵn. Trên mỗi ô lần "
            "lượt ghi các số nguyên dương a_1, a_2, ..., a_N. Khi các em gập "
            "đôi băng giấy từ hai mép ngoài chạm khít vào chính giữa, ô thứ "
            "nhất sẽ áp sát ô cuối cùng, ô thứ hai áp sát ô kế cuối và cứ thế "
            "cho tới giữa băng. Bạn Thùy Dung muốn tạo dãy số mới gồm tổng "
            "của từng cặp ô áp sát nhau."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương (N là số chẵn). Hãy gập đôi dãy "
            "từ hai đầu vào giữa để tạo dãy mới gồm N // 2 phần tử, trong đó "
            "phần tử thứ i bằng tổng a[i] + a[N - 1 - i] với i từ 0 đến N // 2 - 1."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương chẵn N. "
            "Dòng thứ hai ghi N số nguyên dương a_1, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra N // 2 số nguyên của dãy mới trên một dòng, cách nhau bởi dấu cách.",
        "constraints": "2 <= N <= 10^4 (N chẵn); 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50 (N chẵn); 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 10^4 (N chẵn); 1 <= a_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "6\n2 5 8 1 4 9",
                "explanation": (
                    "Khi gập đôi dãy 6 phần tử, ba cặp đối xứng lần lượt là (2, 9), (5, 4) và (8, 1). "
                    "Cộng từng cặp ta nhận được 2 + 9 = 11, 5 + 4 = 9 và 8 + 1 = 9. "
                    "Dãy sau khi gập là 11 9 9."
                ),
            },
            {
                "input": "4\n10 20 30 40",
                "explanation": (
                    "Cặp ngoài cùng gồm 10 và 40 có tổng bằng 50. "
                    "Cặp bên trong gồm 20 và 30 cũng có tổng bằng 50. "
                    "Hai số của dãy mới là 50 và 50."
                ),
            },
        ],
        "steps": [
            "Đọc số phần tử chẵn N và danh sách a.",
            "Khởi tạo danh sách rỗng ket_qua và tính nua = N // 2.",
            "Duyệt chỉ số i từ 0 đến nua - 1, tính tổng a[i] + a[N - 1 - i] rồi thêm dạng chuỗi vào ket_qua.",
            "Ghép các phần tử trong ket_qua bằng dấu cách và in ra trên một dòng.",
        ],
        "solution": (
            "# Ghép từng phần tử đầu dãy với phần tử đối xứng cuối dãy rồi cộng lại\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "nua = n // 2\n"
            "ket_qua = []\n"
            "for i in range(nua):\n"
            "    tong_cap = a[i] + a[n - 1 - i]\n"
            "    ket_qua.append(str(tong_cap))\n"
            "print(' '.join(ket_qua))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n2 5 8 1 4 9", 1),
            ("4\n10 20 30 40", 1),
            ("2\n75 125", 1),
            ("20\n" + " ".join(str((i * 19 + 7) % 500 + 1) for i in range(20)), 1),
            ("100\n" + " ".join(str((i * 131 + 17) % 10000 + 1) for i in range(100)), 2),
            ("200\n" + " ".join(str(i + 1) for i in range(200)), 2),
            ("400\n" + " ".join(str((i * 547 + 23) % 50000 + 1) for i in range(400)), 2),
            ("600\n" + " ".join(str(100000) for i in range(600)), 2),
            ("1000\n" + " ".join(str((i * 991 + 5) % 99999 + 1) for i in range(1000)), 2),
            ("1600\n" + " ".join(str((i * 1777 + 31) % 100000 + 1) for i in range(1600)), 2),
        ],
    },

    # 13. MP058
    {
        "id": "MP058",
        "title": "Chiếc thẻ cuối cùng còn lại trên vòng tròn",
        "filename": "THEVONGTRON2.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong ngày hội trại hè trên đồi chè xã Bà Nà, thầy tổng phụ trách xếp N bạn đội viên "
            "đứng thành một vòng tròn theo chiều kim đồng hồ và phát số thứ tự từ 1 đến N. Trò chơi "
            "loại dần bắt đầu từ bạn số 1: cứ giữ lại một bạn rồi mời bạn đứng kế tiếp rời khỏi vòng "
            "tròn, tiếp tục quay vòng đều đặn cho tới khi chỉ còn duy nhất một bạn đứng lại nhận cờ "
            "chiến thắng. Bạn Hải Đăng tò mò muốn biết số thứ tự của bạn thắng cuộc khi N rất lớn."
        ),
        "requirement": (
            "Có N người mang số từ 1 đến N xếp thành vòng tròn. Bắt đầu từ người số 1, lần lượt bỏ qua "
            "một người đang còn trong vòng rồi loại người kế tiếp cho tới khi chỉ còn 1 người. Tìm số "
            "thứ tự của người cuối cùng còn lại."
        ),
        "inputDesc": "Gồm một dòng chứa duy nhất số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là số thứ tự của người cuối cùng còn lại trên vòng tròn.",
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Vòng ban đầu gồm 1, 2, 3, 4, 5: giữ 1 loại 2, giữ 3 loại 4, giữ 5 loại 1, rồi giữ 3 loại 5. "
                    "Người cuối cùng còn lại trên vòng tròn mang số thứ tự 3."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Lượt đầu loại các số chẵn 2, 4, 6 nên vòng còn lại 1, 3, 5. "
                    "Tiếp theo giữ 1 loại 3, rồi giữ 5 loại 1 nên người thắng cuộc là số 5."
                ),
            },
        ],
        "steps": [
            "Nhận xét quy luật Josephus bước 2: khi N là một lũy thừa đúng của 2 thì người số 1 luôn là người cuối cùng còn lại.",
            "Với N bất kỳ, tìm lũy thừa lớn nhất của 2 không vượt quá N bằng vòng lặp nhân đôi p = 1 chừng nào p * 2 <= N.",
            "Sau khi loại đúng (N - p) người đầu tiên (mang các số chẵn 2, 4, ..., 2*(N-p)), vòng chỉ còn đúng p người và lượt mới bắt đầu từ người số 2*(N-p) + 1.",
            "Áp dụng quy luật cho p người, người thắng cuộc chính là 2 * (N - p) + 1 rồi in kết quả.",
        ],
        "solution": (
            "# Áp dụng công thức Josephus bước 2: tìm lũy thừa của 2 lớn nhất không vượt quá N\n"
            "n = int(input())\n"
            "p = 1\n"
            "while p * 2 <= n:\n"
            "    p *= 2\n"
            "ket_qua = 2 * (n - p) + 1\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("5", 1),
            ("6", 1),
            ("1000", 1),
            ("1024", 2),
            ("2026", 2),
            ("1000000", 2),
            ("999999999", 2),
            ("1000000000000", 2),
            ("1000000000000000", 2),
        ],
    },

    # 14. MP059
    {
        "id": "MP059",
        "title": "Thời gian đuổi kịp lần thứ K trên đường chạy tròn",
        "filename": "DUOIKIPK.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sáng sớm tại công viên thể thao bên sông ở phường Hòa Xuân, hai "
            "bạn An và Bình cùng tập chạy bền trên đường chạy hình tròn có "
            "chu vi L mét. Khi tiếng còi xuất phát vang lên, Bình đứng trước "
            "An đúng D mét theo chiều chạy. Cả hai chạy đều cùng một chiều "
            "với vận tốc của An là V1 mét mỗi giây và vận tốc của Bình là V2 "
            "mét mỗi giây, biết An chạy nhanh hơn Bình. Huấn luyện viên muốn "
            "biết số giây nguyên ít nhất để An đuổi kịp Bình đúng lần thứ K."
        ),
        "requirement": (
            "Cho chu vi đường tròn L, khoảng cách xuất phát D (Bình trước An), "
            "vận tốc V1 của An, vận tốc V2 của Bình (V1 > V2) và số lần K. "
            "Hãy tìm số giây nguyên dương ít nhất sao cho tới thời điểm đó "
            "An đã đuổi kịp Bình ít nhất K lần."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên dương L, D, V1, V2, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên dương là số giây nguyên ít nhất cần tìm.",
        "constraints": "2 <= L <= 10^9; 1 <= D < L; 1 <= V2 < V1 <= 10^6; 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= L <= 10^4; 1 <= D < L; 1 <= V2 < V1 <= 1000; 1 <= K <= 10.",
            "Subtest 2 (60%): 2 <= L <= 10^9; 1 <= D < L; 1 <= V2 < V1 <= 10^6; 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "100 30 7 5 2",
                "explanation": (
                    "Để đuổi kịp lần đầu, An cần rút ngắn 30 mét; để đuổi kịp lần thứ 2, An cần chạy hơn Bình thêm một vòng 100 mét nữa, tổng cộng là 30 + 100 = 130 mét. "
                    "Mỗi giây An rút ngắn được 7 - 5 = 2 mét. "
                    "Thời gian cần thiết đúng bằng 130 / 2 = 65 giây."
                ),
            },
            {
                "input": "50 25 9 5 2",
                "explanation": (
                    "Tổng quãng đường An phải chạy nhiều hơn Bình để đuổi kịp lần thứ 2 là 25 + (2 - 1) * 50 = 75 mét. "
                    "Hiệu vận tốc giữa hai bạn bằng 9 - 5 = 4 mét mỗi giây nên cần 75 / 4 = 18.75 giây. "
                    "Làm tròn lên số giây nguyên ít nhất ta thu được 19."
                ),
            },
        ],
        "steps": [
            "Đọc năm số nguyên dương L, D, V1, V2 và K.",
            "Tính tổng khoảng cách tương đối An phải rút ngắn để gặp Bình lần thứ K là quang_duong = D + (K - 1) * L.",
            "Tính vận tốc rút ngắn mỗi giây là hieu_van_toc = V1 - V2.",
            "Áp dụng phép chia làm tròn lên (quang_duong + hieu_van_toc - 1) // hieu_van_toc để tìm số giây nguyên nhỏ nhất rồi in kết quả.",
        ],
        "solution": (
            "# Đuổi kịp lần thứ K cần rút ngắn tổng khoảng cách D + (K - 1) * L với hiệu vận tốc V1 - V2\n"
            "l, d, v1, v2, k = map(int, input().split())\n"
            "quang_duong = d + (k - 1) * l\n"
            "hieu_v = v1 - v2\n"
            "so_giay = (quang_duong + hieu_v - 1) // hieu_v\n"
            "print(so_giay)"
        ),
        "starterCode": (
            "l, d, v1, v2, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100 30 7 5 2", 1),
            ("50 25 9 5 2", 1),
            ("10 1 5 4 1", 1),
            ("10000 9999 200 197 10", 1),
            ("1000000000 999999999 2 1 1000000", 2),
            ("1000000000 500000000 1000000 999999 500000", 2),
            ("400000 123456 5000 1234 1000", 2),
            ("987654321 123456789 1000000 1 999999", 2),
            ("2 1 1000000 999999 1000000", 2),
            ("750000000 250000001 800000 300000 250000", 2),
        ],
    },

    # ==================== NHÓM THUC-TE (7 BÀI) ====================

    # 15. TT053
    {
        "id": "TT053",
        "title": "Tính tiền vé xem phim cho gia đình",
        "filename": "VEPHIMGIADINH.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tối thứ bảy, đại gia đình bạn Minh Khôi ở phường Hải Châu cùng "
            "nhau tới rạp chiếu phim bên bờ sông Hàn để xem bộ phim hoạt hình "
            "mới ra mắt. Đoàn gồm A người lớn với giá vé P nghìn đồng mỗi vé "
            "và B trẻ em với giá Q nghìn đồng mỗi vé. Rạp đang có ưu đãi cuối "
            "tuần: nếu tổng số thành viên trong đoàn từ 5 người trở lên thì "
            "hóa đơn sẽ được giảm ngay D nghìn đồng. Minh Khôi muốn tính nhanh "
            "tổng số tiền gia đình cần thanh toán tại quầy vé."
        ),
        "requirement": (
            "Cho năm số nguyên không âm A, B, P, Q và D (trong đó A, B, P, Q "
            "nguyên dương và D nhỏ hơn tổng tiền ban đầu). Tính tổng số tiền "
            "vé phải trả tính theo đơn vị nghìn đồng sau khi áp dụng ưu đãi "
            "nếu tổng số người từ 5 trở lên."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên A, B, P, Q, D cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên dương là số tiền vé gia đình cần trả (nghìn đồng).",
        "constraints": "1 <= A, B <= 100; 1 <= P, Q <= 10^4; 0 <= D <= 1000; D < A * P + B * Q.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 10; 1 <= P, Q <= 100; 0 <= D <= 100.",
            "Subtest 2 (60%): 1 <= A, B <= 100; 1 <= P, Q <= 10^4; 0 <= D <= 1000.",
        ],
        "examples": [
            {
                "input": "2 3 90 50 40",
                "explanation": (
                    "Tiền vé ban đầu của 2 người lớn và 3 trẻ em là 2 * 90 + 3 * 50 = 180 + 150 = 330 nghìn đồng. "
                    "Do tổng số người là 2 + 3 = 5 nên gia đình được giảm 40 nghìn đồng. "
                    "Số tiền phải thanh toán còn lại là 330 - 40 = 290 nghìn đồng."
                ),
            },
            {
                "input": "2 2 85 45 30",
                "explanation": (
                    "Tiền vé của 2 người lớn và 2 trẻ em là 2 * 85 + 2 * 45 = 170 + 90 = 260 nghìn đồng. "
                    "Tổng số thành viên chỉ có 2 + 2 = 4 người, chưa đủ mức 5 người nên không được giảm giá. "
                    "Gia đình cần trả trọn vẹn 260 nghìn đồng."
                ),
            },
        ],
        "steps": [
            "Đọc năm số nguyên A, B, P, Q và D từ dòng nhập.",
            "Tính tổng tiền vé ban đầu bằng A * P + B * Q và tổng số người bằng A + B.",
            "Nếu tổng số người lớn hơn hoặc bằng 5 thì trừ đi khoản giảm giá D khỏi tổng tiền.",
            "In ra số tiền cuối cùng phải trả.",
        ],
        "solution": (
            "# Tính tiền vé người lớn và trẻ em, trừ giảm giá D nếu đủ từ 5 người\n"
            "a, b, p, q, d = map(int, input().split())\n"
            "tong_tien = a * p + b * q\n"
            "so_nguoi = a + b\n"
            "if so_nguoi >= 5:\n"
            "    tong_tien = tong_tien - d\n"
            "print(tong_tien)"
        ),
        "starterCode": (
            "a, b, p, q, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 90 50 40", 1),
            ("2 2 85 45 30", 1),
            ("1 1 50 30 20", 1),
            ("6 4 100 75 100", 1),
            ("3 1 120 80 50", 2),
            ("4 1 250 150 0", 2),
            ("15 20 1200 800 500", 2),
            ("50 50 5000 3000 1000", 2),
            ("100 100 10000 9500 1000", 2),
            ("2 2 9999 8888 999", 2),
        ],
    },

    # 16. TT054
    {
        "id": "TT054",
        "title": "Xếp trứng gà vào vỉ đầy đủ",
        "filename": "DONGVITRUNG.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, bạn Thảo Nguyên về thăm trang trại của ông bà "
            "ngoại ở xã Hòa Tiến và phụ thu gom trứng gà tươi vào giỏ. "
            "Kiểm tra hết chuồng, Thảo Nguyên đếm được N quả trứng sạch cần "
            "đóng gọn vào các vỉ nhựa, mỗi vỉ chứa đúng K quả để mang ra chợ "
            "sáng. Nếu xếp xong các vỉ đầy mà vẫn còn dư trứng lẻ, bà ngoại "
            "sẽ mua thêm từ hộ bên cạnh cho vừa khít thêm một vỉ nữa. Thảo "
            "Nguyên muốn biết ngay số vỉ đầy hiện có và số quả trứng cần mua "
            "bổ sung."
        ),
        "requirement": (
            "Cho hai số nguyên dương N là số quả trứng hiện có và K là sức "
            "chứa của mỗi vỉ trứng. Hãy tính số vỉ xếp được đầy hoàn toàn và "
            "số quả trứng ít nhất cần mua thêm để không còn quả lẻ nào."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách lần lượt là số vỉ đầy và số quả trứng cần mua thêm.",
        "constraints": "1 <= N <= 10^6; 2 <= K <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000; 2 <= K <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^6; 2 <= K <= 100.",
        ],
        "examples": [
            {
                "input": "25 6",
                "explanation": (
                    "Chia 25 quả trứng vào các vỉ 6 quả ta được 25 // 6 = 4 vỉ đầy và còn lẻ 1 quả. "
                    "Để làm đầy thêm một vỉ nữa từ 1 quả lẻ cần mua bổ sung 6 - 1 = 5 quả trứng. "
                    "Hai giá trị cần tìm lần lượt là 4 và 5."
                ),
            },
            {
                "input": "47 10",
                "explanation": (
                    "Với 47 quả trứng và mỗi vỉ 10 quả, ta đóng đầy được 47 // 10 = 4 vỉ và dư 7 quả lẻ. "
                    "Cần mua thêm 10 - 7 = 3 quả nữa để xếp vừa tròn vỉ thứ năm. "
                    "Đáp án gồm hai số 4 và 3."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương N và K từ dòng dữ liệu vào.",
            "Tính số vỉ đầy bằng phép chia nguyên N // K và số trứng lẻ bằng N % K.",
            "Tính số quả trứng cần mua thêm bằng công thức (K - N % K) % K (bằng 0 nếu đã chia hết).",
            "In ra số vỉ đầy và số quả cần mua thêm cách nhau một dấu cách.",
        ],
        "solution": (
            "# Số vỉ đầy là thương N // K; số trứng mua thêm bù phần dư về bội của K\n"
            "n, k = map(int, input().split())\n"
            "so_vi_day = n // k\n"
            "trung_le = n % k\n"
            "can_mua_them = (k - trung_le) % k\n"
            "print(so_vi_day, can_mua_them)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("25 6", 1),
            ("47 10", 1),
            ("30 6", 1),
            ("5 12", 1),
            ("1 2", 2),
            ("10000 25", 2),
            ("54321 30", 2),
            ("123456 64", 2),
            ("999999 100", 2),
            ("1000000 99", 2),
        ],
    },

    # 17. TT055
    {
        "id": "TT055",
        "title": "Xếp loại mức tiết kiệm nước sinh hoạt",
        "filename": "TIETKIEMNUOC.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Hưởng ứng phong trào sống xanh của Trường Tiểu học Huỳnh Ngọc Huệ tại "
            "phường Hòa Xuân, lớp 4B tổ chức khảo sát lượng nước sinh hoạt "
            "trong tháng của từng hộ gia đình. Cô giáo đưa ra bảng định mức "
            "rất dễ nhớ cho một hộ gồm P nhân khẩu tiêu thụ W mét khối nước: "
            "nếu W không vượt quá 4 * P thì xếp mức rất tiết kiệm; nếu vượt "
            "4 * P nhưng không quá 6 * P thì xếp mức bình thường; còn lớn "
            "hơn 6 * P là tiêu thụ cao. Bạn Bảo Hân muốn tự động phân loại "
            "từng phiếu khảo sát thu về."
        ),
        "requirement": (
            "Cho hai số nguyên dương P là số người trong hộ gia đình và W là "
            "lượng nước sử dụng trong tháng (mét khối). In ra RAT_TIET_KIEM "
            "nếu W <= 4 * P, in BINH_THUONG nếu 4 * P < W <= 6 * P, và in "
            "TIEU_THU_CAO nếu W > 6 * P."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương P và W cách nhau bởi dấu cách.",
        "outputDesc": "In ra một xâu xếp loại duy nhất là RAT_TIET_KIEM, BINH_THUONG hoặc TIEU_THU_CAO.",
        "constraints": "1 <= P <= 20; 1 <= W <= 500.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P <= 5; 1 <= W <= 100.",
            "Subtest 2 (60%): 1 <= P <= 20; 1 <= W <= 500.",
        ],
        "examples": [
            {
                "input": "4 15",
                "explanation": (
                    "Hộ có 4 người nên ngưỡng tiết kiệm cao là 4 * 4 = 16 mét khối. "
                    "Lượng nước thực tế dùng là 15 mét khối, không vượt quá 16 nên đạt mức RAT_TIET_KIEM."
                ),
            },
            {
                "input": "5 32",
                "explanation": (
                    "Với 5 người, ngưỡng bình thường tối đa là 6 * 5 = 30 mét khối. "
                    "Vì hộ này sử dụng tới 32 mét khối, vượt quá mức 30 nên được xếp vào loại TIEU_THU_CAO."
                ),
            },
        ],
        "steps": [
            "Đọc số người P và lượng nước tiêu thụ W trên cùng một dòng.",
            "Tính hai mốc so sánh là 4 * P và 6 * P.",
            "Dùng cấu trúc rẽ nhánh if - elif - else để chọn đúng nhãn xếp loại rồi in ra màn hình.",
        ],
        "solution": (
            "# Đối chiếu lượng nước W với hai mốc định mức 4 * P và 6 * P\n"
            "p, w = map(int, input().split())\n"
            "moc_tiet_kiem = 4 * p\n"
            "moc_binh_thuong = 6 * p\n"
            "if w <= moc_tiet_kiem:\n"
            "    xep_loai = 'RAT_TIET_KIEM'\n"
            "elif w <= moc_binh_thuong:\n"
            "    xep_loai = 'BINH_THUONG'\n"
            "else:\n"
            "    xep_loai = 'TIEU_THU_CAO'\n"
            "print(xep_loai)"
        ),
        "starterCode": (
            "p, w = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 15", 1),
            ("5 32", 1),
            ("3 18", 1),
            ("1 4", 1),
            ("6 25", 2),
            ("10 40", 2),
            ("12 72", 2),
            ("15 91", 2),
            ("20 80", 2),
            ("20 500", 2),
        ],
    },

    # 18. TT056
    {
        "id": "TT056",
        "title": "Tính hóa đơn siêu thị theo bậc khuyến mãi",
        "filename": "HOADONSIEUTHI.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tuần, mẹ dẫn bạn Gia Bảo đi mua sắm tại siêu thị gần cầu "
            "Rồng thuộc phường An Hải. Trong giỏ có N món hàng với giá từng "
            "món là các số nguyên dương. Siêu thị áp dụng hai mức chiết khấu "
            "theo ngưỡng S2 nhỏ hơn S1: nếu tổng hóa đơn đạt từ S1 trở lên "
            "thì khách trả 90 phần trăm giá trị (làm tròn xuống); nếu đạt từ "
            "S2 đến dưới S1 thì trả 95 phần trăm (làm tròn xuống); ngược lại "
            "giữ nguyên giá. Gia Bảo muốn tính trước số tiền cuối cùng cần "
            "trả tại quầy thu ngân."
        ),
        "requirement": (
            "Cho số lượng món hàng N, hai ngưỡng S2 < S1 và giá tiền a_i của "
            "N món hàng. Tính tổng giá trị tong rồi in ra tong * 90 // 100 "
            "nếu tong >= S1, in tong * 95 // 100 nếu S2 <= tong < S1, ngược "
            "lại in nguyên tong."
        ),
        "inputDesc": (
            "Dòng đầu chứa ba số nguyên dương N, S2, S1 cách nhau bởi dấu cách (S2 < S1). "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N là giá của từng món hàng."
        ),
        "outputDesc": "In ra một số nguyên dương là số tiền phải trả sau khi áp dụng bậc khuyến mãi.",
        "constraints": "1 <= N <= 10^4; 1 <= a_i <= 10^5; 1 <= S2 < S1 <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= a_i <= 1000; 1 <= S2 < S1 <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= a_i <= 10^5; 1 <= S2 < S1 <= 10^6.",
        ],
        "examples": [
            {
                "input": "4 200 500\n150 200 100 120",
                "explanation": (
                    "Tổng giá tiền 4 món hàng là 150 + 200 + 100 + 120 = 570. "
                    "Do 570 đạt từ ngưỡng S1 = 500 trở lên nên hóa đơn được tính theo mức 90 phần trăm. "
                    "Số tiền cần trả là 570 * 90 // 100 = 513."
                ),
            },
            {
                "input": "3 200 500\n80 120 75",
                "explanation": (
                    "Tổng 3 món hàng bằng 80 + 120 + 75 = 275, nằm trong đoạn từ S2 = 200 đến dưới S1 = 500. "
                    "Hóa đơn được hưởng mức trả 95 phần trăm, lấy phần nguyên của 275 * 95 / 100 = 26125 // 100. "
                    "Số tiền cuối cùng bằng 261."
                ),
            },
        ],
        "steps": [
            "Đọc N, S2, S1 từ dòng đầu và danh sách N giá tiền từ dòng thứ hai.",
            "Duyệt qua danh sách để cộng dồn tổng giá trị hóa đơn ban đầu.",
            "Kiểm tra tổng với ngưỡng cao S1 trước: nếu đạt thì tính tong * 90 // 100; nếu không đạt S1 nhưng đạt S2 thì tính tong * 95 // 100; ngược lại giữ nguyên tong.",
            "In ra số tiền phải thanh toán.",
        ],
        "solution": (
            "# Cộng tổng tiền các món hàng rồi áp dụng mức thanh toán 90% hoặc 95% theo ngưỡng\n"
            "n, s2, s1 = map(int, input().split())\n"
            "ds_gia = list(map(int, input().split()))\n"
            "tong = 0\n"
            "for gia in ds_gia:\n"
            "    tong += gia\n"
            "if tong >= s1:\n"
            "    thanh_toan = tong * 90 // 100\n"
            "elif tong >= s2:\n"
            "    thanh_toan = tong * 95 // 100\n"
            "else:\n"
            "    thanh_toan = tong\n"
            "print(thanh_toan)"
        ),
        "starterCode": (
            "n, s2, s1 = map(int, input().split())\n"
            "ds_gia = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 200 500\n150 200 100 120", 1),
            ("3 200 500\n80 120 75", 1),
            ("5 400 800\n50 60 70 80 90", 1),
            ("25 5000 10000\n" + " ".join(str(200 + i * 10) for i in range(25)), 1),
            ("200 500000 900000\n" + " ".join(str(3000 + (i * 17) % 1000) for i in range(200)), 2),
            ("350 800000 1000000\n" + " ".join(str(5000 + (i * 29) % 2000) for i in range(350)), 2),
            ("500 950000 1000000\n" + " ".join(str(1000 + (i * 13) % 500) for i in range(500)), 2),
            ("700 400000 800000\n" + " ".join(str(700 + (i * 37) % 300) for i in range(700)), 2),
            ("1000 600000 999999\n" + " ".join(str(50000 + (i * 97) % 50000) for i in range(1000)), 2),
            ("1200 500000 1000000\n" + " ".join(str(100000) for i in range(1200)), 2),
        ],
    },

    # 19. TT057
    {
        "id": "TT057",
        "title": "Cắt lá cờ lễ hội từ nhiều tấm vải",
        "filename": "CATVAICO.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho hội thi văn nghệ chào mừng ngày lễ lớn ở phường "
            "Sơn Trà, đội cờ đỏ Trường Tiểu học Huỳnh Ngọc Huệ nhận được N tấm vải "
            "màu cùng khổ rộng nhưng chiều dài khác nhau tính bằng xăng-ti-mét. "
            "Mỗi lá cờ tam giác cần cắt liền mảnh đúng L xăng-ti-mét chiều dài, "
            "tuyệt đối không được chắp nối những mẩu vụn từ các tấm khác nhau. "
            "Sau khi cắt tối đa số lá cờ từ từng tấm vải, phần vải thừa được "
            "gom lại làm dây cột trang trí. Bạn Ngọc Diệp muốn biết tổng số "
            "lá cờ thu được cùng tổng độ dài vải thừa."
        ),
        "requirement": (
            "Cho N tấm vải có chiều dài a_1, a_2, ..., a_N xăng-ti-mét và độ "
            "dài L xăng-ti-mét cần cho mỗi lá cờ (không nối vải giữa các tấm). "
            "Hãy tính tổng số lá cờ nhiều nhất cắt được và tổng độ dài vải "
            "thừa còn lại."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên dương N và L cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N biểu thị chiều dài từng tấm vải."
        ),
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách lần lượt là tổng số lá cờ và tổng độ dài vải thừa.",
        "constraints": "1 <= N <= 10^4; 1 <= a_i <= 10^5; 1 <= L <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= a_i <= 1000; 1 <= L <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= a_i <= 10^5; 1 <= L <= 10^4.",
        ],
        "examples": [
            {
                "input": "4 30\n75 100 25 60",
                "explanation": (
                    "Từng tấm vải dài 75, 100, 25, 60 cắt theo đoạn 30 cho lần lượt 2, 3, 0, 2 lá cờ, tổng cộng là 7 lá cờ. "
                    "Phần vải thừa tương ứng của bốn tấm là 15, 10, 25 và 0 xăng-ti-mét, cộng lại bằng 50 xăng-ti-mét. "
                    "Hai số thu được là 7 và 50."
                ),
            },
            {
                "input": "3 45\n120 95 190",
                "explanation": (
                    "Với độ dài mỗi lá cờ là 45, ba tấm vải cắt được lần lượt 2, 2 và 4 lá cờ nên tổng bằng 8 lá cờ. "
                    "Phần dư của ba tấm lần lượt là 30, 5 và 10 xăng-ti-mét, tổng vải thừa là 45 xăng-ti-mét. "
                    "Đáp án gồm hai số 8 và 45."
                ),
            },
        ],
        "steps": [
            "Đọc N, L và danh sách chiều dài N tấm vải.",
            "Khởi tạo hai biến cộng dồn tong_co = 0 và tong_thua = 0.",
            "Duyệt qua từng chiều dài x: cộng x // L vào tong_co và cộng x % L vào tong_thua.",
            "In ra tong_co và tong_thua trên cùng một dòng.",
        ],
        "solution": (
            "# Mỗi tấm vải dài x cắt được x // L lá cờ và để dư x % L xăng-ti-mét\n"
            "n, l = map(int, input().split())\n"
            "ds_vai = list(map(int, input().split()))\n"
            "tong_co = 0\n"
            "tong_thua = 0\n"
            "for do_dai in ds_vai:\n"
            "    tong_co += do_dai // l\n"
            "    tong_thua += do_dai % l\n"
            "print(tong_co, tong_thua)"
        ),
        "starterCode": (
            "n, l = map(int, input().split())\n"
            "ds_vai = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 30\n75 100 25 60", 1),
            ("3 45\n120 95 190", 1),
            ("5 100\n20 35 40 15 99", 1),
            ("30 25\n" + " ".join(str(50 + i * 17) for i in range(30)), 1),
            ("200 150\n" + " ".join(str(1000 + (i * 73) % 5000) for i in range(200)), 2),
            ("400 250\n" + " ".join(str(250 * ((i % 20) + 1)) for i in range(400)), 2),
            ("600 999\n" + " ".join(str(5000 + (i * 199) % 45000) for i in range(600)), 2),
            ("800 3750\n" + " ".join(str(10000 + (i * 521) % 85000) for i in range(800)), 2),
            ("1000 10000\n" + " ".join(str(99999 - (i * 37) % 10000) for i in range(1000)), 2),
            ("1200 777\n" + " ".join(str(100000) for i in range(1200)), 2),
        ],
    },

    # 20. TT058
    {
        "id": "TT058",
        "title": "Chọn gói thuê xe đạp tiết kiệm nhất",
        "filename": "THUEXEDAP.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dịp nghỉ hè, câu lạc bộ thiếu nhi tại phường Ngũ Hành Sơn tổ "
            "chức chuyến đạp xe khám phá ven biển kéo dài liên tục T giờ. "
            "Cửa hàng cho thuê xe đạp có hai hình thức thanh toán: thuê lẻ "
            "từng giờ giá A nghìn đồng một giờ, hoặc mua gói trọn 24 giờ giá "
            "B nghìn đồng một gói. Khách được kết hợp tùy ý cả hai loại miễn "
            "tổng thời gian thuê đạt từ T giờ trở lên. Bạn Tuấn Kiệt muốn "
            "tìm chi phí thấp nhất để ban tổ chức dự trù ngân sách chính xác."
        ),
        "requirement": (
            "Cho ba số nguyên dương T, A và B lần lượt là số giờ cần thuê xe, "
            "giá thuê lẻ một giờ và giá một gói 24 giờ (tính bằng nghìn đồng). "
            "Hãy tìm tổng chi phí nhỏ nhất để thuê đủ ít nhất T giờ."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương T, A, B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên dương là chi phí nhỏ nhất cần trả (nghìn đồng).",
        "constraints": "1 <= T <= 10^12; 1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T <= 1000; 1 <= A, B <= 1000.",
            "Subtest 2 (60%): 1 <= T <= 10^12; 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "30 15 200",
                "explanation": (
                    "Với 30 giờ, ta tách thành 1 chu kỳ 24 giờ và dư 6 giờ lẻ. "
                    "Thuê 1 gói 24 giờ giá 200 nghìn cộng 6 giờ lẻ giá 6 * 15 = 90 nghìn tốn tổng cộng 290 nghìn, rẻ hơn thuê 2 gói (400 nghìn) lẫn thuê lẻ cả 30 giờ (450 nghìn). "
                    "Chi phí tối ưu bằng 290."
                ),
            },
            {
                "input": "44 15 200",
                "explanation": (
                    "44 giờ gồm 1 gói 24 giờ và còn dư 20 giờ. "
                    "Nếu thuê lẻ 20 giờ sẽ tốn 20 * 15 = 300 nghìn, đắt hơn mua hẳn thêm 1 gói 24 giờ giá 200 nghìn dù thừa 4 giờ. "
                    "Do đó phương án rẻ nhất là mua 2 gói với chi phí 200 + 200 = 400."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương T, A và B.",
            "Tính chi phí nếu thuê lẻ toàn bộ T giờ là T * A.",
            "Tách T thành số gói nguyên so_goi = T // 24 và số giờ lẻ gio_du = T % 24; phần giờ lẻ chọn phương án rẻ hơn giữa gio_du * A và mua thêm một gói B.",
            "So sánh tổng chi phí dùng gói với chi phí thuê lẻ toàn bộ rồi in ra giá trị nhỏ hơn.",
        ],
        "solution": (
            "# So sánh thuê lẻ toàn bộ T giờ với kết hợp gói 24 giờ cho phần nguyên và phần dư\n"
            "t, a, b = map(int, input().split())\n"
            "phuong_an_le = t * a\n"
            "so_goi = t // 24\n"
            "gio_du = t % 24\n"
            "phi_phan_du = min(gio_du * a, b)\n"
            "phuong_an_goi = so_goi * b + phi_phan_du\n"
            "print(min(phuong_an_le, phuong_an_goi))"
        ),
        "starterCode": (
            "t, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("30 15 200", 1),
            ("44 15 200", 1),
            ("50 10 300", 1),
            ("96 25 500", 1),
            ("1 1000000 1", 2),
            ("24 100000 1000000", 2),
            ("1000000000000 50000 1000000", 2),
            ("1000000000000 10000 500000", 2),
            ("999999999999 999999 1000000", 2),
            ("123456789015 45678 900000", 2),
        ],
    },

    # 21. TT059
    {
        "id": "TT059",
        "title": "Nuôi heo đất tiết kiệm tăng dần mỗi ngày",
        "filename": "HEODATTANGDAN.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hưởng ứng phong trào Nuôi heo đất giúp bạn vượt khó tại Trường "
            "Tiểu học Phan Đăng Lưu ở phường Cẩm Lệ, bạn Khánh Linh đặt ra "
            "kế hoạch tiết kiệm rất kỷ luật. Ngày đầu tiên Khánh Linh bỏ vào "
            "heo đúng A đồng, và kể từ ngày thứ hai trở đi mỗi ngày em đều "
            "bỏ nhiều hơn ngày liền trước đúng D đồng. Mục tiêu của Khánh "
            "Linh là tích lũy đủ ít nhất M đồng để mua bộ sách giáo khoa "
            "tặng các bạn vùng cao. Em tự hỏi cần kiên trì thực hiện trong "
            "ít nhất bao nhiêu ngày để hoàn thành mục tiêu này?"
        ),
        "requirement": (
            "Cho ba số nguyên dương A, D và M lần lượt là số tiền bỏ ngày đầu, "
            "mức tăng thêm mỗi ngày và số tiền mục tiêu. Hãy tìm số ngày ít "
            "nhất k sao cho tổng số tiền sau k ngày đạt từ M đồng trở lên."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, D, M cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên dương là số ngày ít nhất cần tiết kiệm.",
        "constraints": "1 <= A, D <= 10^6; 1 <= M <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, D <= 1000; 1 <= M <= 10^5.",
            "Subtest 2 (60%): 1 <= A, D <= 10^6; 1 <= M <= 10^15.",
        ],
        "examples": [
            {
                "input": "5 3 30",
                "explanation": (
                    "Số tiền bỏ trong 4 ngày đầu lần lượt là 5, 8, 11 và 14 đồng. "
                    "Sau 3 ngày tổng mới đạt 5 + 8 + 11 = 24 đồng (chưa đủ 30), còn sau 4 ngày tổng đạt 24 + 14 = 38 đồng. "
                    "Vì vậy cần ít nhất 4 ngày."
                ),
            },
            {
                "input": "10 5 100",
                "explanation": (
                    "Lần lượt bỏ vào heo 10, 15, 20, 25 và 30 đồng trong 5 ngày đầu tiên. "
                    "Tổng sau 4 ngày là 70 đồng vẫn nhỏ hơn 100, đến hết ngày thứ 5 tổng đạt đúng 70 + 30 = 100 đồng. "
                    "Số ngày ít nhất cần tìm là 5."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương A, D và M.",
            "Nhận xét tổng số tiền sau k ngày theo cấp số cộng là S(k) = k * (2 * A + (k - 1) * D) // 2, hàm này tăng nghiêm ngặt theo k.",
            "Tìm kiếm nhị phân số ngày k trên đoạn từ 1 đến 2 * 10^9: nếu S(giua) >= M thì ghi nhận kết quả và thu hẹp về bên trái, ngược lại tăng biên trái.",
            "In ra giá trị k nhỏ nhất tìm được.",
        ],
        "solution": (
            "# Dùng tìm kiếm nhị phân kết hợp công thức tổng cấp số cộng S(k) = k*(2A+(k-1)D)//2\n"
            "a, d, m = map(int, input().split())\n"
            "trai = 1\n"
            "phai = 2000000000\n"
            "dap_an = phai\n"
            "while trai <= phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    tong_tien = giua * (2 * a + (giua - 1) * d) // 2\n"
            "    if tong_tien >= m:\n"
            "        dap_an = giua\n"
            "        phai = giua - 1\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "print(dap_an)"
        ),
        "starterCode": (
            "a, d, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 3 30", 1),
            ("10 5 100", 1),
            ("50 10 20", 1),
            ("1 1 100000", 1),
            ("1 1 1000000000000000", 2),
            ("1000000 1000000 1000000000000000", 2),
            ("500 300 500000000000", 2),
            ("12345 6789 987654321012345", 2),
            ("1000000 1 1000000000000", 2),
            ("250 1 999999999999999", 2),
        ],
    },

    # ==================== NHÓM TOI-UU (7 BÀI) ====================

    # 22. TU053
    {
        "id": "TU053",
        "title": "Tính tổng điểm sau khi bỏ hai cực trị",
        "filename": "BOCAOTHAPNHAT.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong cuộc thi kể chuyện sách hè tổ chức tại nhà văn hóa phường "
            "Liên Chiểu, mỗi thí sinh nhận được N phiếu chấm điểm nguyên dương "
            "từ ban giám khảo. Để đảm bảo đánh giá công bằng và tránh ảnh "
            "hưởng của các điểm số quá chênh lệch, ban tổ chức quy định sẽ "
            "loại bỏ đúng một phiếu điểm cao nhất và đúng một phiếu điểm thấp "
            "nhất, sau đó cộng toàn bộ các phiếu còn lại làm điểm chính thức. "
            "Bạn Gia Huy được phân công hỗ trợ thư ký tính nhanh tổng điểm "
            "chính thức cho từng thí sinh."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương (N >= 3) là điểm của N giám khảo. "
            "Hãy bỏ đi đúng một giá trị lớn nhất và đúng một giá trị nhỏ nhất "
            "rồi tính tổng các phần tử còn lại."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên dương là tổng điểm còn lại sau khi loại hai phiếu.",
        "constraints": "3 <= N <= 10^5; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= a_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n8 10 7 9 10",
                "explanation": (
                    "Tổng cả 5 điểm là 8 + 10 + 7 + 9 + 10 = 44, trong đó điểm cao nhất là 10 và thấp nhất là 7. "
                    "Bỏ đúng một số 10 và một số 7, ta giữ lại ba số 8, 9, 10 có tổng 44 - 10 - 7 = 27. "
                    "Điểm chính thức thu được là 27."
                ),
            },
            {
                "input": "4\n6 9 8 10",
                "explanation": (
                    "Cả 4 phiếu chấm có tổng bằng 6 + 9 + 8 + 10 = 33, giá trị lớn nhất là 10 và nhỏ nhất là 6. "
                    "Sau khi loại bỏ hai phiếu cực trị này, tổng còn lại bằng 33 - 10 - 6 = 17."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và danh sách N điểm số.",
            "Duyệt một vòng qua danh sách để đồng thời tính tổng tất cả phần tử, tìm giá trị lớn nhất và giá trị nhỏ nhất.",
            "Lấy tổng toàn bộ trừ đi giá trị lớn nhất và giá trị nhỏ nhất rồi in kết quả.",
        ],
        "solution": (
            "# Duyệt một lần để tìm tổng, giá trị lớn nhất và nhỏ nhất rồi trừ hai cực trị\n"
            "n = int(input())\n"
            "diem = list(map(int, input().split()))\n"
            "tong = 0\n"
            "cao_nhat = diem[0]\n"
            "thap_nhat = diem[0]\n"
            "for x in diem:\n"
            "    tong += x\n"
            "    if x > cao_nhat:\n"
            "        cao_nhat = x\n"
            "    if x < thap_nhat:\n"
            "        thap_nhat = x\n"
            "print(tong - cao_nhat - thap_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "diem = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n8 10 7 9 10", 1),
            ("4\n6 9 8 10", 1),
            ("3\n50 50 50", 1),
            ("50\n" + " ".join(str((i * 19 + 5) % 500 + 1) for i in range(50)), 1),
            ("200\n" + " ".join(str(i + 1) for i in range(200)), 2),
            ("400\n" + " ".join(str((i * 313 + 7) % 50000 + 1) for i in range(400)), 2),
            ("600\n" + " ".join(str(100000) for i in range(600)), 2),
            ("800\n" + " ".join(str((i * 997 + 11) % 99999 + 1) for i in range(800)), 2),
            ("1000\n" + " ".join(str(100000 - (i % 100)) for i in range(1000)), 2),
            ("1200\n" + " ".join(str((i * 1237 + 41) % 100000 + 1) for i in range(1200)), 2),
        ],
    },

    # 23. TU054
    {
        "id": "TU054",
        "title": "Chia bi đều nhất vào các túi quà",
        "filename": "CHIABIDEU.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trước giờ sinh hoạt câu lạc bộ trò chơi dân gian tại Trường Tiểu "
            "học Hoàng Diệu, phường Thanh Khê, bạn Nhật Minh chuẩn bị N viên "
            "bi thủy tinh nhiều màu để chia vào K chiếc túi vải phát cho các "
            "nhóm chơi. Để các nhóm nhận phần thưởng công bằng nhất, Nhật Minh "
            "chia sao cho hai túi bất kỳ chênh nhau không quá 1 viên bi. "
            "Trước khi buộc miệng từng túi, Nhật Minh muốn biết túi có nhiều "
            "bi nhất chứa bao nhiêu viên và có đúng bao nhiêu túi đạt mức "
            "nhiều nhất đó."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K (K <= N). Chia N viên bi vào K túi "
            "sao cho chênh lệch giữa túi nhiều nhất và túi ít nhất không vượt "
            "quá 1. In ra số bi trong túi nhiều nhất và số lượng túi có đúng "
            "số bi nhiều nhất đó."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên dương cách nhau bởi dấu cách là số bi túi nhiều nhất và số túi đạt mức đó.",
        "constraints": "1 <= K <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 1000.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "17 5",
                "explanation": (
                    "Chia đều 17 viên bi cho 5 túi thì mỗi túi có ít nhất 17 // 5 = 3 viên và còn dư 2 viên. "
                    "Rải 2 viên dư vào 2 túi khác nhau, ta có 2 túi chứa 4 viên và 3 túi chứa 3 viên. "
                    "Do đó túi nhiều nhất có 4 viên và có 2 túi đạt mức này."
                ),
            },
            {
                "input": "24 6",
                "explanation": (
                    "Vì 24 chia hết cho 6 nên cả 6 túi đều nhận số bi bằng nhau là 24 // 6 = 4 viên. "
                    "Không có phần dư nên cả 6 túi đều là túi nhiều nhất. "
                    "Hai số cần in lần lượt là 4 và 6."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương N và K.",
            "Tính thương nguyen = N // K và số dư du = N % K.",
            "Nếu du == 0 thì mọi túi đều có nguyen viên nên đáp án là nguyen và K; ngược lại có đúng du túi được cộng thêm 1 nên đáp án là nguyen + 1 và du.",
            "In ra hai số tìm được cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Chia đều mỗi túi N // K viên rồi rải phần dư N % K vào đúng N % K túi\n"
            "n, k = map(int, input().split())\n"
            "co_ban = n // k\n"
            "phan_du = n % k\n"
            "if phan_du == 0:\n"
            "    nhieu_nhat = co_ban\n"
            "    so_tui_max = k\n"
            "else:\n"
            "    nhieu_nhat = co_ban + 1\n"
            "    so_tui_max = phan_du\n"
            "print(nhieu_nhat, so_tui_max)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("17 5", 1),
            ("24 6", 1),
            ("1 1", 1),
            ("1000 333", 1),
            ("10000 10000", 2),
            ("50000 1", 2),
            ("123456 789", 2),
            ("999999 1000", 2),
            ("1000000 250000", 2),
            ("1000000 999999", 2),
        ],
    },

    # 24. TU055
    {
        "id": "TU055",
        "title": "Ghép đôi hai dãy để tổng tích lớn nhất",
        "filename": "TONGTICHMAX.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong ngày hội khoa học nhí ở xã Hòa Vang, đội của bạn Phương "
            "Thảo tham gia trò chơi lắp ghép năng lượng với N tấm pin mặt "
            "trời có công suất khác nhau và N bộ tích điện có hệ số khuếch "
            "đại khác nhau. Mỗi tấm pin chỉ nối với đúng một bộ tích điện, "
            "khi nối tấm pin công suất a với bộ tích điện hệ số b thì điểm "
            "năng lượng thu được bằng tích a * b. Phương Thảo cần sắp xếp "
            "cách ghép đôi một đối một sao cho tổng điểm năng lượng của cả "
            "đội đạt giá trị lớn nhất."
        ),
        "requirement": (
            "Cho hai dãy gồm N số nguyên dương a_1, ..., a_N và b_1, ..., b_N. "
            "Hãy ghép mỗi phần tử của dãy thứ nhất với đúng một phần tử của "
            "dãy thứ hai sao cho tổng các tích của N cặp đạt giá trị lớn nhất."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, ..., a_N. "
            "Dòng thứ ba chứa N số nguyên dương b_1, ..., b_N."
        ),
        "outputDesc": "In ra một số nguyên dương là tổng tích lớn nhất có thể đạt được.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i, b_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i, b_i <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i, b_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "3\n2 5 1\n4 1 3",
                "explanation": (
                    "Sắp xếp tăng dần hai dãy ta được [1, 2, 5] và [1, 3, 4]. "
                    "Ghép các phần tử cùng vị trí cho các cặp (1, 1), (2, 3), (5, 4) với tổng tích 1 * 1 + 2 * 3 + 5 * 4 = 1 + 6 + 20 = 27. "
                    "Đây là giá trị lớn nhất có thể đạt được."
                ),
            },
            {
                "input": "4\n6 3 8 2\n5 10 4 7",
                "explanation": (
                    "Sau khi sắp tăng dần ta có [2, 3, 6, 8] và [4, 5, 7, 10]. "
                    "Tổng tích theo từng cặp tương ứng là 2 * 4 + 3 * 5 + 6 * 7 + 8 * 10 = 8 + 15 + 42 + 80 = 145."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và hai danh sách số nguyên a, b.",
            "Sắp xếp cả hai danh sách a và b theo thứ tự tăng dần để các số lớn ghép với nhau.",
            "Duyệt chỉ số i từ 0 đến N - 1, cộng dồn tích a[i] * b[i] vào biến kết quả rồi in ra.",
        ],
        "solution": (
            "# Sắp xếp tăng dần cả hai dãy để ghép số lớn với số lớn cho tổng tích cực đại\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "a.sort()\n"
            "b.sort()\n"
            "tong_tich = 0\n"
            "for i in range(n):\n"
            "    tong_tich += a[i] * b[i]\n"
            "print(tong_tich)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n2 5 1\n4 1 3", 1),
            ("4\n6 3 8 2\n5 10 4 7", 1),
            ("1\n45\n80", 1),
            ("40\n" + " ".join(str((i * 17 + 3) % 100 + 1) for i in range(40)) + "\n" + " ".join(str((i * 29 + 7) % 100 + 1) for i in range(40)), 1),
            ("200\n" + " ".join(str((i * 131 + 5) % 5000 + 1) for i in range(200)) + "\n" + " ".join(str((i * 257 + 11) % 5000 + 1) for i in range(200)), 2),
            ("400\n" + " ".join(str(400 - i) for i in range(400)) + "\n" + " ".join(str(i + 1) for i in range(400)), 2),
            ("600\n" + " ".join(str((i * 541 + 9) % 10000 + 1) for i in range(600)) + "\n" + " ".join(str((i * 613 + 3) % 10000 + 1) for i in range(600)), 2),
            ("800\n" + " ".join(str(10000) for i in range(800)) + "\n" + " ".join(str(10000) for i in range(800)), 2),
            ("1000\n" + " ".join(str((i * 887 + 17) % 9999 + 1) for i in range(1000)) + "\n" + " ".join(str((i * 443 + 23) % 9999 + 1) for i in range(1000)), 2),
            ("1200\n" + " ".join(str((i * 991 + 1) % 10000 + 1) for i in range(1200)) + "\n" + " ".join(str((i * 733 + 19) % 10000 + 1) for i in range(1200)), 2),
        ],
    },

    # 25. TU056
    {
        "id": "TU056",
        "title": "Nâng mức kẹo ít nhất trong các túi quà",
        "filename": "NANGMUCMIN.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sắp đến đêm hội trăng rằm tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Hải Châu, lớp 5C đã đóng gói sẵn N túi kẹo nhưng số viên "
            "trong mỗi túi chưa thật đều nhau. Cô chủ nhiệm mang thêm K viên "
            "kẹo dự phòng để bạn Thanh Trúc phân bổ tùy ý vào các túi hiện "
            "có sao cho bạn nhận túi ít kẹo nhất cũng có phần quà đầy đặn "
            "nhất có thể. Không được phép lấy bớt kẹo từ túi này chuyển sang "
            "túi khác. Thanh Trúc muốn tính trước mức số lượng lớn nhất có "
            "thể đạt được của túi ít kẹo nhất."
        ),
        "requirement": (
            "Cho N túi kẹo có số viên ban đầu là a_1, ..., a_N và K viên kẹo "
            "dự phòng có thể thêm vào các túi bất kỳ. Hãy tìm giá trị lớn "
            "nhất có thể của số kẹo ở túi ít kẹo nhất sau khi phân bổ."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, ..., a_N là số kẹo ban đầu của mỗi túi."
        ),
        "outputDesc": "In ra một số nguyên dương là số kẹo lớn nhất có thể của túi ít kẹo nhất.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^6; 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i <= 1000; 1 <= K <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^6; 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "4 7\n5 2 8 3",
                "explanation": (
                    "Sắp xếp tăng dần số kẹo ban đầu thành [2, 3, 5, 8]. "
                    "Để nâng hai túi đầu lên mức 5 cần (5 - 2) + (5 - 3) = 5 viên, còn thừa 2 viên dự phòng không đủ nâng đều cả ba túi đầu lên 6 (cần 3 viên). "
                    "Vì vậy số kẹo lớn nhất có thể của túi ít nhất là 5."
                ),
            },
            {
                "input": "3 10\n4 6 4",
                "explanation": (
                    "Dãy sau khi sắp xếp là [4, 4, 6]. "
                    "Dùng 4 viên dự phòng nâng hai túi 4 lên bằng 6 để cả ba túi đều có 6 viên, còn dư 6 viên chia đều cho 3 túi giúp mỗi túi tăng thêm 2 viên. "
                    "Túi ít kẹo nhất đạt tối đa 6 + 2 = 8 viên."
                ),
            },
        ],
        "steps": [
            "Đọc N, K và danh sách N số nguyên a.",
            "Sắp xếp danh sách a theo thứ tự tăng dần để ưu tiên bổ sung vào các túi ít kẹo nhất trước.",
            "Duyệt qua từng bậc i từ 1 đến N - 1: để nâng đồng loạt i túi đầu từ mức a[i - 1] lên a[i] cần (a[i] - a[i - 1]) * i viên; nếu đủ dự phòng thì trừ đi và tiếp tục, ngược lại lấy a[i - 1] + du_phong // i rồi dừng.",
            "Nếu đã nâng toàn bộ N túi lên bằng a[N - 1] mà vẫn còn dự phòng, chia đều phần dư cho N túi để cộng thêm du_phong // N.",
        ],
        "solution": (
            "# Sắp tăng dần rồi dùng kẹo dự phòng nâng đồng đều nhóm túi thấp nhất qua từng bậc\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "du_phong = k\n"
            "muc_min = a[0]\n"
            "da_dung = False\n"
            "for i in range(1, n):\n"
            "    can_them = (a[i] - a[i - 1]) * i\n"
            "    if du_phong >= can_them:\n"
            "        du_phong -= can_them\n"
            "        muc_min = a[i]\n"
            "    else:\n"
            "        muc_min = a[i - 1] + du_phong // i\n"
            "        da_dung = True\n"
            "        break\n"
            "if not da_dung:\n"
            "    muc_min = a[n - 1] + du_phong // n\n"
            "print(muc_min)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 7\n5 2 8 3", 1),
            ("3 10\n4 6 4", 1),
            ("1 25\n10", 1),
            ("40 500\n" + " ".join(str((i * 23 + 11) % 300 + 1) for i in range(40)), 1),
            ("200 100000\n" + " ".join(str((i * 197 + 13) % 50000 + 1) for i in range(200)), 2),
            ("400 1000000\n" + " ".join(str(500000 + (i % 1000)) for i in range(400)), 2),
            ("600 50000\n" + " ".join(str(1000 + (i * 41) % 2000) for i in range(600)), 2),
            ("800 999999\n" + " ".join(str(1000000) for i in range(800)), 2),
            ("1000 750000\n" + " ".join(str((i * 829 + 7) % 900000 + 1) for i in range(1000)), 2),
            ("1200 1000000\n" + " ".join(str(1 + (i * 53) % 10000) for i in range(1200)), 2),
        ],
    },

    # 26. TU057
    {
        "id": "TU057",
        "title": "Chọn K phần tử có độ chênh lệch nhỏ nhất",
        "filename": "CHONKGANNHAT.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đội tuyển điền kinh học sinh ở phường An Hải có N vận động viên "
            "nhí vừa hoàn thành bài kiểm tra thể lực với các mức điểm khác "
            "nhau. Huấn luyện viên cần chọn đúng K bạn vào đội hình chạy tiếp "
            "sức sao cho trình độ giữa các thành viên đồng đều nhất, tức là "
            "hiệu giữa điểm cao nhất và điểm thấp nhất trong K bạn được chọn "
            "là nhỏ nhất có thể. Bạn Đức Anh nhận nhiệm vụ lọc danh sách điểm "
            "để tìm ra mức chênh lệch tối ưu cho đội hình."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương và số nguyên K (2 <= K <= N). Hãy "
            "chọn ra đúng K phần tử trong dãy sao cho hiệu giữa phần tử lớn "
            "nhất và phần tử nhỏ nhất trong K phần tử đó là nhỏ nhất có thể."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, ..., a_N."
        ),
        "outputDesc": "In ra một số nguyên không âm là độ chênh lệch nhỏ nhất tìm được.",
        "constraints": "2 <= K <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= K <= N <= 100; 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 2 <= K <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "6 3\n12 4 19 7 15 9",
                "explanation": (
                    "Sắp xếp dãy tăng dần ta thu được [4, 7, 9, 12, 15, 19]. "
                    "Xét mọi nhóm 3 phần tử liên tiếp, các hiệu hai đầu lần lượt là 9 - 4 = 5, 12 - 7 = 5, 15 - 9 = 6 và 19 - 12 = 7. "
                    "Độ chênh lệch nhỏ nhất có thể là 5."
                ),
            },
            {
                "input": "5 4\n20 11 14 28 17",
                "explanation": (
                    "Khi sắp tăng dần, dãy trở thành [11, 14, 17, 20, 28]. "
                    "Hai cửa sổ gồm 4 phần tử liên tiếp cho độ chênh lần lượt là 20 - 11 = 9 và 28 - 14 = 14. "
                    "Giá trị nhỏ nhất cần tìm là 9."
                ),
            },
        ],
        "steps": [
            "Đọc N, K và danh sách N số nguyên a.",
            "Sắp xếp danh sách a theo thứ tự tăng dần; khi đó K phần tử có hiệu lớn nhất trừ nhỏ nhất nhỏ nhất luôn nằm liên tiếp nhau.",
            "Trượt cửa sổ độ dài K qua các vị trí i từ 0 đến N - K, tính hiệu a[i + K - 1] - a[i] và cập nhật giá trị nhỏ nhất.",
            "In ra độ chênh lệch nhỏ nhất tìm được.",
        ],
        "solution": (
            "# Sắp xếp tăng dần rồi trượt cửa sổ độ dài K tìm hiệu nhỏ nhất giữa hai đầu\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "chenh_min = a[k - 1] - a[0]\n"
            "for i in range(1, n - k + 1):\n"
            "    hieu = a[i + k - 1] - a[i]\n"
            "    if hieu < chenh_min:\n"
            "        chenh_min = hieu\n"
            "print(chenh_min)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 3\n12 4 19 7 15 9", 1),
            ("5 4\n20 11 14 28 17", 1),
            ("4 2\n15 30 15 50", 1),
            ("50 10\n" + " ".join(str((i * 37 + 9) % 500 + 1) for i in range(50)), 1),
            ("200 25\n" + " ".join(str((i * 211 + 17) % 100000 + 1) for i in range(200)), 2),
            ("400 400\n" + " ".join(str((i * 97 + 5) % 500000 + 1) for i in range(400)), 2),
            ("600 50\n" + " ".join(str((i * 733 + 29) % 1000000 + 1) for i in range(600)), 2),
            ("800 100\n" + " ".join(str(500000 + (i % 7)) for i in range(800)), 2),
            ("1000 120\n" + " ".join(str((i * 1231 + 13) % 999999 + 1) for i in range(1000)), 2),
            ("1200 2\n" + " ".join(str((i * 881 + 43) % 1000000 + 1) for i in range(1200)), 2),
        ],
    },

    # 27. TU058
    {
        "id": "TU058",
        "title": "Lấy K hộp quà ở hai đầu đạt tổng lớn nhất",
        "filename": "LAYHAIDAU.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại hội chợ xuân của Trường Tiểu học Huỳnh Ngọc Huệ ở phường "
            "Sơn Trà, ban tổ chức xếp một hàng thẳng gồm N hộp quà bí mật có "
            "ghi sẵn điểm thưởng lên tới hàng tỷ điểm. Người chơi được chọn "
            "đúng K lượt lấy quà; ở mỗi lượt chỉ được lấy hộp nằm ngoài cùng "
            "bên trái hoặc ngoài cùng bên phải của phần hàng còn lại. Bạn "
            "Hoàng Long quan sát kỹ dãy điểm thưởng và muốn tìm chiến lược "
            "lấy ở hai đầu sao cho tổng điểm thu về lớn nhất."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, ..., a_N và số nguyên dương K "
            "(K <= N). Thực hiện K lượt, mỗi lượt lấy một phần tử ở đầu trái "
            "hoặc đầu phải của dãy hiện tại. Tìm tổng giá trị lớn nhất của K "
            "phần tử được chọn."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, ..., a_N."
        ),
        "outputDesc": "In ra một số nguyên dương là tổng giá trị lớn nhất có thể đạt được.",
        "constraints": "1 <= K <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 3\n9 2 1 3 4 8",
                "explanation": (
                    "Bốn cách lấy 3 hộp ở hai đầu tương ứng lấy (0 đầu + 3 cuối), (1 đầu + 2 cuối), (2 đầu + 1 cuối), (3 đầu + 0 cuối) cho các tổng 15, 21, 19 và 12. "
                    "Cách tối ưu là lấy 1 hộp đầu (9) và 2 hộp cuối (4, 8) với tổng 9 + 4 + 8 = 21."
                ),
            },
            {
                "input": "5 2\n7 10 3 4 9",
                "explanation": (
                    "Ba phương án chọn 2 hộp từ hai đầu gồm 4 + 9 = 13, 7 + 9 = 16 và 7 + 10 = 17. "
                    "Lấy cả 2 hộp ở đầu trái cho tổng điểm lớn nhất là 17."
                ),
            },
        ],
        "steps": [
            "Đọc N, K và danh sách N số nguyên a.",
            "Nhận xét việc lấy K hộp ở hai đầu tương đương chọn một số i (0 <= i <= K) hộp liên tiếp ở đầu trái và K - i hộp liên tiếp ở đầu phải.",
            "Xây dựng mảng tổng tiền tố tien_to dài N + 1 để tính tổng i phần tử đầu là tien_to[i] và tổng K - i phần tử cuối là tien_to[N] - tien_to[N - (K - i)].",
            "Duyệt mọi i từ 0 đến K để lấy giá trị tổng lớn nhất rồi in kết quả.",
        ],
        "solution": (
            "# Dùng mảng tổng tiền tố duyệt số hộp i lấy bên trái và K - i hộp lấy bên phải\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "tien_to = [0] * (n + 1)\n"
            "for idx in range(n):\n"
            "    tien_to[idx + 1] = tien_to[idx] + a[idx]\n"
            "tong_all = tien_to[n]\n"
            "lon_nhat = 0\n"
            "for i in range(k + 1):\n"
            "    trai = tien_to[i]\n"
            "    phai = tong_all - tien_to[n - (k - i)]\n"
            "    tong_chon = trai + phai\n"
            "    if tong_chon > lon_nhat:\n"
            "        lon_nhat = tong_chon\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 3\n9 2 1 3 4 8", 1),
            ("5 2\n7 10 3 4 9", 1),
            ("4 4\n100 200 300 400", 1),
            ("150 60\n" + " ".join(str((i * 137 + 29) % 10000 + 1) for i in range(150)), 1),
            ("250 100\n" + " ".join(str(100000000 + (i * 9973) % 900000000) for i in range(250)), 2),
            ("400 200\n" + " ".join(str(1000000000 - abs(i - 200) * 1000000) for i in range(400)), 2),
            ("600 1\n" + " ".join(str(500000000 + (i * 1234567) % 500000000) for i in range(600)), 2),
            ("800 800\n" + " ".join(str(1000000000) for i in range(800)), 2),
            ("1000 450\n" + " ".join(str((i * 48271 + 12345) % 1000000000 + 1) for i in range(1000)), 2),
            ("1200 600\n" + " ".join(str(999999999 - (i * 104729) % 500000000) for i in range(1200)), 2),
        ],
    },

    # 28. TU059
    {
        "id": "TU059",
        "title": "Ghép cặp học sinh đồng diễn theo chiều cao",
        "filename": "GHEPCAPCHIEUCAO.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị tiết mục đồng diễn thể dục nhịp điệu tại liên hoan học "
            "sinh tiêu biểu xã Bà Nà, thầy tổng phụ trách tập hợp N bạn khối "
            "4 và M bạn khối 5 đã đo chiều cao chi tiết. Mỗi cặp biểu diễn "
            "gồm đúng một bạn khối 4 và một bạn khối 5, sao cho chiều cao của "
            "hai bạn chênh lệch không vượt quá D đơn vị để đội hình thật đẹp "
            "mắt. Mỗi học sinh chỉ tham gia tối đa một cặp. Bạn Minh Anh muốn "
            "tìm cách ghép tạo ra nhiều cặp nhất có thể."
        ),
        "requirement": (
            "Cho N chiều cao a_1, ..., a_N của học sinh lớp 4, M chiều cao "
            "b_1, ..., b_M của học sinh lớp 5 và độ chênh tối đa cho phép D. "
            "Hãy tìm số cặp nhiều nhất có thể ghép sao cho mỗi cặp gồm một "
            "bạn lớp 4 và một bạn lớp 5 có |a_i - b_j| <= D."
        ),
        "inputDesc": (
            "Dòng đầu chứa ba số nguyên N, M, D cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, ..., a_N. "
            "Dòng thứ ba chứa M số nguyên dương b_1, ..., b_M."
        ),
        "outputDesc": "In ra một số nguyên không âm là số cặp tối đa ghép được.",
        "constraints": "1 <= N, M <= 10^5; 1 <= a_i, b_j <= 10^9; 0 <= D <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M <= 200; 1 <= a_i, b_j <= 10^4; 0 <= D <= 10^4.",
            "Subtest 2 (60%): 1 <= N, M <= 10^5; 1 <= a_i, b_j <= 10^9; 0 <= D <= 10^9.",
        ],
        "examples": [
            {
                "input": "4 4 5\n130 142 136 150\n134 148 139 160",
                "explanation": (
                    "Sắp xếp tăng dần hai danh sách thành [130, 136, 142, 150] và [134, 139, 148, 160]. "
                    "Với độ chênh tối đa 5, ta ghép được ba cặp hợp lệ là (130, 134), (136, 139) và (150, 148); bạn cao 142 và bạn cao 160 không thể ghép thêm. "
                    "Số cặp tối đa bằng 3."
                ),
            },
            {
                "input": "3 4 4\n125 140 132\n130 120 135 144",
                "explanation": (
                    "Hai dãy sau khi sắp tăng dần là [125, 132, 140] và [120, 130, 135, 144]. "
                    "Với độ chênh tối đa 4, bạn 125 không khớp với 120 hay 130, còn hai bạn 132 và 140 lần lượt ghép tốt với 130 và 144. "
                    "Tổng cộng ghép được nhiều nhất 2 cặp."
                ),
            },
        ],
        "steps": [
            "Đọc N, M, D cùng hai danh sách chiều cao a và b.",
            "Sắp xếp cả hai danh sách a và b theo thứ tự tăng dần.",
            "Dùng hai chỉ số i = 0 và j = 0: nếu |a[i] - b[j]| <= D thì ghép thành một cặp và tăng cả i lẫn j; ngược lại tăng chỉ số của bên có giá trị nhỏ hơn.",
            "Lặp cho tới khi một trong hai danh sách kết thúc rồi in tổng số cặp đã ghép.",
        ],
        "solution": (
            "# Sắp xếp tăng dần hai dãy rồi dùng hai con trỏ ghép cặp tham lam\n"
            "n, m, d = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "a.sort()\n"
            "b.sort()\n"
            "i = 0\n"
            "j = 0\n"
            "so_cap = 0\n"
            "while i < n and j < m:\n"
            "    if abs(a[i] - b[j]) <= d:\n"
            "        so_cap += 1\n"
            "        i += 1\n"
            "        j += 1\n"
            "    elif a[i] < b[j]:\n"
            "        i += 1\n"
            "    else:\n"
            "        j += 1\n"
            "print(so_cap)"
        ),
        "starterCode": (
            "n, m, d = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 4 5\n130 142 136 150\n134 148 139 160", 1),
            ("3 4 4\n125 140 132\n130 120 135 144", 1),
            ("3 3 0\n100 200 300\n300 100 250", 1),
            ("120 150 50\n" + " ".join(str(1000 + (i * 73) % 5000) for i in range(120)) + "\n" + " ".join(str(1000 + (i * 61) % 5000) for i in range(150)), 1),
            ("250 250 1000000\n" + " ".join(str(100000000 + (i * 9973) % 500000000) for i in range(250)) + "\n" + " ".join(str(100000000 + (i * 8837) % 500000000) for i in range(250)), 2),
            ("400 350 0\n" + " ".join(str(500000000 + i * 1000) for i in range(400)) + "\n" + " ".join(str(500000000 + i * 2000) for i in range(350)), 2),
            ("500 600 1000000000\n" + " ".join(str(1 + i * 1000000) for i in range(500)) + "\n" + " ".join(str(999999999 - i * 1000000) for i in range(600)), 2),
            ("700 700 500000\n" + " ".join(str(1000000 + (i * 77777) % 900000000) for i in range(700)) + "\n" + " ".join(str(1000000 + (i * 66667) % 900000000) for i in range(700)), 2),
            ("1000 900 10\n" + " ".join(str(999999990 - i * 100) for i in range(1000)) + "\n" + " ".join(str(999999990 - i * 100 + 5) for i in range(900)), 2),
            ("1200 1100 2500000\n" + " ".join(str(10000000 + (i * 48271) % 950000000) for i in range(1200)) + "\n" + " ".join(str(10000000 + (i * 69621) % 950000000) for i in range(1100)), 2),
        ],
    },
]
