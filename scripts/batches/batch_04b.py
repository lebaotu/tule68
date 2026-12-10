# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 4 - Phần 2: 25 bài gốc (XK018..XK023, TG018..TG023, DL017..DL023, DT017..DT022).
"""


def _join_nums(vals):
    return " ".join(str(v) for v in vals)


def _gen_mixed_str(length, seed=13):
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_ "
    out = []
    cur = seed
    for i in range(length):
        cur = (cur * 37 + 19) % len(alphabet)
        ch = alphabet[cur]
        if (i == 0 or i == length - 1) and ch == " ":
            ch = "A"
        out.append(ch)
    return "".join(out)


def _gen_lower_str(length, seed=17):
    out = []
    cur = seed
    for _ in range(length):
        cur = (cur * 41 + 11) % 26
        out.append(chr(ord("a") + cur))
    return "".join(out)


def _gen_vowel_rich_str(length, seed=23):
    pool = "aeiouaeiouaeioubcdfghklmnprst"
    out = []
    cur = seed
    for _ in range(length):
        cur = (cur * 53 + 7) % len(pool)
        out.append(pool[cur])
    return "".join(out)


def _gen_balanced_brackets(pairs, seed=31):
    # Tạo dãy ngoặc cân bằng hợp lệ độ dài 2 * pairs
    cur = seed
    stack = []
    out = []
    opened = 0
    while opened < pairs or stack:
        cur = (cur * 29 + 13) % 100
        if opened < pairs and (not stack or cur < 58):
            if cur % 2 == 0:
                out.append("(")
                stack.append(")")
            else:
                out.append("[")
                stack.append("]")
            opened += 1
        else:
            out.append(stack.pop())
    return "".join(out)


def _gen_alnum_lower(length, seed=19):
    pool = "abcdefghijklmnopqrstuvwxyz0123456789"
    out = []
    cur = seed
    for _ in range(length):
        cur = (cur * 47 + 29) % len(pool)
        out.append(pool[cur])
    return "".join(out)


def _gen_pos_arr(n, mod, mul=43, add=17, seed=11):
    res = []
    cur = seed
    for _ in range(n):
        cur = (cur * mul + add) % mod + 1
        res.append(cur)
    return _join_nums(res)


def _gen_nonneg_arr(n, mod, mul=59, add=23, seed=7):
    res = []
    cur = seed
    for _ in range(n):
        cur = (cur * mul + add) % mod
        res.append(cur)
    return _join_nums(res)


def _gen_sorted_arr(n, max_step=7, seed=5):
    res = []
    cur = seed
    val = 0
    for _ in range(n):
        cur = (cur * 31 + 13) % max_step
        val += cur
        res.append(val)
    return _join_nums(res)


def _gen_mountain_arr(up_len, down_len, start=2, seed=9):
    res = [start]
    cur = seed
    val = start
    for _ in range(up_len):
        cur = (cur * 23 + 7) % 5 + 1
        val += cur
        res.append(val)
    for _ in range(down_len):
        cur = (cur * 29 + 11) % 5 + 1
        val = max(0, val - cur)
        if val >= res[-1]:
            val = res[-1] - 1
        res.append(val)
    if min(res) < 0:
        shift = -min(res)
        res = [x + shift for x in res]
    return f"{len(res)}\n{_join_nums(res)}"


PROBLEMS = [
    # 1. XK018
    {
        "id": "XK018",
        "title": "Kiểm tra mật khẩu an toàn",
        "filename": "MATKHAUMANH.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Đầu năm học mới tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, thầy quản trị phòng máy hướng dẫn học sinh khối năm lập tài khoản luyện gõ phím trực tuyến. "
            "Để bảo vệ dữ liệu học tập của từng bạn trên hệ thống trường, thầy yêu cầu mật khẩu đăng ký phải đủ độ chắc chắn theo tiêu chuẩn an toàn cơ bản. "
            "Nhóm bạn Minh Nhật phải rà soát nhiều chuỗi mật khẩu thử nghiệm trước khi duyệt cấp tài khoản cho các lớp. "
            "Em hãy viết chương trình giúp nhóm đánh giá từng mật khẩu thật nhanh."
        ),
        "requirement": (
            "Cho một xâu ký tự S không chứa khoảng trắng. Một mật khẩu được xem là an toàn cấp tiểu học nếu đồng thời thỏa mãn bốn điều kiện: "
            "có độ dài tối thiểu 8 ký tự, chứa ít nhất một chữ cái tiếng Anh in hoa (A..Z), chứa ít nhất một chữ cái tiếng Anh in thường (a..z) và chứa ít nhất một chữ số (0..9). "
            "Hãy kiểm tra xem xâu S có phải là mật khẩu an toàn hay không."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu ký tự S không có khoảng trắng.",
        "outputDesc": "In ra YES nếu S là mật khẩu an toàn, ngược lại in ra NO.",
        "constraints": "1 <= độ dài S <= 1000; S chỉ gồm các ký tự ASCII in được và không chứa khoảng trắng.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không vượt quá 20 ký tự.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 1000 ký tự.",
        ],
        "examples": [
            {
                "input": "DaNang2026",
                "explanation": (
                    "Xâu DaNang2026 có độ dài bằng 10 ký tự nên đạt yêu cầu từ 8 ký tự trở lên. "
                    "Trong xâu có chữ in hoa như D và N, có chữ in thường như a, n, g và có các chữ số 2, 0, 6. "
                    "Vì đủ cả bốn tiêu chuẩn an toàn nên hệ thống xác nhận YES."
                ),
            },
            {
                "input": "danang2026",
                "explanation": (
                    "Xâu danang2026 gồm 10 ký tự, có đủ chữ cái in thường và các chữ số từ 0 đến 9. "
                    "Tuy nhiên toàn bộ xâu không hề xuất hiện bất kỳ chữ cái in hoa nào từ A đến Z. "
                    "Do thiếu một điều kiện bắt buộc nên xâu này bị đánh giá NO."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng ký tự để kiểm tra đủ chữ hoa, chữ thường và chữ số\n"
            "s = input().strip()\n"
            "co_hoa = False\n"
            "co_thuong = False\n"
            "co_so = False\n"
            "for ch in s:\n"
            "    if ch.isupper():\n"
            "        co_hoa = True\n"
            "    elif ch.islower():\n"
            "        co_thuong = True\n"
            "    elif ch.isdigit():\n"
            "        co_so = True\n"
            "if len(s) >= 8 and co_hoa and co_thuong and co_so:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("DaNang2026", 1),
            ("danang2026", 1),
            ("Ab12345", 1),
            ("SONTRA99", 1),
            ("HaiChau#", 2),
            ("Aa0!@#$%", 2),
            ("1234567890", 2),
            ("a" * 500 + "B" + "9" * 499, 2),
            ("a" * 500 + "b" * 499 + "9", 2),
            ("X" * 300 + "y" * 400 + "_" * 299 + "7", 2),
        ],
    },
    # 2. XK019
    {
        "id": "XK019",
        "title": "Đổi chữ hoa và chữ thường",
        "filename": "DOIKIEUCHU.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt báo tường mừng ngày Nhà giáo Việt Nam tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, lớp 5C gặp sự cố nhỏ khi gõ tiêu đề bài viết bằng máy tính. "
            "Do phím khóa chữ hoa bị bật nhầm suốt lúc nhập liệu nên mọi chữ cái hoa và thường trên bảng hiệu đều bị đảo ngược kiểu chữ so với bản nháp gốc. "
            "Bạn Bảo Trâm muốn khôi phục nhanh toàn bộ dòng chữ mà không phải xóa đi gõ lại từ đầu. "
            "Em hãy viết chương trình giúp Bảo Trâm chuyển đổi lại kiểu chữ cho chính xác."
        ),
        "requirement": (
            "Cho một xâu ký tự S gồm các chữ cái tiếng Anh không dấu, chữ số, dấu câu hoặc khoảng trắng ở giữa. "
            "Hãy chuyển tất cả chữ cái in hoa thành chữ cái in thường, đồng thời chuyển tất cả chữ cái in thường thành chữ cái in hoa; "
            "các chữ số, khoảng trắng và ký tự khác giữ nguyên vị trí và hình dạng."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu ký tự S (không có khoảng trắng ở đầu và cuối dòng).",
        "outputDesc": "In ra xâu ký tự sau khi đã hoán đổi kiểu chữ hoa và chữ thường.",
        "constraints": "1 <= độ dài S <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không vượt quá 100 ký tự.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 10^4 ký tự.",
        ],
        "examples": [
            {
                "input": "DaNang-43",
                "explanation": (
                    "Các chữ in hoa D và N trong xâu DaNang-43 lần lượt đổi thành d và n. "
                    "Bốn chữ in thường a, a, n, g chuyển ngược lại thành A, A, N, G, còn dấu gạch ngang và hai chữ số 4, 3 được giữ nguyên. "
                    "Ghép tất cả lại ta thu được xâu dAnANG-43."
                ),
            },
            {
                "input": "Lop5A_2026",
                "explanation": (
                    "Chữ L và A đang viết hoa nên đổi sang chữ thường là l và a, còn hai chữ o và p đổi thành O và P. "
                    "Các ký tự không phải chữ cái gồm số 5, dấu gạch dưới và cụm 2026 không thay đổi. "
                    "Chuỗi hoàn chỉnh sau khi đảo kiểu chữ là lOP5a_2026."
                ),
            },
        ],
        "solution": (
            "# Chuyển từng chữ cái hoa thành thường và thường thành hoa\n"
            "s = input().strip()\n"
            "ket_qua = []\n"
            "for ch in s:\n"
            "    ma = ord(ch)\n"
            "    if 65 <= ma <= 90:\n"
            "        ket_qua.append(chr(ma + 32))\n"
            "    elif 97 <= ma <= 122:\n"
            "        ket_qua.append(chr(ma - 32))\n"
            "    else:\n"
            "        ket_qua.append(ch)\n"
            "print(''.join(ket_qua))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("DaNang-43", 1),
            ("Lop5A_2026", 1),
            ("Cau Rong Song Han!", 1),
            ("12345-67890", 1),
            ("a", 2),
            ("Z", 2),
            ("aAzZ09_- !?", 2),
            ("SonTra_MyKhe_2026 " * 50 + "END", 2),
            (_gen_mixed_str(4000, seed=17), 2),
            (_gen_mixed_str(10000, seed=29), 2),
        ],
    },
    # 3. XK020
    {
        "id": "XK020",
        "title": "Mật mã gương Atbash",
        "filename": "MATMAATBASH.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong trò chơi tìm kho báu cuối tuần tại Công viên 29 tháng 3 ở phường Thanh Khê, ban tổ chức chuẩn bị mật thư hai lớp cho các đội tiểu học. "
            "Mỗi chữ cái thường được đổi gương qua bảng chữ cái sao cho chữ đầu ghép chữ cuối, chữ thứ hai ghép chữ kế cuối, rồi toàn bộ xâu lại được đọc ngược từ phải sang trái. "
            "Đội của bạn Gia Bảo cần giải mã những tờ mật thư rất dài trước giờ đóng cổng. "
            "Em hãy hỗ trợ đội bạn tạo ra bản chuyển đổi chính xác."
        ),
        "requirement": (
            "Cho xâu S chỉ gồm các chữ cái tiếng Anh viết thường từ a đến z. "
            "Hãy biến đổi xâu S bằng phép mã hóa Atbash (đổi a thành z, b thành y, c thành x, ..., z thành a), "
            "đồng thời đảo ngược hoàn toàn thứ tự các ký tự của xâu từ cuối lên đầu."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu S chỉ gồm các chữ cái thường từ a đến z.",
        "outputDesc": "In ra xâu ký tự sau khi áp dụng phép đổi gương Atbash và đảo ngược thứ tự.",
        "constraints": "1 <= độ dài S <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không quá 100 ký tự.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "abc",
                "explanation": (
                    "Áp dụng quy tắc đổi gương từng chữ cái, ta có a thành z, b thành y và c thành x nên xâu trung gian là zyx. "
                    "Tiếp theo đảo ngược thứ tự các ký tự của xâu zyx từ cuối lên đầu. "
                    "Xâu mật mã cuối cùng thu được chính là xyz."
                ),
            },
            {
                "input": "han",
                "explanation": (
                    "Với xâu han, chữ h (thứ 8 từ đầu) đổi sang s (thứ 8 từ cuối), chữ a đổi thành z và chữ n đổi thành m, tạo nên szm. "
                    "Khi lật ngược toàn bộ xâu szm từ phải sang trái, thứ tự chữ cái trở thành m, z rồi đến s. "
                    "Do đó bản mật mã cần tìm là mzs."
                ),
            },
        ],
        "solution": (
            "# Đọc ngược xâu từ cuối về đầu và đổi mỗi chữ cái theo quy tắc Atbash\n"
            "s = input().strip()\n"
            "tong_ma = ord('a') + ord('z')\n"
            "kq = []\n"
            "for i in range(len(s) - 1, -1, -1):\n"
            "    kq.append(chr(tong_ma - ord(s[i])))\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("abc", 1),
            ("han", 1),
            ("danang", 1),
            ("abcdefghijklmnopqrstuvwxyz", 1),
            ("a", 2),
            ("m", 2),
            ("zzzzzaaaaa", 2),
            ("sontramykhe" * 200, 2),
            (_gen_lower_str(8000, seed=11), 2),
            (_gen_lower_str(25000, seed=37), 2),
        ],
    },
    # 4. XK021
    {
        "id": "XK021",
        "title": "Đoạn con toàn nguyên âm",
        "filename": "DOANNGUYENAM.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ câu lạc bộ tiếng Anh tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo tổ chức thử thách tìm nhịp điệu trên những dải ký tự dài. "
            "Mỗi khi gặp một đoạn liên tiếp dài đúng K ký tự mà toàn bộ đều là nguyên âm thì cả tổ được cộng một điểm thưởng. "
            "Các dải chữ ở vòng chung kết dài hàng chục nghìn ký tự khiến việc đếm bằng mắt dễ bỏ sót các đoạn chồng lấn. "
            "Em hãy giúp bạn Thảo Vy tính tổng số đoạn hợp lệ thật chính xác."
        ),
        "requirement": (
            "Cho xâu S gồm các chữ cái tiếng Anh viết thường (a..z) và một số nguyên dương K. "
            "Hãy đếm số lượng xâu con liên tiếp có độ dài đúng bằng K trong S sao cho mọi ký tự trong xâu con đó đều là nguyên âm (thuộc tập {a, e, i, o, u}). "
            "Hai xâu con ở hai vị trí bắt đầu khác nhau được tính là hai đoạn khác nhau."
        ),
        "inputDesc": "Dòng đầu tiên chứa xâu ký tự S; dòng thứ hai chứa số nguyên dương K.",
        "outputDesc": "Một số nguyên duy nhất là số xâu con liên tiếp độ dài K chứa toàn nguyên âm.",
        "constraints": "1 <= K <= độ dài S <= 10^5; S chỉ gồm chữ cái thường a..z.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không quá 1000 ký tự.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "baoiunau\n2",
                "explanation": (
                    "Trong xâu baoiunau có hai cụm nguyên âm liên tiếp là aoiu dài 4 ký tự và au dài 2 ký tự. "
                    "Từ cụm aoiu ta trích được 3 đoạn độ dài 2 gồm ao, oi và iu; còn cụm au tạo thêm 1 đoạn là au. "
                    "Cộng cả hai cụm lại có tất cả 4 xâu con thỏa mãn."
                ),
            },
            {
                "input": "mienguaoi\n3",
                "explanation": (
                    "Xâu mienguaoi có cụm nguyên âm ie chỉ dài 2 nên không đủ tạo thành đoạn độ dài 3. "
                    "Cụm nguyên âm thứ hai là uaoi dài 4 ký tự nên cho ra 2 đoạn liên tiếp độ dài 3 là uao và aoi. "
                    "Vì vậy số lượng đoạn con hợp lệ bằng 2."
                ),
            },
        ],
        "solution": (
            "# Đếm độ dài đoạn nguyên âm liên tiếp kết thúc tại mỗi vị trí\n"
            "s = input().strip()\n"
            "k = int(input())\n"
            "nguyen_am = {'a', 'e', 'i', 'o', 'u'}\n"
            "lien_tiep = 0\n"
            "dem = 0\n"
            "for ch in s:\n"
            "    if ch in nguyen_am:\n"
            "        lien_tiep += 1\n"
            "        if lien_tiep >= k:\n"
            "            dem += 1\n"
            "    else:\n"
            "        lien_tiep = 0\n"
            "print(dem)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("baoiunau\n2", 1),
            ("mienguaoi\n3", 1),
            ("aeiou\n5", 1),
            ("bcdfghjklmnp\n1", 1),
            ("a\n1", 2),
            ("aeiou" * 200 + "\n1", 2),
            ("aeiou" * 400 + "\n10", 2),
            (_gen_vowel_rich_str(6000, seed=13) + "\n3", 2),
            (_gen_vowel_rich_str(15000, seed=29) + "\n4", 2),
            (_gen_vowel_rich_str(25000, seed=41) + "\n5", 2),
        ],
    },
    # 5. XK022
    {
        "id": "XK022",
        "title": "Kiểm tra dãy ngoặc cân bằng",
        "filename": "DAYNGOAC.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Tại câu lạc bộ lập trình nhí ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, học sinh tập viết biểu thức có nhiều tầng ngoặc tròn và ngoặc vuông lồng nhau. "
            "Trước khi tính giá trị biểu thức, thầy giáo lọc bỏ chữ số cùng phép toán, chỉ giữ lại khung dấu ngoặc để kiểm tra các cặp đóng mở có khớp nhau không. "
            "Những chuỗi ngoặc ở bài luyện tập nâng cao rất dài và lồng ghép nhiều lớp phức tạp. "
            "Em hãy giúp bạn Hoàng Quân kiểm tra tính hợp lệ của từng dãy ngoặc."
        ),
        "requirement": (
            "Cho xâu S chỉ gồm bốn loại ký tự ngoặc: (, ), [ và ]. "
            "Xâu S được gọi là cân bằng hợp lệ nếu mỗi dấu mở ngoặc đều có một dấu đóng ngoặc cùng loại khớp tương ứng theo đúng thứ tự lồng nhau và không còn dấu ngoặc nào bị thừa hoặc sai cặp. "
            "Hãy kiểm tra xâu S có cân bằng hợp lệ hay không."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu ký tự S chỉ gồm các ký tự (, ), [ và ].",
        "outputDesc": "In ra YES nếu dãy ngoặc cân bằng hợp lệ, ngược lại in ra NO.",
        "constraints": "1 <= độ dài S <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không quá 1000 ký tự.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "([][()])",
                "explanation": (
                    "Bên trong cặp ngoặc tròn ngoài cùng có cặp ngoặc vuông [] và cụm [()] đều đóng mở khớp loại. "
                    "Mỗi dấu mở ngoặc tròn hoặc vuông đều tìm được dấu đóng tương ứng đúng thứ tự lồng nhau. "
                    "Khi duyệt hết xâu không còn ngoặc nào chờ đóng nên xâu này đạt YES."
                ),
            },
            {
                "input": "([)]",
                "explanation": (
                    "Sau khi mở ngoặc tròn rồi mở tiếp ngoặc vuông, ký tự kế tiếp lại là dấu đóng ngoặc tròn. "
                    "Dấu đóng này không khớp với dấu ngoặc vuông đang mở gần nhất ở bên trong. "
                    "Vì hai cặp ngoặc cắt chéo nhau sai quy tắc nên kết luận là NO."
                ),
            },
        ],
        "solution": (
            "# Dùng danh sách làm ngăn xếp lưu các dấu mở ngoặc đang chờ đóng\n"
            "s = input().strip()\n"
            "ngan_xep = []\n"
            "hop_le = True\n"
            "for ch in s:\n"
            "    if ch == '(' or ch == '[':\n"
            "        ngan_xep.append(ch)\n"
            "    else:\n"
            "        if not ngan_xep:\n"
            "            hop_le = False\n"
            "            break\n"
            "        dinh = ngan_xep.pop()\n"
            "        if (ch == ')' and dinh != '(') or (ch == ']' and dinh != '['):\n"
            "            hop_le = False\n"
            "            break\n"
            "if hop_le and len(ngan_xep) == 0:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("([][()])", 1),
            ("([)]", 1),
            ("((()))[][]", 1),
            (")([]", 1),
            ("(", 2),
            ("]" + "()" * 50, 2),
            ("[" * 5000 + "]" * 5000, 2),
            (_gen_balanced_brackets(6000, seed=17), 2),
            (_gen_balanced_brackets(10000, seed=23) + "(", 2),
            (_gen_balanced_brackets(12000, seed=41), 2),
        ],
    },
    # 6. XK023
    {
        "id": "XK023",
        "title": "Đoạn con không lặp ký tự",
        "filename": "KHONGLAPKT.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong hội thi Tin học trẻ cấp phường tại Ngũ Hành Sơn, đội tuyển Trường Tiểu học Huỳnh Ngọc Huệ tham gia giải mã chuỗi tín hiệu thu từ trạm khí tượng ven biển Mỹ Khê. "
            "Chuỗi gồm nhiều chữ cái thường và chữ số nối tiếp nhau, trong đó một đoạn liên tiếp được xem là tinh khiết nếu không có ký tự nào lặp lại. "
            "Thầy huấn luyện muốn các bạn tìm xem đoạn tinh khiết dài nhất trong cả chuỗi dài bao nhiêu ký tự. "
            "Em hãy viết chương trình giúp đội tuyển tính nhanh kết quả."
        ),
        "requirement": (
            "Cho xâu S gồm các chữ cái tiếng Anh viết thường (a..z) và các chữ số (0..9). "
            "Hãy tìm độ dài lớn nhất của một xâu con liên tiếp trong S mà tất cả các ký tự trong xâu con đó đều đôi một khác nhau."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu ký tự S.",
        "outputDesc": "Một số nguyên dương duy nhất là độ dài đoạn con liên tiếp dài nhất không lặp ký tự.",
        "constraints": "1 <= độ dài S <= 10^5; S chỉ gồm chữ cái thường a..z và chữ số 0..9.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không quá 500 ký tự.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "abcbda",
                "explanation": (
                    "Trong xâu abcbda, đoạn abc có 3 ký tự khác nhau nhưng đến ký tự b thứ hai thì bị trùng lặp. "
                    "Bắt đầu lại từ chữ c, đoạn cbda gồm bốn ký tự c, b, d, a hoàn toàn phân biệt nhau. "
                    "Không có đoạn con liên tiếp nào dài hơn mà không lặp nên độ dài lớn nhất bằng 4."
                ),
            },
            {
                "input": "danang2026",
                "explanation": (
                    "Xâu danang2026 có các đoạn không lặp như dan dài 3 hay ang20 dài 5 ký tự gồm a, n, g, 2 và 0. "
                    "Khi mở rộng tiếp sang chữ số 2 đứng sau thì gặp trùng với chữ số 2 đã xuất hiện trước đó. "
                    "Do đó đoạn liên tiếp dài nhất không có ký tự lặp lại dài đúng 5 ký tự."
                ),
            },
        ],
        "solution": (
            "# Duy trì cửa sổ không lặp bằng từ điển lưu vị trí xuất hiện gần nhất\n"
            "s = input().strip()\n"
            "vi_tri = {}\n"
            "trai = 0\n"
            "dai_nhat = 0\n"
            "for phai in range(len(s)):\n"
            "    ch = s[phai]\n"
            "    if ch in vi_tri and vi_tri[ch] >= trai:\n"
            "        trai = vi_tri[ch] + 1\n"
            "    vi_tri[ch] = phai\n"
            "    do_dai = phai - trai + 1\n"
            "    if do_dai > dai_nhat:\n"
            "        dai_nhat = do_dai\n"
            "print(dai_nhat)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("abcbda", 1),
            ("danang2026", 1),
            ("aaaaaaa", 1),
            ("abcdef012345", 1),
            ("z", 2),
            ("ababababababab", 2),
            ("abcdefghijklmnopqrstuvwxyz0123456789" * 100, 2),
            (_gen_alnum_lower(6000, seed=13), 2),
            (_gen_alnum_lower(15000, seed=31), 2),
            (_gen_alnum_lower(25000, seed=47), 2),
        ],
    },
    # 7. TG018
    {
        "id": "TG018",
        "title": "Đổi giờ 24 sang định dạng 12 giờ",
        "filename": "DOIGIO12H.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Bến xe trung tâm Đà Nẵng ở phường Liên Chiểu vừa lắp thêm màn hình điện tử hiển thị giờ xuất bến theo chuẩn 24 giờ cho các chuyến xe buýt học sinh. "
            "Tuy nhiên nhiều em nhỏ lớp một, lớp hai mới làm quen với đồng hồ kim nên quen xem giờ theo kiểu 12 giờ kèm buổi sáng hoặc chiều tối hơn. "
            "Nhóm tình nguyện viên nhí ở Trường Tiểu học Huỳnh Ngọc Huệ muốn làm một bảng quy đổi tự động để dán cạnh trạm chờ. "
            "Em hãy viết chương trình giúp các bạn chuyển đổi mốc thời gian cho thật gọn gàng."
        ),
        "requirement": (
            "Cho thời điểm theo định dạng 24 giờ gồm giờ H (0 <= H <= 23) và phút M (0 <= M <= 59). "
            "Hãy chuyển đổi sang định dạng 12 giờ dạng HH:MM SA (với 0 <= H <= 11) hoặc HH:MM CH (với 12 <= H <= 23), "
            "trong đó giờ và phút luôn viết đủ hai chữ số (thêm số 0 phía trước nếu nhỏ hơn 10), còn 0 giờ và 12 giờ đều hiển thị là 12."
        ),
        "inputDesc": "Một dòng chứa hai số nguyên không âm H và M cách nhau bởi dấu cách.",
        "outputDesc": "In ra xâu thời gian theo đúng mẫu HH:MM SA hoặc HH:MM CH.",
        "constraints": "0 <= H <= 23; 0 <= M <= 59.",
        "subtests": [
            "Subtest 1 (40%): H khác 0 và khác 12 (tức 1 <= H <= 11 hoặc 13 <= H <= 23).",
            "Subtest 2 (60%): H và M nhận đầy đủ mọi giá trị hợp lệ, bao gồm cả mốc 0 giờ và 12 giờ.",
        ],
        "examples": [
            {
                "input": "0 15",
                "explanation": (
                    "Mốc 0 giờ 15 phút thuộc khoảng từ 0 đến 11 giờ nên ghi ký hiệu buổi sáng là SA. "
                    "Theo quy ước đồng hồ 12 giờ, 0 giờ nửa đêm được đổi thành 12 giờ và phút 15 đã đủ hai chữ số. "
                    "Ghép đúng định dạng yêu cầu ta thu được 12:15 SA."
                ),
            },
            {
                "input": "14 5",
                "explanation": (
                    "Mốc 14 giờ 5 phút nằm từ 12 giờ trở đi nên mang ký hiệu buổi chiều là CH. "
                    "Lấy 14 trừ 12 được 2 giờ, viết đủ hai chữ số thành 02, và 5 phút viết thành 05. "
                    "Kết hợp lại ta nhận được mốc giờ chuẩn 02:05 CH."
                ),
            },
        ],
        "solution": (
            "# Xác định buổi sáng/chiều và quy đổi giờ về khoảng 1..12\n"
            "h, m = map(int, input().split())\n"
            "if h < 12:\n"
            "    buoi = 'SA'\n"
            "else:\n"
            "    buoi = 'CH'\n"
            "gio12 = h % 12\n"
            "if gio12 == 0:\n"
            "    gio12 = 12\n"
            "print(f'{gio12:02d}:{m:02d} {buoi}')"
        ),
        "starterCode": (
            "h, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("14 5", 1),
            ("7 30", 1),
            ("11 59", 1),
            ("23 9", 1),
            ("0 15", 2),
            ("0 0", 2),
            ("12 0", 2),
            ("12 45", 2),
            ("1 0", 2),
            ("20 50", 2),
        ],
    },
    # 8. TG019
    {
        "id": "TG019",
        "title": "Thời gian xem video tua nhanh",
        "filename": "XEMVIDEO.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tuần ở nhà tại phường Sơn Trà, bạn Khánh Linh thường xem lại các bài giảng ôn tập môn Khoa học và Tin học do thầy cô quay sẵn trên thư viện điện tử. "
            "Vì nhiều đoạn kiến thức mình đã nắm chắc, Khánh Linh bật chế độ phát nhanh gấp X lần để tiết kiệm thời gian trước giờ ăn tối cùng gia đình. "
            "Mỗi video ghi độ dài theo giờ, phút và giây nên Linh muốn biết chính xác cần bao nhiêu giây để xem trọn vẹn ở tốc độ mới. "
            "Em hãy viết chương trình hỗ trợ Khánh Linh tính nhanh thời lượng đó."
        ),
        "requirement": (
            "Cho thời lượng gốc của một đoạn video gồm H giờ, M phút, S giây và hệ số tốc độ phát nhanh X (số nguyên dương). "
            "Hãy đổi thời lượng video sang tổng số giây rồi tính số giây cần thiết để xem hết video ở tốc độ gấp X lần, chỉ lấy phần nguyên."
        ),
        "inputDesc": "Một dòng chứa bốn số nguyên không âm H, M, S và X cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên duy nhất là số giây (lấy phần nguyên) để xem hết video ở tốc độ X lần.",
        "constraints": "0 <= H <= 100; 0 <= M, S <= 59; 1 <= X <= 10.",
        "subtests": [
            "Subtest 1 (40%): H = 0 và 1 <= X <= 4.",
            "Subtest 2 (60%): 0 <= H <= 100 và 1 <= X <= 10.",
        ],
        "examples": [
            {
                "input": "0 5 30 2",
                "explanation": (
                    "Đoạn video dài 5 phút 30 giây tương đương với 5 × 60 + 30 = 330 giây. "
                    "Khi bật tốc độ phát nhanh gấp 2 lần, thời gian xem giảm đi một nửa còn 330 chia 2 bằng 165. "
                    "Như vậy Khánh Linh chỉ cần 165 giây để xem xong."
                ),
            },
            {
                "input": "1 2 10 3",
                "explanation": (
                    "Đổi 1 giờ 2 phút 10 giây ra giây ta có 3600 + 120 + 10 = 3730 giây. "
                    "Chạy ở tốc độ gấp 3 lần, phép chia lấy phần nguyên của 3730 cho 3 cho kết quả 1243 (dư 1). "
                    "Do đó số giây nguyên cần thiết là 1243."
                ),
            },
        ],
        "solution": (
            "# Quy đổi giờ sang phút, sang giây rồi chia lấy phần nguyên cho X\n"
            "h, m, s, x = map(int, input().split())\n"
            "tong_phut = h * 60 + m\n"
            "tong_giay = tong_phut * 60 + s\n"
            "print(tong_giay // x)"
        ),
        "starterCode": (
            "h, m, s, x = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("0 5 30 2", 1),
            ("0 10 0 4", 1),
            ("0 0 45 3", 1),
            ("0 59 59 1", 1),
            ("1 2 10 3", 2),
            ("0 0 5 10", 2),
            ("2 30 45 5", 2),
            ("10 0 0 6", 2),
            ("24 59 59 7", 2),
            ("100 59 59 10", 2),
        ],
    },
    # 9. TG020
    {
        "id": "TG020",
        "title": "Đếm tháng có 31 ngày",
        "filename": "THANG31NGAY.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Thư viện Khoa học Tổng hợp Đà Nẵng bên bờ sông Hàn có chương trình phát thẻ đọc sách đặc biệt vào những tháng dương lịch có tròn 31 ngày. "
            "Bạn Gia Hân lớp 5A Trường Tiểu học Huỳnh Ngọc Huệ muốn theo dõi số lần phát hành thẻ từ một mốc tháng năm bắt đầu đến một mốc tháng năm kết thúc. "
            "Khi khoảng thời gian kéo dài qua nhiều năm, việc giở lịch đếm từng tháng tốn rất nhiều công sức. "
            "Em hãy giúp Gia Hân đếm chính xác số tháng có 31 ngày trong giai đoạn đó."
        ),
        "requirement": (
            "Cho hai mốc thời gian theo tháng và năm gồm mốc đầu (m1, y1) và mốc cuối (m2, y2), bảo đảm mốc đầu không muộn hơn mốc cuối. "
            "Hãy đếm xem từ tháng m1 năm y1 đến hết tháng m2 năm y2 (tính cả hai mốc đầu và cuối) có bao nhiêu tháng có đúng 31 ngày."
        ),
        "inputDesc": "Dòng thứ nhất chứa hai số nguyên m1 và y1; dòng thứ hai chứa hai số nguyên m2 và y2.",
        "outputDesc": "Một số nguyên duy nhất là số lượng tháng có 31 ngày trong khoảng thời gian đã cho.",
        "constraints": "1 <= m1, m2 <= 12; 1 <= y1 <= y2 <= 3000; nếu y1 = y2 thì m1 <= m2.",
        "subtests": [
            "Subtest 1 (40%): Hai mốc nằm trong cùng một năm (y1 = y2).",
            "Subtest 2 (60%): Hai mốc có thể cách nhau nhiều năm với 1 <= y1 <= y2 <= 3000.",
        ],
        "examples": [
            {
                "input": "1 2026\n5 2026",
                "explanation": (
                    "Khoảng thời gian xét năm tháng liên tiếp gồm tháng 1, 2, 3, 4 và 5 của năm 2026. "
                    "Trong năm tháng này, những tháng có đúng 31 ngày là tháng 1, tháng 3 và tháng 5. "
                    "Cộng lại ta tìm được đúng 3 tháng thỏa mãn."
                ),
            },
            {
                "input": "10 2025\n3 2026",
                "explanation": (
                    "Các tháng nằm trong đoạn gồm tháng 10, 11, 12 năm 2025 và tháng 1, 2, 3 năm 2026. "
                    "Các tháng có 31 ngày trong danh sách đó là tháng 10, tháng 12, tháng 1 và tháng 3. "
                    "Tổng cộng có 4 tháng có đúng 31 ngày."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng tháng từ mốc (m1, y1) đến (m2, y2) và kiểm tra tháng 31 ngày\n"
            "m1, y1 = map(int, input().split())\n"
            "m2, y2 = map(int, input().split())\n"
            "thang_31 = {1, 3, 5, 7, 8, 10, 12}\n"
            "m = m1\n"
            "y = y1\n"
            "dem = 0\n"
            "while y < y2 or (y == y2 and m <= m2):\n"
            "    if m in thang_31:\n"
            "        dem += 1\n"
            "    m += 1\n"
            "    if m == 13:\n"
            "        m = 1\n"
            "        y += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "m1, y1 = map(int, input().split())\n"
            "m2, y2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 2026\n5 2026", 1),
            ("2 2026\n2 2026", 1),
            ("7 2026\n8 2026", 1),
            ("1 2026\n12 2026", 1),
            ("10 2025\n3 2026", 2),
            ("4 2024\n6 2024", 2),
            ("12 2000\n1 2001", 2),
            ("1 2000\n12 2099", 2),
            ("5 1900\n9 2500", 2),
            ("1 1\n12 3000", 2),
        ],
    },
    # 10. TG021
    {
        "id": "TG021",
        "title": "Thời gian làm bài trung bình",
        "filename": "TBGIAYPHUT.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sau vòng sơ loại hội thi giải toán nhanh cấp thành phố tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, ban giám khảo thu được thời gian làm bài của N thí sinh tính theo giây. "
            "Cô trưởng ban muốn tính tốc độ làm bài trung bình của toàn bộ thí sinh, rồi đổi sang dạng phút và giây để đưa vào bản báo cáo tổng kết. "
            "Số lượng thí sinh lên tới hàng nghìn em nên cộng tay rất dễ nhầm lẫn. "
            "Em hãy viết chương trình giúp ban giám khảo tính nhanh kết quả."
        ),
        "requirement": (
            "Cho N số nguyên dương là thời gian hoàn thành bài thi của N thí sinh tính theo đơn vị giây. "
            "Hãy tính thời gian trung bình theo giây (chỉ lấy phần nguyên của phép chia tổng thời gian cho N), "
            "sau đó đổi thời gian trung bình đó ra số phút nguyên và số giây dư."
        ),
        "inputDesc": "Dòng thứ nhất chứa số nguyên dương N; dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên P và G trên cùng một dòng cách nhau một dấu cách, là số phút và số giây dư (0 <= G < 60).",
        "constraints": "1 <= N <= 10^4; mỗi thời gian t_i thỏa mãn 1 <= t_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): N <= 100.",
            "Subtest 2 (60%): N <= 10^4.",
        ],
        "examples": [
            {
                "input": "3\n120 150 180",
                "explanation": (
                    "Tổng thời gian của 3 thí sinh là 120 + 150 + 180 = 450 giây. "
                    "Chia đều cho 3 bạn ta thu được thời gian trung bình bằng 150 giây. "
                    "Đổi 150 giây sang phút và giây được 2 phút và dư 30 giây, tức 2 30."
                ),
            },
            {
                "input": "4\n90 100 115 125",
                "explanation": (
                    "Cộng thời gian của cả 4 thí sinh ta được 90 + 100 + 115 + 125 = 430 giây. "
                    "Lấy phần nguyên của 430 chia 4 ra 107 giây trung bình mỗi bạn. "
                    "Vì 107 = 1 × 60 + 47 nên biểu diễn theo phút và giây là 1 47."
                ),
            },
        ],
        "solution": (
            "# Tính tổng thời gian, lấy trung bình nguyên rồi đổi sang phút và giây\n"
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "tong = 0\n"
            "for x in ds:\n"
            "    tong += x\n"
            "tb = tong // n\n"
            "phut = tb // 60\n"
            "giay = tb % 60\n"
            "print(phut, giay)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3\n120 150 180", 1),
            ("4\n90 100 115 125", 1),
            ("1\n59", 1),
            ("5\n60 60 60 60 60", 1),
            ("2\n1 2", 2),
            ("6\n3599 3600 3601 3600 3598 3602", 2),
            (f"500\n{_gen_pos_arr(500, 1200, seed=13)}", 2),
            (f"2000\n{_gen_pos_arr(2000, 5000, seed=29)}", 2),
            (f"5000\n{_gen_pos_arr(5000, 50000, seed=37)}", 2),
            (f"10000\n{_gen_pos_arr(10000, 100000, seed=53)}", 2),
        ],
    },
    # 11. TG022
    {
        "id": "TG022",
        "title": "Đếm ngày thứ Sáu ngày 13",
        "filename": "THUSAU13.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Câu lạc bộ Thiên văn và Lịch pháp Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê rất thích khám phá quy luật thú vị trong bộ lịch dương hằng năm. "
            "Hôm nay các bạn tìm hiểu xem trong một năm bất kỳ, nếu biết ngày mùng 1 tháng 1 rơi vào thứ mấy thì cả năm sẽ xuất hiện bao nhiêu ngày thứ Sáu trùng ngày 13. "
            "Bạn Quang Minh muốn kiểm chứng điều này cho cả năm thường lẫn năm nhuận. "
            "Em hãy giúp Quang Minh đếm chính xác số ngày đặc biệt ấy."
        ),
        "requirement": (
            "Cho số năm dương lịch Y (1900 <= Y <= 3000) và số nguyên S biểu thị thứ của ngày 1 tháng 1 năm Y "
            "(S nhận giá trị từ 2 đến 7 tương ứng Thứ Hai đến Thứ Bảy, còn S = 8 biểu thị Chủ nhật). "
            "Hãy đếm xem trong suốt 12 tháng của năm Y có bao nhiêu ngày 13 rơi đúng vào Thứ Sáu."
        ),
        "inputDesc": "Một dòng chứa hai số nguyên Y và S cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên duy nhất là số ngày thứ Sáu trùng ngày 13 trong năm Y.",
        "constraints": "1900 <= Y <= 3000; 2 <= S <= 8.",
        "subtests": [
            "Subtest 1 (40%): Năm Y là năm không nhuận.",
            "Subtest 2 (60%): Năm Y bất kỳ trong đoạn [1900, 3000], bao gồm cả năm nhuận và năm tròn thế kỷ.",
        ],
        "examples": [
            {
                "input": "2026 5",
                "explanation": (
                    "Năm 2026 không phải năm nhuận và ngày 1 tháng 1 rơi vào Thứ Năm (mã 5). "
                    "Lần lượt tính thứ của ngày 13 qua cả 12 tháng, ta thấy tháng 2, tháng 3 và tháng 11 đều có ngày 13 rơi vào Thứ Sáu. "
                    "Do đó cả năm 2026 có tất cả 3 ngày thứ Sáu ngày 13."
                ),
            },
            {
                "input": "2024 2",
                "explanation": (
                    "Năm 2024 chia hết cho 4 và không tròn thế kỷ nên là năm nhuận, tháng 2 có 29 ngày, còn ngày 1 tháng 1 là Thứ Hai. "
                    "Duyệt qua từng tháng trong năm, chỉ có ngày 13 tháng 9 và ngày 13 tháng 12 rơi đúng vào Thứ Sáu. "
                    "Tổng số ngày cần đếm của năm này bằng 2."
                ),
            },
        ],
        "solution": (
            "# Mô phỏng thứ của ngày mùng 1 qua 12 tháng để kiểm tra ngày 13\n"
            "y, s = map(int, input().split())\n"
            "if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):\n"
            "    ngay_t2 = 29\n"
            "else:\n"
            "    ngay_t2 = 28\n"
            "so_ngay = [31, ngay_t2, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "# Quy đổi thứ về 0..6 (0=Thứ 2, ..., 4=Thứ 6, 6=Chủ nhật)\n"
            "thu_m1 = s - 2\n"
            "dem = 0\n"
            "for ngay in so_ngay:\n"
            "    if (thu_m1 + 12) % 7 == 4:\n"
            "        dem += 1\n"
            "    thu_m1 = (thu_m1 + ngay) % 7\n"
            "print(dem)"
        ),
        "starterCode": (
            "y, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2026 5", 1),
            ("2025 4", 1),
            ("2023 8", 1),
            ("2027 6", 1),
            ("2024 2", 2),
            ("2020 4", 2),
            ("2000 7", 2),
            ("1900 2", 2),
            ("2400 7", 2),
            ("3000 4", 2),
        ],
    },
    # 12. TG023
    {
        "id": "TG023",
        "title": "Đồng hồ chạy nhanh theo ngày",
        "filename": "DONGHONHANH.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trên gác chuông mô hình tại phòng truyền thống Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê có đặt một chiếc đồng hồ cơ cổ rất đẹp. "
            "Thầy bảo vệ phát hiện đồng hồ đang bị lệch nhịp nhẹ: cứ sau mỗi một giờ trôi qua thì nó lại chạy nhanh hơn giờ chuẩn đúng A giây. "
            "Nếu để đồng hồ hoạt động liên tục suốt K ngày dài mà không chỉnh lại kim thì độ sai lệch tích lũy sẽ trở nên vô cùng lớn. "
            "Em hãy viết chương trình tính giúp thầy tổng thời gian đồng hồ đã chạy nhanh hơn thực tế."
        ),
        "requirement": (
            "Biết mỗi giờ đồng hồ chạy nhanh hơn giờ chuẩn đúng A giây và mỗi ngày có tròn 24 giờ. "
            "Hãy tính tổng thời gian đồng hồ chạy nhanh hơn giờ thật sau đúng K ngày, biểu diễn thành số giờ nguyên, số phút dư và số giây dư."
        ),
        "inputDesc": "Một dòng chứa hai số nguyên dương A và K cách nhau bởi dấu cách.",
        "outputDesc": "Dòng thứ nhất in một số nguyên là số giờ chạy nhanh nguyên; dòng thứ hai in hai số nguyên là số phút dư (0..59) và số giây dư (0..59) cách nhau một dấu cách.",
        "constraints": "1 <= A <= 300; 1 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 10^4.",
            "Subtest 2 (60%): 1 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "17 11",
                "explanation": (
                    "Sau 11 ngày gồm 11 × 24 = 264 giờ, đồng hồ chạy nhanh thêm 264 × 17 = 4488 giây. "
                    "Đổi 4488 giây sang giờ ta được 1 giờ nguyên và còn dư 888 giây. "
                    "Tiếp tục đổi 888 giây thành 14 phút và dư 48 giây, nên dòng một in 1, dòng hai in 14 48."
                ),
            },
            {
                "input": "73 6",
                "explanation": (
                    "Trong 6 ngày tương ứng 144 giờ, tổng số giây chạy nhanh là 144 × 73 = 10512 giây. "
                    "Chia 10512 cho 3600 thu được 2 giờ nguyên và dư 3312 giây. "
                    "Đổi 3312 giây ra được 55 phút và 12 giây, do vậy in dòng một là 2 và dòng hai là 55 12."
                ),
            },
        ],
        "solution": (
            "# Tính trực tiếp tổng giây chạy nhanh trong O(1) rồi đổi sang giờ, phút, giây\n"
            "a, k = map(int, input().split())\n"
            "tong_giay = a * 24 * k\n"
            "gio = tong_giay // 3600\n"
            "con_lai = tong_giay % 3600\n"
            "phut = con_lai // 60\n"
            "giay = con_lai % 60\n"
            "print(gio)\n"
            "print(phut, giay)"
        ),
        "starterCode": (
            "a, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("17 11", 1),
            ("73 6", 1),
            ("1 1", 1),
            ("150 100", 1),
            ("300 10000", 2),
            ("1 1000000", 2),
            ("37 9876543", 2),
            ("199 123456789", 2),
            ("299 999999999", 2),
            ("300 1000000000", 2),
        ],
    },
    # 13. DL017
    {
        "id": "DL017",
        "title": "Đếm số đỉnh núi trong dãy",
        "filename": "DEMDINHNUI.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong chuyến dã ngoại cuối tuần lên bán đảo Sơn Trà, học sinh lớp 5 Trường Tiểu học Huỳnh Ngọc Huệ ghi lại độ cao của N điểm dừng chân liên tiếp trên bản đồ địa hình. "
            "Thầy hướng dẫn gọi một điểm dừng chân là đỉnh núi nhỏ nếu nó nằm giữa lộ trình và cao hơn hẳn cả điểm liền trước lẫn điểm liền sau. "
            "Khi bảng số liệu dài hàng nghìn điểm đo, bạn Thiên Ân muốn biết lộ trình đi qua bao nhiêu đỉnh núi. "
            "Em hãy giúp Thiên Ân hoàn thành thống kê."
        ),
        "requirement": (
            "Cho một dãy gồm N số tự nhiên a_0, a_1, ..., a_{N-1}. "
            "Một phần tử tại vị trí i (với 1 <= i <= N - 2) được gọi là một đỉnh núi nếu nó lớn hơn hẳn cả hai phần tử đứng kề nó, tức là a_i > a_{i-1} và a_i > a_{i+1}. "
            "Hãy đếm tổng số đỉnh núi có trong dãy."
        ),
        "inputDesc": "Dòng thứ nhất chứa số nguyên dương N; dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên duy nhất là số lượng đỉnh núi tìm được trong dãy.",
        "constraints": "1 <= N <= 10^4; 0 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): N <= 100.",
            "Subtest 2 (60%): N <= 10^4.",
        ],
        "examples": [
            {
                "input": "7\n2 5 3 8 4 6 1",
                "explanation": (
                    "Xét năm phần tử nằm ở giữa dãy gồm 5, 3, 8, 4 và 6. "
                    "Phần tử 5 lớn hơn 2 và 3, phần tử 8 lớn hơn 3 và 4, còn phần tử 6 lớn hơn 4 và 1. "
                    "Như vậy dãy có đúng 3 đỉnh núi."
                ),
            },
            {
                "input": "6\n1 4 4 9 2 7",
                "explanation": (
                    "Hai số 4 đứng kề nhau bằng nhau nên không số nào lớn hơn hẳn cả hai số bên cạnh, còn số 7 nằm ở cuối dãy nên không được xét. "
                    "Chỉ duy nhất phần tử 9 thỏa mãn lớn hơn cả số 4 bên trái lẫn số 2 bên phải. "
                    "Vì vậy số đỉnh núi của dãy này bằng 1."
                ),
            },
        ],
        "solution": (
            "# Duyệt các phần tử từ vị trí 1 đến N - 2 để đếm phần tử lớn hơn hai bên\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = 0\n"
            "for i in range(1, n - 1):\n"
            "    if a[i] > a[i - 1] and a[i] > a[i + 1]:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7\n2 5 3 8 4 6 1", 1),
            ("6\n1 4 4 9 2 7", 1),
            ("2\n10 20", 1),
            ("5\n5 5 5 5 5", 1),
            ("1\n99", 2),
            ("3\n1 100 1", 2),
            ("10\n1 2 3 4 5 6 7 8 9 10", 2),
            (f"500\n{_gen_nonneg_arr(500, 1000, seed=17)}", 2),
            (f"3000\n{_gen_nonneg_arr(3000, 50000, seed=29)}", 2),
            (f"10000\n{_gen_nonneg_arr(10000, 1000000, seed=43)}", 2),
        ],
    },
    # 14. DL018
    {
        "id": "DL018",
        "title": "Trộn hai dãy đã sắp xếp",
        "filename": "TRONHAIDAY.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Hai lớp 5A và 5B của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê cùng chuẩn bị danh sách mã số sách quyên góp cho tủ sách vùng cao xã Hòa Vang. "
            "Mỗi lớp đã cẩn thận xếp sẵn mã số sách của lớp mình theo thứ tự từ bé đến lớn thành một danh sách riêng biệt. "
            "Cô thủ thư muốn ghép chung hai danh sách đó thành một danh sách duy nhất vẫn giữ nguyên thứ tự không giảm để dán nhãn lên thùng chuyển đi. "
            "Em hãy viết chương trình giúp cô trộn hai dãy số lại thật nhanh chóng."
        ),
        "requirement": (
            "Cho hai dãy số tự nhiên đã được sắp xếp theo thứ tự không giảm: dãy thứ nhất gồm N phần tử và dãy thứ hai gồm M phần tử. "
            "Hãy trộn hai dãy này thành một dãy duy nhất gồm N + M phần tử vẫn được sắp xếp theo thứ tự không giảm."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và M; "
            "dòng thứ hai chứa N số tự nhiên không giảm của dãy thứ nhất; "
            "dòng thứ ba chứa M số tự nhiên không giảm của dãy thứ hai."
        ),
        "outputDesc": "In trên một dòng duy nhất N + M số của dãy sau khi trộn theo thứ tự không giảm, cách nhau bằng một dấu cách.",
        "constraints": "1 <= N, M <= 10^4; 0 <= a_i, b_j <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): N, M <= 100.",
            "Subtest 2 (60%): N, M <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 4\n2 5 9\n1 5 6 10",
                "explanation": (
                    "So sánh lần lượt phần tử nhỏ nhất còn lại ở hai dãy, ta chọn 1 từ dãy hai rồi đến 2 từ dãy một. "
                    "Tiếp theo lấy hai số 5 ở cả hai dãy, sau đó lần lượt chọn 6, 9 và cuối cùng là 10. "
                    "Dãy ghép hoàn chỉnh gồm bảy số là 1 2 5 5 6 9 10."
                ),
            },
            {
                "input": "2 3\n4 8\n1 3 7",
                "explanation": (
                    "Dãy hai có 1 và 3 đều nhỏ hơn 4 nên được đưa vào danh sách kết quả trước. "
                    "Kế tiếp đến 4 từ dãy một, rồi 7 từ dãy hai và sau cùng là 8 từ dãy một. "
                    "Ta thu được dãy không giảm gồm năm số là 1 3 4 7 8."
                ),
            },
        ],
        "solution": (
            "# Trộn hai dãy đã sắp xếp bằng kỹ thuật hai con trỏ không cần sắp xếp lại\n"
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "i = 0\n"
            "j = 0\n"
            "kq = []\n"
            "while i < n and j < m:\n"
            "    if a[i] <= b[j]:\n"
            "        kq.append(str(a[i]))\n"
            "        i += 1\n"
            "    else:\n"
            "        kq.append(str(b[j]))\n"
            "        j += 1\n"
            "while i < n:\n"
            "    kq.append(str(a[i]))\n"
            "    i += 1\n"
            "while j < m:\n"
            "    kq.append(str(b[j]))\n"
            "    j += 1\n"
            "print(' '.join(kq))"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4\n2 5 9\n1 5 6 10", 1),
            ("2 3\n4 8\n1 3 7", 1),
            ("1 1\n0\n0", 1),
            ("4 2\n10 20 30 40\n1 2", 1),
            ("1 5\n50\n10 20 30 40 60", 2),
            ("5 5\n1 3 5 7 9\n2 4 6 8 10", 2),
            (f"200 300\n{_gen_sorted_arr(200, 9, seed=3)}\n{_gen_sorted_arr(300, 7, seed=11)}", 2),
            (f"1000 1000\n{_gen_sorted_arr(1000, 15, seed=19)}\n{_gen_sorted_arr(1000, 13, seed=23)}", 2),
            (f"2500 2500\n{_gen_sorted_arr(2500, 20, seed=31)}\n{_gen_sorted_arr(2500, 17, seed=41)}", 2),
            (f"4000 4000\n{_gen_sorted_arr(4000, 25, seed=53)}\n{_gen_sorted_arr(4000, 29, seed=67)}", 2),
        ],
    },
    # 15. DL019
    {
        "id": "DL019",
        "title": "Chênh lệch tăng lớn nhất",
        "filename": "CHENHLECHMAX.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong dự án trải nghiệm chợ quê tại phường Cẩm Lệ, nhóm bạn lớp 5 Trường Tiểu học Huỳnh Ngọc Huệ ghi lại giá bán một món đặc sản thủ công qua N ngày liên tiếp. "
            "Các bạn thử phân tích xem nếu chọn một ngày mua vào và một ngày sau đó bán ra thì mức chênh lệch thu về cao nhất là bao nhiêu. "
            "Nếu giá chỉ đứng yên hoặc giảm dần thì nhóm không giao dịch và ghi mức lời bằng 0. "
            "Em hãy viết chương trình giúp nhóm tìm mức chênh lệch lớn nhất."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_0, a_1, ..., a_{N-1}. "
            "Hãy tìm giá trị lớn nhất của hiệu a_j - a_i sao cho chỉ số i đứng trước j (0 <= i < j < N) và a_j > a_i. "
            "Nếu không tồn tại cặp chỉ số nào thỏa mãn thì in ra 0."
        ),
        "inputDesc": "Dòng thứ nhất chứa số nguyên dương N; dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên không âm duy nhất là độ chênh lệch tăng lớn nhất tìm được.",
        "constraints": "2 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): N <= 1000.",
            "Subtest 2 (60%): N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6\n7 3 8 2 9 4",
                "explanation": (
                    "Nếu chọn mua ở ngày có giá 3 và bán ở ngày giá 8 thì thu chênh lệch 5. "
                    "Tốt hơn nữa là chọn mua ở ngày giá 2 rồi bán vào ngày kế tiếp có giá 9 để đạt hiệu 9 - 2 = 7. "
                    "Đây là mức tăng lớn nhất có thể giữa hai vị trí đúng thứ tự trước sau."
                ),
            },
            {
                "input": "5\n10 4 6 5 9",
                "explanation": (
                    "Giá đầu tiên là 10 cao nhất nhưng đứng đầu dãy nên không thể bán sau ngày nào thấp hơn. "
                    "Với ngày giá thấp nhất là 4, ta có thể ghép cùng ngày cuối có giá 9 để tạo ra chênh lệch 9 - 4 = 5. "
                    "Mọi cặp ngày khác đều có hiệu nhỏ hơn nên đáp số bằng 5."
                ),
            },
        ],
        "solution": (
            "# Duy trì giá trị nhỏ nhất bên trái để tính hiệu tăng lớn nhất trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "nho_nhat = a[0]\n"
            "lon_nhat = 0\n"
            "for i in range(1, n):\n"
            "    if a[i] < nho_nhat:\n"
            "        nho_nhat = a[i]\n"
            "    else:\n"
            "        hieu = a[i] - nho_nhat\n"
            "        if hieu > lon_nhat:\n"
            "            lon_nhat = hieu\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6\n7 3 8 2 9 4", 1),
            ("5\n10 4 6 5 9", 1),
            ("5\n9 7 5 3 1", 1),
            ("4\n5 5 5 5", 1),
            ("2\n0 1000000000", 2),
            ("2\n1000000000 0", 2),
            (f"1000\n{_gen_nonneg_arr(1000, 10000, seed=11)}", 2),
            (f"3000\n{_gen_nonneg_arr(3000, 500000, seed=23)}", 2),
            (f"6000\n{_gen_nonneg_arr(6000, 100000000, seed=37)}", 2),
            (f"10000\n{_gen_nonneg_arr(10000, 1000000000, seed=59)}", 2),
        ],
    },
    # 16. DL020
    {
        "id": "DL020",
        "title": "Giá trị phân biệt và trung vị",
        "filename": "PHANBIETTV.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Sau đợt quyên góp giấy vụn làm kế hoạch nhỏ ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, Liên đội tổng hợp cân nặng theo lạng của N túi giấy từ tất cả các lớp. "
            "Cô Tổng phụ trách muốn xem hai con số đặc trưng: có bao nhiêu mức cân nặng khác nhau xuất hiện trong danh sách và mức cân nặng ở chính giữa khi xếp tăng dần là bao nhiêu. "
            "Do số túi giấy quá lớn nên việc tự sắp xếp trên giấy nháp mất cả buổi chiều. "
            "Em hãy viết chương trình giúp Liên đội thống kê nhanh cả hai chỉ số."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên. Hãy thực hiện hai yêu cầu: "
            "thứ nhất, đếm số lượng giá trị phân biệt có mặt trong dãy; "
            "thứ hai, tìm giá trị trung vị sau khi sắp xếp dãy theo thứ tự không giảm (nếu N lẻ là phần tử đứng chính giữa, nếu N chẵn là phần nguyên trung bình cộng hai phần tử đứng giữa)."
        ),
        "inputDesc": "Dòng thứ nhất chứa số nguyên dương N; dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách.",
        "outputDesc": "Dòng thứ nhất in số lượng giá trị phân biệt; dòng thứ hai in giá trị trung vị của dãy.",
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): N <= 1000.",
            "Subtest 2 (60%): N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n7 2 5 2 9",
                "explanation": (
                    "Sắp xếp năm số theo thứ tự không giảm ta có dãy 2, 2, 5, 7, 9. "
                    "Trong dãy xuất hiện 4 giá trị khác nhau gồm 2, 5, 7 và 9. "
                    "Vì N = 5 là số lẻ nên phần tử nằm chính giữa là 5, do đó in 4 ở dòng một và 5 ở dòng hai."
                ),
            },
            {
                "input": "6\n4 10 4 8 6 10",
                "explanation": (
                    "Xếp lại sáu số theo thứ tự tăng dần ta được 4, 4, 6, 8, 10, 10 với 4 giá trị phân biệt là 4, 6, 8 và 10. "
                    "Vì N = 6 là số chẵn nên hai phần tử chính giữa là 6 và 8, trung bình cộng lấy phần nguyên bằng (6 + 8) // 2 = 7. "
                    "Hai dòng cần in lần lượt là 4 và 7."
                ),
            },
        ],
        "solution": (
            "# Sắp xếp dãy để đồng thời đếm giá trị phân biệt và lấy trung vị\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = sorted(a)\n"
            "phan_biet = 1\n"
            "for i in range(1, n):\n"
            "    if b[i] != b[i - 1]:\n"
            "        phan_biet += 1\n"
            "if n % 2 == 1:\n"
            "    trung_vi = b[n // 2]\n"
            "else:\n"
            "    trung_vi = (b[n // 2 - 1] + b[n // 2]) // 2\n"
            "print(phan_biet)\n"
            "print(trung_vi)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n7 2 5 2 9", 1),
            ("6\n4 10 4 8 6 10", 1),
            ("1\n42", 1),
            ("4\n3 3 3 3", 1),
            ("2\n10 15", 2),
            ("3\n1000000000 0 1000000000", 2),
            (f"501\n{_gen_nonneg_arr(501, 200, seed=13)}", 2),
            (f"2000\n{_gen_nonneg_arr(2000, 1000, seed=29)}", 2),
            (f"5001\n{_gen_nonneg_arr(5001, 50000, seed=41)}", 2),
            (f"10000\n{_gen_nonneg_arr(10000, 1000000000, seed=61)}", 2),
        ],
    },
    # 17. DL021
    {
        "id": "DL021",
        "title": "Kiểm tra dãy núi hợp lệ",
        "filename": "DAYNUIHOPLE.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "yes_no",
        "largeLimit": True,
        "story": (
            "Nhóm địa lý nhí của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê đang khảo sát mặt cắt độ cao dọc con đường vượt đèo Hải Vân. "
            "Một đoạn đường có dáng núi chuẩn nếu đi từ đầu độ cao tăng liên tục đến đúng một đỉnh duy nhất ở giữa, rồi từ đỉnh đó hạ thấp liên tục tới cuối. "
            "Nếu có hai điểm kề nhau bằng nhau hoặc lên xuống nhiều lần thì không đạt chuẩn. "
            "Em hãy giúp nhóm kiểm tra từng bảng số đo độ cao."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_0, a_1, ..., a_{N-1}. "
            "Dãy được gọi là một dãy núi hợp lệ nếu N >= 3 và tồn tại đúng một vị trí đỉnh k (1 <= k <= N - 2) sao cho "
            "a_0 < a_1 < ... < a_k và a_k > a_{k+1} > ... > a_{N-1}. "
            "Hãy kiểm tra xem dãy đã cho có phải là dãy núi hợp lệ hay không."
        ),
        "inputDesc": "Dòng thứ nhất chứa số nguyên dương N; dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách.",
        "outputDesc": "In ra YES nếu dãy là dãy núi hợp lệ, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): N <= 1000.",
            "Subtest 2 (60%): N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6\n1 3 7 9 5 2",
                "explanation": (
                    "Từ đầu dãy, các số tăng chặt liên tục từ 1 lên 3, lên 7 rồi đạt đỉnh duy nhất tại 9 ở vị trí giữa. "
                    "Sau đỉnh 9, dãy giảm chặt liên tục xuống 5 và kết thúc ở 2. "
                    "Vì đáp ứng trọn vẹn điều kiện của dãy núi nên câu trả lời là YES."
                ),
            },
            {
                "input": "5\n2 5 5 3 1",
                "explanation": (
                    "Dãy tăng từ 2 lên 5 nhưng ngay tiếp theo lại lặp lại số 5 bằng nhau chứ không tăng chặt cũng không giảm chặt. "
                    "Do phần đỉnh bị bằng phẳng vi phạm quy định tăng chặt rồi giảm chặt nên dãy không hợp lệ. "
                    "Chương trình cần báo kết quả NO."
                ),
            },
        ],
        "solution": (
            "# Leo lên đến khi ngừng tăng chặt, kiểm tra đỉnh ở giữa rồi đi xuống hết dãy\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "if n < 3:\n"
            "    print('NO')\n"
            "else:\n"
            "    i = 0\n"
            "    while i + 1 < n and a[i] < a[i + 1]:\n"
            "        i += 1\n"
            "    if i == 0 or i == n - 1:\n"
            "        print('NO')\n"
            "    else:\n"
            "        while i + 1 < n and a[i] > a[i + 1]:\n"
            "            i += 1\n"
            "        if i == n - 1:\n"
            "            print('YES')\n"
            "        else:\n"
            "            print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6\n1 3 7 9 5 2", 1),
            ("5\n2 5 5 3 1", 1),
            ("4\n1 2 3 4", 1),
            ("4\n9 7 4 1", 1),
            ("2\n1 5", 2),
            ("3\n0 100 0", 2),
            ("7\n1 4 8 3 6 4 1", 2),
            (_gen_mountain_arr(1500, 1500, start=10, seed=13), 2),
            (_gen_mountain_arr(4000, 4000, start=5, seed=29), 2),
            (f"8000\n{_gen_nonneg_arr(8000, 50000, seed=41)}", 2),
        ],
    },
    # 18. DL022
    {
        "id": "DL022",
        "title": "Đếm đoạn con có tổng bằng S",
        "filename": "DEMDOANTONGS.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong ngày hội bán hàng gây quỹ từ thiện tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, các lớp bày N gian hàng xếp thẳng một hàng dọc theo sân trường. "
            "Mỗi gian hàng ghi lại số phiếu thưởng nguyên dương đã thu được trong buổi sáng. "
            "Ban tổ chức đặt ra thử thách đếm xem có bao nhiêu cụm gian hàng đứng liền kề nhau mà tổng số phiếu thưởng của cả cụm bằng đúng con số mục tiêu S. "
            "Em hãy viết chương trình giúp bạn Minh Khôi tìm ra câu trả lời thật nhanh và chính xác."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_0, a_1, ..., a_{N-1} và một số nguyên dương S. "
            "Hãy đếm số lượng đoạn con liên tiếp (l, r) với 0 <= l <= r < N sao cho tổng các phần tử a_l + a_{l+1} + ... + a_r bằng đúng S."
        ),
        "inputDesc": "Dòng thứ nhất chứa hai số nguyên dương N và S; dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên duy nhất là số đoạn con liên tiếp có tổng bằng đúng S.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^5; 1 <= S <= 10^10.",
        "subtests": [
            "Subtest 1 (40%): N <= 1000.",
            "Subtest 2 (60%): N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 7\n2 5 1 1 5 2",
                "explanation": (
                    "Xét các đoạn liên tiếp trong dãy 2, 5, 1, 1, 5, 2, ta tìm được bốn đoạn có tổng bằng 7. "
                    "Đó là các đoạn (2, 5) ở đầu dãy, (5, 1, 1), (1, 1, 5) ở giữa và (5, 2) ở cuối dãy. "
                    "Tổng cộng có đúng 4 đoạn con thỏa mãn điều kiện."
                ),
            },
            {
                "input": "5 6\n1 2 3 3 3",
                "explanation": (
                    "Đoạn ba số đầu tiên 1 + 2 + 3 có tổng bằng 6. "
                    "Ngoài ra hai cặp hai số 3 đứng cạnh nhau ở vị trí (3, 4) và vị trí (4, 5) cũng cho tổng 3 + 3 = 6. "
                    "Ghép lại toàn dãy có tất cả 3 đoạn con liên tiếp đạt tổng bằng 6."
                ),
            },
        ],
        "solution": (
            "# Vì mọi phần tử đều dương nên dùng tổng tiền tố kết hợp tập tra cứu O(N)\n"
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "da_gap = {0}\n"
            "tong = 0\n"
            "dem = 0\n"
            "for x in a:\n"
            "    tong += x\n"
            "    if (tong - s) in da_gap:\n"
            "        dem += 1\n"
            "    da_gap.add(tong)\n"
            "print(dem)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 7\n2 5 1 1 5 2", 1),
            ("5 6\n1 2 3 3 3", 1),
            ("4 10\n1 2 3 3", 1),
            ("5 5\n5 5 5 5 5", 1),
            ("1 1\n1", 2),
            ("6 100\n10 20 30 40 50 60", 2),
            (f"1000 50\n{_gen_pos_arr(1000, 15, seed=13)}", 2),
            (f"3000 100\n{_gen_pos_arr(3000, 25, seed=29)}", 2),
            (f"6000 250\n{_gen_pos_arr(6000, 40, seed=41)}", 2),
            (f"10000 500\n{_gen_pos_arr(10000, 80, seed=67)}", 2),
        ],
    },
    # 19. DL023
    {
        "id": "DL023",
        "title": "Dãy con tăng chặt dài nhất",
        "filename": "DAYCONTANGDAI.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại phòng trưng bày thiếu nhi gần bảo tàng Điêu khắc Chăm ở Đà Nẵng, thầy mỹ thuật xếp N bức tượng đất nung thành một hàng dài theo thứ tự đăng ký. "
            "Thầy muốn chọn giữ lại một số bức tượng theo đúng thứ tự từ trái sang phải, có thể bỏ qua vài bức xen giữa, sao cho chiều cao của chúng tăng dần đẹp mắt. "
            "Bạn Bảo Ngọc phụ thầy tìm cách giữ lại được nhiều bức tượng nhất có thể. "
            "Em hãy viết chương trình giúp Bảo Ngọc tìm số lượng lớn nhất đó."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_0, a_1, ..., a_{N-1}. "
            "Một dãy con tăng chặt là dãy thu được bằng cách giữ lại một số phần tử theo đúng thứ tự từ trái sang phải (không nhất thiết liên tiếp) sao cho mỗi phần tử đứng sau đều lớn hơn hẳn phần tử đứng trước nó. "
            "Hãy tìm độ dài lớn nhất của một dãy con tăng chặt trong dãy đã cho."
        ),
        "inputDesc": "Dòng thứ nhất chứa số nguyên dương N; dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là độ dài của dãy con tăng chặt dài nhất.",
        "constraints": "1 <= N <= 1000; 0 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): N <= 30.",
            "Subtest 2 (60%): N <= 1000.",
        ],
        "examples": [
            {
                "input": "7\n3 1 4 2 5 3 8",
                "explanation": (
                    "Giữ nguyên thứ tự từ trái sang phải, ta có thể chọn các phần tử 1, 2, 5, 8 (hoặc 3, 4, 5, 8) tạo thành dãy tăng chặt gồm 4 số. "
                    "Mọi cách chọn khác đều không thể lấy được 5 phần tử tăng dần liên tiếp. "
                    "Do đó độ dài lớn nhất của dãy con tăng chặt bằng 4."
                ),
            },
            {
                "input": "6\n5 2 3 7 8 10",
                "explanation": (
                    "Bỏ qua số 5 đứng đầu, năm số còn lại là 2, 3, 7, 8 và 10 đã tạo sẵn một dãy tăng chặt dài 5 phần tử. "
                    "Vì cả dãy chỉ có 6 số và số 5 lớn hơn số 2 nên không thể chọn đủ cả 6 số. "
                    "Vì vậy đáp án lớn nhất tìm được là 5."
                ),
            },
        ],
        "solution": (
            "# Quy hoạch động 1 chiều: dp[i] là độ dài dãy con tăng chặt kết thúc tại i\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dp = [1] * n\n"
            "lon_nhat = 1\n"
            "for i in range(n):\n"
            "    tot = 1\n"
            "    for j in range(i):\n"
            "        if a[j] < a[i] and dp[j] + 1 > tot:\n"
            "            tot = dp[j] + 1\n"
            "    dp[i] = tot\n"
            "    if tot > lon_nhat:\n"
            "        lon_nhat = tot\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7\n3 1 4 2 5 3 8", 1),
            ("6\n5 2 3 7 8 10", 1),
            ("5\n9 7 5 3 1", 1),
            ("6\n4 4 4 4 4 4", 1),
            ("1\n15", 2),
            ("8\n1 2 3 4 5 6 7 8", 2),
            (f"100\n{_gen_nonneg_arr(100, 100, seed=13)}", 2),
            (f"300\n{_gen_nonneg_arr(300, 500, seed=29)}", 2),
            (f"600\n{_gen_nonneg_arr(600, 5000, seed=41)}", 2),
            (f"1000\n{_gen_nonneg_arr(1000, 1000000, seed=71)}", 2),
        ],
    },
    # 20. DT017
    {
        "id": "DT017",
        "title": "Đếm tam giác cân theo chu vi",
        "filename": "TAMGIACCAN.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ thủ công tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo phát cho mỗi tổ sợi dây kẽm dài đúng P xăng-ti-mét để uốn khung đèn lồng tam giác. "
            "Để khung đèn cân đối khi treo hành lang, các bạn muốn uốn thành tam giác cân (kể cả tam giác đều) có ba cạnh đều là số nguyên dương xăng-ti-mét. "
            "Nhóm bạn Gia Kiệt tò mò muốn biết sợi dây dài P tạo được bao nhiêu mẫu khung tam giác cân khác nhau. "
            "Em hãy giúp nhóm đếm thật chính xác."
        ),
        "requirement": (
            "Cho số nguyên dương P là chu vi của tam giác. "
            "Hãy đếm số lượng tam giác cân (bao gồm cả tam giác đều) có độ dài ba cạnh đều là số nguyên dương và tổng độ dài ba cạnh đúng bằng P. "
            "Hai tam giác có cùng bộ ba độ dài cạnh (không phân biệt thứ tự) chỉ được tính một lần."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương P.",
        "outputDesc": "Một số nguyên duy nhất là số lượng tam giác cân khác nhau có chu vi bằng P.",
        "constraints": "3 <= P <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 3 <= P <= 100.",
            "Subtest 2 (60%): 3 <= P <= 10^4.",
        ],
        "examples": [
            {
                "input": "7",
                "explanation": (
                    "Với chu vi bằng 7, cạnh bên bằng 2 cho cạnh đáy bằng 3, tạo thành tam giác cân (2, 2, 3) hợp lệ vì 2 + 2 > 3. "
                    "Cạnh bên bằng 3 cho cạnh đáy bằng 1, tạo thành tam giác cân (3, 3, 1) cũng hợp lệ. "
                    "Không còn độ dài cạnh bên nào khác thỏa mãn nên có đúng 2 tam giác cân."
                ),
            },
            {
                "input": "11",
                "explanation": (
                    "Xét lần lượt cạnh bên nhận các giá trị nguyên dương với chu vi 11, ta nhận được ba bộ cạnh hợp lệ là (3, 3, 5), (4, 4, 3) và (5, 5, 1). "
                    "Trường hợp cạnh bên bằng 2 cho cạnh đáy 7 nhưng 2 + 2 không lớn hơn 7 nên bị loại. "
                    "Tổng cộng có 3 mẫu tam giác cân thỏa mãn."
                ),
            },
        ],
        "solution": (
            "# Duyệt độ dài cạnh bên a của tam giác cân (a, a, b) với b = P - 2*a\n"
            "p = int(input())\n"
            "dem = 0\n"
            "for a in range(1, p // 2 + 1):\n"
            "    b = p - 2 * a\n"
            "    if b >= 1 and 2 * a > b:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "p = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7", 1),
            ("11", 1),
            ("3", 1),
            ("4", 1),
            ("6", 2),
            ("10", 2),
            ("100", 2),
            ("999", 2),
            ("5000", 2),
            ("10000", 2),
        ],
    },
    # 21. DT018
    {
        "id": "DT018",
        "title": "Số ba chữ số cân bằng hàng trăm",
        "filename": "SO3CSHANGTRAM.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại ngày hội Toán tuổi thơ ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, ban tổ chức phát các tấm thẻ dự thi đánh số liên tiếp từ A đến B đều có đúng ba chữ số. "
            "Thầy hiệu trưởng công bố phần thưởng vui cho những tấm thẻ mà chữ số hàng trăm đúng bằng tổng chữ số hàng chục và chữ số hàng đơn vị. "
            "Bạn Hoài An phụ trách ước lượng số phần quà cần chuẩn bị trước giờ khai mạc. "
            "Em hãy giúp Hoài An đếm xem có bao nhiêu tấm thẻ trúng thưởng."
        ),
        "requirement": (
            "Cho hai số tự nhiên có ba chữ số A và B (100 <= A <= B <= 999). "
            "Hãy đếm xem trong đoạn các số nguyên từ A đến B (tính cả A và B) có bao nhiêu số mà chữ số hàng trăm bằng đúng tổng chữ số hàng chục và chữ số hàng đơn vị."
        ),
        "inputDesc": "Một dòng chứa hai số nguyên A và B cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên duy nhất là số lượng số ba chữ số thỏa mãn điều kiện trong đoạn [A, B].",
        "constraints": "100 <= A <= B <= 999.",
        "subtests": [
            "Subtest 1 (40%): B - A <= 100.",
            "Subtest 2 (60%): 100 <= A <= B <= 999.",
        ],
        "examples": [
            {
                "input": "100 220",
                "explanation": (
                    "Trong nhóm hàng trăm bằng 1, các số có tổng hàng chục và hàng đơn vị bằng 1 gồm 101 và 110. "
                    "Trong nhóm hàng trăm bằng 2 từ 200 đến 220, các số thỏa mãn gồm 202, 211 và 220. "
                    "Đếm cả hai nhóm lại ta được tổng cộng 5 số."
                ),
            },
            {
                "input": "300 350",
                "explanation": (
                    "Mọi số trong đoạn từ 300 đến 350 đều có chữ số hàng trăm bằng 3. "
                    "Các cặp chữ số hàng chục và đơn vị có tổng bằng 3 tạo nên bốn số là 303, 312, 321 và 330. "
                    "Vì vậy số lượng số thỏa mãn trong đoạn này bằng 4."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng số ba chữ số từ A đến B và tách ba chữ số để kiểm tra\n"
            "a, b = map(int, input().split())\n"
            "dem = 0\n"
            "for so in range(a, b + 1):\n"
            "    tram = so // 100\n"
            "    chuc = (so // 10) % 10\n"
            "    don_vi = so % 10\n"
            "    if tram == chuc + don_vi:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("100 220", 1),
            ("300 350", 1),
            ("150 199", 1),
            ("909 909", 1),
            ("100 999", 2),
            ("500 999", 2),
            ("200 600", 2),
            ("400 789", 2),
            ("111 888", 2),
            ("700 999", 2),
        ],
    },
    # 22. DT019
    {
        "id": "DT019",
        "title": "Số đường đi của robot trên lưới",
        "filename": "DUONGDIROBOT.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại phòng STEM Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, câu lạc bộ khoa học chế tạo chú robot mini chạy trên sân gạch chữ nhật gồm M hàng và N cột ô vuông. "
            "Robot xuất phát tại ô góc trên bên trái hàng 1 cột 1 và cần tới ô đích ở góc dưới bên phải hàng M cột N. "
            "Mỗi bước robot chỉ được đi sang ô liền kề bên phải hoặc bước xuống ô liền kề phía dưới. "
            "Em hãy giúp các bạn đếm tổng số lộ trình khác nhau robot có thể chọn."
        ),
        "requirement": (
            "Cho lưới ô vuông hình chữ nhật kích thước M hàng và N cột. "
            "Một chú robot bắt đầu ở ô (1, 1) và đi đến ô (M, N), mỗi bước chỉ đi sang phải một ô hoặc đi xuống dưới một ô. "
            "Hãy đếm tổng số đường đi khác nhau từ ô (1, 1) đến ô (M, N)."
        ),
        "inputDesc": "Một dòng chứa hai số nguyên dương M và N cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là tổng số đường đi khác nhau của robot.",
        "constraints": "1 <= M, N <= 15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 6.",
            "Subtest 2 (60%): 1 <= M, N <= 15.",
        ],
        "examples": [
            {
                "input": "2 3",
                "explanation": (
                    "Trên lưới 2 hàng 3 cột, để đi từ (1, 1) đến (2, 3) robot luôn cần đúng 2 bước sang phải và 1 bước xuống dưới. "
                    "Ba lộ trình khác nhau là: phải-phải-xuống, phải-xuống-phải và xuống-phải-phải. "
                    "Vậy có tất cả 3 đường đi khác nhau."
                ),
            },
            {
                "input": "3 3",
                "explanation": (
                    "Với lưới vuông 3 hàng 3 cột, các ô hàng đầu và cột đầu đều chỉ có đúng 1 cách đi thẳng tới. "
                    "Ô trung tâm (2, 2) có 1 + 1 = 2 cách, hai ô (2, 3) và (3, 2) mỗi ô có 3 cách, nên ô đích (3, 3) có 3 + 3 = 6 cách. "
                    "Do đó robot có đúng 6 đường đi tới đích."
                ),
            },
        ],
        "solution": (
            "# Lập bảng quy hoạch động 2 chiều đếm số đường đi tới từng ô\n"
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for i in range(m):\n"
            "    hang = [1] * n\n"
            "    bang.append(hang)\n"
            "for i in range(1, m):\n"
            "    for j in range(1, n):\n"
            "        bang[i][j] = bang[i - 1][j] + bang[i][j - 1]\n"
            "print(bang[m - 1][n - 1])"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 3", 1),
            ("3 3", 1),
            ("1 5", 1),
            ("5 4", 1),
            ("1 1", 2),
            ("15 1", 2),
            ("7 8", 2),
            ("10 10", 2),
            ("12 15", 2),
            ("15 15", 2),
        ],
    },
    # 23. DT020
    {
        "id": "DT020",
        "title": "Số cách bước lên cầu thang",
        "filename": "LEOCAUTHANG.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Mỗi sáng cuối tuần, bạn Đức Anh lớp 5 ở phường Ngũ Hành Sơn cùng bố đi bộ thể dục lên bậc đá dẫn vào động Huyền Không ở danh thắng Non Nước. "
            "Trên đoạn cầu thang đá gồm N bậc đều nhau, Đức Anh chơi trò vận động: mỗi nhịp có thể bước lên 1 bậc, 2 bậc hoặc bật lên 3 bậc. "
            "Hai cách leo khác nhau nếu trình tự độ dài các bước chân khác nhau. "
            "Em hãy giúp Đức Anh đếm xem có bao nhiêu cách leo hết N bậc thang."
        ),
        "requirement": (
            "Cho cầu thang gồm N bậc đánh số từ 1 đến N, ban đầu đứng ở mặt đất (bậc 0). "
            "Mỗi bước có thể tiến lên 1 bậc, 2 bậc hoặc 3 bậc. "
            "Hãy đếm tổng số cách khác nhau để bước từ bậc 0 lên đúng bậc N."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "Một số nguyên dương duy nhất là tổng số cách bước lên cầu thang N bậc.",
        "constraints": "1 <= N <= 50.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 15.",
            "Subtest 2 (60%): 1 <= N <= 50.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Để lên cầu thang 3 bậc, Đức Anh có thể chọn bốn cách khác nhau gồm (1+1+1), (1+2), (2+1) và bước một nhịp dài (3). "
                    "Mỗi cách có trình tự độ dài bước riêng biệt và đều dừng đúng ở bậc 3. "
                    "Tổng cộng có 4 cách bước lên."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Muốn chạm bậc 4 thì nhịp cuối phải xuất phát từ bậc 3, bậc 2 hoặc bậc 1. "
                    "Số cách đến các bậc 1, 2, 3 lần lượt là 1, 2 và 4 nên số cách lên bậc 4 bằng 1 + 2 + 4 = 7. "
                    "Do đó với 4 bậc cầu thang có đúng 7 cách leo."
                ),
            },
        ],
        "solution": (
            "# Quy hoạch động 1 chiều cộng số cách của 3 bậc liền trước\n"
            "n = int(input())\n"
            "dp = [0] * (n + 1)\n"
            "dp[0] = 1\n"
            "if n >= 1:\n"
            "    dp[1] = 1\n"
            "if n >= 2:\n"
            "    dp[2] = 2\n"
            "for i in range(3, n + 1):\n"
            "    dp[i] = dp[i - 1] + dp[i - 2] + dp[i - 3]\n"
            "print(dp[n])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3", 1),
            ("4", 1),
            ("1", 1),
            ("10", 1),
            ("2", 2),
            ("15", 2),
            ("25", 2),
            ("35", 2),
            ("45", 2),
            ("50", 2),
        ],
    },
    # 24. DT021
    {
        "id": "DT021",
        "title": "Đếm cặp số có tích không quá N",
        "filename": "CAPTICHNHON.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong giờ câu lạc bộ Toán - Tin tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, thầy giáo phát mỗi đội hộp gồm N viên gạch vuông nhỏ đồng kích thước. "
            "Các đội được thử thách ghép hình chữ nhật đặc rộng a viên, dài b viên (với a <= b) sao cho tổng số gạch sử dụng không vượt quá N viên. "
            "Khi N lên tới hàng tỷ trong bài mở rộng trên máy tính, việc thử từng cặp nhỏ lẻ không còn kịp. "
            "Em hãy viết chương trình đếm nhanh tổng số mẫu ghép được."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm số lượng cặp số nguyên dương (a, b) thỏa mãn đồng thời hai điều kiện: "
            "a <= b và tích a × b <= N."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "Một số nguyên dương duy nhất là số lượng cặp (a, b) thỏa mãn.",
        "constraints": "1 <= N <= 10^10.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^10.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Khi a = 1, số b có thể nhận các giá trị từ 1 đến 6 nên tạo thành 6 cặp hợp lệ. "
                    "Khi a = 2, vì 2 × b <= 6 và b >= 2 nên b nhận hai giá trị là 2 và 3, tạo thêm 2 cặp nữa; từ a = 3 trở đi thì 3 × 3 = 9 > 6. "
                    "Cộng lại ta thu được tổng cộng 6 + 2 = 8 cặp."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Với a = 1 có 10 giá trị b từ 1 đến 10; với a = 2 có 4 giá trị b từ 2 đến 5; với a = 3 có 1 giá trị b duy nhất là 3. "
                    "Khi a >= 4 thì a × a >= 16 đã lớn hơn 10 nên dừng lại. "
                    "Tổng số cặp thỏa mãn bằng 10 + 4 + 1 = 15."
                ),
            },
        ],
        "solution": (
            "# Duyệt a từ 1 đến căn bậc hai của N và cộng số lượng b hợp lệ\n"
            "n = int(input())\n"
            "dem = 0\n"
            "a = 1\n"
            "while a * a <= n:\n"
            "    dem += n // a - a + 1\n"
            "    a += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6", 1),
            ("10", 1),
            ("1", 1),
            ("1000", 1),
            ("10000", 2),
            ("1000000", 2),
            ("12345678", 2),
            ("1000000000", 2),
            ("9876543210", 2),
            ("10000000000", 2),
        ],
    },
    # 25. DT022
    {
        "id": "DT022",
        "title": "Đếm số có số chữ số lẻ",
        "filename": "SOCHUSOLE.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Ban tổ chức lễ hội pháo hoa quốc tế bên sông Hàn phát hành các mã vé điện tử đánh số liên tiếp từ 1 đến N cho khán giả quay số may mắn. "
            "Nhóm học sinh lớp 5 Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê đặt câu đố: trong các mã vé từ 1 đến N có bao nhiêu mã gồm số lẻ chữ số (1, 3, 5, 7 hoặc 9 chữ số). "
            "Với N lên tới một tỷ vé, việc kiểm tra từng số sẽ rất chậm. "
            "Em hãy viết chương trình tìm ra đáp án ngay lập tức."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm xem trong các số tự nhiên từ 1 đến N (tính cả 1 và N) "
            "có bao nhiêu số mà số lượng chữ số trong biểu diễn thập phân của nó là một số lẻ (1, 3, 5, 7 hoặc 9 chữ số)."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "Một số nguyên dương duy nhất là số lượng số có số chữ số lẻ trong đoạn [1, N].",
        "constraints": "1 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "120",
                "explanation": (
                    "Các số có 1 chữ số trong đoạn [1, 120] là từ 1 đến 9 gồm 9 số, còn các số từ 10 đến 99 có 2 chữ số nên bị loại. "
                    "Tiếp theo, các số có 3 chữ số từ 100 đến 120 gồm 120 - 100 + 1 = 21 số. "
                    "Cộng cả hai nhóm lại ta được 9 + 21 = 30 số thỏa mãn."
                ),
            },
            {
                "input": "1005",
                "explanation": (
                    "Trong đoạn [1, 1005], nhóm 1 chữ số từ 1 đến 9 đóng góp 9 số và nhóm 3 chữ số từ 100 đến 999 đóng góp 900 số. "
                    "Các số từ 1000 đến 1005 đều có 4 chữ số là số chẵn nên không được tính thêm. "
                    "Do đó tổng số lượng tìm được bằng 9 + 900 = 909."
                ),
            },
        ],
        "solution": (
            "# Cộng số lượng từng khoảng [10^k, min(N, 10^(k+1)-1)] với k chẵn (0, 2, 4, 6, 8)\n"
            "n = int(input())\n"
            "dem = 0\n"
            "bat_dau = 1\n"
            "while bat_dau <= n:\n"
            "    ket_thuc = bat_dau * 10 - 1\n"
            "    if ket_thuc > n:\n"
            "        ket_thuc = n\n"
            "    dem += ket_thuc - bat_dau + 1\n"
            "    bat_dau *= 100\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("120", 1),
            ("1005", 1),
            ("1", 1),
            ("99", 1),
            ("9", 2),
            ("99999", 2),
            ("100000", 2),
            ("1234567", 2),
            ("999999999", 2),
            ("1000000000", 2),
        ],
    },
]
