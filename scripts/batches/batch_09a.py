# -*- coding: utf-8 -*-
"""
Đợt 9a: 29 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: so-hoc (SH046–SH053), chu-so (CS046–CS052),
xau-ky-tu (XK046–XK052), danh-sach (DL046–DL052).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM SO-HOC (8 bài: SH046 - SH053)
    # ------------------------------------------------------------------

    # 1. SH046
    {
        "id": "SH046",
        "title": "Số chính phương có tổng chữ số chia hết cho 3",
        "filename": "CPCHIA3.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy, câu lạc bộ Toán vui của Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Thanh Khê tổ chức trò chơi mở khóa rương báu bằng thẻ số. "
            "Mỗi học sinh bốc ngẫu nhiên một tấm thẻ ghi số nguyên dương N đặt "
            "trên bàn cờ gỗ. Theo luật của anh phụ trách, chiếc rương chỉ bật mở "
            "khi số N vừa có thể xếp thành một hình vuông gồm các ô đều nhau, "
            "vừa có tổng các chữ số chia hết cho 3. Bạn Minh Khôi vừa rút được "
            "một tấm thẻ mới và muốn kiểm tra ngay xem mình có mở được rương hay không."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy kiểm tra xem N có đồng thời là số chính "
            "phương và có tổng các chữ số chia hết cho 3 hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N thỏa mãn cả hai điều kiện, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "36",
                "explanation": (
                    "Ta thấy 36 bằng 6 nhân 6 nên 36 là số chính phương. "
                    "Tổng các chữ số của 36 là 3 + 6 = 9, chia hết cho 3. "
                    "Vì cả hai điều kiện đều đúng nên câu trả lời là YES."
                ),
            },
            {
                "input": "25",
                "explanation": (
                    "Số 25 bằng 5 nhân 5 nên thỏa mãn tính chất số chính phương. "
                    "Tuy nhiên tổng các chữ số là 2 + 5 = 7 không chia hết cho 3. "
                    "Do thiếu điều kiện thứ hai nên chương trình trả về NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N và tìm phần nguyên căn bậc hai r của N.",
            "Điều chỉnh r để kiểm tra chính xác xem r * r có bằng N hay không.",
            "Tách từng chữ số của N bằng phép chia lấy dư 10 để tính tổng chữ số.",
            "Nếu r * r == N và tổng chữ số chia hết cho 3 thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Kiểm tra số chính phương bằng căn bậc hai nguyên và tính tổng chữ số\n"
            "n = int(input())\n"
            "r = int(n ** 0.5)\n"
            "while (r + 1) * (r + 1) <= n:\n"
            "    r += 1\n"
            "while r * r > n:\n"
            "    r -= 1\n"
            "tam = n\n"
            "tong_cs = 0\n"
            "while tam > 0:\n"
            "    tong_cs += tam % 10\n"
            "    tam //= 10\n"
            "if r * r == n and tong_cs % 3 == 0:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("9", 1),
            ("36", 1),
            ("25", 1),
            ("1296", 2),
            ("10000", 2),
            ("810000", 2),
            ("998001", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 2. SH047
    {
        "id": "SH047",
        "title": "Hai ước kẹp sát mốc K",
        "filename": "UOCKEPK.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại xưởng gốm thủ công gần nhà văn hóa phường An Hải, chú thợ chuẩn bị "
            "đóng gói N chiếc chén men xanh vào các hộp carton có sức chứa hoàn toàn "
            "như nhau để không dư chiếc nào. Bạn Thảo Nhi giúp chú chọn cỡ hộp gần "
            "nhất với mức chuẩn K chiếc mà khách đặt thử nghiệm. Nếu K không chia hết "
            "cho số chén thì chú cần biết hai cỡ hộp hợp lệ sát K nhất: một cỡ không "
            "vượt quá K và một cỡ không nhỏ hơn K để khách dễ so sánh."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K (K <= N). Hãy tìm ước lớn nhất của N "
            "không vượt quá K và ước nhỏ nhất của N không nhỏ hơn K."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": (
            "In ra hai số nguyên cách nhau một dấu cách lần lượt là ước lớn nhất "
            "của N không vượt quá K và ước nhỏ nhất của N không nhỏ hơn K."
        ),
        "constraints": "1 <= K <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "24 5",
                "explanation": (
                    "Tập các ước dương của 24 gồm 1, 2, 3, 4, 6, 8, 12 và 24. "
                    "Trong các ước không vượt quá 5, số lớn nhất là 4. "
                    "Trong các ước không nhỏ hơn 5, số nhỏ nhất là 6 nên ta thu được cặp 4 6."
                ),
            },
            {
                "input": "30 10",
                "explanation": (
                    "Số 10 chia hết 30 nên 10 chính là một ước của 30. "
                    "Do đó ước lớn nhất không vượt quá 10 là 10 và ước nhỏ nhất không nhỏ hơn 10 cũng là 10. "
                    "Cặp số tìm được là 10 10."
                ),
            },
        ],
        "steps": [
            "Khởi tạo ước dưới bằng 1 và ước trên bằng N vì 1 và N luôn là ước của N.",
            "Duyệt d từ 1 đến căn bậc hai của N để tìm từng cặp ước d và N // d.",
            "Với mỗi ước u tìm được, nếu u <= K thì cập nhật ước dưới bằng max(ước dưới, u).",
            "Nếu u >= K thì cập nhật ước trên bằng min(ước trên, u), cuối cùng in hai giá trị.",
        ],
        "solution": (
            "# Duyệt mọi cặp ước (d, n // d) trong O(sqrt(N)) để cập nhật hai mốc kẹp K\n"
            "n, k = map(int, input().split())\n"
            "u_duoi = 1\n"
            "u_tren = n\n"
            "d = 1\n"
            "while d * d <= n:\n"
            "    if n % d == 0:\n"
            "        for u in (d, n // d):\n"
            "            if u <= k and u > u_duoi:\n"
            "                u_duoi = u\n"
            "            if u >= k and u < u_tren:\n"
            "                u_tren = u\n"
            "    d += 1\n"
            "print(u_duoi, u_tren)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("24 5", 1),
            ("30 10", 1),
            ("1 1", 1),
            ("997 500", 1),
            ("10000 333", 2),
            ("720720 1234", 2),
            ("999983 1", 2),
            ("999983 999983", 2),
            ("1000000 7777", 2),
            ("831600 45000", 2),
        ],
    },

    # 3. SH048
    {
        "id": "SH048",
        "title": "Tổng chữ số của ước chung lớn nhất",
        "filename": "TONGUCLN.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu tuần mới, thư viện xanh ở phường Sơn Trà nhận về hai thùng truyện "
            "tranh gồm A cuốn khoa học và B cuốn cổ tích. Cô thủ thư nhờ bạn Hoàng "
            "Long chia hai loại truyện vào các kệ gỗ sao cho số kệ lập được là nhiều "
            "nhất và mỗi kệ chứa số truyện mỗi loại bằng nhau. Sau khi tính ra số kệ "
            "tối đa đó, cô còn đố Long cộng tất cả các chữ số của số kệ lại để ghi "
            "làm mã thẻ trực nhật tuần này. Long muốn tìm nhanh con số mã thẻ ấy."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B. Hãy tìm ước chung lớn nhất của A và B, "
            "sau đó tính tổng các chữ số của ước chung lớn nhất đó."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng các chữ số của UCLN(A, B).",
        "constraints": "1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "36 48",
                "explanation": (
                    "Ước chung lớn nhất của 36 và 48 là 12. "
                    "Cộng các chữ số của 12 ta được 1 + 2 = 3. "
                    "Vì vậy đáp số của ví dụ này bằng 3."
                ),
            },
            {
                "input": "175 245",
                "explanation": (
                    "Ta có 175 = 35 * 5 và 245 = 35 * 7 nên UCLN(175, 245) = 35. "
                    "Tổng các chữ số của 35 là 3 + 5 = 8."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương A và B.",
            "Dùng thuật toán Euclid lặp phép chia lấy dư để tìm g = UCLN(A, B).",
            "Lần lượt lấy chữ số cuối g % 10 cộng vào tổng rồi chia nguyên g cho 10.",
            "In ra tổng các chữ số vừa tính được.",
        ],
        "solution": (
            "# Dùng thuật toán Euclid tìm UCLN rồi cộng các chữ số của kết quả\n"
            "a, b = map(int, input().split())\n"
            "while b != 0:\n"
            "    du = a % b\n"
            "    a = b\n"
            "    b = du\n"
            "tong = 0\n"
            "while a > 0:\n"
            "    tong += a % 10\n"
            "    a //= 10\n"
            "print(tong)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("36 48", 1),
            ("175 245", 1),
            ("17 29", 1),
            ("999 666", 1),
            ("123456 654321", 2),
            ("999999 999999", 2),
            ("789456 394728", 2),
            ("1000000 500000", 2),
            ("888888 444444", 2),
            ("999983 999979", 2),
        ],
    },

    # 4. SH049
    {
        "id": "SH049",
        "title": "Phân tích thừa số nguyên tố và số mũ",
        "filename": "PHANTICHPE.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trong giờ học bồi dưỡng Tin học tại phòng máy phường Hải Châu, thầy giáo "
            "giới thiệu cách nén thông tin một số nguyên dương N bằng bảng thừa số "
            "nguyên tố. Thay vì viết một tích dài dằng dặc gồm nhiều số giống nhau, "
            "mỗi thừa số nguyên tố p sẽ được ghi gọn trên một dòng kèm số lần xuất hiện "
            "e của nó. Bạn Bảo Trân rất thích cách ghi khoa học này và đang thử lập bảng "
            "phân tích cho nhiều mã số khác nhau của lớp mình."
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 2). Hãy phân tích N thành tích các thừa số "
            "nguyên tố theo thứ tự tăng dần của thừa số p, mỗi dòng ghi cặp p và số mũ e."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "Gồm nhiều dòng, mỗi dòng ghi hai số nguyên dương p và e cách nhau một "
            "dấu cách (p tăng dần), biểu diễn thừa số nguyên tố p với số mũ e trong N."
        ),
        "constraints": "2 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "36",
                "explanation": (
                    "Phân tích 36 ta được 36 = 2 * 2 * 3 * 3 = 2^2 * 3^2. "
                    "Thừa số 2 xuất hiện 2 lần và thừa số 3 xuất hiện 2 lần. "
                    "Do đó bảng gồm hai dòng là 2 2 và 3 2."
                ),
            },
            {
                "input": "120",
                "explanation": (
                    "Chia liên tiếp 120 cho các số nguyên tố nhỏ nhất ta có 120 = 2^3 * 3^1 * 5^1. "
                    "Sắp xếp theo thừa số tăng dần ta ghi ba dòng lần lượt là 2 3, 3 1 và 5 1."
                ),
            },
        ],
        "steps": [
            "Khởi tạo ước thử p = 2 và lặp chừng nào p * p <= N.",
            "Nếu N chia hết cho p, đếm số lần chia hết liên tiếp để tìm số mũ e và in p e.",
            "Tăng p lên 1 sau mỗi lượt kiểm tra.",
            "Sau vòng lặp, nếu phần còn lại N > 1 thì đó là thừa số nguyên tố cuối cùng với số mũ 1.",
        ],
        "solution": (
            "# Chia thử p từ 2 đến căn bậc hai của N để tách từng thừa số nguyên tố và số mũ\n"
            "n = int(input())\n"
            "p = 2\n"
            "while p * p <= n:\n"
            "    if n % p == 0:\n"
            "        mu = 0\n"
            "        while n % p == 0:\n"
            "            n //= p\n"
            "            mu += 1\n"
            "        print(p, mu)\n"
            "    p += 1\n"
            "if n > 1:\n"
            "    print(n, 1)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("36", 1),
            ("120", 1),
            ("512", 1),
            ("997", 1),
            ("1000000", 2),
            ("720720", 2),
            ("999983", 2),
            ("510510", 2),
            ("999999", 2),
            ("987654", 2),
        ],
    },

    # 5. SH050
    {
        "id": "SH050",
        "title": "Số nguyên tố kế tiếp có tổng chữ số chẵn",
        "filename": "NTCHANKE.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều chủ nhật, đội văn nghệ thiếu nhi phường Cẩm Lệ chuẩn bị chọn số "
            "thứ tự may mắn cho tiết mục mở màn. Anh tổng phụ trách đã phát xong các "
            "số từ 1 đến N nên số của đội phải lớn hơn N. Để tạo nét đặc biệt, cả đội "
            "thống nhất chọn số nhỏ nhất lớn hơn N thỏa mãn hai điều kiện: là số nguyên "
            "tố và có tổng các chữ số là một số chẵn. Bạn Khánh An đang tìm nhanh con "
            "số phù hợp nhất để đăng ký với ban tổ chức."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tìm số nguyên tố nhỏ nhất lớn hơn N sao cho "
            "tổng các chữ số của số đó là một số chẵn."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số nguyên tố nhỏ nhất lớn hơn N có tổng chữ số chẵn.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Xét số liền sau 10 là 11, đây là một số nguyên tố. "
                    "Tổng các chữ số của 11 là 1 + 1 = 2, là số chẵn nên 11 thỏa mãn ngay."
                ),
            },
            {
                "input": "19",
                "explanation": (
                    "Các số nguyên tố lớn hơn 19 lần lượt là 23, 29 và 31. "
                    "Số 23 có tổng chữ số bằng 5 và 29 có tổng bằng 11 đều lẻ, riêng 31 có tổng 3 + 1 = 4 chẵn. "
                    "Như vậy số cần tìm bằng 31."
                ),
            },
        ],
        "steps": [
            "Bắt đầu từ ứng viên x = N + 1 và tăng dần từng đơn vị cho tới khi tìm được đáp số.",
            "Với mỗi x, tính tổng các chữ số của x; nếu tổng lẻ thì bỏ qua ngay.",
            "Nếu tổng chữ số chẵn, kiểm tra tính nguyên tố của x bằng cách thử ước tới căn bậc hai của x.",
            "Khi gặp số đầu tiên thỏa mãn cả hai điều kiện, in x và dừng vòng lặp.",
        ],
        "solution": (
            "# Duyệt x tăng dần từ N + 1, lọc tổng chữ số chẵn trước rồi kiểm tra nguyên tố\n"
            "n = int(input())\n"
            "x = n + 1\n"
            "while True:\n"
            "    tam = x\n"
            "    tong = 0\n"
            "    while tam > 0:\n"
            "        tong += tam % 10\n"
            "        tam //= 10\n"
            "    if tong % 2 == 0:\n"
            "        la_nt = True\n"
            "        if x < 2:\n"
            "            la_nt = False\n"
            "        elif x > 2 and x % 2 == 0:\n"
            "            la_nt = False\n"
            "        else:\n"
            "            d = 3\n"
            "            while d * d <= x:\n"
            "                if x % d == 0:\n"
            "                    la_nt = False\n"
            "                    break\n"
            "                d += 2\n"
            "        if la_nt:\n"
            "            print(x)\n"
            "            break\n"
            "    x += 1"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("10", 1),
            ("19", 1),
            ("997", 1),
            ("10000", 2),
            ("54321", 2),
            ("200000", 2),
            ("500000", 2),
            ("999983", 2),
            ("1000000", 2),
        ],
    },

    # 6. SH051
    {
        "id": "SH051",
        "title": "Đếm bội của A hoặc B nhưng không chia hết cho C",
        "filename": "BOIABKHONGC.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dọc tuyến đường sinh thái ở xã Hòa Vang, ban quản lý gắn biển đánh số "
            "từ 1 đến N cho các cột đèn năng lượng mặt trời. Nhóm bảo trì treo cờ đỏ "
            "ở cột có số chia hết cho A, treo cờ vàng ở cột chia hết cho B, riêng "
            "những cột có số chia hết cho C lại để trống phục vụ gắn hộp cảm biến thời "
            "tiết. Bạn Đức Anh quan sát quy luật đó và muốn tính chính xác có bao nhiêu "
            "cột đèn được treo ít nhất một lá cờ nhưng không gắn hộp cảm biến."
        ),
        "requirement": (
            "Cho bốn số nguyên dương N, A, B và C. Hãy đếm số lượng số nguyên dương "
            "không vượt quá N chia hết cho A hoặc B nhưng không chia hết cho C."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương N, A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số lượng số thỏa mãn yêu cầu.",
        "constraints": "1 <= N <= 10^12; 1 <= A, B, C <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 1 <= A, B, C <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= A, B, C <= 10^6.",
        ],
        "examples": [
            {
                "input": "20 2 3 4",
                "explanation": (
                    "Các số từ 1 đến 20 chia hết cho 2 hoặc 3 gồm 2, 3, 4, 6, 8, 9, 10, 12, 14, 15, 16, 18 và 20 (13 số). "
                    "Trong nhóm này có 5 số chia hết cho 4 là 4, 8, 12, 16 và 20 cần loại bỏ. "
                    "Còn lại 13 - 5 = 8 số thỏa mãn."
                ),
            },
            {
                "input": "30 3 5 2",
                "explanation": (
                    "Từ 1 đến 30 có 10 số chia hết cho 3, 6 số chia hết cho 5 và 2 số chia hết cho cả 15 nên có 14 bội của 3 hoặc 5. "
                    "Số bội chẵn trong đó chia hết cho 6 hoặc 10 gồm 5 + 3 - 1 = 7 số. "
                    "Lấy 14 trừ 7 ta thu được 7 số hợp lệ."
                ),
            },
        ],
        "steps": [
            "Áp dụng nguyên lý bao hàm - loại trừ: số bội của A hoặc B là N//A + N//B - N//BCNN(A, B).",
            "Tính tiếp số bội của (A hoặc B) đồng thời chia hết cho C bằng N//BCNN(A, C) + N//BCNN(B, C) - N//BCNN(A, B, C).",
            "Tìm từng BCNN bằng công thức x * y // UCLN(x, y) với thuật toán Euclid.",
            "Lấy kết quả bước 1 trừ đi kết quả bước 2 để in ra đáp án trong thời gian O(log(max)).",
        ],
        "solution": (
            "# Áp dụng công thức bao hàm - loại trừ với các BCNN đôi một và bộ ba\n"
            "n, a, b, c = map(int, input().split())\n"
            "x, y = a, b\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "lcm_ab = a // x * b\n"
            "x, y = a, c\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "lcm_ac = a // x * c\n"
            "x, y = b, c\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "lcm_bc = b // x * c\n"
            "x, y = lcm_ab, c\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "lcm_abc = lcm_ab // x * c\n"
            "hop_ab = n // a + n // b - n // lcm_ab\n"
            "giao_c = n // lcm_ac + n // lcm_bc - n // lcm_abc\n"
            "print(hop_ab - giao_c)"
        ),
        "starterCode": (
            "n, a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("20 2 3 4", 1),
            ("30 3 5 2", 1),
            ("1000 6 9 3", 1),
            ("100000 12 18 25", 1),
            ("1000000000 7 11 13", 2),
            ("1000000000000 2 3 5", 2),
            ("987654321012 100003 200003 300007", 2),
            ("500000000000 999983 999979 1000000", 2),
            ("1000000000000 1 1 2", 2),
            ("123456789012 360 480 720", 2),
        ],
    },

    # 7. SH052
    {
        "id": "SH052",
        "title": "Tổng tối giản của ba phân số",
        "filename": "CONGBAPHANS.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong buổi thực hành pha màu nước ở câu lạc bộ Mỹ thuật phường Liên Chiểu, "
            "bạn Ngọc Hân pha ba ống màu xanh nhạt vào cùng một cốc thủy tinh lớn. "
            "Lượng màu trong mỗi ống được ghi dưới dạng phân số dương a1/b1, a2/b2 và "
            "a3/b3 tính theo đơn vị lít, đôi khi tử và mẫu lên tới hàng triệu do chia "
            "nhỏ nhiều lần. Để ghi đúng nhãn công thức lên lọ màu mới, Hân cần cộng "
            "cả ba phân số đó rồi rút gọn về dạng tối giản nhất."
        ),
        "requirement": (
            "Cho ba phân số dương a1/b1, a2/b2 và a3/b3. Hãy tính tổng của ba phân số "
            "này và in ra tử số, mẫu số sau khi đã rút gọn tối giản."
        ),
        "inputDesc": (
            "Gồm ba dòng, dòng thứ i (i = 1, 2, 3) chứa hai số nguyên dương a_i và b_i "
            "cách nhau bởi dấu cách biểu diễn phân số a_i/b_i."
        ),
        "outputDesc": "In ra hai số nguyên dương p và q cách nhau một dấu cách là tử và mẫu tối giản.",
        "constraints": "1 <= a1, b1, a2, b2, a3, b3 <= 10^7.",
        "subtests": [
            "Subtest 1 (40%): 1 <= a1, b1, a2, b2, a3, b3 <= 1 000.",
            "Subtest 2 (60%): 1 <= a1, b1, a2, b2, a3, b3 <= 10^7.",
        ],
        "examples": [
            {
                "input": "1 2\n1 3\n1 6",
                "explanation": (
                    "Quy đồng ba phân số về mẫu số chung 6 ta có 3/6 + 2/6 + 1/6 = 6/6. "
                    "Rút gọn cả tử và mẫu cho ước chung lớn nhất là 6 thu được phân số 1/1. "
                    "Cặp số cần in là 1 1."
                ),
            },
            {
                "input": "1 4\n2 5\n3 10",
                "explanation": (
                    "Chọn mẫu chung là 20, tổng bằng 5/20 + 8/20 + 6/20 = 19/20. "
                    "Vì 19 và 20 nguyên tố cùng nhau nên phân số đã tối giản và ta có cặp 19 20."
                ),
            },
        ],
        "steps": [
            "Đọc ba cặp tử số và mẫu số từ ba dòng dữ liệu.",
            "Cộng hai phân số đầu tiên thành tu = a1 * b2 + a2 * b1 và mau = b1 * b2 rồi rút gọn bằng UCLN.",
            "Tiếp tục cộng kết quả vừa có với phân số thứ ba a3 / b3.",
            "Tìm UCLN của tử số và mẫu số cuối cùng để chia rút gọn rồi in ra.",
        ],
        "solution": (
            "# Cộng lần lượt từng phân số và rút gọn bằng thuật toán Euclid sau mỗi bước\n"
            "a1, b1 = map(int, input().split())\n"
            "a2, b2 = map(int, input().split())\n"
            "a3, b3 = map(int, input().split())\n"
            "tu = a1 * b2 + a2 * b1\n"
            "mau = b1 * b2\n"
            "x, y = tu, mau\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "tu //= x\n"
            "mau //= x\n"
            "tu = tu * b3 + a3 * mau\n"
            "mau = mau * b3\n"
            "x, y = tu, mau\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "print(tu // x, mau // x)"
        ),
        "starterCode": (
            "a1, b1 = map(int, input().split())\n"
            "a2, b2 = map(int, input().split())\n"
            "a3, b3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 2\n1 3\n1 6", 1),
            ("1 4\n2 5\n3 10", 1),
            ("7 12\n5 18\n11 24", 1),
            ("100 300\n200 600\n300 900", 1),
            ("1000000 3000000\n2000000 6000000\n3000000 9000000", 2),
            ("9999991 9999973\n9999943 9999937\n9999929 9999907", 2),
            ("1234567 7654321\n2345678 8765432\n3456789 9876543", 2),
            ("10000000 1\n10000000 2\n10000000 3", 2),
            ("1 10000000\n1 9999999\n1 9999998", 2),
            ("3600000 7200000\n2400000 9600000\n1800000 7200000", 2),
        ],
    },

    # 8. SH053
    {
        "id": "SH053",
        "title": "Đếm số ước chia hết cho K",
        "filename": "UOCCHIAK.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhân dịp hội trại hè gần bãi biển phường Ngũ Hành Sơn, ban tổ chức chuẩn "
            "bị N chai nước suối để chia đều vào các thùng giữ lạnh sao cho không còn "
            "chai nào lẻ ngoài thùng. Vì mỗi lốc nước đóng sẵn gồm đúng K chai nguyên "
            "vẹn nên số chai trong mỗi thùng bắt buộc phải là bội của K. Bạn Tuấn Kiệt "
            "muốn đếm thật nhanh xem có bao nhiêu cách chọn sức chứa của mỗi thùng đáp "
            "ứng điều kiện chia đều trên, kể cả khi N rất lớn."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K (K <= N). Hãy đếm số lượng ước nguyên dương "
            "của N mà đồng thời chia hết cho K."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số lượng ước của N chia hết cho K.",
        "constraints": "1 <= K <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "24 4",
                "explanation": (
                    "Vì 24 chia hết cho 4 nên ta đặt M = 24 // 4 = 6. "
                    "Mỗi ước của 24 chia hết cho 4 tương ứng với 4 nhân một ước của 6, gồm 4, 8, 12 và 24. "
                    "Tổng cộng đếm được 4 ước thỏa mãn."
                ),
            },
            {
                "input": "60 5",
                "explanation": (
                    "Ta lấy M = 60 // 5 = 12, số 12 có 6 ước dương là 1, 2, 3, 4, 6 và 12. "
                    "Nhân các ước đó với 5 thu được 5, 10, 15, 20, 30 và 60 nên có đúng 6 ước chia hết cho 5."
                ),
            },
        ],
        "steps": [
            "Kiểm tra xem N có chia hết cho K không; nếu không thì in ngay 0.",
            "Đặt M = N // K vì mỗi ước chia hết cho K của N có dạng K * d với d là ước của M.",
            "Phân tích M ra thừa số nguyên tố p^e bằng cách chia thử p = 2 rồi các số lẻ tới căn bậc hai của M.",
            "Nhân dần (e + 1) vào kết quả; nếu sau vòng lặp M > 1 thì nhân thêm 2 rồi in kết quả.",
        ],
        "solution": (
            "# Nếu N chia hết cho K thì số ước cần tìm bằng tổng số ước của M = N // K\n"
            "n, k = map(int, input().split())\n"
            "if n % k != 0:\n"
            "    print(0)\n"
            "else:\n"
            "    m = n // k\n"
            "    so_uoc = 1\n"
            "    dem = 0\n"
            "    while m % 2 == 0:\n"
            "        m //= 2\n"
            "        dem += 1\n"
            "    so_uoc *= (dem + 1)\n"
            "    p = 3\n"
            "    while p * p <= m:\n"
            "        if m % p == 0:\n"
            "            dem = 0\n"
            "            while m % p == 0:\n"
            "                m //= p\n"
            "                dem += 1\n"
            "            so_uoc *= (dem + 1)\n"
            "        p += 2\n"
            "    if m > 1:\n"
            "        so_uoc *= 2\n"
            "    print(so_uoc)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("24 4", 1),
            ("60 5", 1),
            ("100 7", 1),
            ("72072 12", 1),
            ("1000000000000 1", 2),
            ("1000000000000 1000000", 2),
            ("999999999989 1", 2),
            ("863519999999 7", 2),
            ("999999999999 999999999999", 2),
            ("720720000000 360", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM CHU-SO (7 bài: CS046 - CS052)
    # ------------------------------------------------------------------

    # 9. CS046
    {
        "id": "CS046",
        "title": "Mã hóa chẵn lẻ từng chữ số",
        "filename": "MACLSO.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Giờ ra chơi tại Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, nhóm bạn "
            "của Quỳnh Anh nghĩ ra một mật mã đơn giản để trao đổi số tủ đựng sách. "
            "Với mỗi số nguyên dương N, các bạn đọc từng chữ số từ trái sang phải "
            "rồi đổi chữ số chẵn thành chữ cái in hoa C và đổi chữ số lẻ thành chữ "
            "cái in hoa L. Cách viết mới giúp thẻ gửi đồ trở nên bí ẩn và vui mắt. "
            "Quỳnh Anh muốn chuyển đổi thật nhanh bất kỳ số tủ nào sang dãy ký tự C và L."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy thay mỗi chữ số chẵn của N bằng ký tự 'C' "
            "và mỗi chữ số lẻ bằng ký tự 'L', giữ nguyên thứ tự từ trái sang phải."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra xâu ký tự chỉ gồm 'C' và 'L' sau khi mã hóa.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "247",
                "explanation": (
                    "Đọc từng chữ số của 247 từ trái sang phải: 2 là chẵn đổi thành C, "
                    "4 là chẵn đổi thành C và 7 là lẻ đổi thành L. "
                    "Ghép lại ta nhận được xâu CCL."
                ),
            },
            {
                "input": "1058",
                "explanation": (
                    "Bốn chữ số 1, 0, 5, 8 có tính chẵn lẻ lần lượt là lẻ, chẵn, lẻ, chẵn. "
                    "Thay tương ứng bằng L và C ta thu được xâu LCLC."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng xâu ký tự để giữ đúng thứ tự các chữ số từ trái sang phải.",
            "Khởi tạo danh sách rỗng để lưu các ký tự mã hóa.",
            "Duyệt từng chữ số trong xâu: nếu giá trị chia hết cho 2 thì thêm 'C', ngược lại thêm 'L'.",
            "Ghép danh sách thành một xâu duy nhất và in ra màn hình.",
        ],
        "solution": (
            "# Duyệt từng ký tự chữ số của N và ánh xạ sang 'C' (chẵn) hoặc 'L' (lẻ)\n"
            "s = input().strip()\n"
            "kq = []\n"
            "for ch in s:\n"
            "    if int(ch) % 2 == 0:\n"
            "        kq.append('C')\n"
            "    else:\n"
            "        kq.append('L')\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("247", 1),
            ("908", 1),
            ("8", 1),
            ("999", 1),
            ("1058", 2),
            ("246802", 2),
            ("135791", 2),
            ("1000000", 2),
            ("908172", 2),
            ("504030", 2),
        ],
    },

    # 10. CS047
    {
        "id": "CS047",
        "title": "Số có tổng cặp chữ số đối xứng bằng nhau",
        "filename": "TONGDOIXUNG.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trên chuyến xe buýt học đường chạy qua xã Hòa Tiến, bạn Gia Phúc thích "
            "quan sát các dãy số in trên vé lượt và tự đặt ra quy tắc kiểm tra độ cân "
            "bằng. Phúc ghép chữ số đầu tiên với chữ số cuối cùng thành một cặp, chữ "
            "số thứ hai với chữ số áp chót thành cặp kế tiếp và cứ thế tiến vào giữa. "
            "Một chiếc vé được Phúc gọi là vé cân bằng nếu mọi cặp chữ số đối xứng đều "
            "có tổng bằng nhau; chữ số đứng lẻ ở chính giữa không cần ghép cặp."
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất hai chữ số. Hãy kiểm tra xem tổng mọi "
            "cặp chữ số đối xứng d[i] + d[len - 1 - i] (với 0 <= i < len // 2) có bằng nhau không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu mọi cặp đối xứng có cùng tổng, ngược lại in ra NO.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2547",
                "explanation": (
                    "Số 2547 có hai cặp chữ số đối xứng là (2, 7) và (5, 4). "
                    "Tổng của hai cặp lần lượt là 2 + 7 = 9 và 5 + 4 = 9, hoàn toàn bằng nhau. "
                    "Vì vậy đáp án là YES."
                ),
            },
            {
                "input": "1354",
                "explanation": (
                    "Cặp ngoài cùng là (1, 4) có tổng 1 + 4 = 5. "
                    "Cặp bên trong là (3, 5) có tổng 3 + 5 = 8 khác 5 nên số này không thỏa mãn, in NO."
                ),
            },
        ],
        "steps": [
            "Đọc N dưới dạng xâu chữ số s và lấy độ dài L = len(s).",
            "Tính tổng chuẩn muc = int(s[0]) + int(s[L - 1]) từ cặp đầu - cuối.",
            "Duyệt chỉ số i từ 1 đến L // 2 - 1, so sánh int(s[i]) + int(s[L - 1 - i]) với muc.",
            "Nếu mọi cặp đều khớp thì in YES, gặp cặp lệch thì in NO.",
        ],
        "solution": (
            "# So sánh tổng từng cặp chữ số đối xứng với tổng cặp đầu cuối\n"
            "s = input().strip()\n"
            "dodai = len(s)\n"
            "muc = int(s[0]) + int(s[dodai - 1])\n"
            "hop_le = True\n"
            "for i in range(1, dodai // 2):\n"
            "    if int(s[i]) + int(s[dodai - 1 - i]) != muc:\n"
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
            ("10", 1),
            ("254", 1),
            ("999", 1),
            ("1000", 1),
            ("2547", 2),
            ("1354", 2),
            ("27916", 2),
            ("359426", 2),
            ("189027", 2),
            ("1000000", 2),
        ],
    },

    # 11. CS048
    {
        "id": "CS048",
        "title": "Hiệu số lớn nhất và nhỏ nhất từ các chữ số",
        "filename": "HIEUKAPREKAR.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong góc đọc sách của lớp 4B phường Hải Châu, bạn Hải Đăng đọc được "
            "câu chuyện thú vị về nhà toán học Ấn Độ Kaprekar và phép biến đổi sắp "
            "xếp chữ số. Từ một số nguyên dương N bất kỳ, Đăng sắp xếp lại các chữ "
            "số của N theo thứ tự giảm dần để được số lớn nhất, rồi sắp xếp theo thứ "
            "tự tăng dần để được số nhỏ nhất (các chữ số 0 ở đầu tự bỏ qua khi đọc số). "
            "Đăng muốn biết hiệu giữa hai số mới tạo ra bằng bao nhiêu."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tạo số lớn nhất bằng cách xếp các chữ số của N "
            "giảm dần, tạo số nhỏ nhất bằng cách xếp tăng dần (bỏ các số 0 vô nghĩa ở đầu) "
            "rồi tính hiệu của số lớn nhất trừ số nhỏ nhất."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên không âm là hiệu giữa số lớn nhất và số nhỏ nhất.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "314",
                "explanation": (
                    "Từ các chữ số 3, 1, 4 ta xếp giảm dần được số lớn nhất là 431 "
                    "và xếp tăng dần được số nhỏ nhất là 134. "
                    "Lấy 431 trừ 134 thu được hiệu bằng 297."
                ),
            },
            {
                "input": "2050",
                "explanation": (
                    "Bốn chữ số 2, 0, 5, 0 xếp giảm dần tạo thành 5200. "
                    "Xếp tăng dần được 0025, khi đổi thành số nguyên là 25 nên hiệu bằng 5200 - 25 = 5175."
                ),
            },
        ],
        "steps": [
            "Đọc số N dưới dạng xâu chữ số để tách rời từng chữ số.",
            "Sắp xếp danh sách chữ số tăng dần rồi ghép lại và đổi sang int để được số nhỏ nhất.",
            "Đảo ngược danh sách đã sắp xếp, ghép lại và đổi sang int để được số lớn nhất.",
            "Tính và in ra hiệu của số lớn nhất trừ đi số nhỏ nhất.",
        ],
        "solution": (
            "# Sắp xếp các chữ số tăng dần và giảm dần để lập hai số rồi tính hiệu\n"
            "s = input().strip()\n"
            "tang = sorted(s)\n"
            "giam = list(reversed(tang))\n"
            "so_nho = int(''.join(tang))\n"
            "so_lon = int(''.join(giam))\n"
            "print(so_lon - so_nho)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("314", 1),
            ("111", 1),
            ("100", 1),
            ("908", 1),
            ("2050", 2),
            ("6174", 2),
            ("100000", 2),
            ("987654", 2),
            ("555555", 2),
            ("1000000", 2),
        ],
    },

    # 12. CS049
    {
        "id": "CS049",
        "title": "Chữ số xuất hiện ít lần nhất",
        "filename": "CHUSOITNHAT.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Cuối tuần, bạn Mỹ Duyên theo bố đi thăm xưởng in tem nhãn tại phường "
            "Thanh Khê. Trên bảng điều khiển hiện lên mã số lô hàng N gồm nhiều chữ "
            "số ghép liền nhau. Chú kỹ thuật viên kiểm tra các khuôn chữ số đang dùng "
            "và muốn tìm xem trong những chữ số thực sự có mặt ở mã lô hàng, chữ số "
            "nào xuất hiện ít lần nhất cùng số lần xuất hiện của nó. Nếu nhiều chữ số "
            "có cùng số lần ít nhất thì chú chọn chữ số nhỏ hơn để kiểm tra trước."
        ),
        "requirement": (
            "Cho số nguyên dương N. Trong các chữ số có mặt trong N (xuất hiện ít nhất "
            "1 lần), hãy tìm chữ số có số lần xuất hiện ít nhất; nếu bằng nhau chọn chữ "
            "số nhỏ hơn, rồi in chữ số đó cùng số lần xuất hiện."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau dấu cách là chữ số tìm được và tần suất của nó.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "25225",
                "explanation": (
                    "Trong số 25225, chữ số 2 xuất hiện 3 lần còn chữ số 5 xuất hiện 2 lần. "
                    "Chữ số có mặt ít lần hơn là 5 với tần suất 2 nên ta thu được cặp 5 2."
                ),
            },
            {
                "input": "70470",
                "explanation": (
                    "Thống kê các chữ số có mặt trong 70470: chữ số 0 có 2 lần, chữ số 4 có 1 lần và chữ số 7 có 2 lần. "
                    "Ít nhất là chữ số 4 xuất hiện 1 lần, tương ứng cặp 4 1."
                ),
            },
        ],
        "steps": [
            "Đọc N dưới dạng xâu ký tự và tạo mảng đếm gồm 10 phần tử ứng với các chữ số 0 đến 9.",
            "Duyệt từng ký tự của xâu để tăng bộ đếm cho chữ số tương ứng.",
            "Duyệt d từ 0 đến 9, chỉ xét các chữ số có tần suất lớn hơn 0 và cập nhật giá trị nhỏ nhất.",
            "Do duyệt d tăng dần và chỉ cập nhật khi nhỏ hơn chặt, ta tự động chọn chữ số nhỏ hơn khi bằng nhau.",
        ],
        "solution": (
            "# Đếm tần suất 10 chữ số rồi duyệt từ 0 đến 9 để tìm tần suất dương nhỏ nhất\n"
            "s = input().strip()\n"
            "dem = [0] * 10\n"
            "for ch in s:\n"
            "    dem[ord(ch) - 48] += 1\n"
            "cs_min = -1\n"
            "lan_min = len(s) + 1\n"
            "for d in range(10):\n"
            "    if dem[d] > 0 and dem[d] < lan_min:\n"
            "        lan_min = dem[d]\n"
            "        cs_min = d\n"
            "print(cs_min, lan_min)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7", 1),
            ("121", 1),
            ("555", 1),
            ("1000", 1),
            ("25225", 2),
            ("70470", 2),
            ("987654", 2),
            ("331122", 2),
            ("1000000", 2),
            ("889998", 2),
        ],
    },

    # 13. CS050
    {
        "id": "CS050",
        "title": "Đếm số chia hết cho 9 có tận cùng bằng D",
        "filename": "SOCHIA9DUOID.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hội chợ sách thiếu nhi tại khu du lịch xã Bà Nà phát hành các phiếu dự "
            "thưởng đánh số liên tiếp từ 1 đến N. Ban tổ chức công bố giải khuyến khích "
            "dành cho mọi tấm phiếu mang số vừa có tổng các chữ số chia hết cho 9, vừa "
            "có chữ số hàng đơn vị đúng bằng D. Vì số lượng phiếu phát hành lên tới "
            "hàng nghìn tỷ trong đợt phát hành trực tuyến, bạn Nhật Minh cần tìm một "
            "cách đếm trực tiếp theo chu kỳ thay vì kiểm tra từng số một."
        ),
        "requirement": (
            "Cho số nguyên dương N và chữ số D (0 <= D <= 9). Hãy đếm xem có bao nhiêu "
            "số nguyên dương không vượt quá N có tổng chữ số chia hết cho 9 và chữ số "
            "tận cùng bằng D."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên N và D cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số lượng số thỏa mãn.",
        "constraints": "1 <= N <= 10^12; 0 <= D <= 9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 0 <= D <= 9.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 0 <= D <= 9.",
        ],
        "examples": [
            {
                "input": "200 8",
                "explanation": (
                    "Số nguyên dương nhỏ nhất chia hết cho 9 và tận cùng bằng 8 là 18. "
                    "Các số tiếp theo cách đều nhau 90 đơn vị, gồm 18, 108 và 198 không vượt quá 200. "
                    "Tổng cộng có 3 số thỏa mãn."
                ),
            },
            {
                "input": "500 5",
                "explanation": (
                    "Số đầu tiên chia hết cho 9 có chữ số cuối là 5 là 45. "
                    "Cộng thêm từng bước 90 ta lần lượt có 45, 135, 225, 315, 405 và 495, tất cả gồm 6 số."
                ),
            },
        ],
        "steps": [
            "Nhận xét số có tổng chữ số chia hết cho 9 tương đương chia hết cho 9 và tận cùng D tức chia 10 dư D.",
            "Tìm số nguyên dương đầu tiên x0 trong đoạn từ 1 đến 90 thỏa x0 % 9 == 0 và x0 % 10 == D.",
            "Vì BCNN(9, 10) = 90 nên các số thỏa mãn tạo thành cấp số cộng bắt đầu từ x0 với công sai 90.",
            "Nếu N < x0 thì in 0, ngược lại in (N - x0) // 90 + 1.",
        ],
        "solution": (
            "# Tìm số đầu tiên x0 trong 1..90 thỏa mãn rồi đếm theo bước nhảy 90 trong O(1)\n"
            "n, d = map(int, input().split())\n"
            "x0 = 0\n"
            "for x in range(1, 91):\n"
            "    if x % 9 == 0 and x % 10 == d:\n"
            "        x0 = x\n"
            "        break\n"
            "if n < x0:\n"
            "    print(0)\n"
            "else:\n"
            "    print((n - x0) // 90 + 1)"
        ),
        "starterCode": (
            "n, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("200 8", 1),
            ("500 5", 1),
            ("50 0", 1),
            ("100000 9", 1),
            ("1000000000 0", 2),
            ("1000000000000 1", 2),
            ("987654321098 7", 2),
            ("90 0", 2),
            ("89 0", 2),
            ("123456789012 4", 2),
        ],
    },

    # 14. CS051
    {
        "id": "CS051",
        "title": "Thống kê chữ số của số nguyên lớn",
        "filename": "TANSUATCSLON.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Phòng lưu trữ dữ liệu khí tượng tại phường Sơn Trà mã hóa mỗi bản ghi "
            "cảm biến thành một số nguyên dương rất lớn có thể tới 18 chữ số. Để kiểm "
            "tra xem cảm biến có bị kẹt phím số nào hay không, chú kỹ sư nhờ bạn Anh "
            "Thư lập bảng thống kê số lần xuất hiện của từng chữ số thực sự có mặt "
            "trong mã bản ghi N. Bảng cần sắp xếp từ chữ số nhỏ đến lớn để chú đối "
            "chiếu nhanh với biểu đồ chuẩn."
        ),
        "requirement": (
            "Cho số nguyên dương rất lớn N. Hãy thống kê số lần xuất hiện của từng chữ "
            "số có mặt trong N theo thứ tự chữ số tăng dần."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": (
            "Gồm nhiều dòng, mỗi dòng ghi chữ số d (tăng dần) và số lần xuất hiện của d "
            "trong N cách nhau một dấu cách; chỉ in các chữ số xuất hiện ít nhất 1 lần."
        ),
        "constraints": "10 <= N <= 10^18.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 10^6.",
            "Subtest 2 (60%): 10 <= N <= 10^18.",
        ],
        "examples": [
            {
                "input": "2026",
                "explanation": (
                    "Trong số 2026 có các chữ số 0, 2 và 6 xuất hiện. "
                    "Chữ số 0 xuất hiện 1 lần, chữ số 2 xuất hiện 2 lần và chữ số 6 xuất hiện 1 lần. "
                    "Ghi theo thứ tự tăng dần ta được ba dòng 0 1, 2 2 và 6 1."
                ),
            },
            {
                "input": "99115",
                "explanation": (
                    "Các chữ số có mặt trong 99115 là 1, 5 và 9 với tần suất lần lượt là 2, 1 và 2. "
                    "In từng cặp theo thứ tự chữ số tăng dần ta có các dòng 1 2, 5 1 và 9 2."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên lớn N dưới dạng xâu ký tự để xử lý gọn nhẹ không sợ tràn số.",
            "Khởi tạo bảng đếm gồm 10 phần tử ban đầu đều bằng 0.",
            "Duyệt từng ký tự trong xâu và cộng 1 vào vị trí chữ số tương ứng.",
            "Duyệt d từ 0 đến 9, với mỗi d có bộ đếm dương thì in ra d và tần suất trên một dòng.",
        ],
        "solution": (
            "# Đọc N thành xâu và thống kê tần suất 10 chữ số theo thứ tự tăng dần\n"
            "s = input().strip()\n"
            "bang = [0] * 10\n"
            "for ch in s:\n"
            "    bang[int(ch)] += 1\n"
            "for d in range(10):\n"
            "    if bang[d] > 0:\n"
            "        print(d, bang[d])"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2026", 1),
            ("99115", 1),
            ("10", 1),
            ("1000000", 1),
            ("102345678901234567", 2),
            ("999999999999999999", 2),
            ("1000000000000000000", 2),
            ("550055005500550055", 2),
            ("987654321012345678", 2),
            ("777000111222333444", 2),
        ],
    },

    # 15. CS052
    {
        "id": "CS052",
        "title": "Số đối xứng lớn nhất không vượt quá N",
        "filename": "DOIXUNGTRUOC.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đồng hồ đo quãng đường trên chiếc xe đạp điện mới của bố bạn Trung Hiếu "
            "ở phường An Hải vừa nhảy tới mốc N kilômét. Hiếu rất thích những con số "
            "đọc xuôi hay đọc ngược đều giống hệt nhau nên muốn biết mốc số đối xứng "
            "lớn nhất mà đồng hồ đã đi qua hoặc đang đứng tại đó. Vì đồng hồ mô phỏng "
            "có thể hiển thị số rất lớn tới hàng nghìn tỷ, Hiếu cần xây trực tiếp từ "
            "nửa trái của số N thay vì đếm lùi từng đơn vị."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tìm số đối xứng (đọc từ trái sang phải giống "
            "từ phải sang trái) lớn nhất không vượt quá N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra số đối xứng lớn nhất không vượt quá N.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "1234",
                "explanation": (
                    "Nửa trái của 1234 là 12, ghép đối xứng lại ta được số 1221. "
                    "Do 1221 nhỏ hơn hoặc bằng 1234 và lớn hơn mọi số đối xứng nhỏ hơn khác nên đáp án là 1221."
                ),
            },
            {
                "input": "1000",
                "explanation": (
                    "Số 1000 có dạng lũy thừa của 10 nên nếu giữ 4 chữ số thì số đối xứng nhỏ nhất là 1001, đã vượt quá 1000. "
                    "Giảm xuống còn 3 chữ số ta chọn số đối xứng lớn nhất gồm toàn chữ số 9 là 999."
                ),
            },
        ],
        "steps": [
            "Nếu N < 10 thì chính N là số đối xứng lớn nhất; nếu N bằng 10^(k-1) thì đáp án là N - 1.",
            "Lấy nửa trái gồm (k + 1) // 2 chữ số đầu của N rồi phản chiếu sang nửa phải để tạo ứng viên đầu.",
            "Nếu ứng viên này không vượt quá N thì chọn ngay làm đáp án.",
            "Ngược lại giảm nửa trái đi 1 đơn vị rồi phản chiếu lại để thu được số đối xứng lớn nhất không quá N.",
        ],
        "solution": (
            "# Xây trực tiếp số đối xứng từ nửa trái của N trong O(log N)\n"
            "n = int(input())\n"
            "s = str(n)\n"
            "k = len(s)\n"
            "if n < 10:\n"
            "    print(n)\n"
            "elif n == 10 ** (k - 1):\n"
            "    print(n - 1)\n"
            "else:\n"
            "    nua = (k + 1) // 2\n"
            "    trai = s[:nua]\n"
            "    if k % 2 == 0:\n"
            "        ung_vien = int(trai + trai[::-1])\n"
            "    else:\n"
            "        ung_vien = int(trai + trai[:-1][::-1])\n"
            "    if ung_vien <= n:\n"
            "        print(ung_vien)\n"
            "    else:\n"
            "        trai2 = str(int(trai) - 1)\n"
            "        if k % 2 == 0:\n"
            "            print(int(trai2 + trai2[::-1]))\n"
            "        else:\n"
            "            print(int(trai2 + trai2[:-1][::-1]))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("9", 1),
            ("10", 1),
            ("1234", 1),
            ("10000", 1),
            ("1000000", 2),
            ("1000000000000", 2),
            ("100000000001", 2),
            ("123456789012", 2),
            ("987654321000", 2),
            ("555555555555", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM XAU-KY-TU (7 bài: XK046 - XK052)
    # ------------------------------------------------------------------

    # 16. XK046
    {
        "id": "XK046",
        "title": "Viết hoa chữ cái đầu và cuối mỗi từ",
        "filename": "HOADAUCUOI.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho triển lãm báo tường ở Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Hải Châu, bạn Thanh Mai được giao trang trí các dòng khẩu hiệu cổ động. "
            "Để dòng chữ trông nổi bật trên nền giấy màu, Mai nghĩ ra kiểu trình bày "
            "mới: với từng từ viết bằng chữ thường cách nhau một dấu cách, chữ cái đầu "
            "tiên và chữ cái cuối cùng của từ đó đều được phóng to thành chữ in hoa. "
            "Mai muốn chuyển đổi nhanh cả tiêu đề dài mà không bị sót chữ nào."
        ),
        "requirement": (
            "Cho xâu S gồm các từ chỉ chứa chữ cái tiếng Anh viết thường, cách nhau "
            "đúng một dấu cách. Hãy viết hoa chữ cái đầu và chữ cái cuối của mỗi từ."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S.",
        "outputDesc": "In ra xâu kết quả sau khi viết hoa chữ cái đầu và cuối mỗi từ.",
        "constraints": "1 <= |S| <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "song han da nang",
                "explanation": (
                    "Đổi chữ đầu và cuối của từng từ: song thành SonG, han thành HaN, "
                    "da thành DA và nang thành NanG. "
                    "Ghép lại bằng dấu cách ta nhận được SonG HaN DA NanG."
                ),
            },
            {
                "input": "a hoc sinh gioi",
                "explanation": (
                    "Từ a chỉ có một ký tự nên viết hoa thành A. "
                    "Ba từ còn lại lần lượt trở thành HoC, SinH và GioI, tạo thành A HoC SinH GioI."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và tách thành danh sách các từ dựa theo dấu cách.",
            "Với mỗi từ w, nếu chỉ có 1 ký tự thì đổi thành w.upper().",
            "Nếu từ có từ 2 ký tự trở lên thì ghép chữ đầu viết hoa, phần giữa giữ nguyên và chữ cuối viết hoa.",
            "Nối tất cả các từ đã biến đổi bằng một dấu cách và in ra màn hình.",
        ],
        "solution": (
            "# Tách từng từ và viết hoa ký tự đầu cùng ký tự cuối của mỗi từ\n"
            "s = input().strip()\n"
            "cac_tu = s.split(' ')\n"
            "kq = []\n"
            "for w in cac_tu:\n"
            "    if len(w) == 1:\n"
            "        kq.append(w.upper())\n"
            "    else:\n"
            "        kq.append(w[0].upper() + w[1:-1] + w[-1].upper())\n"
            "print(' '.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("song han da nang", 1),
            ("a hoc sinh gioi", 1),
            ("z", 1),
            ("tin hoc tre bang a mot", 1),
            (" ".join(["danang"] * 500), 2),
            (" ".join(["a", "bc", "def", "ghij"] * 400), 2),
            (" ".join(["hoaxuan", "lienchieu", "sontra"] * 300), 2),
            ("x" * 2000, 2),
            (" ".join(["k"] * 2500), 2),
            (" ".join(["thieunhi", "thanhpho", "biendoi"] * 350), 2),
        ],
    },

    # 17. XK047
    {
        "id": "XK047",
        "title": "Đếm chữ hoa, chữ thường và chữ số",
        "filename": "DEM3LOAIKT.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong tiết thực hành an toàn thông tin tại lớp 5A phường Cẩm Lệ, cô giáo "
            "hướng dẫn học sinh kiểm tra độ mạnh của một mật khẩu mẫu S. Một mật khẩu "
            "tốt thường kết hợp đủ cả chữ cái in hoa, chữ cái in thường và chữ số, "
            "đôi khi xen thêm vài ký hiệu đặc biệt. Bạn Quang Vinh đang xây dựng bộ "
            "đếm tự động để thống kê chính xác số lượng của từng nhóm ký tự trong xâu "
            "S trước khi đánh giá điểm an toàn."
        ),
        "requirement": (
            "Cho xâu ký tự S không chứa dấu cách. Hãy đếm số lượng chữ cái in hoa "
            "(A-Z), chữ cái in thường (a-z) và chữ số (0-9) xuất hiện trong S."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu ký tự S.",
        "outputDesc": (
            "In ra ba số nguyên cách nhau bởi dấu cách lần lượt là số chữ cái in hoa, "
            "số chữ cái in thường và số chữ số."
        ),
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "DaNang2026@",
                "explanation": (
                    "Trong xâu DaNang2026@ có 2 chữ in hoa là D, N và 4 chữ in thường là a, a, n, g. "
                    "Phần số gồm 4 chữ số 2, 0, 2, 6 còn ký tự @ không thuộc ba nhóm này. "
                    "Ba số đếm lần lượt là 2 4 4."
                ),
            },
            {
                "input": "A1b2C3d",
                "explanation": (
                    "Xâu gồm 2 chữ cái in hoa (A, C), 2 chữ cái in thường (b, d) và 3 chữ số (1, 2, 3). "
                    "Do đó ta nhận được bộ ba số 2 2 3."
                ),
            },
        ],
        "steps": [
            "Đọc xâu S và khởi tạo ba biến đếm hoa, thuong, so bằng 0.",
            "Duyệt lần lượt từng ký tự ch trong xâu S.",
            "Phân loại ch theo ba khoảng mã ASCII: 'A'..'Z', 'a'..'z' và '0'..'9' để tăng biến tương ứng.",
            "In ra ba biến đếm cách nhau bởi một dấu cách.",
        ],
        "solution": (
            "# Duyệt một lượt qua xâu S và đếm riêng chữ hoa, chữ thường, chữ số\n"
            "s = input().strip()\n"
            "hoa = 0\n"
            "thuong = 0\n"
            "so = 0\n"
            "for ch in s:\n"
            "    if 'A' <= ch <= 'Z':\n"
            "        hoa += 1\n"
            "    elif 'a' <= ch <= 'z':\n"
            "        thuong += 1\n"
            "    elif '0' <= ch <= '9':\n"
            "        so += 1\n"
            "print(hoa, thuong, so)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("DaNang2026@", 1),
            ("A1b2C3d", 1),
            ("@@@###", 1),
            ("PYTHON311abc", 1),
            ("Ab3#" * 2500, 2),
            ("Z" * 10000 + "a" * 15000 + "9" * 5000, 2),
            ("TinHocTre2026_DaNang!" * 1000, 2),
            ("0123456789" * 3000, 2),
            ("aA1bB2cC3!@#" * 2000, 2),
            ("HelloWorld_2026" * 3000, 2),
        ],
    },

    # 18. XK048
    {
        "id": "XK048",
        "title": "Kiểm tra chuỗi trò chơi nối chữ",
        "filename": "NOICHU.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Giờ sinh hoạt ngoại khóa tại sân trường phường Ngũ Hành Sơn, cả lớp chơi "
            "trò nối chữ tiếng Anh không dấu cực kỳ sôi nổi. Mỗi bạn lần lượt đọc một "
            "từ sao cho chữ cái cuối cùng của từ trước trùng khớp với chữ cái đầu tiên "
            "của từ liền sau, không phân biệt chữ hoa hay chữ thường. Bạn Ngọc Diệp "
            "làm thư ký ghi chép lại toàn bộ dãy N từ trên một dòng và muốn kiểm tra "
            "xem chuỗi vừa chơi có hoàn toàn đúng luật hay không."
        ),
        "requirement": (
            "Cho một dòng gồm N từ tiếng Anh (chỉ chứa chữ cái A-Z, a-z) cách nhau "
            "bởi dấu cách. Hãy kiểm tra xem chữ cái cuối của mỗi từ có bằng chữ cái "
            "đầu của từ kế tiếp (không phân biệt hoa thường) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa N từ cách nhau bởi dấu cách.",
        "outputDesc": "In ra YES nếu chuỗi nối chữ hợp lệ, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^4; độ dài xâu đầu vào không quá 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50.",
            "Subtest 2 (60%): 2 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "Cam meo Ong ga",
                "explanation": (
                    "Chữ cuối của Cam là m trùng chữ đầu của meo; chữ cuối o của meo trùng O của Ong. "
                    "Tiếp theo chữ g của Ong trùng chữ g của ga nên mọi cặp liền kề đều khớp, trả về YES."
                ),
            },
            {
                "input": "Hoa anh Dao mai",
                "explanation": (
                    "Cặp Hoa và anh nối đúng nhờ chữ a. "
                    "Tuy nhiên từ anh kết thúc bằng h còn từ Dao bắt đầu bằng D khác nhau nên chuỗi không hợp lệ, in NO."
                ),
            },
        ],
        "steps": [
            "Đọc cả dòng rồi tách thành danh sách các từ.",
            "Duyệt chỉ số i từ 0 đến số từ trừ 2 để kiểm tra từng cặp từ liền kề.",
            "Đổi chữ cái cuối của từ thứ i và chữ cái đầu của từ thứ i + 1 về chữ thường rồi so sánh.",
            "Nếu có bất kỳ cặp nào khác nhau thì kết luận NO, còn khớp hết thì in YES.",
        ],
        "solution": (
            "# Tách danh sách từ và kiểm tra từng cặp liền kề không phân biệt hoa thường\n"
            "tu = input().split()\n"
            "dung = True\n"
            "for i in range(len(tu) - 1):\n"
            "    if tu[i][-1].lower() != tu[i + 1][0].lower():\n"
            "        dung = False\n"
            "        break\n"
            "if dung:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "tu = input().split()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("Cam meo Ong ga", 1),
            ("Hoa anh Dao mai", 1),
            ("A a", 1),
            ("Sun net Top pen Note ear", 1),
            (" ".join(["ab", "bc", "ca"] * 1000), 2),
            (" ".join(["ab", "bc", "ca"] * 1000 + ["xz"]), 2),
            (" ".join(["Alpha", "Ant", "Tree", "Eagle", "Era"] * 600), 2),
            (" ".join(["x"] * 5000), 2),
            (" ".join(["Cat", "Top"] * 1500 + ["Pen", "Mat"]), 2),
            (" ".join(["Da", "An", "Nam", "Mai", "It", "Ta", "Anh", "Hoa", "Ao", "Ong", "Ga", "Am", "Me", "Em", "Mu", "Ut", "To", "Oc", "Ca", "Ad"] * 200), 2),
        ],
    },

    # 19. XK049
    {
        "id": "XK049",
        "title": "Đảo ngược đoạn chữ trong dấu ngoặc",
        "filename": "DAONGOAC.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Khi tham gia giải mật thư ở trại hè phường Liên Chiểu, tổ của bạn Hoàng "
            "Nam nhận được một mảnh giấy ghi xâu ký tự S có xen lẫn các cặp ngoặc đơn "
            "không lồng nhau. Gợi ý dưới góc giấy cho biết những đoạn chữ nằm trong "
            "cặp ngoặc đơn đã bị viết ngược lại để đánh lạc hướng người đọc. Để giải "
            "mã thông điệp thật, Nam cần đảo ngược thứ tự các ký tự bên trong từng cặp "
            "ngoặc rồi xóa bỏ toàn bộ dấu ngoặc đi."
        ),
        "requirement": (
            "Cho xâu S chứa các cặp ngoặc đơn '(' và ')' hợp lệ, không lồng nhau. "
            "Hãy đảo ngược đoạn ký tự nằm trong mỗi cặp ngoặc và loại bỏ các dấu ngoặc."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu ký tự S.",
        "outputDesc": "In ra xâu kết quả sau khi giải mã.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "da(gnan)2026",
                "explanation": (
                    "Phần da và 2026 nằm ngoài ngoặc nên giữ nguyên vị trí. "
                    "Đoạn gnan nằm trong ngoặc được đảo ngược thành nang rồi bỏ cặp ngoặc. "
                    "Ghép lại ta được xâu danang2026."
                ),
            },
            {
                "input": "(gnos)han(ohp)co",
                "explanation": (
                    "Đảo ngược đoạn gnos trong cặp ngoặc đầu thành song và đảo ohp thành pho. "
                    "Ghép cùng hai đoạn ngoài ngoặc là han và co ta thu được songhanphoco."
                ),
            },
        ],
        "steps": [
            "Tạo danh sách kết quả chính, danh sách đệm cho đoạn trong ngoặc và cờ trạng thái đang ở trong ngoặc.",
            "Duyệt từng ký tự của xâu S từ trái sang phải.",
            "Khi gặp '(' thì bật cờ và làm rỗng bộ đệm; khi gặp ')' thì đảo ngược bộ đệm, nối vào kết quả rồi tắt cờ.",
            "Với các ký tự thường, đưa vào bộ đệm nếu đang trong ngoặc, ngược lại đưa thẳng vào kết quả.",
        ],
        "solution": (
            "# Duyệt tuyến tính một lượt, dùng bộ đệm đảo ngược từng đoạn trong cặp ngoặc\n"
            "s = input().strip()\n"
            "kq = []\n"
            "dem = []\n"
            "trong_ngoac = False\n"
            "for ch in s:\n"
            "    if ch == '(':\n"
            "        trong_ngoac = True\n"
            "        dem = []\n"
            "    elif ch == ')':\n"
            "        dem.reverse()\n"
            "        kq.extend(dem)\n"
            "        trong_ngoac = False\n"
            "    else:\n"
            "        if trong_ngoac:\n"
            "            dem.append(ch)\n"
            "        else:\n"
            "            kq.append(ch)\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("da(gnan)2026", 1),
            ("(gnos)han(ohp)co", 1),
            ("khongcongoac", 1),
            ("a()b(cd)e", 1),
            ("(cba)def" * 2000, 2),
            ("(" + "abcde" * 3000 + ")", 2),
            ("ab(12345)cd(xyz)" * 1500, 2),
            ("p" * 10000 + "(" + "qrst" * 2000 + ")", 2),
            ("(a)(b)(c)(d)" * 2000, 2),
            ("hoaxuan(gnanad)2026" * 1000, 2),
        ],
    },

    # 20. XK050
    {
        "id": "XK050",
        "title": "Đếm số lần chuyển giữa nguyên âm và phụ âm",
        "filename": "DOINGUYENPHU.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ câu lạc bộ tiếng Anh tại Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Hải Châu, cô giáo cho học sinh luyện phát âm bằng cách quan sát nhịp xen "
            "kẽ giữa nguyên âm (a, e, i, o, u) và các phụ âm còn lại trong một từ. "
            "Mỗi khi hai chữ cái đứng cạnh nhau thuộc hai loại khác nhau, nhịp đọc "
            "được tính là một lần chuyển đổi. Bạn Phương Uyên muốn đếm thật chính xác "
            "số lần chuyển đổi đó trong từng từ tiếng Anh cô đọc lên."
        ),
        "requirement": (
            "Cho một từ S chỉ gồm các chữ cái tiếng Anh viết thường (a..z). Hãy đếm "
            "số vị trí chuyển đổi giữa nguyên âm (a, e, i, o, u) và phụ âm ở hai ký tự liền kề."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa từ S.",
        "outputDesc": "In ra một số nguyên là số lần chuyển đổi giữa nguyên âm và phụ âm.",
        "constraints": "2 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= |S| <= 200.",
            "Subtest 2 (60%): 2 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "danang",
                "explanation": (
                    "Các ký tự của danang thuộc loại: d(phụ), a(nguyên), n(phụ), a(nguyên), n(phụ), g(phụ). "
                    "Có 4 vị trí đổi loại là d-a, a-n, n-a và a-n nên tổng số lần chuyển bằng 4."
                ),
            },
            {
                "input": "beautiful",
                "explanation": (
                    "Nhóm nguyên âm e-a-u đứng liền nhau không tạo chuyển đổi bên trong. "
                    "Các vị trí đổi loại gồm b-e, u-t, t-i, i-f, f-u và u-l, tổng cộng 6 lần."
                ),
            },
        ],
        "steps": [
            "Đọc từ S và xác định tập nguyên âm gồm 5 ký tự 'a', 'e', 'i', 'o', 'u'.",
            "Ghi nhận trạng thái nguyên âm hay phụ âm của ký tự đầu tiên S[0].",
            "Duyệt các ký tự tiếp theo từ S[1] đến hết xâu, so sánh loại hiện tại với loại đứng trước.",
            "Mỗi lần hai trạng thái khác nhau thì tăng biến đếm lên 1 và cập nhật trạng thái trước đó.",
        ],
        "solution": (
            "# So sánh trạng thái nguyên âm / phụ âm của từng cặp ký tự liền kề\n"
            "s = input().strip()\n"
            "nguyen_am = 'aeiou'\n"
            "truoc = s[0] in nguyen_am\n"
            "dem = 0\n"
            "for i in range(1, len(s)):\n"
            "    hien = s[i] in nguyen_am\n"
            "    if hien != truoc:\n"
            "        dem += 1\n"
            "        truoc = hien\n"
            "print(dem)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("danang", 1),
            ("beautiful", 1),
            ("aeiou", 1),
            ("bcdfg", 1),
            ("ab" * 15000, 2),
            ("a" * 10000 + "b" * 10000 + "e" * 10000, 2),
            ("aeiobcdf" * 3000, 2),
            ("hoavangdanang" * 2000, 2),
            ("uoiea" * 5000 + "z", 2),
            ("ba" * 25000, 2),
        ],
    },

    # 21. XK051
    {
        "id": "XK051",
        "title": "Tìm mọi vị trí xuất hiện của xâu mẫu",
        "filename": "TIMMAUKMP.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Phòng thí nghiệm Sinh học trẻ tại phường Hòa Xuân vừa thu được một chuỗi "
            "ký tự mô phỏng đoạn gen S dài hàng chục nghìn ký tự. Cô hướng dẫn yêu cầu "
            "bạn Minh Quân tìm tất cả vị trí xuất hiện của một đoạn mẫu P bên trong S, "
            "tính cả các lần xuất hiện gối chồng lên nhau. Vì chuỗi rất dài nên cách so "
            "khớp từng vị trí thông thường sẽ bị chậm; Quân quyết định áp dụng bảng tiền "
            "tố KMP để định vị nhanh toàn bộ dấu vết của P."
        ),
        "requirement": (
            "Cho xâu văn bản S và xâu mẫu P. Hãy tìm tất cả các vị trí bắt đầu (đánh số "
            "từ 1) mà P xuất hiện trong S, tính cả các vị trí chồng lấp nhau."
        ),
        "inputDesc": (
            "Gồm hai dòng: dòng 1 chứa xâu văn bản S, dòng 2 chứa xâu mẫu P "
            "(đảm bảo P xuất hiện ít nhất một lần trong S)."
        ),
        "outputDesc": (
            "Dòng 1 ghi tổng số lần xuất hiện của P trong S; "
            "dòng 2 ghi tất cả các vị trí bắt đầu tăng dần cách nhau bởi dấu cách."
        ),
        "constraints": "1 <= |P| <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |P| <= |S| <= 500.",
            "Subtest 2 (60%): 1 <= |P| <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "ababa\naba",
                "explanation": (
                    "Xâu mẫu aba khớp với S tại vị trí 1 (đoạn ký tự 1..3) và chồng lấp tại vị trí 3 (đoạn ký tự 3..5). "
                    "Vì vậy có tất cả 2 lần xuất hiện ở các vị trí 1 và 3."
                ),
            },
            {
                "input": "aaaaa\naa",
                "explanation": (
                    "Trong xâu năm chữ a liên tiếp, xâu mẫu aa xuất hiện tại mọi cặp kề nhau bắt đầu ở 1, 2, 3 và 4. "
                    "Do đó dòng đầu in 4 và dòng sau in 1 2 3 4."
                ),
            },
        ],
        "steps": [
            "Xây dựng mảng tiền tố pi cho xâu mẫu P sao cho pi[i] là độ dài tiền tố thực sự dài nhất trùng hậu tố của P[0..i].",
            "Duyệt xâu văn bản S với con trỏ j đang khớp trên P; nếu lệch ký tự thì lùi j về pi[j - 1].",
            "Mỗi khi j đạt bằng độ dài P, ghi nhận vị trí 1-based là i - m + 2 rồi tiếp tục lùi j về pi[j - 1] để tìm cả đoạn chồng lấp.",
            "In số lượng vị trí tìm được ở dòng 1 và danh sách vị trí cách nhau dấu cách ở dòng 2.",
        ],
        "solution": (
            "# Thuật toán KMP xây mảng tiền tố pi rồi quét xâu S trong O(|S| + |P|)\n"
            "s = input().strip()\n"
            "p = input().strip()\n"
            "n = len(s)\n"
            "m = len(p)\n"
            "pi = [0] * m\n"
            "j = 0\n"
            "for i in range(1, m):\n"
            "    while j > 0 and p[i] != p[j]:\n"
            "        j = pi[j - 1]\n"
            "    if p[i] == p[j]:\n"
            "        j += 1\n"
            "        pi[i] = j\n"
            "vi_tri = []\n"
            "j = 0\n"
            "for i in range(n):\n"
            "    while j > 0 and s[i] != p[j]:\n"
            "        j = pi[j - 1]\n"
            "    if s[i] == p[j]:\n"
            "        j += 1\n"
            "        if j == m:\n"
            "            vi_tri.append(str(i - m + 2))\n"
            "            j = pi[j - 1]\n"
            "print(len(vi_tri))\n"
            "print(' '.join(vi_tri))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "p = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("ababa\naba", 1),
            ("aaaaa\naa", 1),
            ("danangxanhsachdep\nang", 1),
            ("abcabcabc\nabcabc", 1),
            ("a" * 30000 + "b\n" + "a" * 10000 + "b", 2),
            (("a" * 2000 + "b") * 10 + "\n" + "a" * 2000 + "b", 2),
            ("abacaba" * 500 + "\nabacaba", 2),
            ("xyz" * 4000 + "abc\nabc", 2),
            ("abab" * 1000 + "\nababab", 2),
            ("b" + "a" * 40000 + "c\n" + "a" * 20000 + "c", 2),
        ],
    },

    # 22. XK052
    {
        "id": "XK052",
        "title": "Xâu xoay vòng nhỏ nhất theo thứ tự từ điển",
        "filename": "XOAYXAUMIN.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Ở lễ hội đèn lồng bên cầu Rồng thuộc phường An Hải, mỗi chiếc đèn trụ "
            "tròn được dán quanh thân một vòng chữ cái thường S khép kín. Khi xoay "
            "chiếc đèn theo chiều ngang, người đứng xem có thể đọc được nhiều xâu khác "
            "nhau tùy vị trí bắt đầu. Để lập danh mục phân loại các mẫu đèn không bị "
            "nhầm lẫn giữa những vòng chữ giống hệt nhau, bạn Khánh Linh cần tìm cách "
            "đọc nhỏ nhất theo thứ tự từ điển trong tất cả các phép xoay vòng của S."
        ),
        "requirement": (
            "Cho xâu S chỉ gồm các chữ cái tiếng Anh viết thường. Hãy tìm xâu có thứ tự "
            "từ điển nhỏ nhất trong tất cả các phép xoay vòng của S."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa xâu S.",
        "outputDesc": "In ra xâu xoay vòng nhỏ nhất theo thứ tự từ điển.",
        "constraints": "1 <= |S| <= 2 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 2 000.",
        ],
        "examples": [
            {
                "input": "danang",
                "explanation": (
                    "Sáu phép xoay vòng của danang gồm danang, anangd, nangda, angdan, ngdana và gdanan. "
                    "So sánh theo thứ tự từ điển, anangd đứng trước angdan vì ký tự thứ ba là a nhỏ hơn g. "
                    "Do đó xâu nhỏ nhất là anangd."
                ),
            },
            {
                "input": "caba",
                "explanation": (
                    "Bốn cách xoay của caba là caba, abac, baca và acab. "
                    "Giữa abac và acab, chữ cái thứ hai b nhỏ hơn c nên abac nhỏ nhất."
                ),
            },
        ],
        "steps": [
            "Nhân đôi xâu thành T = S + S để mọi phép xoay vòng độ dài n trở thành một đoạn liên tiếp của T.",
            "Dùng thuật toán hai con trỏ i = 0, j = 1 cùng độ dài khớp k = 0 để so sánh hai ứng viên bắt đầu tại i và j.",
            "Nếu T[i + k] > T[j + k] thì loại toàn bộ vị trí từ i đến i + k bằng cách đặt i = i + k + 1; ngược lại nhảy j = j + k + 1.",
            "Khi vòng lặp kết thúc, lấy vị trí nhỏ hơn giữa i và j làm điểm bắt đầu rồi cắt đúng n ký tự của T.",
        ],
        "solution": (
            "# Thuật toán hai con trỏ tìm phép xoay vòng nhỏ nhất trong O(|S|)\n"
            "s = input().strip()\n"
            "n = len(s)\n"
            "t = s + s\n"
            "i = 0\n"
            "j = 1\n"
            "k = 0\n"
            "while i < n and j < n and k < n:\n"
            "    if t[i + k] == t[j + k]:\n"
            "        k += 1\n"
            "    else:\n"
            "        if t[i + k] > t[j + k]:\n"
            "            i = i + k + 1\n"
            "        else:\n"
            "            j = j + k + 1\n"
            "        if i == j:\n"
            "            j += 1\n"
            "        k = 0\n"
            "bat_dau = i if i < j else j\n"
            "print(t[bat_dau : bat_dau + n])"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("danang", 1),
            ("caba", 1),
            ("a", 1),
            ("zyxwvutsrqponmlkjihgfedcba", 1),
            ("a" * 1999 + "b", 2),
            ("b" * 1000 + "a" + "b" * 999, 2),
            ("ba" * 999 + "aa", 2),
            ("cba" * 666 + "aa", 2),
            ("abacabad" * 250, 2),
            ("z" * 500 + "a" * 500 + "m" * 500 + "a" * 499 + "a", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM DANH-SACH (7 bài: DL046 - DL052)
    # ------------------------------------------------------------------

    # 23. DL046
    {
        "id": "DL046",
        "title": "Đếm số điểm đỉnh và điểm thung lũng",
        "filename": "DINHVATHUNG.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong chuyến dã ngoại học tập men theo triền núi ở xã Bà Nà, nhóm học "
            "sinh lớp 5 ghi lại độ cao của N cột mốc dọc tuyến đường đi bộ thành một "
            "dãy số nguyên dương. Một cột mốc nằm giữa hành trình được gọi là điểm "
            "đỉnh nếu cao hơn hẳn cả hai cột mốc kề bên, còn nếu thấp hơn hẳn cả hai "
            "cột mốc kề bên thì gọi là điểm thung lũng. Bạn Gia Hưng muốn thống kê "
            "nhanh toàn bộ số điểm đỉnh và số điểm thung lũng trên cung đường này."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Hãy đếm số phần tử "
            "lớn hơn chặt cả hai phần tử kề nó và số phần tử nhỏ hơn chặt cả hai phần tử kề nó."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N; "
            "dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên cách nhau dấu cách là số điểm đỉnh và số điểm thung lũng.",
        "constraints": "3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "6\n2 5 3 4 1 6",
                "explanation": (
                    "Xét bốn phần tử nằm giữa là 5, 3, 4 và 1. "
                    "Các điểm đỉnh lớn hơn hai số kề gồm 5 và 4 (2 điểm); các điểm thung lũng gồm 3 và 1 (2 điểm). "
                    "Do đó ta nhận được cặp 2 2."
                ),
            },
            {
                "input": "7\n8 3 7 7 2 9 4",
                "explanation": (
                    "Hai số 7 đứng cạnh nhau nên không lớn hơn chặt cả hai bên. "
                    "Dãy chỉ có 1 điểm đỉnh là 9 và 2 điểm thung lũng là 3, 2 nên cặp số là 1 2."
                ),
            },
        ],
        "steps": [
            "Đọc số phần tử N và danh sách a gồm N số nguyên.",
            "Khởi tạo hai biến đếm dinh = 0 và thung = 0.",
            "Duyệt chỉ số i từ 1 đến N - 2, so sánh a[i] với a[i - 1] và a[i + 1].",
            "Tăng dinh khi a[i] lớn hơn cả hai số kề, tăng thung khi a[i] nhỏ hơn cả hai số kề rồi in hai số.",
        ],
        "solution": (
            "# Duyệt các phần tử ở vị trí 1..N-2 và so sánh với hai phần tử kề bên\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dinh = 0\n"
            "thung = 0\n"
            "for i in range(1, n - 1):\n"
            "    trai = a[i - 1]\n"
            "    giua = a[i]\n"
            "    phai = a[i + 1]\n"
            "    if giua > max(trai, phai):\n"
            "        dinh += 1\n"
            "    elif giua < min(trai, phai):\n"
            "        thung += 1\n"
            "print(dinh, thung)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n2 5 3 4 1 6", 1),
            ("7\n8 3 7 7 2 9 4", 1),
            ("3\n5 10 5", 1),
            ("5\n1 2 3 4 5", 1),
            ({"gen": "lcg", "head": "1000\n", "n": 1000, "lo": 1, "hi": 1000000, "seed": 11}, 2),
            ({"gen": "lcg", "head": "2500\n", "n": 2500, "lo": 1, "hi": 50, "seed": 22}, 2),
            ({"gen": "lines", "lines": ["4000", {"k": "cyc_num", "n": 4000, "p": [10, 20]}]}, 2),
            ({"gen": "lines", "lines": ["3000", {"k": "arith", "n": 3000, "s": 100, "d": 5}]}, 2),
            ({"gen": "lcg", "head": "5000\n", "n": 5000, "lo": 1, "hi": 1000000, "seed": 99}, 2),
            ({"gen": "lines", "lines": ["4500", {"k": "cyc_num", "n": 4500, "p": [5, 5, 100, 1]}]}, 2),
        ],
    },

    # 24. DL047
    {
        "id": "DL047",
        "title": "Kiểm tra dãy xen kẽ chẵn lẻ",
        "filename": "XENKECHANLE.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong buổi đồng diễn thể dục tại nhà thi đấu phường Thanh Khê, thầy tổng "
            "phụ trách xếp N bạn đứng thành một hàng ngang theo số báo danh in trên áo. "
            "Để hai màu áo xanh (số chẵn) và áo trắng (số lẻ) xen kẽ nhau thật đẹp mắt "
            "từ đầu hàng đến cuối hàng, không được phép có hai bạn đứng cạnh nhau mặc "
            "cùng một màu áo. Bạn Minh Châu đứng ở đầu hàng muốn kiểm tra nhanh xem "
            "đội hình đã xếp đạt chuẩn xen kẽ chẵn lẻ hay chưa."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Hãy kiểm tra xem dãy "
            "có xen kẽ chẵn lẻ hoàn hảo (không có hai phần tử liền kề cùng chẵn hoặc cùng lẻ) không."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N; "
            "dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra YES nếu dãy xen kẽ chẵn lẻ hoàn hảo, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n2 7 4 9 6",
                "explanation": (
                    "Tính chẵn lẻ của năm số lần lượt là chẵn, lẻ, chẵn, lẻ và chẵn. "
                    "Không có hai số liền kề nào cùng tính chẵn lẻ nên đội hình hợp lệ, in YES."
                ),
            },
            {
                "input": "4\n3 8 6 5",
                "explanation": (
                    "Cặp số thứ hai và thứ ba là 8 và 6 đều là số chẵn đứng sát nhau. "
                    "Do vi phạm quy tắc xen kẽ nên đáp án là NO."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên N và danh sách a gồm N số.",
            "Duyệt các cặp liền kề (a[i], a[i + 1]) với i chạy từ 0 đến N - 2.",
            "Kiểm tra a[i] % 2 == a[i + 1] % 2; nếu bằng nhau thì đánh dấu sai và dừng ngay.",
            "In YES nếu mọi cặp đều khác tính chẵn lẻ, ngược lại in NO.",
        ],
        "solution": (
            "# Kiểm tra từng cặp phần tử liên tiếp có khác số dư khi chia cho 2 không\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "xen_ke = True\n"
            "for i in range(n - 1):\n"
            "    if a[i] % 2 == a[i + 1] % 2:\n"
            "        xen_ke = False\n"
            "        break\n"
            "if xen_ke:\n"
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
            ("5\n2 7 4 9 6", 1),
            ("4\n3 8 6 5", 1),
            ("2\n1 2", 1),
            ("2\n10 20", 1),
            ({"gen": "lines", "lines": ["4000", {"k": "arith", "n": 4000, "s": 1, "d": 1}]}, 2),
            ({"gen": "lines", "lines": ["4000", {"k": "arith", "n": 4000, "s": 2, "d": 2}]}, 2),
            ({"gen": "lines", "lines": ["5000", {"k": "cyc_num", "n": 5000, "p": [1000000, 999999]}]}, 2),
            ("3001\n" + " ".join(["2", "3"] * 1500 + ["5"]), 2),
            ({"gen": "lcg", "head": "2000\n", "n": 2000, "lo": 1, "hi": 1000000, "seed": 77}, 2),
            ({"gen": "lines", "lines": ["3500", {"k": "cyc_num", "n": 3500, "p": [7, 14, 21, 28]}]}, 2),
        ],
    },

    # 25. DL048
    {
        "id": "DL048",
        "title": "Đoạn liên tiếp dài nhất gồm các số bằng nhau",
        "filename": "DOANBANGNHAU.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trạm quan trắc gió tại cầu Nguyễn Tri Phương thuộc phường Hòa Xuân ghi "
            "lại cấp độ gió theo từng phút trong suốt N phút thành một dãy số nguyên "
            "dương. Chú kỹ thuật viên muốn tìm khoảng thời gian gió thổi ổn định lâu "
            "nhất, tức là chuỗi các phút liên tiếp dài nhất mà chỉ số gió đo được hoàn "
            "toàn bằng nhau. Bạn Bảo Nam được mời xem bảng số liệu và tính độ dài của "
            "chuỗi ổn định dài nhất đó."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Hãy tìm độ dài lớn nhất "
            "của một đoạn phần tử liên tiếp có giá trị hoàn toàn bằng nhau."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N; "
            "dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là độ dài đoạn liên tiếp bằng nhau dài nhất.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "7\n4 4 2 2 2 5 5",
                "explanation": (
                    "Dãy chia thành ba đoạn bằng nhau liên tiếp là (4, 4) dài 2, (2, 2, 2) dài 3 và (5, 5) dài 2. "
                    "Độ dài lớn nhất đạt được bằng 3."
                ),
            },
            {
                "input": "8\n7 3 3 3 3 2 2 7",
                "explanation": (
                    "Bốn số 3 đứng liền nhau tạo thành đoạn dài 4, dài hơn đoạn hai số 2 và các số 7 đứng lẻ. "
                    "Như vậy kết quả là 4."
                ),
            },
        ],
        "steps": [
            "Đọc số phần tử N và danh sách a.",
            "Khởi tạo độ dài đoạn hiện tại cur = 1 và kỷ lục dài nhất best = 1.",
            "Duyệt chỉ số i từ 1 đến N - 1: nếu a[i] == a[i - 1] thì tăng cur thêm 1, ngược lại đặt lại cur = 1.",
            "Cập nhật best = max(best, cur) sau mỗi bước rồi in best ra màn hình.",
        ],
        "solution": (
            "# Duyệt một lượt dãy số, nối dài đoạn hiện tại khi hai phần tử kề nhau bằng nhau\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "cur = 1\n"
            "best = 1\n"
            "for i in range(1, n):\n"
            "    if a[i] == a[i - 1]:\n"
            "        cur += 1\n"
            "        if cur > best:\n"
            "            best = cur\n"
            "    else:\n"
            "        cur = 1\n"
            "print(best)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7\n4 4 2 2 2 5 5", 1),
            ("8\n7 3 3 3 3 2 2 7", 1),
            ("1\n99", 1),
            ("5\n1 2 3 4 5", 1),
            ({"gen": "lines", "lines": ["5000", {"k": "arith", "n": 5000, "s": 777, "d": 0}]}, 2),
            ({"gen": "lcg", "head": "3000\n", "n": 3000, "lo": 1, "hi": 3, "seed": 42}, 2),
            ("4000\n" + " ".join(["5"] * 800 + ["9"] * 1200 + ["5"] * 2000), 2),
            ({"gen": "lines", "lines": ["3000", {"k": "arith", "n": 3000, "s": 1, "d": 1}]}, 2),
            ({"gen": "lcg", "head": "4000\n", "n": 4000, "lo": 1, "hi": 5, "seed": 123}, 2),
            ({"gen": "lines", "lines": ["4500", {"k": "cyc_num", "n": 4500, "p": [8, 8, 8, 2, 2]}]}, 2),
        ],
    },

    # 26. DL049
    {
        "id": "DL049",
        "title": "Cặp phần tử bằng nhau gần nhau nhất",
        "filename": "CAPGIONGGAN.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại buổi giao lưu cờ vua học sinh phường Cẩm Lệ, N tấm thẻ số hiệu quân "
            "cờ được xếp thành một hàng dài từ vị trí 1 đến N. Ban tổ chức biết chắc "
            "chắn có ít nhất hai tấm thẻ mang cùng một số hiệu và đố người chơi tìm "
            "ra cặp vị trí (i, j) với i < j có số hiệu giống hệt nhau sao cho khoảng "
            "cách j - i ngắn nhất. Nếu có nhiều cặp cùng khoảng cách ngắn nhất thì "
            "chọn cặp có vị trí i nhỏ hơn để bạn Thùy Dương ghi vào phiếu trả lời."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương (đảm bảo có ít nhất một cặp bằng nhau). "
            "Hãy tìm cặp chỉ số 1 <= i < j <= N có a_i = a_j sao cho j - i nhỏ nhất; "
            "nếu có nhiều cặp cùng khoảng cách nhỏ nhất thì chọn i nhỏ nhất."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N; "
            "dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra hai chỉ số i và j (1-based) cách nhau bởi dấu cách.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "6\n4 7 2 7 4 9",
                "explanation": (
                    "Số 7 xuất hiện ở vị trí 2 và 4 tạo khoảng cách 4 - 2 = 2. "
                    "Số 4 xuất hiện ở vị trí 1 và 5 có khoảng cách 5 - 1 = 4 lớn hơn. "
                    "Do đó cặp gần nhất là 2 4."
                ),
            },
            {
                "input": "5\n3 8 3 8 5",
                "explanation": (
                    "Cặp (1, 3) cùng bằng 3 có khoảng cách 2 và cặp (2, 4) cùng bằng 8 cũng có khoảng cách 2. "
                    "Theo quy tắc chọn chỉ số đầu nhỏ hơn, cặp được chọn là 1 3."
                ),
            },
        ],
        "steps": [
            "Tạo từ điển vi_tri để lưu vị trí xuất hiện gần nhất (tính từ 1) của mỗi giá trị.",
            "Duyệt từng phần tử a[idx] từ trái sang phải; nếu giá trị đã có trong từ điển thì tính khoảng cách hiện tại.",
            "Nếu khoảng cách mới nhỏ hơn kỷ lục hiện tại thì cập nhật kỷ lục cùng cặp (i, j); bỏ qua khi bằng nhau để giữ i nhỏ hơn.",
            "Cập nhật lại vị trí gần nhất của giá trị vào từ điển sau mỗi bước rồi in ra i và j.",
        ],
        "solution": (
            "# Lưu vị trí xuất hiện gần nhất của từng giá trị trong từ điển để tìm trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "gan_nhat = {}\n"
            "min_kc = n + 1\n"
            "kq_i = 1\n"
            "kq_j = 2\n"
            "for idx in range(n):\n"
            "    val = a[idx]\n"
            "    pos = idx + 1\n"
            "    if val in gan_nhat:\n"
            "        kc = pos - gan_nhat[val]\n"
            "        if kc < min_kc:\n"
            "            min_kc = kc\n"
            "            kq_i = gan_nhat[val]\n"
            "            kq_j = pos\n"
            "    gan_nhat[val] = pos\n"
            "print(kq_i, kq_j)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n4 7 2 7 4 9", 1),
            ("5\n3 8 3 8 5", 1),
            ("2\n100 100", 1),
            ("6\n1 2 3 4 5 1", 1),
            ({"gen": "lcg", "head": "2000\n", "n": 2000, "lo": 1, "hi": 500, "seed": 17}, 2),
            ({"gen": "lcg", "head": "4000\n", "n": 4000, "lo": 1, "hi": 1000, "seed": 88}, 2),
            ("3000\n" + " ".join(str(i) for i in range(1, 2999)) + " 1500 2999", 2),
            ({"gen": "lines", "lines": ["5000", {"k": "cyc_num", "n": 5000, "p": [10, 20, 30, 40, 50, 60, 70]}]}, 2),
            ("2500\n" + " ".join(str(i) for i in range(1, 2499)) + " 999999 999999", 2),
            ({"gen": "lcg", "head": "5000\n", "n": 5000, "lo": 1, "hi": 2000, "seed": 2026}, 2),
        ],
    },

    # 27. DL050
    {
        "id": "DL050",
        "title": "Tổng lớn nhất đoạn không chứa bội của K",
        "filename": "DOANKHONGCHIAK.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên chặng đường đạp xe rèn luyện quanh hồ công viên phường Liên Chiểu, "
            "có N trạm điểm thưởng đặt nối tiếp nhau với số điểm tương ứng là a_1, "
            "a_2, ..., a_N. Luật chơi quy định người tham gia được chọn một đoạn các "
            "trạm liên tiếp để gom điểm, nhưng tuyệt đối không được đi qua trạm nào "
            "có số điểm chia hết cho K vì đó là trạm phạt. Bạn Thành Đạt muốn tìm tổng "
            "điểm cao nhất có thể gom được trong một đoạn hợp lệ duy nhất."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N và số nguyên dương K. "
            "Hãy tìm tổng lớn nhất của một đoạn liên tiếp không chứa phần tử nào chia "
            "hết cho K (nếu mọi phần tử đều chia hết cho K thì kết quả là 0)."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và K cách nhau dấu cách; "
            "dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng lớn nhất của đoạn hợp lệ.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9; 2 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= a_i <= 10^4; 2 <= K <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^9; 2 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 3\n4 5 6 7 2 8",
                "explanation": (
                    "Số 6 chia hết cho 3 nên tách dãy thành hai đoạn hợp lệ là (4, 5) và (7, 2, 8). "
                    "Tổng của hai đoạn lần lượt là 9 và 17. "
                    "Chọn giá trị lớn hơn ta được 17."
                ),
            },
            {
                "input": "5 5\n10 4 8 15 9",
                "explanation": (
                    "Hai số 10 và 15 chia hết cho 5 cần loại bỏ, để lại hai đoạn hợp lệ là (4, 8) có tổng 12 và (9) có tổng 9. "
                    "Tổng lớn nhất đạt được bằng 12."
                ),
            },
        ],
        "steps": [
            "Đọc N, K và danh sách a gồm N số nguyên dương.",
            "Khởi tạo tổng đoạn hiện tại cur = 0 và tổng lớn nhất best = 0.",
            "Duyệt từng phần tử x của dãy: nếu x chia hết cho K thì đặt lại cur = 0.",
            "Ngược lại cộng x vào cur và cập nhật best = max(best, cur), cuối cùng in best.",
        ],
        "solution": (
            "# Mọi phần tử đều dương nên chỉ cần cộng dồn từng đoạn giữa các bội của K\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "cur = 0\n"
            "best = 0\n"
            "for x in a:\n"
            "    if x % k == 0:\n"
            "        cur = 0\n"
            "    else:\n"
            "        cur += x\n"
            "        if cur > best:\n"
            "            best = cur\n"
            "print(best)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 3\n4 5 6 7 2 8", 1),
            ("5 5\n10 4 8 15 9", 1),
            ("4 2\n2 4 6 8", 1),
            ("5 7\n100 200 300 400 500", 1),
            ({"gen": "lcg", "head": "2000 7\n", "n": 2000, "lo": 1, "hi": 1000000000, "seed": 31}, 2),
            ({"gen": "lcg", "head": "4000 10\n", "n": 4000, "lo": 1, "hi": 1000000000, "seed": 55}, 2),
            ({"gen": "lines", "lines": ["3000 1000000000", {"k": "arith", "n": 3000, "s": 999990000, "d": 1}]}, 2),
            ({"gen": "lines", "lines": ["2000 100000000", {"k": "cyc_num", "n": 2000, "p": [100000000, 200000000, 300000000]}]}, 2),
            ({"gen": "lcg", "head": "5000 3\n", "n": 5000, "lo": 1, "hi": 1000000000, "seed": 909}, 2),
            ({"gen": "lines", "lines": ["4000 5", {"k": "cyc_num", "n": 4000, "p": [999999999, 999999998, 999999997, 1000000000]}]}, 2),
        ],
    },

    # 28. DL051
    {
        "id": "DL051",
        "title": "Đếm cặp phần tử có tổng không vượt quá S",
        "filename": "CAPTONGKHONGQUAS.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Gian hàng sách cũ gây quỹ ở xã Hòa Vang bày bán N đầu sách thiếu nhi "
            "có giá bán lần lượt là a_1, a_2, ..., a_N đồng. Bạn Hoàng Yến cầm theo "
            "đúng S đồng và muốn chọn mua đúng hai cuốn sách khác vị trí trên kệ sao "
            "cho tổng tiền hai cuốn không vượt quá S đồng. Vì kệ sách có tới hàng "
            "chục nghìn cuốn, Yến không thể thử từng cặp một mà cần sắp xếp giá tiền "
            "rồi dùng hai con trỏ để đếm thật nhanh tổng số cách chọn."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N và số nguyên dương S. "
            "Hãy đếm số lượng cặp chỉ số 1 <= i < j <= N sao cho a_i + a_j <= S."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và S cách nhau dấu cách; "
            "dòng 2 ghi N số nguyên dương a_1, a_2, ..., a_N cách nhau dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số cặp chỉ số thỏa mãn a_i + a_j <= S.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i, S <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i, S <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i, S <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 8\n2 5 1 6 3",
                "explanation": (
                    "Sắp xếp dãy tăng dần ta được 1, 2, 3, 5, 6. "
                    "Số 1 ghép được với cả 4 số sau (1+6=7 <= 8), số 2 ghép được với 3, 5, 6 (3 cặp) và số 3 ghép được với 5 (1 cặp). "
                    "Tổng cộng có 4 + 3 + 1 = 8 cặp thỏa mãn."
                ),
            },
            {
                "input": "4 10\n4 7 5 6",
                "explanation": (
                    "Xếp lại theo thứ tự tăng dần thành 4, 5, 6, 7. "
                    "Chỉ có hai cặp có tổng không vượt quá 10 là (4, 5) tổng 9 và (4, 6) tổng 10 nên đáp án là 2."
                ),
            },
        ],
        "steps": [
            "Đọc N, S và danh sách a rồi sắp xếp a theo thứ tự tăng dần.",
            "Đặt hai con trỏ l = 0 ở đầu dãy và r = N - 1 ở cuối dãy, biến đếm dem = 0.",
            "Chừng nào l < r: nếu a[l] + a[r] <= S thì a[l] ghép được với mọi phần tử từ l + 1 đến r, cộng (r - l) vào dem rồi tăng l.",
            "Ngược lại giảm r đi 1 để thử số nhỏ hơn; khi vòng lặp dừng thì in dem.",
        ],
        "solution": (
            "# Sắp xếp tăng dần rồi dùng kỹ thuật hai con trỏ đếm cặp trong O(N log N)\n"
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "l = 0\n"
            "r = n - 1\n"
            "dem = 0\n"
            "while l < r:\n"
            "    if a[l] + a[r] <= s:\n"
            "        dem += r - l\n"
            "        l += 1\n"
            "    else:\n"
            "        r -= 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 8\n2 5 1 6 3", 1),
            ("4 10\n4 7 5 6", 1),
            ("4 5\n4 5 6 7", 1),
            ("5 1000\n100 200 300 400 500", 1),
            ({"gen": "lcg", "head": "2000 1000000000\n", "n": 2000, "lo": 1, "hi": 1000000000, "seed": 19}, 2),
            ({"gen": "lcg", "head": "4000 500000000\n", "n": 4000, "lo": 1, "hi": 1000000000, "seed": 73}, 2),
            ({"gen": "lines", "lines": ["5000 1000000000", {"k": "arith", "n": 5000, "s": 100000000, "d": 10000}]}, 2),
            ({"gen": "lines", "lines": ["3000 100000000", {"k": "arith", "n": 3000, "s": 50000001, "d": 1}]}, 2),
            ({"gen": "lcg", "head": "5000 900000000\n", "n": 5000, "lo": 1, "hi": 900000000, "seed": 404}, 2),
            ({"gen": "lines", "lines": ["4000 1000000000", {"k": "cyc_num", "n": 4000, "p": [500000000, 500000001, 499999999]}]}, 2),
        ],
    },

    # 29. DL052
    {
        "id": "DL052",
        "title": "Giá trị lớn nhất tiền tố và hậu tố theo truy vấn",
        "filename": "MAXTIENHAUTO.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Đài quan sát sông Hàn ở phường Hải Châu đo lưu lượng nước chảy qua trong "
            "N khung giờ liên tiếp và lưu thành dãy a_1, a_2, ..., a_N. Sau đó, cán bộ "
            "thủy văn đặt Q câu hỏi kiểm tra tại từng mốc giờ p: lưu lượng cao nhất "
            "tính từ đầu ngày đến mốc p là bao nhiêu, và lưu lượng cao nhất tính từ "
            "mốc p đến cuối ngày là bao nhiêu. Bạn Minh Triết chuẩn bị sẵn hai bảng "
            "tiền tố và hậu tố để trả lời tức thì từng câu hỏi."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, ..., a_N và Q truy vấn, mỗi truy vấn cho "
            "chỉ số p (1 <= p <= N). Với từng truy vấn, hãy in ra giá trị lớn nhất của "
            "đoạn a_1..a_p và giá trị lớn nhất của đoạn a_p..a_N."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và Q cách nhau dấu cách; "
            "dòng 2 ghi N số nguyên dương a_1, ..., a_N; "
            "dòng 3 ghi Q chỉ số p_1, ..., p_Q (1 <= p_i <= N) cách nhau dấu cách."
        ),
        "outputDesc": (
            "Gồm Q dòng, dòng thứ i ghi hai số nguyên cách nhau dấu cách lần lượt là "
            "max(a_1..a_{p_i}) và max(a_{p_i}..a_N)."
        ),
        "constraints": "1 <= N, Q <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, Q <= 200; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N, Q <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 2\n3 8 2 9 4\n2 4",
                "explanation": (
                    "Với p = 2, đoạn đầu (3, 8) có số lớn nhất là 8 và đoạn sau (8, 2, 9, 4) có số lớn nhất là 9. "
                    "Với p = 4, cả đoạn đầu (3, 8, 2, 9) lẫn đoạn sau (9, 4) đều đạt giá trị lớn nhất bằng 9."
                ),
            },
            {
                "input": "4 3\n10 5 7 6\n1 2 4",
                "explanation": (
                    "Tại p = 1 hai đoạn đều chứa 10 nên in 10 10. "
                    "Tại p = 2 đoạn đầu (10, 5) cho 10 và đoạn sau (5, 7, 6) cho 7; tại p = 4 ta nhận được 10 6."
                ),
            },
        ],
        "steps": [
            "Đọc N, Q, dãy số a và danh sách Q truy vấn p.",
            "Xây mảng tiền tố pre sao cho pre[i] lưu giá trị lớn nhất từ a[0] đến a[i].",
            "Xây mảng hậu tố suf ngược từ cuối về đầu sao cho suf[i] lưu giá trị lớn nhất từ a[i] đến a[N - 1].",
            "Với mỗi truy vấn p, tra cứu ngay pre[p - 1] và suf[p - 1] trong O(1) rồi in kết quả.",
        ],
        "solution": (
            "# Tính trước mảng max tiền tố và max hậu tố để trả lời mỗi truy vấn trong O(1)\n"
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "qs = list(map(int, input().split()))\n"
            "pre = [0] * n\n"
            "suf = [0] * n\n"
            "pre[0] = a[0]\n"
            "for i in range(1, n):\n"
            "    pre[i] = a[i] if a[i] > pre[i - 1] else pre[i - 1]\n"
            "suf[n - 1] = a[n - 1]\n"
            "for i in range(n - 2, -1, -1):\n"
            "    suf[i] = a[i] if a[i] > suf[i + 1] else suf[i + 1]\n"
            "out = []\n"
            "for p in qs:\n"
            "    out.append(str(pre[p - 1]) + ' ' + str(suf[p - 1]))\n"
            "print('\\n'.join(out))"
        ),
        "starterCode": (
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "qs = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 2\n3 8 2 9 4\n2 4", 1),
            ("4 3\n10 5 7 6\n1 2 4", 1),
            ("1 2\n500\n1 1", 1),
            ("6 4\n1 5 3 9 2 8\n1 3 4 6", 1),
            ({"gen": "lines", "lines": ["3000 200", {"k": "mod", "n": 3000, "b": 17, "d": 999983, "m": 1000000000, "o": 1}, {"k": "arith", "n": 200, "s": 1, "d": 15}]}, 2),
            ({"gen": "lines", "lines": ["4000 250", {"k": "arith", "n": 4000, "s": 100000000, "d": 200000}, {"k": "arith", "n": 250, "s": 1, "d": 16}]}, 2),
            ({"gen": "lines", "lines": ["4000 250", {"k": "arith", "n": 4000, "s": 1000000000, "d": -200000}, {"k": "arith", "n": 250, "s": 16, "d": 16}]}, 2),
            ({"gen": "lines", "lines": ["5000 300", {"k": "cyc_num", "n": 5000, "p": [10, 900000000, 50, 700000000, 999999999, 20]}, {"k": "arith", "n": 300, "s": 1, "d": 16}]}, 2),
            ({"gen": "lines", "lines": ["2000 400", {"k": "mod", "n": 2000, "b": 5, "d": 1234567, "m": 999999999, "o": 1}, {"k": "arith", "n": 400, "s": 1, "d": 5}]}, 2),
            ({"gen": "lines", "lines": ["5000 500", {"k": "mod", "n": 5000, "b": 100, "d": 7654321, "m": 999999990, "o": 10}, {"k": "arith", "n": 500, "s": 1, "d": 10}]}, 2),
        ],
    },
]
