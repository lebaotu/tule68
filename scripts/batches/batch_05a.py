# -*- coding: utf-8 -*-
"""
Đợt 5a: 25 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Thuộc 4 dạng: so-hoc, chu-so, day-so, chu-ky.
"""

PROBLEMS = [
    # 1. SH024
    {
        "id": "SH024",
        "title": "Lũy thừa đúng của hai",
        "filename": "LUYTHUAHAI.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành Tin học tại Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Hải Châu, cô giáo giới thiệu bộ thẻ xếp khối nhựa dùng để ghép "
            "mô hình tháp vuông. Mỗi hộp lắp ghép đạt chuẩn chỉ chứa đúng một "
            "số lượng viên nhựa bằng một lũy thừa của hai như 1, 2, 4, 8 hay "
            "16 viên. Hôm nay bạn Minh Khoa lớp 4C kiểm kê một hộp mới nhận "
            "từ kho thiết bị và đếm được tổng cộng N viên nhựa bên trong. "
            "Khoa muốn biết hộp đồ chơi này có đạt đúng quy cách của nhà sản "
            "xuất hay không."
        ),
        "requirement": (
            "Cho số nguyên dương N, kiểm tra xem N có phải là lũy thừa đúng "
            "của 2 (tức là có dạng 2^k với k là số tự nhiên lớn hơn hoặc bằng "
            "0) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là lũy thừa đúng của 2, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "32",
                "explanation": (
                    "Số 32 có thể viết thành tích của năm thừa số 2, tức là 2^5 = 32. "
                    "Khi chia liên tiếp 32 cho 2, ta thu được 16, 8, 4, 2 và dừng lại ở 1. "
                    "Do đó số 32 đạt chuẩn lũy thừa của 2 nên chương trình in YES."
                ),
            },
            {
                "input": "24",
                "explanation": (
                    "Chia liên tiếp 24 cho 2 ta được 12, 6 rồi 3, đến đây số 3 không còn chia hết cho 2. "
                    "Vì kết quả sau cùng bằng 3 khác 1 nên 24 không thể viết dưới dạng lũy thừa của 2. "
                    "Bởi vậy chương trình in NO."
                ),
            },
        ],
        "solution": (
            "# Chia dần N cho 2 đến khi không còn chia hết nữa rồi kiểm tra còn lại 1 hay không\n"
            "n = int(input())\n"
            "tam = n\n"
            "while tam % 2 == 0:\n"
            "    tam = tam // 2\n"
            "\n"
            "if tam == 1:\n"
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
            ("32", 1),
            ("24", 1),
            ("1024", 2),
            ("65536", 2),
            ("524288", 2),
            ("524286", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 2. SH025
    {
        "id": "SH025",
        "title": "Số nguyên tố lớn nhất không vượt quá N",
        "filename": "NGUYENTOLONNHAT.PY",
        "difficulty": "easy",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhân dịp hội sách mùa thu ven sông Hàn, câu lạc bộ em yêu Toán "
            "học Trường Tiểu học Huỳnh Ngọc Huệ tổ chức quầy đổi phiếu nhận "
            "sách truyện. Mỗi học sinh tích lũy được tối đa N điểm thưởng và "
            "được chọn một mã quà là số nguyên tố không vượt quá số điểm mình "
            "đang có. Để đổi được phần quà giá trị cao nhất, bạn Thảo Vy lớp "
            "5A cần tìm ngay mã số nguyên tố lớn nhất không vượt quá N. Hãy "
            "xây dựng chương trình hỗ trợ Thảo Vy tìm ra mã quà phù hợp nhất."
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 2), tìm số nguyên tố lớn nhất nhỏ hơn "
            "hoặc bằng N."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một số nguyên duy nhất là số nguyên tố lớn nhất không vượt quá N.",
        "constraints": "2 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "20",
                "explanation": (
                    "Số 20 chia hết cho 2 nên không phải số nguyên tố. "
                    "Lùi xuống một đơn vị gặp số 19 chỉ có hai ước dương là 1 và 19. "
                    "Vậy số nguyên tố lớn nhất không vượt quá 20 là 19."
                ),
            },
            {
                "input": "30",
                "explanation": (
                    "Số 30 là hợp số vì chia hết cho 2, 3 và 5. "
                    "Xét số liền trước là 29, không có ước nào từ 2 đến 5 chia hết 29 nên 29 là số nguyên tố. "
                    "Do đó đáp án tìm được là 29."
                ),
            },
        ],
        "solution": (
            "# Duyệt ngược từ N về 2, số đầu tiên là số nguyên tố chính là đáp án\n"
            "n = int(input())\n"
            "kq = 2\n"
            "for x in range(n, 1, -1):\n"
            "    dung = True\n"
            "    u = 2\n"
            "    while u * u <= x:\n"
            "        if x % u == 0:\n"
            "            dung = False\n"
            "            break\n"
            "        u += 1\n"
            "    if dung:\n"
            "        kq = x\n"
            "        break\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("20", 1),
            ("30", 1),
            ("1000", 1),
            ("1009", 2),
            ("5000", 2),
            ("25000", 2),
            ("50000", 2),
            ("99991", 2),
            ("100000", 2),
        ],
    },

    # 3. SH026
    {
        "id": "SH026",
        "title": "Cộng hai phân số tối giản",
        "filename": "CONGPHANSO.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong tiết học trải nghiệm làm bánh nướng ở Trường Tiểu học Huỳnh Ngọc Huệ "
            "Trọng, phường Hải Châu, nhóm của bạn Bảo Trâm dùng hai cốc đong "
            "nhỏ ghi vạch chia theo phân số. Lần thứ nhất Trâm múc lượng bột "
            "bằng phân số A/B túi chuẩn, lần thứ hai bạn múc thêm đúng phân số "
            "C/D túi chuẩn vào chung một bát trộn. Cô giáo yêu cầu cả nhóm ghi "
            "tổng lượng bột đã dùng dưới dạng phân số tối giản P/Q lên phiếu "
            "báo cáo. Em hãy lập trình giúp Bảo Trâm tính nhanh tử số và mẫu "
            "số sau khi rút gọn."
        ),
        "requirement": (
            "Cho hai phân số dương A/B và C/D. Tính tổng A/B + C/D và rút gọn "
            "kết quả về dạng phân số tối giản P/Q."
        ),
        "inputDesc": (
            "Gồm hai dòng: dòng đầu ghi hai số nguyên dương A và B cách nhau "
            "một khoảng trắng; dòng thứ hai ghi hai số nguyên dương C và D "
            "cách nhau một khoảng trắng."
        ),
        "outputDesc": (
            "In ra hai số nguyên dương P và Q trên cùng một dòng, cách nhau "
            "bởi một khoảng trắng, là tử số và mẫu số của phân số tối giản."
        ),
        "constraints": "1 <= A, B, C, D <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C, D <= 100.",
            "Subtest 2 (60%): 1 <= A, B, C, D <= 10^4.",
        ],
        "examples": [
            {
                "input": "1 6\n1 3",
                "explanation": (
                    "Quy đồng hai phân số 1/6 và 1/3 ta được 1/6 + 2/6 = 3/6. "
                    "Ước chung lớn nhất của 3 và 6 là 3 nên chia cả tử và mẫu cho 3 được 1/2. "
                    "Phân số tối giản có tử số bằng 1 và mẫu số bằng 2."
                ),
            },
            {
                "input": "2 5\n3 10",
                "explanation": (
                    "Tổng hai phân số 2/5 + 3/10 bằng (2*10 + 3*5) / (5*10) = 35/50. "
                    "Chia cả 35 và 50 cho ước chung lớn nhất là 5 ta thu được phân số 7/10. "
                    "Vì 7 và 10 nguyên tố cùng nhau nên hai số cần tìm là 7 và 10."
                ),
            },
        ],
        "solution": (
            "# Quy đồng cộng hai phân số rồi chia cả tử và mẫu cho ước chung lớn nhất\n"
            "a, b = map(int, input().split())\n"
            "c, d = map(int, input().split())\n"
            "tu = a * d + c * b\n"
            "mau = b * d\n"
            "x = tu\n"
            "y = mau\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "print(tu // x, mau // x)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "c, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 6\n1 3", 1),
            ("2 5\n3 10", 1),
            ("1 2\n1 2", 1),
            ("7 12\n5 18", 1),
            ("123 456\n789 1000", 2),
            ("1 9999\n1 9998", 2),
            ("5000 10000\n2500 5000", 2),
            ("9973 9967\n9949 9941", 2),
            ("3600 7200\n4800 9600", 2),
            ("9999 10000\n9999 10000", 2),
        ],
    },

    # 4. SH027
    {
        "id": "SH027",
        "title": "Đếm số có đúng ba ước",
        "filename": "SOBAUOC.PY",
        "difficulty": "medium",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại phòng trưng bày khoa học ở Bảo tàng Đà Nẵng, đoàn học sinh "
            "Trường Tiểu học Huỳnh Ngọc Huệ tham gia trạm giải đố mang tên ba chiếc "
            "chìa khóa. Trên bảng điện tử xuất hiện dãy thẻ số liên tiếp từ 1 "
            "đến N, và mỗi chiếc thẻ chỉ phát sáng khi số ghi trên thẻ có đúng "
            "ba ước nguyên dương khác nhau. Bạn Quốc Anh lớp 5D rất tò mò muốn "
            "đếm chính xác xem có tất cả bao nhiêu chiếc thẻ phát sáng trong "
            "lượt chơi. Hãy viết chương trình giúp Quốc Anh tìm ra số lượng "
            "thẻ đặc biệt đó."
        ),
        "requirement": (
            "Cho số nguyên dương N, đếm số lượng số tự nhiên K thuộc đoạn "
            "[1, N] sao cho K có đúng 3 ước nguyên dương."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng các số trong đoạn [1, N] có đúng 3 ước nguyên dương.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Trong đoạn từ 1 đến 10, số 4 có đúng ba ước là 1, 2, 4 và số 9 có đúng ba ước là 1, 3, 9. "
                    "Mọi số còn lại đều có ít hơn hoặc nhiều hơn ba ước nguyên dương. "
                    "Như vậy có tất cả 2 số thỏa mãn điều kiện."
                ),
            },
            {
                "input": "50",
                "explanation": (
                    "Một số có đúng ba ước nguyên dương khi và chỉ khi nó là bình phương của một số nguyên tố. "
                    "Từ 1 đến 50 có bốn số như vậy gồm 4 = 2^2, 9 = 3^2, 25 = 5^2 và 49 = 7^2. "
                    "Vì thế tổng số thẻ phát sáng bằng 4."
                ),
            },
        ],
        "solution": (
            "# Số có đúng 3 ước là bình phương của một số nguyên tố p^2 <= N\n"
            "n = int(input())\n"
            "can = 0\n"
            "while (can + 1) * (can + 1) <= n:\n"
            "    can += 1\n"
            "\n"
            "if can < 2:\n"
            "    print(0)\n"
            "else:\n"
            "    sang = [True] * (can + 1)\n"
            "    sang[0] = False\n"
            "    sang[1] = False\n"
            "    p = 2\n"
            "    while p * p <= can:\n"
            "        if sang[p]:\n"
            "            for boi in range(p * p, can + 1, p):\n"
            "                sang[boi] = False\n"
            "        p += 1\n"
            "    dem = 0\n"
            "    for x in range(2, can + 1):\n"
            "        if sang[x]:\n"
            "            dem += 1\n"
            "    print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("4", 1),
            ("10", 1),
            ("1000", 1),
            ("1681", 2),
            ("2500", 2),
            ("10000", 2),
            ("50000", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },

    # 5. SH028
    {
        "id": "SH028",
        "title": "Lũy thừa lớn chia lấy dư",
        "filename": "LUYTHUADU.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đội tuyển Tin học trẻ Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê "
            "đang luyện tập mô phỏng mật mã hộp thư điện tử. Để tạo mã kiểm "
            "chứng cho mỗi bản tin, hệ thống chọn ba số nguyên dương A, B và "
            "M rồi tính phần dư của phép tính A lũy thừa B khi chia cho M. "
            "Bởi vì số mũ B có thể lớn tới hàng triệu tỷ nên cách nhân lặp "
            "thông thường sẽ chạy quá chậm. Bạn Nhật Minh lớp 5E muốn thiết "
            "kế đoạn mã tính toán nhanh chóng chỉ trong nháy mắt."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B và M. Tính giá trị phần dư của A^B "
            "khi chia cho M."
        ),
        "inputDesc": (
            "Gồm ba dòng lần lượt ghi ba số nguyên dương A, B và M."
        ),
        "outputDesc": "In ra một số nguyên duy nhất là giá trị của (A^B) mod M.",
        "constraints": "1 <= A, B <= 10^15; 2 <= M <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 10^4; 2 <= M <= 10^4.",
            "Subtest 2 (60%): 1 <= A, B <= 10^15; 2 <= M <= 10^9.",
        ],
        "examples": [
            {
                "input": "2\n10\n1000",
                "explanation": (
                    "Ta tính được 2 lũy thừa 10 bằng 1024. "
                    "Khi đem 1024 chia cho 1000, thương bằng 1 và số dư bằng 24. "
                    "Vậy mã kiểm chứng thu được là 24."
                ),
            },
            {
                "input": "3\n5\n13",
                "explanation": (
                    "Giá trị của 3 lũy thừa 5 bằng 243. "
                    "Thực hiện phép chia 243 cho 13 ta có 243 = 13 * 18 + 9 nên số dư là 9. "
                    "Vì vậy chương trình in số 9."
                ),
            },
        ],
        "solution": (
            "# Dùng thuật toán bình phương và nhân (lũy thừa nhị phân) theo từng bit của B\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "m = int(input())\n"
            "bits = []\n"
            "tam = b\n"
            "while tam > 0:\n"
            "    bits.append(tam % 2)\n"
            "    tam = tam // 2\n"
            "\n"
            "kq = 1 % m\n"
            "co_so = a % m\n"
            "for bit in bits:\n"
            "    if bit == 1:\n"
            "        kq = (kq * co_so) % m\n"
            "    co_so = (co_so * co_so) % m\n"
            "print(kq)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "m = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2\n10\n1000", 1),
            ("3\n5\n13", 1),
            ("1\n9999\n17", 1),
            ("100\n1\n37", 1),
            ("12\n1000000000000000\n6", 2),
            ("2\n1000000000000000\n1000000007", 2),
            ("987654321012345\n123456789012345\n1000000007", 2),
            ("999999999999999\n999999999999999\n998244353", 2),
            ("1000000000000000\n1000000000000000\n999999937", 2),
            ("7\n100000000000000\n1000000000", 2),
        ],
    },

    # 6. SH029
    {
        "id": "SH029",
        "title": "Số lập phương trong đoạn",
        "filename": "SOLAPPHUONG.PY",
        "difficulty": "hard",
        "category": "so-hoc",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trong xưởng mộc thực hành tại phường Sơn Trà, bạn Hoàng Phúc học "
            "sinh Trường Tiểu học Huỳnh Ngọc Huệ quan sát các khối gỗ lập phương "
            "ghép từ nhiều viên gỗ nhỏ cạnh 1 cm. Một khối lập phương hoàn "
            "chỉnh luôn cần tổng số viên gỗ bằng k^3 với k là độ dài cạnh. "
            "Thầy phụ trách đưa ra khoảng từ A đến B viên gỗ và bảo Phúc đếm "
            "số kích cỡ khối lập phương dựng được, đồng thời tìm khối lớn "
            "nhất dùng bao nhiêu viên. Em hãy viết chương trình tính giúp "
            "Phúc."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B (đảm bảo luôn có ít nhất một số "
            "lập phương đúng k^3 nằm trong đoạn [A, B]). Đếm số lượng số lập "
            "phương đúng thuộc đoạn [A, B] và tìm số lập phương đúng lớn nhất "
            "trong đoạn đó."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương A và B.",
        "outputDesc": (
            "Gồm hai dòng: dòng thứ nhất ghi số lượng số lập phương đúng thuộc "
            "đoạn [A, B]; dòng thứ hai ghi số lập phương đúng lớn nhất thuộc "
            "đoạn [A, B]."
        ),
        "constraints": "1 <= A <= B <= 10^12. Luôn có ít nhất một số lập phương đúng trong [A, B].",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= B <= 10^6.",
            "Subtest 2 (60%): 1 <= A <= B <= 10^12.",
        ],
        "examples": [
            {
                "input": "1\n30",
                "explanation": (
                    "Trong đoạn từ 1 đến 30 có ba số lập phương đúng là 1 = 1^3, 8 = 2^3 và 27 = 3^3. "
                    "Số lập phương tiếp theo là 4^3 = 64 đã vượt quá 30. "
                    "Vậy có 3 số lập phương và số lớn nhất trong đoạn là 27."
                ),
            },
            {
                "input": "20\n150",
                "explanation": (
                    "Các số lập phương nằm giữa 20 và 150 gồm 27 = 3^3, 64 = 4^3 và 125 = 5^3. "
                    "Do 2^3 = 8 nhỏ hơn 20 còn 6^3 = 216 lớn hơn 150 nên cả hai đều bị loại. "
                    "Vì thế dòng đầu in 3 và dòng sau in 125."
                ),
            },
        ],
        "solution": (
            "# Tìm kiếm nhị phân căn bậc ba biên dưới (k^3 >= A) và biên trên (k^3 <= B)\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "\n"
            "trai = 1\n"
            "phai = 10000\n"
            "dau = 10000\n"
            "while trai <= phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    if giua * giua * giua >= a:\n"
            "        dau = giua\n"
            "        phai = giua - 1\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "\n"
            "trai = 1\n"
            "phai = 10000\n"
            "cuoi = 1\n"
            "while trai <= phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    if giua * giua * giua <= b:\n"
            "        cuoi = giua\n"
            "        trai = giua + 1\n"
            "    else:\n"
            "        phai = giua - 1\n"
            "\n"
            "print(cuoi - dau + 1)\n"
            "print(cuoi * cuoi * cuoi)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n30", 1),
            ("20\n150", 1),
            ("1\n1", 1),
            ("8\n27", 1),
            ("9\n27", 2),
            ("1000000\n1000000000", 2),
            ("1000000000000\n1000000000000", 2),
            ("1\n1000000000000", 2),
            ("123456789012\n987654321098", 2),
            ("999000000000\n999999999999", 2),
        ],
    },

    # 7. CS024
    {
        "id": "CS024",
        "title": "Cân bằng vị trí chẵn lẻ",
        "filename": "CANBANGCHUSO.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Hội thi rung chuông vàng của Trường Tiểu học Huỳnh Ngọc Huệ tại phường "
            "Thanh Khê vừa mở vòng thi phụ với bộ thẻ số bí mật. Ban tổ chức "
            "quy ước một chiếc thẻ ghi số N được gọi là thẻ cân bằng nếu tổng "
            "các chữ số đứng ở vị trí lẻ tính từ trái sang phải đúng bằng tổng "
            "các chữ số đứng ở vị trí chẵn. Bạn Khánh Linh lớp 4B đang cầm "
            "trên tay tấm thẻ mang số N và cần trả lời thật nhanh trước khi "
            "hết giờ. Hãy giúp Khánh Linh kiểm tra xem tấm thẻ có cân bằng "
            "không."
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất hai chữ số. Đánh số vị trí các "
            "chữ số từ trái sang phải bắt đầu từ 1, kiểm tra xem tổng các chữ "
            "số ở vị trí lẻ (1, 3, 5, ...) có bằng tổng các chữ số ở vị trí "
            "chẵn (2, 4, 6, ...) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra YES nếu tổng chữ số vị trí lẻ bằng tổng chữ số vị trí chẵn, ngược lại in ra NO.",
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "132",
                "explanation": (
                    "Số 132 có các chữ số ở vị trí lẻ (thứ 1 và thứ 3) là 1 và 2 nên tổng bằng 1 + 2 = 3. "
                    "Chữ số ở vị trí chẵn (thứ 2) là 3 nên tổng vị trí chẵn cũng bằng 3. "
                    "Hai tổng bằng nhau nên chương trình in YES."
                ),
            },
            {
                "input": "245",
                "explanation": (
                    "Ở số 245, tổng chữ số vị trí lẻ gồm chữ số thứ 1 và thứ 3 là 2 + 5 = 7. "
                    "Trong khi đó tổng chữ số vị trí chẵn chỉ có chữ số thứ 2 bằng 4. "
                    "Do 7 khác 4 nên tấm thẻ không cân bằng và đáp án là NO."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng ký tự của số N và cộng dồn riêng tổng vị trí lẻ, vị trí chẵn\n"
            "s = input().strip()\n"
            "tong_le = 0\n"
            "tong_chan = 0\n"
            "for i in range(len(s)):\n"
            "    so = int(s[i])\n"
            "    if (i + 1) % 2 == 1:\n"
            "        tong_le += so\n"
            "    else:\n"
            "        tong_chan += so\n"
            "\n"
            "if tong_le == tong_chan:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("11", 1),
            ("10", 1),
            ("132", 1),
            ("245", 1),
            ("1221", 2),
            ("135423", 2),
            ("909090", 2),
            ("123456", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 8. CS025
    {
        "id": "CS025",
        "title": "Hiệu của số và số đảo ngược",
        "filename": "HIEUSODAO.PY",
        "difficulty": "easy",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Buổi chiều tại Thư viện Khoa học Tổng hợp Đà Nẵng, bạn Gia Bảo "
            "học sinh Trường Tiểu học Huỳnh Ngọc Huệ đọc được một câu đố vui "
            "trong quyển sách toán thiếu nhi. Trò chơi bắt đầu từ số tự nhiên "
            "N, sau đó viết ngược thứ tự các chữ số của N từ phải sang trái "
            "để thu được số mới R (bỏ các chữ số 0 ở đầu số R). Cuối cùng "
            "người chơi cần tìm độ chênh lệch không âm giữa N và số đảo ngược "
            "R. Em hãy lập trình tính ngay giá trị ấy."
        ),
        "requirement": (
            "Cho số nguyên dương N, tạo số R bằng cách đảo ngược thứ tự các "
            "chữ số của N rồi tính giá trị tuyệt đối |N - R|."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một số nguyên không âm là giá trị của |N - R|.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "412",
                "explanation": (
                    "Đảo ngược các chữ số của 412 ta thu được số R = 214. "
                    "Hiệu tuyệt đối giữa 412 và 214 bằng |412 - 214| = 198. "
                    "Do đó chương trình in 198."
                ),
            },
            {
                "input": "120",
                "explanation": (
                    "Khi đảo ngược các chữ số của 120 ta được dãy 021, bỏ chữ số 0 ở đầu thành số R = 21. "
                    "Lấy hiệu giữa hai số ta tính được |120 - 21| = 99. "
                    "Vậy độ chênh lệch cần tìm là 99."
                ),
            },
        ],
        "solution": (
            "# Tách dần từng chữ số cuối của N để ghép thành số đảo ngược R\n"
            "n = int(input())\n"
            "tam = n\n"
            "r = 0\n"
            "while tam > 0:\n"
            "    r = r * 10 + (tam % 10)\n"
            "    tam = tam // 10\n"
            "print(abs(n - r))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("10", 1),
            ("412", 1),
            ("120", 1),
            ("12321", 2),
            ("100000", 2),
            ("654321", 2),
            ("900001", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 9. CS026
    {
        "id": "CS026",
        "title": "Chuyển số sang hệ thập lục phân",
        "filename": "HECOSO16.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt câu lạc bộ Lập trình nhí ở Trường Tiểu học "
            "Trần Văn Ơn, phường Hải Châu, thầy giáo hướng dẫn học sinh tìm hiểu "
            "mã màu hiển thị trên màn hình máy tính. Mỗi chỉ số màu nguyên "
            "dương N được chuyển sang hệ đếm cơ số 16 sử dụng mười sáu ký tự "
            "từ 0 đến 9 và từ A đến F viết in hoa. Bạn Thanh Trúc lớp 5C muốn "
            "tự viết một công cụ chuyển đổi số N sang hệ thập lục phân bằng "
            "phép chia lấy dư liên tiếp. Hãy viết chương trình thực hiện yêu "
            "cầu của Thanh Trúc."
        ),
        "requirement": (
            "Cho số nguyên dương N ở hệ thập phân, chuyển đổi N sang biểu diễn "
            "ở hệ cơ số 16 với các chữ cái viết in hoa (0-9, A-F)."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra xâu ký tự biểu diễn số N trong hệ cơ số 16 (chữ in hoa, không có tiền tố 0x).",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "26",
                "explanation": (
                    "Chia 26 cho 16 được thương 1 và số dư 10 ứng với chữ cái A. "
                    "Tiếp tục chia 1 cho 16 được thương 0 và số dư 1. "
                    "Đọc các số dư từ dưới lên ta thu được xâu 1A."
                ),
            },
            {
                "input": "255",
                "explanation": (
                    "Thực hiện chia 255 cho 16 ta có 255 = 15 * 16 + 15 nên hai số dư liên tiếp đều bằng 15. "
                    "Trong hệ cơ số 16, giá trị 15 được ký hiệu bằng chữ cái F. "
                    "Ghép hai ký tự này lại ta nhận được kết quả là FF."
                ),
            },
        ],
        "solution": (
            "# Chia liên tiếp cho 16 lấy số dư và tra bảng ký tự 0-9, A-F\n"
            "n = int(input())\n"
            "bang = \"0123456789ABCDEF\"\n"
            "kq = \"\"\n"
            "tam = n\n"
            "while tam > 0:\n"
            "    du = tam % 16\n"
            "    kq = bang[du] + kq\n"
            "    tam = tam // 16\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("15", 1),
            ("26", 1),
            ("255", 1),
            ("1000", 2),
            ("4096", 2),
            ("65535", 2),
            ("123456", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 10. CS027
    {
        "id": "CS027",
        "title": "Đếm chữ số đầu và chữ số cuối",
        "filename": "DAUCUOICHUSO.PY",
        "difficulty": "medium",
        "category": "chu-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy, học sinh Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê "
            "tập trung tham gia ngày hội giao lưu Toán tuổi thơ. Trên màn hình "
            "lớn hiện lên một số báo danh N gồm nhiều chữ số để các đội thi "
            "quan sát nhanh. Nhiệm vụ của mỗi đội là đếm xem chữ số đầu tiên "
            "của N xuất hiện bao nhiêu lần và chữ số cuối cùng của N xuất hiện "
            "bao nhiêu lần trong toàn bộ số N đó. Bạn Đức Thịnh lớp 4A muốn "
            "viết chương trình kiểm tra đáp án của tổ mình thật nhanh."
        ),
        "requirement": (
            "Cho số nguyên dương N có ít nhất hai chữ số. Đếm số lần xuất hiện "
            "của chữ số đầu tiên và số lần xuất hiện của chữ số cuối cùng "
            "trong biểu diễn thập phân của N."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": (
            "In ra hai số nguyên trên cùng một dòng, cách nhau một khoảng "
            "trắng: số thứ nhất là số lần xuất hiện của chữ số đầu tiên, số "
            "thứ hai là số lần xuất hiện của chữ số cuối cùng trong N."
        ),
        "constraints": "10 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1 000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "25215",
                "explanation": (
                    "Số 25215 có chữ số đầu tiên là 2 và chữ số cuối cùng là 5. "
                    "Trong cả năm chữ số của 25215, chữ số 2 xuất hiện 2 lần và chữ số 5 cũng xuất hiện 2 lần. "
                    "Vì vậy hai số cần in lần lượt là 2 và 2."
                ),
            },
            {
                "input": "714772",
                "explanation": (
                    "Chữ số đứng đầu của số 714772 là 7, còn chữ số đứng cuối là 2. "
                    "Đếm trong toàn bộ số ta thấy có 3 chữ số 7 và chỉ có 1 chữ số 2. "
                    "Do đó chương trình in 3 1."
                ),
            },
        ],
        "solution": (
            "# Lấy chữ số đầu tiên và cuối cùng rồi duyệt đếm số lần xuất hiện của mỗi chữ số\n"
            "s = input().strip()\n"
            "dau = s[0]\n"
            "cuoi = s[-1]\n"
            "dem_dau = 0\n"
            "dem_cuoi = 0\n"
            "for ch in s:\n"
            "    if ch == dau:\n"
            "        dem_dau += 1\n"
            "    if ch == cuoi:\n"
            "        dem_cuoi += 1\n"
            "print(dem_dau, dem_cuoi)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10", 1),
            ("11", 1),
            ("999", 1),
            ("454", 1),
            ("25215", 2),
            ("714772", 2),
            ("555555", 2),
            ("100000", 2),
            ("812348", 2),
            ("1000000", 2),
        ],
    },

    # 11. CS028
    {
        "id": "CS028",
        "title": "Số nhỏ nhất theo số chữ số và tổng",
        "filename": "SONHONHATTONG.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong phòng thực hành STEM của Trường Tiểu học Huỳnh Ngọc Huệ, xã "
            "Hòa Vang, các bạn học sinh chế tạo một ổ khóa số điện tử gồm đúng "
            "M bánh răng hiển thị chữ số từ 0 đến 9. Quy tắc đặt mật khẩu quy "
            "định mã khóa phải là một số tự nhiên có đủ M chữ số (chữ số đầu "
            "tiên khác 0) và tổng tất cả các chữ số đúng bằng S. Để dễ nhớ "
            "nhất, bạn Mỹ Duyên lớp 5B muốn tìm mật khẩu có giá trị nhỏ nhất "
            "có thể. Hãy lập trình tìm ra dãy số mở khóa cho Mỹ Duyên."
        ),
        "requirement": (
            "Cho hai số nguyên dương M và S (1 <= S <= 9 * M). Tìm số nguyên "
            "dương nhỏ nhất có đúng M chữ số (không có chữ số 0 ở đầu) sao "
            "cho tổng các chữ số của nó bằng S."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương M và S.",
        "outputDesc": "In ra số tự nhiên nhỏ nhất có đúng M chữ số và tổng chữ số bằng S.",
        "constraints": "1 <= M <= 100; 1 <= S <= 9 * M.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M <= 6.",
            "Subtest 2 (60%): 1 <= M <= 100.",
        ],
        "examples": [
            {
                "input": "3\n20",
                "explanation": (
                    "Để số có 3 chữ số đạt giá trị nhỏ nhất, ta chọn hai chữ số cuối lớn nhất là 9 và 9. "
                    "Khi đó chữ số đầu tiên chỉ cần bằng 20 - 9 - 9 = 2. "
                    "Ghép lại ta thu được số nhỏ nhất thỏa mãn là 299."
                ),
            },
            {
                "input": "4\n10",
                "explanation": (
                    "Giữ lại 1 đơn vị cho chữ số đầu tiên để khác 0, phần tổng còn lại bằng 9. "
                    "Đặt toàn bộ 9 đơn vị này vào chữ số cuối cùng và điền số 0 cho hai vị trí giữa. "
                    "Số có 4 chữ số nhỏ nhất nhận được là 1009."
                ),
            },
        ],
        "solution": (
            "# Dành 1 đơn vị cho chữ số đầu, rồi tham lam điền chữ số lớn nhất từ phải sang trái\n"
            "m = int(input())\n"
            "s = int(input())\n"
            "cs = [0] * m\n"
            "con = s - 1\n"
            "for i in range(m - 1, 0, -1):\n"
            "    if con >= 9:\n"
            "        cs[i] = 9\n"
            "        con -= 9\n"
            "    else:\n"
            "        cs[i] = con\n"
            "        con = 0\n"
            "cs[0] = 1 + con\n"
            "\n"
            "kq = \"\"\n"
            "for x in cs:\n"
            "    kq += str(x)\n"
            "print(kq)"
        ),
        "starterCode": (
            "m = int(input())\n"
            "s = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n7", 1),
            ("3\n20", 1),
            ("4\n10", 1),
            ("5\n1", 1),
            ("5\n45", 2),
            ("12\n50", 2),
            ("20\n100", 2),
            ("50\n234", 2),
            ("100\n1", 2),
            ("100\n900", 2),
        ],
    },

    # 12. CS029
    {
        "id": "CS029",
        "title": "Đếm số có chữ số hàng chục D",
        "filename": "DEMHANGCHUC.PY",
        "difficulty": "hard",
        "category": "chu-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Ban quản lý khu du lịch Ngũ Hành Sơn phát vé tham quan đánh số "
            "liên tiếp từ 1 đến N nhân dịp lễ hội Quán Thế Âm. Nhóm bạn lớp "
            "5A Trường Tiểu học Huỳnh Ngọc Huệ quan sát bảng thống kê điện tử "
            "và đặt ra câu đố về các tấm vé may mắn. Một tấm vé hợp lệ khi số "
            "vé có từ hai chữ số trở lên và chữ số hàng chục đúng bằng D. Vì "
            "lượng vé N rất lớn, hãy lập trình giúp cả nhóm đếm nhanh số tấm "
            "vé đạt yêu cầu."
        ),
        "requirement": (
            "Cho số nguyên dương N và một chữ số D (0 <= D <= 9). Đếm xem "
            "trong các số tự nhiên từ 1 đến N có bao nhiêu số có ít nhất hai "
            "chữ số và có chữ số hàng chục bằng D."
        ),
        "inputDesc": (
            "Gồm hai dòng: dòng đầu ghi số nguyên dương N; dòng thứ hai ghi "
            "chữ số D."
        ),
        "outputDesc": "In ra một số nguyên là số lượng các số thỏa mãn yêu cầu.",
        "constraints": "1 <= N <= 10^12; 0 <= D <= 9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4; 0 <= D <= 9.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 0 <= D <= 9.",
        ],
        "examples": [
            {
                "input": "125\n2",
                "explanation": (
                    "Từ 1 đến 125, các số có chữ số hàng chục bằng 2 gồm mười số từ 20 đến 29 và sáu số từ 120 đến 125. "
                    "Tất cả những số này đều có ít nhất hai chữ số nên đều hợp lệ. "
                    "Cộng lại ta thu được 10 + 6 = 16 số."
                ),
            },
            {
                "input": "204\n0",
                "explanation": (
                    "Các số từ 1 đến 9 chỉ có một chữ số nên không có hàng chục. "
                    "Trong đoạn từ 10 đến 204, các số có chữ số hàng chục bằng 0 gồm 100 đến 109 (10 số) và 200 đến 204 (5 số). "
                    "Tổng cộng có 10 + 5 = 15 số thỏa mãn."
                ),
            },
        ],
        "solution": (
            "# Đếm theo từng khối 100 số liên tiếp (mỗi khối có đúng 10 số hàng chục bằng D)\n"
            "n = int(input())\n"
            "d = int(input())\n"
            "tong_so = n + 1\n"
            "so_khoi = tong_so // 100\n"
            "du = tong_so % 100\n"
            "\n"
            "bat_dau = d * 10\n"
            "ket_thuc = d * 10 + 10\n"
            "if du <= bat_dau:\n"
            "    them = 0\n"
            "elif du >= ket_thuc:\n"
            "    them = 10\n"
            "else:\n"
            "    them = du - bat_dau\n"
            "\n"
            "kq = so_khoi * 10 + them\n"
            "if d == 0:\n"
            "    bo_di = min(n, 9) + 1\n"
            "    kq -= bo_di\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "d = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("9\n0", 1),
            ("99\n0", 1),
            ("125\n2", 1),
            ("204\n0", 1),
            ("100\n0", 2),
            ("1000000\n5", 2),
            ("987654321098\n5", 2),
            ("1000000000000\n0", 2),
            ("1000000000000\n9", 2),
            ("555555555555\n5", 2),
        ],
    },

    # 13. DS025
    {
        "id": "DS025",
        "title": "Tổng dãy bước nhảy theo chu kỳ ba",
        "filename": "DAYBUOCBA.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Buổi sáng cuối tuần trên đường dạo bộ công viên Biển Đông, bạn "
            "Tấn Phát lớp 4D Trường Tiểu học Huỳnh Ngọc Huệ chơi trò đếm bậc đá "
            "xếp thành dãy dài. Bậc đầu tiên được đánh giá trị bằng A, còn mỗi "
            "bậc thứ i tiếp theo (từ bậc 2 trở đi) có giá trị lớn hơn bậc liền "
            "trước đúng bằng phần dư của i khi chia cho 3 rồi cộng thêm 1. "
            "Phát muốn tính tổng tất cả giá trị của N bậc đá đầu tiên trên "
            "lối đi. Em hãy viết chương trình tính giúp bạn tổng dãy số này."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và N. Xét dãy số được xác định bởi "
            "a_1 = A và với mỗi i >= 2 thì a_i = a_(i-1) + (i mod 3 + 1). Tính "
            "tổng N số hạng đầu tiên của dãy."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương A và N.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng a_1 + a_2 + ... + a_N.",
        "constraints": "1 <= A <= 1 000; 1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n4",
                "explanation": (
                    "Số hạng đầu tiên là a_1 = 5, tiếp theo a_2 = 5 + (2 mod 3 + 1) = 8, a_3 = 8 + (3 mod 3 + 1) = 9 và a_4 = 9 + (4 mod 3 + 1) = 11. "
                    "Cộng bốn số hạng đầu tiên lại ta có 5 + 8 + 9 + 11 = 33. "
                    "Vậy tổng cần tìm bằng 33."
                ),
            },
            {
                "input": "2\n6",
                "explanation": (
                    "Sáu số hạng đầu của dãy lần lượt là 2, 5, 6, 8, 11 và 12. "
                    "Tổng của sáu số hạng này bằng 2 + 5 + 6 + 8 + 11 + 12 = 44. "
                    "Bởi vậy chương trình in 44."
                ),
            },
        ],
        "solution": (
            "# Tính lần lượt từng số hạng theo công thức truy hồi và cộng dồn vào tổng\n"
            "a = int(input())\n"
            "n = int(input())\n"
            "hien_tai = a\n"
            "tong = a\n"
            "for i in range(2, n + 1):\n"
            "    buoc = (i % 3) + 1\n"
            "    hien_tai += buoc\n"
            "    tong += hien_tai\n"
            "print(tong)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n1", 1),
            ("5\n4", 1),
            ("2\n6", 1),
            ("100\n1000", 1),
            ("1\n5000", 2),
            ("10\n20000", 2),
            ("500\n50000", 2),
            ("1000\n99999", 2),
            ("999\n100000", 2),
            ("1\n100000", 2),
        ],
    },

    # 14. DS026
    {
        "id": "DS026",
        "title": "Dãy nhảy bước luân phiên",
        "filename": "NHAYLUANPHIEN.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên sân thể dục của Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, "
            "thầy giáo vẽ một đường thẳng gồm N ô đánh số từ 1 đến N cho trò "
            "chơi nhảy lò cò cộng điểm. Ô xuất phát mang số điểm A; từ ô thứ "
            "nhất sang ô thứ hai cộng thêm P điểm, từ ô thứ hai sang ô thứ ba "
            "cộng thêm Q điểm, rồi cứ luân phiên cộng P ở bước lẻ và cộng Q ở "
            "bước chẵn. Bạn Ngọc Hân lớp 4E muốn biết ô thứ N ghi bao nhiêu "
            "điểm và tổng điểm của cả N ô là bao nhiêu."
        ),
        "requirement": (
            "Cho bốn số nguyên dương A, P, Q và N. Dãy số bắt đầu từ a_1 = A; "
            "với mỗi bước k từ 1 đến N - 1 (tính a_(k+1) từ a_k), nếu k lẻ "
            "thì cộng P, nếu k chẵn thì cộng Q. Hãy tìm số hạng thứ N và tổng "
            "N số hạng đầu tiên."
        ),
        "inputDesc": "Gồm bốn dòng lần lượt ghi bốn số nguyên dương A, P, Q và N.",
        "outputDesc": (
            "In ra hai số nguyên trên cùng một dòng cách nhau một khoảng "
            "trắng: số thứ nhất là số hạng thứ N, số thứ hai là tổng N số hạng "
            "đầu tiên."
        ),
        "constraints": "1 <= A, P, Q <= 1 000; 1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "3\n2\n5\n5",
                "explanation": (
                    "Bắt đầu từ a_1 = 3, lần lượt cộng 2, 5, 2, 5 ta có năm số hạng là 3, 5, 10, 12 và 17. "
                    "Số hạng thứ 5 bằng 17 và tổng năm số hạng bằng 3 + 5 + 10 + 12 + 17 = 47. "
                    "Do đó chương trình in 17 47."
                ),
            },
            {
                "input": "10\n4\n1\n4",
                "explanation": (
                    "Từ số đầu tiên là 10, các bước cộng luân phiên 4, 1, 4 tạo ra dãy 10, 14, 15, 19. "
                    "Số hạng thứ 4 bằng 19 và tổng bốn số bằng 10 + 14 + 15 + 19 = 58. "
                    "Vậy hai giá trị cần tìm là 19 và 58."
                ),
            },
        ],
        "solution": (
            "# Tính lần lượt từng bước k: k lẻ cộng P, k chẵn cộng Q và cộng dồn tổng\n"
            "a = int(input())\n"
            "p = int(input())\n"
            "q = int(input())\n"
            "n = int(input())\n"
            "cur = a\n"
            "tong = a\n"
            "for k in range(1, n):\n"
            "    if k % 2 == 1:\n"
            "        cur += p\n"
            "    else:\n"
            "        cur += q\n"
            "    tong += cur\n"
            "print(cur, tong)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "p = int(input())\n"
            "q = int(input())\n"
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n3\n7\n1", 1),
            ("5\n3\n7\n2", 1),
            ("3\n2\n5\n5", 1),
            ("10\n4\n1\n4", 1),
            ("1\n1\n1\n10000", 2),
            ("100\n25\n75\n25000", 2),
            ("500\n999\n1\n50000", 2),
            ("1000\n1000\n1000\n99999", 2),
            ("7\n13\n29\n100000", 2),
            ("1000\n999\n998\n100000", 2),
        ],
    },

    # 15. DS027
    {
        "id": "DS027",
        "title": "Kiểm tra số thuộc dãy Fibonacci",
        "filename": "KTFIBONACCI.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong chuyến tham quan vườn hoa ven bán đảo Sơn Trà, cô giáo sinh "
            "học kể cho học sinh Trường Tiểu học Huỳnh Ngọc Huệ nghe về quy "
            "luật cánh hoa gắn liền với dãy Fibonacci nổi tiếng 1, 1, 2, 3, 5, "
            "8, 13,... Trong dãy này, hai số đầu bằng 1 và mỗi số đứng sau "
            "bằng tổng hai số liền trước nó. Bạn Anh Thư lớp 5C ghi lại số "
            "lượng hạt X trên một bông hoa hướng dương và muốn kiểm chứng xem "
            "X có xuất hiện trong dãy Fibonacci hay không."
        ),
        "requirement": (
            "Cho số nguyên dương X, kiểm tra xem X có phải là một số hạng của "
            "dãy Fibonacci (1, 1, 2, 3, 5, 8, ...) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương X.",
        "outputDesc": "In ra YES nếu X thuộc dãy Fibonacci, ngược lại in ra NO.",
        "constraints": "1 <= X <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= X <= 1 000.",
            "Subtest 2 (60%): 1 <= X <= 10^6.",
        ],
        "examples": [
            {
                "input": "21",
                "explanation": (
                    "Các số đầu của dãy Fibonacci là 1, 1, 2, 3, 5, 8, 13, 21. "
                    "Số 21 chính là số hạng thứ 8 của dãy vì bằng 8 + 13. "
                    "Do đó chương trình in YES."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Trong dãy Fibonacci, số hạng thứ 7 là 13 và số hạng thứ 8 là 21. "
                    "Số 20 nằm giữa 13 và 21 nên không xuất hiện trong dãy. "
                    "Vì vậy kết quả cần báo là NO."
                ),
            },
        ],
        "solution": (
            "# Sinh dần các số Fibonacci cho đến khi lớn hơn hoặc bằng X rồi so sánh\n"
            "x = int(input())\n"
            "f1 = 1\n"
            "f2 = 1\n"
            "while f2 < x:\n"
            "    moi = f1 + f2\n"
            "    f1 = f2\n"
            "    f2 = moi\n"
            "\n"
            "if x == 1 or f2 == x:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "x = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("21", 1),
            ("20", 1),
            ("6765", 2),
            ("514229", 2),
            ("832040", 2),
            ("832039", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 16. DS028
    {
        "id": "DS028",
        "title": "Tổng tiền tố nguyên tố",
        "filename": "TONGTIENTONT.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại buổi giao lưu câu lạc bộ Toán - Tin Trường Tiểu học Huỳnh Ngọc Huệ "
            "Đường, phường Cẩm Lệ, thầy giáo đặt lên bàn dãy thẻ các số nguyên "
            "tố tăng dần 2, 3, 5, 7, 11,... Học sinh cộng dồn lần lượt từ thẻ "
            "đầu tiên để lập dãy tổng tiền tố 2, 5, 10, 17, 28, 41,... Một "
            "tổng tiền tố được tặng huy hiệu sao vàng nếu nó không vượt quá "
            "giới hạn M và bản thân tổng đó cũng là một số nguyên tố. Em hãy "
            "giúp bạn Trọng Hiếu lớp 5A đếm số huy hiệu sao vàng thu được."
        ),
        "requirement": (
            "Xét dãy tổng tiền tố các số nguyên tố P_1 = 2, P_2 = 2 + 3 = 5, "
            "P_3 = 2 + 3 + 5 = 10, ... Cho số nguyên dương M, đếm xem có bao "
            "nhiêu số hạng P_k <= M sao cho bản thân P_k cũng là số nguyên tố."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương M.",
        "outputDesc": "In ra một số nguyên là số lượng tổng tiền tố P_k <= M đồng thời là số nguyên tố.",
        "constraints": "2 <= M <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M <= 1 000.",
            "Subtest 2 (60%): 2 <= M <= 10^5.",
        ],
        "examples": [
            {
                "input": "20",
                "explanation": (
                    "Các tổng tiền tố không vượt quá 20 gồm P_1 = 2, P_2 = 5, P_3 = 10 và P_4 = 17. "
                    "Trong bốn số này có ba số nguyên tố là 2, 5 và 17 (số 10 là hợp số). "
                    "Vì vậy có tất cả 3 huy hiệu sao vàng."
                ),
            },
            {
                "input": "50",
                "explanation": (
                    "Những tổng tiền tố nhỏ hơn hoặc bằng 50 là 2, 5, 10, 17, 28 và 41 (tổng tiếp theo bằng 58 lớn hơn 50). "
                    "Các số nguyên tố trong danh sách đó gồm 2, 5, 17 và 41. "
                    "Do đó số lượng đếm được bằng 4."
                ),
            },
        ],
        "solution": (
            "# Sàng nguyên tố đến M rồi cộng dồn các số nguyên tố và kiểm tra tổng có nguyên tố không\n"
            "m = int(input())\n"
            "la_nt = [True] * (m + 1)\n"
            "la_nt[0] = False\n"
            "la_nt[1] = False\n"
            "u = 2\n"
            "while u * u <= m:\n"
            "    if la_nt[u]:\n"
            "        for boi in range(u * u, m + 1, u):\n"
            "            la_nt[boi] = False\n"
            "    u += 1\n"
            "\n"
            "tong = 0\n"
            "dem = 0\n"
            "for p in range(2, m + 1):\n"
            "    if la_nt[p]:\n"
            "        tong += p\n"
            "        if tong > m:\n"
            "            break\n"
            "        if la_nt[tong]:\n"
            "            dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "m = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("4", 1),
            ("20", 1),
            ("50", 1),
            ("1000", 2),
            ("5000", 2),
            ("25000", 2),
            ("50000", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },

    # 17. DS029
    {
        "id": "DS029",
        "title": "Tổng bậc thang số tam giác",
        "filename": "TONGTUDIEN.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhân tuần lễ sáng tạo kỹ thuật tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Thanh Khê, câu lạc bộ mô hình xếp các quả cầu nhựa thành một "
            "kim tự tháp tam giác cao N tầng. Tầng trên cùng đặt 1 quả cầu, "
            "tầng thứ hai đặt 1 + 2 = 3 quả cầu, tầng thứ ba đặt 1 + 2 + 3 = 6 "
            "quả cầu, và tầng thứ k có đúng S(k) = 1 + 2 + ... + k quả cầu. "
            "Bạn Quang Minh lớp 5B muốn biết tổng số quả cầu cần dùng sau khi "
            "lấy dư cho 10^9 + 7."
        ),
        "requirement": (
            "Cho số nguyên dương N. Với S(k) = 1 + 2 + ... + k, tính giá trị "
            "của (S(1) + S(2) + ... + S(N)) mod (10^9 + 7)."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là phần dư của tổng S(1) + S(2) + ... + S(N) khi chia cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Ba tầng đầu tiên lần lượt cần S(1) = 1, S(2) = 1 + 2 = 3 và S(3) = 1 + 2 + 3 = 6 quả cầu. "
                    "Tổng số quả cầu của cả ba tầng bằng 1 + 3 + 6 = 10. "
                    "Số 10 nhỏ hơn 10^9 + 7 nên phần dư vẫn là 10."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Năm tầng kim tự tháp có số quả cầu lần lượt là 1, 3, 6, 10 và 15. "
                    "Cộng năm giá trị này lại ta thu được 1 + 3 + 6 + 10 + 15 = 35. "
                    "Vậy đáp án chia lấy dư cho 10^9 + 7 bằng 35."
                ),
            },
        ],
        "solution": (
            "# Áp dụng công thức số tứ diện S(1) + ... + S(N) = N * (N + 1) * (N + 2) / 6\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "tich = n * (n + 1) * (n + 2)\n"
            "tong = tich // 6\n"
            "kq = tong % mod\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("5", 1),
            ("1000", 1),
            ("10000", 2),
            ("123456", 2),
            ("1000000", 2),
            ("500000000", 2),
            ("999999999", 2),
            ("1000000000", 2),
        ],
    },

    # 18. DS030
    {
        "id": "DS030",
        "title": "Xếp số lẻ tăng chẵn giảm",
        "filename": "LETANGCHANGIAM.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trong buổi đồng diễn thể dục toàn trường của Trường Tiểu học "
            "Dũng Sĩ Thanh Khê, thầy tổng phụ trách sắp xếp N học sinh mang số "
            "áo từ 1 đến N thành một hàng dọc đặc biệt. Toàn bộ các bạn mang "
            "số áo lẻ đứng ở nửa đầu theo thứ tự số áo tăng dần, còn tất cả "
            "các bạn mang số áo chẵn đứng ở nửa sau theo thứ tự số áo giảm "
            "dần. Bạn Minh Châu muốn biết ngay bạn nào đang đứng ở vị trí thứ "
            "K và đồng thời số áo K đã chuyển sang đứng ở vị trí nào."
        ),
        "requirement": (
            "Xếp tất cả các số tự nhiên từ 1 đến N thành một dãy mới gồm hai "
            "nửa: nửa đầu là toàn bộ số lẻ tăng dần, nửa sau là toàn bộ số "
            "chẵn giảm dần (đánh vị trí từ 1 đến N). Với số K cho trước, hãy "
            "tìm giá trị đứng tại vị trí K và vị trí mới của số có giá trị K."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương N và K.",
        "outputDesc": (
            "Gồm hai dòng: dòng thứ nhất ghi giá trị đứng ở vị trí thứ K trong "
            "dãy mới; dòng thứ hai ghi vị trí mới của số có giá trị bằng K."
        ),
        "constraints": "1 <= K <= N <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "6\n4",
                "explanation": (
                    "Với N = 6, dãy số mới sau khi sắp xếp là 1, 3, 5, 6, 4, 2. "
                    "Quan sát dãy ta thấy giá trị đứng tại vị trí thứ 4 là số 6. "
                    "Trong khi đó số có giá trị bằng 4 lại đứng ở vị trí thứ 5 nên kết quả hai dòng là 6 và 5."
                ),
            },
            {
                "input": "7\n5",
                "explanation": (
                    "Với N = 7, dãy sau khi sắp xếp gồm bốn số lẻ tăng dần rồi ba số chẵn giảm dần: 1, 3, 5, 7, 6, 4, 2. "
                    "Tại vị trí thứ 5 có giá trị là 6, còn số có giá trị 5 đứng ở vị trí thứ 3. "
                    "Do đó dòng đầu in 6 và dòng thứ hai in 3."
                ),
            },
        ],
        "solution": (
            "# Tính trực tiếp theo công thức số lượng số lẻ và số chẵn lớn nhất không vượt quá N\n"
            "n = int(input())\n"
            "k = int(input())\n"
            "so_le = (n + 1) // 2\n"
            "if n % 2 == 0:\n"
            "    chan_max = n\n"
            "else:\n"
            "    chan_max = n - 1\n"
            "\n"
            "if k <= so_le:\n"
            "    gia_tri = 2 * k - 1\n"
            "else:\n"
            "    thu_tu_chan = k - so_le\n"
            "    gia_tri = chan_max - 2 * (thu_tu_chan - 1)\n"
            "\n"
            "if k % 2 == 1:\n"
            "    vi_tri = (k + 1) // 2\n"
            "else:\n"
            "    vi_tri = so_le + (chan_max - k) // 2 + 1\n"
            "\n"
            "print(gia_tri)\n"
            "print(vi_tri)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("6\n4", 1),
            ("7\n5", 1),
            ("10\n10", 1),
            ("100000\n50001", 2),
            ("100000000000000\n1", 2),
            ("100000000000000\n100000000000000", 2),
            ("99999999999999\n50000000000000", 2),
            ("99999999999999\n50000000000001", 2),
            ("100000000000000\n75000000000000", 2),
        ],
    },

    # 19. CK024
    {
        "id": "CK024",
        "title": "Vòng quay tám ô quà thưởng",
        "filename": "QUAYTHUONG8.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tại hội chợ mùa xuân của Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Sơn Trà, gian hàng trò chơi có một bánh quay gỗ chia làm 8 ô đánh "
            "số từ 0 đến 7 theo chiều kim đồng hồ. Tám ô lần lượt ghi tên các "
            "phần quà: BUT, VO, THUOC, TAY, KEO, SACH, COMPA và HUY HIEU. "
            "Mũi tên đang chỉ vào ô S; bạn Hải Đăng xoay theo chiều kim đồng "
            "hồ A nấc rồi bất ngờ xoay ngược chiều kim đồng hồ B nấc. Hãy xác "
            "định tên phần quà mà Hải Đăng nhận được."
        ),
        "requirement": (
            "Bánh quay gồm 8 ô đánh số từ 0 đến 7 chứa các quà lần lượt là "
            "BUT, VO, THUOC, TAY, KEO, SACH, COMPA, HUY HIEU. Bắt đầu từ ô S, "
            "xoay tiến A nấc rồi xoay lùi B nấc; in ra tên phần quà tại ô dừng "
            "lại."
        ),
        "inputDesc": "Gồm ba dòng lần lượt ghi ba số tự nhiên S, A và B.",
        "outputDesc": "In ra đúng tên phần quà nhận được (viết in hoa không dấu).",
        "constraints": "0 <= S <= 7; 0 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 0 <= A, B <= 1 000.",
            "Subtest 2 (60%): 0 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "2\n5\n3",
                "explanation": (
                    "Bắt đầu từ ô số 2, xoay tiến 5 nấc mũi tên đến ô 7 rồi xoay lùi 3 nấc về ô 4. "
                    "Đối chiếu danh sách tám phần quà từ ô 0 đến ô 7, ô số 4 ghi phần quà KEO. "
                    "Do đó tên phần quà cần in là KEO."
                ),
            },
            {
                "input": "1\n2\n6",
                "explanation": (
                    "Từ ô số 1 xoay tiến 2 nấc tới ô 3, sau đó xoay lùi 6 nấc qua ô 0 sẽ dừng lại ở ô 5. "
                    "Ô số 5 trên bánh quay tương ứng với phần quà SACH. "
                    "Vì thế Hải Đăng nhận được SACH."
                ),
            },
        ],
        "solution": (
            "# Vị trí cuối cùng trên vòng 8 ô bằng (S + A - B) chia lấy dư cho 8\n"
            "s = int(input())\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "qua = [\"BUT\", \"VO\", \"THUOC\", \"TAY\", \"KEO\", \"SACH\", \"COMPA\", \"HUY HIEU\"]\n"
            "o_cuoi = (s + a - b) % 8\n"
            "print(qua[o_cuoi])"
        ),
        "starterCode": (
            "s = int(input())\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2\n5\n3", 1),
            ("1\n2\n6", 1),
            ("0\n0\n0", 1),
            ("7\n1\n1", 1),
            ("0\n0\n1", 2),
            ("5\n1000000\n999999", 2),
            ("3\n123456\n654321", 2),
            ("6\n1000000\n0", 2),
            ("0\n0\n1000000", 2),
            ("4\n888888\n777777", 2),
        ],
    },

    # 20. CK025
    {
        "id": "CK025",
        "title": "Đếm lá cờ màu xanh trên dây",
        "filename": "DEMCOXANH.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuẩn bị lễ khai giảng năm học mới, thầy cô và học sinh Trường "
            "Tiểu học Nguyễn Văn Trỗi ở phường Liên Chiểu giăng một dây cờ đuôi "
            "nheo thật dài ngang sân trường. Các lá cờ được đánh số từ 1 trở "
            "đi và lặp lại đều đặn theo đúng chu kỳ bốn màu: Đỏ, Vàng, Xanh, "
            "Trắng. Lớp 4A của bạn Phương Nhi được phân công kiểm tra đoạn dây "
            "từ lá cờ thứ L đến lá cờ thứ R. Hãy giúp Phương Nhi đếm chính xác "
            "có bao nhiêu lá cờ màu Xanh trong đoạn dây đó."
        ),
        "requirement": (
            "Dãy lá cờ đánh số từ 1 lặp theo chu kỳ 4 màu: Đỏ (vị trí 1, 5, "
            "...), Vàng (2, 6, ...), Xanh (3, 7, ...), Trắng (4, 8, ...). Cho "
            "hai số nguyên dương L và R, đếm số lá cờ màu Xanh trong đoạn từ "
            "vị trí L đến vị trí R."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương L và R.",
        "outputDesc": "In ra một số nguyên là số lượng lá cờ màu Xanh trong đoạn [L, R].",
        "constraints": "1 <= L <= R <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^6.",
        ],
        "examples": [
            {
                "input": "2\n11",
                "explanation": (
                    "Các lá cờ màu Xanh nằm ở những vị trí chia cho 4 dư 3 như 3, 7, 11, 15. "
                    "Trong đoạn từ lá thứ 2 đến lá thứ 11 có ba vị trí thỏa mãn là 3, 7 và 11. "
                    "Vậy có tất cả 3 lá cờ màu Xanh."
                ),
            },
            {
                "input": "4\n10",
                "explanation": (
                    "Xét các vị trí từ 4 đến 10, chỉ có duy nhất vị trí số 7 chia cho 4 dư 3. "
                    "Vị trí 3 nằm trước đoạn còn vị trí 11 đã vượt quá 10. "
                    "Do đó đoạn dây chỉ chứa 1 lá cờ màu Xanh."
                ),
            },
        ],
        "solution": (
            "# Tìm vị trí lá cờ xanh đầu tiên >= L (chia 4 dư 3) rồi tính số phần tử cấp số cộng công sai 4\n"
            "l = int(input())\n"
            "r = int(input())\n"
            "du = l % 4\n"
            "them = (3 - du) % 4\n"
            "dau = l + them\n"
            "if dau > r:\n"
            "    print(0)\n"
            "else:\n"
            "    kq = (r - dau) // 4 + 1\n"
            "    print(kq)"
        ),
        "starterCode": (
            "l = int(input())\n"
            "r = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n2", 1),
            ("3\n3", 1),
            ("2\n11", 1),
            ("4\n10", 1),
            ("1\n1000", 2),
            ("100\n50000", 2),
            ("1\n1000000", 2),
            ("999999\n999999", 2),
            ("999997\n1000000", 2),
            ("123456\n654321", 2),
        ],
    },

    # 21. CK026
    {
        "id": "CK026",
        "title": "Hai chiếc đồng hồ cát",
        "filename": "DONGHOCAT.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong góc thí nghiệm khoa học của Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Hải Châu, bạn Gia Khiêm đặt song song hai chiếc đồng hồ cát "
            "loại A phút và B phút. Đúng phút thứ 0, Khiêm lật cả hai chiếc "
            "cùng lúc; cứ mỗi khi một chiếc chảy hết cát, bạn lập tức lật "
            "ngược chiếc đó để tiếp tục chạy không ngừng nghỉ. Sau đúng T phút "
            "quan sát, Khiêm muốn biết tổng số lần lật của cả hai chiếc và "
            "phải chờ thêm bao nhiêu phút nữa mới có ít nhất một chiếc chảy "
            "hết tiếp theo."
        ),
        "requirement": (
            "Hai đồng hồ cát chu kỳ A phút và B phút bắt đầu chạy tại phút 0 "
            "và được lật ngay tại các mốc bội nguyên dương của A và B. Sau T "
            "phút, tính tổng số lần lật của cả hai đồng hồ trong đoạn [1, T] "
            "và số phút còn lại kể từ phút T cho đến thời điểm tiếp theo lớn "
            "hơn T có ít nhất một đồng hồ chảy hết."
        ),
        "inputDesc": "Gồm ba dòng lần lượt ghi ba số nguyên dương A, B và T.",
        "outputDesc": (
            "In ra hai số nguyên trên cùng một dòng cách nhau một khoảng "
            "trắng: số thứ nhất là tổng số lần lật của cả hai đồng hồ, số thứ "
            "hai là số phút cần chờ thêm."
        ),
        "constraints": "1 <= A, B <= 10^5; 1 <= T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, T <= 1 000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^5; 1 <= T <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n6\n10",
                "explanation": (
                    "Trong 10 phút đầu, đồng hồ 4 phút lật tại phút 4 và 8 (2 lần), còn đồng hồ 6 phút lật tại phút 6 (1 lần) nên tổng số lần lật là 3. "
                    "Cả hai đồng hồ cùng sẽ chảy hết tiếp theo vào phút thứ 12, tức là còn 12 - 10 = 2 phút nữa. "
                    "Bởi vậy hai số cần in là 3 và 2."
                ),
            },
            {
                "input": "3\n5\n11",
                "explanation": (
                    "Đồng hồ 3 phút lật 3 lần (phút 3, 6, 9) và đồng hồ 5 phút lật 2 lần (phút 5, 10), cộng lại thành 5 lần lật. "
                    "Sau phút 11, đồng hồ 3 phút sẽ chảy hết vào phút 12 (sau 1 phút) còn đồng hồ 5 phút ở phút 15 (sau 4 phút). "
                    "Thời gian chờ ít nhất bằng 1 phút nên chương trình in 5 1."
                ),
            },
        ],
        "solution": (
            "# Đếm số lần lật bằng phép chia nguyên và tính thời gian còn lại tới bội tiếp theo\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "t = int(input())\n"
            "tong_lat = (t // a) + (t // b)\n"
            "cho_a = a - (t % a)\n"
            "cho_b = b - (t % b)\n"
            "cho_min = min(cho_a, cho_b)\n"
            "print(tong_lat, cho_min)"
        ),
        "starterCode": (
            "a = int(input())\n"
            "b = int(input())\n"
            "t = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n6\n10", 1),
            ("3\n5\n11", 1),
            ("4\n6\n12", 1),
            ("10\n15\n7", 1),
            ("1\n1\n1000000", 2),
            ("100000\n100000\n100000", 2),
            ("7\n11\n1000000", 2),
            ("99991\n99989\n999999", 2),
            ("250\n400\n987654", 2),
            ("100000\n99999\n1", 2),
        ],
    },

    # 22. CK027
    {
        "id": "CK027",
        "title": "Chữ số tận cùng tổng Fibonacci",
        "filename": "CUOITONGFIBO.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Ở buổi ôn luyện đội tuyển Tin học Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Hải Châu, cô giáo viết lên bảng dãy Fibonacci quen thuộc bắt đầu "
            "bằng F_1 = 1, F_2 = 1 và mỗi số tiếp theo bằng tổng hai số liền "
            "trước. Thay vì cộng toàn bộ giá trị khổng lồ của N số hạng đầu "
            "tiên, cô chỉ hỏi chữ số hàng đơn vị của tổng F_1 + F_2 + ... + "
            "F_N. Bạn Tuấn Kiệt lớp 5A muốn tìm ra quy luật lặp gọn nhẹ để "
            "viết chương trình trả lời ngay chữ số cuối cùng đó."
        ),
        "requirement": (
            "Xét dãy Fibonacci với F_1 = 1, F_2 = 1 và F_k = F_(k-1) + F_(k-2) "
            "khi k >= 3. Cho số nguyên dương N, tìm chữ số tận cùng của tổng "
            "F_1 + F_2 + ... + F_N."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một chữ số duy nhất (từ 0 đến 9) là chữ số tận cùng của tổng N số Fibonacci đầu tiên.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Bốn số Fibonacci đầu tiên là 1, 1, 2 và 3. "
                    "Tổng của bốn số này bằng 1 + 1 + 2 + 3 = 7. "
                    "Vì vậy chữ số tận cùng cần tìm là 7."
                ),
            },
            {
                "input": "7",
                "explanation": (
                    "Bảy số Fibonacci đầu tiên gồm 1, 1, 2, 3, 5, 8 và 13. "
                    "Cộng cả bảy số lại ta thu được tổng bằng 33. "
                    "Chữ số hàng đơn vị của 33 là 3 nên chương trình in 3."
                ),
            },
        ],
        "solution": (
            "# Chữ số tận cùng của dãy Fibonacci và tổng tiền tố đều tuần hoàn theo chu kỳ 60\n"
            "n = int(input())\n"
            "du = n % 60\n"
            "if du == 0:\n"
            "    print(0)\n"
            "elif du == 1:\n"
            "    print(1)\n"
            "else:\n"
            "    a = 1\n"
            "    b = 1\n"
            "    tong = 2\n"
            "    for _ in range(3, du + 1):\n"
            "        c = (a + b) % 10\n"
            "        tong = (tong + c) % 10\n"
            "        a = b\n"
            "        b = c\n"
            "    print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("4", 1),
            ("6", 1),
            ("7", 1),
            ("60", 2),
            ("61", 2),
            ("120", 2),
            ("100000", 2),
            ("654321", 2),
            ("1000000", 2),
        ],
    },

    # 23. CK028
    {
        "id": "CK028",
        "title": "So sánh trạng thái chuỗi đèn nháy",
        "filename": "SOSANHDENNHAY.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Đêm lễ hội pháo hoa bên bờ sông Hàn, chiếc cổng chào gần Trường "
            "Tiểu học Đinh Bộ Lĩnh được trang trí một bóng đèn LED nhấp nháy "
            "theo kịch bản lập trình sẵn. Kịch bản là một xâu S gồm các ký tự "
            "1 (đèn sáng) và 0 (đèn tắt) lặp đi lặp lại mãi mãi bắt đầu từ "
            "giây thứ 1. Bạn Quỳnh Anh lớp 5B muốn so sánh trạng thái của bóng "
            "đèn tại đúng hai thời điểm là giây thứ T1 và giây thứ T2. Em hãy "
            "viết chương trình báo kết quả so sánh giúp Quỳnh Anh."
        ),
        "requirement": (
            "Cho xâu mẫu S chỉ gồm các ký tự '1' (sáng) và '0' (tắt) lặp vô "
            "hạn từ giây thứ 1 (giây 1 ứng với ký tự đầu tiên). Cho hai thời "
            "điểm T1 và T2, so sánh trạng thái đèn ở hai giây đó."
        ),
        "inputDesc": (
            "Gồm ba dòng: dòng đầu ghi xâu S; dòng thứ hai ghi số nguyên dương "
            "T1; dòng thứ ba ghi số nguyên dương T2."
        ),
        "outputDesc": (
            "In ra CUNG SANG nếu cả hai giây đèn đều sáng, in CUNG TAT nếu cả "
            "hai giây đèn đều tắt, ngược lại in KHAC NHAU."
        ),
        "constraints": "1 <= độ dài S <= 1 000; 1 <= T1, T2 <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T1, T2 <= 1 000.",
            "Subtest 2 (60%): 1 <= T1, T2 <= 10^6.",
        ],
        "examples": [
            {
                "input": "10110\n3\n9",
                "explanation": (
                    "Xâu mẫu 10110 có độ dài 5 nên lặp lại sau mỗi 5 giây. "
                    "Tại giây thứ 3 đèn ứng với ký tự thứ 3 là 1 (sáng), còn giây thứ 9 ứng với ký tự thứ 4 cũng là 1 (sáng). "
                    "Vì cả hai thời điểm đèn đều bật nên chương trình in CUNG SANG."
                ),
            },
            {
                "input": "10110\n2\n6",
                "explanation": (
                    "Giây thứ 2 ứng với ký tự thứ 2 của xâu 10110 là 0 (đèn tắt). "
                    "Giây thứ 6 bắt đầu chu kỳ mới ứng với ký tự đầu tiên là 1 (đèn sáng). "
                    "Hai trạng thái đối lập nhau nên đáp án là KHAC NHAU."
                ),
            },
        ],
        "solution": (
            "# Quy đổi giây T1 và T2 về chỉ số trong xâu mẫu bằng phép chia lấy dư\n"
            "s = input().strip()\n"
            "t1 = int(input())\n"
            "t2 = int(input())\n"
            "m = len(s)\n"
            "tt1 = s[(t1 - 1) % m]\n"
            "tt2 = s[(t2 - 1) % m]\n"
            "if tt1 == \"1\" and tt2 == \"1\":\n"
            "    print(\"CUNG SANG\")\n"
            "elif tt1 == \"0\" and tt2 == \"0\":\n"
            "    print(\"CUNG TAT\")\n"
            "else:\n"
            "    print(\"KHAC NHAU\")"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "t1 = int(input())\n"
            "t2 = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10110\n3\n9", 1),
            ("10110\n2\n6", 1),
            ("10110\n2\n10", 1),
            ("0\n1\n999", 1),
            ("1\n500000\n1000000", 2),
            ("1100101\n1000000\n999999", 2),
            ("01010101\n246810\n135792", 2),
            ("0001000\n700000\n350000", 2),
            ("10010110100\n123456\n654321", 2),
            ("101010001\n999999\n999999", 2),
        ],
    },

    # 24. CK029
    {
        "id": "CK029",
        "title": "Hai chữ số cuối tổng giai thừa",
        "filename": "TONGGIAITHUA100.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong phòng máy tính Trường Tiểu học Huỳnh Ngọc Huệ, phường Hải "
            "Châu, thầy phụ trách đội tuyển đố cả nhóm một bài toán thú vị về "
            "tổng các giai thừa từ 1 đến N. Biết rằng giai thừa của số nguyên "
            "dương k bằng tích toàn bộ các số tự nhiên từ 1 đến k, nên khi N "
            "lên đến hàng triệu tỷ thì tổng này có rất nhiều chữ số. Tuy nhiên "
            "thầy chỉ yêu cầu tìm phần dư của tổng các giai thừa từ 1 đến N "
            "khi chia cho 100. Em hãy lập trình giải nhanh thử thách này."
        ),
        "requirement": (
            "Cho số nguyên dương N, tính phần dư của tổng 1! + 2! + 3! + ... "
            "+ N! khi chia cho 100."
        ),
        "inputDesc": "Gồm một dòng duy nhất ghi số nguyên dương N.",
        "outputDesc": "In ra một số nguyên từ 0 đến 99 là phần dư của tổng giai thừa khi chia cho 100.",
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Bốn giai thừa đầu tiên lần lượt có giá trị bằng 1, 2, 6 và 24. "
                    "Cộng bốn số này lại ta thu được tổng bằng 1 + 2 + 6 + 24 = 33. "
                    "Đem 33 chia cho 100 được số dư bằng 33."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Kể từ giai thừa của 10 trở đi, mọi số hạng đều chứa thừa số 2, 5 và 10 nên chia hết cho 100 và không làm đổi số dư. "
                    "Tổng chín giai thừa đầu tiên từ 1 đến 9 bằng 409113, chia cho 100 dư 13. "
                    "Do đó với N = 12 phần dư thu được vẫn bằng 13."
                ),
            },
        ],
        "solution": (
            "# Từ 10! trở đi đều chia hết cho 100 nên chỉ cần cộng đến min(N, 9)\n"
            "n = int(input())\n"
            "gioi_han = min(n, 9)\n"
            "gt = 1\n"
            "tong = 0\n"
            "for k in range(1, gioi_han + 1):\n"
            "    gt = (gt * k) % 100\n"
            "    tong = (tong + gt) % 100\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("4", 1),
            ("7", 1),
            ("8", 2),
            ("9", 2),
            ("12", 2),
            ("1000", 2),
            ("1000000000", 2),
            ("1000000000000000", 2),
        ],
    },

    # 25. CK030
    {
        "id": "CK030",
        "title": "Hành trình chú bọ trên vòng điểm",
        "filename": "BONHAYVONG.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Giờ ra chơi dưới tán phượng Trường Tiểu học Huỳnh Ngọc Huệ, phường "
            "Cẩm Lệ, bạn Hoàng Nam vẽ một vòng tròn lớn gồm N chấm đánh số từ "
            "0 đến N - 1 theo chiều kim đồng hồ. Nam tưởng tượng một chú bọ "
            "nhỏ xuất phát tại chấm 0, mỗi bước nhảy chú tiến thẳng K chấm "
            "theo chiều kim đồng hồ và dừng ngay khi đặt chân trở lại chấm 0. "
            "Nam muốn tính xem chú bọ đã thực hiện bao nhiêu bước nhảy và đã "
            "hoàn thành tất cả bao nhiêu vòng tròn đầy đủ."
        ),
        "requirement": (
            "Trên vòng tròn gồm N điểm đánh số từ 0 đến N - 1, chú bọ xuất "
            "phát ở điểm 0 và mỗi bước nhảy tiến K điểm cho đến khi quay lại "
            "điểm 0 lần đầu tiên. Tính số bước nhảy chú bọ đã thực hiện và "
            "tổng số vòng tròn đầy đủ chú đã đi qua."
        ),
        "inputDesc": "Gồm hai dòng lần lượt ghi hai số nguyên dương N và K.",
        "outputDesc": (
            "In ra hai số nguyên dương trên cùng một dòng, cách nhau một "
            "khoảng trắng: số bước nhảy đã thực hiện và số vòng tròn đầy đủ "
            "đã đi qua."
        ),
        "constraints": "1 <= N, K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, K <= 10^4.",
            "Subtest 2 (60%): 1 <= N, K <= 10^12.",
        ],
        "examples": [
            {
                "input": "6\n4",
                "explanation": (
                    "Chú bọ nhảy lần lượt từ điểm 0 đến 4, từ 4 qua 0 đến 2, rồi từ 2 về lại 0 sau 3 bước nhảy. "
                    "Tổng quãng đường chú di chuyển là 3 * 4 = 12 điểm, đúng bằng 12 / 6 = 2 vòng tròn đầy đủ. "
                    "Vì thế chương trình in 3 2."
                ),
            },
            {
                "input": "10\n15",
                "explanation": (
                    "Bước nhảy thứ nhất đưa chú bọ đi 15 điểm đến vị trí 5, bước nhảy thứ hai thêm 15 điểm đưa chú về lại vị trí 0. "
                    "Tổng cộng chú nhảy 2 bước và đi được 30 điểm tương ứng 30 / 10 = 3 vòng tròn đầy đủ. "
                    "Do đó hai số cần in là 2 và 3."
                ),
            },
        ],
        "solution": (
            "# Tìm ƯCLN(N, K) rồi tính số bước nhảy = N // ƯCLN và số vòng = K // ƯCLN\n"
            "n = int(input())\n"
            "k = int(input())\n"
            "cap = [n, k]\n"
            "while cap[1] != 0:\n"
            "    du = cap[0] % cap[1]\n"
            "    cap[0] = cap[1]\n"
            "    cap[1] = du\n"
            "ucln = cap[0]\n"
            "so_buoc = n // ucln\n"
            "so_vong = k // ucln\n"
            "print(str(so_buoc) + \" \" + str(so_vong))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n1", 1),
            ("6\n4", 1),
            ("10\n15", 1),
            ("5\n10", 1),
            ("10\n5", 2),
            ("1000000000000\n1", 2),
            ("1000000000000\n750000000000", 2),
            ("999999999989\n1000000000000", 2),
            ("1000000000000\n1000000000000", 2),
            ("123456789000\n987654312000", 2),
        ],
    },
]
