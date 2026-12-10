# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 8 - Phần 2 (8B): 20 bài gốc cân bằng 45 bài/dạng cho 6 dạng cuối
(DL043..DL045, DT043..DT045, MP043..MP045, LH043..LH045, TU042..TU045, TT042..TT045).
"""

PROBLEMS = [
    # 1. DL043
    {
        "id": "DL043",
        "title": "Kẹp giá trị dãy số trong đoạn cho trước",
        "filename": "KEPGIATRI.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng thứ sáu, câu lạc bộ Khí tượng nhí của Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê tổng hợp bảng đo độ ẩm không khí trong vườn trường. "
            "Cảm biến ngoài trời đôi khi ghi nhận vài con số vọt lên quá cao hoặc tụt xuống quá thấp so với khung chuẩn mà cô giáo quy định. "
            "Trước khi vẽ biểu đồ trưng bày ở bảng tin, cả nhóm cần điều chỉnh mọi số đo lệch khung về đúng hai mốc giới hạn trên và dưới. "
            "Em hãy tính tổng các số đo sau khi chuẩn hóa cùng số lượt giá trị đã được chỉnh sửa."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N và hai ngưỡng tự nhiên T, H thỏa mãn T <= H. "
            "Hãy thực hiện phép kẹp giá trị trên từng phần tử của dãy theo quy tắc: "
            "nếu a_i < T thì thay a_i bằng T; nếu a_i > H thì thay a_i bằng H; "
            "nếu T <= a_i <= H thì giữ nguyên a_i. "
            "Hãy in ra hai số nguyên trên cùng một dòng: tổng các phần tử của dãy sau khi kẹp và số lượng phần tử đã bị thay đổi giá trị."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số tự nhiên N, T, H cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In hai số tự nhiên cách nhau bởi một dấu cách: số thứ nhất là tổng dãy sau khi kẹp, số thứ hai là số phần tử bị thay đổi."
        ),
        "constraints": "1 <= N <= 10^5; 0 <= T <= H <= 10^6; 0 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 0 <= T <= H <= 1000; 0 <= a_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= T <= H <= 10^6; 0 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 10 20\n5 12 25 10 8",
                "explanation": (
                    "Với khung [10, 20], các phần tử 5 và 8 nhỏ hơn 10 nên cùng đổi thành 10, còn 25 lớn hơn 20 nên đổi thành 20. "
                    "Hai phần tử 12 và 10 đã nằm trong đoạn nên được giữ nguyên, tạo thành dãy mới gồm 10, 12, 20, 10, 10. "
                    "Tổng dãy sau khi kẹp đạt 62 và có đúng 3 phần tử bị thay đổi."
                ),
            },
            {
                "input": "4 15 30\n15 20 35 30",
                "explanation": (
                    "Trong bốn số đã cho, ba số 15, 20 và 30 đều nằm gọn trong đoạn từ 15 đến 30 nên không đổi. "
                    "Riêng số 35 vượt ngưỡng trên nên bị hạ xuống bằng 30, khiến dãy trở thành 15, 20, 30, 30. "
                    "Cộng lại ta thu được tổng 95 với đúng 1 phần tử đã bị chỉnh sửa."
                ),
            },
        ],
        "solution": (
            "n, t, h = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "tong = 0\n"
            "doi = 0\n"
            "for i in range(n):\n"
            "    gia_tri = min(h, max(t, a[i]))\n"
            "    tong = tong + gia_tri\n"
            "    if gia_tri != a[i]:\n"
            "        doi = doi + 1\n"
            "print(tong, doi)"
        ),
        "starterCode": (
            "n, t, h = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 10 20\n5 12 25 10 8", 1),
            ("4 15 30\n15 20 35 30", 1),
            ("1 50 50\n0", 1),
            ("6 10 10\n10 10 10 10 10 10", 1),
            ("8 0 100\n0 50 100 101 200 0 99 1000", 2),
            ("5 500000 800000\n100000 500000 650000 800000 1000000", 2),
            ("10 250 750\n10 249 250 251 500 749 750 751 999 0", 2),
            ("500\n".replace("\n", " 100 400\n") + " ".join(str((i * 19 + 7) % 600) for i in range(500)), 2),
            ("5000 2000 8000\n" + " ".join(str((i * 131 + 17) % 10000) for i in range(5000)), 2),
            ("20000 100000 900000\n" + " ".join(str((i * 7919 + 53) % 1000001) for i in range(20000)), 2),
        ],
    },
    # 2. DL044
    {
        "id": "DL044",
        "title": "Đếm đoạn con có tổng chia hết cho K",
        "filename": "DOANCHIAHETK.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong ngày hội Đọc sách tại Thư viện Khoa học Tổng hợp Đà Nẵng bên bờ sông Hàn, Minh Châu xếp các chồng truyện thiếu nhi thành một hàng dài. "
            "Mỗi chồng có một số lượng quyển truyện nhất định để chuẩn bị đóng thành từng thùng quà gửi tặng các điểm trường vùng cao Hòa Vang. "
            "Ban tổ chức quy định mỗi thùng phải chứa đúng bội số quyển truyện theo chuẩn đóng gói chung và chỉ lấy từ những chồng đứng liền kề nhau. "
            "Minh Châu muốn biết có bao nhiêu cách chọn một đoạn chồng truyện liên tiếp đáp ứng yêu cầu đó."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N và số nguyên dương K. "
            "Một đoạn con liên tiếp của dãy được xác định bởi hai chỉ số (L, R) thỏa mãn 1 <= L <= R <= N, "
            "có tổng bằng a_L + a_{L+1} + ... + a_R. "
            "Hãy đếm số lượng đoạn con liên tiếp có tổng chia hết cho K."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số tự nhiên duy nhất là số đoạn con liên tiếp có tổng chia hết cho K."
        ),
        "constraints": "1 <= N <= 10^5; 2 <= K <= 10^4; 0 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 300; 2 <= K <= 100; 0 <= a_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 2 <= K <= 10^4; 0 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 3\n1 2 3 4 5",
                "explanation": (
                    "Các đoạn con liên tiếp có tổng chia hết cho 3 gồm [1, 2] có tổng 3, [3] có tổng 3, [1, 2, 3] có tổng 6 và [2, 3, 4] có tổng 9. "
                    "Ngoài ra còn ba đoạn nữa là [4, 5] tổng 9, [3, 4, 5] tổng 12 và cả dãy [1, 2, 3, 4, 5] tổng 15. "
                    "Đếm đầy đủ ta có tất cả 7 đoạn con thỏa mãn."
                ),
            },
            {
                "input": "4 5\n5 10 2 3",
                "explanation": (
                    "Những đoạn có tổng là bội của 5 bao gồm [5] tổng 5, [10] tổng 10, [5, 10] tổng 15 và [2, 3] tổng 5. "
                    "Hai đoạn mở rộng [10, 2, 3] có tổng 15 và [5, 10, 2, 3] có tổng 20 cũng đều chia hết cho 5. "
                    "Tổng cộng có 6 đoạn con liên tiếp đạt yêu cầu."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "dem = [0] * k\n"
            "dem[0] = 1\n"
            "du = 0\n"
            "kq = 0\n"
            "for x in a:\n"
            "    du = (du + x) % k\n"
            "    kq = kq + dem[du]\n"
            "    dem[du] = dem[du] + 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 3\n1 2 3 4 5", 1),
            ("4 5\n5 10 2 3", 1),
            ("1 7\n14", 1),
            ("5 4\n1 1 1 0 3", 1),
            ("6 2\n0 0 0 0 0 0", 2),
            ("8 9\n1 2 3 4 5 6 7 8", 2),
            ("10 7\n7 14 21 1 6 2 5 3 4 7", 2),
            ("400 17\n" + " ".join(str((i * 23 + 5) % 1000) for i in range(400)), 2),
            ("4000 97\n" + " ".join(str((i * 53 + 11) % 50000) for i in range(4000)), 2),
            ("20000 997\n" + " ".join(str((i * 1009 + 7) % 1000000) for i in range(20000)), 2),
        ],
    },
    # 3. DL045
    {
        "id": "DL045",
        "title": "Tổng lớn nhất của hai phần tử cách xa nhau",
        "filename": "TONGCAPXA.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Dọc đường đi bộ Bạch Đằng nhìn ra cầu Rồng, ban tổ chức Lễ hội Ánh sáng đặt một hàng trụ đèn nghệ thuật được đánh số lần lượt. "
            "Mỗi trụ đèn có độ sáng định mức riêng ghi trong bản thiết kế của đội kỹ thuật phường Hải Châu. "
            "Để tạo điểm nhấn cân đối, kỹ sư muốn chọn hai trụ đèn cách nhau tối thiểu một số vị trí quy định sao cho tổng độ sáng cao nhất. "
            "Đồng thời, báo cáo cũng cần ghi độ sáng lớn nhất của một trụ trên cả tuyến."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N và số nguyên dương K thỏa mãn 1 <= K < N. "
            "Hãy tìm tổng lớn nhất của một cặp phần tử (a_i + a_j) sao cho 1 <= i < j <= N và khoảng cách chỉ số j - i >= K. "
            "In kết quả trên hai dòng: dòng thứ nhất ghi tổng lớn nhất của cặp phần tử thỏa mãn điều kiện khoảng cách, "
            "dòng thứ hai ghi giá trị lớn nhất trong toàn bộ dãy a."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng thứ nhất in tổng lớn nhất của cặp (a_i + a_j) với j - i >= K. "
            "Dòng thứ hai in giá trị lớn nhất của toàn bộ dãy."
        ),
        "constraints": "3 <= N <= 10^5; 1 <= K < N; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 300; 1 <= K < N; 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= K < N; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "6 2\n4 9 3 7 8 5",
                "explanation": (
                    "Ta cần chọn hai vị trí cách nhau ít nhất 2 bước nên không được ghép hai số đứng cạnh nhau. "
                    "Ghép phần tử thứ hai là 9 với phần tử thứ năm là 8 (cách nhau 3 bước) cho tổng 17, lớn hơn mọi cặp hợp lệ khác. "
                    "Ngoài ra, phần tử lớn nhất trên toàn dãy là 9."
                ),
            },
            {
                "input": "5 3\n10 20 15 6 12",
                "explanation": (
                    "Với khoảng cách tối thiểu 3, chỉ có ba cặp chỉ số hợp lệ là (1, 4), (1, 5) và (2, 5) cho các tổng lần lượt là 16, 22 và 32. "
                    "Vì thế tổng cặp lớn nhất đạt 32 từ hai số 20 và 12. "
                    "Giá trị lớn nhất của cả năm số là 20."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "max_trai = a[0]\n"
            "tong_max = a[0] + a[k]\n"
            "j = k\n"
            "while j < n:\n"
            "    if a[j - k] > max_trai:\n"
            "        max_trai = a[j - k]\n"
            "    cur = max_trai + a[j]\n"
            "    if cur > tong_max:\n"
            "        tong_max = cur\n"
            "    j = j + 1\n"
            "lon_nhat = a[0]\n"
            "for x in a:\n"
            "    if x > lon_nhat:\n"
            "        lon_nhat = x\n"
            "print(tong_max)\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 2\n4 9 3 7 8 5", 1),
            ("5 3\n10 20 15 6 12", 1),
            ("3 2\n7 100 9", 1),
            ("4 1\n5 5 5 5", 1),
            ("7 6\n120 999 888 777 666 555 340", 2),
            ("8 3\n1000000 1 2 3 999999 4 5 999998", 2),
            ("10 4\n15 40 22 90 11 85 33 70 60 25", 2),
            ("500 50\n" + " ".join(str((i * 41 + 13) % 1000 + 1) for i in range(500)), 2),
            ("4000 500\n" + " ".join(str((i * 197 + 29) % 100000 + 1) for i in range(4000)), 2),
            ("20000 1234\n" + " ".join(str((i * 3571 + 19) % 1000000 + 1) for i in range(20000)), 2),
        ],
    },
    # 4. DT043
    {
        "id": "DT043",
        "title": "Đếm cặp số tổng lẻ và tích chia hết cho 6",
        "filename": "CAPLETICH6.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ sinh hoạt ngoại khóa tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, thầy giáo tổ chức trò chơi ghép thẻ số may mắn cho cả lớp. "
            "Mỗi học sinh giữ một tấm thẻ ghi sẵn một số tự nhiên đặt xếp hàng trên bàn giáo viên theo đúng thứ tự danh sách. "
            "Hai tấm thẻ ở hai vị trí khác nhau sẽ tạo thành một cặp ăn ý nếu tổng hai số là số lẻ và đồng thời tích hai số chia hết cho 6. "
            "Em hãy giúp lớp trưởng đếm xem có tất cả bao nhiêu cặp thẻ ăn ý như vậy."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Hãy đếm số cặp chỉ số (i, j) với 1 <= i < j <= N sao cho cả hai điều kiện sau đều đồng thời xảy ra: "
            "tổng a_i + a_j là một số lẻ, và tích a_i * a_j chia hết cho 6."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số tự nhiên duy nhất là số cặp chỉ số (i, j) thỏa mãn yêu cầu."
        ),
        "constraints": "2 <= N <= 200; 0 <= a_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 30; 0 <= a_i <= 100.",
            "Subtest 2 (60%): 2 <= N <= 200; 0 <= a_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "5\n2 3 4 5 6",
                "explanation": (
                    "Xét mọi cặp hai vị trí khác nhau, bốn cặp (2, 3), (3, 4), (3, 6) và (5, 6) đều có tổng là số lẻ lần lượt bằng 5, 7, 9, 11. "
                    "Tích tương ứng của chúng là 6, 12, 18 và 30 đều chia hết cho 6. "
                    "Các cặp còn lại hoặc có tổng chẵn, hoặc có tích không chia hết cho 6 nên tổng số cặp thỏa mãn là 4."
                ),
            },
            {
                "input": "4\n1 6 9 2",
                "explanation": (
                    "Các cặp mang tổng lẻ là (1, 6), (1, 2), (6, 9) và (9, 2). "
                    "Kiểm tra điều kiện chia hết cho 6 của tích thì (1, 6) cho 6, (6, 9) cho 54 và (9, 2) cho 18 đều đạt, riêng (1, 2) có tích bằng 2 bị loại. "
                    "Do đó dãy này có đúng 3 cặp thỏa mãn."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = 0\n"
            "for i in range(n):\n"
            "    for j in range(i + 1, n):\n"
            "        if (a[i] + a[j]) % 2 == 1 and (a[i] * a[j]) % 6 == 0:\n"
            "            dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n2 3 4 5 6", 1),
            ("4\n1 6 9 2", 1),
            ("2\n0 1", 1),
            ("5\n1 3 5 7 9", 1),
            ("6\n2 4 6 8 10 12", 2),
            ("8\n0 1 2 3 4 5 6 7", 2),
            ("10\n6 6 1 1 3 2 9 4 12 5", 2),
            ("50\n" + " ".join(str(i % 15) for i in range(50)), 2),
            ("120\n" + " ".join(str((i * 17 + 3) % 500) for i in range(120)), 2),
            ("200\n" + " ".join(str((i * 97 + 11) % 10001) for i in range(200)), 2),
        ],
    },
    # 5. DT044
    {
        "id": "DT044",
        "title": "Đếm cặp số có cùng số dư khi chia cho K",
        "filename": "CUNGSODUK.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại buổi tập huấn đội tuyển Tin học trẻ ở phường Ngũ Hành Sơn, cô giáo phát cho các bạn bộ thẻ đánh số liên tiếp từ 1 đến N. "
            "Mỗi tấm thẻ được xếp vào các giỏ phân loại dựa trên phần dư khi lấy số ghi trên thẻ chia cho một số nguyên dương K cho trước. "
            "Hai tấm thẻ nằm chung một giỏ sẽ tạo thành một cặp đồng dư để ghép nhóm luyện tập. "
            "Với số lượng thẻ có thể lên tới hàng tỷ, em hãy tính nhanh xem có tất cả bao nhiêu cặp thẻ đồng dư."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. "
            "Hãy đếm số cặp số nguyên dương (a, b) thỏa mãn 1 <= a < b <= N sao cho a và b có cùng phần dư khi chia cho K "
            "(tức là a % K == b % K)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương N và K cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số tự nhiên duy nhất là số cặp (a, b) thỏa mãn điều kiện."
        ),
        "constraints": "2 <= N <= 10^9; 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1000; 1 <= K <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^9; 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 3",
                "explanation": (
                    "Các số từ 1 đến 5 chia cho 3 lần lượt cho số dư là 1, 2, 0, 1 và 2. "
                    "Ta ghép được cặp (1, 4) cùng dư 1 và cặp (2, 5) cùng dư 2, còn số 3 đứng một mình ở nhóm dư 0. "
                    "Như vậy có tổng cộng 2 cặp thỏa mãn."
                ),
            },
            {
                "input": "8 3",
                "explanation": (
                    "Nhóm chia 3 dư 1 gồm ba số 1, 4, 7 tạo ra 3 cặp, nhóm dư 2 gồm 2, 5, 8 cũng tạo ra 3 cặp. "
                    "Nhóm chia hết cho 3 gồm hai số 3 và 6 tạo thêm 1 cặp nữa. "
                    "Cộng cả ba nhóm lại, ta thu được tất cả 7 cặp."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "q = n // k\n"
            "r = n % k\n"
            "nhom_lon = r * (q + 1) * q // 2\n"
            "nhom_nho = (k - r) * q * (q - 1) // 2\n"
            "print(nhom_lon + nhom_nho)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 3", 1),
            ("8 3", 1),
            ("10 1", 1),
            ("7 10", 1),
            ("100 5", 2),
            ("1000 7", 2),
            ("1000000 1000", 2),
            ("999999999 12345", 2),
            ("1000000000 1", 2),
            ("1000000000 999983", 2),
        ],
    },
    # 6. DT045
    {
        "id": "DT045",
        "title": "Đếm bộ ba số nguyên dương có tích chẵn",
        "filename": "BOBATICHCHAN.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Ở khu vui chơi công nghệ gần cầu Trần Thị Lý, Gia Bảo tham gia thử thách mở khóa chiếc rương kho báu bằng mật mã ba vòng xoay số. "
            "Vòng xoay thứ nhất có các số từ 1 đến N, vòng thứ hai từ 1 đến M và vòng thứ ba từ 1 đến P. "
            "Cơ chế khóa quy định một bộ ba mật mã hợp lệ khi tích ba con số trên ba vòng xoay tạo thành một số chẵn. "
            "Vì số lượng tổ hợp có thể vô cùng lớn, hãy tính số bộ ba hợp lệ sau khi chia lấy dư cho 1000000007."
        ),
        "requirement": (
            "Cho ba số nguyên dương N, M, P. "
            "Hãy đếm số bộ ba số nguyên dương (a, b, c) thỏa mãn 1 <= a <= N, 1 <= b <= M, 1 <= c <= P "
            "sao cho tích a * b * c là một số chẵn. "
            "Vì kết quả có thể rất lớn, hãy in phần dư của kết quả khi chia cho 1000000007."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương N, M, P cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số tự nhiên duy nhất là phần dư của số bộ ba hợp lệ khi chia cho 1000000007."
        ),
        "constraints": "1 <= N, M, P <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M, P <= 100.",
            "Subtest 2 (60%): 1 <= N, M, P <= 10^9.",
        ],
        "examples": [
            {
                "input": "2 2 2",
                "explanation": (
                    "Với mỗi vòng chọn từ 1 đến 2, có tất cả 2 * 2 * 2 = 8 bộ ba số nguyên dương. "
                    "Duy nhất bộ ba (1, 1, 1) gồm toàn số lẻ mới cho tích bằng 1 là số lẻ. "
                    "Bảy bộ ba còn lại đều cho tích chẵn nên đáp án là 7."
                ),
            },
            {
                "input": "3 4 5",
                "explanation": (
                    "Tổng số bộ ba có thể lập từ ba vòng xoay là 3 * 4 * 5 = 60 bộ. "
                    "Số cách chọn cả ba số đều lẻ là 2 * 2 * 3 = 12 bộ (vì từ 1 đến 3 có 2 số lẻ, đến 4 có 2 số lẻ và đến 5 có 3 số lẻ). "
                    "Lấy 60 trừ đi 12, ta còn lại 48 bộ ba có tích chẵn."
                ),
            },
        ],
        "solution": (
            "n, m, p = map(int, input().split())\n"
            "mod = 1000000007\n"
            "tong = n * m * p\n"
            "toan_le = ((n + 1) // 2) * ((m + 1) // 2) * ((p + 1) // 2)\n"
            "kq = (tong - toan_le) % mod\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, m, p = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 2 2", 1),
            ("3 4 5", 1),
            ("1 1 1", 1),
            ("1 1 2", 1),
            ("10 20 30", 2),
            ("99 99 99", 2),
            ("100000 100000 100000", 2),
            ("999999999 999999999 999999999", 2),
            ("1000000000 1000000000 1000000000", 2),
            ("123456789 987654321 555555555", 2),
        ],
    },
    # 7. MP043
    {
        "id": "MP043",
        "title": "Phân định thắng thua trò chơi ba vòng",
        "filename": "DOANDIEM3VONG.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Chiều thứ bảy, sân Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê rộn ràng tiếng cổ vũ cuộc thi đố vui kiến thức giữa hai đội Sao Mai và Bình Minh. "
            "Trận chung kết diễn ra qua đúng ba vòng thi hấp dẫn, mỗi vòng hai đội đều được ban giám khảo chấm điểm độc lập. "
            "Đội có tổng điểm ba vòng cao hơn sẽ giành cúp vô địch, còn nếu tổng điểm ngang nhau thì đội nào ghi điểm cao hơn ở vòng ba quyết định sẽ thắng. "
            "Em hãy viết chương trình công bố kết quả cuối cùng của trận đấu."
        ),
        "requirement": (
            "Cho 3 số tự nhiên là điểm ba vòng thi của đội Sao Mai và 3 số tự nhiên là điểm ba vòng thi của đội Bình Minh. "
            "Tính tổng điểm của mỗi đội; đội nào có tổng điểm lớn hơn thì thắng. "
            "Nếu tổng điểm hai đội bằng nhau, xét tiếp điểm ở vòng thứ 3: đội nào có điểm vòng 3 lớn hơn thì thắng. "
            "Nếu cả tổng điểm lẫn điểm vòng 3 đều bằng nhau thì hai đội hòa. "
            "In ra SAO MAI nếu đội Sao Mai thắng, BINH MINH nếu đội Bình Minh thắng, hoặc HOA nếu hòa."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số tự nhiên a_1, a_2, a_3 là điểm 3 vòng của đội Sao Mai. "
            "Dòng thứ hai chứa ba số tự nhiên b_1, b_2, b_3 là điểm 3 vòng của đội Bình Minh."
        ),
        "outputDesc": (
            "In đúng một trong ba chuỗi: SAO MAI, BINH MINH hoặc HOA."
        ),
        "constraints": "0 <= a_1, a_2, a_3, b_1, b_2, b_3 <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 0 <= điểm mỗi vòng <= 100.",
            "Subtest 2 (60%): 0 <= điểm mỗi vòng <= 10^4.",
        ],
        "examples": [
            {
                "input": "15 20 18\n12 22 19",
                "explanation": (
                    "Đội Sao Mai ghi được tổng 15 + 20 + 18 = 53 điểm, bằng đúng tổng 12 + 22 + 19 = 53 điểm của đội Bình Minh. "
                    "Do hòa tổng điểm, ban giám khảo so sánh vòng 3 thì Bình Minh đạt 19 điểm cao hơn 18 điểm của Sao Mai. "
                    "Vì vậy đội chiến thắng là BINH MINH."
                ),
            },
            {
                "input": "25 14 16\n18 17 15",
                "explanation": (
                    "Tổng điểm ba vòng của đội Sao Mai là 25 + 14 + 16 = 55 điểm. "
                    "Trong khi đó đội Bình Minh đạt tổng 18 + 17 + 15 = 50 điểm, thấp hơn đối thủ 5 điểm. "
                    "Không cần xét chỉ số phụ, đội thắng cuộc là SAO MAI."
                ),
            },
        ],
        "solution": (
            "a1, a2, a3 = map(int, input().split())\n"
            "b1, b2, b3 = map(int, input().split())\n"
            "tong_a = a1 + a2 + a3\n"
            "tong_b = b1 + b2 + b3\n"
            "if tong_a > tong_b:\n"
            "    print('SAO MAI')\n"
            "elif tong_b > tong_a:\n"
            "    print('BINH MINH')\n"
            "elif a3 > b3:\n"
            "    print('SAO MAI')\n"
            "elif b3 > a3:\n"
            "    print('BINH MINH')\n"
            "else:\n"
            "    print('HOA')"
        ),
        "starterCode": (
            "a1, a2, a3 = map(int, input().split())\n"
            "b1, b2, b3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("15 20 18\n12 22 19", 1),
            ("25 14 16\n18 17 15", 1),
            ("10 20 30\n15 15 30", 1),
            ("0 0 0\n0 0 0", 1),
            ("50 40 30\n60 35 25", 2),
            ("100 200 300\n200 200 201", 2),
            ("1000 2000 3000\n3000 1000 2000", 2),
            ("9999 10000 5000\n10000 9999 5000", 2),
            ("4500 3200 1800\n4000 3700 1801", 2),
            ("8000 7000 6000\n6000 7000 7999", 2),
        ],
    },
    # 8. MP044
    {
        "id": "MP044",
        "title": "Ngày đầu tiên bình nước đầy tràn",
        "filename": "BINHNUOCTRAN.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong vườn sinh thái của Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, các bạn đặt một bể chứa nước mưa để tưới rau xanh. "
            "Ban đầu bể cạn hoàn toàn và bắt đầu hứng nước từ ngày thứ nhất theo lịch thời tiết đều đặn hằng tuần. "
            "Sáu ngày đầu tuần nắng ráo nên mỗi ban ngày bể hứng một lượng nước vừa phải, riêng mỗi ngày Chủ Nhật thứ bảy mưa lớn nên lượng hứng tăng vọt. "
            "Nếu bể chưa đầy ngay ban ngày thì đến đêm nước bay hơi bớt một phần cố định; hãy tìm ngày đầu tiên bể đầy."
        ),
        "requirement": (
            "Một bể nước có dung tích V lít, ban đầu có 0 lít nước. Các ngày được đánh số 1, 2, 3, ... "
            "Vào ban ngày của ngày thứ d: nếu d không chia hết cho 7 thì bể nhận thêm A lít nước; "
            "nếu d chia hết cho 7 (Chủ Nhật mưa lớn) thì bể nhận thêm C lít nước. "
            "Ngay sau khi nhận nước ban ngày, nếu tổng lượng nước trong bể đạt từ V lít trở lên thì bể đầy ngay trong ngày d và quá trình dừng lại. "
            "Ngược lại (nếu vẫn nhỏ hơn V lít), đến cuối ngày lượng nước trong bể bị bay hơi mất B lít (biết B < A <= C). "
            "Hãy tìm số thứ tự của ngày đầu tiên bể nước đầy."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương V, A, B, C cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là ngày đầu tiên bể đầy nước."
        ),
        "constraints": "1 <= V <= 10^14; 1 <= B < A <= C <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= V <= 10^5; 1 <= B < A <= C <= 1000.",
            "Subtest 2 (60%): 1 <= V <= 10^14; 1 <= B < A <= C <= 10^9.",
        ],
        "examples": [
            {
                "input": "10 4 2 8",
                "explanation": (
                    "Ngày 1 bể hứng 4 lít rồi cuối ngày bay hơi còn 2 lít; ngày 2 lên 6 lít rồi còn 4 lít; ngày 3 lên 8 lít rồi còn 6 lít. "
                    "Sang ban ngày của ngày thứ 4, bể hứng thêm 4 lít nên đạt đúng 10 lít bằng dung tích V. "
                    "Vì bể đã đầy ngay ban ngày nên quá trình kết thúc ở ngày 4."
                ),
            },
            {
                "input": "20 4 2 10",
                "explanation": (
                    "Trong 6 ngày bình thường đầu tiên, mỗi ngày bể giữ lại được 4 - 2 = 2 lít và mức cao nhất vào ban ngày thứ 6 mới đạt 14 lít, chưa đầy. "
                    "Kết thúc ngày 6 bể đang chứa 12 lít nước. "
                    "Đến ngày thứ 7 trời mưa lớn hứng thêm 10 lít giúp mực nước vọt lên 22 lít vượt mức 20 lít, nên bể đầy ở ngày 7."
                ),
            },
        ],
        "solution": (
            "v, a, b, c = map(int, input().split())\n"
            "lo = 1\n"
            "hi = v // (a - b) + 7\n"
            "while lo < hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    cn_truoc = (mid - 1) // 7\n"
            "    thuong_truoc = (mid - 1) - cn_truoc\n"
            "    nuoc = thuong_truoc * (a - b) + cn_truoc * (c - b)\n"
            "    if mid % 7 == 0:\n"
            "        nuoc = nuoc + c\n"
            "    else:\n"
            "        nuoc = nuoc + a\n"
            "    if nuoc >= v:\n"
            "        hi = mid\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "print(lo)"
        ),
        "starterCode": (
            "v, a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 4 2 8", 1),
            ("20 4 2 10", 1),
            ("5 10 3 20", 1),
            ("23 4 2 10", 1),
            ("100 7 5 25", 2),
            ("10000 15 10 50", 2),
            ("1000000000 100 99 500", 2),
            ("1000000000000 1000 999 5000", 2),
            ("100000000000000 1000000000 999999999 1000000000", 2),
            ("98765432101234 500000 400000 2000000", 2),
        ],
    },
    # 9. MP045
    {
        "id": "MP045",
        "title": "Số bước nhảy quân cờ chẵn lẻ",
        "filename": "NHAYCOCHANLE.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên bãi cát phẳng mịn ở biển Mỹ Khê phường Sơn Trà, nhóm học sinh Trường Tiểu học Huỳnh Ngọc Huệ kẻ một đường thẳng chia thành vô số vạch đều nhau. "
            "Quân cờ gỗ xuất phát từ vạch 0 và chỉ nhảy thẳng về phía trước theo hai kiểu bước xen kẽ rất vui mắt. "
            "Ở những lượt nhảy thứ lẻ quân cờ tiến theo luật bước lẻ, còn ở các lượt thứ chẵn thì tiến theo luật bước chẵn. "
            "Các bạn muốn biết quân cờ cần ít nhất bao nhiêu lượt nhảy để chạm tới hoặc vượt qua vạch đích."
        ),
        "requirement": (
            "Trên trục số vô hạn, một quân cờ bắt đầu tại tọa độ 0. "
            "Quân cờ thực hiện các bước nhảy đánh số từ 1, 2, 3, ... về phía chiều dương: "
            "ở mỗi bước thứ lẻ (bước 1, 3, 5, ...) quân cờ tiến thêm A đơn vị; "
            "ở mỗi bước thứ chẵn (bước 2, 4, 6, ...) quân cờ tiến thêm B đơn vị. "
            "Cho đích đến là tọa độ D, hãy tính số bước nhảy ít nhất để tọa độ quân cờ đạt lớn hơn hoặc bằng D."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương A, B, D cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số bước nhảy ít nhất cần thực hiện."
        ),
        "constraints": "1 <= A, B <= 10^9; 1 <= D <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1000; 1 <= D <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B <= 10^9; 1 <= D <= 10^14.",
        ],
        "examples": [
            {
                "input": "5 3 13",
                "explanation": (
                    "Ở bước 1 quân cờ tiến 5 đơn vị đến tọa độ 5, sang bước 2 tiến thêm 3 đơn vị đến tọa độ 8. "
                    "Tới bước 3 là bước lẻ nên quân cờ nhảy thêm 5 đơn vị chạm đúng vạch đích 13. "
                    "Do đó quân cờ chỉ cần ít nhất 3 bước nhảy."
                ),
            },
            {
                "input": "4 6 20",
                "explanation": (
                    "Mỗi cặp hai bước liên tiếp đưa quân cờ đi xa thêm 4 + 6 = 10 đơn vị. "
                    "Sau đúng 2 cặp như vậy tức 4 bước nhảy (qua các vị trí 4, 10, 14 và 20), quân cờ dừng chính xác ở đích 20. "
                    "Số bước nhảy tối thiểu cần thực hiện là 4."
                ),
            },
        ],
        "solution": (
            "a, b, d = map(int, input().split())\n"
            "chu_ky = a + b\n"
            "cap = d // chu_ky\n"
            "du = d % chu_ky\n"
            "if du == 0:\n"
            "    print(cap * 2)\n"
            "elif du <= a:\n"
            "    print(cap * 2 + 1)\n"
            "else:\n"
            "    print(cap * 2 + 2)"
        ),
        "starterCode": (
            "a, b, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 3 13", 1),
            ("4 6 20", 1),
            ("10 2 7", 1),
            ("3 9 10", 1),
            ("1 1 1", 2),
            ("100 200 301", 2),
            ("7 13 1000000", 2),
            ("1000000000 1000000000 100000000000000", 2),
            ("1 1000000000 99999999999999", 2),
            ("123456789 987654321 55555555555555", 2),
        ],
    },
    # 10. LH043
    {
        "id": "LH043",
        "title": "Diện tích phần tranh và viền khung gỗ",
        "filename": "VIENKHUNGTRANH.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Nhân dịp triển lãm tranh thiếu nhi tại Cung Thiếu nhi Đà Nẵng, Khánh Ngọc mang bức tranh vẽ cầu Sông Hàn đi đóng khung gỗ thông. "
            "Bác thợ mộc làm một khung hình chữ nhật có viền gỗ dày đều ở cả bốn cạnh để bảo vệ bức vẽ bên trong thật chắc chắn. "
            "Khi kiểm tra lại bản ghi kích thước, Khánh Ngọc tò mò muốn biết diện tích phần mặt tranh nhìn thấy là bao nhiêu. "
            "Ngoài ra bạn cũng muốn tính diện tích riêng của dải viền gỗ xung quanh khung."
        ),
        "requirement": (
            "Một khung tranh hình chữ nhật có kích thước phủ bì bên ngoài là chiều dài D và chiều rộng R. "
            "Bốn cạnh của khung có độ dày viền gỗ đồng đều là W (biết D > 2*W và R > 2*W), "
            "bao quanh một phần tranh hình chữ nhật ở chính giữa. "
            "Hãy tính và in ra hai số nguyên dương trên cùng một dòng: diện tích phần tranh nhìn thấy bên trong và diện tích riêng phần viền gỗ của khung."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương D, R, W cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In hai số nguyên dương cách nhau bởi một dấu cách: diện tích phần tranh bên trong và diện tích phần viền gỗ."
        ),
        "constraints": "3 <= D, R <= 10^4; 1 <= W <= 4000; D > 2*W và R > 2*W.",
        "subtests": [
            "Subtest 1 (40%): 3 <= D, R <= 100; 1 <= W <= 40.",
            "Subtest 2 (60%): 3 <= D, R <= 10^4; 1 <= W <= 4000.",
        ],
        "examples": [
            {
                "input": "10 8 1",
                "explanation": (
                    "Bỏ đi độ dày 1 ở mỗi phía, phần tranh bên trong có kích thước (10 - 2) x (8 - 2) = 8 x 6 nên diện tích bằng 48. "
                    "Toàn bộ khung hình chữ nhật lớn có diện tích 10 x 8 = 80. "
                    "Do đó diện tích riêng phần viền gỗ là 80 - 48 = 32."
                ),
            },
            {
                "input": "20 14 2",
                "explanation": (
                    "Phần tranh nằm lọt lòng có chiều dài 20 - 4 = 16 và chiều rộng 14 - 4 = 10, cho diện tích 160. "
                    "Diện tích toàn khung phủ bì đạt 20 x 14 = 280. "
                    "Trừ phần tranh đi, ta thu được diện tích phần viền gỗ bằng 280 - 160 = 120."
                ),
            },
        ],
        "solution": (
            "d, r, w = map(int, input().split())\n"
            "tranh = (d - 2 * w) * (r - 2 * w)\n"
            "vien = d * r - tranh\n"
            "print(tranh, vien)"
        ),
        "starterCode": (
            "d, r, w = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 8 1", 1),
            ("20 14 2", 1),
            ("3 3 1", 1),
            ("50 30 5", 1),
            ("100 100 49", 2),
            ("500 320 25", 2),
            ("1200 850 100", 2),
            ("5000 4000 500", 2),
            ("9999 8888 1234", 2),
            ("10000 10000 4000", 2),
        ],
    },
    # 11. LH044
    {
        "id": "LH044",
        "title": "Đếm điểm lưới trong góc phần tư hình tròn",
        "filename": "DIEMTRONGTRON.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong góc vườn hình vuông lát gạch ô cờ ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, thầy phụ trách lắp một vòi phun tưới tự động ngay tại góc gốc tọa độ. "
            "Tia nước quay đều phủ kín một góc phần tư hình tròn có bán kính cố định tính từ vị trí đặt vòi phun. "
            "Các chậu hoa nhỏ chỉ được đặt tại những giao điểm có tọa độ nguyên không âm của lưới gạch. "
            "Em hãy đếm xem có tất cả bao nhiêu vị trí đặt chậu hoa nhận được nước tưới từ vòi phun này."
        ),
        "requirement": (
            "Cho số nguyên dương R. "
            "Trên mặt phẳng tọa độ, hãy đếm số điểm có tọa độ nguyên (x, y) thỏa mãn đồng thời ba điều kiện: "
            "x >= 0, y >= 0 và x^2 + y^2 <= R^2."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương R."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số điểm tọa độ nguyên thỏa mãn yêu cầu."
        ),
        "constraints": "1 <= R <= 200000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= R <= 500.",
            "Subtest 2 (60%): 1 <= R <= 200000.",
        ],
        "examples": [
            {
                "input": "2",
                "explanation": (
                    "Với x = 0 ta chọn được ba điểm (0, 0), (0, 1) và (0, 2) đều có tổng bình phương không quá 4. "
                    "Với x = 1 ta có hai điểm (1, 0) và (1, 1), còn với x = 2 chỉ có đúng một điểm là (2, 0). "
                    "Cộng lại ta được 3 + 2 + 1 = 6 điểm tọa độ nguyên."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Khi x chạy từ 0 đến 5, số giá trị y không âm sao cho x^2 + y^2 <= 25 lần lượt là 6, 5, 5, 5, 4 và 1. "
                    "Chẳng hạn tại x = 3 thì y nhận từ 0 đến 4 (5 điểm), còn tại x = 4 thì y nhận từ 0 đến 3 (4 điểm). "
                    "Tổng số điểm đếm được là 6 + 5 + 5 + 5 + 4 + 1 = 26."
                ),
            },
        ],
        "solution": (
            "r = int(input())\n"
            "r2 = r * r\n"
            "y = r\n"
            "dem = 0\n"
            "for x in range(r + 1):\n"
            "    x2 = x * x\n"
            "    while y >= 0 and x2 + y * y > r2:\n"
            "        y = y - 1\n"
            "    dem = dem + y + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "r = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2", 1),
            ("5", 1),
            ("1", 1),
            ("10", 1),
            ("100", 2),
            ("500", 2),
            ("1234", 2),
            ("25000", 2),
            ("100000", 2),
            ("200000", 2),
        ],
    },
    # 12. LH045
    {
        "id": "LH045",
        "title": "Tổng số ô xanh trên các khung viền đồng tâm",
        "filename": "KHUNGVIENXANH.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị trang trí sân khấu hội diễn văn nghệ phường Liên Chiểu, các bạn học sinh lát một thảm gạch vuông cỡ lớn gồm nhiều ô vuông bằng nhau. "
            "Các ô gạch được chia thành nhiều khung viền lồng đồng tâm từ mép ngoài cùng đi dần vào chính giữa thảm. "
            "Đội mỹ thuật quyết định sơn xen kẽ hai màu sắc tươi sáng: khung ngoài cùng màu Xanh, khung kế tiếp màu Vàng, rồi lại Xanh và Vàng cho đến tận tâm. "
            "Em hãy tính tổng số ô vuông màu Xanh để đội chuẩn bị đủ lượng sơn cần thiết."
        ),
        "requirement": (
            "Cho bảng vuông kích thước N x N với N là số nguyên dương chẵn. "
            "Bảng được chia thành đúng N // 2 khung viền đồng tâm dày 1 ô, đánh số từ 1 (khung viền ngoài cùng) vào đến khung N // 2 (khung 2 x 2 ở tâm). "
            "Các khung có số thứ tự lẻ (khung 1, 3, 5, ...) được tô màu Xanh, còn các khung có số thứ tự chẵn (khung 2, 4, 6, ...) được tô màu Vàng. "
            "Hãy tính tổng số ô vuông được tô màu Xanh trên toàn bộ bảng."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương chẵn N."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số ô vuông được tô màu Xanh."
        ),
        "constraints": "2 <= N <= 10^9; N là số chẵn.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1000; N là số chẵn.",
            "Subtest 2 (60%): 2 <= N <= 10^9; N là số chẵn.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Bảng 4 x 4 có 16 ô chia làm 2 khung đồng tâm từ ngoài vào trong. "
                    "Khung ngoài cùng (vòng 1) tô màu Xanh chứa 12 ô, còn khung bên trong (vòng 2) tô màu Vàng chứa 4 ô. "
                    "Vì vậy tổng số ô màu Xanh trên bảng là 12."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Bảng 6 x 6 gồm 3 khung đồng tâm với số ô lần lượt từ ngoài vào trong là 20 ô, 12 ô và 4 ô. "
                    "Hai khung lẻ là vòng 1 (20 ô) và vòng 3 (4 ô) được tô màu Xanh, còn vòng 2 tô màu Vàng. "
                    "Cộng hai khung Xanh lại, ta thu được 20 + 4 = 24 ô."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "m = n // 2\n"
            "so_vong = (m + 1) // 2\n"
            "vong_dau = 4 * (n - 1)\n"
            "k_cuoi = 2 * so_vong - 1\n"
            "vong_cuoi = 4 * (n - 2 * k_cuoi + 1)\n"
            "kq = so_vong * (vong_dau + vong_cuoi) // 2\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4", 1),
            ("6", 1),
            ("2", 1),
            ("8", 1),
            ("10", 2),
            ("100", 2),
            ("10000", 2),
            ("12345678", 2),
            ("999999998", 2),
            ("1000000000", 2),
        ],
    },
    # 13. TU042
    {
        "id": "TU042",
        "title": "Cân bằng số bi trong ba chiếc hộp",
        "filename": "CHIA3HOPBI.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sau buổi giao lưu trò chơi dân gian ở công viên biển Đông phường Sơn Trà, Quốc Bảo mang về ba chiếc hộp gỗ đựng bi ve nhiều màu. "
            "Số bi trong ba hộp đang chênh lệch rõ rệt, nhưng trong túi áo Quốc Bảo vẫn còn sẵn một số viên bi dự phòng. "
            "Cậu muốn chia hết số bi dự phòng vào ba hộp mà không lấy ra viên nào từ các hộp cũ để cả ba hộp có số bi bằng nhau. "
            "Hãy kiểm tra giúp Quốc Bảo xem mong muốn đó có thực hiện được hay không."
        ),
        "requirement": (
            "Cho bốn số tự nhiên A, B, C và K, trong đó A, B, C là số viên bi ban đầu ở ba chiếc hộp và K là số viên bi dự phòng. "
            "Ta cần phân phát hết toàn bộ K viên bi dự phòng vào ba hộp (chỉ được thêm vào, không được lấy bi ra khỏi hộp) "
            "sao cho cuối cùng số viên bi ở cả ba hộp đều bằng nhau. "
            "Nếu có thể thực hiện được, hãy in YES; ngược lại, in NO."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số tự nhiên A, B, C, K cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In YES nếu có thể làm cả ba hộp bằng nhau, ngược lại in NO."
        ),
        "constraints": "0 <= A, B, C, K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 0 <= A, B, C, K <= 100.",
            "Subtest 2 (60%): 0 <= A, B, C, K <= 10^6.",
        ],
        "examples": [
            {
                "input": "2 5 2 6",
                "explanation": (
                    "Tổng tất cả số bi kể cả dự phòng là 2 + 5 + 2 + 6 = 15 viên, chia đều cho 3 hộp thì mỗi hộp cần đạt 5 viên. "
                    "Mức 5 này không nhỏ hơn số bi sẵn có của bất kỳ hộp nào. "
                    "Ta chỉ việc thêm 3 viên vào hộp thứ nhất và 3 viên vào hộp thứ ba (dùng hết 6 viên dự phòng), nên in YES."
                ),
            },
            {
                "input": "1 2 9 3",
                "explanation": (
                    "Cộng cả bốn số lại ta được 1 + 2 + 9 + 3 = 15 viên, tức mỗi hộp sẽ cần có 5 viên nếu chia đều. "
                    "Tuy nhiên hộp thứ ba đã chứa sẵn tới 9 viên và ta không được phép lấy bi ra. "
                    "Do không thể làm ba hộp cân bằng ở mức 5, chương trình in NO."
                ),
            },
        ],
        "solution": (
            "a, b, c, k = map(int, input().split())\n"
            "tong = a + b + c + k\n"
            "lon = a\n"
            "if b > lon:\n"
            "    lon = b\n"
            "if c > lon:\n"
            "    lon = c\n"
            "if tong % 3 == 0 and tong // 3 >= lon:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "a, b, c, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 5 2 6", 1),
            ("1 2 9 3", 1),
            ("4 4 4 0", 1),
            ("3 3 3 2", 1),
            ("0 0 0 9", 2),
            ("10 20 30 30", 2),
            ("10 20 30 29", 2),
            ("1000000 1000000 0 1000000", 2),
            ("500000 700000 900000 600000", 2),
            ("500000 700000 900000 599999", 2),
        ],
    },
    # 14. TU043
    {
        "id": "TU043",
        "title": "Chiều cao của kệ lớn hơn khi phân loại hộp",
        "filename": "XEP2KEHOP.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại kho dụng cụ học tập của Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, bác bảo vệ nhờ các bạn xếp gọn một lô hộp mô hình toán học. "
            "Trong phòng có sẵn hai chiếc kệ riêng biệt để phân loại hộp theo kích cỡ chuẩn mà nhà trường quy định. "
            "Những hộp cao không vượt quá ngưỡng chuẩn được xếp chồng lên kệ thứ nhất, còn các hộp cao hơn xếp chồng lên kệ thứ hai. "
            "Bác bảo vệ cần biết chiều cao của chồng hộp trên kệ cao hơn để chừa đủ khoảng trống sát trần."
        ),
        "requirement": (
            "Cho N chiếc hộp có chiều cao lần lượt là các số nguyên dương h_1, h_2, ..., h_N và một ngưỡng chiều cao M. "
            "Tất cả các hộp có chiều cao h_i <= M được xếp chồng lên kệ 1; "
            "tất cả các hộp có chiều cao h_i > M được xếp chồng lên kệ 2. "
            "Chiều cao của mỗi kệ bằng tổng chiều cao các hộp xếp trên kệ đó (bằng 0 nếu kệ không có hộp nào). "
            "Hãy tính và in ra chiều cao lớn hơn giữa hai kệ."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và M cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương h_1, h_2, ..., h_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là chiều cao của kệ cao hơn."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= M <= 10^6; 1 <= h_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= M <= 1000; 1 <= h_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= M <= 10^6; 1 <= h_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 10\n4 12 10 15 6",
                "explanation": (
                    "Các hộp cao không quá 10 là 4, 10 và 6 được xếp lên kệ 1 với tổng chiều cao 4 + 10 + 6 = 20. "
                    "Hai hộp cao hơn 10 là 12 và 15 xếp lên kệ 2 đạt tổng chiều cao 12 + 15 = 27. "
                    "So sánh hai kệ, kệ cao hơn đạt 27."
                ),
            },
            {
                "input": "6 8\n8 7 9 5 8 10",
                "explanation": (
                    "Bốn hộp có chiều cao nhỏ hơn hoặc bằng 8 gồm 8, 7, 5 và 8 tạo thành chồng cao 28 trên kệ 1. "
                    "Kệ 2 chỉ chứa hai hộp 9 và 10 nên có tổng chiều cao là 19. "
                    "Chiều cao lớn hơn giữa hai kệ là 28."
                ),
            },
        ],
        "solution": (
            "n, m = map(int, input().split())\n"
            "h = list(map(int, input().split()))\n"
            "ke1 = 0\n"
            "ke2 = 0\n"
            "for x in h:\n"
            "    if x <= m:\n"
            "        ke1 = ke1 + x\n"
            "    else:\n"
            "        ke2 = ke2 + x\n"
            "if ke1 >= ke2:\n"
            "    print(ke1)\n"
            "else:\n"
            "    print(ke2)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "h = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 10\n4 12 10 15 6", 1),
            ("6 8\n8 7 9 5 8 10", 1),
            ("1 5\n5", 1),
            ("4 100\n10 20 30 40", 1),
            ("5 5\n10 20 30 40 50", 2),
            ("6 500000\n500000 500001 499999 500002 500000 1000000", 2),
            ("8 100\n100 100 100 100 101 101 101 97", 2),
            ("400 500\n" + " ".join(str((i * 29 + 3) % 1000 + 1) for i in range(400)), 2),
            ("4000 25000\n" + " ".join(str((i * 151 + 7) % 50000 + 1) for i in range(4000)), 2),
            ("20000 500000\n" + " ".join(str((i * 4099 + 17) % 1000000 + 1) for i in range(20000)), 2),
        ],
    },
    # 15. TU044
    {
        "id": "TU044",
        "title": "Cắt ba thanh gỗ thành các đoạn bằng nhau dài nhất",
        "filename": "CAT3THANHGO.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại xưởng thủ công mỹ nghệ gần làng đá Non Nước phường Ngũ Hành Sơn, chú Hùng còn lại ba thanh gỗ thẳng có chiều dài nguyên khá lớn. "
            "Chú cần cưa ba thanh gỗ này thành những đoạn nhỏ đều tăm tắp có cùng chiều dài nguyên để đóng khung hàng rào cho khu tiểu cảnh mới. "
            "Tổng số đoạn gỗ thu được từ cả ba thanh phải đạt ít nhất số lượng cọc hàng rào mà khách hàng đặt mua, phần gỗ thừa ở mỗi thanh sẽ bỏ đi. "
            "Em hãy giúp chú Hùng tìm chiều dài nguyên lớn nhất có thể của mỗi đoạn gỗ."
        ),
        "requirement": (
            "Cho ba thanh gỗ có độ dài lần lượt là các số nguyên dương A, B, C và số nguyên dương K (đảm bảo K <= A + B + C). "
            "Ta muốn cắt các thanh gỗ thành những đoạn bằng nhau có độ dài nguyên dương D (không được nối các phần thừa lại với nhau) "
            "sao cho tổng số đoạn cắt được là (A // D) + (B // D) + (C // D) >= K. "
            "Hãy tìm giá trị D nguyên dương lớn nhất có thể."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương A, B, C, K cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là độ dài D lớn nhất thỏa mãn."
        ),
        "constraints": "1 <= A, B, C <= 10^12; 1 <= K <= A + B + C.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 1000; 1 <= K <= A + B + C.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^12; 1 <= K <= A + B + C.",
        ],
        "examples": [
            {
                "input": "10 15 20 7",
                "explanation": (
                    "Nếu chọn mỗi đoạn dài 5 thì ba thanh cắt được lần lượt 2, 3 và 4 đoạn, tổng cộng 9 đoạn đạt ít nhất 7 đoạn. "
                    "Nếu thử tăng độ dài lên 6 thì chỉ cắt được 1 + 2 + 3 = 6 đoạn, không đủ 7 đoạn theo yêu cầu. "
                    "Vì thế độ dài nguyên lớn nhất có thể là 5."
                ),
            },
            {
                "input": "12 18 24 6",
                "explanation": (
                    "Với độ dài D = 8, ta thu được 12 // 8 = 1 đoạn, 18 // 8 = 2 đoạn và 24 // 8 = 3 đoạn, cộng lại đúng 6 đoạn. "
                    "Khi nâng lên D = 9 thì tổng số đoạn giảm xuống còn 1 + 2 + 2 = 5 đoạn, không đủ. "
                    "Do đó đáp án tối ưu là 8."
                ),
            },
        ],
        "solution": (
            "a, b, c, k = map(int, input().split())\n"
            "lo = 1\n"
            "hi = a\n"
            "if b > hi:\n"
            "    hi = b\n"
            "if c > hi:\n"
            "    hi = c\n"
            "while lo < hi:\n"
            "    mid = (lo + hi + 1) // 2\n"
            "    so_doan = (a // mid) + (b // mid) + (c // mid)\n"
            "    if so_doan >= k:\n"
            "        lo = mid\n"
            "    else:\n"
            "        hi = mid - 1\n"
            "print(lo)"
        ),
        "starterCode": (
            "a, b, c, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 15 20 7", 1),
            ("12 18 24 6", 1),
            ("5 5 5 15", 1),
            ("100 1 1 1", 1),
            ("100 200 300 10", 2),
            ("1000 1000 1000 3000", 2),
            ("1000000000 2000000000 3000000000 100", 2),
            ("1000000000000 1000000000000 1000000000000 3", 2),
            ("1000000000000 999999999999 888888888888 1000000", 2),
            ("987654321012 456789123456 789123456789 123456789", 2),
        ],
    },
    # 16. TU045
    {
        "id": "TU045",
        "title": "Xây tháp tứ diện cao nhất và đếm gạch dư",
        "filename": "THAPTUDIEN.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Chiều cuối tuần ở câu lạc bộ Lắp ráp khối gỗ phường Cẩm Lệ, Hoàng Nam nhận một thùng lớn đựng rất nhiều khối lập phương bằng gỗ thông. "
            "Cậu quyết định xếp một ngọn tháp hình tam giác nhiều tầng từ đỉnh xuống đáy theo quy luật tầng dưới rộng hơn tầng trên đúng một hàng khối. "
            "Cụ thể, tầng đỉnh đặt 1 khối, tầng hai xếp 3 khối, tầng ba cần 6 khối, tầng bốn cần 10 khối và cứ thế tăng dần. "
            "Em hãy tính xem Hoàng Nam xây được tối đa bao nhiêu tầng trọn vẹn và còn thừa lại bao nhiêu khối gỗ."
        ),
        "requirement": (
            "Có N khối gỗ giống hệt nhau dùng để xây một tháp tứ diện từ trên xuống dưới. "
            "Tầng thứ k (k = 1, 2, 3, ...) cần đúng k * (k + 1) // 2 khối gỗ (tầng 1 cần 1 khối, tầng 2 cần 3 khối, tầng 3 cần 6 khối, ...). "
            "Hãy tìm số tầng đầy đủ tối đa có thể xây được từ N khối gỗ và số khối gỗ còn dư sau khi xây xong ngọn tháp cao nhất đó. "
            "In số tầng tối đa trên dòng thứ nhất và số khối gỗ còn dư trên dòng thứ hai."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương N là số khối gỗ ban đầu."
        ),
        "outputDesc": (
            "Dòng thứ nhất in số tầng đầy đủ tối đa xây được. "
            "Dòng thứ hai in số khối gỗ còn dư."
        ),
        "constraints": "1 <= N <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "15",
                "explanation": (
                    "Xây 3 tầng đầy đủ cần 1 + 3 + 6 = 10 khối gỗ, còn muốn xây thêm tầng thứ 4 thì cần thêm 10 khối nữa (tổng 20 khối vượt quá 15). "
                    "Do đó số tầng đầy đủ cao nhất đạt được là 3 tầng. "
                    "Số khối gỗ còn dư lại là 15 - 10 = 5 khối."
                ),
            },
            {
                "input": "25",
                "explanation": (
                    "Bốn tầng đầu tiên lần lượt tiêu tốn 1, 3, 6 và 10 khối gỗ, cộng dồn bằng 20 khối nên vừa đủ xây trọn 4 tầng. "
                    "Tầng thứ 5 đòi hỏi thêm 15 khối nữa (tổng 35 khối) nên không thể xây tiếp. "
                    "Ta xây được 4 tầng và dư đúng 25 - 20 = 5 khối."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "lo = 1\n"
            "hi = 1000000\n"
            "while lo < hi:\n"
            "    mid = (lo + hi + 1) // 2\n"
            "    can = mid * (mid + 1) * (mid + 2) // 6\n"
            "    if can <= n:\n"
            "        lo = mid\n"
            "    else:\n"
            "        hi = mid - 1\n"
            "du = n - lo * (lo + 1) * (lo + 2) // 6\n"
            "print(lo)\n"
            "print(du)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("15", 1),
            ("25", 1),
            ("1", 1),
            ("20", 1),
            ("35", 2),
            ("1000", 2),
            ("1000000", 2),
            ("1000000000", 2),
            ("1000000000000", 2),
            ("100000000000000", 2),
        ],
    },
    # 17. TT042
    {
        "id": "TT042",
        "title": "Tính tiền mua trái cây ở chợ Cồn",
        "filename": "TRAICAYCHOCON.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, Thanh Trúc theo mẹ đi chợ Cồn phường Hải Châu chọn mua trái cây tươi chuẩn bị cho buổi liên hoan lớp. "
            "Gian hàng của cô Lan áp dụng bảng giá rất dễ nhớ: nếu mua số lượng ít dưới 5 ki-lô-gam thì tính giá lẻ, còn mua từ 5 ki-lô-gam trở lên sẽ được hưởng giá sỉ cho toàn bộ. "
            "Hưởng ứng phong trào bảo vệ môi trường, cô Lan còn giảm thêm một khoản tiền cố định trên hóa đơn cho khách mang theo túi vải cá nhân. "
            "Em hãy tính số tiền mẹ con Thanh Trúc cần thanh toán."
        ),
        "requirement": (
            "Một khách hàng mua W kg trái cây. "
            "Nếu W < 5 thì mỗi kg có giá P1 nghìn đồng; nếu W >= 5 thì toàn bộ W kg đều được tính với giá P2 nghìn đồng mỗi kg (P2 <= P1). "
            "Ngoài ra, nếu khách hàng mang theo túi vải (cho bởi giá trị T = 1) thì tổng hóa đơn được giảm thêm G nghìn đồng; "
            "nếu không mang túi vải (T = 0) thì không được giảm. "
            "Luôn đảm bảo tiền hàng trước khi giảm lớn hơn G. Hãy tính số tiền khách hàng phải trả (đơn vị: nghìn đồng)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số nguyên dương W, P1, P2 cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa hai số tự nhiên G và T cách nhau bởi dấu cách (T chỉ nhận giá trị 0 hoặc 1)."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số tiền phải thanh toán (nghìn đồng)."
        ),
        "constraints": "1 <= W <= 10^4; 1 <= P2 <= P1 <= 10^4; 0 <= G <= 10^4; T thuộc {0, 1}; tiền hàng trước giảm > G.",
        "subtests": [
            "Subtest 1 (40%): 1 <= W <= 50; 1 <= P2 <= P1 <= 200; 0 <= G <= 50.",
            "Subtest 2 (60%): 1 <= W <= 10^4; 1 <= P2 <= P1 <= 10^4; 0 <= G <= 10^4.",
        ],
        "examples": [
            {
                "input": "4 30 25\n10 1",
                "explanation": (
                    "Vì mua 4 kg nhỏ hơn 5 kg nên tiền trái cây tính theo giá lẻ là 4 * 30 = 120 nghìn đồng. "
                    "Khách có mang theo túi vải (T = 1) nên được trừ thêm 10 nghìn đồng khuyến khích. "
                    "Số tiền cuối cùng phải trả là 120 - 10 = 110 nghìn đồng."
                ),
            },
            {
                "input": "6 30 25\n10 0",
                "explanation": (
                    "Khối lượng 6 kg đạt từ 5 kg trở lên nên toàn bộ được tính theo giá sỉ 25 nghìn mỗi kg, thành tiền 6 * 25 = 150 nghìn đồng. "
                    "Vì khách không mang túi vải (T = 0) nên không áp dụng mức giảm 10 nghìn. "
                    "Tổng hóa đơn cần trả là 150 nghìn đồng."
                ),
            },
        ],
        "solution": (
            "w, p1, p2 = map(int, input().split())\n"
            "g, t = map(int, input().split())\n"
            "if w < 5:\n"
            "    tien = w * p1\n"
            "else:\n"
            "    tien = w * p2\n"
            "if t == 1:\n"
            "    tien = tien - g\n"
            "print(tien)"
        ),
        "starterCode": (
            "w, p1, p2 = map(int, input().split())\n"
            "g, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4 30 25\n10 1", 1),
            ("6 30 25\n10 0", 1),
            ("5 40 35\n5 1", 1),
            ("1 50 40\n0 1", 1),
            ("5 100 100\n20 0", 2),
            ("4 200 150\n199 1", 2),
            ("100 500 420\n500 1", 2),
            ("1000 1200 950\n1000 1", 2),
            ("9999 8000 6500\n5000 0", 2),
            ("10000 10000 9000\n10000 1", 2),
        ],
    },
    # 18. TT043
    {
        "id": "TT043",
        "title": "Rót nước từ bồn lớn vào hai loại bình",
        "filename": "DONUOC2BINH.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trước giờ xuất phát chuyến tham quan bán đảo Sơn Trà, cô phụ trách đội Trường Tiểu học Huỳnh Ngọc Huệ chuẩn bị một bồn nước lọc mát lạnh cho các bạn. "
            "Đoàn mang theo hai loại bình xách tay: loại bình lớn tiện chia cho từng tổ và loại bình nhỏ dùng bổ sung cho các bàn ăn. "
            "Cô rót đầy tối đa số bình lớn trước, phần nước còn dư trong bồn mới tiếp tục rót đầy các bình nhỏ. "
            "Em hãy tính xem rót đầy được bao nhiêu bình lớn, bao nhiêu bình nhỏ và còn thừa mấy lít nước cuối cùng."
        ),
        "requirement": (
            "Cho một bồn chứa V lít nước cùng hai loại bình có dung tích A lít và B lít (biết A > B). "
            "Người ta ưu tiên rót đầy tối đa số bình loại A trước; "
            "lượng nước còn lại sau khi rót hết các bình loại A được tiếp tục rót đầy tối đa số bình loại B. "
            "Hãy in ba số tự nhiên trên cùng một dòng cách nhau bởi dấu cách: "
            "số bình loại A đầy, số bình loại B đầy và số lít nước còn thừa cuối cùng trong bồn."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương V, A, B cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ba số tự nhiên cách nhau bởi dấu cách: số bình A đầy, số bình B đầy và số lít nước còn thừa."
        ),
        "constraints": "1 <= B < A <= 10^5; 1 <= V <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= B < A <= 100; 1 <= V <= 1000.",
            "Subtest 2 (60%): 1 <= B < A <= 10^5; 1 <= V <= 10^6.",
        ],
        "examples": [
            {
                "input": "59 10 4",
                "explanation": (
                    "Với 59 lít nước, ta rót đầy được 59 // 10 = 5 bình loại 10 lít, tiêu tốn 50 lít và còn dư 9 lít. "
                    "Dùng 9 lít này rót tiếp vào các bình 4 lít thì đầy thêm 9 // 4 = 2 bình, dùng hết 8 lít. "
                    "Lượng nước còn lại cuối cùng là 1 lít, nên kết quả là 5 2 1."
                ),
            },
            {
                "input": "47 12 5",
                "explanation": (
                    "Rót vào bình lớn 12 lít trước ta được 47 // 12 = 3 bình (hết 36 lít), trong bồn còn lại 11 lít. "
                    "Số nước dư này rót đầy thêm 11 // 5 = 2 bình nhỏ 5 lít (hết 10 lít). "
                    "Cuối cùng còn thừa đúng 1 lít nước nên in ra 3 2 1."
                ),
            },
        ],
        "solution": (
            "v, a, b = map(int, input().split())\n"
            "binh_a = v // a\n"
            "con_lai = v % a\n"
            "binh_b = con_lai // b\n"
            "thua = con_lai % b\n"
            "print(binh_a, binh_b, thua)"
        ),
        "starterCode": (
            "v, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("59 10 4", 1),
            ("47 12 5", 1),
            ("3 10 4", 1),
            ("40 10 5", 1),
            ("25 10 5", 2),
            ("99 100 1", 2),
            ("1000 37 11", 2),
            ("123456 500 75", 2),
            ("999999 100000 99999", 2),
            ("1000000 7777 333", 2),
        ],
    },
    # 19. TT044
    {
        "id": "TT044",
        "title": "Thời gian tối thiểu hoàn thành đơn bánh",
        "filename": "XUONGBANHHAI.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Mùa trung thu đến gần, tiệm bánh truyền thống trên đường Lê Duẩn phường Hải Châu nhận đơn đặt hàng lớn cho các trường tiểu học. "
            "Xưởng có hai người thợ nướng bánh cùng làm việc song song ngay từ giờ đầu tiên để kịp giao hàng đúng hẹn. "
            "Người thợ thứ nhất làm nhanh nhưng cứ sau một số giờ liên tục lại cần nghỉ đúng một giờ để vệ sinh lò nướng. "
            "Người thợ thứ hai làm đều tay không nghỉ; em hãy tính số giờ nguyên ít nhất để cả hai làm đủ số bánh."
        ),
        "requirement": (
            "Một xưởng cần làm ít nhất N chiếc bánh. Có hai thợ làm việc song song bắt đầu từ thời điểm 0: "
            "thợ thứ nhất làm được A chiếc bánh mỗi giờ, nhưng cứ sau mỗi T1 giờ làm việc liên tục thì phải nghỉ đúng 1 giờ (rồi lại tiếp tục chu kỳ T1 giờ làm, 1 giờ nghỉ); "
            "thợ thứ hai làm liên tục không nghỉ với năng suất B chiếc bánh mỗi giờ. "
            "Hãy tìm số giờ nguyên dương H nhỏ nhất sao cho sau H giờ, tổng số bánh cả hai thợ làm được đạt lớn hơn hoặc bằng N."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương N, A, T1, B cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số giờ ít nhất để hoàn thành ít nhất N chiếc bánh."
        ),
        "constraints": "1 <= N <= 10^12; 1 <= A, T1, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 1 <= A, T1, B <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= A, T1, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "50 6 2 5",
                "explanation": (
                    "Thợ thứ nhất làm 2 giờ rồi nghỉ 1 giờ nên sau 5 giờ thợ này làm được 4 giờ (24 bánh), còn thợ hai làm đủ 5 giờ (25 bánh), tổng mới 49 bánh chưa đủ 50. "
                    "Sang giờ thứ 6, thợ thứ nhất đang nghỉ nhưng thợ thứ hai vẫn làm thêm 5 bánh nữa. "
                    "Lúc này tổng số bánh đạt 54 chiếc, vượt mức 50 nên cần ít nhất 6 giờ."
                ),
            },
            {
                "input": "100 10 3 8",
                "explanation": (
                    "Sau 6 giờ, thợ thứ nhất nghỉ ở giờ thứ 4 nên làm thực tế 5 giờ được 50 bánh, còn thợ hai làm 6 giờ được 48 bánh, tổng là 98 bánh chưa đủ 100. "
                    "Đến giờ thứ 7 cả hai cùng làm việc, mang thêm 10 + 8 = 18 chiếc nâng tổng lên 116 chiếc. "
                    "Vì vậy thời gian tối thiểu để xong đơn hàng là 7 giờ."
                ),
            },
        ],
        "solution": (
            "n, a, t1, b = map(int, input().split())\n"
            "lo = 1\n"
            "hi = (n + b - 1) // b\n"
            "ck = t1 + 1\n"
            "while lo < hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    gio1 = (mid // ck) * t1 + (mid % ck)\n"
            "    banh = gio1 * a + mid * b\n"
            "    if banh >= n:\n"
            "        hi = mid\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "print(lo)"
        ),
        "starterCode": (
            "n, a, t1, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("50 6 2 5", 1),
            ("100 10 3 8", 1),
            ("5 10 1 5", 1),
            ("100 5 1 5", 1),
            ("1000 12 4 7", 2),
            ("50000 100 5 50", 2),
            ("1000000000 1000 3 500", 2),
            ("1000000000000 1 1 1", 2),
            ("1000000000000 1000000 1000000 1000000", 2),
            ("987654321012 4567 13 2345", 2),
        ],
    },
    # 20. TT045
    {
        "id": "TT045",
        "title": "Tính điện năng và chi phí điện nhiều năm",
        "filename": "TIETKIEMDIEN.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê triển khai kế hoạch tiết kiệm năng lượng dài hạn cho toàn bộ phòng học và thư viện. "
            "Hằng tháng nhà trường được cấp một định mức điện năng hỗ trợ miễn phí, chỉ phần dùng vượt quá định mức mới phải trả tiền theo đơn giá quy định. "
            "Mỗi năm gồm đúng ba tháng nghỉ hè tiêu thụ điện ở mức thấp và chín tháng học chính khóa tiêu thụ điện ở mức cao hơn. "
            "Hãy giúp cô kế toán dự toán tổng lượng điện tiêu thụ cùng tổng tiền điện phải trả trong nhiều năm liên tiếp."
        ),
        "requirement": (
            "Trong mỗi tháng, nhà trường có hạn mức miễn phí F kWh; nếu tháng đó dùng X kWh thì phần vượt định mức là max(0, X - F) kWh, "
            "mỗi kWh vượt định mức bị tính phí G đồng. "
            "Trong Y năm liên tiếp, mỗi năm đều gồm 3 tháng hè dùng đúng H kWh mỗi tháng và 9 tháng học dùng đúng S kWh mỗi tháng (H <= S). "
            "Hãy tính và in kết quả trên hai dòng: "
            "dòng thứ nhất là tổng điện năng tiêu thụ (kWh) trong Y năm, "
            "dòng thứ hai là tổng số tiền điện phải trả (đồng) trong Y năm."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số nguyên Y, F, G cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa hai số tự nhiên H và S cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng thứ nhất in tổng điện năng tiêu thụ trong Y năm (kWh). "
            "Dòng thứ hai in tổng số tiền điện phải trả trong Y năm (đồng)."
        ),
        "constraints": "1 <= Y <= 10^9; 0 <= F <= 10^6; 1 <= G <= 10^5; 0 <= H <= S <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= Y <= 100; 0 <= F, H, S <= 1000; 1 <= G <= 5000.",
            "Subtest 2 (60%): 1 <= Y <= 10^9; 0 <= F, H, S <= 10^6; 1 <= G <= 10^5.",
        ],
        "examples": [
            {
                "input": "2 500 2000\n400 700",
                "explanation": (
                    "Mỗi năm trường dùng 3 * 400 + 9 * 700 = 7500 kWh nên trong 2 năm tổng điện năng là 15000 kWh. "
                    "Ba tháng hè dùng 400 kWh không vượt hạn mức 500 nên miễn phí, còn chín tháng học mỗi tháng vượt 200 kWh (tổng 1800 kWh mỗi năm). "
                    "Trong 2 năm có 3600 kWh vượt định mức, nhân đơn giá 2000 đồng ra tiền điện là 7200000 đồng."
                ),
            },
            {
                "input": "3 300 1500\n350 600",
                "explanation": (
                    "Một năm nhà trường tiêu thụ 3 * 350 + 9 * 600 = 6450 kWh, do đó 3 năm hết tổng cộng 19350 kWh. "
                    "Lượng điện vượt mức 300 mỗi năm gồm 3 * 50 = 150 kWh mùa hè và 9 * 300 = 2700 kWh mùa học, cộng lại là 2850 kWh. "
                    "Tổng 3 năm vượt 8550 kWh nên chi phí phải trả bằng 8550 * 1500 = 12825000 đồng."
                ),
            },
        ],
        "solution": (
            "y, f, g = map(int, input().split())\n"
            "h, s = map(int, input().split())\n"
            "dien_nam = 3 * h + 9 * s\n"
            "tong_dien = y * dien_nam\n"
            "vuot_he = h - f\n"
            "if vuot_he < 0:\n"
            "    vuot_he = 0\n"
            "vuot_hoc = s - f\n"
            "if vuot_hoc < 0:\n"
            "    vuot_hoc = 0\n"
            "tong_tien = y * (3 * vuot_he + 9 * vuot_hoc) * g\n"
            "print(tong_dien)\n"
            "print(tong_tien)"
        ),
        "starterCode": (
            "y, f, g = map(int, input().split())\n"
            "h, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 500 2000\n400 700", 1),
            ("3 300 1500\n350 600", 1),
            ("1 1000 3000\n200 800", 1),
            ("5 0 1000\n100 100", 1),
            ("10 500 2500\n500 500", 2),
            ("100 200 3000\n250 900", 2),
            ("1000000 1000 4000\n1500 5000", 2),
            ("1000000000 0 100000\n1000000 1000000", 2),
            ("1000000000 500000 50000\n400000 1000000", 2),
            ("987654321 123456 98765\n200000 800000", 2),
        ],
    },
]
