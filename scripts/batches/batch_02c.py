# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 2 - Phần 3: 25 bài gốc (MP005..MP010, LH005..LH010, TU005..TU010, TT005..TT011).
"""

PROBLEMS = [
    # 1. MP005
    {
        "id": "MP005",
        "title": "Trò chơi bốc sỏi bên bờ biển",
        "filename": "BOCSOI.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật đẹp trời, An cùng nhóm bạn Trường Tiểu học Huỳnh Ngọc Huệ ra biển Mỹ Khê nhặt những viên sỏi tròn để chơi trò thử thách trí tuệ. "
            "Các bạn gom sỏi thành một đống lớn rồi thống nhất luật chơi qua từng lượt thật rõ ràng. "
            "Mỗi lượt, nếu đống sỏi có số viên lẻ thì An lấy ra một viên, còn nếu số viên đang chẵn thì An lấy đi đúng một nửa số sỏi hiện có. "
            "Cả nhóm tò mò muốn biết sau bao nhiêu lượt thì đống sỏi hết sạch."
        ),
        "requirement": (
            "Cho số nguyên dương N là số viên sỏi ban đầu trong đống. "
            "Mỗi lượt, nếu số sỏi hiện tại là số lẻ thì giảm đi 1 viên, nếu là số chẵn thì giảm đi một nửa. "
            "Hãy tính số lượt cần thiết để số sỏi trong đống giảm về đúng 0."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N là số viên sỏi ban đầu.",
        "outputDesc": "Một số nguyên dương duy nhất là tổng số lượt bốc để hết sạch sỏi.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Ban đầu có 6 viên là số chẵn nên lượt 1 lấy nửa đống còn 3 viên. "
                    "Lượt 2 vì 3 lẻ nên bốc 1 viên còn 2, lượt 3 lấy nửa còn 1, và lượt 4 bốc viên cuối cùng về 0. "
                    "Toàn bộ đống sỏi được bốc hết sau 4 lượt."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Số sỏi lần lượt thay đổi từ 15 xuống 14, rồi 7, 6, 3, 2, 1 và cuối cùng là 0. "
                    "Mỗi bước chuyển tương ứng với một lượt bốc theo đúng luật chẵn chia đôi, lẻ trừ một. "
                    "An cần thực hiện tất cả 7 lượt chơi."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "luot = 0\n"
            "while n > 0:\n"
            "    if n % 2 == 0:\n"
            "        n = n // 2\n"
            "    else:\n"
            "        n = n - 1\n"
            "    luot = luot + 1\n"
            "print(luot)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1", 1),
            ("6", 1),
            ("15", 1),
            ("64", 1),
            ("1000", 2),
            ("65535", 2),
            ("524288", 2),
            ("999999", 2),
            ("1000000", 2),
            ("789123", 2),
        ],
    },
    # 2. MP006
    {
        "id": "MP006",
        "title": "Đường chạy công viên ven sông",
        "filename": "DUACHAY.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Buổi sáng trong hội khỏe Phù Đổng phường Hải Châu, hai bạn Khang và Minh tập chạy trên đường chạy thẳng tắp dọc bờ tây sông Hàn. "
            "Để rèn luyện sức bền theo giáo án của thầy thể dục, Khang đứng tại vạch mốc X1 còn Minh xuất phát ở vạch mốc X2 nằm phía trước. "
            "Khi tiếng còi vang lên, cả hai cùng chạy thẳng về phía trước với vận tốc không đổi mỗi phút lần lượt là V1 và V2 mét. "
            "Thầy giáo muốn ghi lại tọa độ của từng bạn và khoảng cách giữa hai bạn sau đúng K phút."
        ),
        "requirement": (
            "Cho hai vị trí xuất phát X1, X2 (X1 < X2), vận tốc mỗi phút V1, V2 của hai bạn và thời gian chạy K phút. "
            "Hãy tính vị trí của bạn thứ nhất, vị trí của bạn thứ hai và khoảng cách giữa hai bạn sau K phút."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số tự nhiên X1 và X2 cách nhau bởi dấu cách. "
            "Dòng 2 chứa hai số nguyên dương V1 và V2 cách nhau bởi dấu cách. "
            "Dòng 3 chứa số nguyên dương K."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm 3 số tự nhiên cách nhau bởi dấu cách: "
            "vị trí bạn 1, vị trí bạn 2 và khoảng cách giữa hai bạn sau K phút."
        ),
        "constraints": "0 <= X1 < X2 <= 10^5; 1 <= V1, V2 <= 10^4; 1 <= K <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): X2 <= 1000; V1, V2, K <= 100.",
            "Subtest 2 (60%): 0 <= X1 < X2 <= 10^5; 1 <= V1, V2, K <= 10^4.",
        ],
        "examples": [
            {
                "input": "10 50\n12 8\n5",
                "explanation": (
                    "Sau 5 phút, bạn thứ nhất chạy thêm 60 mét nên ở vị trí 70, còn bạn thứ hai chạy thêm 40 mét nên ở vị trí 90. "
                    "Khoảng cách giữa vị trí 70 và 90 bằng 20 mét. "
                    "Ba giá trị cần tìm lần lượt là 70, 90 và 20."
                ),
            },
            {
                "input": "0 30\n15 5\n6",
                "explanation": (
                    "Sau 6 phút, bạn thứ nhất đi tới mốc 90 mét còn bạn thứ hai mới tới mốc 60 mét. "
                    "Lúc này bạn thứ nhất đã vượt lên phía trước và cách bạn thứ hai đúng 30 mét. "
                    "Ba số tương ứng là 90, 60 và 30."
                ),
            },
        ],
        "solution": (
            "dong1 = input().split()\n"
            "x1 = int(dong1[0])\n"
            "x2 = int(dong1[1])\n"
            "dong2 = input().split()\n"
            "v1 = int(dong2[0])\n"
            "v2 = int(dong2[1])\n"
            "k = int(input())\n"
            "vt1 = x1 + v1 * k\n"
            "vt2 = x2 + v2 * k\n"
            "kc = abs(vt1 - vt2)\n"
            "print(vt1, vt2, kc)"
        ),
        "starterCode": (
            "dong1 = input().split()\n"
            "x1 = int(dong1[0])\n"
            "x2 = int(dong1[1])\n"
            "dong2 = input().split()\n"
            "v1 = int(dong2[0])\n"
            "v2 = int(dong2[1])\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 50\n12 8\n5", 1),
            ("0 30\n15 5\n6", 1),
            ("20 60\n10 6\n10", 1),
            ("5 10\n4 4\n25", 1),
            ("0 100000\n10000 1\n10000", 2),
            ("1500 8500\n120 50\n100", 2),
            ("99999 100000\n1 10000\n10000", 2),
            ("450 2450\n300 100\n10", 2),
            ("12345 67890\n4321 1234\n567", 2),
            ("0 1\n2 1\n1", 2),
        ],
    },
    # 3. MP007
    {
        "id": "MP007",
        "title": "Vòng tròn truyền cờ sân trường",
        "filename": "VONGTRON.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Giờ sinh hoạt dưới cờ tại Trường Tiểu học Huỳnh Ngọc Huệ thật náo nhiệt khi cô tổng phụ trách tổ chức trò chơi vòng tròn truyền cờ cho N học sinh. "
            "Các bạn đeo thẻ số từ 1 đến N theo chiều kim đồng hồ quanh sân trường. "
            "Bắt đầu từ bạn số 1, cả vòng đếm từ 1 đến K; bạn trúng số K sẽ bước ra ngoài cổ vũ. "
            "Lượt mới lại đếm từ 1 bắt đầu ở bạn ngay sau người vừa rời vòng cho tới khi chỉ còn một người."
        ),
        "requirement": (
            "Cho số học sinh N đứng thành vòng tròn từ 1 đến N và bước đếm K. "
            "Mỗi lượt đếm từ 1 đến K theo chiều kim đồng hồ rồi loại bạn thứ K khỏi vòng, tiếp tục từ bạn kế tiếp. "
            "Hãy tìm số thứ tự của bạn ở lại cuối cùng trong vòng tròn."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương là số thứ tự của bạn còn lại cuối cùng.",
        "constraints": "1 <= N <= 200; 1 <= K <= 200.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20; 1 <= K <= 20.",
            "Subtest 2 (60%): 1 <= N <= 200; 1 <= K <= 200.",
        ],
        "examples": [
            {
                "input": "5 2",
                "explanation": (
                    "Với vòng gồm 5 bạn và đếm cách 2, thứ tự các bạn lần lượt rời vòng là 2, 4, 1 và 5. "
                    "Sau bốn lần loại, trong vòng chỉ còn lại đúng một người duy nhất mang thẻ số 3. "
                    "Vì thế bạn số 3 là người thắng cuộc."
                ),
            },
            {
                "input": "7 3",
                "explanation": (
                    "Khi có 7 bạn và đếm đến 3 mỗi lượt, các bạn bị loại theo trình tự là 3, 6, 2, 7, 5 và 1. "
                    "Đến lượt cuối chỉ còn lại bạn mang số thứ tự 4 đứng trên sân. "
                    "Bạn số 4 chính là người ở lại sau cùng."
                ),
            },
        ],
        "solution": (
            "parts = input().split()\n"
            "n = int(parts[0])\n"
            "k = int(parts[1])\n"
            "vong = []\n"
            "for i in range(1, n + 1):\n"
            "    vong.append(i)\n"
            "vt = 0\n"
            "while len(vong) > 1:\n"
            "    vt = (vt + k - 1) % len(vong)\n"
            "    vong.pop(vt)\n"
            "print(vong[0])"
        ),
        "starterCode": (
            "parts = input().split()\n"
            "n = int(parts[0])\n"
            "k = int(parts[1])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 2", 1),
            ("7 3", 1),
            ("1 5", 1),
            ("10 1", 1),
            ("50 7", 2),
            ("100 3", 2),
            ("128 2", 2),
            ("200 1", 2),
            ("200 200", 2),
            ("173 19", 2),
        ],
    },
    # 4. MP008
    {
        "id": "MP008",
        "title": "Hành trình robot trở về trạm",
        "filename": "ROBOTLENH.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tại phòng STEM Cung Thiếu nhi Đà Nẵng, đội tuyển nhí thử nghiệm một chú robot tự hành trên sàn kẻ ô vuông rộng lớn. "
            "Robot khởi hành ngay tại trạm sạc ở tọa độ gốc và nhận một dãy tín hiệu viết bằng bốn chữ cái in hoa. "
            "Ký tự U đi lên một bước, D đi xuống một bước, L rẽ trái một bước và R rẽ phải một bước. "
            "Cả đội cần kiểm tra xem khi thực hiện hết chuỗi lệnh, robot có quay lại đúng trạm sạc ban đầu hay không."
        ),
        "requirement": (
            "Cho chuỗi lệnh S chỉ gồm các ký tự U, D, L, R mô tả từng bước đi độ dài 1 của robot xuất phát từ vị trí (0, 0). "
            "Hãy in QUAY VE nếu sau khi thực hiện hết chuỗi lệnh robot quay lại đúng vị trí (0, 0), ngược lại in KHONG VE."
        ),
        "inputDesc": "Một dòng duy nhất chứa chuỗi ký tự S gồm các chữ cái U, D, L, R không có dấu cách.",
        "outputDesc": "In ra QUAY VE nếu robot quay về đúng điểm xuất phát, ngược lại in KHONG VE.",
        "constraints": "1 <= độ dài chuỗi S <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): Độ dài chuỗi S không vượt quá 100.",
            "Subtest 2 (60%): Độ dài chuỗi S không vượt quá 10^5.",
        ],
        "examples": [
            {
                "input": "UURDDL",
                "explanation": (
                    "Robot đi lên 2 bước, sang phải 1 bước, đi xuống 2 bước rồi sang trái 1 bước. "
                    "Tọa độ cuối cùng của robot sau 6 bước là (0, 0), trùng khớp hoàn toàn với trạm sạc ban đầu. "
                    "Bởi vậy chương trình thông báo QUAY VE."
                ),
            },
            {
                "input": "URRDL",
                "explanation": (
                    "Chuỗi lệnh đưa robot đi lên 1 bước, xuống 1 bước, sang phải 2 bước và chỉ sang trái 1 bước. "
                    "Sau khi dừng lại, robot nằm ở tọa độ (1, 0) chứ không phải gốc (0, 0). "
                    "Trường hợp này phải in ra KHONG VE."
                ),
            },
        ],
        "solution": (
            "s = input().strip()\n"
            "x = 0\n"
            "y = 0\n"
            "for ch in s:\n"
            "    if ch == 'U':\n"
            "        y = y + 1\n"
            "    elif ch == 'D':\n"
            "        y = y - 1\n"
            "    elif ch == 'L':\n"
            "        x = x - 1\n"
            "    elif ch == 'R':\n"
            "        x = x + 1\n"
            "if x == 0 and y == 0:\n"
            "    print('QUAY VE')\n"
            "else:\n"
            "    print('KHONG VE')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("UURDDL", 1),
            ("URRDL", 1),
            ("U", 1),
            ("UDLRUDLR", 1),
            ("U" * 25000 + "R" * 25000 + "D" * 25000 + "L" * 25000, 2),
            ("UD" * 40000 + "L", 2),
            ("LRLRUDUD" * 5000, 2),
            ("R" * 50000 + "L" * 49999, 2),
            ("U" * 30000 + "D" * 30000 + "L" * 10000 + "R" * 10000, 2),
            ("ULDR" * 25000, 2),
        ],
    },
    # 5. MP009
    {
        "id": "MP009",
        "title": "Chiến dịch trồng cây xanh Sơn Trà",
        "filename": "TRONGCAY.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hưởng ứng phong trào phủ xanh sườn đồi bán đảo Sơn Trà, Liên đội Trường Tiểu học Huỳnh Ngọc Huệ phát động chiến dịch trồng cây non dài ngày cho toàn thể học sinh và phụ huynh. "
            "Ngày đầu tiên ra quân, mọi người trồng được đúng A cây xanh tươi tốt. "
            "Nhờ ngày càng quen tay và có thêm nhiều lớp tham gia, mỗi ngày tiếp theo cả trường đều trồng được nhiều hơn ngày liền trước đúng D cây. "
            "Ban tổ chức đặt chỉ tiêu phải trồng đủ ít nhất M cây xanh và muốn tính trước số ngày tối thiểu để hoàn thành."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, D và M. "
            "Ngày thứ nhất trồng A cây, mỗi ngày sau trồng nhiều hơn ngày trước D cây. "
            "Hãy tìm số ngày ít nhất để tổng số cây trồng được đạt từ M cây trở lên."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số nguyên dương A, D và M cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương là số ngày ít nhất cần để trồng đủ ít nhất M cây.",
        "constraints": "1 <= A, D <= 10^5; 1 <= M <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M <= 10^6.",
            "Subtest 2 (60%): 1 <= M <= 10^14.",
        ],
        "examples": [
            {
                "input": "3 2 15",
                "explanation": (
                    "Ngày 1 trồng được 3 cây, ngày 2 trồng 5 cây nên tổng đạt 8 cây, và ngày 3 trồng thêm 7 cây nâng tổng lên đúng 15 cây. "
                    "Sau 3 ngày tổng số cây đã chạm mốc mục tiêu 15 cây. "
                    "Số ngày ít nhất cần thiết là 3."
                ),
            },
            {
                "input": "5 4 40",
                "explanation": (
                    "Số cây trồng trong bốn ngày đầu lần lượt là 5, 9, 13 và 17 cây. "
                    "Sau 3 ngày tổng mới có 27 cây chưa đủ 40, đến hết ngày thứ 4 tổng đạt 44 cây vượt mục tiêu. "
                    "Do đó chiến dịch cần ít nhất 4 ngày."
                ),
            },
        ],
        "solution": (
            "parts = input().split()\n"
            "a = int(parts[0])\n"
            "d = int(parts[1])\n"
            "m = int(parts[2])\n"
            "trai = 1\n"
            "phai = m\n"
            "kq = m\n"
            "while trai <= phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    tong = giua * (2 * a + (giua - 1) * d) // 2\n"
            "    if tong >= m:\n"
            "        kq = giua\n"
            "        phai = giua - 1\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "parts = input().split()\n"
            "a = int(parts[0])\n"
            "d = int(parts[1])\n"
            "m = int(parts[2])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 2 15", 1),
            ("5 4 40", 1),
            ("10 5 7", 1),
            ("1 1 5050", 1),
            ("1 1 100000000000000", 2),
            ("100 50 1000000000000", 2),
            ("100000 100000 100000000000000", 2),
            ("7 3 9876543210123", 2),
            ("500 1 10000000000", 2),
            ("1 100000 100000000000000", 2),
        ],
    },
    # 6. MP010
    {
        "id": "MP010",
        "title": "Hộp xếp bi tháp lẻ",
        "filename": "XEPBI.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Tại góc trò chơi dân gian Trường Tiểu học Huỳnh Ngọc Huệ, bé Huy mang đến chiếc khung gỗ để trưng bày bộ sưu tập bi ve đủ màu sắc. "
            "Huy xếp các viên bi thành từng tầng từ trên xuống dưới theo quy luật rất đẹp: tầng đầu có 1 viên, tầng hai có 3 viên, tầng ba có 5 viên, cứ mỗi tầng sau nhiều hơn tầng trên 2 viên. "
            "Với tổng cộng N viên bi, Huy muốn biết xếp được tối đa bao nhiêu tầng đầy đủ và dư bao nhiêu viên."
        ),
        "requirement": (
            "Cho tổng số viên bi N. Các tầng bi được xếp từ tầng 1 trở đi với tầng thứ k cần đúng 2k - 1 viên bi. "
            "Hãy tính số tầng đầy đủ tối đa có thể xếp được và số viên bi còn dư lại."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N là tổng số viên bi.",
        "outputDesc": (
            "Gồm 2 dòng: dòng 1 ghi số tầng đầy đủ nhiều nhất xếp được; "
            "dòng 2 ghi số viên bi còn dư sau khi xếp xong các tầng đầy đủ đó."
        ),
        "constraints": "1 <= N <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Ba tầng đầu tiên lần lượt cần 1, 3 và 5 viên bi, tổng cộng hết 9 viên. "
                    "Với 10 viên bi, Huy xếp trọn vẹn được 3 tầng và còn thừa 1 viên không đủ xếp tầng thứ 4 cần tới 7 viên. "
                    "Hai dòng đáp án lần lượt là 3 và 1."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Bốn tầng đầu tiêu tốn 1 + 3 + 5 + 7 = 16 viên bi, còn tầng thứ 5 đòi hỏi thêm 9 viên nữa. "
                    "Trong hộp chỉ còn lại 4 viên nên không thể hoàn thành tầng 5. "
                    "Do vậy xếp được 4 tầng đầy đủ và dư 4 viên bi."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "l = 1\n"
            "r = 10000000\n"
            "if n < r:\n"
            "    r = n\n"
            "tang = 0\n"
            "while l <= r:\n"
            "    mid = (l + r) // 2\n"
            "    if mid * mid <= n:\n"
            "        tang = mid\n"
            "        l = mid + 1\n"
            "    else:\n"
            "        r = mid - 1\n"
            "print(tang)\n"
            "print(n - tang * tang)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1", 1),
            ("10", 1),
            ("20", 1),
            ("1000000", 1),
            ("99999999999999", 2),
            ("100000000000000", 2),
            ("12345678901234", 2),
            ("25000000000001", 2),
            ("98765432109876", 2),
            ("1000000000000", 2),
        ],
    },
    # 7. LH005
    {
        "id": "LH005",
        "title": "Cắt mảnh bìa làm thẻ học tập",
        "filename": "CATBIA.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ thủ công buổi chiều tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, lớp 4B chuẩn bị làm bộ thẻ từ vựng tiếng Anh hình vuông để ôn bài theo nhóm. "
            "Cô giáo phát cho mỗi tổ một tấm bìa cứng hình chữ nhật nguyên vẹn có chiều dài A xăng-ti-mét và chiều rộng B xăng-ti-mét. "
            "Các bạn dùng thước kẻ cắt tấm bìa theo các đường thẳng song song với mép bìa thành nhiều thẻ hình vuông cạnh K xăng-ti-mét mà không được dán ghép phần thừa lại. "
            "Em hãy giúp cả tổ tính xem cắt được tối đa bao nhiêu chiếc thẻ vuông."
        ),
        "requirement": (
            "Cho kích thước tấm bìa hình chữ nhật A x B và độ dài cạnh hình vuông K. "
            "Hãy tính số lượng hình vuông kích thước K x K nhiều nhất có thể cắt ra từ tấm bìa mà không ghép mảnh."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số nguyên dương A, B và K cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là số hình vuông cạnh K cắt được nhiều nhất.",
        "constraints": "1 <= A, B, K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, K <= 100.",
            "Subtest 2 (60%): 1 <= A, B, K <= 10^5.",
        ],
        "examples": [
            {
                "input": "10 7 3",
                "explanation": (
                    "Dọc theo cạnh 10 xăng-ti-mét có thể chia trọn 3 đoạn dài 3 xăng-ti-mét, còn dọc theo cạnh 7 xăng-ti-mét chia được 2 đoạn. "
                    "Mỗi hàng có 3 thẻ và xếp được 2 hàng như vậy, phần mép thừa nhỏ hơn 3 xăng-ti-mét bỏ lại. "
                    "Tổ cắt được tối đa 6 thẻ hình vuông."
                ),
            },
            {
                "input": "15 12 4",
                "explanation": (
                    "Chiều dài 15 xăng-ti-mét đủ cắt 3 thẻ cạnh 4 xăng-ti-mét và dư 3 xăng-ti-mét. "
                    "Chiều rộng 12 xăng-ti-mét vừa khít 3 thẻ cạnh 4 xăng-ti-mét. "
                    "Nhân hai chiều lại ta thu được 9 chiếc thẻ vuông hoàn chỉnh."
                ),
            },
        ],
        "solution": (
            "parts = input().split()\n"
            "a = int(parts[0])\n"
            "b = int(parts[1])\n"
            "k = int(parts[2])\n"
            "so_hinh = (a // k) * (b // k)\n"
            "print(so_hinh)"
        ),
        "starterCode": (
            "parts = input().split()\n"
            "a = int(parts[0])\n"
            "b = int(parts[1])\n"
            "k = int(parts[2])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 7 3", 1),
            ("15 12 4", 1),
            ("5 8 10", 1),
            ("100 100 1", 1),
            ("100000 100000 1", 2),
            ("100000 100000 3", 2),
            ("99999 50000 25000", 2),
            ("12345 67890 123", 2),
            ("50000 49999 50000", 2),
            ("88888 77777 11111", 2),
        ],
    },
    # 8. LH006
    {
        "id": "LH006",
        "title": "Hai quân hậu trên bàn cờ lớn",
        "filename": "QUANHAU.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Câu lạc bộ cờ vua nhí phường Sơn Trà vừa nhận bộ bàn cờ kích thước mở rộng gồm N hàng và N cột để học sinh rèn tư duy không gian. "
            "Trong bài tập khởi động, thầy huấn luyện viên đặt hai quân hậu lên hai ô vuông phân biệt trên bàn cờ trống. "
            "Theo luật cờ vua, quân hậu có thể đi thẳng dọc theo cả hàng ngang, cột dọc hoặc bất kỳ đường chéo nào. "
            "Các bạn nhỏ hãy kiểm tra thật nhanh xem hai quân hậu có ăn nhau được hay không."
        ),
        "requirement": (
            "Cho kích thước bàn cờ vuông N x N và tọa độ (r1, c1), (r2, c2) của hai quân hậu ở hai ô phân biệt. "
            "In YES nếu hai quân hậu có thể ăn nhau trong một nước đi, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi hai số nguyên dương r1 và c1 là hàng và cột của quân hậu thứ nhất. "
            "Dòng 3 ghi hai số nguyên dương r2 và c2 là hàng và cột của quân hậu thứ hai."
        ),
        "outputDesc": "In YES nếu hai quân hậu ăn nhau được, ngược lại in NO.",
        "constraints": "2 <= N <= 10^4; 1 <= r1, c1, r2, c2 <= N; hai ô đặt quân hậu khác nhau.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 20.",
            "Subtest 2 (60%): 2 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "8\n2 3\n5 6",
                "explanation": (
                    "Quân hậu thứ nhất đứng ở hàng 2 cột 3, còn quân hậu thứ hai ở hàng 5 cột 6. "
                    "Khoảng cách theo hàng là 3 và khoảng cách theo cột cũng bằng 3 nên hai ô nằm trên cùng một đường chéo. "
                    "Hai quân hậu ăn nhau được nên đáp án là YES."
                ),
            },
            {
                "input": "8\n1 1\n3 4",
                "explanation": (
                    "Hai quân hậu ở ô (1, 1) và ô (3, 4) khác nhau cả hàng lẫn cột. "
                    "Độ lệch hàng bằng 2 khác với độ lệch cột bằng 3 nên chúng cũng không chung đường chéo. "
                    "Chúng không thể ăn nhau trong một nước đi nên in NO."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "d1 = input().split()\n"
            "r1 = int(d1[0])\n"
            "c1 = int(d1[1])\n"
            "d2 = input().split()\n"
            "r2 = int(d2[0])\n"
            "c2 = int(d2[1])\n"
            "if r1 == r2 or c1 == c2 or abs(r1 - r2) == abs(c1 - c2):\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "d1 = input().split()\n"
            "r1 = int(d1[0])\n"
            "c1 = int(d1[1])\n"
            "d2 = input().split()\n"
            "r2 = int(d2[0])\n"
            "c2 = int(d2[1])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("8\n2 3\n5 6", 1),
            ("8\n1 1\n3 4", 1),
            ("8\n4 2\n4 7", 1),
            ("10\n9 2\n3 8", 1),
            ("10000\n1 10000\n10000 1", 2),
            ("10000\n5000 1234\n9999 1234", 2),
            ("10000\n2500 3600\n2501 3602", 2),
            ("5000\n100 200\n4900 5000", 2),
            ("5000\n4000 3000\n2000 1000", 2),
            ("2\n1 1\n2 2", 2),
        ],
    },
    # 9. LH007
    {
        "id": "LH007",
        "title": "Diện tích phủ hai tấm bạt sân trường",
        "filename": "HOPCHUNHAT.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trước ngày hội đọc sách ngoài trời tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, thầy hiệu phó cho trải hai tấm bạt hình chữ nhật lớn lên nền sân gạch để học sinh ngồi đọc truyện. "
            "Sân trường được đánh tọa độ theo lưới ô vuông mét với mép các tấm bạt đặt song song hai trục tọa độ. "
            "Do vị trí chọn chỗ mát gần tán phượng, hai tấm bạt có thể đặt tách rời nhau hoặc chồng lấn lên nhau một phần. "
            "Nhà trường muốn biết tổng diện tích mặt sân thực sự được ít nhất một trong hai tấm bạt che phủ."
        ),
        "requirement": (
            "Cho hai hình chữ nhật trên mặt phẳng tọa độ có các cạnh song song với trục tọa độ, xác định bởi góc dưới trái và góc trên phải là (x1, y1, x2, y2) và (x3, y3, x4, y4). "
            "Hãy tính tổng diện tích phần hợp của hai hình chữ nhật đó."
        ),
        "inputDesc": (
            "Dòng 1 ghi bốn số tự nhiên x1, y1, x2, y2 của hình chữ nhật thứ nhất. "
            "Dòng 2 ghi bốn số tự nhiên x3, y3, x4, y4 của hình chữ nhật thứ hai."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là diện tích phần hợp của hai hình chữ nhật.",
        "constraints": "0 <= x1 < x2 <= 10^4; 0 <= y1 < y2 <= 10^4; 0 <= x3 < x4 <= 10^4; 0 <= y3 < y4 <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): Các tọa độ không vượt quá 100.",
            "Subtest 2 (60%): Các tọa độ không vượt quá 10^4.",
        ],
        "examples": [
            {
                "input": "0 0 6 4\n3 2 8 6",
                "explanation": (
                    "Tấm bạt thứ nhất có diện tích 6 x 4 = 24 và tấm bạt thứ hai có diện tích 5 x 4 = 20. "
                    "Phần hai tấm bạt đè lên nhau là hình chữ nhật từ (3, 2) tới (6, 4) có diện tích 3 x 2 = 6. "
                    "Lấy tổng 24 + 20 trừ phần đè 6 ta được diện tích che phủ là 38."
                ),
            },
            {
                "input": "1 1 4 5\n5 2 9 6",
                "explanation": (
                    "Hình thứ nhất rộng 3 cao 4 nên có diện tích 12, còn hình thứ hai rộng 4 cao 4 có diện tích 16. "
                    "Vì hoành độ hình một dừng ở 4 trong khi hình hai bắt đầu từ 5 nên chúng không hề chồng nhau. "
                    "Tổng diện tích che phủ bằng 12 + 16 = 28."
                ),
            },
        ],
        "solution": (
            "d1 = input().split()\n"
            "x1 = int(d1[0])\n"
            "y1 = int(d1[1])\n"
            "x2 = int(d1[2])\n"
            "y2 = int(d1[3])\n"
            "d2 = input().split()\n"
            "x3 = int(d2[0])\n"
            "y3 = int(d2[1])\n"
            "x4 = int(d2[2])\n"
            "y4 = int(d2[3])\n"
            "s1 = (x2 - x1) * (y2 - y1)\n"
            "s2 = (x4 - x3) * (y4 - y3)\n"
            "rong = min(x2, x4) - max(x1, x3)\n"
            "cao = min(y2, y4) - max(y1, y3)\n"
            "giao = 0\n"
            "if rong > 0 and cao > 0:\n"
            "    giao = rong * cao\n"
            "print(s1 + s2 - giao)"
        ),
        "starterCode": (
            "d1 = input().split()\n"
            "x1 = int(d1[0])\n"
            "y1 = int(d1[1])\n"
            "x2 = int(d1[2])\n"
            "y2 = int(d1[3])\n"
            "d2 = input().split()\n"
            "x3 = int(d2[0])\n"
            "y3 = int(d2[1])\n"
            "x4 = int(d2[2])\n"
            "y4 = int(d2[3])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("0 0 6 4\n3 2 8 6", 1),
            ("1 1 4 5\n5 2 9 6", 1),
            ("0 0 10 10\n2 2 5 5", 1),
            ("0 0 4 4\n4 0 8 4", 1),
            ("0 0 10000 10000\n0 0 10000 10000", 2),
            ("0 0 10000 5000\n5000 2500 10000 10000", 2),
            ("100 200 4500 3200\n2000 1500 8000 7500", 2),
            ("0 0 9999 1\n0 1 9999 2", 2),
            ("500 500 9500 9500\n1000 1000 9000 9000", 2),
            ("123 456 7890 6543\n3210 2345 9876 8765", 2),
        ],
    },
    # 10. LH008
    {
        "id": "LH008",
        "title": "Tìm ghế ngồi trong hội trường lớn",
        "filename": "VITRIBANG.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Hội trường mới của Nhà Văn hóa Thiếu nhi Đà Nẵng bố trí các dãy ghế ngay ngắn thành một bảng chữ nhật gồm M hàng và N cột. "
            "Ban tổ chức lễ trao giải Tin học trẻ đánh số liên tiếp từ 1 đến M nhân N lên từng chiếc ghế theo từng hàng ngang, từ trái sang phải rồi xuống hàng dưới. "
            "Khi cầm tấm vé mời ghi số ghế X, nhiều bạn nhỏ muốn xác định ngay ghế của mình thuộc hàng nào và cột nào để vào chỗ thật nhanh."
        ),
        "requirement": (
            "Cho bảng gồm M hàng và N cột được điền các số tự nhiên liên tiếp từ 1 đến M x N theo từng hàng từ trái sang phải. "
            "Cho số X, hãy tìm chỉ số hàng và chỉ số cột chứa số X (hàng và cột đều đánh số bắt đầu từ 1)."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "Dòng 2 ghi số nguyên dương X."
        ),
        "outputDesc": "Một dòng duy nhất gồm hai số nguyên dương cách nhau bởi dấu cách là chỉ số hàng và chỉ số cột của số X.",
        "constraints": "1 <= M, N <= 10^5; 1 <= X <= M * N.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 100.",
            "Subtest 2 (60%): 1 <= M, N <= 10^5.",
        ],
        "examples": [
            {
                "input": "3 4\n7",
                "explanation": (
                    "Hàng 1 chứa các số 1, 2, 3, 4 nên hàng 2 bắt đầu từ số 5 gồm 5, 6, 7, 8. "
                    "Số 7 đứng ở vị trí thứ ba trong hàng 2. "
                    "Như vậy tọa độ của số 7 là hàng 2 và cột 3."
                ),
            },
            {
                "input": "5 6\n18",
                "explanation": (
                    "Mỗi hàng của bảng có đúng 6 ô, nên ba hàng đầu tiên chứa trọn vẹn các số từ 1 đến 18. "
                    "Số 18 nằm ngay tại ô cuối cùng bên phải của hàng thứ 3. "
                    "Ta tìm được vị trí của nó là hàng 3, cột 6."
                ),
            },
        ],
        "solution": (
            "parts = input().split()\n"
            "m = int(parts[0])\n"
            "n = int(parts[1])\n"
            "x = int(input())\n"
            "hang = (x - 1) // n + 1\n"
            "cot = (x - 1) % n + 1\n"
            "print(hang, cot)"
        ),
        "starterCode": (
            "parts = input().split()\n"
            "m = int(parts[0])\n"
            "n = int(parts[1])\n"
            "x = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4\n7", 1),
            ("5 6\n18", 1),
            ("1 1\n1", 1),
            ("10 10\n100", 1),
            ("100000 100000\n10000000000", 2),
            ("100000 100000\n100001", 2),
            ("100000 1\n54321", 2),
            ("1 100000\n98765", 2),
            ("12345 67890\n500000000", 2),
            ("50000 20000\n1000000000", 2),
        ],
    },
    # 11. LH009
    {
        "id": "LH009",
        "title": "Ô đen trên khung viền bàn cờ",
        "filename": "VIENBANCO.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trang trí sân khấu ngày hội Toán tuổi thơ phường Ngũ Hành Sơn, nhóm mỹ thuật Trường Tiểu học Huỳnh Ngọc Huệ dựng một tấm phông nền dạng lưới gồm M hàng và N cột. "
            "Các ô vuông được sơn xen kẽ hai màu Đen và Trắng như bàn cờ vua, với ô góc trên bên trái màu Đen và hai ô kề cạnh luôn khác màu. "
            "Để gắn đèn nháy quanh mép khung, thầy phụ trách cần đếm chính xác số ô màu Đen nằm trên bốn cạnh viền ngoài cùng."
        ),
        "requirement": (
            "Cho kích thước lưới ô vuông M hàng và N cột (M, N >= 2) được tô màu Đen Trắng xen kẽ như bàn cờ vua với ô (1, 1) màu Đen. "
            "Hãy đếm số lượng ô màu Đen nằm trên bốn cạnh viền ngoài cùng của bảng."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương M và N cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là số ô màu Đen nằm trên đường viền ngoài cùng.",
        "constraints": "2 <= M, N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 500.",
            "Subtest 2 (60%): 2 <= M, N <= 10^9.",
        ],
        "examples": [
            {
                "input": "3 3",
                "explanation": (
                    "Bảng 3 x 3 có 8 ô nằm dọc theo viền ngoài và 1 ô duy nhất ở chính giữa là (2, 2). "
                    "Bốn ô góc (1, 1), (1, 3), (3, 1), (3, 3) đều mang màu Đen, còn bốn ô cạnh giữa mang màu Trắng. "
                    "Số ô màu Đen trên đường viền bằng 4."
                ),
            },
            {
                "input": "4 5",
                "explanation": (
                    "Toàn bộ bảng 4 x 5 gồm 20 ô vuông, trong đó có 10 ô màu Đen và 10 ô màu Trắng. "
                    "Phần ruột bên trong có kích thước 2 x 3 gồm 6 ô chứa 3 ô màu Đen. "
                    "Trừ phần ruột đi, trên bốn cạnh viền ngoài cùng còn lại đúng 7 ô màu Đen."
                ),
            },
        ],
        "solution": (
            "parts = input().split()\n"
            "m = int(parts[0])\n"
            "n = int(parts[1])\n"
            "tong_den = (m * n + 1) // 2\n"
            "ruot_den = ((m - 2) * (n - 2) + 1) // 2\n"
            "vien_den = tong_den - ruot_den\n"
            "print(vien_den)"
        ),
        "starterCode": (
            "parts = input().split()\n"
            "m = int(parts[0])\n"
            "n = int(parts[1])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 2", 1),
            ("3 3", 1),
            ("4 5", 1),
            ("2 500", 1),
            ("1000000000 1000000000", 2),
            ("999999999 999999999", 2),
            ("1000000000 999999999", 2),
            ("2 1000000000", 2),
            ("123456789 987654321", 2),
            ("500000001 300000000", 2),
        ],
    },
    # 12. LH010
    {
        "id": "LH010",
        "title": "Đếm hình vuông trên lưới lớn",
        "filename": "DEMHINHVUONG.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi sinh hoạt câu lạc bộ Toán học Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, cô giáo đưa ra một lưới vuông gồm N hàng và N cột các ô nhỏ bằng nhau. "
            "Không chỉ đếm các ô đơn vị cỡ 1 x 1, cô đố cả lớp đếm tất cả hình vuông cỡ 2 x 2, 3 x 3 cho đến hình vuông lớn nhất cỡ N x N tạo bởi các đường kẻ. "
            "Do tổng số hình vuông rất lớn, cô yêu cầu chỉ lấy phần dư khi chia cho 1000000007."
        ),
        "requirement": (
            "Cho số nguyên dương N là cạnh của lưới ô vuông N x N. "
            "Hãy tính tổng số hình vuông mọi kích thước 1 x 1, 2 x 2, ..., N x N nằm trong lưới theo các đường kẻ, lấy phần dư khi chia cho 1000000007."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "Một số tự nhiên duy nhất là tổng số hình vuông sau khi chia lấy dư cho 1000000007.",
        "constraints": "1 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "2",
                "explanation": (
                    "Lưới 2 x 2 gồm 4 hình vuông nhỏ cỡ 1 x 1 và thêm 1 hình vuông lớn cỡ 2 x 2 bao quanh toàn bộ lưới. "
                    "Cộng tất cả lại ta đếm được 5 hình vuông. "
                    "Phần dư của 5 khi chia cho 1000000007 vẫn là 5."
                ),
            },
            {
                "input": "3",
                "explanation": (
                    "Trên lưới 3 x 3 có 9 hình vuông cỡ 1 x 1, 4 hình vuông cỡ 2 x 2 và 1 hình vuông cỡ 3 x 3. "
                    "Tổng số hình vuông mọi kích thước là 9 + 4 + 1 = 14. "
                    "Số cần in ra là 14."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "mod = 1000000007\n"
            "tong = (n * (n + 1) * (2 * n + 1) // 6) % mod\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("3", 1),
            ("1000", 1),
            ("10000", 2),
            ("100000", 2),
            ("1000000", 2),
            ("123456789", 2),
            ("999999999", 2),
            ("1000000000", 2),
        ],
    },
    # 13. TU005
    {
        "id": "TU005",
        "title": "Chọn đồ chơi tiết kiệm nhất",
        "filename": "DOCHOI.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối năm học, lớp 4A Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê tổ chức trò chơi bốc thăm trúng thưởng vui vẻ cho các bạn đạt danh hiệu học sinh tiêu biểu. "
            "Cô chủ nhiệm ghé một cửa hàng gần chợ Hàn có bày bán N món đồ chơi giáo dục với mức giá niêm yết rõ ràng cho từng món. "
            "Lớp cần chọn mua đúng K món đồ chơi khác nhau làm phần thưởng sao cho quỹ lớp bỏ ra số tiền ít nhất có thể. "
            "Em hãy giúp cô tính nhanh tổng số tiền tối thiểu cần chi trả."
        ),
        "requirement": (
            "Cho danh sách giá tiền của N món đồ chơi và số lượng K món cần mua. "
            "Hãy chọn đúng K món đồ chơi khác nhau sao cho tổng giá tiền là nhỏ nhất và in ra tổng tiền đó."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số nguyên dương là giá tiền của từng món đồ chơi."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là tổng số tiền ít nhất để mua đủ K món.",
        "constraints": "1 <= K <= N <= 10^4; giá mỗi món từ 1 đến 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 50.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "5 3\n25 10 40 15 30",
                "explanation": (
                    "Trong 5 món có giá 25, 10, 40, 15 và 30, ba món rẻ nhất lần lượt là 10, 15 và 25. "
                    "Tổng giá tiền của ba món này bằng 10 + 15 + 25 = 50. "
                    "Mọi cách chọn 3 món khác đều tốn nhiều hơn 50."
                ),
            },
            {
                "input": "4 2\n18 7 12 9",
                "explanation": (
                    "Để mua đúng 2 món tốn ít tiền nhất, cô giáo chọn hai món có giá 7 và 9. "
                    "Số tiền phải trả là 7 + 9 = 16. "
                    "Đây là mức chi thấp nhất có thể."
                ),
            },
        ],
        "solution": (
            "dong1 = input().split()\n"
            "n = int(dong1[0])\n"
            "k = int(dong1[1])\n"
            "gia = []\n"
            "for s in input().split():\n"
            "    gia.append(int(s))\n"
            "gia.sort()\n"
            "tong = 0\n"
            "for i in range(k):\n"
            "    tong = tong + gia[i]\n"
            "print(tong)"
        ),
        "starterCode": (
            "dong1 = input().split()\n"
            "n = int(dong1[0])\n"
            "k = int(dong1[1])\n"
            "gia = []\n"
            "for s in input().split():\n"
            "    gia.append(int(s))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 3\n25 10 40 15 30", 1),
            ("4 2\n18 7 12 9", 1),
            ("1 1\n500", 1),
            ("6 6\n5 4 3 2 1 6", 1),
            ("10 1\n99 88 77 66 55 44 33 22 11 100", 2),
            ("100 50\n" + " ".join(str((i * 37) % 1000 + 1) for i in range(1, 101)), 2),
            ("500 200\n" + " ".join(str((i * 17) % 5000 + 10) for i in range(1, 501)), 2),
            ("1000 1000\n" + " ".join(str(1000000) for _ in range(1000)), 2),
            ("2000 500\n" + " ".join(str((i * 97) % 10000 + 1) for i in range(1, 2001)), 2),
            ("10000 3000\n" + " ".join(str((i * 131) % 50000 + 1) for i in range(1, 10001)), 2),
        ],
    },
    # 14. TU006
    {
        "id": "TU006",
        "title": "Mua nhiều quà nhất trong ngân sách",
        "filename": "MUAQUA.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhân dịp Tết Trung thu, chi đội Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê gom được một khoản tiền quỹ B đồng để mua quà gửi tặng các em nhỏ ở mái ấm tình thương. "
            "Gian hàng lưu niệm bày sẵn N món quà khác nhau gồm đèn ông sao, hộp bút màu, truyện tranh và gấu bông, mỗi món có một giá bán cố định và chỉ có đúng một chiếc. "
            "Các bạn muốn mang về thật nhiều món quà nhất có thể để em nhỏ nào cũng có phần, miễn là tổng tiền không vượt quá B đồng."
        ),
        "requirement": (
            "Cho N món quà có giá bán cho trước và tổng ngân sách B đồng. "
            "Mỗi món quà chỉ được mua tối đa một lần. "
            "Hãy tìm số lượng món quà nhiều nhất có thể mua mà tổng tiền không vượt quá B."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và B cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số nguyên dương là giá bán của từng món quà."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là số món quà nhiều nhất mua được.",
        "constraints": "1 <= N <= 10^4; 1 <= B <= 10^9; giá mỗi món từ 1 đến 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; B <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^4; B <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 50\n30 10 25 15 20",
                "explanation": (
                    "Nếu chọn lần lượt các món giá thấp nhất là 10, 15 và 20 thì tổng tiền hết 45 đồng, vẫn nằm trong ngân sách 50 đồng. "
                    "Món rẻ tiếp theo có giá 25 sẽ đẩy tổng lên 70 vượt quá 50 nên không thể mua thêm. "
                    "Như vậy mua được nhiều nhất 3 món quà."
                ),
            },
            {
                "input": "4 100\n20 35 15 25",
                "explanation": (
                    "Tổng giá tiền của cả 4 món là 15 + 20 + 25 + 35 = 95 đồng. "
                    "Khoản tiền này nhỏ hơn ngân sách 100 đồng nên chi đội mua trọn vẹn được hết gian hàng. "
                    "Số lượng quà tối đa là 4 món."
                ),
            },
        ],
        "solution": (
            "dong1 = input().split()\n"
            "n = int(dong1[0])\n"
            "b = int(dong1[1])\n"
            "gia = []\n"
            "for s in input().split():\n"
            "    gia.append(int(s))\n"
            "gia.sort()\n"
            "tong = 0\n"
            "dem = 0\n"
            "for x in gia:\n"
            "    if tong + x <= b:\n"
            "        tong = tong + x\n"
            "        dem = dem + 1\n"
            "    else:\n"
            "        break\n"
            "print(dem)"
        ),
        "starterCode": (
            "dong1 = input().split()\n"
            "n = int(dong1[0])\n"
            "b = int(dong1[1])\n"
            "gia = []\n"
            "for s in input().split():\n"
            "    gia.append(int(s))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 50\n30 10 25 15 20", 1),
            ("4 100\n20 35 15 25", 1),
            ("3 5\n10 20 30", 1),
            ("1 15\n15", 1),
            ("10 100\n10 20 30 40 50 60 70 80 90 100", 2),
            ("100 5000\n" + " ".join(str((i * 29) % 300 + 5) for i in range(1, 101)), 2),
            ("500 100000\n" + " ".join(str((i * 53) % 1000 + 1) for i in range(1, 501)), 2),
            ("2000 1000000000\n" + " ".join(str(100000) for _ in range(2000)), 2),
            ("5000 250000\n" + " ".join(str((i * 41) % 2000 + 1) for i in range(1, 5001)), 2),
            ("10000 5000000\n" + " ".join(str((i * 73) % 5000 + 1) for i in range(1, 10001)), 2),
        ],
    },
    # 15. TU007
    {
        "id": "TU007",
        "title": "Xếp hàng mua sách giảm thời gian chờ",
        "filename": "CHOMUASACH.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu năm học mới, hiệu sách gần Thư viện Khoa học Tổng hợp Đà Nẵng đón N học sinh tiểu học cùng đến quầy thanh toán sách vở. "
            "Vì mỗi bạn mua số lượng khác nhau nên thời gian cô thu ngân phục vụ từng bạn cũng riêng biệt, bạn thứ i cần t_i giây. "
            "Trong lúc xếp hàng, mỗi bạn phải chờ hết tổng thời gian phục vụ của tất cả người đứng trước mình. "
            "Cô thu ngân muốn sắp xếp lại thứ tự sao cho tổng thời gian chờ đợi của cả N bạn nhỏ nhất."
        ),
        "requirement": (
            "Cho N học sinh cùng thời gian phục vụ t_1, t_2, ..., t_N (giây) của từng bạn. "
            "Thời gian chờ của một bạn bằng tổng thời gian phục vụ của các bạn đứng trước mình trong hàng (bạn đứng đầu chờ 0 giây). "
            "Hãy tìm tổng thời gian chờ đợi nhỏ nhất có thể của tất cả N bạn khi sắp xếp thứ tự hợp lý."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N là số học sinh. "
            "Dòng 2 ghi N số nguyên dương t_1, t_2, ..., t_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là tổng thời gian chờ đợi nhỏ nhất (tính bằng giây).",
        "constraints": "1 <= N <= 10^4; 1 <= t_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 1 <= t_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= t_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "3\n5 2 3",
                "explanation": (
                    "Nếu xếp thứ tự phục vụ là 2 giây, 3 giây rồi 5 giây thì bạn đầu chờ 0 giây, bạn thứ hai chờ 2 giây và bạn cuối chờ 2 + 3 = 5 giây. "
                    "Tổng thời gian chờ đợi của cả ba bạn bằng 0 + 2 + 5 = 7 giây. "
                    "Mọi cách xếp hàng khác đều tạo tổng thời gian chờ lớn hơn."
                ),
            },
            {
                "input": "4\n10 4 6 2",
                "explanation": (
                    "Sắp xếp bốn bạn theo thời gian tăng dần 2, 4, 6 và 10 giây sẽ cho thời gian chờ lần lượt là 0, 2, 6 và 12 giây. "
                    "Cộng bốn khoảng chờ này lại ta thu được 20 giây. "
                    "Đây là tổng thời gian chờ đợi nhỏ nhất có thể."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "tg = []\n"
            "for s in input().split():\n"
            "    tg.append(int(s))\n"
            "tg.sort()\n"
            "da_cho = 0\n"
            "tong_cho = 0\n"
            "for x in tg:\n"
            "    tong_cho = tong_cho + da_cho\n"
            "    da_cho = da_cho + x\n"
            "print(tong_cho)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "tg = []\n"
            "for s in input().split():\n"
            "    tg.append(int(s))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3\n5 2 3", 1),
            ("4\n10 4 6 2", 1),
            ("1\n100", 1),
            ("5\n4 4 4 4 4", 1),
            ("10\n10 9 8 7 6 5 4 3 2 1", 2),
            ("100\n" + " ".join(str((i * 19) % 500 + 1) for i in range(1, 101)), 2),
            ("500\n" + " ".join(str((i * 31) % 2000 + 1) for i in range(1, 501)), 2),
            ("1000\n" + " ".join(str(100000) for _ in range(1000)), 2),
            ("3000\n" + " ".join(str((i * 67) % 10000 + 1) for i in range(1, 3001)), 2),
            ("10000\n" + " ".join(str((i * 89) % 50000 + 1) for i in range(1, 10001)), 2),
        ],
    },
    # 16. TU008
    {
        "id": "TU008",
        "title": "Xếp tháp gạch bền vững",
        "filename": "CHONGGACH.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong hội thi sáng tạo kỹ thuật học sinh tiểu học phường Cẩm Lệ, đội bạn Bảo nhận N viên gạch mô hình xốp cứng để dựng một chồng gạch thẳng đứng cao nhất có thể. "
            "Mỗi viên gạch thứ i ghi chỉ số chịu lực s_i, nghĩa là phía trên nó chỉ được đặt tối đa s_i viên gạch khác. "
            "Viên gạch ở đỉnh cao nhất tất nhiên không phải đỡ viên nào phía trên. "
            "Bảo muốn biết chồng gạch dựng được cao tối đa bao nhiêu viên và còn dư mấy viên."
        ),
        "requirement": (
            "Cho N viên gạch với độ cứng s_1, s_2, ..., s_N (mỗi viên chịu được tối đa s_i viên đặt phía trên nó). "
            "Hãy tìm chiều cao lớn nhất của một chồng gạch hợp lệ dựng từ các viên gạch đã cho và số viên gạch còn dư không dùng đến."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N là số viên gạch. "
            "Dòng 2 ghi N số tự nhiên s_1, s_2, ..., s_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một dòng duy nhất gồm hai số tự nhiên cách nhau bởi dấu cách: chiều cao tối đa của chồng gạch và số viên gạch còn dư.",
        "constraints": "1 <= N <= 10^4; 0 <= s_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "5\n0 0 1 2 2",
                "explanation": (
                    "Có thể đặt viên độ cứng 0 trên cùng, dưới nó là viên độ cứng 1 và dưới cùng là viên độ cứng 2 để đạt chiều cao 3. "
                    "Không có viên nào có độ cứng từ 3 trở lên nên không thể xếp cao hơn 3 viên. "
                    "Chồng gạch cao nhất là 3 viên và dư 2 viên."
                ),
            },
            {
                "input": "6\n3 1 1 0 5 2",
                "explanation": (
                    "Xếp từ đỉnh xuống đáy các viên có độ cứng lần lượt là 0, 1, 2, 3 và 5 sẽ tạo thành tháp cao 5 viên hoàn toàn vững chắc. "
                    "Viên có độ cứng 1 còn lại không thể đặt ở đáy vì đáy cần chịu tới 5 viên phía trên. "
                    "Vì thế chiều cao lớn nhất bằng 5 và còn dư 1 viên."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "gach = []\n"
            "for s in input().split():\n"
            "    gach.append(int(s))\n"
            "gach.sort()\n"
            "cao = 0\n"
            "for x in gach:\n"
            "    if x >= cao:\n"
            "        cao = cao + 1\n"
            "du = n - cao\n"
            "print(cao, du)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "gach = []\n"
            "for s in input().split():\n"
            "    gach.append(int(s))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n0 0 1 2 2", 1),
            ("6\n3 1 1 0 5 2", 1),
            ("4\n0 0 0 0", 1),
            ("1\n0", 1),
            ("10\n9 8 7 6 5 4 3 2 1 0", 2),
            ("100\n" + " ".join(str(i % 25) for i in range(100)), 2),
            ("500\n" + " ".join(str((i * 13) % 300) for i in range(500)), 2),
            ("2000\n" + " ".join(str(500) for _ in range(2000)), 2),
            ("5000\n" + " ".join(str(i) for i in range(5000)), 2),
            ("10000\n" + " ".join(str((i * 23) % 4000) for i in range(10000)), 2),
        ],
    },
    # 17. TU009
    {
        "id": "TU009",
        "title": "Máy biến đổi số hai nút bấm",
        "filename": "BIENDOISO.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại gian trò chơi số học ngày hội STEM Đà Nẵng, các bạn học sinh lớp 5 rất thích thú với chiếc bảng điện tử chỉ gắn hai nút bấm xanh và đỏ. "
            "Ban đầu màn hình hiện số nguyên dương A, còn mục tiêu cần đạt là số lớn hơn B. "
            "Mỗi lần ấn nút xanh thì số hiện tại tăng thêm 1 đơn vị, còn mỗi lần ấn nút đỏ thì số hiện tại tăng lên gấp đôi. "
            "Em hãy tính số lần bấm ít nhất để biến số A thành đúng số B."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B với A < B. "
            "Mỗi bước chỉ được thực hiện một trong hai phép biến đổi: cộng thêm 1 hoặc nhân với 2. "
            "Hãy tìm số bước ít nhất để biến số A thành đúng số B."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là số bước biến đổi ít nhất từ A thành B.",
        "constraints": "1 <= A < B <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A < B <= 10^4.",
            "Subtest 2 (60%): 1 <= A < B <= 10^15.",
        ],
        "examples": [
            {
                "input": "3 14",
                "explanation": (
                    "Bắt đầu từ số 3, ta nhân đôi được 6, sau đó cộng 1 lên 7 rồi tiếp tục nhân đôi để đạt đúng 14. "
                    "Chuỗi biến đổi 3 -> 6 -> 7 -> 14 chỉ gồm 3 bước bấm nút. "
                    "Không có cách bấm nào ngắn hơn 3 bước."
                ),
            },
            {
                "input": "5 23",
                "explanation": (
                    "Từ số 5 ta nhân đôi thành 10, cộng 1 thành 11, nhân đôi lên 22 rồi cộng thêm 1 để chạm đích 23. "
                    "Hành trình 5 -> 10 -> 11 -> 22 -> 23 tốn tất cả 4 bước. "
                    "Số bước tối thiểu cần tìm là 4."
                ),
            },
        ],
        "solution": (
            "parts = input().split()\n"
            "a = int(parts[0])\n"
            "b = int(parts[1])\n"
            "buoc = 0\n"
            "while b >= 2 * a:\n"
            "    if b % 2 == 0:\n"
            "        b = b // 2\n"
            "    else:\n"
            "        b = b - 1\n"
            "    buoc = buoc + 1\n"
            "buoc = buoc + (b - a)\n"
            "print(buoc)"
        ),
        "starterCode": (
            "parts = input().split()\n"
            "a = int(parts[0])\n"
            "b = int(parts[1])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 14", 1),
            ("5 23", 1),
            ("7 11", 1),
            ("1 1024", 1),
            ("1 1000000000000000", 2),
            ("500000000000000 999999999999999", 2),
            ("123456 987654321012345", 2),
            ("1 999999999999999", 2),
            ("1000000000 1000000000000000", 2),
            ("77777777777 311111111111", 2),
        ],
    },
    # 18. TU010
    {
        "id": "TU010",
        "title": "Mua sữa cho buổi dã ngoại",
        "filename": "MUALOCSUA.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị chuyến dã ngoại tại Hòa Phú Thành, đại diện phụ huynh Trường Tiểu học Huỳnh Ngọc Huệ đi siêu thị mua ít nhất N gói sữa tươi cho học sinh. "
            "Siêu thị bán theo hai hình thức song song: mua lẻ từng gói giá P1 đồng một gói, hoặc mua nguyên lốc gồm K gói giá P2 đồng một lốc. "
            "Đôi khi mua thêm hẳn một lốc dự phòng lại tiết kiệm hơn mua lẻ số gói thiếu. "
            "Em hãy tính số tiền ít nhất để mua đủ từ N gói sữa trở lên."
        ),
        "requirement": (
            "Cho số lượng tối thiểu N gói sữa cần mua, số gói trong một lốc K, giá mua lẻ 1 gói P1 đồng và giá mua 1 lốc K gói P2 đồng. "
            "Có thể mua kết hợp cả lốc lẫn gói lẻ hoặc mua dư số gói nếu rẻ hơn. "
            "Hãy tìm tổng số tiền ít nhất phải trả."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng 2 ghi hai số nguyên dương P1 và P2 cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là số tiền ít nhất cần trả (tính bằng đồng).",
        "constraints": "1 <= N, K, P1, P2 <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, K <= 10^4; 1 <= P1, P2 <= 10^5.",
            "Subtest 2 (60%): 1 <= N, K, P1, P2 <= 10^9.",
        ],
        "examples": [
            {
                "input": "10 4\n6000 20000",
                "explanation": (
                    "Nếu mua lẻ cả 10 gói hết 60000 đồng, còn mua 3 lốc 12 gói cũng tốn 60000 đồng. "
                    "Cách tiết kiệm nhất là mua 2 lốc hết 40000 đồng rồi mua lẻ thêm 2 gói hết 12000 đồng. "
                    "Tổng chi phí thấp nhất là 52000 đồng."
                ),
            },
            {
                "input": "11 4\n6000 15000",
                "explanation": (
                    "Mua 2 lốc kèm 3 gói lẻ tốn 30000 + 18000 = 48000 đồng. "
                    "Trong khi đó, mua hẳn 3 lốc lấy 12 gói chỉ hết 3 x 15000 = 45000 đồng, rẻ hơn hẳn dù dư 1 gói. "
                    "Số tiền ít nhất phải trả là 45000 đồng."
                ),
            },
        ],
        "solution": (
            "d1 = input().split()\n"
            "n = int(d1[0])\n"
            "k = int(d1[1])\n"
            "d2 = input().split()\n"
            "p1 = int(d2[0])\n"
            "p2 = int(d2[1])\n"
            "pa1 = n * p1\n"
            "pa2 = (n // k) * p2 + (n % k) * p1\n"
            "so_loc_du = (n + k - 1) // k\n"
            "pa3 = so_loc_du * p2\n"
            "print(min(pa1, pa2, pa3))"
        ),
        "starterCode": (
            "d1 = input().split()\n"
            "n = int(d1[0])\n"
            "k = int(d1[1])\n"
            "d2 = input().split()\n"
            "p1 = int(d2[0])\n"
            "p2 = int(d2[1])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 4\n6000 20000", 1),
            ("11 4\n6000 15000", 1),
            ("10 4\n5000 25000", 1),
            ("8 4\n7000 24000", 1),
            ("1000000000 1000000000\n1000000000 1000000000", 2),
            ("1000000000 6\n5000 28000", 2),
            ("999999999 7\n10000 35000", 2),
            ("1000000000 3\n1000000000 999999999", 2),
            ("1 1000000000\n900000000 500000000", 2),
            ("123456789 100\n500 45000", 2),
        ],
    },
    # 19. TT005
    {
        "id": "TT005",
        "title": "Ngân sách tham quan Bảo tàng Đà Nẵng",
        "filename": "VEBAOTANG.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "string",
        "largeLimit": True,
        "story": (
            "Sáng thứ bảy, câu lạc bộ Lịch sử nhí Trường Tiểu học Huỳnh Ngọc Huệ tổ chức cho N học sinh đến tham quan Bảo tàng Đà Nẵng tìm hiểu truyền thống quê hương. "
            "Giá vé vào cổng niêm yết cho mỗi học sinh là G đồng. "
            "Nhằm khuyến khích học sinh đi theo tập thể, bảo tàng áp dụng chính sách giảm 15 phần trăm trên tổng tiền vé nếu đoàn có từ 20 bạn trở lên, lấy phần nguyên của số tiền sau giảm. "
            "Thầy phụ trách mang theo M đồng và cần kiểm tra xem quỹ đã đủ mua vé chưa."
        ),
        "requirement": (
            "Cho số học sinh N, giá một vé G đồng và số tiền mang theo M đồng. "
            "Nếu N >= 20 thì tổng tiền vé được giảm 15% (lấy phần nguyên: N * G * 85 // 100), ngược lại trả đủ N * G đồng. "
            "Nếu đủ tiền hãy in DU kèm số tiền còn thừa, ngược lại in THIEU kèm số tiền còn thiếu."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số nguyên dương N, G và M cách nhau bởi dấu cách.",
        "outputDesc": "In ra DU X nếu đủ tiền (với X là số tiền thừa), hoặc THIEU Y nếu thiếu tiền (với Y là số tiền thiếu).",
        "constraints": "1 <= N <= 10^4; 1000 <= G <= 10^5; 1 <= M <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; M <= 10^7.",
            "Subtest 2 (60%): 1 <= N <= 10^4; M <= 10^9.",
        ],
        "examples": [
            {
                "input": "20 20000 400000",
                "explanation": (
                    "Đoàn có đúng 20 bạn nên tổng tiền vé gốc 400000 đồng được giảm 15 phần trăm xuống còn 340000 đồng. "
                    "Với 400000 đồng mang theo, đoàn trả xong vé vẫn còn thừa lại 60000 đồng. "
                    "Chương trình cần hiển thị DU 60000."
                ),
            },
            {
                "input": "15 25000 350000",
                "explanation": (
                    "Đoàn chỉ gồm 15 học sinh ít hơn 20 nên không được giảm giá và phải trả đủ 15 x 25000 = 375000 đồng. "
                    "Vì số tiền mang theo chỉ có 350000 đồng nên đoàn bị thiếu mất 25000 đồng. "
                    "Đáp án tương ứng là THIEU 25000."
                ),
            },
        ],
        "solution": (
            "parts = input().split()\n"
            "n = int(parts[0])\n"
            "g = int(parts[1])\n"
            "m = int(parts[2])\n"
            "tong = n * g\n"
            "if n >= 20:\n"
            "    tong = tong * 85 // 100\n"
            "if m >= tong:\n"
            "    print('DU', m - tong)\n"
            "else:\n"
            "    print('THIEU', tong - m)"
        ),
        "starterCode": (
            "parts = input().split()\n"
            "n = int(parts[0])\n"
            "g = int(parts[1])\n"
            "m = int(parts[2])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("20 20000 400000", 1),
            ("15 25000 350000", 1),
            ("19 10000 190000", 1),
            ("25 12000 255000", 1),
            ("100 30000 2500000", 2),
            ("10000 100000 850000000", 2),
            ("10000 100000 900000000", 2),
            ("21 15333 273693", 2),
            ("500 45000 19000000", 2),
            ("1 1000 500", 2),
        ],
    },
    # 20. TT006
    {
        "id": "TT006",
        "title": "Tính cước gửi bưu kiện sách báo",
        "filename": "BUUKIEN.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sau đợt quyên góp sách thiếu nhi tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, các bạn đóng gói những bộ truyện hay thành bưu kiện nặng W gam để gửi tặng trường kết nghĩa miền núi. "
            "Bưu điện trung tâm thành phố tính cước theo cân nặng rất rõ ràng: 500 gam đầu tiên luôn có mức phí cơ bản là P1 đồng kể cả khi gói hàng nhẹ hơn 500 gam. "
            "Nếu bưu kiện nặng quá 500 gam, cứ mỗi 100 gam tăng thêm hoặc phần lẻ chưa đủ 100 gam đều tính thêm P2 đồng."
        ),
        "requirement": (
            "Cho cân nặng bưu kiện W (gam), giá cước 500 gam đầu P1 (đồng) và giá mỗi 100 gam tiếp theo P2 (đồng, phần lẻ làm tròn lên 100 gam). "
            "Hãy tính tổng số tiền cước cần trả để gửi bưu kiện đó."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số nguyên dương W, P1 và P2 cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là tổng cước gửi bưu kiện (tính bằng đồng).",
        "constraints": "1 <= W <= 10^5; 1000 <= P1, P2 <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= W <= 1000.",
            "Subtest 2 (60%): 1 <= W <= 10^5.",
        ],
        "examples": [
            {
                "input": "450 15000 3000",
                "explanation": (
                    "Bưu kiện nặng 450 gam không vượt quá mức 500 gam đầu tiên. "
                    "Do đó chi phí chỉ tính đúng mức phí cơ bản mà không phát sinh phụ phí. "
                    "Tổng tiền cước phải trả là 15000 đồng."
                ),
            },
            {
                "input": "730 15000 3000",
                "explanation": (
                    "Gói hàng nặng 730 gam nên vượt quá 500 gam đầu là 230 gam. "
                    "Phần vượt 230 gam được tính tròn lên thành 3 mức 100 gam, tốn thêm 3 x 3000 = 9000 đồng. "
                    "Cộng với 15000 đồng ban đầu, tổng cước phí bằng 24000 đồng."
                ),
            },
        ],
        "solution": (
            "parts = input().split()\n"
            "w = int(parts[0])\n"
            "p1 = int(parts[1])\n"
            "p2 = int(parts[2])\n"
            "if w <= 500:\n"
            "    cuoc = p1\n"
            "else:\n"
            "    vuot = w - 500\n"
            "    so_muc = (vuot + 99) // 100\n"
            "    cuoc = p1 + so_muc * p2\n"
            "print(cuoc)"
        ),
        "starterCode": (
            "parts = input().split()\n"
            "w = int(parts[0])\n"
            "p1 = int(parts[1])\n"
            "p2 = int(parts[2])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("450 15000 3000", 1),
            ("730 15000 3000", 1),
            ("500 12000 2500", 1),
            ("600 12000 2500", 1),
            ("501 20000 4000", 2),
            ("1 10000 2000", 2),
            ("100000 50000 10000", 2),
            ("99901 18000 3500", 2),
            ("2500 15000 2000", 2),
            ("12345 25000 100000", 2),
        ],
    },
    # 21. TT007
    {
        "id": "TT007",
        "title": "Đóng gói phần quà khuyến học",
        "filename": "DONGGOIQUA.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Chuẩn bị cho chương trình Tiếp sức đến trường tặng học sinh xã Hòa Bắc xã Hòa Vang, toàn thể học sinh Trường Tiểu học Huỳnh Ngọc Huệ quyên góp được N quyển vở ô ly và M cây bút bi mới tinh. "
            "Các cô giáo thống nhất đóng tất cả thành những túi quà giống hệt nhau để trao tận tay các bạn nhỏ, mỗi túi đều chứa đúng A quyển vở và B cây bút bi. "
            "Ban tổ chức muốn tính trước số túi quà nhiều nhất đóng được cùng số vở và số bút còn dư lại."
        ),
        "requirement": (
            "Cho tổng số quyển vở N, tổng số cây bút M và định mức mỗi phần quà gồm A quyển vở và B cây bút. "
            "Hãy in trên một dòng ba số: số phần quà nhiều nhất đóng được, số quyển vở còn dư và số cây bút còn dư."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và M cách nhau bởi dấu cách. "
            "Dòng 2 ghi hai số nguyên dương A và B cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một dòng duy nhất gồm 3 số tự nhiên cách nhau bởi dấu cách: số phần quà, số vở dư và số bút dư.",
        "constraints": "1 <= N, M <= 10^9; 1 <= A, B <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M <= 1000; 1 <= A, B <= 100.",
            "Subtest 2 (60%): 1 <= N, M <= 10^9; 1 <= A, B <= 10^6.",
        ],
        "examples": [
            {
                "input": "50 38\n6 5",
                "explanation": (
                    "Với 50 quyển vở, mỗi túi 6 quyển thì đủ cho 8 túi, nhưng 38 cây bút chia mỗi túi 5 cây chỉ đủ cho 7 túi. "
                    "Do đó chỉ đóng được tối đa 7 phần quà hoàn chỉnh, dùng hết 42 quyển vở và 35 cây bút. "
                    "Sau khi đóng gói còn dư 8 quyển vở và 3 cây bút."
                ),
            },
            {
                "input": "100 75\n12 8",
                "explanation": (
                    "Số vở đủ đóng 8 phần quà vì 100 chia 12 được 8, trong khi số bút đủ đóng tới 9 phần quà. "
                    "Giới hạn bởi số vở nên lớp đóng được nhiều nhất 8 túi quà, dùng 96 quyển vở và 64 cây bút. "
                    "Số vở dư là 4 và số bút dư là 11."
                ),
            },
        ],
        "solution": (
            "d1 = input().split()\n"
            "n = int(d1[0])\n"
            "m = int(d1[1])\n"
            "d2 = input().split()\n"
            "a = int(d2[0])\n"
            "b = int(d2[1])\n"
            "so_qua = min(n // a, m // b)\n"
            "vo_du = n - so_qua * a\n"
            "but_du = m - so_qua * b\n"
            "print(so_qua, vo_du, but_du)"
        ),
        "starterCode": (
            "d1 = input().split()\n"
            "n = int(d1[0])\n"
            "m = int(d1[1])\n"
            "d2 = input().split()\n"
            "a = int(d2[0])\n"
            "b = int(d2[1])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("50 38\n6 5", 1),
            ("100 75\n12 8", 1),
            ("10 20\n15 5", 1),
            ("40 60\n4 6", 1),
            ("1000000000 1000000000\n1 1", 2),
            ("1000000000 999999999\n1000000 999999", 2),
            ("500000000 750000000\n12345 67890", 2),
            ("987654321 123456789\n777 111", 2),
            ("100000 500000000\n1000000 500", 2),
            ("800000000 600000000\n800 600", 2),
        ],
    },
    # 22. TT008
    {
        "id": "TT008",
        "title": "Nuôi heo đất cuối tuần",
        "filename": "HEODAT.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Từ đầu năm học lớp 5 tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, bé Thảo đặt kế hoạch nuôi một chú heo đất nhỏ để dành tiền mua bộ sách khoa học yêu thích. "
            "Tuần đầu tiên, Thảo bỏ vào heo đất đúng S đồng tiền tiết kiệm. "
            "Để rèn tính kiên trì, mỗi tuần tiếp theo em bỏ tăng thêm D đồng so với tuần ngay trước đó. "
            "Đặc biệt, cứ đến mỗi tuần thứ tư như tuần 4, tuần 8 hay tuần 12, ông bà ngoại lại thưởng thêm T đồng khích lệ cháu chăm ngoan."
        ),
        "requirement": (
            "Cho số tuần K, số tiền bỏ tuần đầu S, mức tăng mỗi tuần D và khoản thưởng thêm T vào mỗi tuần chia hết cho 4. "
            "Hãy tính tổng số tiền có trong heo đất của Thảo sau đúng K tuần."
        ),
        "inputDesc": "Một dòng duy nhất chứa bốn số nguyên dương K, S, D và T cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là tổng số tiền tiết kiệm được sau K tuần.",
        "constraints": "1 <= K <= 10^5; 1 <= S, D, T <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 100.",
            "Subtest 2 (60%): 1 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "5 10000 2000 15000",
                "explanation": (
                    "Tiền Thảo tự bỏ trong 5 tuần lần lượt là 10000, 12000, 14000, 16000 và 18000 đồng, cộng lại bằng 70000 đồng. "
                    "Trong 5 tuần chỉ có đúng tuần thứ 4 được ông bà thưởng thêm 15000 đồng. "
                    "Tổng tiền trong heo đất sau 5 tuần đạt 85000 đồng."
                ),
            },
            {
                "input": "8 5000 1000 10000",
                "explanation": (
                    "Tám tuần tiết kiệm đều tăng dần từ 5000 đến 12000 đồng mang lại tổng cộng 68000 đồng. "
                    "Vào tuần 4 và tuần 8, Thảo nhận hai lần tiền thưởng của ông bà thêm 20000 đồng nữa. "
                    "Toàn bộ số tiền thu được sau 8 tuần là 88000 đồng."
                ),
            },
        ],
        "solution": (
            "parts = input().split()\n"
            "k = int(parts[0])\n"
            "s = int(parts[1])\n"
            "d = int(parts[2])\n"
            "t = int(parts[3])\n"
            "tong = 0\n"
            "hien_tai = s\n"
            "for tuan in range(1, k + 1):\n"
            "    tong = tong + hien_tai\n"
            "    if tuan % 4 == 0:\n"
            "        tong = tong + t\n"
            "    hien_tai = hien_tai + d\n"
            "print(tong)"
        ),
        "starterCode": (
            "parts = input().split()\n"
            "k = int(parts[0])\n"
            "s = int(parts[1])\n"
            "d = int(parts[2])\n"
            "t = int(parts[3])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 10000 2000 15000", 1),
            ("8 5000 1000 10000", 1),
            ("1 3000 500 5000", 1),
            ("3 2000 1000 20000", 1),
            ("4 1000 1000 5000", 2),
            ("100 5000 500 10000", 2),
            ("1000 10000 100 50000", 2),
            ("25000 1000 200 5000", 2),
            ("100000 100000 100000 100000", 2),
            ("99999 1234 567 8901", 2),
        ],
    },
    # 23. TT009
    {
        "id": "TT009",
        "title": "Tính tiền photo tài liệu ôn tập",
        "filename": "PHOTOTAILIEU.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trước kỳ giao lưu học sinh giỏi cấp thành phố, thầy chủ nhiệm đội tuyển Trường Tiểu học Huỳnh Ngọc Huệ đến tiệm in đặt photo bộ đề ôn tập cho N học sinh, mỗi bạn nhận đúng P trang. "
            "Tiệm áp dụng bảng giá lũy tiến theo tổng số trang của cả đơn hàng: 100 trang đầu giá 400 đồng mỗi trang, từ trang 101 đến trang 500 giá 350 đồng mỗi trang, từ trang 501 trở đi còn 300 đồng mỗi trang. "
            "Em hãy tính tổng số trang cần in và số tiền phải trả."
        ),
        "requirement": (
            "Cho số học sinh N và số trang P của mỗi bộ tài liệu. "
            "Tính tổng số trang T = N * P và tổng số tiền in theo bậc lũy tiến: 100 trang đầu 400 đồng/trang, từ trang 101 đến 500 giá 350 đồng/trang, từ trang 501 trở đi giá 300 đồng/trang."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương N và P cách nhau bởi dấu cách.",
        "outputDesc": (
            "Gồm 2 dòng: dòng 1 ghi tổng số trang cần photo; "
            "dòng 2 ghi tổng số tiền phải trả (tính bằng đồng)."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= P <= 1000.",
        "subtests": [
            "Subtest 1 (40%): Tổng số trang N * P không quá 500.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= P <= 1000.",
        ],
        "examples": [
            {
                "input": "30 8",
                "explanation": (
                    "Cả đội tuyển cần photo tất cả 30 x 8 = 240 trang tài liệu. "
                    "Trong đó 100 trang đầu tốn 40000 đồng và 140 trang tiếp theo tốn 140 x 350 = 49000 đồng. "
                    "Tổng số trang là 240 và tổng số tiền phải trả bằng 89000 đồng."
                ),
            },
            {
                "input": "40 15",
                "explanation": (
                    "Tổng số trang in cho 40 bạn là 40 x 15 = 600 trang. "
                    "Tiền in gồm 100 trang đầu 40000 đồng, 400 trang bậc hai 140000 đồng và 100 trang bậc ba 30000 đồng. "
                    "Hai giá trị cần xuất ra là 600 và 210000."
                ),
            },
        ],
        "solution": (
            "parts = input().split()\n"
            "n = int(parts[0])\n"
            "p = int(parts[1])\n"
            "tong_trang = n * p\n"
            "if tong_trang <= 100:\n"
            "    tien = tong_trang * 400\n"
            "elif tong_trang <= 500:\n"
            "    tien = 100 * 400 + (tong_trang - 100) * 350\n"
            "else:\n"
            "    tien = 100 * 400 + 400 * 350 + (tong_trang - 500) * 300\n"
            "print(tong_trang)\n"
            "print(tien)"
        ),
        "starterCode": (
            "parts = input().split()\n"
            "n = int(parts[0])\n"
            "p = int(parts[1])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("30 8", 1),
            ("10 5", 1),
            ("20 5", 1),
            ("25 20", 1),
            ("40 15", 2),
            ("501 1", 2),
            ("101 1", 2),
            ("1000 50", 2),
            ("10000 1000", 2),
            ("345 17", 2),
        ],
    },
    # 24. TT010
    {
        "id": "TT010",
        "title": "Đổi phiếu thưởng hội chợ xuân",
        "filename": "DOIPHIEU.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại hội chợ xuân thiếu nhi tổ chức ở Công viên Biển Đông, học sinh các trường tiểu học tham gia trò chơi dân gian sẽ tích lũy hai loại phiếu thưởng màu Xanh và màu Đỏ. "
            "Đến cuối buổi, quầy đổi quà cho phép các bạn ghép phiếu theo một trong hai công thức để nhận về mỗi phần quà kỷ niệm: nộp 2 phiếu Xanh kèm 1 phiếu Đỏ, hoặc nộp 1 phiếu Xanh kèm 2 phiếu Đỏ. "
            "Khi cả trường gom chung được X phiếu Xanh và Y phiếu Đỏ, ban tổ chức muốn biết đổi được tối đa bao nhiêu phần quà."
        ),
        "requirement": (
            "Cho số lượng phiếu Xanh X và số lượng phiếu Đỏ Y. "
            "Mỗi phần quà cần đổi bằng 2 phiếu Xanh + 1 phiếu Đỏ hoặc 1 phiếu Xanh + 2 phiếu Đỏ. "
            "Hãy tìm số lượng phần quà tối đa có thể đổi được."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương X và Y cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là số phần quà tối đa đổi được.",
        "constraints": "1 <= X, Y <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= X, Y <= 1000.",
            "Subtest 2 (60%): 1 <= X, Y <= 10^12.",
        ],
        "examples": [
            {
                "input": "5 4",
                "explanation": (
                    "Ta có thể đổi 2 phần quà theo kiểu 2 Xanh + 1 Đỏ và thêm 1 phần quà theo kiểu 1 Xanh + 2 Đỏ. "
                    "Cách ghép này dùng hết sạch 5 phiếu Xanh và 4 phiếu Đỏ để mang về 3 phần quà. "
                    "Tổng số phiếu chỉ có 9 nên 3 là mức tối đa."
                ),
            },
            {
                "input": "10 2",
                "explanation": (
                    "Dù có tới 10 phiếu Xanh nhưng mỗi phần quà đều cần ít nhất 1 phiếu Đỏ, mà cả trường chỉ có 2 phiếu Đỏ. "
                    "Ta đổi được 2 phần quà bằng cách dùng 4 phiếu Xanh và 2 phiếu Đỏ, còn thừa lại 6 phiếu Xanh. "
                    "Số phần quà nhiều nhất đổi được là 2."
                ),
            },
        ],
        "solution": (
            "parts = input().split()\n"
            "x = int(parts[0])\n"
            "y = int(parts[1])\n"
            "qua = min(x, y, (x + y) // 3)\n"
            "print(qua)"
        ),
        "starterCode": (
            "parts = input().split()\n"
            "x = int(parts[0])\n"
            "y = int(parts[1])\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 4", 1),
            ("10 2", 1),
            ("1 1", 1),
            ("100 100", 1),
            ("1000000000000 1000000000000", 2),
            ("1000000000000 1", 2),
            ("1 1000000000000", 2),
            ("600000000000 300000000000", 2),
            ("999999999999 499999999999", 2),
            ("123456789012 210987654321", 2),
        ],
    },
    # 25. TT011
    {
        "id": "TT011",
        "title": "Hai vòi bơm nước vườn trường",
        "filename": "BOMNUOC.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Vườn thực nghiệm Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê có một bể chứa nước tưới cây dung tích V lít đang cạn khô. "
            "Bác bảo vệ mở đồng thời hai máy bơm điện cấp nước vào bể ngay từ phút đầu tiên. "
            "Vòi thứ nhất chảy liên tục với lưu lượng A lít mỗi phút, còn vòi thứ hai chảy B lít mỗi phút nhưng cứ chạy đủ T phút liên tiếp thì phải nghỉ R phút rồi mới bơm tiếp. "
            "Bác bảo vệ muốn tính số phút nguyên ít nhất để bể đầy nước."
        ),
        "requirement": (
            "Cho lưu lượng A (lít/phút) của vòi 1 chảy liên tục, lưu lượng B (lít/phút) của vòi 2 chảy theo chu kỳ T phút mở rồi R phút nghỉ, và dung tích bể V (lít). "
            "Hãy tìm số phút nguyên ít nhất để tổng lượng nước hai vòi bơm vào đạt ít nhất V lít."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương A và B cách nhau bởi dấu cách. "
            "Dòng 2 ghi hai số nguyên dương T và R cách nhau bởi dấu cách. "
            "Dòng 3 ghi số nguyên dương V."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là số phút ít nhất để bơm đầy bể.",
        "constraints": "1 <= A, B <= 10^6; 1 <= T, R <= 10^6; 1 <= V <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= V <= 10^5.",
            "Subtest 2 (60%): 1 <= V <= 10^12.",
        ],
        "examples": [
            {
                "input": "3 4\n2 1\n25",
                "explanation": (
                    "Trong 3 phút đầu của chu kỳ, vòi 1 bơm 9 lít còn vòi 2 chạy 2 phút và nghỉ 1 phút nên bơm 8 lít, tổng đạt 17 lít. "
                    "Sang phút thứ 4 cả hai vòi cùng chảy nâng tổng nước lên 24 lít vẫn thiếu 1 lít, đến phút thứ 5 lượng nước đạt 31 lít vượt dung tích 25 lít. "
                    "Bác bảo vệ cần ít nhất 5 phút để bơm đầy bể."
                ),
            },
            {
                "input": "5 6\n3 2\n60",
                "explanation": (
                    "Hết một chu kỳ 5 phút, vòi 1 cấp được 25 lít và vòi 2 chạy 3 phút cấp được 18 lít, đưa tổng lượng nước lên 43 lít. "
                    "Phút thứ 6 thêm 11 lít thành 54 lít, và phút thứ 7 thêm 11 lít nữa đạt 65 lít đủ đầy bể 60 lít. "
                    "Thời gian ngắn nhất cần chờ là 7 phút."
                ),
            },
        ],
        "solution": (
            "d1 = input().split()\n"
            "a = int(d1[0])\n"
            "b = int(d1[1])\n"
            "d2 = input().split()\n"
            "t = int(d2[0])\n"
            "r = int(d2[1])\n"
            "v = int(input())\n"
            "chu_ky = t + r\n"
            "lo = 1\n"
            "hi = v\n"
            "ans = v\n"
            "while lo <= hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    so_ck = mid // chu_ky\n"
            "    du = mid % chu_ky\n"
            "    phut2 = so_ck * t + min(du, t)\n"
            "    nuoc = mid * a + phut2 * b\n"
            "    if nuoc >= v:\n"
            "        ans = mid\n"
            "        hi = mid - 1\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "print(ans)"
        ),
        "starterCode": (
            "d1 = input().split()\n"
            "a = int(d1[0])\n"
            "b = int(d1[1])\n"
            "d2 = input().split()\n"
            "t = int(d2[0])\n"
            "r = int(d2[1])\n"
            "v = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4\n2 1\n25", 1),
            ("5 6\n3 2\n60", 1),
            ("10 20\n5 5\n15", 1),
            ("1 10\n1 10\n100", 1),
            ("1 1\n1 1\n1000000000000", 2),
            ("1000000 1000000\n1000000 1000000\n1000000000000", 2),
            ("1 1000000\n1 1000000\n1000000000000", 2),
            ("50 200\n10 5\n987654321012", 2),
            ("123 456\n7 3\n500000000000", 2),
            ("1000 5000\n100 50\n1000000000000", 2),
        ],
    },
]
