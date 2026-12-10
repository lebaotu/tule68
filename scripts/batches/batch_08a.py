# -*- coding: utf-8 -*-
"""
Đợt 8a: 20 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Cân bằng đủ 45 bài/dạng cho 6 dạng đầu (so-hoc, chu-so, day-so, chu-ky,
xau-ky-tu, thoi-gian) cùng 1 bài mở đầu danh-sach (DL042).
"""

PROBLEMS = [
    # 1. SH043
    {
        "id": "SH043",
        "title": "Đếm ước chung lẻ của hai số",
        "filename": "UOCCHUNGLE.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu, lớp 5C Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê tổ "
            "chức làm lồng đèn giấy chuẩn bị đêm hội Trung thu bên bờ sông Hàn. "
            "Cô giáo phát cho nhóm của bạn Gia Huy A thanh tre ngắn và B mảnh giấy "
            "kiếng màu để chia đều vào các túi quà thủ công sao cho không dư thanh "
            "hay mảnh nào. Theo quy ước của trò chơi chia đội, số túi quà lập được "
            "bắt buộc phải là một số lẻ. Gia Huy muốn biết có tất cả bao nhiêu cách "
            "chọn số túi quà thỏa mãn điều kiện đó."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B. Hãy đếm số lượng ước chung của A và B "
            "là số nguyên dương lẻ."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số ước chung lẻ của A và B.",
        "constraints": "1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "12 18",
                "explanation": (
                    "Hai số 12 và 18 có các ước chung là 1, 2, 3 và 6. "
                    "Lọc ra những số lẻ trong tập ước chung đó ta thu được 1 và 3. "
                    "Như vậy có tất cả 2 ước chung lẻ."
                ),
            },
            {
                "input": "30 45",
                "explanation": (
                    "Các ước chung của 30 và 45 gồm 1, 3, 5 và 15. "
                    "Tất cả bốn ước chung này đều là số lẻ nên số lượng đếm được bằng 4."
                ),
            },
        ],
        "solution": (
            "# Tìm UCLN(A, B), loại bỏ thừa số 2 để lấy phần lẻ rồi đếm số ước của phần lẻ\n"
            "a, b = map(int, input().split())\n"
            "while b != 0:\n"
            "    a, b = b, a % b\n"
            "while a % 2 == 0:\n"
            "    a //= 2\n"
            "dem = 0\n"
            "u = 1\n"
            "while u * u <= a:\n"
            "    if a % u == 0:\n"
            "        if u * u == a:\n"
            "            dem += 1\n"
            "        else:\n"
            "            dem += 2\n"
            "    u += 2\n"
            "print(dem)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1", 1),
            ("16 32", 1),
            ("12 18", 1),
            ("30 45", 1),
            ("945 1890", 2),
            ("720720 360360", 2),
            ("999999 666666", 2),
            ("524288 1000000", 2),
            ("999983 999983", 2),
            ("840000 630000", 2),
        ],
    },

    # 2. SH044
    {
        "id": "SH044",
        "title": "Bội chung nhỏ nhất có đúng K chữ số",
        "filename": "BOICHUNGKCHUSO.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi tham quan Bảo tàng Đà Nẵng cuối tuần, đội câu lạc bộ Tin "
            "học Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê tham gia thử thách "
            "mở khóa hộp kho báu mô phỏng. Mật mã của hộp là một số nguyên dương "
            "nhỏ nhất có đúng K chữ số và phải chia hết đồng thời cho hai số khóa "
            "A và B ghi trên nắp hộp. Vì số chữ số K có thể lên tới mười lăm nên "
            "bạn Nhật Minh không thể thử từng số bằng tay. Em hãy lập trình giúp "
            "Nhật Minh tìm nhanh mã khóa chính xác."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B và K. Hãy tìm số nguyên dương X nhỏ nhất "
            "có đúng K chữ số sao cho X chia hết cho cả A và B."
        ),
        "inputDesc": "Gồm một dòng ghi ba số nguyên dương A, B, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra số nguyên dương X nhỏ nhất có đúng K chữ số chia hết cho cả A và B.",
        "constraints": (
            "1 <= A, B <= 10^6; 2 <= K <= 15. "
            "Dữ liệu đảm bảo luôn tồn tại số nguyên dương X có đúng K chữ số thỏa mãn đề bài."
        ),
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 100; 2 <= K <= 6.",
            "Subtest 2 (60%): 1 <= A, B <= 10^6; 2 <= K <= 15.",
        ],
        "examples": [
            {
                "input": "4 6 3",
                "explanation": (
                    "Số cần tìm phải chia hết cho cả 4 và 6 nên nó là bội của 12. "
                    "Số nhỏ nhất có đúng 3 chữ số là 100, nhưng 100 chia 12 dư 4 nên chưa chia hết. "
                    "Bội kế tiếp của 12 là 108, đây là số nhỏ nhất có 3 chữ số thỏa mãn."
                ),
            },
            {
                "input": "5 7 2",
                "explanation": (
                    "Để chia hết cho cả 5 và 7 thì X phải là bội của 35. "
                    "Các số có 2 chữ số chia hết cho 35 là 35 và 70, trong đó 35 là số nhỏ nhất."
                ),
            },
        ],
        "solution": (
            "# Tính BCNN(A, B) bằng Euclid rồi tìm bội nhỏ nhất của BCNN không nhỏ hơn 10^(K-1)\n"
            "a, b, k = map(int, input().split())\n"
            "x = a\n"
            "y = b\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "bcnn = (a // x) * b\n"
            "moc = 10 ** (k - 1)\n"
            "thuong = (moc + bcnn - 1) // bcnn\n"
            "ket_qua = thuong * bcnn\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "a, b, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 6 3", 1),
            ("5 7 2", 1),
            ("10 25 3", 1),
            ("12 18 5", 1),
            ("1 1 15", 2),
            ("999983 999979 13", 2),
            ("123456 654321 12", 2),
            ("500000 750000 10", 2),
            ("1000000 999999 15", 2),
            ("876543 234567 14", 2),
        ],
    },

    # 3. SH045
    {
        "id": "SH045",
        "title": "Hai ước nhân nhau bằng N gần nhau nhất",
        "filename": "CAPUOCGANNHAT.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Sân Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê vừa được lát mới bằng "
            "N viên gạch hoa hình vuông cùng kích thước để làm khu vực trưng bày "
            "tranh vẽ thiếu nhi Đà Nẵng. Thầy hiệu trưởng muốn xếp toàn bộ N viên "
            "gạch thành một hình chữ nhật khít hoàn toàn gồm a hàng và b cột, với "
            "số hàng không vượt quá số cột. Để hình chữ nhật trông cân đối giống "
            "hình vuông nhất, hiệu giữa số cột và số hàng phải nhỏ nhất có thể. "
            "Bạn Phương Vy cần tìm cặp kích thước a và b phù hợp."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tìm cặp số nguyên dương (a, b) thỏa mãn "
            "a * b = N và a <= b sao cho hiệu b - a đạt giá trị nhỏ nhất."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên dương a và b trên một dòng, cách nhau bởi dấu cách (a <= b).",
        "constraints": "2 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10^5.",
            "Subtest 2 (60%): 2 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Số 12 có thể tách thành các tích 1 x 12, 2 x 6 hoặc 3 x 4. "
                    "Hiệu giữa hai thừa số tương ứng lần lượt là 11, 4 và 1. "
                    "Cặp có hiệu nhỏ nhất là 3 và 4."
                ),
            },
            {
                "input": "25",
                "explanation": (
                    "Ta có thể viết 25 bằng 1 x 25 hoặc 5 x 5. "
                    "Vì 5 - 5 = 0 là hiệu nhỏ nhất có thể nên cặp cần tìm là 5 và 5."
                ),
            },
        ],
        "solution": (
            "# Lấy căn bậc hai nguyên chính xác của N rồi giảm dần cho tới khi gặp ước đầu tiên\n"
            "n = int(input())\n"
            "r = int(n ** 0.5)\n"
            "while (r + 1) * (r + 1) <= n:\n"
            "    r += 1\n"
            "while r * r > n:\n"
            "    r -= 1\n"
            "while n % r != 0:\n"
            "    r -= 1\n"
            "print(r, n // r)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("12", 1),
            ("25", 1),
            ("99991", 1),
            ("1000000000000", 2),
            ("999999999989", 2),
            ("999962000357", 2),
            ("362880000000", 2),
            ("999983000289", 2),
            ("123456789000", 2),
        ],
    },

    # 4. CS042
    {
        "id": "CS042",
        "title": "Kiểm tra số toàn chữ số nguyên tố",
        "filename": "SOCHUSONGUYENTO.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Mùa hè này, câu lạc bộ Khoa học vui Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Sơn Trà tổ chức chuyến dã ngoại tìm hiểu thiên nhiên gần bãi biển Mỹ Khê. "
            "Mỗi chiếc mũ tai bèo phát cho đội viên được thêu một mã số nguyên dương "
            "N phía sau vành mũ. Ban tổ chức gọi những chiếc mũ có mã số chỉ gồm "
            "các chữ số nguyên tố là 2, 3, 5 hoặc 7 là mũ đặc biệt để nhận huy hiệu "
            "sao biển. Bạn Minh Khôi muốn kiểm tra xem mã số trên mũ của mình có "
            "phải mã đặc biệt hay không."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy kiểm tra xem mọi chữ số trong biểu diễn thập "
            "phân của N đều thuộc tập {2, 3, 5, 7} hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra YES nếu mọi chữ số của N đều là chữ số nguyên tố (2, 3, 5, 7), ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2573",
                "explanation": (
                    "Số 2573 gồm bốn chữ số là 2, 5, 7 và 3. "
                    "Tất cả bốn chữ số này đều nằm trong tập các chữ số nguyên tố {2, 3, 5, 7}. "
                    "Vì không có chữ số nào vi phạm nên chương trình in ra YES."
                ),
            },
            {
                "input": "3295",
                "explanation": (
                    "Khi xét lần lượt các chữ số của 3295, ta thấy chữ số 9 không phải là chữ số nguyên tố. "
                    "Do tồn tại chữ số không thuộc tập {2, 3, 5, 7} nên chương trình in ra NO."
                ),
            },
        ],
        "solution": (
            "# Tách từng chữ số của N và kiểm tra xem có thuộc tập {2, 3, 5, 7} không\n"
            "n = int(input())\n"
            "hop_le = True\n"
            "tam = n\n"
            "while tam > 0:\n"
            "    cs = tam % 10\n"
            "    if cs != 2 and cs != 3 and cs != 5 and cs != 7:\n"
            "        hop_le = False\n"
            "        break\n"
            "    tam //= 10\n"
            "if hop_le:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("1", 1),
            ("357", 1),
            ("245", 1),
            ("235723", 2),
            ("777777", 2),
            ("1000000", 2),
            ("532075", 2),
            ("753257", 2),
            ("935723", 2),
        ],
    },

    # 5. CS043
    {
        "id": "CS043",
        "title": "Hiệu chữ số lớn nhất và nhỏ nhất của tích",
        "filename": "HIEUCHUSOTICH.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành Toán ở Trường Tiểu học Huỳnh Ngọc Huệ, phường Liên "
            "Chiểu, cô giáo đưa ra trò chơi vòng quay số may mắn cho cả lớp. "
            "Mỗi học sinh bốc một thẻ số tự nhiên N trong hộp gỗ và quay kim chỉ vào "
            "một hệ số nhân K có một chữ số. Sau khi tính tích của N và K, điểm số "
            "của lượt chơi chính là độ chênh lệch giữa chữ số lớn nhất và chữ số nhỏ "
            "nhất xuất hiện trong kết quả tích vừa tìm được. Bạn Quốc Bảo nhờ em viết "
            "chương trình tính nhanh số điểm cho từng lượt."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. Hãy tính tích P = N * K, sau đó tìm hiệu "
            "giữa chữ số lớn nhất và chữ số nhỏ nhất trong số P."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là hiệu giữa chữ số lớn nhất và chữ số nhỏ nhất của tích N * K.",
        "constraints": "1 <= N <= 10^5; 1 <= K <= 9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= K <= 9.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= K <= 9.",
        ],
        "examples": [
            {
                "input": "123 4",
                "explanation": (
                    "Tích của 123 và 4 là 492. "
                    "Trong số 492, chữ số lớn nhất là 9 và chữ số nhỏ nhất là 2. "
                    "Lấy 9 trừ 2 ta nhận được kết quả bằng 7."
                ),
            },
            {
                "input": "205 3",
                "explanation": (
                    "Ta tính được tích 205 x 3 = 615. "
                    "Chữ số lớn nhất của 615 là 6 và chữ số nhỏ nhất là 1, nên hiệu cần tìm là 6 - 1 = 5."
                ),
            },
        ],
        "solution": (
            "# Tính tích N * K rồi duyệt các chữ số để tìm chữ số lớn nhất và nhỏ nhất\n"
            "n, k = map(int, input().split())\n"
            "tich = n * k\n"
            "lon = 0\n"
            "nho = 9\n"
            "while tich > 0:\n"
            "    d = tich % 10\n"
            "    if d > lon:\n"
            "        lon = d\n"
            "    if d < nho:\n"
            "        nho = d\n"
            "    tich //= 10\n"
            "print(lon - nho)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1", 1),
            ("11 3", 1),
            ("89 4", 1),
            ("97 3", 1),
            ("100000 9", 2),
            ("99999 9", 2),
            ("12345 8", 2),
            ("77777 1", 2),
            ("45678 7", 2),
            ("37037 3", 2),
        ],
    },

    # 6. CS044
    {
        "id": "CS044",
        "title": "Đếm chữ số 0 từ 1 đến N",
        "filename": "DEMCHUSO0.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Thư viện Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê đang chuẩn bị đóng "
            "tem mã số cho toàn bộ kho sách mới nhập về, đánh số liên tiếp từ 1 đến "
            "N không bỏ sót quyển nào. Để in sẵn đủ bộ chữ số dán gáy sách, cô thủ "
            "thư cần biết chính xác chữ số 0 sẽ xuất hiện bao nhiêu lần trên toàn bộ "
            "nhãn từ số 1 đến số N. Khi số lượng sách N rất lớn, việc ngồi đếm từng "
            "nhãn tốn quá nhiều thời gian. Em hãy giúp cô thủ thư tính thật nhanh."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm tổng số lần xuất hiện của chữ số 0 khi "
            "viết liên tiếp tất cả các số nguyên dương từ 1 đến N (không tính chữ số 0 vô nghĩa ở đầu)."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng số chữ số 0 xuất hiện trong các số từ 1 đến N.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "25",
                "explanation": (
                    "Trong các số từ 1 đến 25 chỉ có hai số chứa chữ số 0 là 10 và 20. "
                    "Mỗi số này góp đúng một chữ số 0, vậy tổng số chữ số 0 là 2."
                ),
            },
            {
                "input": "105",
                "explanation": (
                    "Từ 1 đến 99 có chín chữ số 0 nằm ở các số tròn chục 10, 20 đến 90. "
                    "Từ 100 đến 105, số 100 có hai chữ số 0 và năm số từ 101 đến 105 mỗi số có một chữ số 0. "
                    "Cộng lại ta có 9 + 2 + 5 = 16 chữ số 0."
                ),
            },
        ],
        "solution": (
            "# Đếm đóng góp chữ số 0 ở từng hàng đơn vị, chục, trăm... (loại trừ 0 ở đầu)\n"
            "n = int(input())\n"
            "tong = 0\n"
            "hang = 1\n"
            "while hang <= n:\n"
            "    cao = n // (hang * 10)\n"
            "    hien_tai = (n // hang) % 10\n"
            "    thap = n % hang\n"
            "    if cao == 0:\n"
            "        break\n"
            "    if hien_tai == 0:\n"
            "        tong += (cao - 1) * hang + thap + 1\n"
            "    else:\n"
            "        tong += cao * hang\n"
            "    hang *= 10\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("10", 1),
            ("105", 1),
            ("10000", 1),
            ("100000", 2),
            ("999999", 2),
            ("100200300", 2),
            ("9876543210", 2),
            ("1000000000000", 2),
            ("500500500500", 2),
        ],
    },

    # 7. CS045
    {
        "id": "CS045",
        "title": "Tổng chữ số từ 1 đến N và độ dài của N",
        "filename": "TONGCHUSODEN.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Ở khu triển lãm công nghệ thiếu nhi bên công viên 29 Tháng 3, bạn Ngọc "
            "Hân lớp 5A Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê rất thích mô "
            "hình máy đếm vé thông minh. Mỗi lượt khách đi qua cổng nhận một mã vé "
            "tăng dần từ 1 đến N. Cuối ngày, màn hình máy hiển thị hai thông số kiểm "
            "tra: tổng tất cả các chữ số có mặt trên toàn bộ N tấm vé đã phát và số "
            "chữ số của tấm vé cuối cùng N. Em hãy viết chương trình tính giúp Ngọc Hân."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tính tổng tất cả các chữ số của mọi số nguyên "
            "dương từ 1 đến N, đồng thời cho biết số N có bao nhiêu chữ số."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": (
            "Dòng 1 in tổng tất cả các chữ số của các số từ 1 đến N. "
            "Dòng 2 in số chữ số của số N."
        ),
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Tổng các chữ số từ 1 đến 9 là 45, còn các số 10, 11, 12 lần lượt có tổng chữ số là 1, 2 và 3. "
                    "Cộng tất cả lại ta được 45 + 1 + 2 + 3 = 51 ở dòng đầu tiên. "
                    "Số 12 có đúng 2 chữ số nên dòng thứ hai in ra 2."
                ),
            },
            {
                "input": "100",
                "explanation": (
                    "Với các số từ 1 đến 99, mỗi chữ số từ 1 đến 9 xuất hiện 20 lần nên tổng chữ số là 45 x 20 = 900. "
                    "Thêm số 100 có tổng chữ số bằng 1 ta thu được 901, và số 100 có 3 chữ số."
                ),
            },
        ],
        "solution": (
            "# Tính tổng đóng góp các chữ số 0..9 tại từng hàng đơn vị, chục, trăm... trong O(log N)\n"
            "n = int(input())\n"
            "tong_cs = 0\n"
            "so_cs = 0\n"
            "p = 1\n"
            "while p <= n:\n"
            "    cao = n // (p * 10)\n"
            "    cur = (n // p) % 10\n"
            "    thap = n % p\n"
            "    tong_cs += cao * 45 * p\n"
            "    tong_cs += (cur * (cur - 1) // 2) * p\n"
            "    tong_cs += cur * (thap + 1)\n"
            "    so_cs += 1\n"
            "    p *= 10\n"
            "print(tong_cs)\n"
            "print(so_cs)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("12", 1),
            ("100", 1),
            ("9999", 1),
            ("123456", 2),
            ("9999999", 2),
            ("100000000", 2),
            ("5432109876", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },

    # 8. DS043
    {
        "id": "DS043",
        "title": "Số hạng và tổng dãy nhân hai trừ một",
        "filename": "DAYNHANHAITRU1.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại vườn ươm sinh học của Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "bạn Hoàng Nam đang ghi chép số chồi lá trên một nhánh cây mẫu qua từng "
            "tuần. Ở tuần đầu tiên, nhánh cây có đúng A chồi lá. Từ tuần thứ hai trở "
            "đi, số chồi lá ở mỗi tuần luôn bằng hai lần số chồi lá của tuần ngay "
            "trước đó rồi trừ bớt 1 chồi bị rụng tự nhiên. Hoàng Nam muốn biết ở tuần "
            "thứ N có bao nhiêu chồi lá và tổng số chồi ghi nhận trong cả N tuần."
        ),
        "requirement": (
            "Cho dãy số nguyên dương a_1, a_2, ..., a_N xác định bởi a_1 = A và "
            "a_k = 2 * a_{k-1} - 1 với mọi k từ 2 đến N. Hãy tính số hạng thứ N "
            "và tổng của N số hạng đầu tiên."
        ),
        "inputDesc": "Gồm một dòng ghi hai số nguyên dương A và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên trên một dòng: số hạng a_N và tổng a_1 + a_2 + ... + a_N.",
        "constraints": "2 <= A <= 100; 2 <= N <= 25.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A <= 20; 2 <= N <= 10.",
            "Subtest 2 (60%): 2 <= A <= 100; 2 <= N <= 25.",
        ],
        "examples": [
            {
                "input": "2 4",
                "explanation": (
                    "Bắt đầu từ 2, các số hạng tiếp theo lần lượt là 2 x 2 - 1 = 3, 2 x 3 - 1 = 5 và 2 x 5 - 1 = 9. "
                    "Số hạng thứ 4 là 9, còn tổng bốn số hạng đầu là 2 + 3 + 5 + 9 = 19."
                ),
            },
            {
                "input": "3 5",
                "explanation": (
                    "Năm số hạng đầu tiên của dãy là 3, 5, 9, 17 và 33. "
                    "Do đó số hạng thứ 5 bằng 33 và tổng cả năm số hạng bằng 3 + 5 + 9 + 17 + 33 = 67."
                ),
            },
        ],
        "solution": (
            "# Duyệt lần lượt từ số hạng thứ 2 đến N để cập nhật số hạng hiện tại và cộng dồn tổng\n"
            "a, n = map(int, input().split())\n"
            "so_hang = a\n"
            "tong = a\n"
            "for i in range(2, n + 1):\n"
            "    so_hang = 2 * so_hang - 1\n"
            "    tong += so_hang\n"
            "print(so_hang, tong)"
        ),
        "starterCode": (
            "a, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 2", 1),
            ("2 4", 1),
            ("3 5", 1),
            ("10 10", 1),
            ("5 15", 2),
            ("25 18", 2),
            ("50 20", 2),
            ("77 22", 2),
            ("99 24", 2),
            ("100 25", 2),
        ],
    },

    # 9. DS044
    {
        "id": "DS044",
        "title": "Tổng bình phương N số lẻ đầu tiên",
        "filename": "TONGBINHPHUONGLE.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Câu lạc bộ Mỹ thuật Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê đang "
            "dựng mô hình tháp gạch vuông bằng các tấm bìa cứng để trưng bày ở hội "
            "trại xuân. Tháp gồm N tầng xếp chồng lên nhau: tầng trên cùng là hình "
            "vuông cạnh 1 ô, tầng thứ hai là hình vuông cạnh 3 ô, tầng thứ ba cạnh "
            "5 ô và cứ thế tầng thứ k là hình vuông cạnh 2k - 1 ô. Bạn Thùy Dương "
            "cần tính tổng số ô vuông của cả N tầng rồi lấy số dư khi chia cho 1000000007."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tính tổng bình phương của N số lẻ nguyên dương "
            "đầu tiên: S = 1^2 + 3^2 + 5^2 + ... + (2N - 1)^2, lấy phần dư khi chia cho 1000000007."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là phần dư của S khi chia cho 1000000007.",
        "constraints": "1 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Ba số lẻ dương đầu tiên là 1, 3 và 5. "
                    "Bình phương của chúng lần lượt bằng 1, 9 và 25. "
                    "Tổng của ba giá trị này là 1 + 9 + 25 = 35, chia 1000000007 vẫn dư 35."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Ta cộng thêm bình phương của số lẻ thứ tư là 7^2 = 49 vào tổng trước đó. "
                    "Khi đó tổng bằng 1 + 9 + 25 + 49 = 84."
                ),
            },
        ],
        "solution": (
            "# Áp dụng công thức tổng bình phương N số lẻ đầu: N * (2N - 1) * (2N + 1) // 3\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "tong = n * (2 * n - 1) * (2 * n + 1) // 3\n"
            "print(tong % mod)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("4", 1),
            ("10000", 1),
            ("100000", 2),
            ("1234567", 2),
            ("50000000", 2),
            ("333333333", 2),
            ("999999999", 2),
            ("1000000000", 2),
        ],
    },

    # 10. DS045
    {
        "id": "DS045",
        "title": "Tổng N số đầu tiên không chia hết cho K",
        "filename": "TONGKHONGCHIAK.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi tập đội hình đồng diễn tại sân vận động Hòa Xuân, phường Cẩm "
            "Lệ, thầy giáo đánh số thứ tự liên tiếp từ 1 trở đi cho hàng ghế dài vô "
            "tận dọc theo khán đài. Những chiếc ghế mang số chia hết cho K được giữ "
            "lại để đặt loa và thiết bị âm thanh, nên học sinh chỉ ngồi vào các ghế "
            "còn lại theo đúng thứ tự từ nhỏ đến lớn. Đội của bạn Trung Kiên có N bạn "
            "và muốn tính tổng số thứ tự của N chiếc ghế họ ngồi, lấy dư cho 1000000007."
        ),
        "requirement": (
            "Xét dãy các số nguyên dương 1, 2, 3,... sau khi xóa bỏ toàn bộ các số chia "
            "hết cho K. Hãy tính tổng của N số đầu tiên trong dãy còn lại, lấy phần dư "
            "khi chia cho 1000000007."
        ),
        "inputDesc": "Gồm một dòng ghi hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là phần dư của tổng N số đầu tiên không chia hết cho K khi chia cho 1000000007.",
        "constraints": "1 <= N <= 10^9; 2 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4; 2 <= K <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^9; 2 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "4 3",
                "explanation": (
                    "Bỏ đi các bội của 3 là 3, 6, 9,..., bốn số đầu tiên còn lại là 1, 2, 4 và 5. "
                    "Tổng của bốn số này bằng 1 + 2 + 4 + 5 = 12."
                ),
            },
            {
                "input": "5 2",
                "explanation": (
                    "Khi xóa mọi số chia hết cho 2, dãy còn lại chỉ gồm các số lẻ 1, 3, 5, 7, 9,... "
                    "Cộng năm số đầu tiên ta nhận được 1 + 3 + 5 + 7 + 9 = 25."
                ),
            },
        ],
        "solution": (
            "# Tìm giá trị phần tử thứ N là M, rồi lấy tổng 1..M trừ tổng các bội của K trong 1..M\n"
            "n, k = map(int, input().split())\n"
            "mod = 1000000007\n"
            "so_boi = (n - 1) // (k - 1)\n"
            "m = n + so_boi\n"
            "tong_het = m * (m + 1) // 2\n"
            "tong_boi = k * so_boi * (so_boi + 1) // 2\n"
            "ket_qua = (tong_het - tong_boi) % mod\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 2", 1),
            ("4 3", 1),
            ("5 2", 1),
            ("1000 7", 1),
            ("100000 3", 2),
            ("1000000 1000000", 2),
            ("999999999 2", 2),
            ("1000000000 3", 2),
            ("1000000000 1000000000", 2),
            ("876543210 123456", 2),
        ],
    },

    # 11. CK044
    {
        "id": "CK044",
        "title": "Tín hiệu đèn hải đăng theo chu kỳ",
        "filename": "DENHAIDANG6S.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Buổi tối cùng gia đình ngắm biển từ bán đảo Sơn Trà, bạn Khánh Vy lớp "
            "4B Trường Tiểu học Huỳnh Ngọc Huệ rất chăm chú quan sát ngọn hải đăng "
            "phát tín hiệu ngoài khơi vịnh Đà Nẵng. Đèn hải đăng hoạt động đều đặn theo "
            "một chu kỳ lặp lại mỗi 6 giây: giây thứ 1 và giây thứ 2 đèn sáng màu trắng, "
            "giây thứ 3 chuyển sang màu xanh, giây thứ 4 và giây thứ 5 sáng màu đỏ, "
            "còn giây thứ 6 đèn tắt nghỉ. Em hãy giúp Khánh Vy xác định trạng thái đèn ở giây thứ T."
        ),
        "requirement": (
            "Cho số nguyên dương T biểu thị giây thứ T kể từ lúc đèn bắt đầu hoạt động "
            "(giây 1-2: TRANG, giây 3: XANH, giây 4-5: DO, giây 6: TAT, lặp lại chu kỳ 6 giây). "
            "Hãy in ra trạng thái của đèn ở giây thứ T."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương T.",
        "outputDesc": "In ra đúng một xâu trong bốn xâu: TRANG, XANH, DO hoặc TAT.",
        "constraints": "1 <= T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T <= 100.",
            "Subtest 2 (60%): 1 <= T <= 10^6.",
        ],
        "examples": [
            {
                "input": "9",
                "explanation": (
                    "Chu kỳ 6 giây kết thúc ở giây thứ 6 nên giây thứ 7, 8, 9 tương ứng với giây 1, 2, 3 của chu kỳ mới. "
                    "Ở giây thứ 3 của chu kỳ, ngọn hải đăng phát sáng màu XANH."
                ),
            },
            {
                "input": "11",
                "explanation": (
                    "Lấy 11 chia cho 6 được thương 1 và dư 5, nên giây thứ 11 ứng với giây thứ 5 trong chu kỳ. "
                    "Theo quy ước giây 4 và 5 đèn sáng đỏ, do đó chương trình in ra DO."
                ),
            },
        ],
        "solution": (
            "# Lấy phần dư của T theo chu kỳ 6 giây để xác định trạng thái đèn\n"
            "t = int(input())\n"
            "du = t % 6\n"
            "if du == 1 or du == 2:\n"
            "    print(\"TRANG\")\n"
            "elif du == 3:\n"
            "    print(\"XANH\")\n"
            "elif du == 4 or du == 5:\n"
            "    print(\"DO\")\n"
            "else:\n"
            "    print(\"TAT\")"
        ),
        "starterCode": (
            "t = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("3", 1),
            ("6", 1),
            ("9", 2),
            ("11", 2),
            ("600000", 2),
            ("999997", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 12. CK045
    {
        "id": "CK045",
        "title": "Điểm thưởng hai bánh răng quay đồng thời",
        "filename": "HAIXICHBANHRANG.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại xưởng STEM Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, bạn Anh Khoa "
            "lắp hai bánh răng gỗ có số răng lần lượt là A và B. Ở giây 0, răng số 1 "
            "của cả hai bánh răng cùng nằm ngay vạch đỏ. Mỗi giây sau đó, cả hai bánh "
            "răng đều nhích đúng 1 răng. Từ giây 1 đến giây T, hễ răng số 1 của bánh "
            "răng thứ nhất qua vạch đỏ thì máy cộng 1 điểm, và nếu lúc đó răng số 1 "
            "của bánh răng thứ hai cũng trùng vạch đỏ thì cộng thêm 1 điểm thưởng."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B và T. Tính tổng số lần (từ giây 1 đến giây T) "
            "răng số 1 của bánh răng A đi qua vạch đỏ cộng với số lần cả hai răng số 1 "
            "cùng lúc khớp nhau tại vạch đỏ."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B và T cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng số điểm ghi nhận được sau T giây.",
        "constraints": "1 <= A, B <= 10^9; 1 <= T <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1 000; 1 <= T <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B <= 10^9; 1 <= T <= 10^14.",
        ],
        "examples": [
            {
                "input": "4 6 12",
                "explanation": (
                    "Trong 12 giây đầu, răng số 1 của bánh răng 4 răng đi qua vạch đỏ vào các giây 4, 8 và 12, được 3 lần. "
                    "Cả hai bánh răng cùng khớp răng số 1 vào bội chung của 4 và 6 là giây 12, được thêm 1 lần nữa. "
                    "Tổng cộng thu được 3 + 1 = 4."
                ),
            },
            {
                "input": "3 5 30",
                "explanation": (
                    "Từ giây 1 đến giây 30, bánh răng A quay qua vạch đỏ 30 / 3 = 10 lần. "
                    "Hai bánh răng cùng khớp răng số 1 vào giây 15 và giây 30, tức thêm 2 lần. "
                    "Cộng lại ta có 10 + 2 = 12."
                ),
            },
        ],
        "solution": (
            "# Tính UCLN(A, B) và BCNN(A, B) để đếm số lần qua vạch của vòng A và số lần khớp nhau\n"
            "a, b, t = map(int, input().split())\n"
            "g = a\n"
            "r = b\n"
            "while r > 0:\n"
            "    du = g % r\n"
            "    g = r\n"
            "    r = du\n"
            "chu_ky_chung = (a // g) * b\n"
            "lan_a = t // a\n"
            "lan_chung = t // chu_ky_chung\n"
            "print(lan_a + lan_chung)"
        ),
        "starterCode": (
            "a, b, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 6 12", 1),
            ("3 5 30", 1),
            ("10 15 5", 1),
            ("12 18 1000", 1),
            ("1 1 100000000000000", 2),
            ("1000000000 999999999 100000000000000", 2),
            ("123456 789012 99999999999999", 2),
            ("500000000 750000000 100000000000000", 2),
            ("999983 999979 50000000000000", 2),
            ("250000 375000 75000000000000", 2),
        ],
    },

    # 13. XK043
    {
        "id": "XK043",
        "title": "Đếm số từ bắt đầu bằng nguyên âm",
        "filename": "TUBATDAUNGUYENAM.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ tiếng Anh tăng cường tại Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Thanh Khê, cô giáo chiếu lên bảng một câu tiếng Anh ngắn giới thiệu về "
            "ẩm thực và bãi biển Đà Nẵng. Nhiệm vụ của tổ bạn Bảo Trâm là tìm thật "
            "nhanh có bao nhiêu từ trong câu bắt đầu bằng một trong năm chữ cái nguyên "
            "âm a, e, i, o hoặc u, không phân biệt chữ hoa hay chữ thường. Để không đếm "
            "sót khi câu dài, Bảo Trâm nhờ em viết chương trình hỗ trợ."
        ),
        "requirement": (
            "Cho một xâu ký tự S gồm các từ tiếng Anh (chữ cái Latinh không dấu) ngăn "
            "cách nhau bởi dấu cách. Hãy đếm số từ trong xâu S có ký tự đầu tiên là "
            "nguyên âm (a, e, i, o, u, không phân biệt hoa thường)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S (chỉ gồm chữ cái tiếng Anh và dấu cách).",
        "outputDesc": "In ra một số nguyên là số từ trong S bắt đầu bằng nguyên âm.",
        "constraints": "1 <= |S| <= 1 000; S có ít nhất một từ.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 1 000.",
        ],
        "examples": [
            {
                "input": "An orange umbrella is on the table",
                "explanation": (
                    "Câu đã cho gồm bảy từ, trong đó các từ bắt đầu bằng nguyên âm là An, orange, umbrella, is và on. "
                    "Hai từ the và table bắt đầu bằng phụ âm t nên không tính, vậy có tất cả 5 từ thỏa mãn."
                ),
            },
            {
                "input": "Da Nang ocean air feels awesome",
                "explanation": (
                    "Xét ký tự đầu của từng từ, ta thấy ocean bắt đầu bằng o, air và awesome bắt đầu bằng a. "
                    "Ba từ Da, Nang và feels bắt đầu bằng phụ âm, do đó số từ đếm được là 3."
                ),
            },
        ],
        "solution": (
            "# Tách xâu thành danh sách từ rồi kiểm tra ký tự đầu của mỗi từ\n"
            "s = input()\n"
            "cac_tu = s.split()\n"
            "nguyen_am = \"aeiouAEIOU\"\n"
            "dem = 0\n"
            "for tu in cac_tu:\n"
            "    if tu[0] in nguyen_am:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("An orange umbrella is on the table", 1),
            ("Da Nang ocean air feels awesome", 1),
            ("Hello world python", 1),
            ("A E I O U a e i o u", 1),
            ("   Early   owl   under   indigo   arch   ", 2),
            ("Dragon Bridge shines brightly every evening over Han River", 2),
            ("".join(["apple banana "] * 30).strip(), 2),
            ("".join(["Umbrella Eagle Island Ocean Unit "] * 25).strip(), 2),
            ("".join(["sky rhythm crypt myth "] * 40).strip(), 2),
            ("".join(["A big elephant eats iced oranges under old oak trees "] * 15).strip(), 2),
        ],
    },

    # 14. XK044
    {
        "id": "XK044",
        "title": "Mã hóa dịch vòng theo vị trí ký tự",
        "filename": "MAHOADICHVITRI.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trước ngày hội trại giao lưu học sinh giỏi Tin học phường Ngũ Hành Sơn, "
            "nhóm bạn Trường Tiểu học Huỳnh Ngọc Huệ thiết kế trò chơi gửi mật thư giữa các "
            "trạm dọc theo đường ven biển. Thay vì dịch cố định một số bước như mật "
            "mã cổ điển, nhóm quy ước ký tự đứng ở vị trí thứ i (đếm từ 1) trong bản "
            "tin sẽ được dịch tiến đúng i bước theo vòng tròn bảng chữ cái từ a đến z. "
            "Bạn Quang Minh cần viết chương trình tạo nhanh bản mật mã cho mọi bản tin dài."
        ),
        "requirement": (
            "Cho xâu S chỉ gồm các chữ cái tiếng Anh in thường ('a'..'z'). "
            "Với mỗi vị trí i từ 1 đến |S|, hãy dịch vòng ký tự thứ i tiến lên đúng "
            "(i % 26) bước trong bảng chữ cái 'a'..'z' (sau 'z' quay lại 'a') và in ra xâu mới."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S chỉ gồm các chữ cái in thường.",
        "outputDesc": "In ra xâu ký tự thu được sau khi mã hóa toàn bộ xâu S.",
        "constraints": "1 <= |S| <= 10^5; S chỉ gồm các chữ cái từ 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 1 000.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abc",
                "explanation": (
                    "Ký tự thứ nhất là a dịch tiến 1 bước thành b, ký tự thứ hai là b dịch tiến 2 bước thành d. "
                    "Ký tự thứ ba là c dịch tiến 3 bước thành f, ghép lại ta thu được xâu bdf."
                ),
            },
            {
                "input": "xyz",
                "explanation": (
                    "Chữ x ở vị trí 1 dịch 1 bước thành y, chữ y ở vị trí 2 dịch 2 bước vòng qua z thành a. "
                    "Chữ z ở vị trí 3 dịch 3 bước vòng sang c, nên xâu mã hóa là yac."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng vị trí 1-based và dịch vòng ký tự trong bảng 26 chữ cái bằng mảng ký tự\n"
            "s = input().strip()\n"
            "kq = []\n"
            "goc = ord(\"a\")\n"
            "for i in range(len(s)):\n"
            "    buoc = (i + 1) % 26\n"
            "    ma_moi = (ord(s[i]) - goc + buoc) % 26\n"
            "    kq.append(chr(goc + ma_moi))\n"
            "print(\"\".join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("a", 1),
            ("abc", 1),
            ("xyz", 1),
            ("a" * 26, 1),
            ("z" * 52, 2),
            ("danang" * 500, 2),
            ("abcdefghijklmnopqrstuvwxyz" * 200, 2),
            ("zyxwvutsrqponmlkjihgfedcba" * 300, 2),
            ("m" * 20000, 2),
            ("qwertyuiopasdfghjklzxcvbnm" * 1000, 2),
        ],
    },

    # 15. XK045
    {
        "id": "XK045",
        "title": "Độ dài lớn nhất từ chữ cái chung hai xâu",
        "filename": "XAUCHUNGDAINHAT.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Hai chị em Thảo Nhi và Gia Hân ở Trường Tiểu học Huỳnh Ngọc Huệ, phường Hải "
            "Châu cùng chơi trò ghép chữ bằng các miếng gỗ in chữ cái thường. "
            "Thảo Nhi đang có khay chữ cái tạo thành xâu A, còn Gia Hân có khay chữ "
            "cái tạo thành xâu B. Hai chị em muốn chọn ra cùng một tập chữ cái (được "
            "phép đảo thứ tự tùy ý) sao cho cả hai đều ghép được xâu giống hệt nhau "
            "từ khay của mình. Em hãy tính độ dài lớn nhất của xâu chung có thể ghép."
        ),
        "requirement": (
            "Cho hai xâu A và B chỉ gồm các chữ cái tiếng Anh in thường. "
            "Hãy tìm độ dài lớn nhất của một xâu có thể tạo thành bằng cách chọn một "
            "số ký tự từ A (có thể sắp xếp lại) và cũng tạo được từ B theo cách tương tự."
        ),
        "inputDesc": (
            "Dòng 1 ghi xâu A chỉ gồm các chữ cái in thường. "
            "Dòng 2 ghi xâu B chỉ gồm các chữ cái in thường."
        ),
        "outputDesc": "In ra một số nguyên là độ dài lớn nhất của xâu tạo được từ các chữ cái chung của A và B.",
        "constraints": "1 <= |A|, |B| <= 10^5; A và B chỉ gồm các chữ cái 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |A|, |B| <= 500.",
            "Subtest 2 (60%): 1 <= |A|, |B| <= 10^5.",
        ],
        "examples": [
            {
                "input": "banana\nanaheim",
                "explanation": (
                    "Xâu banana có 3 chữ a và 2 chữ n, còn xâu anaheim có 2 chữ a và 1 chữ n. "
                    "Hai xâu dùng chung tối đa 2 chữ a và 1 chữ n, ngoài ra không còn chữ cái chung nào khác. "
                    "Do đó độ dài lớn nhất ghép được là 2 + 1 = 3."
                ),
            },
            {
                "input": "danang\nsonghan",
                "explanation": (
                    "Các chữ cái cùng xuất hiện ở hai xâu là a (1 lần), g (1 lần) và n (2 lần). "
                    "Cộng số lần xuất hiện chung của ba chữ cái này ta thu được 1 + 1 + 2 = 4."
                ),
            },
        ],
        "solution": (
            "# Đếm tần suất 26 chữ cái thường trong từng xâu rồi cộng min của hai tần suất\n"
            "a = input().strip()\n"
            "b = input().strip()\n"
            "dem_a = [0] * 26\n"
            "dem_b = [0] * 26\n"
            "goc = ord(\"a\")\n"
            "for ch in a:\n"
            "    dem_a[ord(ch) - goc] += 1\n"
            "for ch in b:\n"
            "    dem_b[ord(ch) - goc] += 1\n"
            "tong = 0\n"
            "for i in range(26):\n"
            "    if dem_a[i] < dem_b[i]:\n"
            "        tong += dem_a[i]\n"
            "    else:\n"
            "        tong += dem_b[i]\n"
            "print(tong)"
        ),
        "starterCode": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("banana\nanaheim", 1),
            ("danang\nsonghan", 1),
            ("abc\ndef", 1),
            ("aaaa\naa", 1),
            ("z" * 10000 + "\n" + "z" * 7500, 2),
            ("abcde" * 4000 + "\n" + "cdefg" * 4000, 2),
            ("a" * 15000 + "b" * 15000 + "\n" + "b" * 20000 + "c" * 10000, 2),
            ("abcdefghijklmnopqrstuvwxyz" * 1000 + "\n" + "zyxwvutsrqponmlkjihgfedcba" * 500, 2),
            ("danangcity" * 3000 + "\n" + "vietnamsea" * 3000, 2),
            ("m" * 30000 + "\n" + "n" * 30000, 2),
        ],
    },

    # 16. TG042
    {
        "id": "TG042",
        "title": "Kiểm tra mốc thời gian đồng hồ 24 giờ",
        "filename": "KIEMTRAGIOHOPLE.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Phòng Tin học Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê vừa lắp một "
            "bảng đồng hồ điện tử hiển thị giờ, phút và giây theo định dạng 24 giờ "
            "để báo giờ thi trực tuyến. Trong lúc thử nghiệm bàn phím nhập mốc hẹn "
            "giờ, bạn Tuấn Kiệt đôi khi gõ nhầm những con số vượt quá giới hạn thực "
            "tế của đồng hồ như 24 giờ hay 65 phút. Thầy giáo hướng dẫn Tuấn Kiệt "
            "viết một chương trình nhỏ tự động kiểm tra xem bộ ba H, M, S vừa nhập "
            "có hợp lệ hay không."
        ),
        "requirement": (
            "Cho ba số nguyên không âm H, M, S tương ứng là giờ, phút và giây. "
            "Hãy kiểm tra xem mốc thời gian H:M:S có hợp lệ trên đồng hồ 24 giờ "
            "(0 <= H <= 23, 0 <= M <= 59, 0 <= S <= 59) hay không."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên không âm H, M và S cách nhau bởi dấu cách.",
        "outputDesc": "In ra YES nếu mốc thời gian hợp lệ, ngược lại in ra NO.",
        "constraints": "0 <= H, M, S <= 100.",
        "subtests": [
            "Subtest 1 (40%): 0 <= H, M, S <= 60.",
            "Subtest 2 (60%): 0 <= H, M, S <= 100.",
        ],
        "examples": [
            {
                "input": "14 35 59",
                "explanation": (
                    "Số giờ là 14 nằm trong đoạn từ 0 đến 23, số phút 35 và số giây 59 đều thuộc đoạn từ 0 đến 59. "
                    "Cả ba thành phần đều đúng chuẩn đồng hồ 24 giờ nên chương trình in ra YES."
                ),
            },
            {
                "input": "24 0 0",
                "explanation": (
                    "Trên đồng hồ 24 giờ, giờ chỉ nhận giá trị từ 0 đến 23 chứ không có giá trị 24. "
                    "Vì số giờ vượt quá giới hạn cho phép nên chương trình in ra NO."
                ),
            },
        ],
        "solution": (
            "# Kiểm tra đồng thời ba khoảng giá trị hợp lệ của giờ, phút và giây\n"
            "h, m, s = map(int, input().split())\n"
            "hop_le = True\n"
            "if h > 23:\n"
            "    hop_le = False\n"
            "if m > 59:\n"
            "    hop_le = False\n"
            "if s > 59:\n"
            "    hop_le = False\n"
            "if hop_le:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "h, m, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0 0 0", 1),
            ("23 59 59", 1),
            ("24 0 0", 1),
            ("12 60 10", 1),
            ("14 35 59", 2),
            ("23 59 60", 2),
            ("100 100 100", 2),
            ("0 59 0", 2),
            ("25 15 30", 2),
            ("18 0 99", 2),
        ],
    },

    # 17. TG043
    {
        "id": "TG043",
        "title": "Tổng thời gian hoàn thành ba chặng bơi",
        "filename": "TONGTHOIGIANBOI.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, giải bơi thiếu nhi Hội khỏe Phù Đổng thành phố Đà Nẵng "
            "diễn ra sôi nổi tại Câu lạc bộ bơi lặn đường 2 Tháng 9. Bạn Đức Anh học "
            "sinh Trường Tiểu học Huỳnh Ngọc Huệ tham gia nội dung tiếp sức gồm đúng ba "
            "chặng bơi liên tiếp. Trọng tài bấm giờ ghi lại thành tích của mỗi chặng "
            "theo số phút và số giây riêng biệt. Sau khi kết thúc đường đua, Đức Anh "
            "muốn cộng gộp cả ba chặng thành tổng số phút nguyên và số giây lẻ còn lại."
        ),
        "requirement": (
            "Cho thời gian hoàn thành ba chặng bơi lần lượt là (m1, s1), (m2, s2) và "
            "(m3, s3) tính bằng phút và giây. Hãy tính tổng thời gian cả ba chặng dưới "
            "dạng M phút và S giây (với 0 <= S <= 59)."
        ),
        "inputDesc": (
            "Gồm ba dòng, dòng thứ i (i = 1, 2, 3) chứa hai số nguyên không âm m_i "
            "và s_i cách nhau bởi dấu cách là số phút và số giây của chặng thứ i."
        ),
        "outputDesc": "In ra hai số nguyên M và S trên một dòng, cách nhau bởi dấu cách.",
        "constraints": "0 <= m_i <= 1 000; 0 <= s_i <= 59.",
        "subtests": [
            "Subtest 1 (40%): 0 <= m_i <= 20; 0 <= s_i <= 59.",
            "Subtest 2 (60%): 0 <= m_i <= 1 000; 0 <= s_i <= 59.",
        ],
        "examples": [
            {
                "input": "1 40\n2 35\n1 50",
                "explanation": (
                    "Cộng riêng số phút ta được 1 + 2 + 1 = 4 phút, còn cộng riêng số giây ta được 40 + 35 + 50 = 125 giây. "
                    "Đổi 125 giây bằng 2 phút và 5 giây lẻ. "
                    "Gộp lại tổng thời gian cả ba chặng là 6 phút 5 giây."
                ),
            },
            {
                "input": "3 20\n2 40\n4 15",
                "explanation": (
                    "Tổng số phút ban đầu là 3 + 2 + 4 = 9 phút và tổng số giây là 20 + 40 + 15 = 75 giây. "
                    "Vì 75 giây bằng 1 phút 15 giây nên kết quả cuối cùng là 10 phút 15 giây."
                ),
            },
        ],
        "solution": (
            "# Đọc 3 chặng, quy đổi toàn bộ ra giây rồi chia 60 để tách phút nguyên và giây lẻ\n"
            "tong_giay = 0\n"
            "for i in range(3):\n"
            "    m, s = map(int, input().split())\n"
            "    tong_giay += m * 60 + s\n"
            "print(tong_giay // 60, tong_giay % 60)"
        ),
        "starterCode": (
            "m1, s1 = map(int, input().split())\n"
            "m2, s2 = map(int, input().split())\n"
            "m3, s3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0 0\n0 0\n0 0", 1),
            ("1 40\n2 35\n1 50", 1),
            ("3 20\n2 40\n4 15", 1),
            ("0 59\n0 59\n0 59", 1),
            ("100 30\n200 30\n300 0", 2),
            ("500 45\n400 50\n300 55", 2),
            ("1000 59\n1000 59\n1000 59", 2),
            ("125 12\n250 48\n375 0", 2),
            ("999 0\n0 59\n1 1", 2),
            ("456 37\n789 44\n123 58", 2),
        ],
    },

    # 18. TG044
    {
        "id": "TG044",
        "title": "Đếm năm chẵn không phải năm nhuận",
        "filename": "NAMCHANKHONGNHUAN.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đội phóng viên nhỏ của Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê đang "
            "biên tập chuyên đề lịch sử thế giới theo dương lịch hiện đại. Trong một "
            "câu đố thú vị của chuyên mục, các bạn cần thống kê từ năm A đến năm B "
            "(tính cả hai năm đầu cuối) có bao nhiêu năm vừa là năm chẵn vừa không "
            "phải năm nhuận. Khi khoảng thời gian trải dài hàng tỷ năm theo lịch thiên "
            "văn giả định, việc duyệt từng năm sẽ quá chậm. Bạn Mỹ Linh nhờ em lập "
            "trình tính thật nhanh số năm thỏa mãn."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B (A <= B). Hãy đếm số năm Y nằm trong đoạn "
            "[A, B] sao cho Y chia hết cho 2 và Y không phải là năm nhuận (năm nhuận là "
            "năm chia hết cho 400, hoặc chia hết cho 4 nhưng không chia hết cho 100)."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số lượng năm chẵn không phải năm nhuận trong đoạn [A, B].",
        "constraints": "1 <= A <= B <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= B <= 10^5.",
            "Subtest 2 (60%): 1 <= A <= B <= 10^12.",
        ],
        "examples": [
            {
                "input": "2020 2026",
                "explanation": (
                    "Trong đoạn từ 2020 đến 2026 có bốn năm chẵn là 2020, 2022, 2024 và 2026. "
                    "Hai năm 2020 và 2024 là năm nhuận nên bị loại, còn lại đúng 2 năm thỏa mãn là 2022 và 2026."
                ),
            },
            {
                "input": "1898 1904",
                "explanation": (
                    "Các năm chẵn trong đoạn là 1898, 1900, 1902 và 1904. "
                    "Năm 1900 chia hết cho 100 nhưng không chia hết cho 400 nên không phải năm nhuận, chỉ có 1904 là năm nhuận. "
                    "Vì vậy có 3 năm thỏa mãn là 1898, 1900 và 1902."
                ),
            },
        ],
        "solution": (
            "# Mọi năm nhuận đều chẵn, nên trong 1..X số năm chẵn không nhuận là X//2 - X//4 + X//100 - X//400\n"
            "a, b = map(int, input().split())\n"
            "moc = [b, a - 1]\n"
            "dem_moc = []\n"
            "for x in moc:\n"
            "    so_nam = x // 2 - x // 4 + x // 100 - x // 400\n"
            "    dem_moc.append(so_nam)\n"
            "print(dem_moc[0] - dem_moc[1])"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 1", 1),
            ("2020 2026", 1),
            ("1898 1904", 1),
            ("1 10000", 1),
            ("1900 1900", 2),
            ("2000 2000", 2),
            ("1 400000000", 2),
            ("123456789 98765432100", 2),
            ("1 1000000000000", 2),
            ("999999990000 1000000000000", 2),
        ],
    },

    # 19. TG045
    {
        "id": "TG045",
        "title": "Ngày và giờ chuông trường reo lần thứ N",
        "filename": "CHUONGTRUONGREO.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Hệ thống chuông điện tử tự động của Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Cẩm Lệ được cài đặt chế độ thử nghiệm hoạt động liên tục suốt ngày "
            "đêm để kiểm tra độ bền. Chuông reo lần thứ nhất đúng vào lúc 7 giờ 0 phút "
            "của ngày thứ 1, và sau đó cứ đều đặn cách nhau đúng P phút lại reo một "
            "lần tiếp theo. Thầy kỹ thuật muốn biết khi chuông reo đến lần thứ N thì "
            "đó là ngày thứ mấy và đồng hồ 24 giờ chỉ mấy giờ, mấy phút."
        ),
        "requirement": (
            "Cho hai số nguyên dương P và N. Biết lần reo thứ 1 diễn ra lúc 7 giờ 0 "
            "phút ngày thứ 1, các lần tiếp theo cách nhau đúng P phút. Hãy xác định "
            "số thứ tự ngày (tính từ ngày 1) và mốc giờ, phút (đồng hồ 24 giờ) lúc "
            "chuông reo lần thứ N."
        ),
        "inputDesc": "Gồm một dòng ghi hai số nguyên dương P và N cách nhau bởi dấu cách.",
        "outputDesc": (
            "Dòng 1 in số thứ tự của ngày (bắt đầu từ 1). "
            "Dòng 2 in hai số nguyên H và M cách nhau bởi dấu cách là giờ và phút lúc chuông reo lần thứ N."
        ),
        "constraints": "1 <= P <= 10^4; 1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P <= 120; 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= P <= 10^4; 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "45 5",
                "explanation": (
                    "Từ lần reo thứ 1 đến lần reo thứ 5 trôi qua 4 khoảng thời gian, tức 4 x 45 = 180 phút hay đúng 3 giờ. "
                    "Bắt đầu từ 7 giờ 0 phút cộng thêm 3 giờ thành 10 giờ 0 phút của cùng ngày thứ 1."
                ),
            },
            {
                "input": "60 20",
                "explanation": (
                    "Sau lần reo thứ 1, chuông reo thêm 19 lần nữa nên tổng thời gian cộng thêm là 19 x 60 = 1140 phút hay 19 giờ. "
                    "Cộng 19 giờ vào mốc 7 giờ 0 phút ngày thứ 1 ta vượt qua nửa đêm sang 2 giờ 0 phút của ngày thứ 2."
                ),
            },
        ],
        "solution": (
            "# Tính tổng số phút kể từ 00:00 ngày 1 rồi chia cho 1440 phút/ngày và 60 phút/giờ\n"
            "p, n = map(int, input().split())\n"
            "tong_phut = 7 * 60 + (n - 1) * p\n"
            "ngay = tong_phut // 1440 + 1\n"
            "trong_ngay = tong_phut % 1440\n"
            "gio = trong_ngay // 60\n"
            "phut = trong_ngay % 60\n"
            "print(ngay)\n"
            "print(gio, phut)"
        ),
        "starterCode": (
            "p, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("45 1", 1),
            ("45 5", 1),
            ("60 20", 1),
            ("35 100", 1),
            ("1 1440", 2),
            ("1440 1000000", 2),
            ("10000 1000000000000", 2),
            ("73 987654321098", 2),
            ("59 123456789012", 2),
            ("17 500000000000", 2),
        ],
    },

    # 20. DL042
    {
        "id": "DL042",
        "title": "Đếm số lẻ nằm trong khoảng mở (L, R)",
        "filename": "SOLETRONGKHOANG.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại buổi giao lưu bóng rổ tiểu học khu vực phường Cẩm Lệ, huấn luyện viên "
            "ghi lại số áo tự nhiên của N cầu thủ đang tập luyện trên sân. Để chia "
            "nhanh một nhóm tập riêng kỹ thuật ném phạt, thầy chỉ chọn những bạn mang "
            "số áo là số lẻ, đồng thời số áo đó phải lớn hơn hẳn L và nhỏ hơn hẳn R. "
            "Bạn Gia Minh ngồi bên đường biên giúp thầy lập bảng danh sách và cần đếm "
            "xem có bao nhiêu cầu thủ thỏa mãn yêu cầu."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N và hai số tự nhiên L, R. "
            "Hãy đếm số lượng phần tử a_i trong dãy thỏa mãn đồng thời hai điều kiện: "
            "L < a_i < R và a_i là số lẻ."
        ),
        "inputDesc": (
            "Dòng 1 ghi ba số nguyên không âm N, L và R cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên duy nhất là số phần tử lẻ nằm trong khoảng mở (L, R).",
        "constraints": "1 <= N <= 10^5; 0 <= L <= R <= 10^9; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 0 <= L, R, a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= L, R, a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 3 10\n3 4 5 7 9 10",
                "explanation": (
                    "Các số nằm lớn hơn 3 và nhỏ hơn 10 trong dãy là 4, 5, 7 và 9. "
                    "Bỏ số chẵn 4, ta còn lại ba số lẻ là 5, 7 và 9, nên kết quả bằng 3."
                ),
            },
            {
                "input": "5 10 20\n11 12 14 19 21",
                "explanation": (
                    "Số 21 không nhỏ hơn 20 nên bị loại, còn các số nằm trong khoảng mở (10, 20) là 11, 12, 14 và 19. "
                    "Trong bốn số đó chỉ có 2 số lẻ là 11 và 19."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng phần tử của dãy và đếm các số lẻ nằm giữa L và R\n"
            "n, l, r = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "dem = 0\n"
            "for x in a:\n"
            "    if x > l and x < r and x % 2 == 1:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n, l, r = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 0 10\n5", 1),
            ("6 3 10\n3 4 5 7 9 10", 1),
            ("5 10 20\n11 12 15 19 21", 1),
            ("5 5 5\n1 3 5 7 9", 1),
            ("10 0 1000000000\n0 1 2 999999999 1000000000 500000001 500000000 3 7 10", 2),
            ("1000 100 500\n" + " ".join(str(i) for i in range(1, 1001)), 2),
            ("5000 1000 4000\n" + " ".join(str(i * 2) for i in range(1, 5001)), 2),
            ("5000 1000 4000\n" + " ".join(str(i * 2 + 1) for i in range(1, 5001)), 2),
            ("20000 1000000 900000000\n" + " ".join(str((i * 99991) % 1000000000) for i in range(20000)), 2),
            ("10000 0 999999999\n" + " ".join(str(999999999 - i) for i in range(10000)), 2),
        ],
    },
]
