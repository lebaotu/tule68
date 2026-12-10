# -*- coding: utf-8 -*-
"""
Đợt 1a: 25 bài gốc đầu tiên của ngân hàng Tin học trẻ Bảng A (Python)
Thuộc 6 dạng: so-hoc, chu-so, day-so, chu-ky, xau-ky-tu, thoi-gian.
"""

PROBLEMS = [
    # 1. SH001
    {
        "id": "SH001",
        "title": "Chia túi quà dã ngoại",
        "filename": "CHIAQUA.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Cuối tuần này, lớp 5A Trường Tiểu học Huỳnh Ngọc Huệ tổ chức dã ngoại "
            "tại công viên 29/3. An và Bình đi chợ Cồn mua A quả xoài, B quả ổi và "
            "C quả mận để làm quà cho các tổ. Hai bạn muốn chia hết số trái cây này "
            "vào nhiều túi quà nhất có thể sao cho mọi túi đều có số xoài bằng nhau, "
            "số ổi bằng nhau, số mận bằng nhau và không dư quả nào. Em hãy tính giúp "
            "An và Bình số túi nhiều nhất cùng số quả mỗi loại trong từng túi."
        ),
        "requirement": (
            "Tìm số túi quà nhiều nhất có thể chia đều và số quả xoài, số quả ổi, "
            "số quả mận có trong mỗi túi."
        ),
        "inputDesc": (
            "Gồm 3 dòng, lần lượt là ba số nguyên dương A, B và C tương ứng với số "
            "quả xoài, số quả ổi và số quả mận."
        ),
        "outputDesc": (
            "In ra 4 số nguyên dương trên một dòng, cách nhau bởi dấu cách: số túi "
            "nhiều nhất, số xoài mỗi túi, số ổi mỗi túi và số mận mỗi túi."
        ),
        "constraints": "1 <= A, B, C <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^6.",
        ],
        "examples": [
            {
                "input": "12\n18\n24",
                "explanation": (
                    "Cả ba số 12, 18 và 24 đều chia hết cho 6 và không có số lớn hơn "
                    "cùng chia hết cả ba số này. Khi chia thành 6 túi quà, mỗi túi có "
                    "12 : 6 = 2 quả xoài, 18 : 6 = 3 quả ổi và 24 : 6 = 4 quả mận. "
                    "Bốn số cần tìm lần lượt là 6, 2, 3 và 4."
                ),
            },
            {
                "input": "15\n25\n30",
                "explanation": (
                    "Số túi lớn nhất chia đều được cả 15 quả xoài, 25 quả ổi và 30 "
                    "quả mận là 5 túi. Mỗi túi khi đó nhận 15 : 5 = 3 quả xoài, "
                    "25 : 5 = 5 quả ổi và 30 : 5 = 6 quả mận. Vì vậy ta thu được "
                    "bốn số 5, 3, 5 và 6."
                ),
            },
        ],
        "solution": (
            "# Đọc số lượng ba loại trái cây\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "c = int(input())\n"
            "\n"
            "# Tìm ước chung lớn nhất của a và b bằng phép chia lấy dư\n"
            "x = a\n"
            "y = b\n"
            "while y > 0:\n"
            "    du = x % y\n"
            "    x = y\n"
            "    y = du\n"
            "\n"
            "# Tiếp tục tìm ước chung lớn nhất với c\n"
            "y = c\n"
            "while y > 0:\n"
            "    du = x % y\n"
            "    x = y\n"
            "    y = du\n"
            "\n"
            "so_tui = x\n"
            "print(so_tui, a // so_tui, b // so_tui, c // so_tui)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "c = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12\n18\n24", 1),
            ("15\n25\n30", 1),
            ("7\n11\n13", 1),
            ("1\n1\n1", 1),
            ("360\n480\n720", 2),
            ("100000\n250000\n350000", 2),
            ("999983\n999979\n999961", 2),
            ("524288\n786432\n262144", 2),
            ("1000000\n1000000\n1000000", 2),
            ("999990\n666660\n333330", 2),
        ],
    },

    # 2. SH002
    {
        "id": "SH002",
        "title": "Tách tổng hai số lẻ",
        "filename": "TACHSOLE.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Tại gian hàng Toán vui bên bờ đông cầu Rồng, bạn Minh tham gia thử thách "
            "ghép thẻ số bằng gỗ. Trên bàn có rất nhiều thẻ ghi các số tự nhiên lẻ như "
            "1, 3, 5, 7 và cứ tiếp tục tăng dần. Ban tổ chức đưa cho Minh một số tự nhiên "
            "N và yêu cầu chọn đúng hai chiếc thẻ mang hai số lẻ khác nhau sao cho tổng "
            "của chúng bằng đúng N. Nếu ghép được thì Minh nhận một chiếc móc khóa hình "
            "cầu Rồng. Em hãy giúp Minh kiểm tra xem số N có tách được theo yêu cầu không."
        ),
        "requirement": (
            "Kiểm tra xem số tự nhiên N có thể biểu diễn thành tổng của hai số tự "
            "nhiên lẻ khác nhau hay không."
        ),
        "inputDesc": "Một dòng duy nhất chứa số tự nhiên N.",
        "outputDesc": "In ra YES nếu tách được, ngược lại in ra NO.",
        "constraints": "0 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 0 <= N <= 1 000.",
            "Subtest 2 (60%): 0 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "8",
                "explanation": (
                    "Số 8 có thể tách thành 1 + 7 hoặc 3 + 5. Cả hai cặp số này đều "
                    "gồm hai số tự nhiên lẻ và khác nhau hoàn toàn. Do đó Minh hoàn "
                    "thành được thử thách và đáp án là YES."
                ),
            },
            {
                "input": "2",
                "explanation": (
                    "Với N bằng 2, cách duy nhất viết thành tổng hai số lẻ là 1 + 1. "
                    "Tuy nhiên đề bài yêu cầu hai số lẻ phải khác nhau nên cách này "
                    "không hợp lệ. Vì vậy đáp án cho trường hợp này là NO."
                ),
            },
        ],
        "solution": (
            "# Đọc số tự nhiên N\n"
            "n = int(input())\n"
            "\n"
            "# Tổng hai số lẻ khác nhau nhỏ nhất là 1 + 3 = 4 và luôn là số chẵn\n"
            "if n >= 4 and n % 2 == 0:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8", 1),
            ("2", 1),
            ("0", 1),
            ("4", 1),
            ("15", 2),
            ("1000000", 2),
            ("999999", 2),
            ("1", 2),
            ("3", 2),
            ("654322", 2),
        ],
    },

    # 3. SH003
    {
        "id": "SH003",
        "title": "Xếp hàng hình chữ nhật",
        "filename": "XEPHANG.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhân dịp khai giảng tại Trường Tiểu học Huỳnh Ngọc Huệ, thầy tổng phụ "
            "trách tập hợp N học sinh khối 5 ra sân tập đồng diễn thể dục. Để đội hình "
            "trải rộng đẹp mắt trước khán đài, thầy muốn xếp toàn bộ N bạn thành một "
            "hình chữ nhật đầy đặn gồm a hàng ngang và b cột dọc sao cho số hàng luôn "
            "ít hơn số cột, đồng thời không bạn nào đứng lẻ ngoài hàng. Hai cách xếp "
            "khác nhau nếu số hàng của chúng khác nhau. Em hãy đếm giúp thầy xem có tất "
            "cả bao nhiêu cách xếp đội hình thỏa mãn."
        ),
        "requirement": (
            "Đếm số cặp số nguyên dương (a, b) thỏa mãn a < b và a * b = N."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số cách xếp đội hình hợp lệ.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Với 12 học sinh, các cặp ước dương (a, b) có a nhỏ hơn b và tích "
                    "bằng 12 gồm (1, 12), (2, 6) và (3, 4). Các cặp đảo ngược như "
                    "(4, 3) không thỏa mãn vì số hàng lớn hơn số cột. Tổng cộng có "
                    "3 cách xếp hợp lệ."
                ),
            },
            {
                "input": "16",
                "explanation": (
                    "Số 16 có các cặp ước nhân nhau bằng 16 là (1, 16), (2, 8) và "
                    "(4, 4). Cặp (4, 4) bị loại vì số hàng bằng số cột chứ không nhỏ "
                    "hơn số cột. Như vậy chỉ còn 2 cách xếp thỏa mãn điều kiện."
                ),
            },
        ],
        "solution": (
            "# Đọc tổng số học sinh N\n"
            "n = int(input())\n"
            "\n"
            "# Duyệt số hàng i sao cho i * i < n để đảm bảo i < n // i\n"
            "dem = 0\n"
            "i = 1\n"
            "while i * i < n:\n"
            "    if n % i == 0:\n"
            "        dem = dem + 1\n"
            "    i = i + 1\n"
            "\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12", 1),
            ("16", 1),
            ("1", 1),
            ("17", 1),
            ("36", 2),
            ("720", 2),
            ("1000000", 2),
            ("999983", 2),
            ("720720", 2),
            ("998001", 2),
        ],
    },

    # 4. SH004
    {
        "id": "SH004",
        "title": "Đèn lồng bên sông Hàn",
        "filename": "DENLONG.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị lễ hội pháo hoa quốc tế Đà Nẵng, ban quản lý đường Bạch Đằng "
            "ven sông Hàn treo một dãy đèn lồng đánh số liên tiếp từ L đến R. Để tạo "
            "điểm nhấn rực rỡ, những chiếc đèn có số hiệu chia hết cho A hoặc chia "
            "hết cho B được gắn thêm dải lụa vàng. Chiếc đèn có số hiệu chia hết cho "
            "cả A lẫn B cũng chỉ gắn đúng một dải lụa vàng. Em hãy tính xem từ đèn L "
            "đến đèn R cần dùng tất cả bao nhiêu dải lụa vàng."
        ),
        "requirement": (
            "Đếm số lượng số tự nhiên trong đoạn [L, R] chia hết cho A hoặc chia hết "
            "cho B."
        ),
        "inputDesc": (
            "Gồm 4 dòng, lần lượt là bốn số nguyên dương L, R, A và B."
        ),
        "outputDesc": "In ra một số nguyên duy nhất là số đèn được gắn dải lụa vàng.",
        "constraints": "1 <= L <= R <= 10^12; 1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^5; 1 <= A, B <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12; 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "1\n12\n2\n3",
                "explanation": (
                    "Trong đoạn từ 1 đến 12, các số chia hết cho 2 là 2, 4, 6, 8, "
                    "10, 12 gồm 6 số, còn các số chia hết cho 3 là 3, 6, 9, 12 gồm "
                    "4 số. Hai số 6 và 12 xuất hiện ở cả hai danh sách nên không tính "
                    "trùng hai lần. Tổng số đèn gắn dải lụa vàng là 6 + 4 - 2 = 8."
                ),
            },
            {
                "input": "10\n25\n4\n5",
                "explanation": (
                    "Từ 10 đến 25 có 4 số chia hết cho 4 là 12, 16, 20, 24 và 4 số "
                    "chia hết cho 5 là 10, 15, 20, 25. Số 20 chia hết cho cả 4 và 5 "
                    "nên chỉ được tính một lần. Số đèn được gắn dải lụa vàng bằng "
                    "4 + 4 - 1 = 7."
                ),
            },
        ],
        "solution": (
            "# Đọc đoạn [L, R] và hai số chia A, B\n"
            "l = int(input())\n"
            "r = int(input())\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "\n"
            "# Tìm ước chung lớn nhất của a và b để suy ra bội chung nhỏ nhất\n"
            "x = a\n"
            "y = b\n"
            "while y > 0:\n"
            "    du = x % y\n"
            "    x = y\n"
            "    y = du\n"
            "bcnn = (a // x) * b\n"
            "\n"
            "# Áp dụng nguyên lý bù trừ trên đoạn [l, r]\n"
            "dem_a = r // a - (l - 1) // a\n"
            "dem_b = r // b - (l - 1) // b\n"
            "dem_ab = r // bcnn - (l - 1) // bcnn\n"
            "print(dem_a + dem_b - dem_ab)"
        ),
        "starterCode": (
            "l = int(input())\n"
            "r = int(input())\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n12\n2\n3", 1),
            ("10\n25\n4\n5", 1),
            ("7\n7\n3\n5", 1),
            ("100\n100000\n6\n9", 1),
            ("1\n1000000000000\n2\n3", 2),
            ("500000000000\n1000000000000\n1000000\n999999", 2),
            ("1\n1000000000000\n1\n1000000", 2),
            ("123456789012\n987654321098\n12345\n67890", 2),
            ("999999999990\n1000000000000\n1000000\n500000", 2),
            ("100000000000\n1000000000000\n999983\n999979", 2),
        ],
    },

    # 5. SH005
    {
        "id": "SH005",
        "title": "Viên gạch khảm vỏ sò",
        "filename": "GACHVOSO.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dọc lối đi dạo ven bãi biển Mỹ Khê, các nghệ nhân lát một hàng dài những "
            "viên gạch đá được khắc số thứ tự liên tiếp từ L đến R. Bạn Khánh cùng gia "
            "đình đi dạo buổi sáng và phát hiện ra một quy luật trang trí rất đẹp mắt: "
            "những viên gạch mang số chính phương, tức là số bằng bình phương của một "
            "số nguyên dương, đều được khảm hình vỏ sò màu trắng. Khánh muốn biết trên "
            "đoạn lối đi từ viên gạch số L đến viên gạch số R có bao nhiêu viên gạch "
            "khảm vỏ sò."
        ),
        "requirement": (
            "Đếm số lượng số chính phương nằm trong đoạn từ L đến R (tính cả L và R)."
        ),
        "inputDesc": "Gồm 2 dòng, lần lượt là hai số nguyên dương L và R.",
        "outputDesc": "In ra một số nguyên là số lượng số chính phương trong đoạn [L, R].",
        "constraints": "1 <= L <= R <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^5.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^14.",
        ],
        "examples": [
            {
                "input": "4\n20",
                "explanation": (
                    "Các số chính phương nằm từ 4 đến 20 gồm 4 = 2 x 2, 9 = 3 x 3 và "
                    "16 = 4 x 4. Số 25 = 5 x 5 đã vượt quá 20 nên không được tính. "
                    "Như vậy đoạn này có đúng 3 viên gạch khảm vỏ sò."
                ),
            },
            {
                "input": "10\n50",
                "explanation": (
                    "Trong đoạn từ 10 đến 50, số chính phương nhỏ nhất là 16 = 4 x 4 "
                    "và lớn nhất là 49 = 7 x 7. Liệt kê đủ ta có bốn số là 16, 25, "
                    "36 và 49. Do đó có tất cả 4 viên gạch được khảm vỏ sò."
                ),
            },
        ],
        "solution": (
            "# Đọc hai đầu đoạn L và R\n"
            "l = int(input())\n"
            "r = int(input())\n"
            "\n"
            "# Tìm phần nguyên căn bậc hai của R bằng tìm kiếm nhị phân\n"
            "trai = 0\n"
            "phai = r\n"
            "can_r = 0\n"
            "while trai <= phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    if giua * giua <= r:\n"
            "        can_r = giua\n"
            "        trai = giua + 1\n"
            "    else:\n"
            "        phai = giua - 1\n"
            "\n"
            "# Tìm phần nguyên căn bậc hai của L - 1 bằng tìm kiếm nhị phân\n"
            "truoc = l - 1\n"
            "trai = 0\n"
            "phai = truoc\n"
            "can_truoc = 0\n"
            "while trai <= phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    if giua * giua <= truoc:\n"
            "        can_truoc = giua\n"
            "        trai = giua + 1\n"
            "    else:\n"
            "        phai = giua - 1\n"
            "\n"
            "print(can_r - can_truoc)"
        ),
        "starterCode": (
            "l = int(input())\n"
            "r = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n20", 1),
            ("10\n50", 1),
            ("2\n3", 1),
            ("1\n100000", 1),
            ("1\n100000000000000", 2),
            ("99999999999999\n100000000000000", 2),
            ("99999999999990\n99999999999999", 2),
            ("1000000000000\n9000000000000", 2),
            ("1234567890123\n98765432109876", 2),
            ("99999980000001\n100000000000000", 2),
        ],
    },

    # 6. CS001
    {
        "id": "CS001",
        "title": "Biến đổi vé may mắn",
        "filename": "VEMAYMAN.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại hội chợ sách thiếu nhi phường Thanh Khê, ban tổ chức quy ước một mã số "
            "được gọi là số may mắn nếu mọi chữ số của nó đều là chữ số 4 hoặc chữ số "
            "8. Bạn Hà nhận được một tấm thẻ ghi số nguyên dương N và được tham gia trò "
            "chơi chỉnh sửa mã số. Ở mỗi lượt bấm nút, Hà được tăng thêm 1 hoặc giảm "
            "đi 1 cho đúng một chữ số bất kỳ trên tấm thẻ. Em hãy giúp Hà tìm tổng số "
            "lượt bấm ít nhất để biến từng chữ số của N thành 4 hoặc 8."
        ),
        "requirement": (
            "Tính tổng số phép cộng 1 hoặc trừ 1 ít nhất để biến mọi chữ số của N "
            "thành chữ số 4 hoặc chữ số 8."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng số thao tác ít nhất.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "259",
                "explanation": (
                    "Chữ số 2 đổi thành 4 tốn 2 bước, chữ số 5 đổi thành 4 tốn 1 bước "
                    "và chữ số 9 đổi thành 8 tốn 1 bước. Mỗi chữ số đều chọn đích gần "
                    "hơn giữa 4 và 8. Tổng số lượt bấm ít nhất là 2 + 1 + 1 = 4."
                ),
            },
            {
                "input": "107",
                "explanation": (
                    "Chữ số 1 gần 4 hơn nên cần 3 bước, chữ số 0 cần 4 bước để thành "
                    "4 và chữ số 7 chỉ cần 1 bước để tăng lên 8. Cộng số bước của cả "
                    "ba chữ số lại ta có 3 + 4 + 1 = 8 lượt bấm."
                ),
            },
        ],
        "solution": (
            "# Đọc số N dưới dạng xâu để xét từng chữ số\n"
            "s = input().strip()\n"
            "tong_buoc = 0\n"
            "\n"
            "for ch in s:\n"
            "    cs = int(ch)\n"
            "    buoc_4 = abs(cs - 4)\n"
            "    buoc_8 = abs(cs - 8)\n"
            "    tong_buoc = tong_buoc + min(buoc_4, buoc_8)\n"
            "\n"
            "print(tong_buoc)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("259", 1),
            ("107", 1),
            ("48", 1),
            ("6", 1),
            ("484848", 2),
            ("1000000", 2),
            ("999999", 2),
            ("123456", 2),
            ("606060", 2),
            ("73915", 2),
        ],
    },

    # 7. CS002
    {
        "id": "CS002",
        "title": "Số bậc thang liền kề",
        "filename": "BACTHANG.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong chuyến tham quan Bảo tàng Điêu khắc Chăm ở trung tâm Đà Nẵng, bạn "
            "Thảo chú ý tới các tấm bảng đánh mã cổ vật và nảy ra một câu đố thú vị "
            "cho nhóm bạn cùng lớp. Thảo gọi một số tự nhiên có ít nhất hai chữ số là "
            "số bậc thang nếu mọi cặp hai chữ số đứng cạnh nhau trong số đó đều chênh "
            "lệch nhau đúng 1 đơn vị, có thể tăng thêm 1 hoặc giảm đi 1. Cho trước một "
            "mã số tự nhiên N, em hãy giúp nhóm bạn kiểm tra xem N có phải là số bậc "
            "thang hay không."
        ),
        "requirement": (
            "Kiểm tra xem mọi cặp hai chữ số đứng cạnh nhau của số tự nhiên N có "
            "chênh lệch đúng 1 đơn vị hay không."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N có ít nhất hai chữ số.",
        "outputDesc": "In ra YES nếu N là số bậc thang, ngược lại in ra NO.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "3454",
                "explanation": (
                    "Xét lần lượt từng cặp chữ số liền kề của 3454: hiệu giữa 3 và 4 "
                    "là 1, giữa 4 và 5 là 1, giữa 5 và 4 cũng bằng 1. Mọi cặp cạnh "
                    "nhau đều lệch đúng 1 đơn vị nên đáp án là YES."
                ),
            },
            {
                "input": "3543",
                "explanation": (
                    "Ngay ở cặp chữ số đầu tiên của 3543, hiệu giữa 3 và 5 bằng 2 "
                    "chứ không phải 1. Vì có một cặp cạnh nhau không thỏa mãn quy tắc "
                    "nên 3543 không phải số bậc thang, đáp án là NO."
                ),
            },
        ],
        "solution": (
            "# Đọc số N dưới dạng xâu ký tự\n"
            "s = input().strip()\n"
            "hop_le = True\n"
            "\n"
            "# Kiểm tra từng cặp chữ số đứng cạnh nhau\n"
            "for i in range(len(s) - 1):\n"
            "    hieu = abs(int(s[i]) - int(s[i + 1]))\n"
            "    if hieu != 1:\n"
            "        hop_le = False\n"
            "\n"
            "if hop_le:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("345", 1),
            ("354", 1),
            ("10", 1),
            ("99", 1),
            ("123456", 2),
            ("654321", 2),
            ("101010", 2),
            ("1000000", 2),
            ("898765", 2),
            ("456768", 2),
        ],
    },

    # 8. CS003
    {
        "id": "CS003",
        "title": "Tổng chữ số chẵn và lẻ",
        "filename": "CHANLECS.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Thư viện Khoa học Tổng hợp Đà Nẵng vừa nhập về nhiều đầu sách thiếu nhi "
            "mới có dán mã số tự nhiên N ở gáy sách. Chị thủ thư bày cho các bạn nhỏ "
            "một trò chơi sắp xếp nhanh bằng cách tách riêng các chữ số chẵn và các "
            "chữ số lẻ trong mã sách N. Sau khi tách, các bạn cần tính tổng giá trị "
            "của tất cả chữ số chẵn và tổng giá trị của tất cả chữ số lẻ. Nếu mã sách "
            "không có chữ số loại nào thì tổng của loại đó bằng 0. Em hãy viết chương "
            "trình tính giúp hai tổng này."
        ),
        "requirement": (
            "Tính tổng các chữ số chẵn và tổng các chữ số lẻ của số nguyên dương N."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "In ra 2 số nguyên trên một dòng, cách nhau bởi dấu cách: số thứ nhất là "
            "tổng các chữ số chẵn, số thứ hai là tổng các chữ số lẻ."
        ),
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "4725",
                "explanation": (
                    "Số 4725 có các chữ số chẵn là 4 và 2 nên tổng chữ số chẵn bằng "
                    "4 + 2 = 6. Các chữ số lẻ là 7 và 5 nên tổng chữ số lẻ bằng "
                    "7 + 5 = 12. Hai số cần tìm là 6 và 12."
                ),
            },
            {
                "input": "81369",
                "explanation": (
                    "Trong số 81369, hai chữ số chẵn là 8 và 6 cho tổng bằng "
                    "8 + 6 = 14. Ba chữ số lẻ là 1, 3 và 9 cho tổng bằng "
                    "1 + 3 + 9 = 13. Vì thế chương trình in ra 14 và 13."
                ),
            },
        ],
        "solution": (
            "# Đọc mã sách N\n"
            "n = int(input())\n"
            "tong_chan = 0\n"
            "tong_le = 0\n"
            "\n"
            "# Tách từng chữ số từ hàng đơn vị trở lên\n"
            "while n > 0:\n"
            "    cs = n % 10\n"
            "    if cs % 2 == 0:\n"
            "        tong_chan = tong_chan + cs\n"
            "    else:\n"
            "        tong_le = tong_le + cs\n"
            "    n = n // 10\n"
            "\n"
            "print(tong_chan, tong_le)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("472", 1),
            ("813", 1),
            ("246", 1),
            ("135", 1),
            ("1000000", 2),
            ("999999", 2),
            ("888888", 2),
            ("123456", 2),
            ("907050", 2),
            ("5", 2),
        ],
    },

    # 9. CS004
    {
        "id": "CS004",
        "title": "Đánh số kiện hàng",
        "filename": "KIENHANG.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại kho hàng cảng Tiên Sa Đà Nẵng, chú quản kho dùng máy in nhãn đánh "
            "số liên tiếp cho các kiện hàng từ 1 đến N, mỗi số không có chữ số 0 ở "
            "đầu. Sau khi in xong lô hàng, máy báo đã in đúng K lượt chữ số, ví dụ "
            "từ 1 đến 11 tốn 13 lượt. Chú quản kho muốn tìm lại số kiện hàng N của "
            "lô hàng đó. Nếu không tồn tại số nguyên dương N nào khớp đúng với K "
            "lượt in chữ số thì hãy báo 0."
        ),
        "requirement": (
            "Tìm số nguyên dương N sao cho khi viết các số liên tiếp từ 1 đến N tốn "
            "đúng K lượt chữ số; nếu không tồn tại thì in 0."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương K.",
        "outputDesc": "In ra số nguyên dương N tìm được, hoặc in 0 nếu không tồn tại.",
        "constraints": "1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 10^5.",
            "Subtest 2 (60%): 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "15",
                "explanation": (
                    "Các số từ 1 đến 9 có 1 chữ số nên tốn 9 lượt in. Còn lại "
                    "15 - 9 = 6 lượt in dùng cho các số có 2 chữ số, vừa đủ đánh "
                    "thêm 6 : 2 = 3 kiện hàng là 10, 11 và 12. Vậy N bằng 12."
                ),
            },
            {
                "input": "192",
                "explanation": (
                    "Đánh số từ 1 đến 9 tốn 9 chữ số, từ 10 đến 99 gồm 90 số tốn "
                    "thêm 180 chữ số, tổng cộng 189 chữ số. Số lượt còn dư là "
                    "192 - 189 = 3 lượt, vừa tròn cho số 100 có 3 chữ số. Do đó "
                    "tổng số kiện hàng N là 100."
                ),
            },
        ],
        "solution": (
            "# Đọc tổng số lượt in chữ số K\n"
            "k = int(input())\n"
            "\n"
            "# Xét từng nhóm số có cùng độ dài chữ số: 1, 2, 3, ...\n"
            "do_dai = 1\n"
            "so_luong = 9\n"
            "da_dem = 0\n"
            "\n"
            "while k > so_luong * do_dai:\n"
            "    k = k - so_luong * do_dai\n"
            "    da_dem = da_dem + so_luong\n"
            "    do_dai = do_dai + 1\n"
            "    so_luong = so_luong * 10\n"
            "\n"
            "# Phần dư K phải chia hết cho độ dài chữ số của nhóm hiện tại\n"
            "if k % do_dai == 0:\n"
            "    print(da_dem + k // do_dai)\n"
            "else:\n"
            "    print(0)"
        ),
        "starterCode": (
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("15", 1),
            ("192", 1),
            ("10", 1),
            ("9", 1),
            ("189", 2),
            ("190", 2),
            ("2889", 2),
            ("1000000000000", 2),
            ("988888888890", 2),
            ("8888888889", 2),
        ],
    },

    # 10. CS005
    {
        "id": "CS005",
        "title": "Thu gọn một chữ số",
        "filename": "THUGONSO.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt câu lạc bộ Toán tuổi thơ phường Hải Châu, cô giáo giới "
            "thiệu trò chơi thu gọn số trên bảng trắng. Bắt đầu từ một số nguyên dương "
            "N, mỗi bước học sinh phải cộng tất cả các chữ số của số hiện tại để nhận "
            "được một số mới thay thế. Trò chơi lặp đi lặp lại bước cộng đó cho đến "
            "khi số trên bảng chỉ còn đúng một chữ số thì dừng lại. Nếu ban đầu N đã "
            "chỉ có một chữ số thì không cần thực hiện bước nào. Em hãy đếm số bước "
            "cộng cần thực hiện."
        ),
        "requirement": (
            "Đếm số bước lặp tính tổng các chữ số của N cho đến khi thu được số có "
            "đúng một chữ số."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số bước cộng cần thực hiện.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "58",
                "explanation": (
                    "Ở bước 1, cộng các chữ số của 58 ta được 5 + 8 = 13. Vì 13 vẫn "
                    "còn hai chữ số nên bước 2 cộng tiếp 1 + 3 = 4 rồi dừng lại. "
                    "Tổng cộng cần thực hiện 2 bước."
                ),
            },
            {
                "input": "9875",
                "explanation": (
                    "Bước 1 tính 9 + 8 + 7 + 5 = 29, bước 2 tính 2 + 9 = 11 và bước "
                    "3 tính 1 + 1 = 2. Khi thu được số 2 chỉ gồm một chữ số thì quá "
                    "trình kết thúc. Vậy số bước cần thực hiện là 3."
                ),
            },
        ],
        "solution": (
            "# Đọc số nguyên dương N\n"
            "n = int(input())\n"
            "so_buoc = 0\n"
            "\n"
            "# Lặp cộng các chữ số chừng nào số vẫn còn ít nhất hai chữ số\n"
            "while n >= 10:\n"
            "    tong = 0\n"
            "    tam = n\n"
            "    while tam > 0:\n"
            "        tong = tong + tam % 10\n"
            "        tam = tam // 10\n"
            "    n = tong\n"
            "    so_buoc = so_buoc + 1\n"
            "\n"
            "print(so_buoc)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("58", 1),
            ("987", 1),
            ("7", 1),
            ("19", 1),
            ("99", 2),
            ("1000000", 2),
            ("999999", 2),
            ("199999", 2),
            ("876543", 2),
            ("10", 2),
        ],
    },

    # 11. DS001
    {
        "id": "DS001",
        "title": "Xếp sỏi bậc thang",
        "filename": "XEPSOI.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Khi cùng ba mẹ đi dạo trên bán đảo Sơn Trà, bạn Nam nhặt sỏi xếp thành "
            "từng hàng tăng dần rất đều. Hàng thứ 1 có 2 viên, hàng thứ 2 có 5 viên, "
            "hàng thứ 3 có 9 viên, hàng thứ 4 có 14 viên và hàng thứ 5 có 20 viên. "
            "Số sỏi tăng thêm giữa hai hàng liên tiếp lần lượt là 3, 4, 5, 6 rồi cứ "
            "tăng thêm 1 ở mỗi hàng tiếp theo. Nam muốn biết nếu xếp tới hàng thứ N "
            "thì hàng đó có bao nhiêu viên sỏi."
        ),
        "requirement": (
            "Cho dãy số 2, 5, 9, 14, 20 và tiếp tục theo quy luật hiệu hai số liên "
            "tiếp tăng dần 3, 4, 5, 6; hãy tìm số hạng thứ N của dãy."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số hạng thứ N của dãy.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Bắt đầu từ số hạng thứ 1 là 2, ta lần lượt cộng 3 được 5, cộng "
                    "4 được 9 và cộng 5 được 14. Như vậy hàng thứ 4 có đúng 14 viên "
                    "sỏi."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Hàng thứ 5 đã có 20 viên sỏi sau khi cộng 6 từ hàng thứ 4. Sang "
                    "hàng thứ 6, số viên sỏi tăng thêm 7 nên bằng 20 + 7 = 27 viên. "
                    "Số hạng thứ 6 của dãy là 27."
                ),
            },
        ],
        "solution": (
            "# Đọc vị trí N cần tìm\n"
            "n = int(input())\n"
            "\n"
            "# Số hạng thứ N bằng 2 + 3 + 4 + ... + (N + 1) = N * (N + 3) // 2\n"
            "so_hang = n * (n + 3) // 2\n"
            "print(so_hang)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4", 1),
            ("6", 1),
            ("1", 1),
            ("10", 1),
            ("100", 2),
            ("1000", 2),
            ("12345", 2),
            ("500000", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 12. DS002
    {
        "id": "DS002",
        "title": "Cộng đuôi tạo dãy số",
        "filename": "CONGDUOI.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ sinh hoạt toán học ở lớp 4B phường Cẩm Lệ, cô giáo viết lên bảng "
            "số hạng đầu tiên là số nguyên dương A. Quy luật tạo dãy rất đơn giản: để "
            "viết số hạng tiếp theo, học sinh lấy số hiện tại cộng thêm chính chữ số "
            "tận cùng của nó. Chẳng hạn từ số 13 ta cộng thêm 3 để được 16, rồi từ 16 "
            "cộng thêm 6 để được 22. Cô đố cả lớp tìm thật nhanh giá trị của số hạng "
            "thứ N trong dãy số này mà không cần ngồi cộng tay từng bước một."
        ),
        "requirement": (
            "Cho số hạng thứ nhất là A và quy luật mỗi bước cộng thêm chữ số hàng đơn "
            "vị vào chính số đó; hãy tìm số hạng thứ N."
        ),
        "inputDesc": (
            "Gồm 2 dòng, dòng đầu chứa số nguyên dương A và dòng sau chứa số nguyên "
            "dương N."
        ),
        "outputDesc": "In ra số hạng thứ N của dãy.",
        "constraints": "1 <= A, N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, N <= 1 000.",
            "Subtest 2 (60%): 1 <= A, N <= 10^6.",
        ],
        "examples": [
            {
                "input": "13\n5",
                "explanation": (
                    "Số thứ 1 là 13, cộng 3 được số thứ 2 là 16, cộng 6 được số thứ "
                    "3 là 22. Tiếp tục cộng 2 được số thứ 4 là 24 và cộng 4 được số "
                    "thứ 5 là 28. Do đó giá trị cần tìm là 28."
                ),
            },
            {
                "input": "15\n4",
                "explanation": (
                    "Bắt đầu từ số thứ 1 là 15, cộng thêm 5 ta được số thứ 2 là 20. "
                    "Vì chữ số tận cùng của 20 bằng 0 nên số thứ 3 và số thứ 4 đều "
                    "giữ nguyên là 20. Số hạng thứ 4 của dãy bằng 20."
                ),
            },
        ],
        "solution": (
            "# Đọc số đầu tiên A và vị trí N\n"
            "a = int(input())\n"
            "n = int(input())\n"
            "con_lai = n - 1\n"
            "\n"
            "# Thực hiện vài bước đầu cho đến khi tận cùng là 0 hoặc 2\n"
            "while con_lai > 0 and a % 10 != 0 and a % 10 != 2:\n"
            "    a = a + a % 10\n"
            "    con_lai = con_lai - 1\n"
            "\n"
            "# Từ tận cùng 2, mỗi chu kỳ 4 bước (2->4->8->6->2) tăng đúng 20\n"
            "if a % 10 == 2 and con_lai >= 4:\n"
            "    so_chu_ky = con_lai // 4\n"
            "    a = a + so_chu_ky * 20\n"
            "    con_lai = con_lai % 4\n"
            "\n"
            "# Thực hiện nốt các bước dư còn lại\n"
            "while con_lai > 0 and a % 10 != 0:\n"
            "    a = a + a % 10\n"
            "    con_lai = con_lai - 1\n"
            "\n"
            "print(a)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("13\n5", 1),
            ("15\n4", 1),
            ("10\n100", 1),
            ("7\n1", 1),
            ("1\n1000000", 2),
            ("999999\n1000000", 2),
            ("25\n999999", 2),
            ("42\n500001", 2),
            ("888888\n777777", 2),
            ("1000000\n1000000", 2),
        ],
    },

    # 13. DS003
    {
        "id": "DS003",
        "title": "Tổng khối lẻ và khối chẵn",
        "filename": "TONGLECHAN.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trước ngày Hội khỏe Phù Đổng phường Liên Chiểu, ban tổ chức phát áo thi đấu "
            "đánh số thứ tự liên tiếp từ 1 đến N cho N vận động viên nhí. Khi diễu hành "
            "qua lễ đài, tất cả các bạn mang số áo lẻ đi thành khối bên trái, còn các "
            "bạn mang số áo chẵn đi thành khối bên phải. Bạn Quân phụ trách bảng điểm "
            "muốn tính riêng tổng các số áo của khối bên trái và tổng các số áo của "
            "khối bên phải để làm mã kiểm tra. Em hãy tính giúp Quân hai tổng này."
        ),
        "requirement": (
            "Tính tổng các số lẻ từ 1 đến N và tổng các số chẵn từ 1 đến N."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "In ra 2 số nguyên trên một dòng, cách nhau bởi dấu cách: số thứ nhất là "
            "tổng các số lẻ, số thứ hai là tổng các số chẵn."
        ),
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Từ 1 đến 5 có các số lẻ là 1, 3, 5 nên tổng số lẻ bằng "
                    "1 + 3 + 5 = 9. Các số chẵn là 2 và 4 nên tổng số chẵn bằng "
                    "2 + 4 = 6. Hai giá trị cần in ra là 9 và 6."
                ),
            },
            {
                "input": "8",
                "explanation": (
                    "Trong phạm vi từ 1 đến 8, bốn số lẻ 1, 3, 5, 7 có tổng là 16. "
                    "Bốn số chẵn 2, 4, 6, 8 có tổng là 20. Như vậy chương trình cho "
                    "ra hai số 16 và 20."
                ),
            },
        ],
        "solution": (
            "# Đọc số lượng vận động viên N\n"
            "n = int(input())\n"
            "\n"
            "# Số lượng số lẻ là (n + 1) // 2, tổng của chúng bằng bình phương số lượng\n"
            "so_le = (n + 1) // 2\n"
            "tong_le = so_le * so_le\n"
            "\n"
            "# Số lượng số chẵn là n // 2, tổng của chúng bằng so_chan * (so_chan + 1)\n"
            "so_chan = n // 2\n"
            "tong_chan = so_chan * (so_chan + 1)\n"
            "\n"
            "print(tong_le, tong_chan)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("8", 1),
            ("1", 1),
            ("2", 1),
            ("100", 2),
            ("999", 2),
            ("10000", 2),
            ("123456", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 14. DS004
    {
        "id": "DS004",
        "title": "Dãy số lọc bội đặc biệt",
        "filename": "LOCBOI.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong vòng thi Tin học trẻ tại Cung Thiếu nhi Đà Nẵng, màn hình hiển thị "
            "dãy các số nguyên dương tăng dần 1, 2, 3 rồi kéo dài mãi. Ban giám khảo "
            "cho robot xóa khỏi dãy mọi số chia hết cho 4, chia hết cho 5 hoặc chia "
            "hết cho 6. Những số còn lại được ghép sát nhau theo thứ tự tăng dần: "
            "1, 2, 3, 7, 9, 11 và tiếp tục. Em hãy giúp đội thi tìm số đứng ở vị trí "
            "thứ N trong dãy mới đó."
        ),
        "requirement": (
            "Tìm số nguyên dương thứ N không chia hết cho 4, không chia hết cho 5 và "
            "không chia hết cho 6."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số hạng thứ N của dãy các số còn lại.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Bắt đầu từ 1, các số 1, 2, 3 được giữ lại, tiếp theo 4, 5, 6 bị "
                    "loại hết. Số 7 được giữ lại, số 8 chia hết cho 4 nên bị loại và "
                    "số 9 được giữ lại. Đếm đủ 5 số đầu tiên 1, 2, 3, 7, 9 ta thấy "
                    "số thứ 5 là 9."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Tiếp nối sau 9, các số hợp lệ tiếp theo lần lượt là 11, 13, 14, "
                    "17 và 19 vì 10, 12, 15, 16, 18 đều chia hết cho ít nhất một "
                    "trong ba số 4, 5, 6. Do đó số đứng ở vị trí thứ 10 là 19."
                ),
            },
        ],
        "solution": (
            "# Đọc vị trí N cần tìm\n"
            "n = int(input())\n"
            "\n"
            "# BCNN(4, 5, 6) = 60 nên quy luật lọc lặp lại đúng sau mỗi 60 số\n"
            "hop_le = []\n"
            "for x in range(1, 61):\n"
            "    if x % 4 != 0 and x % 5 != 0 and x % 6 != 0:\n"
            "        hop_le.append(x)\n"
            "\n"
            "so_trong_nhom = len(hop_le)\n"
            "nhom = (n - 1) // so_trong_nhom\n"
            "vi_tri = (n - 1) % so_trong_nhom\n"
            "print(nhom * 60 + hop_le[vi_tri])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5", 1),
            ("10", 1),
            ("1", 1),
            ("32", 1),
            ("33", 2),
            ("10000", 2),
            ("1000000", 2),
            ("1234567890", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },

    # 15. CK001
    {
        "id": "CK001",
        "title": "Đèn giao thông ngã tư",
        "filename": "DENGIAOTHONG.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Mỗi sáng trên đường đi học qua ngã tư Điện Biên Phủ ở phường Thanh Khê, bạn "
            "Huy đều quan sát trụ đèn giao thông đổi màu rất đúng nhịp. Mỗi chu kỳ đèn "
            "bắt đầu bằng đèn Xanh sáng liên tục trong G giây, sau đó chuyển sang đèn "
            "Vàng sáng trong Y giây, tiếp theo là đèn Đỏ sáng trong R giây rồi lập tức "
            "quay lại đèn Xanh như ban đầu. Giả sử giây thứ 1 là giây đầu tiên đèn "
            "Xanh vừa bật sáng. Em hãy giúp Huy xác định xem tại giây thứ T, trụ đèn "
            "đang hiển thị màu gì."
        ),
        "requirement": (
            "Xác định màu của đèn giao thông tại giây thứ T (in XANH, VANG hoặc DO)."
        ),
        "inputDesc": (
            "Gồm 4 dòng, lần lượt là bốn số nguyên dương G, Y, R và T."
        ),
        "outputDesc": (
            "In ra một xâu viết hoa không dấu là XANH, VANG hoặc DO."
        ),
        "constraints": "1 <= G, Y, R <= 1 000; 1 <= T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= G, Y, R <= 100; 1 <= T <= 1 000.",
            "Subtest 2 (60%): 1 <= G, Y, R <= 1 000; 1 <= T <= 10^6.",
        ],
        "examples": [
            {
                "input": "30\n5\n25\n33",
                "explanation": (
                    "Một chu kỳ đèn kéo dài 30 + 5 + 25 = 60 giây. Từ giây 1 đến giây "
                    "30 là màu Xanh, từ giây 31 đến giây 35 là màu Vàng. Giây thứ 33 "
                    "rơi đúng vào khoảng màu Vàng nên chương trình in ra VANG."
                ),
            },
            {
                "input": "20\n3\n17\n38",
                "explanation": (
                    "Chu kỳ đèn có tổng thời gian là 20 + 3 + 17 = 40 giây, trong đó "
                    "đèn Xanh hết ở giây 20 và đèn Vàng hết ở giây 23. Từ giây 24 đến "
                    "giây 40 đèn sáng màu Đỏ nên tại giây 38 kết quả là DO."
                ),
            },
        ],
        "solution": (
            "# Đọc thời gian ba màu đèn và thời điểm T\n"
            "g = int(input())\n"
            "y = int(input())\n"
            "r = int(input())\n"
            "t = int(input())\n"
            "\n"
            "# Quy thời điểm T về vị trí từ 1 đến hết một chu kỳ\n"
            "chu_ky = g + y + r\n"
            "vi_tri = (t - 1) % chu_ky + 1\n"
            "\n"
            "if vi_tri <= g:\n"
            "    print(\"XANH\")\n"
            "elif vi_tri <= g + y:\n"
            "    print(\"VANG\")\n"
            "else:\n"
            "    print(\"DO\")"
        ),
        "starterCode": (
            "g = int(input())\n"
            "y = int(input())\n"
            "r = int(input())\n"
            "t = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("30\n5\n25\n33", 1),
            ("20\n3\n17\n38", 1),
            ("10\n2\n8\n20", 1),
            ("10\n2\n8\n21", 1),
            ("1\n1\n1\n1000000", 2),
            ("500\n100\n400\n999600", 2),
            ("500\n100\n400\n999501", 2),
            ("1000\n1000\n1000\n1000000", 2),
            ("45\n5\n30\n800000", 2),
            ("25\n4\n21\n999975", 2),
        ],
    },

    # 16. CK002
    {
        "id": "CK002",
        "title": "Nhảy ô quanh vòng tròn",
        "filename": "NHAYVONG.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Buổi chiều tại công viên 29/3, nhóm học sinh Trường Tiểu học Huỳnh Ngọc Huệ "
            "Huệ vẽ một vòng tròn gồm M ô đánh số liên tiếp từ 1 đến M theo chiều kim "
            "đồng hồ, ngay sau ô M quay lại ô 1. Bạn Tùng đứng xuất phát tại ô số 1. "
            "Mỗi lần nhảy, nếu Tùng đang đứng ở ô mang số x thì bạn sẽ nhảy tiến thêm "
            "đúng x bước theo chiều kim đồng hồ để tới ô mới. Em hãy tính giúp nhóm "
            "bạn xem sau đúng K lần nhảy, Tùng đang dừng chân tại ô số mấy."
        ),
        "requirement": (
            "Cho vòng tròn M ô đánh số 1 đến M, xuất phát ở ô 1 và mỗi lượt từ ô x "
            "nhảy tiến thêm x bước; tìm số hiệu ô đứng sau K lần nhảy."
        ),
        "inputDesc": (
            "Gồm 2 dòng, dòng đầu là số ô M và dòng sau là số lần nhảy K."
        ),
        "outputDesc": "In ra số hiệu ô mà bạn Tùng đứng sau K lần nhảy.",
        "constraints": "2 <= M <= 500; 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M <= 100; 1 <= K <= 1 000.",
            "Subtest 2 (60%): 2 <= M <= 500; 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n6",
                "explanation": (
                    "Trên vòng tròn 5 ô, xuất phát từ ô 1 ta lần lượt nhảy tới các ô "
                    "2, 4, 3, 1 rồi lặp lại 2, 4. Như vậy lần nhảy thứ 5 dừng ở ô 2 "
                    "và lần nhảy thứ 6 dừng ở ô 4. Đáp án là 4."
                ),
            },
            {
                "input": "6\n5",
                "explanation": (
                    "Với 6 ô, từ ô 1 nhảy 1 bước tới ô 2, nhảy 2 bước tới ô 4, nhảy "
                    "4 bước quay lại ô 2, rồi lại sang 4 và về 2. Đếm đủ 5 lần nhảy "
                    "ta thấy bạn Tùng dừng tại ô số 2."
                ),
            },
        ],
        "solution": (
            "# Đọc số ô M và số lần nhảy K\n"
            "m = int(input())\n"
            "k = int(input())\n"
            "\n"
            "# Lưu thời điểm lần đầu tiên đặt chân tới từng ô để phát hiện chu kỳ\n"
            "da_tham = [-1] * (m + 1)\n"
            "lich_su = []\n"
            "o = 1\n"
            "buoc = 0\n"
            "\n"
            "while buoc < k and da_tham[o] == -1:\n"
            "    da_tham[o] = buoc\n"
            "    lich_su.append(o)\n"
            "    o = (o + o - 1) % m + 1\n"
            "    buoc = buoc + 1\n"
            "\n"
            "if buoc == k:\n"
            "    print(o)\n"
            "else:\n"
            "    bat_dau = da_tham[o]\n"
            "    do_dai_ck = buoc - bat_dau\n"
            "    vi_tri = bat_dau + (k - bat_dau) % do_dai_ck\n"
            "    print(lich_su[vi_tri])"
        ),
        "starterCode": (
            "m = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n6", 1),
            ("6\n5", 1),
            ("4\n10", 1),
            ("2\n1", 1),
            ("500\n1000000", 2),
            ("499\n999999", 2),
            ("256\n1000000", 2),
            ("389\n654321", 2),
            ("497\n123456", 2),
            ("500\n3", 2),
        ],
    },

    # 17. CK003
    {
        "id": "CK003",
        "title": "Đoạn chữ trên dây cờ",
        "filename": "DAYCO.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Để trang trí sân trường cho ngày hội thiếu nhi phường Thanh Khê, các anh "
            "chị đoàn viên căng một dây cờ tam giác rất dài dọc khắp hành lang. Trên "
            "mỗi lá cờ in một chữ cái in hoa theo đúng mẫu chữ S lặp đi lặp lại không "
            "ngừng, ví dụ mẫu DANANG sẽ tạo ra dãy DANANGDANANGDANANG kéo dài mãi. "
            "Bạn Chi đứng nhìn từ vị trí lá cờ thứ P, tính từ lá cờ đầu tiên là vị trí "
            "1, và chép liền mạch K chữ cái liên tiếp nhau. Em hãy tìm đoạn chữ Chi "
            "chép được."
        ),
        "requirement": (
            "Cho mẫu xâu S lặp vô hạn; in ra đúng K ký tự liên tiếp bắt đầu từ vị trí "
            "thứ P (tính từ 1)."
        ),
        "inputDesc": (
            "Gồm 3 dòng: dòng 1 là xâu mẫu S chỉ gồm chữ cái in hoa không dấu, dòng "
            "2 là vị trí bắt đầu P, dòng 3 là số ký tự K cần in."
        ),
        "outputDesc": "In ra xâu gồm đúng K chữ cái đọc được trên dây cờ.",
        "constraints": "1 <= |S| <= 100; 1 <= P <= 10^6; 1 <= K <= 50.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 20; 1 <= P <= 1 000; 1 <= K <= 20.",
            "Subtest 2 (60%): 1 <= |S| <= 100; 1 <= P <= 10^6; 1 <= K <= 50.",
        ],
        "examples": [
            {
                "input": "DANANG\n4\n5",
                "explanation": (
                    "Viết lặp mẫu DANANG ta được DANANGDANANG. Ký tự ở vị trí thứ 4 "
                    "là A, bốn ký tự tiếp theo lần lượt là N, G, D và A. Ghép lại ta "
                    "thu được đoạn chữ ANGDA."
                ),
            },
            {
                "input": "VIET\n7\n6",
                "explanation": (
                    "Dãy cờ lặp từ mẫu VIET có dạng VIETVIETVIET. Đếm tới vị trí thứ "
                    "7 là chữ E, lấy đủ 6 ký tự liên tiếp từ vị trí này gồm E, T, V, "
                    "I, E và T. Do đó đoạn chữ cần in là ETVIET."
                ),
            },
        ],
        "solution": (
            "# Đọc mẫu chữ S, vị trí bắt đầu P và độ dài K\n"
            "s = input().strip()\n"
            "p = int(input())\n"
            "k = int(input())\n"
            "\n"
            "do_dai = len(s)\n"
            "kq = \"\"\n"
            "for i in range(k):\n"
            "    chi_so = (p - 1 + i) % do_dai\n"
            "    kq = kq + s[chi_so]\n"
            "\n"
            "print(kq)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "p = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("DANANG\n4\n5", 1),
            ("VIET\n7\n6", 1),
            ("A\n100\n5", 1),
            ("HOIAN\n1\n10", 1),
            ("HUYNHNGOCHUE\n1000000\n50", 2),
            ("SONGHA\n999999\n25", 2),
            ("CAURONGDANANG\n500000\n40", 2),
            ("BANAHILLS\n123456\n50", 2),
            ("MYKHEBEACH\n777777\n1", 2),
            ("TINHOCTREBANGAMOTDANANG\n987654\n45", 2),
        ],
    },

    # 18. CK004
    {
        "id": "CK004",
        "title": "Con lắc đồng hồ Bà Nà",
        "filename": "CONLAC.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại quảng trường trên đỉnh Bà Nà, có một mô hình đồng hồ quả lắc khổng "
            "lồ với M vạch chia đánh số liên tiếp từ 1 đến M. Quả lắc đung đưa qua lại "
            "đều đặn theo đúng nhịp từng bước: bước 1 chỉ vạch 1, bước 2 chỉ vạch 2, "
            "cứ tiến dần tới vạch M rồi lập tức đảo chiều lùi về M - 1, lùi tiếp tới "
            "vạch 1 và lại tiến lên vạch 2. Bạn Phúc đứng xem rất thích thú và muốn "
            "tính trước xem tới đúng bước thứ N thì quả lắc đang dừng ở vạch số mấy."
        ),
        "requirement": (
            "Tìm số hiệu vạch mà quả lắc chỉ tới ở bước thứ N trên dãy dao động qua "
            "lại từ 1 đến M rồi quay về 1."
        ),
        "inputDesc": (
            "Gồm 2 dòng, dòng đầu là số vạch M và dòng sau là số thứ tự bước N."
        ),
        "outputDesc": "In ra số hiệu vạch tại bước thứ N.",
        "constraints": "2 <= M <= 10^9; 1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M <= 1 000; 1 <= N <= 10^4.",
            "Subtest 2 (60%): 2 <= M <= 10^9; 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "4\n6",
                "explanation": (
                    "Với 4 vạch, quả lắc lần lượt đi qua các vạch 1, 2, 3, 4 rồi quay "
                    "lại 3 và 2. Đếm đủ 6 bước ta thấy bước thứ 6 quả lắc nằm ngay "
                    "tại vạch số 2."
                ),
            },
            {
                "input": "5\n12",
                "explanation": (
                    "Với 5 vạch, một chu kỳ đầy đủ gồm 8 bước là 1, 2, 3, 4, 5, 4, 3 "
                    "và 2. Sau 8 bước quả lắc bắt đầu chu kỳ mới ở bước thứ 9 là 1, "
                    "bước 10 là 2, bước 11 là 3 và bước 12 dừng ở vạch 4."
                ),
            },
        ],
        "solution": (
            "# Đọc số vạch M và bước thứ N\n"
            "m = int(input())\n"
            "n = int(input())\n"
            "\n"
            "# Một chu kỳ đi từ 1 lên M rồi lùi về 2 gồm đúng 2 * M - 2 bước\n"
            "chu_ky = 2 * m - 2\n"
            "du = (n - 1) % chu_ky\n"
            "\n"
            "if du < m:\n"
            "    print(du + 1)\n"
            "else:\n"
            "    print(2 * m - 1 - du)"
        ),
        "starterCode": (
            "m = int(input())\n"
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n6", 1),
            ("5\n12", 1),
            ("2\n1", 1),
            ("2\n10000", 1),
            ("1000000000\n1000000000", 2),
            ("1000000000\n1000000001", 2),
            ("1000000000\n1000000000000000", 2),
            ("999999999\n999999999999999", 2),
            ("123456789\n987654321012345", 2),
            ("3\n1000000000000000", 2),
        ],
    },

    # 19. XK001
    {
        "id": "XK001",
        "title": "Đếm ký tự mật khẩu",
        "filename": "MATKHAU.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong tiết Tin học tại phòng máy Trường Tiểu học Huỳnh Ngọc Huệ, cô giáo "
            "hướng dẫn học sinh đặt mật khẩu mạnh để bảo vệ tài khoản học trực tuyến. "
            "Một mật khẩu tốt thường kết hợp đủ chữ cái in hoa, chữ cái in thường và "
            "chữ số, đôi khi còn có thêm ký tự đặc biệt như dấu gạch dưới hoặc dấu "
            "chấm than. Để giúp các bạn tự kiểm tra mật khẩu của mình, cô giao bài tập "
            "nhập vào một xâu ký tự S và đếm xem có bao nhiêu chữ cái in hoa, bao nhiêu "
            "chữ cái in thường và bao nhiêu chữ số."
        ),
        "requirement": (
            "Đếm số lượng chữ cái tiếng Anh in hoa (A đến Z), chữ cái in thường "
            "(a đến z) và chữ số (0 đến 9) trong xâu S."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu ký tự S không rỗng.",
        "outputDesc": (
            "In ra 3 số nguyên trên một dòng, cách nhau bởi dấu cách: số chữ cái in "
            "hoa, số chữ cái in thường và số chữ số."
        ),
        "constraints": "1 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "DaNang2026#",
                "explanation": (
                    "Trong xâu DaNang2026# có 2 chữ cái in hoa là D và N, 4 chữ cái "
                    "in thường là a, a, n, g và 4 chữ số là 2, 0, 2, 6. Ký tự # không "
                    "thuộc ba nhóm trên nên bỏ qua, ba số thu được là 2, 4 và 4."
                ),
            },
            {
                "input": "THT_A_25A",
                "explanation": (
                    "Xâu THT_A_25A gồm 5 chữ cái in hoa là T, H, T, A, A, không có "
                    "chữ cái in thường nào và có 2 chữ số là 2, 5. Hai dấu gạch dưới "
                    "không được đếm nên ba số cần in là 5, 0 và 2."
                ),
            },
        ],
        "solution": (
            "# Đọc xâu mật khẩu S\n"
            "s = input()\n"
            "hoa = 0\n"
            "thuong = 0\n"
            "so = 0\n"
            "\n"
            "# Duyệt từng ký tự và phân loại\n"
            "for ch in s:\n"
            "    if 'A' <= ch <= 'Z':\n"
            "        hoa = hoa + 1\n"
            "    elif 'a' <= ch <= 'z':\n"
            "        thuong = thuong + 1\n"
            "    elif '0' <= ch <= '9':\n"
            "        so = so + 1\n"
            "\n"
            "print(hoa, thuong, so)"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("DaNang2026!", 1),
            ("THT_A_25A", 1),
            ("abcxyz", 1),
            ("!!!@@@", 1),
            ("HuynhNgocHue_ThanhKhe_DaNang_2026", 2),
            ("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz", 2),
            ("A" * 500 + "b" * 700 + "9" * 300 + "#" * 100, 2),
            ("CauRong-SongHan-MyKhe-9999", 2),
            ("Zz09!@#Aa18", 2),
            ("aB1_" * 1000, 2),
        ],
    },

    # 20. XK002
    {
        "id": "XK002",
        "title": "Giải mã mật thư số",
        "filename": "MATTHUSO.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trong trại hè ở Hòa Phú Thành, đội bạn Khôi nhận được xâu mật thư S chỉ "
            "gồm chữ thường và chữ số, chữ số đầu tiên luôn khác 0. Đội cần giải ba "
            "manh mối: dòng đầu là số ghép mọi chữ số trong S; dòng hai là số lớn "
            "nhất chia hết cho 5 thu được bằng cách cắt bỏ phần đuôi số vừa ghép tới "
            "chữ số 0 hoặc 5 cuối cùng, không có thì ghi KHONG; dòng ba là tổng các "
            "số tự nhiên liên tiếp trong S."
        ),
        "requirement": (
            "Từ xâu S, in ra 3 dòng: số ghép từ mọi chữ số, số lớn nhất chia hết cho "
            "5 bằng cách cắt đuôi số vừa ghép (hoặc KHONG), và tổng các số tự nhiên "
            "liên tiếp xuất hiện trong S."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa xâu S gồm chữ cái thường và chữ số, trong đó chữ "
            "số đầu tiên xuất hiện luôn khác 0."
        ),
        "outputDesc": (
            "Gồm 3 dòng tương ứng với ba manh mối theo đúng thứ tự đề bài yêu cầu."
        ),
        "constraints": "1 <= |S| <= 500.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 50.",
            "Subtest 2 (60%): 1 <= |S| <= 500.",
        ],
        "examples": [
            {
                "input": "ab12c50d3",
                "explanation": (
                    "Ghép tất cả chữ số trong xâu theo thứ tự ta được 12503. Cắt bỏ "
                    "chữ số 3 ở cuối để giữ đến chữ số 0 cuối cùng sẽ cho số lớn nhất "
                    "chia hết cho 5 là 1250. Ba cụm số liên tiếp là 12, 50 và 3 có "
                    "tổng bằng 12 + 50 + 3 = 65."
                ),
            },
            {
                "input": "x7y24z9",
                "explanation": (
                    "Ghép toàn bộ chữ số trong xâu ta thu được số 7249. Vì số này "
                    "không chứa chữ số 0 hay 5 nào nên dòng thứ hai phải in KHONG. "
                    "Tổng ba cụm số liên tiếp là 7 + 24 + 9 = 40."
                ),
            },
        ],
        "solution": (
            "# Đọc xâu mật thư S\n"
            "s = input().strip()\n"
            "ghep = \"\"\n"
            "tong = 0\n"
            "so_dang_doc = 0\n"
            "\n"
            "# Duyệt xâu để vừa ghép chữ số vừa cộng từng cụm số liên tiếp\n"
            "for ch in s:\n"
            "    if '0' <= ch <= '9':\n"
            "        ghep = ghep + ch\n"
            "        so_dang_doc = so_dang_doc * 10 + int(ch)\n"
            "    else:\n"
            "        tong = tong + so_dang_doc\n"
            "        so_dang_doc = 0\n"
            "tong = tong + so_dang_doc\n"
            "\n"
            "# Tìm vị trí cuối cùng của chữ số 0 hoặc 5 trong số đã ghép\n"
            "cuoi = -1\n"
            "for i in range(len(ghep)):\n"
            "    if ghep[i] == '0' or ghep[i] == '5':\n"
            "        cuoi = i\n"
            "\n"
            "print(ghep)\n"
            "if cuoi == -1:\n"
            "    print(\"KHONG\")\n"
            "else:\n"
            "    print(ghep[:cuoi + 1])\n"
            "print(tong)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("ab12c50d3", 1),
            ("x7y24z9", 1),
            ("5", 1),
            ("a5b0c0d", 1),
            ("danang2026mykhe150sontra987", 2),
            ("123456789a987654321b50c12", 2),
            ("p9q8r7s6t4u3v2w1", 2),
            ("a100b200c300d405e999", 2),
            ("k85m0007n321p45q6", 2),
            ("h12a34b56c78d90e" * 10, 2),
        ],
    },

    # 21. XK003
    {
        "id": "XK003",
        "title": "Mật mã dịch vòng",
        "filename": "DICHVONG.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Để tạo bất ngờ cho buổi sinh nhật bạn thân bên công viên biển Đông, nhóm "
            "bạn lớp 5C viết lời chúc bằng mật mã dịch vòng. Nhóm chọn một khóa là số "
            "nguyên dương K, sau đó thay mỗi chữ cái in hoa từ A đến Z bằng chữ cái "
            "đứng sau nó đúng K vị trí trong bảng chữ cái tiếng Anh 26 chữ; khi vượt "
            "quá chữ Z thì quay vòng trở lại từ chữ A. Các dấu cách giữa những từ trong "
            "lời chúc vẫn được giữ nguyên vị trí. Em hãy viết chương trình mã hóa lời "
            "chúc cho nhóm bạn."
        ),
        "requirement": (
            "Mã hóa xâu S gồm chữ cái in hoa và dấu cách bằng cách dịch tiến mỗi chữ "
            "cái đúng K bước trên vòng tròn 26 chữ cái tiếng Anh."
        ),
        "inputDesc": (
            "Gồm 2 dòng: dòng 1 là khóa K, dòng 2 là xâu S chỉ gồm chữ cái in hoa A "
            "đến Z và dấu cách."
        ),
        "outputDesc": "In ra xâu S sau khi đã được mã hóa.",
        "constraints": "1 <= K <= 10^6; 1 <= |S| <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 26; 1 <= |S| <= 50.",
            "Subtest 2 (60%): 1 <= K <= 10^6; 1 <= |S| <= 1 000.",
        ],
        "examples": [
            {
                "input": "3\nDA NANG",
                "explanation": (
                    "Dịch tiến mỗi chữ cái thêm 3 vị trí: D thành G, A thành D, N "
                    "thành Q và G thành J. Dấu cách ở giữa hai từ được giữ nguyên. "
                    "Chuỗi thu được sau khi mã hóa là GD QDQJ."
                ),
            },
            {
                "input": "27\nXYZ",
                "explanation": (
                    "Bảng chữ cái có đúng 26 chữ nên dịch 27 bước tương đương với "
                    "dịch 1 bước vì 27 chia 26 dư 1. Khi đó X đổi thành Y, Y đổi "
                    "thành Z và Z quay vòng về A, tạo thành xâu YZA."
                ),
            },
        ],
        "solution": (
            "# Đọc khóa K và xâu cần mã hóa S\n"
            "k = int(input())\n"
            "s = input()\n"
            "\n"
            "# Số bước dịch thực tế chỉ cần lấy phần dư khi chia cho 26\n"
            "buoc = k % 26\n"
            "kq = \"\"\n"
            "for ch in s:\n"
            "    if 'A' <= ch <= 'Z':\n"
            "        ma = (ord(ch) - ord('A') + buoc) % 26\n"
            "        kq = kq + chr(ord('A') + ma)\n"
            "    else:\n"
            "        kq = kq + ch\n"
            "\n"
            "print(kq)"
        ),
        "starterCode": (
            "k = int(input())\n"
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\nDA NANG", 1),
            ("27\nXYZ", 1),
            ("26\nCAU RONG", 1),
            ("13\nHELLO WORLD", 1),
            ("1000000\nTIN HOC TRE DA NANG", 2),
            ("999999\nABCDEFGHIJKLMNOPQRSTUVWXYZ", 2),
            ("520000\nHUYNH NGOC HUE", 2),
            ("123456\nBIEN MY KHE DEP LAM", 2),
            ("777777\nA Z A Z", 2),
            ("25\n" + "DA NANG " * 40 + "Z", 2),
        ],
    },

    # 22. XK004
    {
        "id": "XK004",
        "title": "Xếp lại chuỗi lặp đều",
        "filename": "CHUOILAP.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trước trận chung kết bóng đá nhi đồng phường Hải Châu, bạn Dũng cắt sẵn một "
            "bộ chữ cái thường rời nhau ghép thành xâu S để làm băng rôn cổ vũ. Thầy "
            "huấn luyện viên gợi ý nên sắp xếp lại toàn bộ các chữ cái hiện có của S, "
            "dùng hết không bỏ sót chữ nào, sao cho băng rôn mới là sự lặp lại liên "
            "tiếp của đúng K đoạn giống hệt nhau. Ví dụ bộ chữ aabb có thể xếp thành "
            "abab gồm 2 đoạn giống nhau. Em hãy kiểm tra giúp Dũng xem ý tưởng của "
            "thầy có thực hiện được không."
        ),
        "requirement": (
            "Kiểm tra xem có thể hoán vị tất cả các ký tự của xâu S để thu được một "
            "xâu gồm đúng K đoạn giống hệt nhau nối tiếp nhau hay không."
        ),
        "inputDesc": (
            "Gồm 2 dòng: dòng 1 là số nguyên dương K, dòng 2 là xâu S chỉ gồm các chữ "
            "cái tiếng Anh in thường."
        ),
        "outputDesc": "In ra YES nếu sắp xếp được, ngược lại in ra NO.",
        "constraints": "1 <= K <= 10^5; 1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 100; 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= K <= 10^5; 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "2\naabbcc",
                "explanation": (
                    "Trong xâu aabbcc, mỗi chữ cái a, b và c đều xuất hiện đúng 2 "
                    "lần. Ta có thể sắp xếp lại toàn bộ ký tự thành abcabc gồm 2 đoạn "
                    "abc giống hệt nhau. Vì vậy đáp án là YES."
                ),
            },
            {
                "input": "3\naabbb",
                "explanation": (
                    "Xâu aabbb có 2 chữ a và 3 chữ b, không thể chia đều 2 chữ a vào "
                    "3 đoạn giống hệt nhau được. Mọi cách sắp xếp đều không tạo thành "
                    "3 đoạn lặp đều nhau nên đáp án là NO."
                ),
            },
        ],
        "solution": (
            "# Đọc số đoạn lặp K và xâu S\n"
            "k = int(input())\n"
            "s = input().strip()\n"
            "\n"
            "# Đếm số lần xuất hiện của từng chữ cái từ a đến z\n"
            "dem = [0] * 26\n"
            "for ch in s:\n"
            "    chi_so = ord(ch) - ord('a')\n"
            "    dem[chi_so] = dem[chi_so] + 1\n"
            "\n"
            "# Xếp được thành K đoạn giống nhau khi mọi tần suất đều chia hết cho K\n"
            "hop_le = True\n"
            "for sl in dem:\n"
            "    if sl % k != 0:\n"
            "        hop_le = False\n"
            "\n"
            "if hop_le:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "k = int(input())\n"
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2\naabbcc", 1),
            ("3\naabbb", 1),
            ("1\ndanang", 1),
            ("4\nzzzz", 1),
            ("5\n" + "abcde" * 200, 2),
            ("7\n" + "danang" * 140 + "a", 2),
            ("100\n" + "xyz" * 300, 2),
            ("250\n" + "mnop" * 500, 2),
            ("1000\n" + "a" * 999, 2),
            ("12\n" + "qwertyuiop" * 120, 2),
        ],
    },

    # 23. TG001
    {
        "id": "TG001",
        "title": "Tính thứ ngày bế mạc",
        "filename": "THUNGAYHOI.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tuần lễ đọc sách và kể chuyện thiếu nhi tại Trường Tiểu học Huỳnh Ngọc Huệ "
            "Huệ khai mạc vào ngày thứ S trong tuần. Trong chương trình máy tính của "
            "ban tổ chức, các ngày trong tuần được quy ước bằng số: từ 2 đến 7 tương "
            "ứng là Thứ Hai đến Thứ Bảy, riêng số 8 biểu thị ngày Chủ Nhật. Biết rằng "
            "lễ bế mạc sẽ diễn ra sau đúng N ngày kể từ ngày khai mạc. Em hãy giúp "
            "ban tổ chức xác định ngày bế mạc rơi vào thứ mấy."
        ),
        "requirement": (
            "Biết ngày khai mạc là thứ S (2 đến 7 hoặc 8 là Chủ Nhật), hãy xác định "
            "sau đúng N ngày là thứ mấy."
        ),
        "inputDesc": (
            "Gồm 2 dòng: dòng 1 là số nguyên S (2 <= S <= 8), dòng 2 là số nguyên "
            "dương N."
        ),
        "outputDesc": (
            "In ra THU 2, THU 3, THU 4, THU 5, THU 6, THU 7 hoặc CHU NHAT."
        ),
        "constraints": "2 <= S <= 8; 1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= S <= 8; 1 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= S <= 8; 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2\n6",
                "explanation": (
                    "Ngày khai mạc là Thứ Hai, đếm tiến thêm 6 ngày sẽ lần lượt qua "
                    "Thứ Ba, Thứ Tư, Thứ Năm, Thứ Sáu, Thứ Bảy và dừng ở Chủ Nhật. "
                    "Vì thế chương trình in ra CHU NHAT."
                ),
            },
            {
                "input": "5\n9",
                "explanation": (
                    "Sau 7 ngày kể từ Thứ Năm thì quay lại đúng Thứ Năm tuần kế tiếp. "
                    "Cộng thêm 2 ngày dư còn lại sẽ chuyển sang Thứ Sáu rồi Thứ Bảy. "
                    "Do đó ngày bế mạc là THU 7."
                ),
            },
        ],
        "solution": (
            "# Đọc thứ ban đầu S và số ngày cộng thêm N\n"
            "s = int(input())\n"
            "n = int(input())\n"
            "\n"
            "# Đưa về chỉ số 0..6, cộng N rồi chia lấy dư cho 7\n"
            "thu = (s - 2 + n) % 7 + 2\n"
            "if thu == 8:\n"
            "    print(\"CHU NHAT\")\n"
            "else:\n"
            "    print(\"THU \" + str(thu))"
        ),
        "starterCode": (
            "s = int(input())\n"
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2\n6", 1),
            ("5\n9", 1),
            ("8\n1", 1),
            ("7\n7", 1),
            ("2\n1000000", 2),
            ("8\n999999", 2),
            ("6\n700000", 2),
            ("3\n123456", 2),
            ("4\n654321", 2),
            ("8\n1000000", 2),
        ],
    },

    # 24. TG002
    {
        "id": "TG002",
        "title": "Đồng hồ ga Đà Nẵng",
        "filename": "DONGHO24H.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng nay bạn Lâm theo ba ra ga Đà Nẵng tiễn ông bà đi tàu hỏa về quê. "
            "Bảng điện tử lớn trước sảnh ga chạy theo chế độ 24 giờ, hiện đang hiển "
            "thị đúng H giờ và M phút. Loa phát thanh thông báo chuyến tàu kế tiếp sẽ "
            "rời ga sau đúng K phút nữa, tính từ thời điểm hiện tại. Lâm muốn nhẩm xem "
            "đến lúc tàu chạy thì bảng đồng hồ điện tử sẽ hiển thị mấy giờ và mấy phút "
            "(lưu ý sau 23 giờ 59 phút đồng hồ chuyển sang 0 giờ 0 phút)."
        ),
        "requirement": (
            "Cho thời điểm hiện tại H giờ M phút trên đồng hồ 24 giờ, tính giờ và "
            "phút mới sau khi cộng thêm K phút."
        ),
        "inputDesc": (
            "Gồm 3 dòng lần lượt là ba số nguyên H, M và K."
        ),
        "outputDesc": (
            "In ra 2 số nguyên trên một dòng, cách nhau bởi dấu cách: giờ mới và "
            "phút mới."
        ),
        "constraints": "0 <= H <= 23; 0 <= M <= 59; 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "8\n20\n125",
                "explanation": (
                    "Khoảng thời gian 125 phút bằng đúng 2 giờ và 5 phút. Cộng thêm "
                    "vào mốc 8 giờ 20 phút ta được 10 giờ 25 phút. Hai số cần in ra "
                    "là 10 và 25."
                ),
            },
            {
                "input": "23\n45\n30",
                "explanation": (
                    "Từ 23 giờ 45 phút, cộng 15 phút đầu tiên đồng hồ chuyển sang "
                    "đúng 0 giờ 0 phút của ngày mới. Cộng tiếp 15 phút còn lại ta "
                    "được 0 giờ 15 phút nên kết quả là 0 và 15."
                ),
            },
        ],
        "solution": (
            "# Đọc giờ H, phút M và số phút cộng thêm K\n"
            "h = int(input())\n"
            "m = int(input())\n"
            "k = int(input())\n"
            "\n"
            "# Đổi toàn bộ sang phút và lấy phần dư theo một ngày có 1440 phút\n"
            "tong_phut = (h * 60 + m + k) % 1440\n"
            "gio_moi = tong_phut // 60\n"
            "phut_moi = tong_phut % 60\n"
            "print(gio_moi, phut_moi)"
        ),
        "starterCode": (
            "h = int(input())\n"
            "m = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8\n20\n125", 1),
            ("23\n45\n30", 1),
            ("0\n0\n1", 1),
            ("23\n59\n1", 1),
            ("12\n30\n1440", 2),
            ("0\n0\n1000000", 2),
            ("23\n59\n999999", 2),
            ("7\n15\n500000", 2),
            ("18\n40\n144000", 2),
            ("11\n55\n1000000", 2),
        ],
    },

    # 25. TG003
    {
        "id": "TG003",
        "title": "Đổi thời gian tàu robot",
        "filename": "DOIGIAY.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Câu lạc bộ Robotics thiếu nhi Đà Nẵng chế tạo một chiếc tàu thăm dò mini "
            "chạy thử nghiệm trên hồ công viên 29/3 và ghi nhật ký tự động theo từng "
            "giây. Sau một đợt thử nghiệm dài ngày, bộ nhớ của tàu báo tổng thời gian "
            "hoạt động là T giây. Để ghi vào báo cáo tổng kết dễ theo dõi hơn, thầy "
            "hướng dẫn yêu cầu đổi số giây T rất lớn đó thành bốn giá trị: số ngày "
            "trọn vẹn, số giờ còn dư, số phút còn dư và số giây còn dư. Em hãy giúp "
            "nhóm hoàn thành phép quy đổi này."
        ),
        "requirement": (
            "Quy đổi tổng số giây T thành số ngày, số giờ còn dư (0 đến 23), số phút "
            "còn dư (0 đến 59) và số giây còn dư (0 đến 59)."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương T.",
        "outputDesc": (
            "Gồm 4 dòng lần lượt ghi số ngày, số giờ, số phút và số giây còn dư."
        ),
        "constraints": "1 <= T <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T <= 10^5.",
            "Subtest 2 (60%): 1 <= T <= 10^12.",
        ],
        "examples": [
            {
                "input": "90061",
                "explanation": (
                    "Một ngày có 86 400 giây nên 90 061 giây đổi được 1 ngày và dư "
                    "3 661 giây. Tiếp tục chia 3 661 giây cho 3 600 giây của một giờ "
                    "được 1 giờ, dư 61 giây tức là 1 phút và 1 giây. Bốn dòng kết quả "
                    "lần lượt là 1, 1, 1 và 1."
                ),
            },
            {
                "input": "185000",
                "explanation": (
                    "Chia 185 000 cho 86 400 ta được 2 ngày và còn dư 12 200 giây. "
                    "Đổi 12 200 giây ra được 3 giờ (10 800 giây), dư 1 400 giây gồm "
                    "23 phút (1 380 giây) và 20 giây lẻ. Vậy bốn dòng cần in là 2, "
                    "3, 23 và 20."
                ),
            },
        ],
        "solution": (
            "# Đọc tổng số giây T\n"
            "t = int(input())\n"
            "\n"
            "# Lần lượt quy đổi sang ngày, giờ, phút và giây còn dư\n"
            "ngay = t // 86400\n"
            "du = t % 86400\n"
            "gio = du // 3600\n"
            "du = du % 3600\n"
            "phut = du // 60\n"
            "giay = du % 60\n"
            "\n"
            "print(ngay)\n"
            "print(gio)\n"
            "print(phut)\n"
            "print(giay)"
        ),
        "starterCode": (
            "t = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("90061", 1),
            ("95000", 1),
            ("1", 1),
            ("86400", 1),
            ("86399", 2),
            ("3600000", 2),
            ("1000000000", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
            ("864000000000", 2),
        ],
    },
]
