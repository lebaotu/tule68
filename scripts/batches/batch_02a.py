# -*- coding: utf-8 -*-
"""
Đợt 2a: 25 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Thuộc 4 dạng: so-hoc, chu-so, day-so, chu-ky.
"""

PROBLEMS = [
    # 1. SH006
    {
        "id": "SH006",
        "title": "Biển số nguyên tố",
        "filename": "SONGUYENTO.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, câu lạc bộ Toán tuổi thơ Trường Tiểu học Huỳnh Ngọc Huệ tổ chức "
            "trò chơi săn thẻ kho báu tại công viên Biển Đông. Mỗi đội nhận được một "
            "tấm thẻ gỗ khắc sẵn số tự nhiên N từ ban tổ chức. Theo thể lệ, những tấm "
            "thẻ mang số tự nhiên lớn hơn 1 mà chỉ chia hết cho 1 và chính nó sẽ mở "
            "được rương huy hiệu vàng. Bạn Huy lớp 5B vừa nhặt được một tấm thẻ trên "
            "bãi cỏ. Em hãy giúp Huy kiểm tra xem thẻ đó có mở được rương thưởng không."
        ),
        "requirement": (
            "Kiểm tra số tự nhiên N cho trước có phải là số nguyên tố hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số tự nhiên N.",
        "outputDesc": (
            "In ra YES nếu N là số nguyên tố, ngược lại in ra NO."
        ),
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "17",
                "explanation": (
                    "Số 17 lớn hơn 1 và không chia hết cho bất kỳ số tự nhiên nào "
                    "từ 2 đến 16. Hai ước duy nhất của 17 là 1 và 17 nên đây là "
                    "một số nguyên tố. Do đó chương trình in ra YES."
                ),
            },
            {
                "input": "18",
                "explanation": (
                    "Số 18 ngoài 1 và 18 còn chia hết cho 2, 3, 6 và 9. Vì có thêm "
                    "ước khác nên 18 không phải số nguyên tố. Chương trình vì thế "
                    "trả về NO."
                ),
            },
        ],
        "solution": (
            "# Đọc số tự nhiên N từ thẻ gỗ\n"
            "n = int(input())\n"
            "la_nguyen_to = True\n"
            "if n < 2:\n"
            "    la_nguyen_to = False\n"
            "else:\n"
            "    uoc = 2\n"
            "    while uoc * uoc <= n:\n"
            "        if n % uoc == 0:\n"
            "            la_nguyen_to = False\n"
            "            break\n"
            "        uoc = uoc + 1\n"
            "\n"
            "if la_nguyen_to:\n"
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
            ("2", 1),
            ("17", 1),
            ("997", 1),
            ("999983", 2),
            ("1000000", 2),
            ("998001", 2),
            ("104729", 2),
            ("999999", 2),
            ("250000", 2),
        ],
    },

    # 2. SH007
    {
        "id": "SH007",
        "title": "Gộp hộp bánh chia tổ",
        "filename": "GOPHOPBANH.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Nhân dịp liên hoan tổng kết học kỳ tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "hai lớp 4A và 4B góp chung bánh quy để chia cho các đội chơi. Lớp 4A mang "
            "đến A chiếc bánh, còn lớp 4B chuẩn bị thêm B chiếc bánh cùng loại. Cô tổng "
            "phụ trách muốn chia đều toàn bộ số bánh gộp lại cho C đội sao cho mỗi đội "
            "nhận số bánh nguyên nhiều nhất có thể. Ngoài ra, cô cũng muốn biết còn dư "
            "bao nhiêu chiếc và cần mua thêm ít nhất mấy chiếc nữa để chia thật vừa vặn."
        ),
        "requirement": (
            "Tính thương và số dư khi chia tổng A + B cho C, đồng thời tìm số tự nhiên "
            "nhỏ nhất cần cộng thêm vào A + B để được một số chia hết cho C."
        ),
        "inputDesc": (
            "Gồm 3 dòng lần lượt ghi ba số nguyên dương A, B và C."
        ),
        "outputDesc": (
            "In ra 3 số nguyên không âm trên một dòng, cách nhau bởi dấu cách: "
            "thương, số dư và số cần cộng thêm ít nhất."
        ),
        "constraints": "1 <= A, B, C <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^6.",
        ],
        "examples": [
            {
                "input": "14\n11\n6",
                "explanation": (
                    "Gộp số bánh của hai lớp lại ta có 14 + 11 = 25 chiếc bánh. "
                    "Chia 25 cho 6 đội được thương bằng 4 và dư 1 chiếc bánh. "
                    "Để chia vừa hết cho 6 đội thì cần bổ sung thêm 6 - 1 = 5 chiếc "
                    "nên ba số lần lượt là 4, 1 và 5."
                ),
            },
            {
                "input": "12\n18\n5",
                "explanation": (
                    "Tổng số bánh của cả hai lớp bằng 12 + 18 = 30 chiếc. "
                    "Khi chia 30 cho 5 đội thì mỗi đội nhận đúng 6 chiếc và không dư "
                    "chiếc nào. Vì đã chia hết nên không cần mua thêm bánh, ta in 6, 0 và 0."
                ),
            },
        ],
        "solution": (
            "# Đọc số bánh của hai lớp và số đội\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "c = int(input())\n"
            "\n"
            "tong = a + b\n"
            "thuong = tong // c\n"
            "so_du = tong % c\n"
            "if so_du == 0:\n"
            "    can_them = 0\n"
            "else:\n"
            "    can_them = c - so_du\n"
            "\n"
            "print(thuong, so_du, can_them)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "c = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("14\n11\n6", 1),
            ("12\n18\n5", 1),
            ("1\n1\n1", 1),
            ("3\n4\n10", 1),
            ("100000\n250000\n7", 2),
            ("500000\n500000\n1000000", 2),
            ("1000000\n1000000\n999999", 2),
            ("999999\n1\n1000000", 2),
            ("123456\n654321\n1000000", 2),
            ("876543\n234567\n12345", 2),
        ],
    },

    # 3. SH008
    {
        "id": "SH008",
        "title": "Tổng ước thưởng câu lạc bộ",
        "filename": "TONGUOCTHUC.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu tại Cung Thiếu nhi Đà Nẵng, lớp 5C của bạn Linh tham gia "
            "ngày hội Khoa học vui với trò chơi cộng điểm bằng phiếu số. Ban tổ chức "
            "phát cho mỗi nhóm một con số mục tiêu N để tìm các mảnh ghép thưởng. "
            "Mỗi số tự nhiên dương nhỏ hơn N mà N chia hết cho nó được xem là một "
            "mảnh ghép hợp lệ mang giá trị đúng bằng con số đó. Nhóm của Linh cần tính "
            "nhanh tổng giá trị toàn bộ các mảnh ghép hợp lệ để đổi quà lưu niệm."
        ),
        "requirement": (
            "Tính tổng tất cả các ước tự nhiên thực sự (nhỏ hơn N) của số tự nhiên N."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng các ước thực sự của N.",
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Các ước tự nhiên nhỏ hơn 12 của số 12 gồm 1, 2, 3, 4 và 6. "
                    "Cộng tất cả các số này lại ta được 1 + 2 + 3 + 4 + 6 = 16. "
                    "Giá trị cần tìm cho số 12 là 16."
                ),
            },
            {
                "input": "25",
                "explanation": (
                    "Số 25 chỉ có hai ước tự nhiên nhỏ hơn nó là 1 và 5. "
                    "Tổng của hai ước này bằng 1 + 5 = 6. "
                    "Như vậy nhóm của Linh nhận được tổng điểm là 6."
                ),
            },
        ],
        "solution": (
            "# Đọc số mục tiêu N\n"
            "n = int(input())\n"
            "tong = 1\n"
            "d = 2\n"
            "while d * d <= n:\n"
            "    if n % d == 0:\n"
            "        tong = tong + d\n"
            "        uoc_kia = n // d\n"
            "        if uoc_kia != d:\n"
            "            tong = tong + uoc_kia\n"
            "    d = d + 1\n"
            "\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("12", 1),
            ("28", 1),
            ("997", 1),
            ("10000", 2),
            ("720720", 2),
            ("998001", 2),
            ("999983", 2),
            ("500000", 2),
            ("1000000", 2),
        ],
    },

    # 4. SH009
    {
        "id": "SH009",
        "title": "Thừa số nhỏ nhất và lớn nhất",
        "filename": "THUASONT.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành Tin học tại Trường Tiểu học Huỳnh Ngọc Huệ, cô giáo giao "
            "cho bạn Nam một chiếc hộp mật mã ghi số tự nhiên N ở mặt ngoài. Để mở khóa "
            "chiếc hộp này, Nam cần tách N thành tích của các số nguyên tố rồi chọn ra "
            "hai chìa khóa đặc biệt. Chìa khóa thứ nhất mang giá trị của thừa số nguyên "
            "tố nhỏ nhất, còn chìa khóa thứ hai mang giá trị của thừa số nguyên tố lớn "
            "nhất. Em hãy giúp Nam tìm thật chính xác hai số chìa khóa đó."
        ),
        "requirement": (
            "Phân tích số tự nhiên N thành thừa số nguyên tố, tìm thừa số nguyên tố "
            "nhỏ nhất và thừa số nguyên tố lớn nhất của N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "Gồm 2 dòng: dòng đầu tiên in thừa số nguyên tố nhỏ nhất, dòng thứ hai "
            "in thừa số nguyên tố lớn nhất của N."
        ),
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "60",
                "explanation": (
                    "Phân tích số 60 thành thừa số nguyên tố ta có 60 = 2 x 2 x 3 x 5. "
                    "Trong các thừa số nguyên tố 2, 3 và 5 thì số nhỏ nhất là 2 và số lớn "
                    "nhất là 5. Hai dòng được in ra lần lượt là 2 và 5."
                ),
            },
            {
                "input": "35",
                "explanation": (
                    "Số 35 phân tích thành tích hai thừa số nguyên tố là 5 x 7. "
                    "Thừa số nguyên tố nhỏ nhất bằng 5 còn thừa số nguyên tố lớn nhất "
                    "bằng 7. Chương trình in số 5 ở dòng một và số 7 ở dòng hai."
                ),
            },
        ],
        "solution": (
            "# Đọc số N cần phân tích\n"
            "n = int(input())\n"
            "nho_nhat = 0\n"
            "lon_nhat = 0\n"
            "tam = n\n"
            "d = 2\n"
            "while d * d <= tam:\n"
            "    if tam % d == 0:\n"
            "        if nho_nhat == 0:\n"
            "            nho_nhat = d\n"
            "        lon_nhat = d\n"
            "        while tam % d == 0:\n"
            "            tam = tam // d\n"
            "    d = d + 1\n"
            "\n"
            "if tam > 1:\n"
            "    if nho_nhat == 0:\n"
            "        nho_nhat = tam\n"
            "    lon_nhat = tam\n"
            "\n"
            "print(nho_nhat)\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("60", 1),
            ("49", 1),
            ("997", 1),
            ("1024", 2),
            ("999983", 2),
            ("999999", 2),
            ("1000000", 2),
            ("998001", 2),
            ("510510", 2),
        ],
    },

    # 5. SH010
    {
        "id": "SH010",
        "title": "Chữ số không cuối giai thừa",
        "filename": "SO0GIAITHUA.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Ở buổi sinh hoạt đội tuyển Tin học trẻ tại Thư viện Khoa học Tổng hợp "
            "Đà Nẵng, bạn Khánh bắt gặp một câu đố thú vị trên bảng tin toán học. "
            "Người ta nhân liên tiếp tất cả các số tự nhiên từ 1 đến N lại với nhau "
            "tạo thành tích gọi là giai thừa của N. Khi N rất lớn, con số thu được "
            "dài hàng triệu chữ số nhưng phần đuôi có rất nhiều chữ số 0 đứng liền "
            "nhau. Em hãy giúp Khánh đếm xem ở tận cùng bên phải của tích đó có bao "
            "nhiêu chữ số 0."
        ),
        "requirement": (
            "Đếm số lượng chữ số 0 đứng liên tiếp ở tận cùng bên phải của tích "
            "N giai thừa (1 x 2 x 3 x ... x N)."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": (
            "In ra một số nguyên không âm là số chữ số 0 tận cùng của giai thừa N."
        ),
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Tích các số tự nhiên liên tiếp từ 1 đến 10 bằng 3 628 800. "
                    "Quan sát phần đuôi của số 3 628 800 thấy có đúng 2 chữ số 0 "
                    "đứng liên tiếp ở tận cùng bên phải. Do đó đáp số là 2."
                ),
            },
            {
                "input": "25",
                "explanation": (
                    "Từ 1 đến 25 có năm bội của 5 là 5, 10, 15, 20, 25 và riêng "
                    "số 25 đóng góp thêm một thừa số 5 nữa. Tổng cộng có 5 + 1 = 6 "
                    "cặp thừa số tạo ra chữ số 0 ở tận cùng giai thừa của 25. Vì vậy "
                    "đáp số bằng 6."
                ),
            },
        ],
        "solution": (
            "# Đọc N và đếm số thừa số 5 trong N!\n"
            "n = int(input())\n"
            "dem = 0\n"
            "moc = 5\n"
            "while moc <= n:\n"
            "    dem = dem + n // moc\n"
            "    moc = moc * 5\n"
            "\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("4", 1),
            ("25", 1),
            ("100000", 1),
            ("1000000", 2),
            ("1000000000", 2),
            ("125000000000", 2),
            ("1000000000000", 2),
            ("999999999999999", 2),
            ("1000000000000000", 2),
        ],
    },

    # 6. SH011
    {
        "id": "SH011",
        "title": "Tổng các bội số trong đoạn",
        "filename": "TONGBOIK.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dọc theo đường hoa Bạch Đằng bên bờ tây sông Hàn, ban quản lý lắp đặt "
            "N trụ đèn trang trí được đánh số liên tiếp từ 1 đến N. Trong đêm hội "
            "pháo hoa, chỉ những trụ đèn mang số thứ tự chia hết cho K mới được thắp "
            "sáng màu vàng rực rỡ. Để lập bảng thống kê năng lượng, bạn Thảo học sinh "
            "Trường Tiểu học Huỳnh Ngọc Huệ muốn cộng tất cả số thứ tự của những trụ đèn "
            "màu vàng lại với nhau. Vì số trụ đèn có thể rất lớn, em hãy giúp Thảo "
            "tính tổng này thật nhanh nhé."
        ),
        "requirement": (
            "Tính tổng tất cả các số tự nhiên từ 1 đến N mà chia hết cho K."
        ),
        "inputDesc": (
            "Gồm 2 dòng: dòng đầu chứa số nguyên dương N, dòng thứ hai chứa số nguyên "
            "dương K."
        ),
        "outputDesc": (
            "In ra một số nguyên duy nhất là tổng các bội của K trong đoạn từ 1 đến N."
        ),
        "constraints": "1 <= K <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "15\n4",
                "explanation": (
                    "Trong các số từ 1 đến 15, những số chia hết cho 4 gồm 4, 8 và 12. "
                    "Cộng ba số này lại ta được 4 + 8 + 12 = 24. "
                    "Tổng các trụ đèn sáng màu vàng trong ví dụ này bằng 24."
                ),
            },
            {
                "input": "20\n5",
                "explanation": (
                    "Các số chia hết cho 5 nằm từ 1 đến 20 là 5, 10, 15 và 20. "
                    "Thực hiện phép cộng 5 + 10 + 15 + 20 ta thu được 50. "
                    "Đáp số cần in ra là 50."
                ),
            },
        ],
        "solution": (
            "# Đọc giới hạn N và bước chia K\n"
            "n = int(input())\n"
            "k = int(input())\n"
            "so_luong = n // k\n"
            "tong = k * so_luong * (so_luong + 1) // 2\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("15\n4", 1),
            ("100\n7", 1),
            ("100000\n3", 1),
            ("1000000000\n1", 2),
            ("1000000000\n1000000000", 2),
            ("1000000000\n3", 2),
            ("999999999\n7", 2),
            ("500000000\n250000", 2),
            ("1000000000\n999999999", 2),
        ],
    },

    # 7. CS006
    {
        "id": "CS006",
        "title": "Kiểm tra thẻ số đối xứng",
        "filename": "SODOIXUNG.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Cuối tuần qua, lớp 4C Trường Tiểu học Huỳnh Ngọc Huệ đi tham quan Bảo tàng "
            "Đà Nẵng và được phát vé giữ đồ in mã số tự nhiên N. Trên đường về, bạn "
            "Trang phát hiện chiếc vé của mình rất đặc biệt vì đọc các chữ số từ trái "
            "sang phải hay từ phải sang trái đều cho ra đúng một số giống hệt nhau. "
            "Các bạn trong lớp liền thi nhau lấy vé ra kiểm tra xem ai cũng sở hữu "
            "chiếc vé cân đối đẹp mắt như vậy. Em hãy viết chương trình giúp cả lớp "
            "kiểm tra nhanh từng mã số vé."
        ),
        "requirement": (
            "Kiểm tra số tự nhiên N có phải là số đối xứng (đọc xuôi và đọc ngược "
            "giống nhau) hay không."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số đối xứng, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "12321",
                "explanation": (
                    "Khi viết ngược các chữ số của 12321 từ phải sang trái, ta vẫn "
                    "nhận lại đúng số 12321. Hai cách đọc hoàn toàn khớp nhau nên "
                    "đây là số đối xứng. Chương trình in ra YES."
                ),
            },
            {
                "input": "1234",
                "explanation": (
                    "Đọc ngược số 1234 từ phải sang trái sẽ tạo thành 4321, khác với "
                    "số ban đầu là 1234. Vì không giống nhau nên 1234 không phải số "
                    "đối xứng và chương trình in NO."
                ),
            },
        ],
        "solution": (
            "# Đọc chuỗi chữ số của N và so sánh với chuỗi đảo ngược\n"
            "s = input().strip()\n"
            "dao = s[::-1]\n"
            "if s == dao:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("11", 1),
            ("121", 1),
            ("120", 1),
            ("12321", 2),
            ("123321", 2),
            ("1000000", 2),
            ("999999", 2),
            ("456653", 2),
            ("708807", 2),
        ],
    },

    # 8. CS007
    {
        "id": "CS007",
        "title": "Chữ số lớn nhất và nhỏ nhất",
        "filename": "CSLONNHO.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại hội chợ sách thiếu nhi bên bờ cầu Sông Hàn, gian hàng của Trường "
            "Tiểu học Ngô Gia Tự trưng bày một vòng quay trúng thưởng có gắn đồng hồ "
            "số điện tử. Mỗi lượt quay sẽ dừng lại ở một số tự nhiên N gồm ít nhất "
            "hai chữ số. Để nhận phần quà là bộ thước kẻ mới, người chơi phải đọc thật "
            "nhanh chữ số có giá trị lớn nhất và chữ số có giá trị nhỏ nhất xuất hiện "
            "trong số N. Em hãy hỗ trợ bạn Quân hoàn thành thử thách vui nhộn này."
        ),
        "requirement": (
            "Tìm chữ số lớn nhất và chữ số nhỏ nhất xuất hiện trong số tự nhiên N."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": (
            "In ra 2 chữ số trên một dòng, cách nhau bởi dấu cách: chữ số lớn nhất "
            "đứng trước, chữ số nhỏ nhất đứng sau."
        ),
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "5827",
                "explanation": (
                    "Số 5827 được tạo bởi bốn chữ số là 5, 8, 2 và 7. "
                    "Trong bốn chữ số đó, chữ số lớn nhất là 8 và chữ số nhỏ nhất là 2. "
                    "Ta in hai chữ số 8 và 2 trên cùng một dòng."
                ),
            },
            {
                "input": "4091",
                "explanation": (
                    "Các chữ số có mặt trong số 4091 lần lượt là 4, 0, 9 và 1. "
                    "Chữ số đạt giá trị cao nhất là 9, còn chữ số thấp nhất là 0. "
                    "Vì thế chương trình xuất ra 9 và 0."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng chữ số trong N để tìm lớn nhất và nhỏ nhất\n"
            "s = input().strip()\n"
            "lon_nhat = -1\n"
            "nho_nhat = 10\n"
            "for ky_tu in s:\n"
            "    cs = int(ky_tu)\n"
            "    if cs > lon_nhat:\n"
            "        lon_nhat = cs\n"
            "    if cs < nho_nhat:\n"
            "        nho_nhat = cs\n"
            "\n"
            "print(lon_nhat, nho_nhat)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("99", 1),
            ("508", 1),
            ("1000", 1),
            ("5827", 2),
            ("4091", 2),
            ("777777", 2),
            ("1000000", 2),
            ("987654", 2),
            ("234561", 2),
        ],
    },

    # 9. CS008
    {
        "id": "CS008",
        "title": "Đếm số thẻ mang chữ số may mắn",
        "filename": "DEMCHUAD.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi giao lưu câu lạc bộ đọc sách tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "cô thủ thư đánh số thứ tự liên tiếp từ L đến R cho một dãy phiếu mượn "
            "truyện mới in. Bạn Mai rất thích chữ số D nên muốn tìm hiểu xem trong "
            "cả dãy phiếu từ L đến R có bao nhiêu chiếc phiếu chứa chữ số D ít nhất "
            "một lần trong mã số của nó. Nếu một phiếu chứa chữ số D nhiều lần thì "
            "vẫn chỉ được tính là một phiếu. Em hãy giúp Mai đếm thật chính xác nhé."
        ),
        "requirement": (
            "Đếm xem trong đoạn các số tự nhiên từ L đến R có bao nhiêu số chứa "
            "chữ số D ít nhất một lần."
        ),
        "inputDesc": (
            "Gồm 3 dòng lần lượt ghi số nguyên dương L, số nguyên dương R và "
            "chữ số D (từ 0 đến 9)."
        ),
        "outputDesc": (
            "In ra một số nguyên là số lượng các số trong đoạn [L, R] có chứa chữ số D."
        ),
        "constraints": "1 <= L <= R <= 10^5; 0 <= D <= 9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 1 000; 0 <= D <= 9.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^5; 0 <= D <= 9.",
        ],
        "examples": [
            {
                "input": "10\n25\n2",
                "explanation": (
                    "Trong đoạn từ 10 đến 25, những số có xuất hiện chữ số 2 gồm "
                    "12, 20, 21, 22, 23, 24 và 25. Riêng số 22 có hai chữ số 2 nhưng "
                    "chỉ được đếm một lần. Tổng cộng có 7 số thỏa mãn."
                ),
            },
            {
                "input": "1\n30\n0",
                "explanation": (
                    "Xét các số tự nhiên từ 1 đến 30, chỉ có ba số tròn chục là "
                    "10, 20 và 30 mang chữ số 0. Những số còn lại không hề có chữ số 0 "
                    "trong cách viết của chúng. Đáp số thu được là 3."
                ),
            },
        ],
        "solution": (
            "# Đọc đoạn [L, R] và chữ số cần tìm D\n"
            "l = int(input())\n"
            "r = int(input())\n"
            "d = input().strip()\n"
            "\n"
            "dem = 0\n"
            "for so in range(l, r + 1):\n"
            "    if d in str(so):\n"
            "        dem = dem + 1\n"
            "\n"
            "print(dem)"
        ),
        "starterCode": (
            "l = int(input())\n"
            "r = int(input())\n"
            "d = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n9\n0", 1),
            ("10\n25\n2", 1),
            ("7\n7\n7", 1),
            ("100\n999\n5", 1),
            ("1\n10000\n9", 2),
            ("1\n100000\n0", 2),
            ("1\n100000\n1", 2),
            ("50000\n100000\n8", 2),
            ("12345\n67890\n4", 2),
            ("99900\n100000\n9", 2),
        ],
    },

    # 10. CS009
    {
        "id": "CS009",
        "title": "Xóa một chữ số được số lớn nhất",
        "filename": "XOA1CHUSO.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Giờ ra chơi ở sân Trường Tiểu học Huỳnh Ngọc Huệ, nhóm bạn của Khoa bày "
            "trò ghép các thẻ chữ số bằng bìa màu thành một số tự nhiên N. Luật chơi "
            "yêu cầu người tham gia phải rút bỏ đúng một chiếc thẻ bất kỳ trong hàng "
            "mà không được đổi thứ tự các thẻ còn lại. Sau khi rút xong, những thẻ "
            "còn lại ghép liền nhau tạo thành một số tự nhiên mới. Khoa muốn chọn cách "
            "rút khéo léo nhất để số mới tạo thành có giá trị lớn nhất có thể."
        ),
        "requirement": (
            "Xóa đi đúng một chữ số của số tự nhiên N sao cho số tự nhiên tạo bởi "
            "các chữ số còn lại (giữ nguyên thứ tự) là lớn nhất có thể."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": (
            "In ra số tự nhiên lớn nhất nhận được sau khi xóa đúng một chữ số của N."
        ),
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "4275",
                "explanation": (
                    "Nếu lần lượt xóa từng chữ số của 4275, ta thu được bốn số mới "
                    "là 275, 475, 425 và 427. So sánh bốn giá trị này thấy 475 là số "
                    "lớn nhất khi xóa chữ số 2. Vậy đáp số cần in là 475."
                ),
            },
            {
                "input": "9518",
                "explanation": (
                    "Bốn cách xóa một chữ số khỏi 9518 lần lượt tạo thành 518, 918, "
                    "958 và 951. Trong đó, xóa chữ số 1 mang lại số lớn nhất là 958. "
                    "Chương trình in ra 958."
                ),
            },
        ],
        "solution": (
            "# Thử xóa từng vị trí chữ số và giữ lại giá trị lớn nhất\n"
            "s = input().strip()\n"
            "lon_nhat = -1\n"
            "for i in range(len(s)):\n"
            "    so_moi = int(s[:i] + s[i + 1:])\n"
            "    if so_moi > lon_nhat:\n"
            "        lon_nhat = so_moi\n"
            "\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("100", 1),
            ("999", 1),
            ("738", 1),
            ("4275", 2),
            ("987654", 2),
            ("123456", 2),
            ("1000000", 2),
            ("50908", 2),
            ("900009", 2),
        ],
    },

    # 11. CS010
    {
        "id": "CS010",
        "title": "Số đối xứng kế tiếp",
        "filename": "DOIXUNGKE.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên chuyến xe buýt điện đưa học sinh Trường Tiểu học Huỳnh Ngọc Huệ đi "
            "tham quan bán đảo Sơn Trà, đồng hồ đo quãng đường đang hiển thị một số "
            "tự nhiên N. Bạn Đức ngồi ngay hàng ghế đầu rất thích thú mỗi khi các chữ "
            "số trên đồng hồ đọc xuôi hay đọc ngược đều giống hệt nhau. Đức tự hỏi "
            "xe cần đi thêm đến mốc số nào thì đồng hồ mới chạm vào số đối xứng tiếp "
            "theo lớn hơn hẳn N. Em hãy tìm giúp Đức mốc số đối xứng gần nhất đó."
        ),
        "requirement": (
            "Tìm số đối xứng nhỏ nhất mà lớn hơn hẳn số tự nhiên N cho trước."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": (
            "In ra số đối xứng nhỏ nhất lớn hơn hẳn N."
        ),
        "constraints": "1 <= N <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "123",
                "explanation": (
                    "Xét các số tự nhiên lớn hơn 123 lần lượt là 124, 125, ..., 130 "
                    "thì chưa có số nào đọc xuôi ngược giống nhau. Đến số 131, đọc từ "
                    "trái sang phải hay phải sang trái đều là 131. Do đó mốc cần tìm là 131."
                ),
            },
            {
                "input": "99",
                "explanation": (
                    "Số 99 đã là số đối xứng lớn nhất có hai chữ số nên số kế tiếp "
                    "phải có ba chữ số. Số 100 không đối xứng, còn số 101 đọc ngược "
                    "vẫn là 101. Vậy số đối xứng nhỏ nhất lớn hơn 99 là 101."
                ),
            },
        ],
        "solution": (
            "# Xây số đối xứng kế tiếp trực tiếp từ nửa đầu của N\n"
            "s = input().strip()\n"
            "n = int(s)\n"
            "k = len(s)\n"
            "\n"
            "if s == \"9\" * k:\n"
            "    print(n + 2)\n"
            "else:\n"
            "    nua = (k + 1) // 2\n"
            "    trai = s[:nua]\n"
            "    if k % 2 == 0:\n"
            "        ung_vien = trai + trai[::-1]\n"
            "    else:\n"
            "        ung_vien = trai + trai[:-1][::-1]\n"
            "\n"
            "    if int(ung_vien) > n:\n"
            "        print(ung_vien)\n"
            "    else:\n"
            "        trai_moi = str(int(trai) + 1)\n"
            "        if k % 2 == 0:\n"
            "            print(trai_moi + trai_moi[::-1])\n"
            "        else:\n"
            "            print(trai_moi + trai_moi[:-1][::-1])"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("9", 1),
            ("99", 1),
            ("12321", 1),
            ("998", 2),
            ("1991", 2),
            ("1234567890123", 2),
            ("99999999999999", 2),
            ("100000000000000", 2),
            ("5432100123456", 2),
        ],
    },

    # 12. CS011
    {
        "id": "CS011",
        "title": "Chữ số thứ K trên băng số",
        "filename": "CHUSOTHUK.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị cho triển lãm mỹ thuật ở Trường Tiểu học Huỳnh Ngọc Huệ, bạn Vy "
            "trang trí một dải giấy dài bằng cách viết liền không cách nhau tất cả các "
            "số tự nhiên dương theo thứ tự tăng dần: 1234567891011121314... Mỗi ô nhỏ "
            "trên dải giấy chỉ ghi đúng một chữ số duy nhất, đánh vị trí từ 1 trở đi. "
            "Cô giáo đố Vy tìm xem chữ số nằm ở ô thứ K trên dải giấy là chữ số nào "
            "khi K có thể rất lớn. Em hãy giúp Vy tìm đáp án thật chính xác."
        ),
        "requirement": (
            "Tìm chữ số đứng ở vị trí thứ K (tính từ 1) trong dãy viết liền các số "
            "tự nhiên dương 123456789101112..."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương K.",
        "outputDesc": (
            "In ra một chữ số duy nhất (từ 0 đến 9) ở vị trí thứ K của dãy."
        ),
        "constraints": "1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 10^5.",
            "Subtest 2 (60%): 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "15",
                "explanation": (
                    "Viết liền 15 chữ số đầu tiên của dãy ta có 123456789101112. "
                    "Chín chữ số đầu thuộc các số từ 1 đến 9, sáu chữ số tiếp theo "
                    "thuộc các số 10, 11 và 12. Chữ số đứng ở vị trí thứ 15 là chữ số 2."
                ),
            },
            {
                "input": "21",
                "explanation": (
                    "Sau 9 chữ số của nhóm một chữ số, ta viết tiếp 10, 11, 12, 13, "
                    "14 và 15 để đủ 21 chữ số. Hai chữ số của số 15 nằm ở vị trí 20 "
                    "và 21 nên ô thứ 21 chứa chữ số 5."
                ),
            },
        ],
        "solution": (
            "# Bỏ qua từng nhóm số có cùng độ dài chữ số rồi xác định chữ số thứ K\n"
            "k = int(input())\n"
            "do_dai = 1\n"
            "so_luong = 9\n"
            "bat_dau = 1\n"
            "\n"
            "while k > do_dai * so_luong:\n"
            "    k = k - do_dai * so_luong\n"
            "    do_dai = do_dai + 1\n"
            "    so_luong = so_luong * 10\n"
            "    bat_dau = bat_dau * 10\n"
            "\n"
            "so_chua = bat_dau + (k - 1) // do_dai\n"
            "vi_tri = (k - 1) % do_dai\n"
            "print(str(so_chua)[vi_tri])"
        ),
        "starterCode": (
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("9", 1),
            ("15", 1),
            ("190", 1),
            ("2889", 2),
            ("1000000", 2),
            ("1000000000", 2),
            ("98765432101", 2),
            ("1000000000000", 2),
            ("555555555555", 2),
        ],
    },

    # 13. DS005
    {
        "id": "DS005",
        "title": "Chữ số cuối dãy Fibonacci",
        "filename": "FIBOCUOI.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong vườn cây xanh của Trường Tiểu học Huỳnh Ngọc Huệ, bạn Bảo quan sát quy "
            "luật mọc cành của một mô hình cây toán học theo dãy số Fibonacci quen "
            "thuộc. Hai số hạng đầu tiên đều bằng 1, còn từ số hạng thứ ba trở đi mỗi "
            "số bằng tổng hai số đứng ngay trước nó: 1, 1, 2, 3, 5, 8, 13, ... Khi thứ "
            "tự N tăng lên cao, giá trị của số hạng trở nên vô cùng lớn. Bảo chỉ cần "
            "biết chữ số hàng đơn vị của số hạng thứ N để tô màu lên bảng trưng bày."
        ),
        "requirement": (
            "Cho số nguyên dương N, hãy tìm chữ số tận cùng (hàng đơn vị) của số "
            "Fibonacci thứ N biết F1 = 1, F2 = 1 và Fn = Fn-1 + Fn-2 với mọi n >= 3."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": (
            "In ra một chữ số duy nhất là chữ số tận cùng của số Fibonacci thứ N."
        ),
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "7",
                "explanation": (
                    "Bảy số hạng đầu tiên của dãy Fibonacci lần lượt là 1, 1, 2, 3, "
                    "5, 8 và 13. Số Fibonacci thứ 7 là 13 có chữ số hàng đơn vị bằng 3. "
                    "Vì thế chương trình in ra 3."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Tiếp tục cộng dồn hai số liền trước, các số hạng thứ 8, 9 và 10 "
                    "lần lượt là 21, 34 và 55. Số Fibonacci thứ 10 là 55 nên chữ số "
                    "tận cùng bằng 5."
                ),
            },
        ],
        "solution": (
            "# Chỉ cần giữ chữ số tận cùng của hai số Fibonacci liền kề\n"
            "n = int(input())\n"
            "if n <= 2:\n"
            "    print(1)\n"
            "else:\n"
            "    truoc = 1\n"
            "    sau = 1\n"
            "    for _ in range(3, n + 1):\n"
            "        moi = (truoc + sau) % 10\n"
            "        truoc = sau\n"
            "        sau = moi\n"
            "    print(sau)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("15", 1),
            ("60", 1),
            ("100000", 2),
            ("123456", 2),
            ("500000", 2),
            ("777777", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 14. DS006
    {
        "id": "DS006",
        "title": "Tổng ô vuông mô hình bậc thang",
        "filename": "TONGBINHPHUONG.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Để dự thi ngày hội STEM tại Trường Tiểu học Huỳnh Ngọc Huệ, tổ 3 dựng một "
            "mô hình tháp gỗ gồm N tầng chồng lên nhau thật ngay ngắn. Tầng trên cùng "
            "thứ nhất là một hình vuông cạnh 1 khối lập phương gồm 1 x 1 khối gỗ. "
            "Tầng thứ hai là hình vuông gồm 2 x 2 khối gỗ, tầng thứ ba gồm 3 x 3 khối "
            "gỗ và cứ tiếp tục tăng đều cho tới tầng thứ N gồm N x N khối gỗ. Em hãy "
            "tính tổng số khối gỗ cần dùng để hoàn thiện cả tòa tháp."
        ),
        "requirement": (
            "Tính tổng bình phương các số tự nhiên từ 1 đến N: 1^2 + 2^2 + ... + N^2."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng số khối gỗ của N tầng tháp.",
        "constraints": "1 <= N <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Mô hình 3 tầng lần lượt cần 1 x 1 = 1 khối, 2 x 2 = 4 khối và "
                    "3 x 3 = 9 khối gỗ. Cộng ba tầng lại ta được 1 + 4 + 9 = 14 khối. "
                    "Đáp số cần in là 14."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Số khối gỗ ở năm tầng lần lượt bằng 1, 4, 9, 16 và 25. "
                    "Tổng của năm số này là 1 + 4 + 9 + 16 + 25 = 55 khối gỗ. "
                    "Chương trình vì thế trả về 55."
                ),
            },
        ],
        "solution": (
            "# Cộng dồn số khối gỗ ở từng tầng từ 1 đến N\n"
            "n = int(input())\n"
            "tong = 0\n"
            "for i in range(1, n + 1):\n"
            "    tong = tong + i * i\n"
            "\n"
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
            ("100", 1),
            ("500", 2),
            ("1000", 2),
            ("2500", 2),
            ("5000", 2),
            ("9999", 2),
            ("10000", 2),
        ],
    },

    # 15. DS007
    {
        "id": "DS007",
        "title": "Tìm tầng của thẻ số tam giác",
        "filename": "TANGTAMGIAC.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên bức tường hành lang lớp 5D Trường Tiểu học Huỳnh Ngọc Huệ, các bạn "
            "dán những tấm thẻ số tự nhiên từ 1 trở đi thành một hình tam giác xếp theo "
            "từng hàng ngang từ trên xuống dưới. Hàng thứ nhất chỉ có 1 thẻ ghi số 1, "
            "hàng thứ hai có 2 thẻ ghi số 2 và 3, hàng thứ ba có 3 thẻ ghi 4, 5 và 6, "
            "cứ thế hàng thứ k có đúng k thẻ số liên tiếp. Bạn Hùng vừa nhận một tấm "
            "thẻ ghi số X và muốn biết ngay phải dán thẻ đó vào hàng thứ mấy."
        ),
        "requirement": (
            "Xác định số thứ tự của tầng (hàng) chứa số tự nhiên X trong bảng số "
            "tam giác mà tầng k gồm k số tự nhiên liên tiếp."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương X.",
        "outputDesc": "In ra một số nguyên dương là số thứ tự tầng chứa số X.",
        "constraints": "1 <= X <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= X <= 1 000.",
            "Subtest 2 (60%): 1 <= X <= 10^6.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Tầng 1 chứa số 1, tầng 2 chứa hai số 2 và 3, còn tầng 3 chứa ba "
                    "số 4, 5 và 6. Như vậy tấm thẻ mang số 5 nằm gọn ở tầng thứ 3. "
                    "Chương trình in ra số 3."
                ),
            },
            {
                "input": "11",
                "explanation": (
                    "Bốn tầng đầu tiên chứa tất cả 1 + 2 + 3 + 4 = 10 tấm thẻ từ 1 "
                    "đến 10. Vì thế số 11 bắt đầu ở đầu tầng thứ 5 cùng các số đến 15. "
                    "Đáp số cần tìm là 5."
                ),
            },
        ],
        "solution": (
            "# Tăng dần số tầng cho đến khi số cuối tầng đạt hoặc vượt X\n"
            "x = int(input())\n"
            "tang = 1\n"
            "cuoi_tang = 1\n"
            "while cuoi_tang < x:\n"
            "    tang = tang + 1\n"
            "    cuoi_tang = cuoi_tang + tang\n"
            "\n"
            "print(tang)"
        ),
        "starterCode": (
            "x = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("5", 1),
            ("1000", 1),
            ("5050", 2),
            ("5051", 2),
            ("100000", 2),
            ("500000", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 16. DS008
    {
        "id": "DS008",
        "title": "Hành trình dãy số Collatz",
        "filename": "HANHTRINH3N.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong câu lạc bộ Toán vui của Trường Tiểu học Huỳnh Ngọc Huệ, thầy giáo giới "
            "thiệu trò chơi biến đổi con số khởi đầu từ số tự nhiên N. Ở mỗi lượt, nếu "
            "con số hiện tại là số chẵn thì người chơi chia đôi nó, còn nếu là số lẻ "
            "thì nhân lên 3 lần rồi cộng thêm 1. Trò chơi lặp lại liên tục như vậy cho "
            "đến khi con số chạm đúng về 1 thì dừng lại. Bạn Tuấn muốn ghi chép xem "
            "cần bao nhiêu lượt biến đổi và giá trị lớn nhất từng xuất hiện là bao nhiêu."
        ),
        "requirement": (
            "Cho số nguyên dương N, đếm số bước biến đổi theo quy tắc Collatz để về 1 "
            "và tìm giá trị lớn nhất xuất hiện trong suốt hành trình (tính cả N và 1)."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": (
            "In ra 2 số nguyên trên một dòng, cách nhau bởi dấu cách: số bước biến đổi "
            "và giá trị lớn nhất đạt được."
        ),
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Hành trình từ 6 đi qua các số 6, 3, 10, 5, 16, 8, 4, 2 rồi dừng "
                    "ở 1. Tổng cộng có 8 lần biến đổi và đỉnh cao nhất dọc đường là 16. "
                    "Ta in hai số 8 và 16."
                ),
            },
            {
                "input": "7",
                "explanation": (
                    "Bắt đầu từ 7, dãy số chạy qua 22, 11, 34, 17, 52, 26, 13, 40, "
                    "20, 10, 5, 16, 8, 4, 2 và 1. Số bước biến đổi là 16, còn giá trị "
                    "lớn nhất đạt được là 52."
                ),
            },
        ],
        "solution": (
            "# Mô phỏng từng bước biến đổi cho đến khi về 1\n"
            "n = int(input())\n"
            "so_buoc = 0\n"
            "lon_nhat = n\n"
            "hien_tai = n\n"
            "\n"
            "while hien_tai > 1:\n"
            "    if hien_tai % 2 == 0:\n"
            "        hien_tai = hien_tai // 2\n"
            "    else:\n"
            "        hien_tai = hien_tai * 3 + 1\n"
            "    so_buoc = so_buoc + 1\n"
            "    if hien_tai > lon_nhat:\n"
            "        lon_nhat = hien_tai\n"
            "\n"
            "print(so_buoc, lon_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("27", 1),
            ("1000", 1),
            ("65536", 2),
            ("54321", 2),
            ("77031", 2),
            ("83779", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },

    # 17. DS009
    {
        "id": "DS009",
        "title": "Tổng lũy thừa gấp đôi",
        "filename": "TONGGAPDOI.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong hội trại thiếu nhi ở bãi biển Xuân Thiều, đội sao đỏ Trường Tiểu "
            "học Lê Lai chơi trò xếp các hộp quà có trọng lượng tăng gấp đôi sau mỗi "
            "bước: chiếc đầu nặng 1 gam, chiếc thứ hai 2 gam, chiếc thứ ba 4 gam, "
            "chiếc thứ tư 8 gam và cứ thế nhân đôi mãi. Đội trưởng quy định chỉ chọn "
            "những chiếc hộp có trọng lượng không vượt quá N gam để xếp lên chiếc cân "
            "thăng bằng. Em hãy tính giúp đội tổng trọng lượng tất cả các hộp được chọn."
        ),
        "requirement": (
            "Tính tổng tất cả các số trong dãy lũy thừa của 2 (1, 2, 4, 8, 16, ...) "
            "mà có giá trị không vượt quá N."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": (
            "In ra một số nguyên là tổng các lũy thừa của 2 không vượt quá N."
        ),
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Các lũy thừa của 2 không vượt quá 10 gồm 1, 2, 4 và 8 vì số "
                    "tiếp theo là 16 đã lớn hơn 10. Tổng của bốn số này bằng "
                    "1 + 2 + 4 + 8 = 15. Chương trình in ra 15."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Những số trong dãy gấp đôi nhỏ hơn hoặc bằng 20 là 1, 2, 4, 8 "
                    "và 16. Cộng cả năm số lại ta được 1 + 2 + 4 + 8 + 16 = 31. "
                    "Vì vậy đáp số bằng 31."
                ),
            },
        ],
        "solution": (
            "# Lần lượt nhân đôi số hạng và cộng vào tổng khi còn nhỏ hơn hoặc bằng N\n"
            "n = int(input())\n"
            "tong = 0\n"
            "luy_thua = 1\n"
            "while luy_thua <= n:\n"
            "    tong = tong + luy_thua\n"
            "    luy_thua = luy_thua * 2\n"
            "\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("10", 1),
            ("1000", 1),
            ("1024", 2),
            ("65535", 2),
            ("65536", 2),
            ("524288", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 18. DS010
    {
        "id": "DS010",
        "title": "Tổng các số không chia hết cho ba",
        "filename": "TONGKCHIA3.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại khu vườn trồng hoa hướng dương gần cầu Trần Thị Lý, các em học sinh "
            "Trường Tiểu học Huỳnh Ngọc Huệ chăm sóc một luống cây dài đánh số liên tiếp "
            "từ chậu L đến chậu R. Những chậu mang số thứ tự chia hết cho 3 đã được "
            "anh chị tình nguyện viên bón phân từ sáng sớm nên các em bỏ qua chúng. "
            "Cô giáo muốn tính tổng tất cả số thứ tự của những chậu cây còn lại mà "
            "nhóm học sinh cần tưới nước. Em hãy giúp các bạn tính thật nhanh tổng này."
        ),
        "requirement": (
            "Tính tổng tất cả các số tự nhiên nằm trong đoạn [L, R] mà không chia hết "
            "cho 3."
        ),
        "inputDesc": (
            "Gồm 2 dòng lần lượt chứa hai số nguyên dương L và R."
        ),
        "outputDesc": (
            "In ra một số nguyên không âm là tổng các số từ L đến R không chia hết cho 3."
        ),
        "constraints": "1 <= L <= R <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^5.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^9.",
        ],
        "examples": [
            {
                "input": "1\n5",
                "explanation": (
                    "Trong đoạn từ 1 đến 5, bỏ qua số 3 chia hết cho 3 thì còn lại "
                    "các số 1, 2, 4 và 5. Cộng bốn số này lại ta có 1 + 2 + 4 + 5 = 12. "
                    "Vậy tổng cần tìm bằng 12."
                ),
            },
            {
                "input": "4\n10",
                "explanation": (
                    "Các số từ 4 đến 10 không chia hết cho 3 gồm 4, 5, 7, 8 và 10 "
                    "sau khi loại bỏ hai số 6 và 9. Tổng của năm số này bằng "
                    "4 + 5 + 7 + 8 + 10 = 34. Đáp số được in ra là 34."
                ),
            },
        ],
        "solution": (
            "# Tính tổng mọi số trong [L, R] rồi trừ đi tổng các bội của 3 trong đoạn\n"
            "l = int(input())\n"
            "r = int(input())\n"
            "\n"
            "so_luong = r - l + 1\n"
            "tong_tat_ca = (l + r) * so_luong // 2\n"
            "\n"
            "den_r = r // 3\n"
            "truoc_l = (l - 1) // 3\n"
            "tong_boi_3 = 3 * (den_r * (den_r + 1) // 2 - truoc_l * (truoc_l + 1) // 2)\n"
            "\n"
            "print(tong_tat_ca - tong_boi_3)"
        ),
        "starterCode": (
            "l = int(input())\n"
            "r = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n5", 1),
            ("3\n3", 1),
            ("4\n10", 1),
            ("1\n100000", 1),
            ("1\n1000000000", 2),
            ("500000000\n1000000000", 2),
            ("999999999\n1000000000", 2),
            ("123456789\n987654321", 2),
            ("300000000\n600000000", 2),
            ("1000000000\n1000000000", 2),
        ],
    },

    # 19. DS011
    {
        "id": "DS011",
        "title": "Số thứ N trong dãy lặp bậc thang",
        "filename": "DAYLAPK.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Khi dạo chơi qua khu công viên Thanh Niên ở phường Hải Châu, bạn Minh Anh "
            "học sinh Trường Tiểu học Huỳnh Ngọc Huệ nhìn thấy một dãy ô gạch lát số theo "
            "quy luật vô cùng ngộ nghĩnh. Số 1 được khắc 1 lần, số 2 khắc liền 2 lần, "
            "số 3 khắc liền 3 lần, số 4 khắc liền 4 lần tạo thành dãy 1, 2, 2, 3, 3, 3, "
            "4, 4, 4, 4, ... Minh Anh đố các bạn tìm ra con số nằm đúng tại ô thứ N "
            "tính từ đầu dãy khi N có thể lên tới hàng trăm nghìn tỷ."
        ),
        "requirement": (
            "Xét dãy số mà mỗi số nguyên dương k xuất hiện liên tiếp đúng k lần: "
            "1, 2, 2, 3, 3, 3, 4, 4, 4, 4, ... Hãy tìm giá trị đứng ở vị trí thứ N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số nguyên dương nằm ở vị trí thứ N của dãy.",
        "constraints": "1 <= N <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Năm phần tử đầu tiên của dãy lần lượt là 1, 2, 2, 3 và 3. "
                    "Đếm từ vị trí 1 đến vị trí 5, ta thấy số đứng tại vị trí thứ 5 "
                    "là số 3. Chương trình in ra 3."
                ),
            },
            {
                "input": "11",
                "explanation": (
                    "Bốn nhóm đầu tiên gồm các số 1, 2, 3 và 4 chiếm tổng cộng "
                    "1 + 2 + 3 + 4 = 10 vị trí đầu tiên. Vì vậy vị trí thứ 11 mở đầu "
                    "cho nhóm năm số 5 liên tiếp nên đáp số là 5."
                ),
            },
        ],
        "solution": (
            "# Tìm kiếm nhị phân số k nhỏ nhất sao cho k * (k + 1) // 2 >= N\n"
            "n = int(input())\n"
            "trai = 1\n"
            "phai = 20000000\n"
            "ket_qua = phai\n"
            "\n"
            "while trai <= phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    if giua * (giua + 1) // 2 >= n:\n"
            "        ket_qua = giua\n"
            "        phai = giua - 1\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("5", 1),
            ("10", 1),
            ("100000", 1),
            ("1000000000", 2),
            ("50000000500000", 2),
            ("50000000500001", 2),
            ("1000000000000", 2),
            ("99999999999999", 2),
            ("100000000000000", 2),
        ],
    },

    # 20. CK005
    {
        "id": "CK005",
        "title": "Lịch trực nhật vòng tròn",
        "filename": "TRUCNHAT.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Đầu năm học mới ở lớp 4E Trường Tiểu học Huỳnh Ngọc Huệ, tổ 1 gồm bốn bạn "
            "An, Bình, Chi và Dũng lập lịch trực nhật luân phiên nhau mỗi ngày một bạn. "
            "Ngày thứ nhất là phiên của An, ngày thứ hai đến lượt Bình, ngày thứ ba là "
            "Chi, ngày thứ tư là Dũng, rồi sang ngày thứ năm lại quay về An và tiếp "
            "tục xoay vòng đều đặn. Cô chủ nhiệm muốn biết vào ngày thứ N của kế hoạch "
            "thì ai là người phụ trách trực nhật lớp."
        ),
        "requirement": (
            "Xác định tên học sinh trực nhật vào ngày thứ N theo thứ tự vòng tròn "
            "AN, BINH, CHI, DUNG bắt đầu từ ngày 1."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": (
            "In ra đúng một xâu chữ in hoa không dấu tương ứng với bạn trực nhật: "
            "AN, BINH, CHI hoặc DUNG."
        ),
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Bốn ngày đầu tiên lần lượt thuộc về An, Bình, Chi và Dũng. "
                    "Sang vòng mới, ngày thứ 5 quay lại An và ngày thứ 6 đến lượt Bình. "
                    "Chương trình in ra BINH."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Số ngày 12 vừa trọn đúng 3 chu kỳ 4 ngày liên tiếp. "
                    "Người trực nhật vào ngày cuối cùng của mỗi chu kỳ luôn là Dũng. "
                    "Vì thế đáp số là DUNG."
                ),
            },
        ],
        "solution": (
            "# Dùng phép chia lấy dư theo chu kỳ 4 bạn\n"
            "n = int(input())\n"
            "ds_ban = [\"AN\", \"BINH\", \"CHI\", \"DUNG\"]\n"
            "vi_tri = (n - 1) % 4\n"
            "print(ds_ban[vi_tri])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("3", 1),
            ("4", 1),
            ("6", 2),
            ("12", 2),
            ("99997", 2),
            ("500002", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 21. CK006
    {
        "id": "CK006",
        "title": "Chữ số tận cùng lũy thừa",
        "filename": "TANCUMLUY.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi thi đố vui Toán học tại nhà thi đấu phường Sơn Trà, đội của "
            "bạn Phúc Trường Tiểu học Huỳnh Ngọc Huệ nhận một câu hỏi hóc búa về "
            "phép nhân lặp. Ban giám khảo cho hai số nguyên dương A và B rồi yêu cầu "
            "nhân số A với chính nó đúng B lần để tạo thành lũy thừa A mũ B. Không "
            "cần viết cả con số dài dằng dặc, Phúc chỉ phải báo ngay chữ số hàng đơn "
            "vị của lũy thừa đó để ghi điểm tối đa cho đội nhà."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B, hãy tìm chữ số tận cùng (hàng đơn vị) "
            "của lũy thừa A^B."
        ),
        "inputDesc": (
            "Gồm 2 dòng lần lượt chứa hai số nguyên dương A và B."
        ),
        "outputDesc": (
            "In ra một chữ số duy nhất (từ 0 đến 9) là chữ số tận cùng của A^B."
        ),
        "constraints": "1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 100.",
            "Subtest 2 (60%): 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "2\n5",
                "explanation": (
                    "Lũy thừa 2^5 bằng 2 x 2 x 2 x 2 x 2 = 32. "
                    "Chữ số đứng ở hàng đơn vị của số 32 là chữ số 2. "
                    "Chương trình in ra 2."
                ),
            },
            {
                "input": "7\n3",
                "explanation": (
                    "Thực hiện phép tính 7^3 = 7 x 7 x 7 ta nhận được số 343. "
                    "Chữ số tận cùng của 343 là 3 nên đáp số cần in bằng 3."
                ),
            },
        ],
        "solution": (
            "# Chữ số tận cùng của lũy thừa lặp lại theo chu kỳ ước của 4\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "co_so = a % 10\n"
            "so_mu = (b - 1) % 4 + 1\n"
            "ket_qua = 1\n"
            "for _ in range(so_mu):\n"
            "    ket_qua = (ket_qua * co_so) % 10\n"
            "\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2\n5", 1),
            ("7\n3", 1),
            ("10\n100", 1),
            ("9\n1", 1),
            ("123456\n789012", 2),
            ("999997\n999999", 2),
            ("888888\n1000000", 2),
            ("555555\n654321", 2),
            ("1000000\n1000000", 2),
            ("444444\n333333", 2),
        ],
    },

    # 22. CK007
    {
        "id": "CK007",
        "title": "Hai chiếc đèn tín hiệu cùng sáng",
        "filename": "DENCUNGSANG.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Buổi tối bên bờ cầu Thuận Phước lộng gió, bạn Hải cùng bố đứng ngắm hai "
            "ngọn đèn hải đăng mini trên mô hình tàu thuyền trưng bày ngoài quảng trường. "
            "Cả hai chiếc đèn vừa chớp sáng cùng lúc tại đúng mốc giây 0. Sau đó, chiếc "
            "đèn xanh cứ đều đặn sau mỗi A giây lại chớp một lần, còn chiếc đèn đỏ cứ "
            "sau mỗi B giây lại chớp một lần. Hải muốn biết mốc giây đầu tiên tiếp theo "
            "cả hai đèn cùng chớp và số lần chúng chớp cùng nhau trong T giây đầu."
        ),
        "requirement": (
            "Biết hai đèn cùng sáng ở giây 0 và nhấp nháy theo chu kỳ A giây và B giây, "
            "hãy tìm giây đầu tiên tiếp theo cả hai cùng sáng lại và đếm số lần cả hai "
            "cùng sáng trong khoảng từ giây 1 đến giây T."
        ),
        "inputDesc": (
            "Gồm 3 dòng lần lượt chứa ba số nguyên dương A, B và T."
        ),
        "outputDesc": (
            "In ra 2 số nguyên trên một dòng, cách nhau bởi dấu cách: mốc giây đầu tiên "
            "cả hai cùng sáng lại và số lần cùng sáng từ giây 1 đến giây T."
        ),
        "constraints": "1 <= A, B, T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, T <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B, T <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n6\n30",
                "explanation": (
                    "Đèn xanh sáng ở các giây 4, 8, 12, 16, 20, 24, 28 còn đèn đỏ "
                    "sáng ở các giây 6, 12, 18, 24, 30. Hai đèn gặp nhau lần đầu tiên "
                    "ở giây 12 và trong 30 giây đầu chúng cùng sáng đúng 2 lần tại "
                    "giây 12 và giây 24."
                ),
            },
            {
                "input": "3\n5\n45",
                "explanation": (
                    "Hai chu kỳ 3 giây và 5 giây có bội chung nhỏ nhất bằng 15 nên "
                    "lần cùng sáng tiếp theo rơi vào giây 15. Từ giây 1 đến giây 45, "
                    "cả hai đèn cùng sáng 3 lần ở các giây 15, 30 và 45."
                ),
            },
        ],
        "solution": (
            "# Tìm ước chung lớn nhất để suy ra bội chung nhỏ nhất của A và B\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "t = int(input())\n"
            "\n"
            "x = a\n"
            "y = b\n"
            "while y > 0:\n"
            "    du = x % y\n"
            "    x = y\n"
            "    y = du\n"
            "\n"
            "bcnn = (a // x) * b\n"
            "so_lan = t // bcnn\n"
            "print(bcnn, so_lan)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "t = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n6\n30", 1),
            ("3\n5\n45", 1),
            ("7\n11\n50", 1),
            ("1\n1\n100", 1),
            ("120\n180\n1000000", 2),
            ("1000\n1001\n1000000", 2),
            ("999983\n999979\n1000000", 2),
            ("500000\n250000\n1000000", 2),
            ("12345\n54321\n999999", 2),
            ("1000000\n1000000\n1000000", 2),
        ],
    },

    # 23. CK008
    {
        "id": "CK008",
        "title": "Vòng quay bảng chữ cái",
        "filename": "VONGCHUCAI.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tại góc trò chơi Tiếng Anh của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh "
            "Khê, các em học sinh tự làm một chiếc đĩa tròn ghi đủ 26 chữ cái in hoa "
            "từ A đến Z xếp nối tiếp quanh viền theo chiều kim đồng hồ, sau Z lại quay "
            "về A. Mũi tên gỗ lúc đầu đang chỉ đúng vào chữ cái C. Bạn Nhi quay đĩa "
            "tổng cộng K lần, mỗi lần mũi tên tiến thêm đúng S chữ cái theo chiều kim "
            "đồng hồ. Em hãy xác định xem cuối cùng mũi tên dừng tại chữ cái nào."
        ),
        "requirement": (
            "Trên vòng tròn 26 chữ cái A..Z, xuất phát từ chữ cái C và thực hiện K "
            "lần nhảy, mỗi lần tiến S bước theo chiều tăng của bảng chữ cái. Hãy tìm "
            "chữ cái dừng lại sau K lần nhảy."
        ),
        "inputDesc": (
            "Gồm 3 dòng: dòng đầu là một chữ cái in hoa C (từ A đến Z), dòng thứ hai "
            "là số nguyên dương S, dòng thứ ba là số nguyên dương K."
        ),
        "outputDesc": (
            "In ra đúng một chữ cái in hoa (từ A đến Z) là vị trí dừng cuối cùng."
        ),
        "constraints": "C thuộc A..Z; 1 <= S, K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S, K <= 1 000.",
            "Subtest 2 (60%): 1 <= S, K <= 10^6.",
        ],
        "examples": [
            {
                "input": "A\n3\n4",
                "explanation": (
                    "Xuất phát ở chữ A, sau 4 lần nhảy mỗi lần tiến 3 bước thì mũi tên "
                    "đi qua D, G, J rồi dừng lại ở M. Tổng số bước tiến là 3 x 4 = 12 "
                    "bước từ A nên kết thúc tại chữ cái M."
                ),
            },
            {
                "input": "Y\n5\n2",
                "explanation": (
                    "Bắt đầu tại chữ Y, lần nhảy thứ nhất tiến 5 bước qua Z, A, B, C "
                    "tới chữ D. Lần nhảy thứ hai tiếp tục tiến thêm 5 bước từ D đến "
                    "chữ I. Mũi tên dừng cuối cùng ở chữ I."
                ),
            },
        ],
        "solution": (
            "# Đổi chữ cái sang chỉ số 0..25 rồi tính vị trí sau K lần nhảy\n"
            "c = input().strip()\n"
            "s = int(input())\n"
            "k = int(input())\n"
            "\n"
            "dau = ord(c) - ord(\"A\")\n"
            "tong_buoc = (s % 26) * (k % 26)\n"
            "cuoi = (dau + tong_buoc) % 26\n"
            "print(chr(ord(\"A\") + cuoi))"
        ),
        "starterCode": (
            "c = input().strip()\n"
            "s = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("A\n3\n4", 1),
            ("Y\n5\n2", 1),
            ("Z\n1\n1", 1),
            ("M\n26\n999", 1),
            ("A\n1000000\n1000000", 2),
            ("Z\n999999\n999999", 2),
            ("K\n123456\n654321", 2),
            ("Q\n777777\n888888", 2),
            ("B\n25\n1000000", 2),
            ("W\n500003\n700009", 2),
        ],
    },

    # 24. CK009
    {
        "id": "CK009",
        "title": "Tổng sóng số tăng giảm tuần hoàn",
        "filename": "TONGSONGSO.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Ở khu trải nghiệm khoa học tại công viên Châu Á, một bảng đèn điện tử "
            "phát ra các con số theo nhịp sóng lên xuống đều đặn quanh đỉnh K. Mỗi "
            "nhịp trọn vẹn gồm đúng 2K - 1 số tăng từ 1 lên K rồi hạ dần từ K - 1 về "
            "lại 1, sau đó lập tức lặp lại nhịp mới: 1, 2, ..., K, K - 1, ..., 1, 1, "
            "2, ... Bạn Thịnh học sinh Trường Tiểu học Huỳnh Ngọc Huệ muốn biết tổng "
            "của N con số đầu tiên mà bảng đèn phát ra là bao nhiêu."
        ),
        "requirement": (
            "Tính tổng của N phần tử đầu tiên trong dãy tuần hoàn có mỗi chu kỳ gồm "
            "2K - 1 số: 1, 2, ..., K, K - 1, ..., 2, 1."
        ),
        "inputDesc": (
            "Gồm 2 dòng: dòng đầu chứa số nguyên dương K, dòng thứ hai chứa số nguyên "
            "dương N."
        ),
        "outputDesc": "In ra một số nguyên là tổng của N phần tử đầu tiên.",
        "constraints": "2 <= K <= 10^6; 1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= K <= 1 000; 1 <= N <= 10^5.",
            "Subtest 2 (60%): 2 <= K <= 10^6; 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "3\n7",
                "explanation": (
                    "Với đỉnh K = 3, mỗi chu kỳ có 5 số là 1, 2, 3, 2, 1 có tổng bằng 9. "
                    "Bảy số đầu tiên của dãy là 1, 2, 3, 2, 1, 1 và 2. "
                    "Cộng tất cả bảy số lại ta được 9 + 1 + 2 = 12."
                ),
            },
            {
                "input": "4\n12",
                "explanation": (
                    "Với K = 4, một chu kỳ đầy đủ dài 7 số là 1, 2, 3, 4, 3, 2, 1 có "
                    "tổng bằng 16. Năm số tiếp theo của chu kỳ thứ hai là 1, 2, 3, 4, 3 "
                    "có tổng bằng 13. Tổng của cả 12 số bằng 16 + 13 = 29."
                ),
            },
        ],
        "solution": (
            "# Mỗi chu kỳ dài 2K - 1 phần tử có tổng đúng bằng K * K\n"
            "k = int(input())\n"
            "n = int(input())\n"
            "\n"
            "do_dai_vong = 2 * k - 1\n"
            "so_vong = n // do_dai_vong\n"
            "du = n % do_dai_vong\n"
            "\n"
            "tong = so_vong * k * k\n"
            "if du <= k:\n"
            "    tong = tong + du * (du + 1) // 2\n"
            "else:\n"
            "    tong_tang = k * (k + 1) // 2\n"
            "    so_giam = du - k\n"
            "    tong_giam = so_giam * (2 * k - 1 - so_giam) // 2\n"
            "    tong = tong + tong_tang + tong_giam\n"
            "\n"
            "print(tong)"
        ),
        "starterCode": (
            "k = int(input())\n"
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2\n1", 1),
            ("3\n7", 1),
            ("4\n12", 1),
            ("100\n100000", 1),
            ("1000000\n1", 2),
            ("1000000\n1999999", 2),
            ("1000000\n1000000000000", 2),
            ("500000\n999999999999", 2),
            ("2\n1000000000000", 2),
            ("123456\n987654321012", 2),
        ],
    },

    # 25. CK010
    {
        "id": "CK010",
        "title": "Tọa độ robot tuần tra lưới",
        "filename": "ROBOTLUOI.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trên sân tập robot ở khu đô thị Hòa Xuân, nhóm học sinh Trường Tiểu học "
            "Lê Văn Tám lập trình cho một chú robot chạy trên mặt lưới vuông xuất phát "
            "tại ô gốc (0, 0). Chú robot lặp đi lặp lại mãi một chu trình bốn hướng "
            "theo thứ tự: đi sang Đông A bước, đi lên Bắc B bước, đi sang Tây C bước "
            "rồi đi xuống Nam D bước. Biết A không nhỏ hơn C và B không nhỏ hơn D nên "
            "robot luôn giữ tọa độ không âm. Em hãy tìm tọa độ của robot sau đúng S bước."
        ),
        "requirement": (
            "Robot bắt đầu tại (0, 0) và lặp lại chu kỳ 4 hướng: Đông (+x) A bước, "
            "Bắc (+y) B bước, Tây (-x) C bước, Nam (-y) D bước. Hãy xác định tọa độ "
            "(x, y) của robot sau đúng S bước di chuyển."
        ),
        "inputDesc": (
            "Gồm 5 dòng lần lượt ghi năm số nguyên dương A, B, C, D và S."
        ),
        "outputDesc": (
            "In ra 2 số nguyên không âm x và y trên một dòng, cách nhau bởi dấu cách."
        ),
        "constraints": (
            "1 <= C <= A <= 10^6; 1 <= D <= B <= 10^6; 1 <= S <= 10^12."
        ),
        "subtests": [
            "Subtest 1 (40%): 1 <= C <= A <= 1 000; 1 <= D <= B <= 1 000; 1 <= S <= 10^5.",
            "Subtest 2 (60%): 1 <= C <= A <= 10^6; 1 <= D <= B <= 10^6; 1 <= S <= 10^12.",
        ],
        "examples": [
            {
                "input": "3\n4\n1\n2\n15",
                "explanation": (
                    "Một chu kỳ trọn vẹn dài 3 + 4 + 1 + 2 = 10 bước đưa robot từ "
                    "(0, 0) đến (2, 2). Với 5 bước còn lại, robot đi sang Đông 3 bước "
                    "tới (5, 2) rồi đi lên Bắc 2 bước tới (5, 4). Tọa độ sau 15 bước "
                    "là 5 và 4."
                ),
            },
            {
                "input": "5\n3\n2\n1\n20",
                "explanation": (
                    "Mỗi vòng gồm 5 + 3 + 2 + 1 = 11 bước giúp robot dịch thêm (3, 2) "
                    "nên sau 1 vòng nó ở (3, 2). Còn dư 9 bước, robot đi Đông 5 bước "
                    "tới (8, 2), Bắc 3 bước tới (8, 5) và Tây 1 bước tới (7, 5)."
                ),
            },
        ],
        "solution": (
            "# Tính số chu kỳ trọn vẹn rồi mô phỏng nốt phần bước dư\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "c = int(input())\n"
            "d = int(input())\n"
            "s = int(input())\n"
            "\n"
            "do_dai = a + b + c + d\n"
            "so_vong = s // do_dai\n"
            "du = s % do_dai\n"
            "\n"
            "x = so_vong * (a - c)\n"
            "y = so_vong * (b - d)\n"
            "\n"
            "if du > 0:\n"
            "    di = min(du, a)\n"
            "    x = x + di\n"
            "    du = du - di\n"
            "if du > 0:\n"
            "    di = min(du, b)\n"
            "    y = y + di\n"
            "    du = du - di\n"
            "if du > 0:\n"
            "    di = min(du, c)\n"
            "    x = x - di\n"
            "    du = du - di\n"
            "if du > 0:\n"
            "    di = min(du, d)\n"
            "    y = y - di\n"
            "\n"
            "print(x, y)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "c = int(input())\n"
            "d = int(input())\n"
            "s = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n4\n1\n2\n15", 1),
            ("5\n3\n2\n1\n20", 1),
            ("1\n1\n1\n1\n1", 1),
            ("10\n10\n10\n10\n40", 1),
            ("1000000\n1000000\n1\n1\n1000000000000", 2),
            ("1000000\n500000\n1000000\n500000\n999999999999", 2),
            ("123456\n654321\n23456\n54321\n876543210987", 2),
            ("7\n9\n3\n4\n1000000000000", 2),
            ("500000\n400000\n300000\n200000\n1399999", 2),
            ("1000000\n999999\n500000\n499999\n500000000001", 2),
        ],
    },
]
