# -*- coding: utf-8 -*-
"""
Đợt 10a: 29 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: so-hoc (SH054–SH060), chu-so (CS053–CS060),
xau-ky-tu (XK053–XK059), danh-sach (DL053–DL059).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM SO-HOC (7 bài: SH054 - SH060)
    # ------------------------------------------------------------------

    # 1. SH054
    {
        "id": "SH054",
        "title": "Kiểm tra số thiếu hụt",
        "filename": "SOTHIEUHUT.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt ngoại khóa tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô giáo bày ra một khay thẻ gỗ ghi các số nguyên dương lớn hơn 1 để học sinh "
            "khám phá tính chất ước số. Với mỗi tấm thẻ ghi số N, các em phải liệt kê tất cả "
            "những ước nguyên dương nhỏ hơn chính N rồi cộng chúng lại với nhau. Nếu tổng vừa "
            "tính vẫn nhỏ hơn N thì tấm thẻ được xếp vào giỏ số thiếu hụt. Bạn Minh Quang vừa "
            "chọn một tấm thẻ mới và cần xác định ngay xem số đó có thuộc giỏ này hay không."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy kiểm tra xem N có phải là số thiếu hụt hay không, "
            "tức là tổng tất cả các ước nguyên dương thực sự (nhỏ hơn N) của N nhỏ hơn N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số thiếu hụt, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Các ước nguyên dương nhỏ hơn 10 gồm 1, 2 và 5. "
                    "Tổng của các ước này là 1 + 2 + 5 = 8, nhỏ hơn 10. "
                    "Vì vậy 10 là số thiếu hụt nên màn hình hiển thị YES."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Những ước thực sự của 12 là 1, 2, 3, 4 và 6. "
                    "Cộng tất cả lại ta được 1 + 2 + 3 + 4 + 6 = 16, lớn hơn 12. "
                    "Do không thỏa điều kiện số thiếu hụt nên câu trả lời là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo tổng ước thực sự bằng 1 (vì 1 luôn là ước nhỏ hơn N).",
            "Duyệt các số i từ 2 đến phần nguyên căn bậc hai của N để tìm từng cặp ước (i, N // i).",
            "Khi N chia hết cho i, cộng i vào tổng; nếu N // i khác i thì cộng thêm N // i.",
            "So sánh tổng thu được với N: nhỏ hơn thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Tính tổng các ước thực sự của N trong O(sqrt(N)) và kiểm tra điều kiện số thiếu hụt\n"
            "n = int(input())\n"
            "tong_uoc = 1\n"
            "u = 2\n"
            "while u * u <= n:\n"
            "    if n % u == 0:\n"
            "        tong_uoc += u\n"
            "        khac = n // u\n"
            "        if khac != u:\n"
            "            tong_uoc += khac\n"
            "    u += 1\n"
            "if tong_uoc < n:\n"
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
            ("6", 1),
            ("10", 1),
            ("12", 1),
            ("9973", 2),
            ("12000", 2),
            ("65536", 2),
            ("499979", 2),
            ("720720", 2),
            ("999983", 2),
        ],
    },

    # 2. SH055
    {
        "id": "SH055",
        "title": "Chữ số lớn nhất của bội chung nhỏ nhất",
        "filename": "CSMAXBCNN.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại sân Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, hai chú robot lắp ráp "
            "của nhóm Tin học nhấp nháy đèn theo hai chu kỳ khác nhau. Chú robot xanh nhấp "
            "nháy sau mỗi A giây, còn chú robot đỏ nhấp nháy sau mỗi B giây kể từ lúc bật "
            "công tắc cùng lúc. Bạn Gia Bảo muốn tìm thời điểm đầu tiên cả hai đèn sáng đồng "
            "thời trở lại, tức là bội chung nhỏ nhất của A và B, sau đó chọn ra chữ số lớn "
            "nhất xuất hiện trong con số thời điểm ấy để ghi lên bảng điểm."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B. Hãy tính bội chung nhỏ nhất của A và B, "
            "rồi tìm chữ số lớn nhất xuất hiện trong bội chung nhỏ nhất đó."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa hai số nguyên dương A và B cách nhau dấu cách.",
        "outputDesc": "In ra một chữ số duy nhất là chữ số lớn nhất trong BCNN(A, B).",
        "constraints": "1 <= A, B <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 200.",
            "Subtest 2 (60%): 1 <= A, B <= 10^4.",
        ],
        "examples": [
            {
                "input": "12 18",
                "explanation": (
                    "Ước chung lớn nhất của 12 và 18 là 6 nên bội chung nhỏ nhất là 12 * 18 / 6 = 36. "
                    "Trong số 36 có hai chữ số là 3 và 6. "
                    "Chữ số lớn nhất tìm được là 6."
                ),
            },
            {
                "input": "14 21",
                "explanation": (
                    "Hai số 14 và 21 có ước chung lớn nhất là 7 nên bội chung nhỏ nhất bằng 42. "
                    "Xét hai chữ số 4 và 2 của số 42, chữ số lớn hơn là 4."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương A và B từ bàn phím.",
            "Dùng thuật toán Euclid tìm ước chung lớn nhất g của A và B.",
            "Tính bội chung nhỏ nhất bcnn = (A // g) * B.",
            "Tách từng chữ số của bcnn bằng phép chia 10 để tìm và in chữ số lớn nhất.",
        ],
        "solution": (
            "# Tìm UCLN bằng Euclid, suy ra BCNN rồi tìm chữ số lớn nhất\n"
            "a, b = map(int, input().split())\n"
            "x = a\n"
            "y = b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "bcnn = (a // x) * b\n"
            "cs_max = 0\n"
            "while bcnn > 0:\n"
            "    dv = bcnn % 10\n"
            "    if dv > cs_max:\n"
            "        cs_max = dv\n"
            "    bcnn //= 10\n"
            "print(cs_max)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12 18", 1),
            ("14 21", 1),
            ("1 100", 1),
            ("35 49", 1),
            ("1000 2000", 2),
            ("997 991", 2),
            ("4096 625", 2),
            ("7777 3333", 2),
            ("9999 9998", 2),
            ("10000 9973", 2),
        ],
    },

    # 3. SH056
    {
        "id": "SH056",
        "title": "Hai số chính phương liên tiếp kẹp N",
        "filename": "HAICPKEP.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ năm ở phường Sơn Trà, lớp vẽ của bạn Khánh Linh nhận một hộp gồm "
            "N viên gạch men hình vuông nhỏ để trang trí tường hành lang. Cô mỹ thuật hướng "
            "dẫn các em xếp gạch thành những mảng hình vuông kín kích thước k nhân k viên. "
            "Để dự trù số gạch thừa và số gạch cần mua thêm cho kích thước kế tiếp, Khánh Linh "
            "muốn xác định ngay hai số chính phương liên tiếp k^2 và (k + 1)^2 sao cho N nằm "
            "giữa hai mốc đó với điều kiện k^2 không lớn hơn N còn (k + 1)^2 lớn hơn hẳn N."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tìm hai số chính phương liên tiếp k^2 và (k + 1)^2 "
            "thỏa mãn k^2 <= N < (k + 1)^2."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên k^2 và (k + 1)^2 cách nhau bởi một dấu cách.",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Ta có 3^2 = 9 và 4^2 = 16 thỏa mãn 9 <= 10 < 16. "
                    "Do đó hai số chính phương liên tiếp kẹp 10 là 9 và 16."
                ),
            },
            {
                "input": "16",
                "explanation": (
                    "Bản thân 16 bằng 4^2 và số chính phương liền sau là 5^2 = 25. "
                    "Vì 16 <= 16 < 25 nên hai số cần tìm là 16 và 25."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N từ đầu vào.",
            "Tính giá trị gần đúng k = int(N ** 0.5).",
            "Điều chỉnh k bằng vòng lặp tăng hoặc giảm để đảm bảo k * k <= N < (k + 1) * (k + 1).",
            "In ra k * k và (k + 1) * (k + 1) trên cùng một dòng.",
        ],
        "solution": (
            "# Tìm phần nguyên căn bậc hai k chính xác rồi in k^2 và (k+1)^2\n"
            "n = int(input())\n"
            "k = int(n ** 0.5)\n"
            "while (k + 1) * (k + 1) <= n:\n"
            "    k += 1\n"
            "while k * k > n:\n"
            "    k -= 1\n"
            "duoi = k * k\n"
            "tren = (k + 1) * (k + 1)\n"
            "print(duoi, tren)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("10", 1),
            ("16", 1),
            ("999", 1),
            ("10000", 2),
            ("12345", 2),
            ("250000", 2),
            ("543210", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 4. SH057
    {
        "id": "SH057",
        "title": "Tổng các ước nguyên tố phân biệt",
        "filename": "TONGUOCNT.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong phòng thí nghiệm nhỏ ở phường An Hải, câu lạc bộ Khoa học vui chế tạo "
            "một hộp mã hóa mở khóa bằng tổng các thừa số nguyên tố khác nhau. Khi người chơi "
            "nhập một số nguyên dương N vào màn hình, thiết bị sẽ phân tích N thành tích các "
            "số nguyên tố, sau đó mỗi ước nguyên tố chỉ được tính đúng một lần dù nó xuất hiện "
            "nhiều lần trong phép phân tích. Bạn Nhật Nam được giao thử nghiệm hộp khóa với "
            "nhiều con số lớn và cần tính nhanh mã mở khóa tương ứng."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tính tổng tất cả các ước nguyên tố phân biệt của N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là tổng các ước nguyên tố phân biệt của N.",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Phân tích 12 thành thừa số nguyên tố ta được 12 = 2 * 2 * 3. "
                    "Các ước nguyên tố phân biệt của 12 gồm 2 và 3. "
                    "Cộng chúng lại ta thu được 2 + 3 = 5."
                ),
            },
            {
                "input": "30",
                "explanation": (
                    "Số 30 phân tích thành 2 * 3 * 5 nên có ba ước nguyên tố khác nhau là 2, 3 và 5. "
                    "Tổng cần tìm là 2 + 3 + 5 = 10."
                ),
            },
        ],
        "steps": [
            "Đọc số N, đặt biến tam = N và tổng các ước nguyên tố bằng 0.",
            "Duyệt ước thử p từ 2 trong khi p * p <= tam.",
            "Nếu tam chia hết cho p thì cộng p đúng một lần vào tổng rồi chia liên tục tam cho p đến khi không còn chia hết.",
            "Sau vòng lặp, nếu tam > 1 thì tam chính là ước nguyên tố cuối cùng, cộng thêm tam vào tổng và in kết quả.",
        ],
        "solution": (
            "# Phân tích thừa số nguyên tố O(sqrt(N)) và cộng mỗi ước nguyên tố đúng 1 lần\n"
            "n = int(input())\n"
            "tam = n\n"
            "tong = 0\n"
            "p = 2\n"
            "while p * p <= tam:\n"
            "    if tam % p == 0:\n"
            "        tong += p\n"
            "        while tam % p == 0:\n"
            "            tam //= p\n"
            "    p += 1\n"
            "if tam > 1:\n"
            "    tong += tam\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("12", 1),
            ("30", 1),
            ("997", 1),
            ("1024", 2),
            ("2310", 2),
            ("30030", 2),
            ("510510", 2),
            ("999983", 2),
            ("1000000", 2),
        ],
    },

    # 5. SH058
    {
        "id": "SH058",
        "title": "Liệt kê các số chính phương trong đoạn",
        "filename": "LIETKECPDOAN.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Ở khu vườn sinh học gần cầu Đỏ thuộc phường Cẩm Lệ, các bạn nhỏ đánh số liên tiếp "
            "từng chậu cây cảnh từ 1 đến một triệu dọc theo lối đi. Đội chăm sóc của bạn Bảo Ngọc "
            "phụ trách khu vực gồm các chậu có mã số từ L đến R. Theo kế hoạch tưới phân vi sinh "
            "định kỳ, chỉ những chậu mang mã số là số chính phương mới cần gắn thẻ màu vàng. "
            "Bảo Ngọc cần đếm tổng số chậu phải gắn thẻ và liệt kê đầy đủ mã số theo thứ tự tăng dần."
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R. Hãy đếm số lượng số chính phương nằm trong đoạn [L, R] "
            "và liệt kê tất cả các số chính phương đó theo thứ tự tăng dần."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi một dấu cách.",
        "outputDesc": (
            "Dòng 1 ghi số lượng số chính phương trong đoạn [L, R]. "
            "Dòng 2 ghi các số chính phương đó tăng dần, cách nhau bởi một dấu cách."
        ),
        "constraints": "1 <= L <= R <= 10^6; đoạn [L, R] luôn chứa ít nhất 1 số chính phương.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^6.",
        ],
        "examples": [
            {
                "input": "4 20",
                "explanation": (
                    "Trong đoạn từ 4 đến 20 có các số chính phương là 2^2 = 4, 3^2 = 9 và 4^2 = 16. "
                    "Như vậy dòng đầu ghi số lượng là 3, dòng sau liệt kê 4 9 16."
                ),
            },
            {
                "input": "10 50",
                "explanation": (
                    "Bắt đầu từ 4^2 = 16 đến 7^2 = 49, ta thu được bốn số chính phương là 16, 25, 36 và 49. "
                    "Do đó dòng 1 in 4 và dòng 2 in 16 25 36 49."
                ),
            },
        ],
        "steps": [
            "Đọc hai cận L và R của đoạn cần xét.",
            "Tìm số nguyên dương a nhỏ nhất sao cho a * a >= L và số nguyên dương b lớn nhất sao cho b * b <= R.",
            "Duyệt k từ a đến b, tính k * k rồi lưu vào danh sách kết quả.",
            "In số lượng phần tử của danh sách ở dòng 1 và in toàn bộ danh sách cách nhau dấu cách ở dòng 2.",
        ],
        "solution": (
            "# Tìm cận căn bậc hai [a, b] sao cho a^2 >= L và b^2 <= R rồi liệt kê\n"
            "l, r = map(int, input().split())\n"
            "a = int(l ** 0.5)\n"
            "while a * a < l:\n"
            "    a += 1\n"
            "while (a - 1) * (a - 1) >= l and a > 1:\n"
            "    a -= 1\n"
            "b = int(r ** 0.5)\n"
            "while (b + 1) * (b + 1) <= r:\n"
            "    b += 1\n"
            "while b * b > r:\n"
            "    b -= 1\n"
            "ds = []\n"
            "for k in range(a, b + 1):\n"
            "    ds.append(str(k * k))\n"
            "print(len(ds))\n"
            "print(' '.join(ds))"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 20", 1),
            ("10 50", 1),
            ("1 1", 1),
            ("500 1000", 1),
            ("10000 12100", 2),
            ("240000 260100", 2),
            ("490000 504100", 2),
            ("800000 828100", 2),
            ("960400 1000000", 2),
            ("998001 1000000", 2),
        ],
    },

    # 6. SH059
    {
        "id": "SH059",
        "title": "Đếm số ước chính phương của số lớn",
        "filename": "DEMUOCCP.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhóm nghiên cứu số học nhí ở phường Liên Chiểu tổ chức thử thách xếp gạch vuông "
            "từ một kho dự trữ lớn gồm N viên gạch giống hệt nhau. Các bạn muốn chia đều N "
            "viên gạch này thành các lô bằng nhau sao cho số viên gạch trong mỗi lô lại là một "
            "số chính phương để có thể lát thành một ô vuông nhỏ hoàn chỉnh. Vì N có thể lên tới "
            "một nghìn tỷ viên, bạn Hoàng Long cần tìm cách tính thật nhanh xem có bao nhiêu "
            "ước nguyên dương của N thỏa mãn là số chính phương."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm số lượng ước nguyên dương của N mà ước đó là số chính phương."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là số lượng ước chính phương của N.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "36",
                "explanation": (
                    "Số 36 phân tích thành 2^2 * 3^2. "
                    "Các ước nguyên dương của 36 là số chính phương gồm 1, 4, 9 và 36. "
                    "Theo công thức (2 // 2 + 1) * (2 // 2 + 1) = 4 nên đáp án là 4."
                ),
            },
            {
                "input": "16",
                "explanation": (
                    "Ta có 16 = 2^4 nên số mũ chẵn có thể chọn cho thừa số 2 là 0, 2 hoặc 4. "
                    "Ba ước chính phương tương ứng là 1, 4 và 16 nên kết quả bằng 3."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và khởi tạo biến kết quả kq = 1.",
            "Đếm số mũ e của thừa số 2 trong N (nếu có), sau đó nhân kq với (e // 2 + 1).",
            "Duyệt các thừa số lẻ d từ 3 trong khi d * d <= N; mỗi khi N chia hết cho d, đếm số mũ e rồi nhân kq với (e // 2 + 1).",
            "Thừa số nguyên tố còn lại lớn hơn 1 (nếu có) chỉ có số mũ 1 nên không tạo thêm ước chính phương; in kq.",
        ],
        "solution": (
            "# Phân tích thừa số nguyên tố O(sqrt(N)), mỗi thừa số p^e góp (e // 2 + 1) cách chọn số mũ chẵn\n"
            "n = int(input())\n"
            "kq = 1\n"
            "dem2 = 0\n"
            "while n % 2 == 0:\n"
            "    dem2 += 1\n"
            "    n //= 2\n"
            "kq *= (dem2 // 2 + 1)\n"
            "d = 3\n"
            "while d * d <= n:\n"
            "    if n % d == 0:\n"
            "        mu = 0\n"
            "        while n % d == 0:\n"
            "            mu += 1\n"
            "            n //= d\n"
            "        kq *= (mu // 2 + 1)\n"
            "    d += 2\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("16", 1),
            ("36", 1),
            ("90000", 1),
            ("1000000000000", 2),
            ("999999999936", 2),
            ("36288000000", 2),
            ("549755813888", 2),
            ("720720000000", 2),
            ("999999937", 2),
        ],
    },

    # 7. SH060
    {
        "id": "SH060",
        "title": "Bội nhỏ nhất và lớn nhất trong đoạn lớn",
        "filename": "BOIDAUCUOI.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trên tuyến đường ven biển đi qua phường Ngũ Hành Sơn, đơn vị vận hành gắn các cột "
            "cảm biến môi trường tại những mốc khoảng cách chia hết cho K mét tính từ điểm gốc. "
            "Một dự án khảo sát chỉ kiểm tra đoạn đường kéo dài từ mốc L mét đến mốc R mét, "
            "với các mốc có thể lớn tới một nghìn tỷ mét. Bạn Thảo Nhi cần xác định ngay vị trí "
            "của cột cảm biến đầu tiên và cột cảm biến cuối cùng nằm trong đoạn khảo sát này "
            "mà không thể duyệt từng mét một."
        ),
        "requirement": (
            "Cho ba số nguyên dương L, R và K. Hãy tìm bội nhỏ nhất của K không nhỏ hơn L "
            "và bội lớn nhất của K không vượt quá R."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương L, R và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là bội nhỏ nhất và bội lớn nhất tìm được.",
        "constraints": "1 <= L <= R <= 10^12; 1 <= K <= 10^9; luôn tồn tại ít nhất 1 bội của K trong [L, R].",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^5; 1 <= K <= 10^4.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12; 1 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "10 25 4",
                "explanation": (
                    "Các bội của 4 nằm trong đoạn từ 10 đến 25 gồm 12, 16, 20 và 24. "
                    "Bội nhỏ nhất là 12 và bội lớn nhất là 24 nên in ra 12 24."
                ),
            },
            {
                "input": "15 30 5",
                "explanation": (
                    "Cả 15 và 30 đều chia hết cho 5 nên hai đầu mút chính là hai bội cần tìm. "
                    "Chương trình hiển thị 15 30."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương L, R và K từ một dòng.",
            "Tính bội nhỏ nhất không nhỏ hơn L bằng công thức ((L + K - 1) // K) * K.",
            "Tính bội lớn nhất không vượt quá R bằng công thức (R // K) * K.",
            "In hai giá trị vừa tính trên cùng một dòng cách nhau một dấu cách.",
        ],
        "solution": (
            "# Tính trực tiếp bội nhỏ nhất >= L và bội lớn nhất <= R trong O(1)\n"
            "l, r, k = map(int, input().split())\n"
            "boi_dau = ((l + k - 1) // k) * k\n"
            "boi_cuoi = (r // k) * k\n"
            "print(boi_dau, boi_cuoi)"
        ),
        "starterCode": (
            "l, r, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 25 4", 1),
            ("15 30 5", 1),
            ("1 100000 9999", 1),
            ("777 777 7", 1),
            ("100000000001 999999999999 1000000000", 2),
            ("1 1000000000000 999999937", 2),
            ("500000000000 500000000000 250000000", 2),
            ("123456789012 987654321098 123456789", 2),
            ("999999999000 1000000000000 7", 2),
            ("1000000007 1000000000000 100000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM CHU-SO (8 bài: CS053 - CS060)
    # ------------------------------------------------------------------

    # 8. CS053
    {
        "id": "CS053",
        "title": "Tổng bình phương các chữ số",
        "filename": "TONGBPCS.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Ở thư viện thiếu nhi phường Hòa Xuân, mỗi cuốn sách truyện mới nhập kho đều được "
            "dán một mã số nguyên dương N ở gáy sách. Để phân loại sách vào các kệ màu sắc khác "
            "nhau, thủ thư hướng dẫn nhóm tình nguyện viên của bạn Đức Anh lấy từng chữ số của N, "
            "nhân chính chữ số đó với bản thân nó rồi cộng tất cả các bình phương lại thành chỉ số "
            "kệ. Đức Anh muốn kiểm tra nhanh chỉ số kệ cho từng mã sách mình đang cầm trên tay."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tính tổng bình phương tất cả các chữ số của N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là tổng bình phương các chữ số của N.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "234",
                "explanation": (
                    "Số 234 gồm ba chữ số 2, 3 và 4. "
                    "Bình phương từng chữ số rồi cộng lại ta có 2^2 + 3^2 + 4^2 = 4 + 9 + 16 = 29."
                ),
            },
            {
                "input": "105",
                "explanation": (
                    "Các chữ số của 105 lần lượt là 1, 0 và 5. "
                    "Tổng bình phương của chúng là 1^2 + 0^2 + 5^2 = 1 + 0 + 25 = 26."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N từ bàn phím và khởi tạo biến tong = 0.",
            "Lặp khi N > 0 để lấy chữ số hàng đơn vị cs = N % 10.",
            "Cộng cs * cs vào biến tong rồi bỏ chữ số cuối bằng phép chia nguyên N //= 10.",
            "Sau khi duyệt hết các chữ số, in giá trị tong ra màn hình.",
        ],
        "solution": (
            "# Tách từng chữ số của N và cộng bình phương mỗi chữ số\n"
            "n = int(input())\n"
            "tong = 0\n"
            "while n > 0:\n"
            "    cs = n % 10\n"
            "    tong += cs * cs\n"
            "    n //= 10\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("234", 1),
            ("105", 1),
            ("999", 1),
            ("10000", 2),
            ("123456", 2),
            ("505050", 2),
            ("876543", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 9. CS054
    {
        "id": "CS054",
        "title": "Kiểm tra số tự mãn Armstrong",
        "filename": "SOARMSTRONG.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật tại nhà văn hóa xã Hòa Vang, câu lạc bộ Yêu Toán tổ chức góc đố vui "
            "về những con số kỳ diệu mang tên số tự mãn hay còn gọi là số Armstrong. Một số nguyên "
            "dương N có k chữ số được gọi là số tự mãn nếu tổng lũy thừa bậc k của từng chữ số "
            "bằng đúng chính N, chẳng hạn số 153 có ba chữ số và 1^3 + 5^3 + 3^3 = 153. Bạn Phương "
            "Anh đang cầm một phiếu dự thi ghi số N và cần xác định xem số này có phải số tự mãn không."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy kiểm tra xem N có phải là số tự mãn (Armstrong) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số tự mãn, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "153",
                "explanation": (
                    "Số 153 có 3 chữ số là 1, 5 và 3. "
                    "Tính tổng lũy thừa bậc 3 ta được 1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153, bằng đúng số ban đầu nên in YES."
                ),
            },
            {
                "input": "123",
                "explanation": (
                    "Số 123 gồm 3 chữ số nên xét tổng 1^3 + 2^3 + 3^3 = 1 + 8 + 27 = 36. "
                    "Do 36 khác 123 nên số này không phải số tự mãn, trả về NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và đổi sang xâu s để biết số lượng chữ số k = len(s).",
            "Khởi tạo biến tổng tong = 0.",
            "Duyệt từng ký tự trong xâu s, chuyển sang số nguyên d rồi cộng d ** k vào tong.",
            "Nếu tong == N thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Đếm số chữ số k của N rồi tính tổng lũy thừa bậc k từng chữ số\n"
            "n = int(input())\n"
            "s = str(n)\n"
            "k = len(s)\n"
            "tong = 0\n"
            "for ch in s:\n"
            "    d = int(ch)\n"
            "    tong += d ** k\n"
            "if tong == n:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("9", 1),
            ("153", 1),
            ("123", 1),
            ("370", 1),
            ("1634", 2),
            ("9474", 2),
            ("9475", 2),
            ("54748", 2),
            ("548834", 2),
            ("999999", 2),
        ],
    },

    # 10. CS055
    {
        "id": "CS055",
        "title": "Đổi chữ số 0 thành 5 rồi đảo ngược",
        "filename": "DOI05DAO.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Để chuẩn bị cho hội trại hè ở xã Hòa Tiến, đội kỹ thuật của bạn Tuấn Kiệt thiết kế "
            "bộ mật mã đơn giản trên thẻ đeo trại sinh. Từ số báo danh N của mỗi bạn, ban tổ chức "
            "thay toàn bộ chữ số 0 trong N thành chữ số 5 để tránh nhầm lẫn với chữ cái O, sau đó "
            "đảo ngược toàn bộ thứ tự các chữ số vừa thu được rồi chèn dấu gạch ngang giữa từng chữ số "
            "liền kề để in lên thẻ. Tuấn Kiệt cần tạo nhanh chuỗi mật mã hoàn chỉnh cho số báo danh N."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đổi mọi chữ số '0' trong N thành '5', đảo ngược toàn bộ "
            "xâu chữ số kết quả, rồi in các chữ số đó ngăn cách nhau bằng dấu gạch ngang '-'."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra xâu mật mã sau khi đổi chữ số, đảo ngược và nối bằng dấu '-'.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "1020",
                "explanation": (
                    "Đổi mọi chữ số 0 trong 1020 thành 5 ta nhận được xâu 1525. "
                    "Đảo ngược xâu này thành 5251 rồi nối các chữ số bằng dấu gạch ngang cho ra 5-2-5-1."
                ),
            },
            {
                "input": "305",
                "explanation": (
                    "Thay chữ số 0 ở giữa 305 bằng 5 ta thu được 355. "
                    "Đảo ngược lại thành 553 và chèn dấu gạch ngang ta được 5-5-3."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng xâu chữ số s (bỏ khoảng trắng hai đầu).",
            "Thay toàn bộ ký tự '0' trong s thành '5' để thu được xâu mới.",
            "Đảo ngược xâu mới từ cuối về đầu.",
            "Nối từng chữ số của xâu đảo ngược bằng dấu '-' rồi in ra màn hình.",
        ],
        "solution": (
            "# Đổi '0' thành '5', đảo ngược xâu chữ số rồi nối bằng dấu gạch ngang\n"
            "s = input().strip()\n"
            "moi = s.replace('0', '5')\n"
            "dao = moi[::-1]\n"
            "print('-'.join(dao))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("305", 1),
            ("789", 1),
            ("1000", 1),
            ("1020", 2),
            ("50005", 2),
            ("102030", 2),
            ("908070", 2),
            ("400509", 2),
            ("1000000", 2),
        ],
    },

    # 11. CS056
    {
        "id": "CS056",
        "title": "Tách chữ số vị trí lẻ và chẵn",
        "filename": "TACHLECHANCS.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại điểm du lịch sinh thái xã Bà Nà, hai bạn Hải Đăng và Ngọc Hân chơi trò giải mật thư "
            "trên vé cáp treo có in một số nguyên dương N gồm ít nhất hai chữ số. Các vị trí chữ số "
            "của N được đánh số từ trái sang phải bắt đầu từ 1. Hải Đăng gom tất cả chữ số đứng ở "
            "vị trí lẻ (1, 3, 5, ...) giữ nguyên thứ tự để tạo thành số nguyên thứ nhất, còn Ngọc Hân "
            "gom các chữ số ở vị trí chẵn (2, 4, 6, ...) thành số nguyên thứ hai."
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất 2 chữ số. Hãy tách các chữ số ở vị trí lẻ ghép thành "
            "số nguyên thứ nhất và các chữ số ở vị trí chẵn ghép thành số nguyên thứ hai."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên không âm cách nhau một dấu cách (bỏ các chữ số 0 thừa ở đầu nếu có).",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "25831",
                "explanation": (
                    "Các vị trí lẻ 1, 3, 5 chứa các chữ số 2, 8, 1 nên ghép lại được số 281. "
                    "Các vị trí chẵn 2, 4 chứa 5 và 3 nên ghép thành 53. "
                    "Hai số cần in là 281 53."
                ),
            },
            {
                "input": "7406",
                "explanation": (
                    "Lấy chữ số ở vị trí 1 và 3 ta ghép thành 70. "
                    "Lấy chữ số ở vị trí 2 và 4 ta ghép thành 46, do đó kết quả là 70 46."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N dưới dạng xâu ký tự s.",
            "Khởi tạo hai xâu rỗng le và chan để lần lượt lưu chữ số vị trí lẻ và vị trí chẵn.",
            "Duyệt chỉ số i từ 0 đến len(s) - 1: nếu i chẵn (vị trí 1-based lẻ) thì nối vào le, ngược lại nối vào chan.",
            "Chuyển hai xâu le và chan sang kiểu số nguyên int rồi in cách nhau một dấu cách.",
        ],
        "solution": (
            "# Tách chữ số ở chỉ số chẵn (vị trí lẻ) và chỉ số lẻ (vị trí chẵn)\n"
            "s = input().strip()\n"
            "le = ''\n"
            "chan = ''\n"
            "for i in range(len(s)):\n"
            "    if i % 2 == 0:\n"
            "        le += s[i]\n"
            "    else:\n"
            "        chan += s[i]\n"
            "print(int(le), int(chan))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12", 1),
            ("105", 1),
            ("839", 1),
            ("1000", 1),
            ("7406", 2),
            ("25831", 2),
            ("918273", 2),
            ("405060", 2),
            ("123456", 2),
            ("1000000", 2),
        ],
    },

    # 12. CS057
    {
        "id": "CS057",
        "title": "Đổi chỗ tối đa một cặp chữ số để được số lớn nhất",
        "filename": "DOICHO1CSMAX.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên sân khấu hội thi rung chuông vàng ở phường Hải Châu, màn hình điện tử hiển thị "
            "một số nguyên dương N được ghép từ các thẻ chữ số rời nhau. Người chơi có quyền chọn "
            "nhiều nhất một cặp vị trí bất kỳ để hoán đổi hai thẻ chữ số cho nhau, hoặc giữ nguyên "
            "không đổi nếu số ban đầu đã là lớn nhất. Bạn Thiên Ân muốn biết con số có giá trị "
            "lớn nhất có thể tạo ra từ số N ban đầu sau lượt hoán đổi duy nhất này."
        ),
        "requirement": (
            "Cho số nguyên dương N. Được phép đổi chỗ tối đa một cặp chữ số của N, "
            "hãy tìm số nguyên lớn nhất có thể thu được."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số nguyên lớn nhất thu được sau tối đa một lần đổi chỗ hai chữ số.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2736",
                "explanation": (
                    "Hoán đổi chữ số 2 ở đầu với chữ số 7 ở vị trí thứ hai, ta thu được 7236. "
                    "Mọi cách đổi khác đều tạo ra số nhỏ hơn 7236 nên đáp án là 7236."
                ),
            },
            {
                "input": "98368",
                "explanation": (
                    "Chữ số đầu 9 và chữ số thứ hai 8 đã lớn nhất có thể, nên ta đổi chữ số 3 với chữ số 8 ở cuối. "
                    "Số lớn nhất đạt được là 98863."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N, khởi tạo gia_tri_max = N và tách các chữ số của N vào danh sách ds.",
            "Dùng hai vòng lặp lồng nhau duyệt mọi cặp chỉ số (i, j) với 0 <= i < j < len(ds).",
            "Đổi chỗ tạm thời ds[i] và ds[j], ghép lại thành số nguyên để cập nhật gia_tri_max nếu lớn hơn, rồi đổi trả lại.",
            "In gia_tri_max sau khi kiểm tra xong tất cả các cặp vị trí.",
        ],
        "solution": (
            "# Thử đổi chỗ từng cặp chữ số (i, j) và giữ lại số lớn nhất\n"
            "n = int(input())\n"
            "ds = list(str(n))\n"
            "m = len(ds)\n"
            "lon_nhat = n\n"
            "for i in range(m):\n"
            "    for j in range(i + 1, m):\n"
            "        ds[i], ds[j] = ds[j], ds[i]\n"
            "        so_moi = int(''.join(ds))\n"
            "        if so_moi > lon_nhat:\n"
            "            lon_nhat = so_moi\n"
            "        ds[i], ds[j] = ds[j], ds[i]\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("19", 1),
            ("981", 1),
            ("199", 1),
            ("1000", 1),
            ("2736", 2),
            ("98368", 2),
            ("9973", 2),
            ("109090", 2),
            ("543219", 2),
            ("987654", 2),
        ],
    },

    # 13. CS058
    {
        "id": "CS058",
        "title": "Kiểm tra số gợn sóng chữ số",
        "filename": "SOGONSONG.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Nhìn những con sóng nhấp nhô ngoài bãi biển Mỹ Khê thuộc phường Sơn Trà, bạn Mỹ Duyên "
            "nghĩ ra khái niệm số gợn sóng chữ số cho nhóm học Toán của lớp. Một số nguyên dương N "
            "có ít nhất ba chữ số được gọi là số gợn sóng nếu khi đọc từ trái sang phải, các chữ số "
            "liên tiếp tăng rồi giảm xen kẽ chặt nhau, không bao giờ có hai chữ số kề nhau bằng nhau "
            "hay ba chữ số liên tiếp cùng tăng hoặc cùng giảm. Mỹ Duyên muốn kiểm tra nhanh tính chất "
            "này cho số N vừa chọn."
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất 3 chữ số. Hãy kiểm tra xem mọi vị trí chữ số ở giữa "
            "có thỏa mãn (d[i] - d[i - 1]) * (d[i + 1] - d[i]) < 0 hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số gợn sóng chữ số, ngược lại in ra NO.",
        "constraints": "100 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 100 <= N <= 1 000.",
            "Subtest 2 (60%): 100 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "15283",
                "explanation": (
                    "So sánh từng cặp chữ số liên tiếp của 15283 ta thấy 1 < 5 > 2 < 8 > 3. "
                    "Chiều tăng giảm đảo ngược liên tục tại mọi vị trí giữa nên kết quả là YES."
                ),
            },
            {
                "input": "1352",
                "explanation": (
                    "Ở ba chữ số đầu tiên của 1352 ta có 1 < 3 < 5, cùng tăng hai lần liên tiếp. "
                    "Vì tích (3 - 1) * (5 - 3) = 4 không âm nên số này không gợn sóng, in NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N dưới dạng xâu chữ số s và đặt cờ hợp lệ ok = True.",
            "Duyệt từng vị trí giữa i từ 1 đến len(s) - 2.",
            "Tính hai hiệu h1 = int(s[i]) - int(s[i - 1]) và h2 = int(s[i + 1]) - int(s[i]); nếu h1 * h2 >= 0 thì đặt ok = False và dừng.",
            "In YES nếu ok vẫn là True, ngược lại in NO.",
        ],
        "solution": (
            "# Kiểm tra điều kiện đổi dấu chặt tại mọi chữ số ở giữa của N\n"
            "s = input().strip()\n"
            "ok = True\n"
            "for i in range(1, len(s) - 1):\n"
            "    h1 = int(s[i]) - int(s[i - 1])\n"
            "    h2 = int(s[i + 1]) - int(s[i])\n"
            "    if h1 * h2 >= 0:\n"
            "        ok = False\n"
            "        break\n"
            "if ok:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("152", 1),
            ("928", 1),
            ("123", 1),
            ("552", 1),
            ("15283", 2),
            ("1352", 2),
            ("909090", 2),
            ("192837", 2),
            ("281726", 2),
            ("1000000", 2),
        ],
    },

    # 14. CS059
    {
        "id": "CS059",
        "title": "Đếm số có tất cả chữ số giống nhau",
        "filename": "SOGIONGNHAUCS.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong bảo tàng mini của trường ở phường Thanh Khê, bạn Gia Huy sưu tập các tấm vé "
            "xe buýt điện mang mã số may mắn mà tất cả các chữ số đều giống hệt nhau như 7, 22, "
            "555 hay 8888. Hôm nay hệ thống bán vé đã phát hành liên tiếp từ vé số 1 đến vé số N, "
            "với N có thể rất lớn lên đến một nghìn tỷ. Gia Huy muốn đếm thật nhanh tổng cộng có "
            "bao nhiêu mã vé may mắn như vậy đã được phát hành mà không cần duyệt từng số một."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm xem có bao nhiêu số nguyên dương không vượt quá N "
            "mà tất cả các chữ số của nó đều giống nhau."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là số lượng số thỏa mãn không vượt quá N.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "25",
                "explanation": (
                    "Các số có 1 chữ số đều thỏa mãn gồm 1 đến 9 (9 số). "
                    "Với 2 chữ số không vượt quá 25 có thêm 11 và 22 (2 số), tổng cộng là 11."
                ),
            },
            {
                "input": "100",
                "explanation": (
                    "Có 9 số có 1 chữ số (1 đến 9) và 9 số có 2 chữ số (11 đến 99). "
                    "Số 111 lớn hơn 100 nên tổng cộng có 9 + 9 = 18 số thỏa mãn."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và xác định số lượng chữ số k của N.",
            "Mỗi độ dài ngắn hơn k (từ 1 đến k - 1 chữ số) có đúng 9 số gồm toàn chữ số giống nhau, nên cộng sẵn 9 * (k - 1).",
            "Với độ dài k, thử từng chữ số d từ 1 đến 9 tạo thành số lặp k lần; nếu số đó <= N thì tăng kết quả thêm 1.",
            "In tổng số lượng tìm được ra màn hình.",
        ],
        "solution": (
            "# Mỗi độ dài < k có đúng 9 số, độ dài k thử 9 chữ số từ 1 đến 9\n"
            "n = int(input())\n"
            "k = len(str(n))\n"
            "dem = 9 * (k - 1)\n"
            "for d in range(1, 10):\n"
            "    so_lap = int(str(d) * k)\n"
            "    if so_lap <= n:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("25", 1),
            ("100", 1),
            ("9999", 1),
            ("55555", 2),
            ("55554", 2),
            ("100000000", 2),
            ("77777777777", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },

    # 15. CS060
    {
        "id": "CS060",
        "title": "Số siêu chẵn nhỏ nhất không nhỏ hơn N",
        "filename": "SIEUCHANKE.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Một đồng hồ đếm bước chân thông minh tại câu lạc bộ thể thao phường Hòa Xuân chỉ "
            "phát nhạc chúc mừng ở những mốc số siêu chẵn, tức là các số nguyên dương mà mọi "
            "chữ số đều là chữ số chẵn (0, 2, 4, 6 hoặc 8). Hiện tại màn hình đồng hồ của bạn "
            "Yến Nhi đang dừng ở con số N rất lớn có thể tới một nghìn tỷ. Yến Nhi muốn tính "
            "ngay mốc số siêu chẵn nhỏ nhất không nhỏ hơn N để biết mình cần bước tới con số nào."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tìm số nguyên dương nhỏ nhất không nhỏ hơn N "
            "mà tất cả các chữ số của nó đều là chữ số chẵn (0, 2, 4, 6, 8)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số siêu chẵn nhỏ nhất lớn hơn hoặc bằng N.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "253",
                "explanation": (
                    "Xét từ trái sang phải, chữ số lẻ đầu tiên của 253 là 5 ở hàng chục. "
                    "Tăng 5 lên thành 6 và đặt chữ số phía sau thành 0 ta được số siêu chẵn 260."
                ),
            },
            {
                "input": "289",
                "explanation": (
                    "Chữ số lẻ đầu tiên là 9 ở hàng đơn vị; khi cộng nhớ sang hàng chục, chữ số 8 vượt quá 8 nên tiếp tục nhớ sang hàng trăm. "
                    "Chữ số 2 ở hàng trăm tăng thêm 2 thành 4 và các chữ số sau thành 0, thu được 400."
                ),
            },
        ],
        "steps": [
            "Đọc N dưới dạng danh sách các chữ số nguyên ds và tìm vị trí pos của chữ số lẻ đầu tiên từ trái sang phải.",
            "Nếu không có chữ số lẻ nào thì bản thân N đã là số siêu chẵn, in ngay N.",
            "Nếu ds[pos] khác 9 thì tăng ds[pos] lên 1 và gán mọi chữ số sau pos bằng 0.",
            "Nếu ds[pos] bằng 9 thì gán từ pos trở về sau bằng 0, rồi lùi sang trái: chữ số chẵn nhỏ hơn 8 đầu tiên cộng thêm 2, các chữ số 8 đổi thành 0; nếu nhớ tràn qua đầu thì thêm chữ số 2 phía trước.",
        ],
        "solution": (
            "# Tìm chữ số lẻ đầu tiên từ trái sang và xử lý nhớ cho trường hợp gặp chữ số 9\n"
            "s = input().strip()\n"
            "ds = []\n"
            "for ch in s:\n"
            "    ds.append(int(ch))\n"
            "m = len(ds)\n"
            "pos = -1\n"
            "for i in range(m):\n"
            "    if ds[i] % 2 == 1:\n"
            "        pos = i\n"
            "        break\n"
            "if pos == -1:\n"
            "    print(s)\n"
            "elif ds[pos] < 9:\n"
            "    ds[pos] += 1\n"
            "    for j in range(pos + 1, m):\n"
            "        ds[j] = 0\n"
            "    kq = ''\n"
            "    for d in ds:\n"
            "        kq += str(d)\n"
            "    print(kq)\n"
            "else:\n"
            "    for j in range(pos, m):\n"
            "        ds[j] = 0\n"
            "    j = pos - 1\n"
            "    while j >= 0 and ds[j] == 8:\n"
            "        ds[j] = 0\n"
            "        j -= 1\n"
            "    if j >= 0:\n"
            "        ds[j] += 2\n"
            "        kq = ''\n"
            "        for d in ds:\n"
            "            kq += str(d)\n"
            "        print(kq)\n"
            "    else:\n"
            "        print('2' + '0' * m)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("9", 1),
            ("89", 1),
            ("253", 1),
            ("289", 1),
            ("8899", 2),
            ("24680", 2),
            ("20889123", 2),
            ("88888888889", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM XAU-KY-TU (7 bài: XK053 - XK059)
    # ------------------------------------------------------------------

    # 16. XK053
    {
        "id": "XK053",
        "title": "Xóa toàn bộ nguyên âm khỏi xâu",
        "filename": "XOANGUYENAM.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong giờ học tiếng Anh tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo "
            "tổ chức trò chơi viết tắt biển hiệu bằng cách lược bỏ tất cả các chữ cái nguyên âm. "
            "Mỗi nhóm nhận một xâu S chỉ gồm các chữ cái Latinh không dấu (cả chữ thường và chữ hoa), "
            "rồi xóa đi mọi chữ cái a, e, i, o, u ở cả dạng thường lẫn dạng in hoa trong khi giữ "
            "nguyên thứ tự các phụ âm còn lại. Bạn Trọng Nghĩa cần lọc thật nhanh xâu phụ âm cho "
            "chiếc biển hiệu của tổ mình."
        ),
        "requirement": (
            "Cho xâu S gồm các chữ cái Latinh không dấu (đảm bảo có ít nhất một phụ âm). "
            "Hãy xóa tất cả các nguyên âm (a, e, i, o, u, A, E, I, O, U) khỏi S và in phần còn lại."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu ký tự S không có dấu cách.",
        "outputDesc": "In ra xâu thu được sau khi xóa toàn bộ các nguyên âm khỏi S.",
        "constraints": "1 <= |S| <= 10^4; S chỉ gồm chữ cái Latinh và có ít nhất 1 phụ âm.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "DaNangCity",
                "explanation": (
                    "Trong xâu DaNangCity có các nguyên âm là a, a và i. "
                    "Khi xóa ba ký tự này và giữ nguyên các phụ âm còn lại ta thu được DNngCty."
                ),
            },
            {
                "input": "TinHocTreA",
                "explanation": (
                    "Các nguyên âm cần bỏ khỏi TinHocTreA gồm i, o, e và A. "
                    "Những phụ âm còn lại theo đúng thứ tự ghép thành TnHcTr."
                ),
            },
        ],
        "steps": [
            "Đọc xâu ký tự S từ bàn phím.",
            "Khai báo tập hợp các nguyên âm gồm cả chữ thường và chữ hoa: 'aeiouAEIOU'.",
            "Duyệt từng ký tự ch trong S; nếu ch không nằm trong tập nguyên âm thì thêm ch vào danh sách kết quả.",
            "Ghép danh sách các phụ âm bằng ''.join(...) rồi in ra màn hình.",
        ],
        "solution": (
            "# Duyệt từng ký tự của S và chỉ giữ lại những ký tự không phải nguyên âm\n"
            "s = input().strip()\n"
            "nguyen_am = 'aeiouAEIOU'\n"
            "kq = []\n"
            "for ch in s:\n"
            "    if ch not in nguyen_am:\n"
            "        kq.append(ch)\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("DaNangCity", 1),
            ("TinHocTreA", 1),
            ("AEIOUbcd", 1),
            ("Python", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "NguHanhSon", "c": 100}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "AeIoUBcDfG", "c": 150}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "aEiOuXyZ", "c": 200}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "SonTraBeach", "c": 150}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "bcdfghjklm", "c": 120}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "HoaVangDanang", "c": 160}]}, 2),
        ],
    },

    # 17. XK054
    {
        "id": "XK054",
        "title": "Đếm số từ đối xứng trong câu",
        "filename": "DEMTUDOIXUNG.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Buổi sinh hoạt câu lạc bộ Báo tường tại phường An Hải mở chuyên mục sưu tầm những "
            "từ đọc xuôi hay đọc ngược đều giống nhau như Madam, level hay radar mà không phân "
            "biệt chữ hoa hay chữ thường. Mỗi học sinh gửi về một câu văn ngắn gồm nhiều từ không "
            "dấu cách nhau bằng khoảng trắng. Bạn Quỳnh Anh phụ trách chấm điểm chuyên mục nên cần "
            "đếm chính xác xem trong câu văn vừa nhận được có tất cả bao nhiêu từ đối xứng."
        ),
        "requirement": (
            "Cho một câu gồm các từ không dấu cách nhau bởi dấu cách. Hãy đếm số lượng từ đối xứng "
            "trong câu, không phân biệt chữ hoa và chữ thường."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa câu văn S gồm các từ cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên không âm là số từ đối xứng có trong câu.",
        "constraints": "1 <= |S| <= 10^5; mỗi từ chỉ gồm chữ cái Latinh không dấu.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "Madam level DaNang radar",
                "explanation": (
                    "Khi đổi về chữ thường ta có madam, level, danang và radar. "
                    "Ba từ madam, level và radar đọc ngược lại vẫn giữ nguyên nên có 3 từ đối xứng."
                ),
            },
            {
                "input": "Anna sees Noon at civic hall",
                "explanation": (
                    "Các từ anna, noon và civic đều đối xứng, trong khi sees cũng đọc xuôi ngược như nhau. "
                    "Tổng cộng có 4 từ đối xứng là Anna, sees, Noon và civic."
                ),
            },
        ],
        "steps": [
            "Đọc cả dòng văn bản và tách thành danh sách các từ bằng phương thức split().",
            "Khởi tạo biến đếm dem = 0.",
            "Duyệt từng từ w trong danh sách, chuyển w về chữ thường rồi so sánh với bản đảo ngược của nó.",
            "Nếu hai xâu bằng nhau thì tăng dem thêm 1; cuối cùng in giá trị dem.",
        ],
        "solution": (
            "# Tách câu thành từng từ và kiểm tra đối xứng không phân biệt hoa thường\n"
            "ds_tu = input().split()\n"
            "dem = 0\n"
            "for tu in ds_tu:\n"
            "    th = tu.lower()\n"
            "    if th == th[::-1]:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "ds_tu = input().split()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("Madam level DaNang radar", 1),
            ("Anna sees Noon at civic hall", 1),
            ("hello world python", 1),
            ("a Bb cCc dEd fG", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "Radar Danang Level AnHai ", "c": 80}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "Civic kayak Rotor abcde ", "c": 100}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "Madam stats refer noon ", "c": 120}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "HocSinh TieuHoc DaNang ", "c": 100}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "Abba Deified Racecar test ", "c": 110}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "x Yy zZz abba xyx mn ", "c": 150}]}, 2),
        ],
    },

    # 18. XK055
    {
        "id": "XK055",
        "title": "Kiểm tra xâu ký tự không giảm",
        "filename": "XAUTANGDAN.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Ở phòng máy tính Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, thầy phụ trách "
            "lập một mật khẩu mẫu dạng xâu chữ cái thường S để luyện kỹ năng so sánh bảng chữ cái. "
            "Một xâu được xem là sắp theo trật tự không giảm nếu mọi chữ cái đứng trước luôn nhỏ hơn "
            "hoặc bằng chữ cái đứng ngay sau nó theo thứ tự bảng chữ cái tiếng Anh từ a đến z. "
            "Bạn Minh Khang vừa nhập một xâu mới và muốn kiểm tra xem xâu này có đạt chuẩn không giảm hay không."
        ),
        "requirement": (
            "Cho xâu S chỉ gồm các chữ cái tiếng Anh in thường. Hãy kiểm tra xem S có thứ tự "
            "không giảm từ trái sang phải (tức s[i] <= s[i + 1] với mọi vị trí) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu chữ cái thường S.",
        "outputDesc": "In ra YES nếu các ký tự trong S xếp theo thứ tự không giảm, ngược lại in ra NO.",
        "constraints": "2 <= |S| <= 10^5; S chỉ gồm các chữ cái từ 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abccdfz",
                "explanation": (
                    "So sánh từng cặp ký tự liên tiếp ta có a <= b <= c <= c <= d <= f <= z. "
                    "Mọi cặp đều giữ đúng thứ tự không giảm nên chương trình in YES."
                ),
            },
            {
                "input": "abdc",
                "explanation": (
                    "Ở cặp ký tự thứ ba và thứ tư, chữ d đứng trước chữ c nhưng d > c. "
                    "Do vi phạm điều kiện không giảm nên kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Đọc xâu ký tự S và khởi tạo biến cờ hop_le = True.",
            "Duyệt chỉ số i từ 0 đến len(S) - 2 để so sánh từng cặp ký tự kề nhau S[i] và S[i + 1].",
            "Nếu phát hiện S[i] > S[i + 1] thì gán hop_le = False rồi thoát vòng lặp ngay.",
            "In YES nếu hop_le vẫn đúng, ngược lại in NO.",
        ],
        "solution": (
            "# Duyệt một lượt kiểm tra mọi cặp ký tự liền kề thỏa s[i] <= s[i + 1]\n"
            "s = input().strip()\n"
            "hop_le = True\n"
            "for i in range(len(s) - 1):\n"
            "    if s[i] > s[i + 1]:\n"
            "        hop_le = False\n"
            "        break\n"
            "if hop_le:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abccdfz", 1),
            ("abdc", 1),
            ("zzzzzz", 1),
            ("ba", 1),
            ("a" * 400 + "m" * 400 + "z" * 400, 2),
            ("a" * 500 + "c" * 300 + "b" + "z" * 200, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abc", "c": 400}]}, 2),
            ("".join(chr(97 + i) * 50 for i in range(26)), 2),
            ("".join(chr(97 + i) * 40 for i in range(25)) + "z" * 39 + "a", 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "m", "c": 1500}]}, 2),
        ],
    },

    # 19. XK056
    {
        "id": "XK056",
        "title": "Trộn xen kẽ hai xâu ký tự",
        "filename": "TRONXENKE.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong xưởng thủ công giấy ở phường Liên Chiểu, bạn Thanh Trúc chuẩn bị hai dải băng "
            "chữ A và B để đan thành một dây cờ chào mừng ngày hội đọc sách. Quy tắc đan dây rất "
            "đều đặn: lần lượt lấy một ký tự của xâu A rồi đến một ký tự của xâu B cứ thế xen kẽ "
            "nhau cho đến khi một trong hai xâu hết ký tự. Phần ký tự còn thừa của xâu dài hơn "
            "sẽ được nối nguyên vẹn vào cuối dây cờ."
        ),
        "requirement": (
            "Cho hai xâu ký tự A và B. Hãy trộn xen kẽ lần lượt từng ký tự của A và B, "
            "sau đó nối phần còn dư của xâu dài hơn vào cuối xâu kết quả."
        ),
        "inputDesc": "Gồm hai dòng: dòng 1 chứa xâu A, dòng 2 chứa xâu B (không chứa dấu cách).",
        "outputDesc": "In ra xâu duy nhất thu được sau khi trộn xen kẽ A và B.",
        "constraints": "1 <= |A|, |B| <= 10^5; A và B chỉ gồm chữ cái Latinh.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |A|, |B| <= 200.",
            "Subtest 2 (60%): 1 <= |A|, |B| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abc\n12345",
                "explanation": (
                    "Ba cặp đầu tiên được trộn xen kẽ thành a1, b2 và c3. "
                    "Xâu thứ nhất đã hết nên phần thừa 45 của xâu thứ hai nối vào cuối, cho ra a1b2c345."
                ),
            },
            {
                "input": "Danang\nVN",
                "explanation": (
                    "Hai cặp đầu ghép lần lượt thành DV và aN. "
                    "Bốn ký tự còn lại nang của xâu đầu nối tiếp vào sau tạo thành DVaNnang."
                ),
            },
        ],
        "steps": [
            "Đọc hai xâu A và B từ hai dòng đầu vào.",
            "Tìm độ dài chung nhỏ hơn m = min(len(A), len(B)) và tạo danh sách rỗng kq.",
            "Duyệt chỉ số i từ 0 đến m - 1, lần lượt thêm A[i] rồi B[i] vào danh sách kq.",
            "Nếu A còn dư thì thêm A[m:], nếu B còn dư thì thêm B[m:], cuối cùng ghép thành chuỗi và in ra.",
        ],
        "solution": (
            "# Ghép xen kẽ m = min(len(a), len(b)) cặp ký tự rồi nối phần dư của xâu dài hơn\n"
            "a = input().strip()\n"
            "b = input().strip()\n"
            "m = min(len(a), len(b))\n"
            "kq = []\n"
            "for i in range(m):\n"
            "    kq.append(a[i])\n"
            "    kq.append(b[i])\n"
            "if len(a) > m:\n"
            "    kq.append(a[m:])\n"
            "if len(b) > m:\n"
            "    kq.append(b[m:])\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abc\nxyz", 1),
            ("Danang\nVN", 1),
            ("A\nBCDEF", 1),
            ("HelloWorld\nPy", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abcde", "c": 100}, {"k": "rep", "u": "FGHIJ", "c": 100}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "son", "c": 300}, {"k": "rep", "u": "TRA", "c": 100}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "x", "c": 150}, {"k": "rep", "u": "yz", "c": 400}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "HoaXuan", "c": 120}, {"k": "rep", "u": "CamLe", "c": 120}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "pqrs", "c": 250}, {"k": "rep", "u": "T", "c": 250}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "LienChieu", "c": 150}, {"k": "rep", "u": "HaiChau", "c": 180}]}, 2),
        ],
    },

    # 20. XK057
    {
        "id": "XK057",
        "title": "Tìm từ ngắn nhất và dài nhất đầu tiên",
        "filename": "TUNGANDAI.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Ban biên tập bản tin thiếu nhi ở phường Hải Châu đang tổng hợp những câu khẩu hiệu "
            "bảo vệ môi trường do các chi đội gửi về. Để trình bày cân đối trên hai dòng bảng tin, "
            "bạn Đăng Khoa cần tìm ra hai từ đại diện trong mỗi câu: từ có ít ký tự nhất và từ có "
            "nhiều ký tự nhất. Nếu có nhiều từ cùng độ dài ngắn nhất hoặc cùng độ dài dài nhất, "
            "Đăng Khoa quy ước luôn chọn từ xuất hiện sớm nhất từ trái sang phải."
        ),
        "requirement": (
            "Cho một câu gồm các từ cách nhau bởi dấu cách. Hãy tìm từ ngắn nhất đầu tiên "
            "và từ dài nhất đầu tiên trong câu cùng độ dài tương ứng của mỗi từ."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa câu văn S gồm ít nhất một từ.",
        "outputDesc": (
            "Dòng 1 ghi độ dài và từ ngắn nhất đầu tiên cách nhau một dấu cách. "
            "Dòng 2 ghi độ dài và từ dài nhất đầu tiên cách nhau một dấu cách."
        ),
        "constraints": "1 <= |S| <= 10^5; các từ chỉ gồm chữ cái Latinh không dấu.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "Em yeu thanh pho Da Nang",
                "explanation": (
                    "Các từ có độ dài lần lượt là 2, 3, 5, 3, 2 và 4. "
                    "Từ ngắn nhất đầu tiên là Em (dài 2) và từ dài nhất đầu tiên là thanh (dài 5)."
                ),
            },
            {
                "input": "Hoc sinh tieu hoc cham ngoan",
                "explanation": (
                    "Từ ngắn nhất đầu tiên có độ dài 3 là Hoc, còn từ dài nhất đầu tiên có độ dài 5 là ngoan. "
                    "Do đó dòng 1 in 3 Hoc và dòng 2 in 5 ngoan."
                ),
            },
        ],
        "steps": [
            "Đọc câu văn và tách thành danh sách các từ bằng split().",
            "Gán cả tu_ngan và tu_dai ban đầu đều là từ đầu tiên trong danh sách.",
            "Duyệt các từ tiếp theo: chỉ cập nhật tu_ngan khi len(w) < len(tu_ngan) và chỉ cập nhật tu_dai khi len(w) > len(tu_dai) để giữ từ xuất hiện đầu tiên.",
            "In độ dài kèm từ ngắn nhất ở dòng 1, độ dài kèm từ dài nhất ở dòng 2.",
        ],
        "solution": (
            "# Duyệt danh sách từ bằng so sánh chặt < và > để giữ lại từ xuất hiện đầu tiên\n"
            "ds = input().split()\n"
            "tu_ngan = ds[0]\n"
            "tu_dai = ds[0]\n"
            "for w in ds[1:]:\n"
            "    if len(w) < len(tu_ngan):\n"
            "        tu_ngan = w\n"
            "    if len(w) > len(tu_dai):\n"
            "        tu_dai = w\n"
            "print(len(tu_ngan), tu_ngan)\n"
            "print(len(tu_dai), tu_dai)"
        ),
        "starterCode": (
            "ds = input().split()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("Em yeu thanh pho Da Nang", 1),
            ("Hoc sinh tieu hoc cham ngoan", 1),
            ("Python", 1),
            ("a bb ccc dddd ee f", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "bien xanh cat trang nang vang ", "c": 60}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "ThanhKhe HaiChau SonTra ", "c": 80}]}, 2),
            ("mua " * 100 + "xo " + "mua " * 100 + "truonghocxanh " + "mua " * 100, 2),
            ("ban " * 150 + "a " + "z " + "thieunhidanang " + "motchuoicungdai", 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "hoa sen do dep ", "c": 150}]}, 2),
            ("khoidau " + "trungbinh " * 120 + "cuoicungdaituyetvoi " + "it", 2),
        ],
    },

    # 21. XK058
    {
        "id": "XK058",
        "title": "Đếm cửa sổ độ dài K đủ M chữ cái khác nhau",
        "filename": "CUASOKYTU.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên băng chuyền phân loại đồ chơi ở khu trải nghiệm xã Hòa Vang, từng hộp màu "
            "được mã hóa bằng một chữ cái thường từ a đến z tạo thành một xâu dài S. Để đóng "
            "thành các bộ quà đa dạng màu sắc, mỗi bộ quà là một đoạn gồm đúng K hộp đứng liên "
            "tiếp nhau và phải chứa ít nhất M loại chữ cái khác nhau. Bạn Tường Vy muốn áp dụng "
            "kỹ thuật cửa sổ trượt để đếm thật nhanh xem có bao nhiêu đoạn liên tiếp độ dài K đạt yêu cầu."
        ),
        "requirement": (
            "Cho xâu chữ cái thường S và hai số nguyên dương K, M. Hãy đếm số đoạn con liên tiếp "
            "có độ dài đúng bằng K của S chứa ít nhất M loại chữ cái khác nhau."
        ),
        "inputDesc": (
            "Dòng 1 chứa xâu chữ cái thường S. "
            "Dòng 2 chứa hai số nguyên dương K và M cách nhau một dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là số đoạn con liên tiếp độ dài K thỏa mãn.",
        "constraints": "1 <= K <= |S| <= 10^5; 1 <= M <= 26; S chỉ gồm chữ cái từ 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= |S| <= 300; 1 <= M <= 26.",
            "Subtest 2 (60%): 1 <= K <= |S| <= 10^5; 1 <= M <= 26.",
        ],
        "examples": [
            {
                "input": "abacaba\n3 3",
                "explanation": (
                    "Các đoạn liên tiếp độ dài 3 là aba, bac, aca, cab và aba. "
                    "Trong đó chỉ có hai đoạn bac và cab chứa đủ 3 loại chữ cái khác nhau nên đáp án là 2."
                ),
            },
            {
                "input": "aabbcde\n4 3",
                "explanation": (
                    "Bốn đoạn dài 4 lần lượt là aabb (2 loại), abbc (3 loại), bbcd (3 loại) và bcde (4 loại). "
                    "Có 3 đoạn chứa ít nhất 3 loại chữ cái nên kết quả bằng 3."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S ở dòng 1 và hai số K, M ở dòng 2.",
            "Tạo mảng tần suất dem gồm 26 phần tử ứng với 'a'..'z' và biến khac lưu số loại chữ cái hiện có trong cửa sổ.",
            "Duyệt chỉ số i từ 0 đến len(S) - 1: thêm S[i] vào cửa sổ (tăng khac nếu tần suất từ 0 lên 1); khi i >= K thì bỏ S[i - K] ra khỏi cửa sổ (giảm khac nếu tần suất về 0).",
            "Tại mỗi vị trí i >= K - 1, nếu khac >= M thì tăng biến kết quả lên 1; cuối cùng in kết quả.",
        ],
        "solution": (
            "# Dùng cửa sổ trượt độ dài K kết hợp mảng đếm 26 chữ cái trong O(|S|)\n"
            "s = input().strip()\n"
            "k, m = map(int, input().split())\n"
            "dem = [0] * 26\n"
            "khac = 0\n"
            "ans = 0\n"
            "for i in range(len(s)):\n"
            "    vao = ord(s[i]) - 97\n"
            "    if dem[vao] == 0:\n"
            "        khac += 1\n"
            "    dem[vao] += 1\n"
            "    if i >= k:\n"
            "        ra = ord(s[i - k]) - 97\n"
            "        dem[ra] -= 1\n"
            "        if dem[ra] == 0:\n"
            "            khac -= 1\n"
            "    if i >= k - 1 and khac >= m:\n"
            "        ans += 1\n"
            "print(ans)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "k, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("abacaba\n3 3", 1),
            ("aabbcde\n4 3", 1),
            ("aaaaaaa\n3 2", 1),
            ("abcdefg\n1 1", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abcdeabcda", "c": 150}, "5 5"]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "aabbccddeeff", "c": 120}, "6 4"]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abcdefghij", "c": 200}, "10 10"]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "zyxwvutsrqponmlkjihgfedcba", "c": 60}, "26 26"]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abacabadabacaba", "c": 100}, "7 4"]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "mnopqrrqponm", "c": 150}, "8 6"]}, 2),
        ],
    },

    # 22. XK059
    {
        "id": "XK059",
        "title": "Sắp xếp ký tự theo tần suất giảm dần",
        "filename": "XEPTANSUATKT.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong xưởng in nhãn vở ở phường Thanh Khê, hệ thống sắp chữ tự động cần gom tất cả "
            "các chữ cái của một xâu S lại theo mức độ xuất hiện để tiết kiệm thời gian thay khuôn. "
            "Chữ cái nào xuất hiện nhiều lần hơn sẽ được xếp lên trước với đầy đủ số lần lặp của nó; "
            "nếu hai chữ cái có cùng số lần xuất hiện thì chữ cái nhỏ hơn theo thứ tự bảng chữ cái "
            "sẽ đứng trước. Bạn Việt Hoàng cần viết quy trình đếm tần suất rồi dựng lại toàn bộ xâu mới."
        ),
        "requirement": (
            "Cho xâu S gồm các chữ cái tiếng Anh in thường. Hãy sắp xếp lại toàn bộ ký tự của S "
            "theo tần suất xuất hiện giảm dần, nếu cùng tần suất thì chữ cái nhỏ hơn theo bảng chữ cái đứng trước."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu chữ cái thường S.",
        "outputDesc": "In ra xâu ký tự đã được sắp xếp lại theo đúng quy tắc.",
        "constraints": "1 <= |S| <= 10^5; S chỉ gồm các chữ cái từ 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 300.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "tree",
                "explanation": (
                    "Trong xâu tree, chữ e xuất hiện 2 lần, còn r và t mỗi chữ xuất hiện 1 lần. "
                    "Xếp e trước rồi đến r và t theo thứ tự chữ cái ta thu được eert."
                ),
            },
            {
                "input": "banana",
                "explanation": (
                    "Chữ a xuất hiện 3 lần, chữ n xuất hiện 2 lần và chữ b xuất hiện 1 lần. "
                    "Ghép các nhóm ký tự theo tần suất giảm dần cho ra aaannb."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và đếm số lần xuất hiện của 26 chữ cái 'a'..'z' vào mảng dem.",
            "Tạo danh sách các cặp (-dem[i], i) cho những chữ cái có dem[i] > 0.",
            "Sắp xếp danh sách cặp tăng dần: nhờ dấu âm, tần suất lớn hơn đứng trước, cùng tần suất thì chỉ số chữ cái nhỏ hơn đứng trước.",
            "Duyệt danh sách đã sắp xếp, lặp lại từng chữ cái đúng số lần xuất hiện rồi ghép thành xâu kết quả.",
        ],
        "solution": (
            "# Đếm tần suất 26 chữ cái rồi sắp xếp các cặp (-tần_suất, mã_chữ)\n"
            "s = input().strip()\n"
            "dem = [0] * 26\n"
            "for ch in s:\n"
            "    dem[ord(ch) - 97] += 1\n"
            "ds = []\n"
            "for i in range(26):\n"
            "    if dem[i] > 0:\n"
            "        ds.append((-dem[i], i))\n"
            "ds.sort()\n"
            "kq = []\n"
            "for am_sl, idx in ds:\n"
            "    kq.append(chr(97 + idx) * (-am_sl))\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("tree", 1),
            ("banana", 1),
            ("dcba", 1),
            ("ccaaabbb", 1),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "danangcity", "c": 120}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "zyxwvutsrqponmlkjihgfedcba", "c": 50}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "abbcccddddeeeee", "c": 100}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "hoavanghoatienbana", "c": 80}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "zzzaaayyybbb", "c": 110}]}, 2),
            ({"gen": "lines", "lines": [{"k": "rep", "u": "qwertyyuiopasdfghjklzxcvbnm", "c": 60}]}, 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM DANH-SACH (7 bài: DL053 - DL059)
    # ------------------------------------------------------------------

    # 23. DL053
    {
        "id": "DL053",
        "title": "Tổng phần tử ở các vị trí nguyên tố",
        "filename": "TONGVITRINT.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Dọc theo khu vườn thực nghiệm của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, các lớp "
            "đặt N chậu rau thủy canh thẳng hàng và đánh số vị trí từ 1 đến N. Sau một tuần theo "
            "dõi, bạn Ngọc Diệp ghi lại sản lượng thu hoạch (tính bằng gam) của từng chậu thành "
            "một dãy số nguyên dương. Cô phụ trách muốn tính riêng tổng sản lượng của những chậu "
            "đứng ở các vị trí mang số nguyên tố như vị trí 2, 3, 5, 7 để lập bảng so sánh mẫu."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N (đánh số vị trí từ 1). "
            "Hãy tính tổng các phần tử đứng ở những vị trí i là số nguyên tố."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra một số nguyên dương là tổng các phần tử ở vị trí nguyên tố.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "6\n10 5 8 4 7 9",
                "explanation": (
                    "Trong các vị trí từ 1 đến 6, những vị trí nguyên tố là 2, 3 và 5. "
                    "Các phần tử tương ứng tại ba vị trí này là 5, 8 và 7 nên tổng bằng 5 + 8 + 7 = 20."
                ),
            },
            {
                "input": "7\n3 4 1 6 2 8 9",
                "explanation": (
                    "Các vị trí nguyên tố từ 1 đến 7 gồm 2, 3, 5 và 7 mang giá trị 4, 1, 2 và 9. "
                    "Cộng bốn số này lại ta được 4 + 1 + 2 + 9 = 16."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng N và danh sách N phần tử a.",
            "Lập mảng đánh dấu số nguyên tố la_nt độ dài N + 1 bằng sàng Eratosthenes đơn giản.",
            "Duyệt vị trí i từ 2 đến N: nếu la_nt[i] là True thì cộng a[i - 1] vào tổng.",
            "In tổng thu được ra màn hình.",
        ],
        "solution": (
            "# Dùng sàng Eratosthenes đánh dấu các vị trí nguyên tố 1..N rồi cộng phần tử tương ứng\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "la_nt = [True] * (n + 1)\n"
            "la_nt[0] = False\n"
            "la_nt[1] = False\n"
            "p = 2\n"
            "while p * p <= n:\n"
            "    if la_nt[p]:\n"
            "        for j in range(p * p, n + 1, p):\n"
            "            la_nt[j] = False\n"
            "    p += 1\n"
            "tong = 0\n"
            "for i in range(2, n + 1):\n"
            "    if la_nt[i]:\n"
            "        tong += a[i - 1]\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n10 5 8 4 7 9", 1),
            ("7\n3 4 1 6 2 8 9", 1),
            ("2\n100 250", 1),
            ("10\n1 2 3 4 5 6 7 8 9 10", 1),
            ({"gen": "lines", "lines": ["500", {"k": "arith", "n": 500, "s": 10, "d": 5}]}, 2),
            ({"gen": "lines", "lines": ["1000", {"k": "cyc_num", "n": 1000, "p": [12, 34, 56, 78, 90, 11]}]}, 2),
            ({"gen": "lines", "lines": ["1500", {"k": "mod", "n": 1500, "b": 7, "d": 97, "m": 10000, "o": 1}]}, 2),
            ({"gen": "lines", "lines": ["2000", {"k": "arith", "n": 2000, "s": 10000, "d": 0}]}, 2),
            ({"gen": "lines", "lines": ["1200", {"k": "mod", "n": 1200, "b": 3, "d": 251, "m": 9973, "o": 1}]}, 2),
            ({"gen": "lines", "lines": ["2000", {"k": "cyc_num", "n": 2000, "p": [9999, 1, 8888, 2, 7777]}]}, 2),
        ],
    },

    # 24. DL054
    {
        "id": "DL054",
        "title": "Vị trí xuất hiện đầu tiên và cuối cùng",
        "filename": "VITRIDAU_CUOI.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại hội khỏe Phù Đổng phường Sơn Trà, ban trọng tài ghi lại mã số vận động viên "
            "hoàn thành từng lượt chạy tiếp sức vào một danh sách dài gồm N mục đánh số từ 1 đến N. "
            "Một vận động viên có thể tham gia nhiều lượt chạy khác nhau trong buổi thi đấu. "
            "Bạn Quốc Bảo phụ trách thống kê cho vận động viên mang mã số X nên cần tìm nhanh "
            "số thứ tự lượt chạy đầu tiên và lượt chạy cuối cùng mà mã X xuất hiện trong bảng ghi."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương và một số X (đảm bảo X xuất hiện ít nhất một lần). "
            "Hãy tìm vị trí xuất hiện đầu tiên và vị trí xuất hiện cuối cùng của X theo chỉ số từ 1 đến N."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và X cách nhau dấu cách. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên dương cách nhau dấu cách là vị trí đầu tiên và cuối cùng của X.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i, X <= 10^6; X luôn có mặt trong dãy.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i, X <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i, X <= 10^6.",
        ],
        "examples": [
            {
                "input": "7 5\n2 5 8 5 3 5 9",
                "explanation": (
                    "Số 5 xuất hiện tại các vị trí 2, 4 và 6 trong dãy bảy phần tử. "
                    "Vị trí đầu tiên là 2 và vị trí cuối cùng là 6 nên in ra 2 6."
                ),
            },
            {
                "input": "5 12\n4 7 12 9 3",
                "explanation": (
                    "Giá trị 12 chỉ xuất hiện đúng một lần tại vị trí thứ 3. "
                    "Do đó cả vị trí đầu tiên lẫn cuối cùng đều bằng 3, hiển thị 3 3."
                ),
            },
        ],
        "steps": [
            "Đọc N, X ở dòng 1 và danh sách N số nguyên a ở dòng 2.",
            "Khởi tạo hai biến dau = 0 và cuoi = 0.",
            "Duyệt chỉ số i từ 0 đến N - 1: mỗi khi a[i] == X, nếu dau == 0 thì gán dau = i + 1, đồng thời luôn cập nhật cuoi = i + 1.",
            "In ra dau và cuoi cách nhau một dấu cách.",
        ],
        "solution": (
            "# Duyệt một lượt từ đầu đến cuối để ghi nhận vị trí 1-based đầu tiên và cuối cùng của X\n"
            "n, x = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "dau = 0\n"
            "cuoi = 0\n"
            "for i in range(n):\n"
            "    if a[i] == x:\n"
            "        if dau == 0:\n"
            "            dau = i + 1\n"
            "        cuoi = i + 1\n"
            "print(dau, cuoi)"
        ),
        "starterCode": (
            "n, x = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7 5\n2 5 8 5 3 5 9", 1),
            ("5 12\n4 7 12 9 3", 1),
            ("1 999\n999", 1),
            ("6 10\n10 10 10 10 10 10", 1),
            ({"gen": "lines", "lines": ["500 50", {"k": "cyc_num", "n": 500, "p": [10, 20, 50, 30, 40]}]}, 2),
            ({"gen": "lines", "lines": ["1000 1000", {"k": "arith", "n": 1000, "s": 1, "d": 1}]}, 2),
            ({"gen": "lines", "lines": ["1200 777", {"k": "mod", "n": 1200, "b": 776, "d": 1, "m": 800, "o": 1}]}, 2),
            ({"gen": "lines", "lines": ["1500 999999", {"k": "cyc_num", "n": 1500, "p": [1, 2, 3, 999999, 5, 6, 7]}]}, 2),
            ({"gen": "lines", "lines": ["2000 1", {"k": "arith", "n": 2000, "s": 1, "d": 0}]}, 2),
            ({"gen": "lines", "lines": ["1800 42", {"k": "mod", "n": 1800, "b": 41, "d": 3, "m": 500, "o": 1}]}, 2),
        ],
    },

    # 25. DL055
    {
        "id": "DL055",
        "title": "Kiểm tra dãy số nguyên liên tiếp sau sắp xếp",
        "filename": "DAYLIENTIEP.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sau giờ ngoại khóa tại thư viện phường Ngũ Hành Sơn, bạn Hà Linh thu gom N tấm thẻ "
            "đánh số bị xáo trộn rơi ra từ một bộ trò chơi ghép chuỗi. Một bộ thẻ đầy đủ nguyên vẹn "
            "khi xếp theo thứ tự tăng dần phải tạo thành một dãy các số nguyên liên tiếp, tức hai thẻ "
            "đứng kề nhau luôn hơn kém nhau đúng 1 đơn vị và không có số nào bị trùng hay bị khuyết. "
            "Hà Linh cần kiểm tra nhanh xem chồng thẻ vừa nhặt có tạo thành bộ liên tiếp hay không."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương. Hãy kiểm tra xem sau khi sắp xếp tăng dần, "
            "các phần tử có tạo thành một dãy số nguyên liên tiếp hơn kém nhau đúng 1 đơn vị hay không."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra YES nếu dãy tạo thành các số nguyên liên tiếp, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n8 5 7 4 6",
                "explanation": (
                    "Sắp xếp dãy số theo thứ tự tăng dần ta nhận được 4, 5, 6, 7, 8. "
                    "Mỗi phần tử đứng sau đều lớn hơn phần tử đứng trước đúng 1 đơn vị nên in YES."
                ),
            },
            {
                "input": "4\n3 5 4 4",
                "explanation": (
                    "Sau khi sắp xếp tăng dần dãy trở thành 3, 4, 4, 5. "
                    "Vì hai số 4 đứng kề nhau có hiệu bằng 0 khác 1 nên câu trả lời là NO."
                ),
            },
        ],
        "steps": [
            "Đọc N và danh sách N số nguyên a.",
            "Sắp xếp danh sách a theo thứ tự tăng dần bằng a.sort().",
            "Duyệt chỉ số i từ 0 đến N - 2 và kiểm tra điều kiện a[i + 1] - a[i] == 1.",
            "Nếu mọi cặp liền kề đều chênh lệch đúng 1 thì in YES, nếu có bất kỳ cặp nào sai thì in NO.",
        ],
        "solution": (
            "# Sắp xếp tăng dần dãy số rồi kiểm tra mọi cặp kề nhau cách nhau đúng 1 đơn vị\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "dung = True\n"
            "for i in range(n - 1):\n"
            "    if a[i + 1] - a[i] != 1:\n"
            "        dung = False\n"
            "        break\n"
            "if dung:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n8 5 7 4 6", 1),
            ("4\n3 5 4 4", 1),
            ("2\n100 101", 1),
            ("5\n10 12 11 14 13", 1),
            ({"gen": "lines", "lines": ["1000", {"k": "mod", "n": 1000, "b": 0, "d": 37, "m": 1000, "o": 50001}]}, 2),
            ({"gen": "lines", "lines": ["1000", {"k": "arith", "n": 1000, "s": 999999, "d": -1}]}, 2),
            ({"gen": "lines", "lines": ["1000", {"k": "arith", "n": 1000, "s": 100, "d": 2}]}, 2),
            ({"gen": "lines", "lines": ["1200", {"k": "mod", "n": 1200, "b": 0, "d": 7, "m": 1200, "o": 200000}]}, 2),
            ({"gen": "lines", "lines": ["1200", {"k": "mod", "n": 1200, "b": 0, "d": 6, "m": 1200, "o": 200000}]}, 2),
            ({"gen": "lines", "lines": ["2000", {"k": "mod", "n": 2000, "b": 13, "d": 997, "m": 2000, "o": 1}]}, 2),
        ],
    },

    # 26. DL056
    {
        "id": "DL056",
        "title": "Nén dãy số theo từng đoạn giống nhau",
        "filename": "NENDAYSO.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Ở phòng quan trắc thời tiết học đường tại xã Bà Nà, thiết bị cảm biến ghi lại mã "
            "cường độ gió liên tiếp trong N phút thành một dãy số. Vì nhiều phút liền kề thường "
            "có cùng một giá trị, bạn Chí Thiện muốn nén dãy số lại cho gọn theo phương pháp "
            "đếm độ dài đoạn liên tiếp giống nhau: mỗi đoạn gồm các phần tử bằng nhau đứng cạnh "
            "nhau chỉ cần ghi một dòng gồm giá trị của đoạn và số lần xuất hiện liên tiếp của nó."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương. Hãy nén dãy số theo từng đoạn liên tiếp giống nhau "
            "(Run-Length Encoding), in mỗi đoạn trên một dòng gồm giá trị và độ dài đoạn."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": (
            "Gồm nhiều dòng, mỗi dòng ghi hai số nguyên dương cách nhau một dấu cách lần lượt là "
            "giá trị của đoạn và số lần lặp liên tiếp của giá trị đó theo đúng thứ tự xuất hiện."
        ),
        "constraints": "2 <= N <= 10^4; 1 <= a_i <= 10^6; dãy luôn có ít nhất 2 đoạn liên tiếp khác nhau.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^4; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "8\n4 4 4 2 2 9 4 4",
                "explanation": (
                    "Dãy tách thành bốn đoạn liên tiếp: ba số 4, hai số 2, một số 9 và cuối cùng hai số 4. "
                    "Mỗi đoạn in thành một dòng tương ứng: 4 3, 2 2, 9 1 và 4 2."
                ),
            },
            {
                "input": "6\n7 7 5 5 5 1",
                "explanation": (
                    "Đầu tiên có hai số 7 liền nhau, tiếp theo là ba số 5 liền nhau và cuối cùng là một số 1. "
                    "Ba dòng cần in lần lượt là 7 2, 5 3 và 1 1."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng N và dãy N phần tử a.",
            "Khởi tạo giá trị đoạn hiện tại cur = a[0], độ dài đoạn cnt = 1 và danh sách dòng kết quả out.",
            "Duyệt các phần tử từ vị trí 1 đến N - 1: nếu a[i] == cur thì tăng cnt thêm 1; ngược lại lưu cặp (cur, cnt) vào out rồi bắt đầu đoạn mới với cur = a[i] và cnt = 1.",
            "Sau vòng lặp, lưu nốt đoạn cuối (cur, cnt) vào out và in tất cả các dòng kết quả.",
        ],
        "solution": (
            "# Duyệt một lượt dãy số để gom từng đoạn phần tử liên tiếp bằng nhau\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "cur = a[0]\n"
            "cnt = 1\n"
            "out = []\n"
            "for i in range(1, n):\n"
            "    if a[i] == cur:\n"
            "        cnt += 1\n"
            "    else:\n"
            "        out.append(str(cur) + ' ' + str(cnt))\n"
            "        cur = a[i]\n"
            "        cnt = 1\n"
            "out.append(str(cur) + ' ' + str(cnt))\n"
            "print('\\n'.join(out))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8\n4 4 4 2 2 9 4 4", 1),
            ("6\n7 7 5 5 5 1", 1),
            ("2\n10 20", 1),
            ("10\n5 5 5 5 8 8 8 5 5 9", 1),
            ("500\n" + ("12 " * 120 + "45 " * 130 + "12 " * 125 + "99 " * 125).strip(), 2),
            ("800\n" + ("100000 " * 200 + "200000 " * 150 + "300000 " * 250 + "100000 " * 200).strip(), 2),
            ("1000\n" + (("7 " * 50 + "8 " * 50) * 10).strip(), 2),
            ("1200\n" + ("1 " * 1 + "2 " * 599 + "3 " * 599 + "1").strip(), 2),
            ("1500\n" + ("500 " * 300 + "600 " * 300 + "700 " * 300 + "800 " * 300 + "900 " * 300).strip(), 2),
            ("2000\n" + (("999999 " * 80 + "111111 " * 120) * 10).strip(), 2),
        ],
    },

    # 27. DL057
    {
        "id": "DL057",
        "title": "Đếm phần tử xuất hiện đúng một lần",
        "filename": "DEMDUYNHAT.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong ngày hội đổi sách cũ tại phường An Hải, mỗi bạn mang sách đến góp sẽ được "
            "nhập mã số thể loại vào máy tính của bàn tiếp nhận, tạo thành một danh sách gồm N "
            "mã số nguyên dương. Để trưng bày riêng góc sách hiếm, bạn Lan Chi muốn biết có bao "
            "nhiêu mã số chỉ xuất hiện đúng một lần duy nhất trong toàn bộ danh sách. Vì số lượng "
            "sách rất lớn, Lan Chi cần dùng bảng đếm tần suất để tính kết quả trong một lượt duyệt."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương. Hãy đếm số lượng phần tử xuất hiện đúng 1 lần duy nhất trong dãy."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là số phần tử có tần suất bằng 1.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "7\n4 7 2 4 9 2 5",
                "explanation": (
                    "Tần suất các giá trị là 4 (2 lần), 2 (2 lần), còn 7, 9 và 5 đều chỉ xuất hiện 1 lần. "
                    "Như vậy có 3 phần tử xuất hiện đúng một lần duy nhất."
                ),
            },
            {
                "input": "5\n10 20 10 30 20",
                "explanation": (
                    "Cả 10 và 20 đều lặp lại hai lần trong dãy. "
                    "Chỉ duy nhất số 30 xuất hiện 1 lần nên kết quả là 1."
                ),
            },
        ],
        "steps": [
            "Đọc số N và dãy N phần tử a.",
            "Khởi tạo từ điển rỗng dem để đếm số lần xuất hiện của từng giá trị trong a.",
            "Duyệt từng phần tử x của a và cập nhật dem[x] = dem.get(x, 0) + 1.",
            "Đếm xem có bao nhiêu khóa trong từ điển dem có giá trị đúng bằng 1 rồi in kết quả.",
        ],
        "solution": (
            "# Dùng từ điển đếm tần suất từng giá trị trong O(N) rồi đếm các giá trị có tần suất bằng 1\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = {}\n"
            "for x in a:\n"
            "    dem[x] = dem.get(x, 0) + 1\n"
            "kq = 0\n"
            "for sl in dem.values():\n"
            "    if sl == 1:\n"
            "        kq += 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7\n4 7 2 4 9 2 5", 1),
            ("5\n10 20 10 30 20", 1),
            ("1\n42", 1),
            ("6\n8 8 9 9 7 7", 1),
            ({"gen": "lines", "lines": ["500", {"k": "arith", "n": 500, "s": 100, "d": 3}]}, 2),
            ({"gen": "lines", "lines": ["1000", {"k": "cyc_num", "n": 1000, "p": [1, 2, 3, 4, 5]}]}, 2),
            ({"gen": "lines", "lines": ["1200", {"k": "mod", "n": 1200, "b": 0, "d": 1, "m": 1000, "o": 1}]}, 2),
            ({"gen": "lines", "lines": ["1500", {"k": "mod", "n": 1500, "b": 5, "d": 13, "m": 1000, "o": 500000}]}, 2),
            ({"gen": "lines", "lines": ["2000", {"k": "mod", "n": 2000, "b": 1, "d": 7, "m": 1800, "o": 10}]}, 2),
            ({"gen": "lcg", "n": 1500, "lo": 1, "hi": 1000, "seed": 2026, "head": "1500\n"}, 2),
        ],
    },

    # 28. DL058
    {
        "id": "DL058",
        "title": "Đoạn con ngắn nhất chứa cả giá trị nhỏ nhất và lớn nhất",
        "filename": "DOANCHUAMINMAX.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trạm quan trắc mực nước cầu Rồng ở phường Hải Châu ghi nhận N số đo mực nước liên "
            "tiếp trong tháng thành một dãy số nguyên dương có giá trị lên tới một tỷ đơn vị. "
            "Các kỹ sư muốn trích ra một khoảng thời gian liên tiếp ngắn nhất sao cho bên trong "
            "khoảng đó có xuất hiện đồng thời cả mức nước thấp nhất lẫn mức nước cao nhất của "
            "cả tháng. Bạn Anh Tú cần tìm độ dài ngắn nhất của đoạn con liên tiếp đạt yêu cầu này."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương. Hãy tìm độ dài nhỏ nhất của một đoạn con liên tiếp "
            "chứa đồng thời cả giá trị nhỏ nhất và giá trị lớn nhất của toàn bộ dãy."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra một số nguyên dương là độ dài đoạn con liên tiếp ngắn nhất thỏa mãn.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "7\n5 1 4 9 3 1 9",
                "explanation": (
                    "Giá trị nhỏ nhất của dãy là 1 và lớn nhất là 9. "
                    "Đoạn gồm hai phần tử cuối cùng (1, 9) chứa cả hai giá trị này với độ dài ngắn nhất bằng 2."
                ),
            },
            {
                "input": "6\n8 2 5 4 9 3",
                "explanation": (
                    "Giá trị nhỏ nhất là 2 ở vị trí 2 và giá trị lớn nhất là 9 ở vị trí 5. "
                    "Đoạn liên tiếp ngắn nhất chứa cả hai là (2, 5, 4, 9) có độ dài 4."
                ),
            },
        ],
        "steps": [
            "Đọc N và dãy N phần tử a, sau đó tìm giá trị nhỏ nhất mn = min(a) và lớn nhất mx = max(a).",
            "Khởi tạo vị trí gần nhất của giá trị nhỏ nhất pos_min = -1, giá trị lớn nhất pos_max = -1 và đáp án ans = N.",
            "Duyệt chỉ số i từ 0 đến N - 1: nếu a[i] == mn thì cập nhật pos_min = i và nếu đã có pos_max thì cập nhật ans với pos_min - pos_max + 1.",
            "Tương tự, nếu a[i] == mx thì cập nhật pos_max = i và nếu đã có pos_min thì cập nhật ans với pos_max - pos_min + 1; cuối cùng in ans.",
        ],
        "solution": (
            "# Duyệt một lượt O(N) lưu vị trí gần nhất của min và max để cập nhật khoảng cách ngắn nhất\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "mn = min(a)\n"
            "mx = max(a)\n"
            "pos_min = -1\n"
            "pos_max = -1\n"
            "ans = n\n"
            "for i in range(n):\n"
            "    if a[i] == mn:\n"
            "        pos_min = i\n"
            "        if pos_max != -1:\n"
            "            d = pos_min - pos_max + 1\n"
            "            if d < ans:\n"
            "                ans = d\n"
            "    if a[i] == mx:\n"
            "        pos_max = i\n"
            "        if pos_min != -1:\n"
            "            d = pos_max - pos_min + 1\n"
            "            if d < ans:\n"
            "                ans = d\n"
            "print(ans)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7\n5 1 4 9 3 1 9", 1),
            ("6\n8 2 5 4 9 3", 1),
            ("4\n7 7 7 7", 1),
            ("5\n10 5 5 5 1", 1),
            ({"gen": "lines", "lines": ["1000", {"k": "arith", "n": 1000, "s": 1000000, "d": 100000}]}, 2),
            ({"gen": "lines", "lines": ["1500", {"k": "cyc_num", "n": 1500, "p": [500000000, 10, 400000000, 999999999, 300000000]}]}, 2),
            ({"gen": "lines", "lines": ["2000", {"k": "mod", "n": 2000, "b": 0, "d": 37, "m": 500, "o": 100000000}]}, 2),
            ({"gen": "lines", "lines": ["1200", {"k": "cyc_num", "n": 1200, "p": [1, 500000000, 500000000, 500000000, 500000000, 1000000000]}]}, 2),
            ({"gen": "lines", "lines": ["1800", {"k": "arith", "n": 1800, "s": 900000000, "d": 0}]}, 2),
            ({"gen": "lcg", "n": 2000, "lo": 1, "hi": 1000000000, "seed": 777, "head": "2000\n"}, 2),
        ],
    },

    # 29. DL059
    {
        "id": "DL059",
        "title": "Đếm cặp phần tử có hiệu tuyệt đối bằng K",
        "filename": "CAPHIEUBANGK.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong phòng thí nghiệm khoa học trẻ ở phường Cẩm Lệ, cô giáo chuẩn bị N thanh mẫu "
            "vật có độ dài nguyên dương lên tới một tỷ đơn vị để các nhóm học sinh ghép thành "
            "khung thử nghiệm. Một cặp hai thanh mẫu khác vị trí được chọn làm cặp chuẩn nếu "
            "chênh lệch độ dài giữa chúng đúng bằng K đơn vị. Bạn Nhật Minh muốn dùng từ điển "
            "lưu tần suất để đếm thật nhanh tổng số cặp chỉ số thỏa mãn mà không cần dùng hai vòng lặp."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N và số nguyên dương K. "
            "Hãy đếm số cặp chỉ số (i, j) với 1 <= i < j <= N sao cho |a_i - a_j| = K."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và K cách nhau dấu cách. "
            "Dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra một số nguyên không âm là số cặp chỉ số có hiệu tuyệt đối đúng bằng K.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i, K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i, K <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i, K <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 2\n1 5 3 4 2",
                "explanation": (
                    "Các cặp chỉ số có hiệu tuyệt đối bằng 2 gồm (1, 3) ứng với 1 và 3, (2, 3) ứng với 5 và 3, cùng (4, 5) ứng với 4 và 2. "
                    "Tổng cộng có 3 cặp thỏa mãn."
                ),
            },
            {
                "input": "4 3\n2 2 5 5",
                "explanation": (
                    "Mỗi số 2 ở hai vị trí đầu đều ghép được với mỗi số 5 ở hai vị trí sau vì |2 - 5| = 3. "
                    "Do đó có 2 * 2 = 4 cặp chỉ số đạt yêu cầu."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, K ở dòng 1 và dãy N phần tử a ở dòng 2.",
            "Khởi tạo từ điển rỗng dem để đếm số lần xuất hiện của các phần tử đã duyệt trước đó và biến đếm cap = 0.",
            "Duyệt từng phần tử x trong a: cộng thêm dem.get(x - K, 0) + dem.get(x + K, 0) vào cap vì K > 0 nên hai giá trị này luôn phân biệt.",
            "Cập nhật dem[x] = dem.get(x, 0) + 1 rồi sau khi duyệt hết dãy thì in giá trị cap.",
        ],
        "solution": (
            "# Duyệt một lượt O(N) dùng từ điển cộng số phần tử đã gặp bằng x - K hoặc x + K\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "dem = {}\n"
            "cap = 0\n"
            "for x in a:\n"
            "    cap += dem.get(x - k, 0) + dem.get(x + k, 0)\n"
            "    dem[x] = dem.get(x, 0) + 1\n"
            "print(cap)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2\n1 5 3 4 2", 1),
            ("4 3\n2 2 5 5", 1),
            ("5 10\n1 2 3 4 5", 1),
            ("6 4\n10 6 14 10 2 6", 1),
            ({"gen": "lines", "lines": ["1000 100000", {"k": "arith", "n": 1000, "s": 100000, "d": 100000}]}, 2),
            ({"gen": "lines", "lines": ["1200 500000000", {"k": "cyc_num", "n": 1200, "p": [100000000, 600000000]}]}, 2),
            ({"gen": "lines", "lines": ["1500 5", {"k": "mod", "n": 1500, "b": 0, "d": 3, "m": 50, "o": 100000000}]}, 2),
            ({"gen": "lines", "lines": ["2000 1000000", {"k": "cyc_num", "n": 2000, "p": [1000000, 2000000, 3000000, 2000000]}]}, 2),
            ({"gen": "lines", "lines": ["1600 999999999", {"k": "cyc_num", "n": 1600, "p": [1, 1000000000, 500000000]}]}, 2),
            ({"gen": "lcg", "n": 2000, "lo": 1, "hi": 200, "seed": 999, "head": "2000 17\n"}, 2),
        ],
    },
]
