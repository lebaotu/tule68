# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 2 - Phần 2: 25 bài gốc (XK005..XK011, TG005..TG010, DL005..DL010, DT005..DT010).
"""


def _join_nums(vals):
    return " ".join(str(v) for v in vals)


def _gen_dl_seq(n, mod, mul=37, add=13):
    res = []
    cur = 7
    for _ in range(n):
        cur = (cur * mul + add) % mod
        res.append(cur)
    return _join_nums(res)


def _gen_dl_pos_seq(n, mod, mul=41, add=19):
    res = []
    cur = 5
    for _ in range(n):
        cur = (cur * mul + add) % mod + 1
        res.append(cur)
    return _join_nums(res)


def _gen_tg008(n):
    lines = [str(n)]
    cur = 11
    for _ in range(n):
        cur = (cur * 29 + 17) % 3600
        m = cur // 60
        s = cur % 60
        lines.append(f"{m} {s}")
    return "\n".join(lines)


PROBLEMS = [
    # 1. XK005
    {
        "id": "XK005",
        "title": "Chuẩn hóa họ tên",
        "filename": "CHUANHOATEN.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Đầu năm học mới tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo phụ trách đội sao đỏ nhận được danh sách đăng ký câu lạc bộ Tin học do các bạn tự gõ trên máy tính. "
            "Do nhiều bạn chưa quen bàn phím nên họ tên ghi không dấu bị lẫn lộn chữ hoa chữ thường và còn chen nhiều dấu cách thừa ở giữa. "
            "Để in thẻ thành viên cho đẹp mắt và thống nhất, lớp trưởng Minh Anh cần chỉnh sửa lại từng dòng họ tên sao cho gọn gàng, đúng quy chuẩn viết hoa chữ cái đầu mỗi tiếng."
        ),
        "requirement": (
            "Cho một xâu ký tự biểu diễn họ tên học sinh không dấu gồm các chữ cái tiếng Anh và dấu cách. "
            "Hãy xóa toàn bộ khoảng trắng thừa ở đầu, cuối và giữa các từ (chỉ giữ đúng một dấu cách giữa hai từ liên tiếp), đồng thời viết hoa chữ cái đầu mỗi từ và viết thường các chữ cái còn lại."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu họ tên S cần chuẩn hóa.",
        "outputDesc": "Một dòng duy nhất là xâu họ tên sau khi đã chuẩn hóa đúng quy cách.",
        "constraints": "1 <= độ dài S <= 1000; S chỉ gồm chữ cái tiếng Anh (a-z, A-Z) và dấu cách, có ít nhất một chữ cái.",
        "subtests": [
            "Subtest 1 (40%): Độ dài S không quá 50 ký tự và gồm tối đa 3 từ.",
            "Subtest 2 (60%): Độ dài S đến 1000 ký tự với nhiều từ và nhiều khoảng trắng thừa.",
        ],
        "examples": [
            {
                "input": "nguyen   minh   QUAN",
                "explanation": (
                    "Xâu ban đầu gồm ba từ tách nhau bởi nhiều dấu cách thừa là nguyen, minh và QUAN. "
                    "Sau khi viết hoa chữ cái đầu mỗi từ, chuyển phần sau thành chữ thường và nối bằng đúng một dấu cách, ta thu được Nguyen Minh Quan."
                ),
            },
            {
                "input": "tRAN   thi  thu   HA",
                "explanation": (
                    "Bốn từ trong xâu lần lượt được đổi thành Tran, Thi, Thu và Ha. "
                    "Loại bỏ hết các khoảng trắng thừa ở giữa giúp họ tên chuẩn trở thành Tran Thi Thu Ha."
                ),
            },
        ],
        "solution": (
            "# Đọc xâu họ tên và tách thành từng từ riêng biệt\n"
            "s = input()\n"
            "cac_tu = s.split()\n"
            "ket_qua = []\n"
            "for tu in cac_tu:\n"
            "    tu_moi = tu[0].upper() + tu[1:].lower()\n"
            "    ket_qua.append(tu_moi)\n"
            "print(' '.join(ket_qua))"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("nguyen   minh   QUAN", 1),
            ("le  van  an", 1),
            ("HOANG    NAM", 1),
            ("a   B   c", 1),
            ("tRAN   thi  thu   HA", 2),
            ("pHAM   ngoc    minh   kHOI   anh", 2),
            ("danang", 2),
            ("Z", 2),
            ("   ".join(["nGuYeN", "tHi", "hOnG", "nHuNg"] * 12), 2),
            ("    ".join(["tRaN", "mInH", "dUc", "hUy", "kHaNh"] * 20), 2),
        ],
    },
    # 2. XK006
    {
        "id": "XK006",
        "title": "Kiểm tra xâu đảo chữ",
        "filename": "DAOCHU.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong ngày hội Đọc sách tổ chức tại Thư viện Khoa học Tổng hợp Đà Nẵng bên bờ sông Hàn, gian hàng trò chơi chữ cái thu hút rất đông học sinh tiểu học tham gia. "
            "Mỗi đội chơi nhận được hai dải thẻ in chữ cái thường và phải kiểm tra xem có thể đổi chỗ các chữ cái của dải thứ nhất để xếp thành đúng dải thứ hai hay không. "
            "Bạn Bảo Trâm rất thích thử thách này và muốn viết một chương trình kiểm tra thật nhanh để so đáp án với trọng tài."
        ),
        "requirement": (
            "Cho hai xâu chữ cái thường S1 và S2. "
            "Hãy kiểm tra xem S1 và S2 có phải là hai xâu đảo chữ của nhau (gồm đúng các chữ cái giống nhau với số lần xuất hiện như nhau) hay không; in YES nếu đúng, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng 1 chứa xâu S1 chỉ gồm các chữ cái tiếng Anh viết thường. "
            "Dòng 2 chứa xâu S2 chỉ gồm các chữ cái tiếng Anh viết thường."
        ),
        "outputDesc": "In ra YES nếu S1 và S2 là đảo chữ của nhau, ngược lại in ra NO.",
        "constraints": "1 <= độ dài S1, S2 <= 10^4; các ký tự đều thuộc từ 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): Độ dài hai xâu không quá 100 ký tự.",
            "Subtest 2 (60%): Độ dài hai xâu đến 10^4 ký tự.",
        ],
        "examples": [
            {
                "input": "danang\nangdan",
                "explanation": (
                    "Xâu danang có hai chữ a, hai chữ n, một chữ d và một chữ g. "
                    "Xâu angdan cũng có đúng số lượng từng chữ cái như vậy nên hai xâu là đảo chữ của nhau, tương ứng YES."
                ),
            },
            {
                "input": "hoasen\nhoalan",
                "explanation": (
                    "Xâu hoasen chứa chữ s và chữ e trong khi xâu hoalan lại chứa chữ l và thêm một chữ a. "
                    "Thành phần chữ cái giữa hai xâu không khớp nhau nên đáp án là NO."
                ),
            },
        ],
        "solution": (
            "# Đọc hai xâu cần kiểm tra đảo chữ\n"
            "s1 = input().strip()\n"
            "s2 = input().strip()\n"
            "if sorted(s1) == sorted(s2):\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s1 = input().strip()\n"
            "s2 = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("danang\nangdan", 1),
            ("hoasen\nhoalan", 1),
            ("aabb\nabba", 1),
            ("abc\nabcd", 1),
            ("z\nz", 2),
            ("aaaab\naabbb", 2),
            ("abcdefghij" * 200 + "\n" + "jihgfedcba" * 200, 2),
            ("abcdefghij" * 200 + "\n" + "abcdefghij" * 199 + "abcdefghi" + "z", 2),
            ("sontradanang" * 150 + "\n" + "gnanadartnos" * 150, 2),
            ("ab" * 1500 + "\n" + "a" * 1501 + "b" * 1499, 2),
        ],
    },
    # 3. XK007
    {
        "id": "XK007",
        "title": "Đếm từ đủ độ dài",
        "filename": "DEMTUDAI.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Lớp 5B Trường Tiểu học Huỳnh Ngọc Huệ vừa phát động phong trào viết nhật ký không dấu về những địa điểm đẹp quanh thành phố Đà Nẵng như biển Mỹ Khê hay bán đảo Sơn Trà. "
            "Thầy chủ nhiệm giao cho bạn Gia Huy nhiệm vụ chấm điểm khuyến khích bằng cách thống kê xem trong mỗi câu văn ngắn có bao nhiêu từ dài đạt từ mức độ dài K trở lên. "
            "Nếu đếm từng từ bằng tay trên nhiều bài nộp sẽ rất dễ sót, nên Huy nhờ em viết chương trình hỗ trợ."
        ),
        "requirement": (
            "Cho số nguyên dương K và một câu gồm các từ không dấu cách nhau bởi dấu cách. "
            "Hãy đếm xem trong câu có bao nhiêu từ có độ dài lớn hơn hoặc bằng K."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương K là độ dài tối thiểu cần đạt. "
            "Dòng 2 ghi một câu chỉ gồm các chữ cái tiếng Anh không dấu và dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là số lượng từ có độ dài từ K trở lên.",
        "constraints": "1 <= K <= 50; độ dài câu không quá 10^4 ký tự.",
        "subtests": [
            "Subtest 1 (40%): Câu có tối đa 20 từ và độ dài không quá 200 ký tự.",
            "Subtest 2 (60%): Độ dài câu đến 10^4 ký tự.",
        ],
        "examples": [
            {
                "input": "4\nhoc sinh da nang cham ngoan",
                "explanation": (
                    "Các từ trong câu lần lượt có độ dài là 3, 4, 2, 4, 4 và 5 ký tự. "
                    "Có bốn từ đạt độ dài từ 4 trở lên là sinh, nang, cham và ngoan nên số đếm là 4."
                ),
            },
            {
                "input": "5\nthu vien sach thieu nhi thanh pho",
                "explanation": (
                    "Kiểm tra độ dài từng từ trong câu ta thấy chỉ có thieu và thanh đều dài 5 ký tự, còn các từ khác đều ngắn hơn 5. "
                    "Vì vậy số từ thỏa yêu cầu là 2."
                ),
            },
        ],
        "solution": (
            "# Đọc ngưỡng độ dài K và câu văn\n"
            "k = int(input())\n"
            "cau = input()\n"
            "cac_tu = cau.split()\n"
            "dem = 0\n"
            "for tu in cac_tu:\n"
            "    if len(tu) >= k:\n"
            "        dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "k = int(input())\n"
            "cau = input()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\nhoc sinh da nang cham ngoan", 1),
            ("5\nthu vien sach thieu nhi thanh pho", 1),
            ("1\na b c d e", 1),
            ("10\ncau rong song han", 1),
            ("6\n" + " ".join(["danang", "bien", "mykhe", "sontra", "haichau", "cau"] * 40), 2),
            ("3\n" + "   ".join(["an", "binh", "chi", "dung", "em", "giang"] * 80), 2),
            ("7\n" + " ".join(["tinhoc", "tieuhoc", "nguhanhson", "hoavang"] * 75), 2),
            ("50\n" + "a" * 50 + " " + "b" * 49 + " " + "c" * 50, 2),
            ("4\n" + " ".join(["mot", "hai", "ba", "bon", "nam", "sau", "bay", "tam", "chin", "muoi"] * 60), 2),
            ("8\n" + " ".join(["chuoikytu", "laptrinh", "python", "xau", "thuatToan"] * 50), 2),
        ],
    },
    # 4. XK008
    {
        "id": "XK008",
        "title": "Nén xâu ký tự",
        "filename": "NENXAU.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Nhóm nghiên cứu nhỏ ở Trường Tiểu học Huỳnh Ngọc Huệ đang thử thiết kế bảng tín hiệu màu gửi qua lại giữa hai phòng học bằng các chuỗi chữ cái thường, trong đó mỗi chữ cái đại diện cho một màu đèn. "
            "Khi truyền những chuỗi dài có nhiều chữ cái giống nhau đứng sát nhau, tốc độ gửi chậm đi rõ rệt. "
            "Bạn Nhật Minh nảy ra cách viết gọn mỗi đoạn chữ cái giống hệt nhau đứng liên tiếp thành đúng ký tự đó kèm theo số lần lặp lại để tiết kiệm dung lượng."
        ),
        "requirement": (
            "Cho một xâu S chỉ gồm các chữ cái thường. "
            "Hãy nén xâu S bằng cách thay mỗi đoạn gồm các ký tự giống nhau đứng liên tiếp bằng chính ký tự đó ghép liền với số lượng ký tự trong đoạn."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu S chỉ gồm các chữ cái tiếng Anh viết thường.",
        "outputDesc": "Một dòng duy nhất là xâu đã được nén theo đúng quy tắc trên.",
        "constraints": "1 <= độ dài S <= 10^4; S chỉ gồm các chữ cái từ 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): Độ dài S không quá 100 ký tự.",
            "Subtest 2 (60%): Độ dài S đến 10^4 ký tự.",
        ],
        "examples": [
            {
                "input": "aaabbcccc",
                "explanation": (
                    "Xâu gồm đoạn ba chữ a liên tiếp, tiếp đến hai chữ b và cuối cùng là bốn chữ c. "
                    "Ghi từng ký tự kèm số lần lặp của đoạn liên tiếp đó tạo thành xâu nén a3b2c4."
                ),
            },
            {
                "input": "abcdd",
                "explanation": (
                    "Ba ký tự đầu a, b, c mỗi ký tự đứng lẻ một lần nên được nén thành a1, b1, c1. "
                    "Hai chữ d liên tiếp ở cuối thành d2, ghép lại toàn bộ được a1b1c1d2."
                ),
            },
        ],
        "solution": (
            "# Đọc xâu cần nén theo từng đoạn ký tự giống nhau liên tiếp\n"
            "s = input().strip()\n"
            "n = len(s)\n"
            "ket_qua = []\n"
            "dem = 1\n"
            "for i in range(1, n):\n"
            "    if s[i] == s[i - 1]:\n"
            "        dem = dem + 1\n"
            "    else:\n"
            "        ket_qua.append(s[i - 1] + str(dem))\n"
            "        dem = 1\n"
            "ket_qua.append(s[n - 1] + str(dem))\n"
            "print(''.join(ket_qua))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("aaabbcccc", 1),
            ("abcdd", 1),
            ("z", 1),
            ("aaaaaa", 1),
            ("ababababab", 2),
            ("a" * 1500 + "b" * 1000 + "c" * 500, 2),
            ("aaabbbcccddd" * 200, 2),
            ("x" * 999 + "y" + "x" * 999, 2),
            ("qwertyuiopasdfghjklzxcvbnm" * 40, 2),
            ("m" * 3000, 2),
        ],
    },
    # 5. XK009
    {
        "id": "XK009",
        "title": "Giải nén xâu ký tự",
        "filename": "GIAINENXAU.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong buổi giao lưu câu lạc bộ lập trình tiểu học tại Nhà Thiếu nhi Đà Nẵng, đội của bạn Thảo Vy nhận được các mật thư đã được thu gọn bằng cách ghi mỗi chữ cái thường đi kèm một số nguyên dương chỉ số lần lặp lại. "
            "Số lần lặp có thể gồm một chữ số hoặc nhiều chữ số như 12 hay 25. "
            "Để đọc được thông điệp gốc hoàn chỉnh và vượt qua trạm trò chơi tiếp theo, Thảo Vy cần viết chương trình khôi phục lại toàn bộ xâu ký tự ban đầu."
        ),
        "requirement": (
            "Cho một xâu đã nén có cấu trúc gồm các cặp liên tiếp gồm một chữ cái thường và ngay sau đó là một số nguyên dương chỉ số lần lặp. "
            "Hãy giải nén và in ra xâu đầy đủ ban đầu."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu đã nén S.",
        "outputDesc": "Một dòng duy nhất là xâu đầy đủ sau khi giải nén.",
        "constraints": "Xâu S hợp lệ, mỗi số lần lặp là số nguyên dương không bắt đầu bằng 0; tổng độ dài xâu sau khi giải nén không quá 10^4 ký tự.",
        "subtests": [
            "Subtest 1 (40%): Mỗi số lần lặp chỉ có 1 chữ số (từ 1 đến 9) và độ dài kết quả không quá 100.",
            "Subtest 2 (60%): Số lần lặp có thể nhiều chữ số và độ dài kết quả đến 10^4.",
        ],
        "examples": [
            {
                "input": "a3b2c4",
                "explanation": (
                    "Cặp a3 tạo ra aaa, cặp b2 tạo ra bb và cặp c4 tạo ra cccc. "
                    "Ghép lần lượt ba đoạn này lại cho ra xâu đầy đủ aaabbcccc."
                ),
            },
            {
                "input": "x1y10z2",
                "explanation": (
                    "Chữ x lặp 1 lần, chữ y lặp 10 lần và chữ z lặp 2 lần. "
                    "Nối liên tiếp ba phần đó lại thu được xyyyyyyyyyyzz."
                ),
            },
        ],
        "solution": (
            "# Đọc xâu nén và giải mã từng cặp (chữ cái, số lần lặp)\n"
            "s = input().strip()\n"
            "n = len(s)\n"
            "i = 0\n"
            "ket_qua = []\n"
            "while i < n:\n"
            "    ky_tu = s[i]\n"
            "    i = i + 1\n"
            "    so_lan = 0\n"
            "    while i < n and s[i] >= '0' and s[i] <= '9':\n"
            "        so_lan = so_lan * 10 + (ord(s[i]) - ord('0'))\n"
            "        i = i + 1\n"
            "    ket_qua.append(ky_tu * so_lan)\n"
            "print(''.join(ket_qua))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("a3b2c4", 1),
            ("m1n1p1", 1),
            ("k9", 1),
            ("d2a1n2a1n1g1", 1),
            ("x1y10z2", 2),
            ("a12b25c10", 2),
            ("p100q50r100", 2),
            ("a1b2c3d4e5f6g7h8i9j10k11l12", 2),
            ("t500u1v500", 2),
            ("z2000", 2),
        ],
    },
    # 6. XK010
    {
        "id": "XK010",
        "title": "Đoạn con đối xứng dài nhất",
        "filename": "DOIXUNGDAI.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Khi tham quan Bảo tàng Điêu khắc Chăm ở Đà Nẵng cùng lớp, bạn Quốc Khánh rất thích thú với những dải hoa văn đối xứng chạm khắc tinh xảo trên các phiến đá cổ. "
            "Về nhà, Khánh mô phỏng mỗi dải họa tiết thành một xâu chữ cái thường, trong đó mỗi ký tự tượng trưng cho một kiểu hoa văn nhỏ. "
            "Khánh muốn tìm ra đoạn hoa văn liên tiếp dài nhất trong xâu sao cho đọc từ trái sang phải hay từ phải sang trái đều giống hệt nhau."
        ),
        "requirement": (
            "Cho một xâu S chỉ gồm các chữ cái thường. "
            "Hãy tìm độ dài của đoạn con liên tiếp dài nhất trong S là xâu đối xứng (đọc xuôi và đọc ngược giống nhau)."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu S chỉ gồm các chữ cái tiếng Anh viết thường.",
        "outputDesc": "Một số nguyên dương duy nhất là độ dài đoạn con liên tiếp đối xứng dài nhất.",
        "constraints": "1 <= độ dài S <= 1000; S chỉ gồm các chữ cái từ 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): Độ dài S không quá 100 ký tự.",
            "Subtest 2 (60%): Độ dài S đến 1000 ký tự.",
        ],
        "examples": [
            {
                "input": "xabcbayz",
                "explanation": (
                    "Trong xâu xabcbayz có đoạn liên tiếp abcba đọc xuôi và đọc ngược đều giống nhau với độ dài bằng 5. "
                    "Không có đoạn con liên tiếp nào dài hơn 5 mà vẫn đối xứng nên đáp số là 5."
                ),
            },
            {
                "input": "mnoonpq",
                "explanation": (
                    "Đoạn liên tiếp noon gồm bốn ký tự đối xứng qua tâm giữa hai chữ o. "
                    "Mọi đoạn con đối xứng khác đều ngắn hơn nên độ dài lớn nhất tìm được là 4."
                ),
            },
        ],
        "solution": (
            "# Đọc xâu S và tìm đoạn con đối xứng dài nhất bằng cách mở rộng từ mỗi tâm\n"
            "s = input().strip()\n"
            "n = len(s)\n"
            "max_len = 1\n"
            "for i in range(n):\n"
            "    # Tâm lẻ đặt tại vị trí i\n"
            "    l = i\n"
            "    r = i\n"
            "    while l >= 0 and r < n and s[l] == s[r]:\n"
            "        if r - l + 1 > max_len:\n"
            "            max_len = r - l + 1\n"
            "        l = l - 1\n"
            "        r = r + 1\n"
            "    # Tâm chẵn nằm giữa vị trí i và i + 1\n"
            "    l = i\n"
            "    r = i + 1\n"
            "    while l >= 0 and r < n and s[l] == s[r]:\n"
            "        if r - l + 1 > max_len:\n"
            "            max_len = r - l + 1\n"
            "        l = l - 1\n"
            "        r = r + 1\n"
            "print(max_len)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("xabcbayz", 1),
            ("mnoonpq", 1),
            ("abcdefg", 1),
            ("a", 1),
            ("abacdfgdcaba", 2),
            ("z" * 400 + "a" + "z" * 400, 2),
            ("xy" * 150 + "racecar" + "pq" * 150, 2),
            ("abcde" * 80 + "abccba" + "fghij" * 80, 2),
            ("k" * 1000, 2),
            ("abcdefghij" * 45 + "abcdefghjihgfedcba" + "klmnopqrst" * 45, 2),
        ],
    },
    # 7. XK011
    {
        "id": "XK011",
        "title": "Ký tự xuất hiện một lần",
        "filename": "KYTUDUYNHAT.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Để chuẩn bị cho cuộc thi rung chuông vàng cấp trường tại Trường Tiểu học Huỳnh Ngọc Huệ, cô tổng phụ trách mã hóa các câu hỏi bí mật thành một chuỗi dài toàn chữ cái thường. "
            "Ban tổ chức muốn thống kê có tất cả bao nhiêu loại chữ cái khác nhau được dùng trong chuỗi, đồng thời tìm nhanh chữ cái xuất hiện đầu tiên mà chỉ có mặt đúng một lần để làm mật mã mở phong bì. "
            "Nếu mọi chữ cái trong chuỗi đều lặp lại từ hai lần trở lên thì thông báo không tìm thấy."
        ),
        "requirement": (
            "Cho một xâu S chỉ gồm các chữ cái thường. "
            "Hãy in ra hai dòng: dòng 1 ghi số lượng loại chữ cái khác nhau xuất hiện trong S; dòng 2 ghi chữ cái đầu tiên theo thứ tự xuất hiện trong S chỉ xuất hiện đúng 1 lần (nếu không có, in KHONG)."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu S chỉ gồm các chữ cái tiếng Anh viết thường.",
        "outputDesc": (
            "Dòng 1 ghi một số nguyên dương là số loại chữ cái khác nhau trong S. "
            "Dòng 2 ghi một chữ cái thường duy nhất hoặc từ KHONG."
        ),
        "constraints": "1 <= độ dài S <= 10^5; S chỉ gồm các chữ cái từ 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): Độ dài S không quá 200 ký tự.",
            "Subtest 2 (60%): Độ dài S đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "danang",
                "explanation": (
                    "Xâu danang chứa bốn loại chữ cái khác nhau gồm d, a, n và g. "
                    "Trong đó chữ a và chữ n đều xuất hiện hai lần, còn chữ d và chữ g xuất hiện một lần nên chữ đầu tiên thỏa mãn là d."
                ),
            },
            {
                "input": "aabbcc",
                "explanation": (
                    "Xâu này chỉ dùng ba loại chữ cái là a, b và c. "
                    "Do mỗi chữ cái đều lặp lại đúng hai lần và không có chữ nào xuất hiện đúng một lần nên dòng thứ hai in KHONG."
                ),
            },
        ],
        "solution": (
            "# Đếm số lần xuất hiện của từng chữ cái thường từ a đến z\n"
            "s = input().strip()\n"
            "dem = [0] * 26\n"
            "for ch in s:\n"
            "    idx = ord(ch) - ord('a')\n"
            "    dem[idx] = dem[idx] + 1\n"
            "# Đếm số loại chữ cái khác nhau\n"
            "so_loai = 0\n"
            "for c in dem:\n"
            "    if c > 0:\n"
            "        so_loai = so_loai + 1\n"
            "# Tìm chữ cái đầu tiên trong S xuất hiện đúng 1 lần\n"
            "ket_qua = 'KHONG'\n"
            "for ch in s:\n"
            "    if dem[ord(ch) - ord('a')] == 1:\n"
            "        ket_qua = ch\n"
            "        break\n"
            "print(so_loai)\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("danang", 1),
            ("aabbcc", 1),
            ("z", 1),
            ("abcabde", 1),
            ("abcdefghij" * 200, 2),
            ("abcdefghij" * 200 + "k" + "abcdefghij" * 200, 2),
            ("a" * 3000 + "b" + "a" * 3000 + "c", 2),
            ("abcdefghijklmnopqrstuvwxyz" * 2 + "z", 2),
            ("m" * 2500 + "n" * 2500 + "p" * 2500, 2),
            ("x" + "ab" * 2000 + "y", 2),
        ],
    },
    # 8. TG005
    {
        "id": "TG005",
        "title": "Kiểm tra năm nhuận",
        "filename": "NAMNHUAN.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong tiết Tự nhiên và Xã hội ở Trường Tiểu học Huỳnh Ngọc Huệ, cô giáo giới thiệu về lịch dương và giải thích vì sao tháng Hai đôi khi có 29 ngày thay vì 28 ngày. "
            "Bé Khánh Linh sinh đúng ngày 29 tháng 2 nên rất tò mò muốn biết những năm nào trong quá khứ lẫn tương lai có ngày sinh nhật đặc biệt này. "
            "Linh muốn viết một chương trình nhỏ nhập vào một năm bất kỳ để kiểm tra ngay xem năm đó có phải năm nhuận theo dương lịch hay không."
        ),
        "requirement": (
            "Cho một số nguyên dương Y là số năm theo dương lịch. "
            "Hãy kiểm tra xem năm Y có phải năm nhuận hay không (chia hết cho 400, hoặc chia hết cho 4 nhưng không chia hết cho 100); in YES nếu đúng, ngược lại in NO."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương Y.",
        "outputDesc": "In ra YES nếu Y là năm nhuận, ngược lại in ra NO.",
        "constraints": "1 <= Y <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1901 <= Y <= 2099.",
            "Subtest 2 (60%): 1 <= Y <= 10^6, bao gồm cả các năm tròn thế kỷ.",
        ],
        "examples": [
            {
                "input": "2024",
                "explanation": (
                    "Năm 2024 chia hết cho 4 và không chia hết cho 100. "
                    "Theo quy tắc dương lịch thì 2024 là năm nhuận nên chương trình in YES."
                ),
            },
            {
                "input": "1900",
                "explanation": (
                    "Năm 1900 là năm tròn thế kỷ chia hết cho 100 nhưng không chia hết cho 400. "
                    "Do đó năm 1900 không phải năm nhuận và đáp án là NO."
                ),
            },
        ],
        "solution": (
            "# Đọc số năm Y và kiểm tra quy tắc năm nhuận dương lịch\n"
            "y = int(input())\n"
            "if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "y = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2024", 1),
            ("2025", 1),
            ("2000", 1),
            ("1996", 1),
            ("1900", 2),
            ("2100", 2),
            ("2400", 2),
            ("1", 2),
            ("4", 2),
            ("1000000", 2),
        ],
    },
    # 9. TG006
    {
        "id": "TG006",
        "title": "Khoảng cách giữa hai mốc giờ",
        "filename": "KHOANGPHUT.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Mỗi cuối tuần, gia đình bạn Đức Anh thường đi dạo từ công viên Biển Đông dọc theo bờ biển Mỹ Khê rồi quay về xem cầu Rồng phun lửa. "
            "Bố giao cho Đức Anh cầm sổ tay ghi lại thời điểm bắt đầu và thời điểm kết thúc của từng chặng vui chơi trong cùng một ngày để tính xem mỗi hoạt động kéo dài bao nhiêu phút. "
            "Vì hay bị nhầm khi mượn giờ sang phút, Đức Anh muốn lập trình công cụ tính thật chuẩn."
        ),
        "requirement": (
            "Cho hai mốc thời gian trong cùng một ngày là h1 giờ m1 phút và h2 giờ m2 phút, biết mốc thứ hai không sớm hơn mốc thứ nhất. "
            "Hãy tính khoảng thời gian giữa hai mốc tính theo đơn vị phút."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số tự nhiên h1 và m1 cách nhau bởi dấu cách. "
            "Dòng 2 ghi hai số tự nhiên h2 và m2 cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là số phút giữa hai mốc thời gian.",
        "constraints": "0 <= h1, h2 <= 23; 0 <= m1, m2 <= 59; mốc (h2, m2) không sớm hơn mốc (h1, m1).",
        "subtests": [
            "Subtest 1 (40%): h1 <= h2 và m1 <= m2.",
            "Subtest 2 (60%): Không có ràng buộc thêm (có thể m2 < m1 hoặc hai mốc trùng nhau).",
        ],
        "examples": [
            {
                "input": "7 15\n8 45",
                "explanation": (
                    "Từ 7 giờ 15 phút đến 8 giờ 45 phút chênh lệch đúng 1 giờ và 30 phút. "
                    "Đổi 1 giờ thành 60 phút rồi cộng thêm 30 phút ta được 90 phút."
                ),
            },
            {
                "input": "13 50\n16 10",
                "explanation": (
                    "Từ 13 giờ 50 phút đến 14 giờ là 10 phút, sau đó thêm 2 giờ 10 phút nữa để đến 16 giờ 10 phút. "
                    "Tổng cộng khoảng thời gian giữa hai mốc là 140 phút."
                ),
            },
        ],
        "solution": (
            "# Đọc hai mốc thời gian trong ngày\n"
            "h1, m1 = map(int, input().split())\n"
            "h2, m2 = map(int, input().split())\n"
            "tong1 = h1 * 60 + m1\n"
            "tong2 = h2 * 60 + m2\n"
            "print(tong2 - tong1)"
        ),
        "starterCode": (
            "h1, m1 = map(int, input().split())\n"
            "h2, m2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7 15\n8 45", 1),
            ("10 10\n12 25", 1),
            ("0 0\n5 30", 1),
            ("14 0\n14 45", 1),
            ("13 50\n16 10", 2),
            ("9 59\n10 0", 2),
            ("12 30\n12 30", 2),
            ("0 0\n23 59", 2),
            ("6 45\n21 15", 2),
            ("22 55\n23 5", 2),
        ],
    },
    # 10. TG007
    {
        "id": "TG007",
        "title": "Ngày thứ mấy trong năm",
        "filename": "NGAYTRONGNAM.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên góc học tập của bạn Hoàng Nam ở phường Sơn Trà có cuốn lịch để bàn ghi chép kế hoạch đọc sách suốt cả năm. "
            "Nam đặt mục tiêu mỗi ngày đọc ít nhất mười trang sách và luôn muốn biết một ngày bất kỳ trong năm là ngày thứ bao nhiêu kể từ ngày đầu năm mới mùng 1 tháng 1. "
            "Do số ngày của các tháng không giống nhau và tháng Hai thay đổi vào năm nhuận, Nam muốn viết chương trình tính thật chính xác."
        ),
        "requirement": (
            "Cho một ngày hợp lệ gồm ba số nguyên dương D (ngày), M (tháng) và Y (năm). "
            "Hãy tính xem ngày D/M/Y là ngày thứ bao nhiêu trong năm Y, biết rằng ngày 1/1 là ngày thứ 1 và có xét năm nhuận dương lịch."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số nguyên dương D, M, Y cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là thứ tự của ngày đó trong năm Y.",
        "constraints": "1 <= Y <= 10^6; 1 <= M <= 12; ngày D/M/Y luôn hợp lệ theo dương lịch.",
        "subtests": [
            "Subtest 1 (40%): Năm Y không phải năm nhuận.",
            "Subtest 2 (60%): Bao gồm cả năm nhuận, năm thường và các năm tròn thế kỷ.",
        ],
        "examples": [
            {
                "input": "1 3 2024",
                "explanation": (
                    "Năm 2024 là năm nhuận nên tháng Một có 31 ngày và tháng Hai có 29 ngày. "
                    "Cộng thêm 1 ngày của tháng Ba cho biết ngày 1/3/2024 là ngày thứ 61 trong năm."
                ),
            },
            {
                "input": "15 2 2025",
                "explanation": (
                    "Trước tháng Hai chỉ có tháng Một gồm đủ 31 ngày. "
                    "Thêm 15 ngày của tháng Hai ta thu được ngày 15/2/2025 là ngày thứ 46 trong năm."
                ),
            },
        ],
        "solution": (
            "# Đọc ngày, tháng, năm hợp lệ\n"
            "d, m, y = map(int, input().split())\n"
            "ngay_thang = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):\n"
            "    ngay_thang[2] = 29\n"
            "thu_tu = d\n"
            "for thang in range(1, m):\n"
            "    thu_tu = thu_tu + ngay_thang[thang]\n"
            "print(thu_tu)"
        ),
        "starterCode": (
            "d, m, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("15 2 2025", 1),
            ("1 1 2023", 1),
            ("31 12 2025", 1),
            ("1 3 2023", 1),
            ("1 3 2024", 2),
            ("29 2 2024", 2),
            ("31 12 2024", 2),
            ("1 3 1900", 2),
            ("1 3 2000", 2),
            ("31 12 400000", 2),
        ],
    },
    # 11. TG008
    {
        "id": "TG008",
        "title": "Tổng thời gian chạy tiếp sức",
        "filename": "CHAYTIEPSUC.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại Hội khỏe Phù Đổng phường Cẩm Lệ, đội tuyển chạy tiếp sức của Trường Tiểu học Huỳnh Ngọc Huệ gồm nhiều vận động viên nhí lần lượt chuyền gậy trên sân vận động. "
            "Thầy giáo thể dục bấm đồng hồ riêng từng chặng để ghi nhận thời gian chạy của mỗi bạn theo phút và giây. "
            "Sau khi lượt thi kết thúc, thầy muốn cộng dồn thành tích của cả đội rồi đổi gọn sang giờ, phút và giây để đối chiếu với thành tích của các trường bạn."
        ),
        "requirement": (
            "Cho số lượng thành viên N và thời gian chạy của từng bạn gồm m_i phút và s_i giây. "
            "Hãy tính tổng thời gian hoàn thành của cả đội và in ra theo định dạng gồm ba số nguyên: giờ, phút (0 đến 59) và giây (0 đến 59)."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N là số thành viên trong đội. "
            "N dòng tiếp theo, mỗi dòng ghi hai số tự nhiên m_i và s_i cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một dòng duy nhất gồm 3 số tự nhiên cách nhau bởi dấu cách: số giờ, số phút và số giây.",
        "constraints": "1 <= N <= 10^4; 0 <= m_i <= 59; 0 <= s_i <= 59.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "3\n12 40\n25 35\n23 15",
                "explanation": (
                    "Tổng số phút riêng là 60 phút và tổng số giây riêng là 90 giây, tương đương 1 phút 30 giây. "
                    "Gộp lại cả đội chạy hết 61 phút 30 giây, tức đúng 1 giờ 1 phút 30 giây."
                ),
            },
            {
                "input": "2\n15 50\n14 25",
                "explanation": (
                    "Hai bạn chạy tổng cộng 29 phút và 75 giây. "
                    "Đổi 75 giây thành 1 phút 15 giây rồi cộng vào 29 phút thu được 0 giờ 30 phút 15 giây."
                ),
            },
        ],
        "solution": (
            "# Đọc số thành viên và cộng dồn tổng số giây của cả đội\n"
            "n = int(input())\n"
            "tong_giay = 0\n"
            "for i in range(n):\n"
            "    m, s = map(int, input().split())\n"
            "    tong_giay = tong_giay + m * 60 + s\n"
            "gio = tong_giay // 3600\n"
            "con_lai = tong_giay % 3600\n"
            "phut = con_lai // 60\n"
            "giay = con_lai % 60\n"
            "print(gio, phut, giay)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Đọc N dòng tiếp theo và viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3\n12 40\n25 35\n23 15", 1),
            ("2\n15 50\n14 25", 1),
            ("1\n0 45", 1),
            ("4\n15 0\n15 0\n15 0\n15 0", 1),
            ("1\n59 59", 2),
            ("3\n0 0\n0 0\n0 0", 2),
            ("5\n59 59\n59 59\n59 59\n59 59\n59 59", 2),
            (_gen_tg008(60), 2),
            (_gen_tg008(250), 2),
            (_gen_tg008(600), 2),
        ],
    },
    # 12. TG009
    {
        "id": "TG009",
        "title": "Đếm năm nhuận trong đoạn",
        "filename": "DEMNAMNHUAN.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Câu lạc bộ Thiên văn nhí ở Trường Tiểu học Huỳnh Ngọc Huệ đang làm dự án biên niên sử lịch mặt trời trải dài qua hàng tỷ năm giả tưởng trong tương lai. "
            "Nhóm của bạn Đăng Khoa muốn đếm thật nhanh xem từ năm A đến năm B theo dương lịch có tất cả bao nhiêu năm nhuận. "
            "Vì khoảng thời gian có thể kéo dài tới nghìn tỷ năm nên việc kiểm tra lần lượt từng năm một sẽ quá chậm, Khoa cần một cách tính tức thời."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B với A <= B. "
            "Hãy đếm xem trong đoạn từ năm A đến năm B (tính cả năm A và năm B) có bao nhiêu năm nhuận theo dương lịch."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là số lượng năm nhuận trong đoạn [A, B].",
        "constraints": "1 <= A <= B <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= B <= 10^5.",
            "Subtest 2 (60%): 1 <= A <= B <= 10^12.",
        ],
        "examples": [
            {
                "input": "2000 2024",
                "explanation": (
                    "Trong đoạn từ năm 2000 đến năm 2024 có các năm nhuận là 2000, 2004, 2008, 2012, 2016, 2020 và 2024. "
                    "Đếm đủ danh sách đó ta có tất cả 7 năm nhuận."
                ),
            },
            {
                "input": "1896 1908",
                "explanation": (
                    "Các năm chia hết cho 4 trong đoạn gồm 1896, 1900, 1904 và 1908. "
                    "Vì năm 1900 chia hết cho 100 nhưng không chia hết cho 400 nên không phải năm nhuận, còn lại đúng 3 năm nhuận."
                ),
            },
        ],
        "solution": (
            "# Đọc hai mốc năm A và B, dùng công thức đếm năm nhuận trong [1, X]\n"
            "a, b = map(int, input().split())\n"
            "x = a - 1\n"
            "dem_b = b // 4 - b // 100 + b // 400\n"
            "dem_a = x // 4 - x // 100 + x // 400\n"
            "print(dem_b - dem_a)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2000 2024", 1),
            ("1896 1908", 1),
            ("1 4", 1),
            ("1900 1900", 1),
            ("2000 2000", 2),
            ("1 400", 2),
            ("1 1000000", 2),
            ("1000000000 2000000000", 2),
            ("1 1000000000000", 2),
            ("999999999900 1000000000000", 2),
        ],
    },
    # 13. TG010
    {
        "id": "TG010",
        "title": "Ngày tháng sau K ngày",
        "filename": "CONGKNGAY.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Vườn sinh học mini của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê vừa gieo thử nghiệm nhiều giống cây hoa mới từ vùng đất Hòa Vang. "
            "Mỗi luống hoa đều có bảng ghi rõ ngày gieo hạt và số ngày K cần chăm sóc cho tới lúc thu hoạch hoặc nở rộ. "
            "Bạn Phương Uyên phụ trách theo dõi lịch tưới cây muốn nhập ngày gieo cùng số ngày K để máy tính báo ngay ngày, tháng, năm chính xác sau đúng K ngày nữa."
        ),
        "requirement": (
            "Cho một ngày hợp lệ D, M, Y theo dương lịch và số nguyên dương K. "
            "Hãy tìm ngày, tháng, năm của thời điểm sau đúng K ngày kể từ ngày D/M/Y (có tính chính xác số ngày từng tháng và năm nhuận)."
        ),
        "inputDesc": (
            "Dòng 1 ghi ba số nguyên dương D, M, Y cách nhau bởi dấu cách. "
            "Dòng 2 ghi số nguyên dương K."
        ),
        "outputDesc": "Một dòng duy nhất gồm ba số nguyên dương D2, M2, Y2 cách nhau bởi dấu cách.",
        "constraints": "1 <= Y <= 10^5; 1 <= K <= 10^5; ngày D/M/Y luôn hợp lệ.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 365.",
            "Subtest 2 (60%): 1 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "27 2 2024\n5",
                "explanation": (
                    "Năm 2024 là năm nhuận nên tháng Hai có 29 ngày, vì vậy thêm 2 ngày nữa sẽ tới 29/2/2024. "
                    "Còn lại 3 ngày bước sang tháng Ba, dẫn tới mốc ngày 3 tháng 3 năm 2024."
                ),
            },
            {
                "input": "25 12 2025\n10",
                "explanation": (
                    "Tháng Mười Hai có 31 ngày nên từ ngày 25 đến hết năm còn đúng 6 ngày. "
                    "Bốn ngày còn lại sang đầu năm mới 2026 nên thời điểm cần tìm là ngày 4 tháng 1 năm 2026."
                ),
            },
        ],
        "solution": (
            "# Đọc ngày ban đầu và số ngày K cần cộng thêm\n"
            "d, m, y = map(int, input().split())\n"
            "k = int(input())\n"
            "ngay_thang = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "while k > 0:\n"
            "    so_ngay = ngay_thang[m]\n"
            "    if m == 2 and ((y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)):\n"
            "        so_ngay = 29\n"
            "    con_lai = so_ngay - d\n"
            "    if k <= con_lai:\n"
            "        d = d + k\n"
            "        k = 0\n"
            "    else:\n"
            "        k = k - (con_lai + 1)\n"
            "        d = 1\n"
            "        m = m + 1\n"
            "        if m > 12:\n"
            "            m = 1\n"
            "            y = y + 1\n"
            "print(d, m, y)"
        ),
        "starterCode": (
            "d, m, y = map(int, input().split())\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("27 2 2024\n5", 1),
            ("25 12 2025\n10", 1),
            ("28 2 1900\n1", 1),
            ("28 2 2000\n1", 1),
            ("29 2 2024\n365", 2),
            ("1 1 2024\n366", 2),
            ("31 12 1999\n1000", 2),
            ("15 8 2025\n10000", 2),
            ("1 1 2000\n100000", 2),
            ("28 2 2096\n100000", 2),
        ],
    },
    # 14. DL005
    {
        "id": "DL005",
        "title": "Phần tử vượt trung bình",
        "filename": "VUOTTRUNGBINH.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong tuần lễ thu gom giấy vụn làm Kế hoạch nhỏ ở Trường Tiểu học Huỳnh Ngọc Huệ, mỗi lớp đều cân số lượng giấy đóng góp và ghi vào bảng tổng hợp của liên đội. "
            "Cô phụ trách muốn tuyên dương riêng những lớp đóng góp vượt hẳn mức trung bình chung của toàn trường. "
            "Bạn Hải Đăng được giao kiểm tra danh sách số cân nặng này và cần tính thật chính xác mà không bị sai lệch do làm tròn số thập phân."
        ),
        "requirement": (
            "Cho danh sách gồm N số tự nhiên. "
            "Hãy đếm xem có bao nhiêu phần tử trong danh sách lớn hơn hẳn giá trị trung bình cộng của cả N phần tử đó."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là số phần tử lớn hơn hẳn trung bình cộng của danh sách.",
        "constraints": "1 <= N <= 10^5; mỗi phần tử là số tự nhiên không vượt quá 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50 và mỗi phần tử không quá 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5 và mỗi phần tử không quá 10^9.",
        ],
        "examples": [
            {
                "input": "5\n4 8 6 10 2",
                "explanation": (
                    "Tổng của năm số là 30 nên giá trị trung bình cộng bằng 6. "
                    "Trong danh sách chỉ có hai số lớn hơn hẳn 6 là 8 và 10, vì vậy số đếm là 2."
                ),
            },
            {
                "input": "4\n5 9 9 9",
                "explanation": (
                    "Tổng bốn số bằng 32, suy ra trung bình cộng đúng bằng 8. "
                    "Có ba phần tử cùng bằng 9 đều lớn hơn 8 nên đáp số là 3."
                ),
            },
        ],
        "solution": (
            "# Đọc danh sách và tính tổng các phần tử\n"
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "tong = 0\n"
            "for x in ds:\n"
            "    tong = tong + x\n"
            "# Dùng phép nhân nguyên x * n > tong để tránh sai số số thực\n"
            "dem = 0\n"
            "for x in ds:\n"
            "    if x * n > tong:\n"
            "        dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n4 8 6 10 2", 1),
            ("4\n5 9 9 9", 1),
            ("1\n100", 1),
            ("4\n7 7 7 7", 1),
            ("3\n1 1 2", 2),
            ("5\n0 0 0 0 1", 2),
            ("4\n1000000000 1000000000 1000000000 999999999", 2),
            ("400\n" + _gen_dl_seq(400, 1000), 2),
            ("800\n" + _gen_dl_seq(800, 100000), 2),
            ("1000\n" + _gen_dl_seq(1000, 1000000000), 2),
        ],
    },
    # 15. DL006
    {
        "id": "DL006",
        "title": "Giá trị lớn nhất và lớn nhì",
        "filename": "LONNHATNHI.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Cuộc thi vẽ tranh về cầu Sông Hàn và biển Đà Nẵng tại Trường Tiểu học Huỳnh Ngọc Huệ vừa khép lại với rất nhiều tác phẩm đẹp được ban giám khảo chấm điểm. "
            "Để công bố hai mức điểm cao nhất tương ứng với giải Nhất và giải Nhì, thầy giáo cần biết mức điểm lớn nhất và mức điểm lớn thứ hai khác hẳn mức điểm lớn nhất. "
            "Lưu ý rằng có thể nhiều bạn cùng đạt điểm cao nhất, nhưng mức điểm giải Nhì vẫn phải nhỏ hơn mức điểm giải Nhất."
        ),
        "requirement": (
            "Cho danh sách gồm N số tự nhiên, biết rằng trong danh sách luôn có ít nhất hai giá trị khác nhau. "
            "Hãy tìm giá trị lớn nhất và giá trị lớn thứ nhì (phân biệt với giá trị lớn nhất) rồi in ra trên cùng một dòng."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một dòng duy nhất ghi hai số tự nhiên cách nhau bởi dấu cách: giá trị lớn nhất và giá trị lớn thứ nhì.",
        "constraints": "2 <= N <= 10^5; mỗi phần tử là số tự nhiên không quá 10^9; luôn có ít nhất 2 giá trị phân biệt.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6\n4 9 7 9 3 8",
                "explanation": (
                    "Giá trị lớn nhất xuất hiện trong dãy là 9 (có hai lần xuất hiện). "
                    "Trong các số nhỏ hơn hẳn 9 gồm 4, 7, 3 và 8 thì số lớn nhất là 8, nên hai số cần tìm là 9 và 8."
                ),
            },
            {
                "input": "5\n12 5 12 12 1",
                "explanation": (
                    "Số lớn nhất trong dãy là 12 dù lặp lại ba lần. "
                    "Bỏ qua các số 12, hai giá trị còn lại là 5 và 1 nên giá trị lớn thứ nhì là 5, cho cặp 12 và 5."
                ),
            },
        ],
        "solution": (
            "# Duyệt một lần để tìm giá trị lớn nhất và lớn nhì phân biệt\n"
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "max1 = -1\n"
            "max2 = -1\n"
            "for x in ds:\n"
            "    if x > max1:\n"
            "        max2 = max1\n"
            "        max1 = x\n"
            "    elif x < max1 and x > max2:\n"
            "        max2 = x\n"
            "print(max1, max2)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6\n4 9 7 9 3 8", 1),
            ("5\n12 5 12 12 1", 1),
            ("2\n0 1", 1),
            ("2\n100 0", 1),
            ("5\n10 10 10 10 9", 2),
            ("5\n9 10 10 10 10", 2),
            ("6\n1000000000 999999999 1000000000 0 5 999999998", 2),
            ("400\n" + _gen_dl_seq(400, 5000), 2),
            ("700\n" + _gen_dl_seq(700, 1000000), 2),
            ("1000\n" + _gen_dl_seq(1000, 1000000000), 2),
        ],
    },
    # 16. DL007
    {
        "id": "DL007",
        "title": "Đoạn tăng liên tiếp dài nhất",
        "filename": "DOANTANGDAI.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong kỳ nghỉ hè, bạn Tuấn Kiệt ghi lại số bước chân đi bộ thể dục của mình vào mỗi buổi sáng dọc đường Bạch Đằng ven sông Hàn. "
            "Kiệt rất vui mỗi khi thấy phong độ của bản thân tiến bộ đều đặn, tức là ngày hôm sau đi được nhiều bước hơn hẳn ngày hôm trước. "
            "Nhìn vào bảng số liệu suốt nhiều ngày, Kiệt muốn biết chuỗi ngày liên tiếp có số bước tăng dần đều dài nhất của mình là bao nhiêu ngày."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Hãy tìm độ dài của đoạn con liên tiếp dài nhất gồm toàn các phần tử tăng chặt (mỗi phần tử đứng sau lớn hơn hẳn phần tử đứng ngay trước nó)."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là độ dài đoạn tăng chặt liên tiếp dài nhất.",
        "constraints": "1 <= N <= 10^5; mỗi phần tử là số tự nhiên không vượt quá 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "8\n3 5 7 2 4 6 9 1",
                "explanation": (
                    "Dãy có hai đoạn tăng chặt nổi bật là 3, 5, 7 (độ dài 3) và 2, 4, 6, 9 (độ dài 4). "
                    "Đoạn tăng chặt liên tiếp dài nhất có 4 phần tử nên đáp số là 4."
                ),
            },
            {
                "input": "6\n10 8 8 9 12 12",
                "explanation": (
                    "Hai số 8 đứng cạnh nhau và hai số 12 đứng cạnh nhau không tính là tăng chặt. "
                    "Đoạn tăng chặt dài nhất là 8, 9, 12 gồm đúng 3 phần tử."
                ),
            },
        ],
        "solution": (
            "# Duyệt qua dãy và cập nhật độ dài đoạn tăng chặt liên tiếp hiện tại\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "hien_tai = 1\n"
            "toi_da = 1\n"
            "for i in range(1, n):\n"
            "    if a[i] > a[i - 1]:\n"
            "        hien_tai = hien_tai + 1\n"
            "        if hien_tai > toi_da:\n"
            "            toi_da = hien_tai\n"
            "    else:\n"
            "        hien_tai = 1\n"
            "print(toi_da)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("8\n3 5 7 2 4 6 9 1", 1),
            ("6\n10 8 8 9 12 12", 1),
            ("1\n50", 1),
            ("5\n9 7 5 3 1", 1),
            ("5\n4 4 4 4 4", 2),
            ("10\n1 2 3 4 5 6 7 8 9 10", 2),
            ("12\n5 6 7 7 8 9 10 11 2 3 4 5", 2),
            ("500\n" + _join_nums(list(range(1, 201)) + list(range(300, 100, -1)) + list(range(10, 110))), 2),
            ("800\n" + _gen_dl_seq(800, 1000), 2),
            ("1000\n" + _join_nums([(i % 73) * 10 + (i // 73) for i in range(1000)]), 2),
        ],
    },
    # 17. DL008
    {
        "id": "DL008",
        "title": "Xoay vòng trái danh sách",
        "filename": "XOAYVONGTRAI.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Ở buổi sinh hoạt ngoài trời tại Công viên 29 tháng 3, các bạn học sinh xếp thành một hàng dài cầm bảng số thứ tự để chơi trò luân phiên chuyển vị trí. "
            "Mỗi tiếng còi vang lên, bạn đứng đầu hàng sẽ chạy xuống đứng ở cuối hàng và tất cả các bạn phía sau đồng loạt nhích lên một bước. "
            "Biết đội chơi thực hiện đúng K tiếng còi liên tiếp, bạn Minh Thư muốn dự đoán ngay thứ tự mới của cả hàng mà không cần chạy thử từng lượt."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên và số tự nhiên K. "
            "Hãy xoay vòng trái dãy đi K vị trí (mỗi bước đưa phần tử đầu dãy về cuối dãy) và in dãy kết quả trên một dòng."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số tự nhiên N và K cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một dòng duy nhất gồm N số tự nhiên sau khi xoay vòng trái K vị trí, cách nhau bởi dấu cách.",
        "constraints": "1 <= N <= 10^4; 0 <= K <= 10^9; mỗi phần tử không quá 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50 và 0 <= K <= 50.",
            "Subtest 2 (60%): 1 <= N <= 10^4 và 0 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 2\n10 20 30 40 50",
                "explanation": (
                    "Sau lượt đầu số 10 chuyển xuống cuối thành 20, 30, 40, 50, 10. "
                    "Sau lượt thứ hai số 20 tiếp tục chuyển xuống cuối tạo thành dãy 30 40 50 10 20."
                ),
            },
            {
                "input": "4 7\n1 2 3 4",
                "explanation": (
                    "Cứ sau 4 lượt xoay thì dãy bốn phần tử lại trở về đúng trạng thái ban đầu. "
                    "Vì 7 chia 4 dư 3 nên xoay 7 bước giống hệt xoay 3 bước, cho ra 4 1 2 3."
                ),
            },
        ],
        "solution": (
            "# Đọc N, K và rút gọn số bước xoay theo phần dư cho N\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "buoc = k % n\n"
            "kq = a[buoc:] + a[:buoc]\n"
            "out = []\n"
            "for x in kq:\n"
            "    out.append(str(x))\n"
            "print(' '.join(out))"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 2\n10 20 30 40 50", 1),
            ("4 7\n1 2 3 4", 1),
            ("5 0\n9 8 7 6 5", 1),
            ("1 10\n42", 1),
            ("6 6\n11 22 33 44 55 66", 2),
            ("7 1000000000\n3 1 4 1 5 9 2", 2),
            ("10 999999999\n10 20 30 40 50 60 70 80 90 100", 2),
            ("200 123456789\n" + _join_nums(range(1, 201)), 2),
            ("500 1000000000\n" + _gen_dl_seq(500, 10000), 2),
            ("800 987654321\n" + _gen_dl_seq(800, 100000), 2),
        ],
    },
    # 18. DL009
    {
        "id": "DL009",
        "title": "Tổng đoạn K phần tử lớn nhất",
        "filename": "TONGDOANK.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dọc theo tuyến đường đi bộ gần chợ Hàn, ban tổ chức lễ hội ẩm thực Đà Nẵng bố trí N gian hàng liên tiếp nhau và ghi lại số lượt khách ghé thăm mỗi gian trong buổi tối khai mạc. "
            "Nhóm tình nguyện viên nhí của bạn Gia Bảo được chọn phụ trách đúng K gian hàng đứng sát cạnh nhau để phát tờ rơi hướng dẫn phân loại rác. "
            "Bảo muốn chọn đoạn K gian hàng liên tiếp có tổng lượng khách lớn nhất để hoạt động tuyên truyền đạt hiệu quả cao nhất."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên và số nguyên dương K (1 <= K <= N). "
            "Hãy tìm tổng lớn nhất có thể của một đoạn gồm đúng K phần tử đứng liên tiếp nhau trong dãy."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là tổng lớn nhất của đoạn K phần tử liên tiếp.",
        "constraints": "1 <= K <= N <= 10^5; mỗi phần tử là số tự nhiên không vượt quá 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 500.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 3\n2 5 1 8 3 4",
                "explanation": (
                    "Bốn đoạn gồm 3 số liên tiếp lần lượt có tổng là 2+5+1=8, 5+1+8=14, 1+8+3=12 và 8+3+4=15. "
                    "Giá trị lớn nhất trong các tổng này là 15."
                ),
            },
            {
                "input": "5 2\n7 4 9 8 2",
                "explanation": (
                    "Các cặp hai số đứng cạnh nhau có tổng lần lượt bằng 11, 13, 17 và 10. "
                    "Đoạn gồm 9 và 8 đạt tổng cao nhất bằng 17."
                ),
            },
        ],
        "solution": (
            "# Dùng kỹ thuật cửa sổ trượt kích thước K để tính nhanh trong O(N)\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "tong = 0\n"
            "for i in range(k):\n"
            "    tong = tong + a[i]\n"
            "lon_nhat = tong\n"
            "for i in range(k, n):\n"
            "    tong = tong + a[i] - a[i - k]\n"
            "    if tong > lon_nhat:\n"
            "        lon_nhat = tong\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 3\n2 5 1 8 3 4", 1),
            ("5 2\n7 4 9 8 2", 1),
            ("5 1\n3 9 2 8 4", 1),
            ("4 4\n10 20 30 40", 1),
            ("6 3\n0 0 0 0 0 0", 2),
            ("5 3\n1000000000 1000000000 1000000000 1 1", 2),
            ("500 50\n" + _gen_dl_seq(500, 10000), 2),
            ("800 100\n" + _gen_dl_seq(800, 100000), 2),
            ("1000 250\n" + _gen_dl_seq(1000, 1000000), 2),
            ("1000 1\n" + _gen_dl_seq(1000, 1000000000), 2),
        ],
    },
    # 19. DL010
    {
        "id": "DL010",
        "title": "Đếm cặp có tổng bằng S",
        "filename": "CAPTONGS.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong hội chợ trao đổi đồ chơi cũ gây quỹ tặng bạn vùng cao Hòa Bắc, bàn trưng bày của lớp bạn Ngọc Hân có N món đồ chơi, mỗi món được dán một phiếu điểm nguyên dương. "
            "Ban tổ chức mở chương trình ưu đãi cho phép người tham gia chọn đúng hai món khác nhau sao cho tổng điểm của hai món bằng đúng con số may mắn S. "
            "Ngọc Hân muốn biết có tất cả bao nhiêu cách ghép cặp hai món như vậy từ danh sách hiện có."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N và số nguyên dương S. "
            "Hãy đếm số cặp chỉ số (i, j) thỏa mãn 1 <= i < j <= N và a_i + a_j = S."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và S cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là số cặp phần tử có tổng đúng bằng S.",
        "constraints": "2 <= N <= 10^5; 1 <= S <= 10^9; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 10\n3 7 5 5 2 8",
                "explanation": (
                    "Các cặp vị trí có tổng hai phần tử đúng bằng 10 gồm (3, 7), (5, 5) và (2, 8). "
                    "Tổng cộng có 3 cặp thỏa mãn điều kiện bài toán."
                ),
            },
            {
                "input": "5 8\n4 4 4 2 6",
                "explanation": (
                    "Ba số 4 ở ba vị trí đầu tạo được 3 cặp khác nhau cùng có tổng bằng 8. "
                    "Ngoài ra cặp (2, 6) cũng có tổng bằng 8 nên tổng số cặp là 4."
                ),
            },
        ],
        "solution": (
            "# Dùng từ điển lưu số lần xuất hiện của các số đã duyệt trước đó\n"
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "dem_so = {}\n"
            "ket_qua = 0\n"
            "for x in a:\n"
            "    can_tim = s - x\n"
            "    if can_tim in dem_so:\n"
            "        ket_qua = ket_qua + dem_so[can_tim]\n"
            "    if x in dem_so:\n"
            "        dem_so[x] = dem_so[x] + 1\n"
            "    else:\n"
            "        dem_so[x] = 1\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 10\n3 7 5 5 2 8", 1),
            ("5 8\n4 4 4 2 6", 1),
            ("4 100\n1 2 3 4", 1),
            ("2 5\n2 3", 1),
            ("10 10\n5 5 5 5 5 5 5 5 5 5", 2),
            ("6 1000000000\n500000000 500000000 1 999999999 250000000 750000000", 2),
            ("400 100\n" + _gen_dl_pos_seq(400, 120), 2),
            ("700 250\n" + _gen_dl_pos_seq(700, 300), 2),
            ("1000 500\n" + _gen_dl_pos_seq(1000, 600), 2),
            ("1000 20\n" + _join_nums([10] * 1000), 2),
        ],
    },
    # 20. DT005
    {
        "id": "DT005",
        "title": "Đếm hình chữ nhật theo chu vi",
        "filename": "HINHCHUNHAT.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại xưởng thủ công mỹ nghệ nhỏ gần làng đá Non Nước, chú thợ mộc tặng cho lớp bạn Thanh Tùng một sợi dây ruy băng có độ dài đúng bằng P đề-xi-mét để căng viền khung ảnh treo tường hình chữ nhật. "
            "Tùng muốn uốn sợi dây vừa khít thành khung hình chữ nhật có chiều dài và chiều rộng đều là số nguyên dương (hình vuông cũng được xem là hình chữ nhật đặc biệt). "
            "Hai khung chỉ khác nhau ở cách xoay ngang hay dựng dọc thì tính là một kiểu, em hãy giúp Tùng đếm số kiểu khung khác nhau."
        ),
        "requirement": (
            "Cho số nguyên dương chẵn P là chu vi của hình chữ nhật. "
            "Hãy đếm có bao nhiêu hình chữ nhật khác nhau có chu vi đúng bằng P và độ dài hai cạnh a, b là số nguyên dương (hai kích thước a x b và b x a chỉ tính một lần)."
        ),
        "inputDesc": "Một dòng duy nhất ghi số nguyên dương chẵn P.",
        "outputDesc": "Một số nguyên dương duy nhất là số hình chữ nhật đếm được.",
        "constraints": "4 <= P <= 10^6; P là số chẵn.",
        "subtests": [
            "Subtest 1 (40%): 4 <= P <= 100.",
            "Subtest 2 (60%): 4 <= P <= 10^6.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Chu vi bằng 12 nên tổng chiều rộng và chiều dài là 6. "
                    "Ba cặp cạnh nguyên dương không phân biệt thứ tự là (1, 5), (2, 4) và (3, 3), suy ra có 3 hình chữ nhật."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Nửa chu vi của hình chữ nhật là 10. "
                    "Các cặp hai cạnh thỏa mãn gồm (1, 9), (2, 8), (3, 7), (4, 6) và (5, 5), tất cả có 5 hình."
                ),
            },
        ],
        "solution": (
            "# Đọc chu vi chẵn P và tính nửa chu vi\n"
            "p = int(input())\n"
            "nua_chu_vi = p // 2\n"
            "so_hinh = nua_chu_vi // 2\n"
            "print(so_hinh)"
        ),
        "starterCode": (
            "p = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("12", 1),
            ("20", 1),
            ("4", 1),
            ("6", 1),
            ("8", 2),
            ("10", 2),
            ("100", 2),
            ("998", 2),
            ("123456", 2),
            ("1000000", 2),
        ],
    },
    # 21. DT006
    {
        "id": "DT006",
        "title": "Cách đổi tiền mệnh giá 10 và 20",
        "filename": "DOITIEN1020.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sáng Chủ nhật, mẹ đưa cho bạn Quỳnh Chi một số tiền N nghìn đồng đi mua dụng cụ học tập ở nhà sách đường Phan Châu Trinh. "
            "Để tiện trả tiền lẻ khi mua bút và vở, Quỳnh Chi nhờ cô thu ngân đổi số tiền đó thành các tờ tiền mệnh giá 10 nghìn đồng và 20 nghìn đồng. "
            "Chi chợt thắc mắc có tất cả bao nhiêu cách đổi khác nhau nếu có thể dùng chỉ một loại tờ hoặc kết hợp cả hai loại tờ tiền đó."
        ),
        "requirement": (
            "Cho số nguyên dương N chia hết cho 10 biểu diễn số tiền N nghìn đồng. "
            "Hãy đếm xem có bao nhiêu cách đổi N nghìn đồng thành các tờ 10 nghìn đồng và 20 nghìn đồng (số tờ mỗi loại là số tự nhiên lớn hơn hoặc bằng 0)."
        ),
        "inputDesc": "Một dòng duy nhất ghi số nguyên dương N (N chia hết cho 10).",
        "outputDesc": "Một số nguyên dương duy nhất là số cách đổi tiền khác nhau.",
        "constraints": "10 <= N <= 10^8; N chia hết cho 10.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1000.",
            "Subtest 2 (60%): 10 <= N <= 10^8.",
        ],
        "examples": [
            {
                "input": "50",
                "explanation": (
                    "Với 50 nghìn đồng ta có thể đổi theo ba cách: 0 tờ 20k và 5 tờ 10k; 1 tờ 20k và 3 tờ 10k; hoặc 2 tờ 20k và 1 tờ 10k. "
                    "Như vậy có tất cả 3 cách đổi hợp lệ."
                ),
            },
            {
                "input": "100",
                "explanation": (
                    "Số tờ 20 nghìn có thể chọn bất kỳ giá trị nào từ 0 đến 5 tờ, phần tiền còn lại dùng đúng số tờ 10 nghìn tương ứng. "
                    "Tính cả trường hợp không dùng tờ 20 nghìn nào thì có tổng cộng 6 cách."
                ),
            },
        ],
        "solution": (
            "# Đọc số tiền N nghìn đồng (chia hết cho 10)\n"
            "n = int(input())\n"
            "so_to_20_toi_da = n // 20\n"
            "so_cach = so_to_20_toi_da + 1\n"
            "print(so_cach)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("50", 1),
            ("100", 1),
            ("10", 1),
            ("20", 1),
            ("30", 2),
            ("990", 2),
            ("10000", 2),
            ("123450", 2),
            ("99999990", 2),
            ("100000000", 2),
        ],
    },
    # 22. DT007
    {
        "id": "DT007",
        "title": "Đếm cặp có tích chẵn",
        "filename": "CAPTICHCHAN.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong giờ học ngoại khóa tại Trường Tiểu học Huỳnh Ngọc Huệ, thầy giáo phát cho N bạn học sinh mỗi bạn một tấm thẻ mang một số tự nhiên. "
            "Hai bạn bất kỳ có thể bắt cặp với nhau để nhân hai số trên thẻ của mình lại; cặp nào tạo ra tích là một số chẵn sẽ nhận được một ngôi sao thưởng. "
            "Bạn Anh Quân muốn tính trước có bao nhiêu cặp bạn khác nhau có thể nhận ngôi sao thưởng từ danh sách thẻ số đã phát."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Hãy đếm số cặp vị trí (i, j) với 1 <= i < j <= N sao cho tích a_i * a_j là một số chẵn."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là số cặp phần tử có tích là số chẵn.",
        "constraints": "2 <= N <= 10^5; mỗi phần tử là số tự nhiên không vượt quá 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4\n2 3 4 5",
                "explanation": (
                    "Trong sáu cặp số có thể chọn từ 2, 3, 4 và 5, chỉ duy nhất cặp (3, 5) cho tích lẻ bằng 15. "
                    "Năm cặp còn lại đều có tích là số chẵn nên số đếm bằng 5."
                ),
            },
            {
                "input": "5\n1 3 5 6 7",
                "explanation": (
                    "Dãy chỉ có đúng một số chẵn là 6 và bốn số lẻ là 1, 3, 5, 7. "
                    "Để tích chẵn thì bắt buộc phải chọn số 6 ghép với một trong bốn số lẻ kia, tạo thành 4 cặp."
                ),
            },
        ],
        "solution": (
            "# Đếm số lượng số chẵn và số lẻ trong danh sách\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "chan = 0\n"
            "le = 0\n"
            "for x in a:\n"
            "    if x % 2 == 0:\n"
            "        chan = chan + 1\n"
            "    else:\n"
            "        le = le + 1\n"
            "# Cặp (chẵn, chẵn) hoặc (chẵn, lẻ) đều cho tích chẵn\n"
            "ket_qua = chan * (chan - 1) // 2 + chan * le\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\n2 3 4 5", 1),
            ("5\n1 3 5 6 7", 1),
            ("4\n1 3 5 7", 1),
            ("4\n0 2 4 6", 1),
            ("2\n0 9", 2),
            ("6\n1000000000 999999999 0 1 2 3", 2),
            ("400\n" + _gen_dl_seq(400, 1000), 2),
            ("700\n" + _gen_dl_seq(700, 100000), 2),
            ("1000\n" + _join_nums([2 * i for i in range(1000)]), 2),
            ("1000\n" + _gen_dl_seq(1000, 1000000000), 2),
        ],
    },
    # 23. DT008
    {
        "id": "DT008",
        "title": "Lập số có ba chữ số khác nhau",
        "filename": "LAPSO3CS.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong gian hàng toán vui ở hội trại thiếu nhi phường Ngũ Hành Sơn, bạn Tường Vy nhận được K tấm thẻ nhựa in các chữ số hoàn toàn khác nhau từ 0 đến 9. "
            "Trò chơi yêu cầu ghép ba tấm thẻ bất kỳ thành một số tự nhiên có đúng ba chữ số sao cho ba chữ số đó đôi một khác nhau và chữ số hàng trăm phải khác 0. "
            "Vy muốn tính nhanh tổng số lượng số hợp lệ có thể lập được từ bộ thẻ được phát."
        ),
        "requirement": (
            "Cho số nguyên dương K và tập gồm K chữ số phân biệt thuộc từ 0 đến 9. "
            "Hãy đếm xem có thể lập được bao nhiêu số tự nhiên có đúng 3 chữ số đôi một khác nhau từ các chữ số đã cho (chữ số hàng trăm khác 0)."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương K. "
            "Dòng 2 ghi K chữ số phân biệt cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là số lượng số có 3 chữ số khác nhau lập được.",
        "constraints": "3 <= K <= 10; K chữ số đôi một khác nhau và nằm trong đoạn [0, 9].",
        "subtests": [
            "Subtest 1 (40%): Tập chữ số không chứa chữ số 0.",
            "Subtest 2 (60%): Tập chữ số có thể chứa chữ số 0.",
        ],
        "examples": [
            {
                "input": "3\n0 2 5",
                "explanation": (
                    "Chữ số hàng trăm không thể là 0 nên chỉ chọn được 2 hoặc 5. "
                    "Bốn số có ba chữ số khác nhau lập được gồm 205, 250, 502 và 520, tổng cộng 4 số."
                ),
            },
            {
                "input": "4\n1 3 5 7",
                "explanation": (
                    "Cả bốn chữ số đều khác 0 nên hàng trăm có 4 cách chọn, hàng chục có 3 cách và hàng đơn vị có 2 cách. "
                    "Nhân lại ta được 4 x 3 x 2 = 24 số."
                ),
            },
        ],
        "solution": (
            "# Đọc số lượng K và kiểm tra xem tập chữ số có chứa số 0 hay không\n"
            "k = int(input())\n"
            "cs = list(map(int, input().split()))\n"
            "co_khong = False\n"
            "for d in cs:\n"
            "    if d == 0:\n"
            "        co_khong = True\n"
            "if co_khong:\n"
            "    ket_qua = (k - 1) * (k - 1) * (k - 2)\n"
            "else:\n"
            "    ket_qua = k * (k - 1) * (k - 2)\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "k = int(input())\n"
            "cs = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\n1 3 5 7", 1),
            ("3\n1 2 3", 1),
            ("5\n2 4 6 8 9", 1),
            ("9\n1 2 3 4 5 6 7 8 9", 1),
            ("3\n0 2 5", 2),
            ("4\n0 1 2 3", 2),
            ("5\n9 0 4 7 2", 2),
            ("6\n5 8 1 0 3 6", 2),
            ("8\n0 1 2 3 4 5 6 7", 2),
            ("10\n0 1 2 3 4 5 6 7 8 9", 2),
        ],
    },
    # 24. DT009
    {
        "id": "DT009",
        "title": "Đếm bộ ba có tổng bằng N",
        "filename": "BOBA3SO.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị cho lễ hội hoa đăng bên cầu Thuận Phước, lớp bạn Hoàng Phúc dự định chia đúng N chiếc đèn giấy thành ba nhóm nhỏ đặt ở ba khu vực khác nhau. "
            "Mỗi nhóm phải có ít nhất một chiếc đèn và để không bị đếm trùng các cách chia giống nhau, Phúc luôn sắp xếp số lượng đèn của ba nhóm theo thứ tự không giảm từ ít nhất đến nhiều nhất. "
            "Với số lượng N có thể rất lớn, Phúc muốn tìm số cách chia thành ba phần hợp lệ thật nhanh."
        ),
        "requirement": (
            "Cho số nguyên dương N. "
            "Hãy đếm có bao nhiêu bộ ba số nguyên dương (a, b, c) thỏa mãn a + b + c = N và 1 <= a <= b <= c."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "Một số nguyên dương duy nhất là số lượng bộ ba (a, b, c) thỏa mãn.",
        "constraints": "3 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 10^4.",
            "Subtest 2 (60%): 3 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Với N = 6, các bộ ba số nguyên dương không giảm có tổng bằng 6 gồm (1, 1, 4), (1, 2, 3) và (2, 2, 2). "
                    "Do đó có tất cả 3 bộ ba hợp lệ."
                ),
            },
            {
                "input": "9",
                "explanation": (
                    "Khi N = 9, ta liệt kê được bảy bộ ba thỏa mãn là (1, 1, 7), (1, 2, 6), (1, 3, 5), (1, 4, 4), (2, 2, 5), (2, 3, 4) và (3, 3, 3). "
                    "Tổng số bộ ba đếm được là 7."
                ),
            },
        ],
        "solution": (
            "# Đọc N và áp dụng công thức nguyên chính xác cho số phân hoạch N thành 3 phần dương\n"
            "n = int(input())\n"
            "ket_qua = (n * n + 6) // 12\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6", 1),
            ("9", 1),
            ("3", 1),
            ("100", 1),
            ("4", 2),
            ("5", 2),
            ("9999", 2),
            ("1000000", 2),
            ("123456789011", 2),
            ("1000000000000", 2),
        ],
    },
    # 25. DT010
    {
        "id": "DT010",
        "title": "Đếm cặp có tích chia hết cho 6",
        "filename": "CAPTICHCHIA6.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi giao lưu câu lạc bộ Toán - Tin tiểu học tại Đà Nẵng, đội bạn Gia Linh được thử thách với hai thùng phiếu đánh số thứ tự liên tiếp. "
            "Thùng thứ nhất chứa các thẻ số từ 1 đến A và thùng thứ hai chứa các thẻ số từ 1 đến B. "
            "Mỗi lượt chơi rút một thẻ x ở thùng một và một thẻ y ở thùng hai; đội ghi điểm khi tích hai số chia hết cho 6. "
            "Vì A và B rất lớn, Linh muốn tính thật nhanh tổng số cặp ghi điểm."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B. "
            "Hãy đếm số cặp số nguyên dương (x, y) thỏa mãn 1 <= x <= A, 1 <= y <= B và tích x * y chia hết cho 6."
        ),
        "inputDesc": "Một dòng duy nhất ghi hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là số cặp (x, y) có tích chia hết cho 6.",
        "constraints": "1 <= A, B <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 500.",
            "Subtest 2 (60%): 1 <= A, B <= 10^9.",
        ],
        "examples": [
            {
                "input": "3 4",
                "explanation": (
                    "Với x từ 1 đến 3 và y từ 1 đến 4, các cặp có tích chia hết cho 6 gồm (2, 3), (3, 2) và (3, 4). "
                    "Tất cả có 3 cặp thỏa yêu cầu."
                ),
            },
            {
                "input": "6 6",
                "explanation": (
                    "Trong 36 cặp có thể tạo ra từ hai tập {1, 2, 3, 4, 5, 6}, có 9 cặp tích lẻ, 16 cặp tích không chia hết cho 3 và 4 cặp vừa lẻ vừa không chia hết cho 3. "
                    "Áp dụng quy tắc bù trừ ta tính được 36 - 9 - 16 + 4 = 15 cặp chia hết cho 6."
                ),
            },
        ],
        "solution": (
            "# Đọc A, B và dùng nguyên lý bù trừ cho tính chia hết cho 2 và 3\n"
            "a, b = map(int, input().split())\n"
            "tong_cap = a * b\n"
            "# Số cặp mà tích không chia hết cho 2 (cả x và y đều lẻ)\n"
            "le_a = (a + 1) // 2\n"
            "le_b = (b + 1) // 2\n"
            "khong_chia_2 = le_a * le_b\n"
            "# Số cặp mà tích không chia hết cho 3 (cả x và y đều không chia hết cho 3)\n"
            "k3_a = a - a // 3\n"
            "k3_b = b - b // 3\n"
            "khong_chia_3 = k3_a * k3_b\n"
            "# Số cặp mà tích vừa không chia hết cho 2 vừa không chia hết cho 3\n"
            "k23_a = a - a // 2 - a // 3 + a // 6\n"
            "k23_b = b - b // 2 - b // 3 + b // 6\n"
            "khong_chia_23 = k23_a * k23_b\n"
            "ket_qua = tong_cap - khong_chia_2 - khong_chia_3 + khong_chia_23\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4", 1),
            ("6 6", 1),
            ("1 1", 1),
            ("2 2", 1),
            ("5 5", 2),
            ("1 6", 2),
            ("123 456", 2),
            ("100000 100000", 2),
            ("999999999 1000000000", 2),
            ("1000000000 1000000000", 2),
        ],
    },
]
