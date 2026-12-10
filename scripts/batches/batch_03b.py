# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 3 - Phần 2: 25 bài gốc (XK012..XK017, TG011..TG017, DL011..DL016, DT011..DT016).
"""


def _join_nums(vals):
    return " ".join(str(v) for v in vals)


def _gen_word_seq(count, seed=11):
    syllables = [
        "da", "nang", "han", "son", "tra", "my", "khe", "hai", "chau",
        "lien", "chieu", "cam", "le", "hoa", "vang", "ngu", "hanh", "non", "nuoc"
    ]
    out = []
    cur = seed
    for _ in range(count):
        cur = (cur * 31 + 17) % len(syllables)
        out.append(syllables[cur])
    return " ".join(out)


def _gen_alpha_str(length, seed=7):
    out = []
    cur = seed
    for _ in range(length):
        cur = (cur * 29 + 13) % 26
        out.append(chr(ord("a") + cur))
    return "".join(out)


def _gen_tg017(n, seed=19):
    lines = [str(n)]
    cur = seed
    for _ in range(n):
        cur = (cur * 47 + 23) % 1380
        l = cur
        cur = (cur * 37 + 11) % 60 + 1
        r = min(1440, l + cur)
        lines.append(f"{l} {r}")
    return "\n".join(lines)


def _gen_missing_seq(n, missing, step=17):
    vals = []
    for x in range(1, n + 2):
        if x != missing:
            vals.append(x)
    res = []
    idx = 0
    used = [False] * n
    for _ in range(n):
        idx = (idx + step) % n
        while used[idx]:
            idx = (idx + 1) % n
        used[idx] = True
        res.append(vals[idx])
    return f"{n}\n{_join_nums(res)}"


def _gen_pos_arr(n, mod, mul=43, add=19, seed=9):
    res = []
    cur = seed
    for _ in range(n):
        cur = (cur * mul + add) % mod + 1
        res.append(cur)
    return _join_nums(res)


def _gen_nonneg_arr(n, mod, mul=37, add=23, seed=5):
    res = []
    cur = seed
    for _ in range(n):
        cur = (cur * mul + add) % mod
        res.append(cur)
    return _join_nums(res)


def _gen_palin_arr(half, mod, center=None, break_idx=None):
    left = []
    cur = 13
    for _ in range(half):
        cur = (cur * 41 + 7) % mod
        left.append(cur)
    right = list(reversed(left))
    arr = left + ([center] if center is not None else []) + right
    if break_idx is not None:
        arr[break_idx] = arr[break_idx] + 1
    return f"{len(arr)}\n{_join_nums(arr)}"


PROBLEMS = [
    # 1. XK012
    {
        "id": "XK012",
        "title": "Đếm nguyên âm trong xâu",
        "filename": "NGUYENAM.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, lớp 5B tổ chức trò chơi ghép chữ tiếng Anh không dấu trong giờ sinh hoạt câu lạc bộ. "
            "Cô giáo phát cho mỗi nhóm một dải ký tự dài và yêu cầu thống kê nhanh số lượng chữ cái nguyên âm xuất hiện trong dải đó để tính điểm thưởng. "
            "Bạn Minh Khang nhận nhiệm vụ chấm phiếu cho cả bốn tổ nhưng dải chữ rất dài khiến việc đếm bằng mắt dễ bị sót. "
            "Em hãy giúp Minh Khang kiểm tra thật chính xác."
        ),
        "requirement": (
            "Cho một xâu ký tự S chỉ gồm các chữ cái tiếng Anh viết thường từ a đến z. "
            "Hãy đếm xem trong xâu S có bao nhiêu ký tự là nguyên âm, biết rằng tập năm chữ cái nguyên âm gồm a, e, i, o và u."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu ký tự S gồm các chữ cái tiếng Anh viết thường.",
        "outputDesc": "Một số nguyên duy nhất là tổng số ký tự nguyên âm có trong xâu S.",
        "constraints": "1 <= độ dài S <= 10^4; S chỉ gồm các chữ cái thường a..z.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không quá 50 ký tự.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 10^4 ký tự.",
        ],
        "examples": [
            {
                "input": "danang",
                "explanation": (
                    "Xâu danang có sáu chữ cái lần lượt là d, a, n, a, n và g. "
                    "Trong đó có hai chữ cái thuộc nhóm nguyên âm là hai chữ a ở vị trí thứ hai và thứ tư. "
                    "Do vậy tổng số nguyên âm tìm được bằng 2."
                ),
            },
            {
                "input": "hoabinh",
                "explanation": (
                    "Xét từng ký tự của xâu hoabinh, các chữ cái nguyên âm xuất hiện gồm o, a và i. "
                    "Bốn chữ cái còn lại là h, b, n, h đều là phụ âm nên không được tính. "
                    "Tổng cộng xâu này chứa đúng 3 nguyên âm."
                ),
            },
        ],
        "solution": (
            "# Đọc xâu ký tự và đếm các chữ cái thuộc nhóm nguyên âm\n"
            "s = input().strip()\n"
            "nguyen_am = 'aeiou'\n"
            "dem = 0\n"
            "for ky_tu in s:\n"
            "    if ky_tu in nguyen_am:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("danang", 1),
            ("hoabinh", 1),
            ("sontra", 1),
            ("bcdghkmn", 1),
            ("aeiouaeiou", 2),
            ("z", 2),
            ("u", 2),
            ("truongtieuhochuynhngochuedanang" * 40, 2),
            (_gen_alpha_str(3000, seed=17), 2),
            (_gen_alpha_str(10000, seed=29), 2),
        ],
    },
    # 2. XK013
    {
        "id": "XK013",
        "title": "Đảo ngược thứ tự từ",
        "filename": "DAOTHUTUTU.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong buổi giao lưu câu lạc bộ Tin học tại Cung Thiếu nhi Đà Nẵng, ban tổ chức đưa ra mật mã vui dựa trên các câu khẩu hiệu không dấu. "
            "Luật chơi giữ nguyên cách viết từng từ riêng lẻ nhưng đảo ngược hoàn toàn vị trí của các từ từ cuối câu lên đầu câu. "
            "Đội của bạn Gia Huy phải giải mã hàng chục tấm băng rôn dài để mở khóa chặng tiếp theo quanh công viên. "
            "Em hãy viết chương trình hỗ trợ đội bạn đảo lại thứ tự các từ thật nhanh."
        ),
        "requirement": (
            "Cho một câu không dấu gồm nhiều từ cách nhau bởi một hoặc nhiều dấu cách. "
            "Hãy in ra câu mới thu được khi đảo ngược thứ tự các từ, sao cho giữa hai từ liên tiếp có đúng một dấu cách và không có dấu cách thừa ở hai đầu."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu S gồm các chữ cái tiếng Anh và dấu cách.",
        "outputDesc": "Một dòng duy nhất là câu sau khi đã đảo ngược thứ tự các từ.",
        "constraints": "1 <= độ dài S <= 10^4; S có ít nhất một chữ cái và chỉ chứa chữ cái tiếng Anh (a-z, A-Z) cùng dấu cách.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không quá 100 ký tự và có tối đa 10 từ.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 10^4 ký tự với nhiều từ và nhiều khoảng trắng.",
        ],
        "examples": [
            {
                "input": "hoc sinh da nang",
                "explanation": (
                    "Câu ban đầu gồm bốn từ theo thứ tự là hoc, sinh, da và nang. "
                    "Khi xếp ngược từ cuối lên đầu, các từ lần lượt đứng thành nang, da, sinh rồi đến hoc. "
                    "Ghép chúng bằng một dấu cách ta thu được nang da sinh hoc."
                ),
            },
            {
                "input": "cau rong song han",
                "explanation": (
                    "Bốn từ trong câu lần lượt là cau, rong, song và han. "
                    "Đảo vị trí của chúng từ phải sang trái sẽ tạo thành dãy han, song, rong và cau. "
                    "Câu thu được sau khi nối lại là han song rong cau."
                ),
            },
        ],
        "solution": (
            "# Tách câu thành danh sách các từ rồi đảo ngược danh sách đó\n"
            "s = input()\n"
            "ds_tu = s.split()\n"
            "ds_tu.reverse()\n"
            "print(' '.join(ds_tu))"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("hoc sinh da nang", 1),
            ("cau rong song han", 1),
            ("bien my khe", 1),
            ("danang", 1),
            ("   hai   chau   thanh   khe   ", 2),
            ("Mot Hai Ba Bon Nam Sau", 2),
            ("A", 2),
            ("   ".join(["son", "tra", "ngu", "hanh", "son"] * 30), 2),
            (_gen_word_seq(300, seed=5), 2),
            (_gen_word_seq(1200, seed=19), 2),
        ],
    },
    # 3. XK014
    {
        "id": "XK014",
        "title": "Rút gọn ký tự giống nhau liền kề",
        "filename": "XOAKEGIONG.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tại phòng máy Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, chiếc bàn phím cũ của nhóm bạn Thảo My hay bị kẹt phím khi gõ văn bản. "
            "Mỗi lần ấn một chữ cái, màn hình có thể hiện lặp lại liên tiếp nhiều chữ giống hệt nhau thành từng cụm dài rất khó đọc. "
            "Thảo My cần khôi phục lại đoạn ghi chú bằng cách gom mỗi cụm ký tự giống nhau đứng cạnh nhau về đúng một chữ cái duy nhất. "
            "Em hãy giúp bạn xử lý gọn gàng chuỗi ký tự này."
        ),
        "requirement": (
            "Cho một xâu ký tự S gồm các chữ cái tiếng Anh viết thường. "
            "Hãy xóa bớt các ký tự giống nhau đứng liền kề nhau sao cho mỗi đoạn liên tiếp các ký tự giống nhau chỉ còn giữ lại đúng một ký tự."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu ký tự S.",
        "outputDesc": "Một dòng duy nhất là xâu thu được sau khi rút gọn các ký tự giống nhau liền kề.",
        "constraints": "1 <= độ dài S <= 10^5; S chỉ gồm các chữ cái tiếng Anh viết thường a..z.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không quá 200 ký tự.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "aaabbcddaa",
                "explanation": (
                    "Xâu aaabbcddaa chia thành năm cụm liên tiếp gồm aaa, bb, c, dd và aa. "
                    "Mỗi cụm chỉ giữ lại đúng một chữ cái đại diện lần lượt là a, b, c, d và a. "
                    "Nối chúng theo thứ tự ban đầu ta thu được xâu abcda."
                ),
            },
            {
                "input": "dddaannnaangg",
                "explanation": (
                    "Các cụm chữ cái đứng sát nhau trong xâu lần lượt là ddd, aa, nnn, aa, n và gg. "
                    "Sau khi thu gọn từng cụm về một ký tự duy nhất, ta lần lượt có d, a, n, a, n và g. "
                    "Xâu khôi phục cuối cùng chính là danang."
                ),
            },
        ],
        "solution": (
            "# Duyệt xâu và chỉ giữ lại ký tự khác với ký tự đứng ngay trước nó\n"
            "s = input().strip()\n"
            "kq = []\n"
            "truoc = ''\n"
            "for ch in s:\n"
            "    if ch != truoc:\n"
            "        kq.append(ch)\n"
            "        truoc = ch\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("aaabbcddaa", 1),
            ("dddaannnaangg", 1),
            ("abcdef", 1),
            ("zzzzzz", 1),
            ("m", 2),
            ("ababababab", 2),
            ("a" * 5000 + "b" * 5000 + "a" * 5000, 2),
            ("cccaaaauuuurrrrooooonnnngggg" * 200, 2),
            ("x" * 20000, 2),
            ("aaabbbcccdddeee" * 1500, 2),
        ],
    },
    # 4. XK015
    {
        "id": "XK015",
        "title": "Đếm số lần xuất hiện xâu mẫu",
        "filename": "DEMXAUCON.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong dự án sưu tầm câu đố dân gian của đội học sinh Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, các bạn số hóa nhiều đoạn chuỗi tín hiệu thành văn bản chữ thường. "
            "Thầy giáo giao cho bạn Quốc Bảo kiểm tra tần suất xuất hiện của một đoạn mã mẫu ngắn bên trong chuỗi tín hiệu lớn, kể cả trường hợp hai lần xuất hiện gối chồng một phần lên nhau. "
            "Nếu tự rà bằng mắt trên hàng nghìn chữ cái sẽ rất dễ bỏ sót những vị trí lồng ghép. "
            "Em hãy viết chương trình giúp Quốc Bảo đếm thật chính xác."
        ),
        "requirement": (
            "Cho xâu văn bản T và xâu mẫu P chỉ gồm các chữ cái tiếng Anh viết thường. "
            "Hãy đếm số vị trí bắt đầu khác nhau trong T mà đoạn con kể từ vị trí đó trùng khớp hoàn toàn với P (cho phép các lần xuất hiện gối chồng lên nhau)."
        ),
        "inputDesc": (
            "Dòng 1 chứa xâu văn bản T. "
            "Dòng 2 chứa xâu mẫu P."
        ),
        "outputDesc": "Một số nguyên duy nhất là số lần xâu mẫu P xuất hiện trong T.",
        "constraints": "1 <= độ dài P <= độ dài T <= 10^4; T và P chỉ gồm chữ cái tiếng Anh viết thường.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu T không quá 200 ký tự.",
            "Subtest 2 (60%): Độ dài xâu T lên đến 10^4 ký tự.",
        ],
        "examples": [
            {
                "input": "ababa\naba",
                "explanation": (
                    "Trong xâu ababa, mẫu aba xuất hiện lần thứ nhất từ vị trí đầu tiên đến ký tự thứ ba. "
                    "Từ ký tự thứ ba đến ký tự thứ năm lại tạo thành thêm một lần xuất hiện nữa gối chồng ở chữ a giữa. "
                    "Do đó tổng số lần xuất hiện của mẫu là 2."
                ),
            },
            {
                "input": "aaaaa\naa",
                "explanation": (
                    "Xâu aaaaa dài năm ký tự nên các đoạn dài hai ký tự bắt đầu ở bốn vị trí liên tiếp đầu tiên đều khớp với aa. "
                    "Cụ thể là các cặp chỉ số (1, 2), (2, 3), (3, 4) và (4, 5). "
                    "Như vậy xâu mẫu xuất hiện tất cả 4 lần."
                ),
            },
        ],
        "solution": (
            "# Tìm từng vị trí xuất hiện của P trong T bằng phương thức find dịch từng bước\n"
            "t = input().strip()\n"
            "p = input().strip()\n"
            "dem = 0\n"
            "bat_dau = 0\n"
            "while True:\n"
            "    vt = t.find(p, bat_dau)\n"
            "    if vt == -1:\n"
            "        break\n"
            "    dem += 1\n"
            "    bat_dau = vt + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "t = input().strip()\n"
            "p = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("ababa\naba", 1),
            ("aaaaa\naa", 1),
            ("danangdanang\ndanang", 1),
            ("songhan\ncau", 1),
            ("abc\nabc", 2),
            ("k\nk", 2),
            ("abababababababa\nababa", 2),
            (("abcab" * 1000) + "\nabcab", 2),
            (("a" * 5000) + "\n" + ("a" * 200), 2),
            (("danang" * 1500) + "\nangda", 2),
        ],
    },
    # 5. XK016
    {
        "id": "XK016",
        "title": "Kiểm tra xâu dãy con",
        "filename": "DAYCONXAU.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Nhân dịp trại hè Tin học tổ chức gần chân núi Ngũ Hành Sơn, thầy phụ trách bày ra mật thư ẩn chứa từ khóa bí mật trong một bức điện dài. "
            "Từ khóa được xem là ẩn hợp lệ nếu có thể xóa bớt một số chữ cái tùy ý khỏi bức điện mà vẫn giữ nguyên thứ tự các chữ cái còn lại để tạo đúng từ khóa đó. "
            "Nhóm của bạn Khánh Linh cần xác nhận nhanh bức điện vừa thu được có chứa từ khóa chỉ đường hay không. "
            "Em hãy viết chương trình giúp nhóm bạn kiểm tra."
        ),
        "requirement": (
            "Cho hai xâu chữ cái thường A và B. "
            "Hãy kiểm tra xem xâu A có phải là một dãy con (subsequence) của xâu B hay không, tức có thể chọn một số ký tự trong B theo đúng thứ tự từ trái sang phải để ghép thành A."
        ),
        "inputDesc": (
            "Dòng 1 chứa xâu A gồm các chữ cái tiếng Anh viết thường. "
            "Dòng 2 chứa xâu B gồm các chữ cái tiếng Anh viết thường."
        ),
        "outputDesc": "In ra YES nếu A là dãy con của B, ngược lại in ra NO.",
        "constraints": "1 <= độ dài A, B <= 10^5; A và B chỉ gồm chữ cái tiếng Anh viết thường.",
        "subtests": [
            "Subtest 1 (40%): Độ dài mỗi xâu không quá 200 ký tự.",
            "Subtest 2 (60%): Độ dài mỗi xâu lên đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "danang\ndxaenbang",
                "explanation": (
                    "Trong xâu dxaenbang, ta lần lượt chọn các chữ cái d, a, n, a, n và g theo đúng chiều từ trái sang phải. "
                    "Các chữ cái thừa x, e, b được bỏ đi mà không làm đảo trật tự của xâu cần tìm. "
                    "Vì ghép được trọn vẹn danang nên câu trả lời là YES."
                ),
            },
            {
                "input": "songhan\nsongnha",
                "explanation": (
                    "Bốn chữ cái đầu song đều xuất hiện theo đúng thứ tự ở đầu xâu songnha. "
                    "Tiếp theo cần tìm chữ h, chữ a rồi thêm một chữ n ở phía sau, nhưng sau chữ a ở cuối xâu không còn chữ n nào nữa. "
                    "Vì không thể tạo ra songhan nên kết quả là NO."
                ),
            },
        ],
        "solution": (
            "# Dùng hai con trỏ duyệt xâu B để khớp từng ký tự của A theo thứ tự\n"
            "a = input().strip()\n"
            "b = input().strip()\n"
            "i = 0\n"
            "len_a = len(a)\n"
            "for ch in b:\n"
            "    if i < len_a and ch == a[i]:\n"
            "        i += 1\n"
            "if i == len_a:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("danang\ndxaenbang", 1),
            ("songhan\nsongnha", 1),
            ("a\na", 1),
            ("abcd\nabc", 1),
            ("sontra\nsontra", 2),
            ("xyz\n" + "a" * 500 + "x" + "b" * 500 + "y" + "c" * 500 + "z", 2),
            ("xyz\n" + "a" * 500 + "x" + "b" * 500 + "z" + "c" * 500 + "y", 2),
            (("abcde" * 200) + "\n" + ("axbxcxdxe" * 200), 2),
            (("abcde" * 400) + "z\n" + ("axbxcxdxe" * 400), 2),
            (("danang" * 500) + "\n" + ("dxaenbang" * 500), 2),
        ],
    },
    # 6. XK017
    {
        "id": "XK017",
        "title": "Tìm từ dài nhất trong câu",
        "filename": "TUDAINHAT.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Câu lạc bộ Báo tường Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê đang biên tập bài viết giới thiệu vẻ đẹp các cây cầu bắc qua sông Hàn. "
            "Trước khi trình bày lên khổ giấy lớn, bạn Thùy Dương muốn thống kê số từ của mỗi câu khẩu hiệu không dấu và xác định từ có nhiều chữ cái nhất để chọn cỡ chữ phù hợp. "
            "Nếu có nhiều từ cùng đạt độ dài lớn nhất thì ưu tiên ghi nhận từ xuất hiện đầu tiên. "
            "Em hãy viết chương trình giúp Thùy Dương thực hiện bảng thống kê này."
        ),
        "requirement": (
            "Cho một câu không dấu gồm nhiều từ cách nhau bởi một hoặc nhiều dấu cách. "
            "Hãy tìm từ dài nhất xuất hiện đầu tiên trong câu, độ dài của từ đó và tổng số từ có trong câu."
        ),
        "inputDesc": "Một dòng duy nhất chứa câu không dấu S gồm các chữ cái tiếng Anh và dấu cách.",
        "outputDesc": (
            "Dòng 1 in từ dài nhất đầu tiên tìm thấy. "
            "Dòng 2 in hai số nguyên cách nhau một dấu cách là độ dài của từ đó và tổng số từ trong câu."
        ),
        "constraints": "1 <= độ dài S <= 10^5; S có ít nhất một từ và chỉ gồm chữ cái tiếng Anh (a-z, A-Z) cùng dấu cách.",
        "subtests": [
            "Subtest 1 (40%): Độ dài S không quá 200 ký tự và gồm tối đa 20 từ.",
            "Subtest 2 (60%): Độ dài S lên đến 10^5 ký tự với nhiều từ.",
        ],
        "examples": [
            {
                "input": "truong tieu hoc huynh ngoc hue",
                "explanation": (
                    "Câu gồm tất cả 6 từ với độ dài lần lượt là 6, 4, 3, 5, 4 và 3 chữ cái. "
                    "Từ dài nhất duy nhất là truong gồm 6 ký tự. "
                    "Do đó dòng đầu in truong và dòng hai in hai số 6 và 6."
                ),
            },
            {
                "input": "da nang thanh pho dang song",
                "explanation": (
                    "Câu có tổng cộng 6 từ gồm da, nang, thanh, pho, dang và song. "
                    "Từ thanh có 5 chữ cái là độ dài lớn nhất trong cả câu. "
                    "Vì vậy dòng một in thanh và dòng hai in 5 6."
                ),
            },
        ],
        "solution": (
            "# Tách các từ, đếm tổng số từ và tìm từ dài nhất xuất hiện đầu tiên\n"
            "s = input()\n"
            "cac_tu = s.split()\n"
            "tu_dai_nhat = cac_tu[0]\n"
            "max_len = len(tu_dai_nhat)\n"
            "for tu in cac_tu:\n"
            "    if len(tu) > max_len:\n"
            "        max_len = len(tu)\n"
            "        tu_dai_nhat = tu\n"
            "print(tu_dai_nhat)\n"
            "print(max_len, len(cac_tu))"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("truong tieu hoc huynh ngoc hue", 1),
            ("da nang thanh pho dang song", 1),
            ("song han dep lam", 1),
            ("vietnam", 1),
            ("  mot   hai   ba   bon   nam  ", 2),
            ("cau TranThiLy va cau NguyenVanTroi tai DaNang", 2),
            ("a bb ccc ddd ee f", 2),
            (" ".join(["hoa", "vang", "son", "tra", "nguhanhson", "lienchieu"] * 100), 2),
            (_gen_word_seq(1000, seed=13) + " thanhphodanang " + _gen_word_seq(500, seed=21), 2),
            (" ".join(["abcde", "fghij", "klmno", "pqrst"] * 500), 2),
        ],
    },
    # 7. TG011
    {
        "id": "TG011",
        "title": "Số ngày của tháng",
        "filename": "NGAYTHANG.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu học kỳ mới ở Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, lớp 4C thiết kế tờ lịch treo tường theo dõi lịch trực nhật và chăm sóc bồn hoa. "
            "Khi lập bảng cho các tháng khác nhau trong nhiều năm, bạn Hải Nam cần biết chắc chắn mỗi tháng có đúng bao nhiêu ngày để kẻ đủ số ô. "
            "Riêng tháng hai lại thay đổi giữa năm thường và năm nhuận nên rất dễ nhầm lẫn. "
            "Em hãy viết chương trình giúp Hải Nam tra cứu nhanh số ngày của bất kỳ tháng nào."
        ),
        "requirement": (
            "Cho hai số nguyên dương M và Y lần lượt biểu diễn tháng và năm theo dương lịch. "
            "Hãy cho biết tháng M của năm Y có bao nhiêu ngày, lưu ý năm nhuận là năm chia hết cho 400 hoặc chia hết cho 4 nhưng không chia hết cho 100."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương M và Y cách nhau một dấu cách.",
        "outputDesc": "Một số nguyên duy nhất là số ngày của tháng M trong năm Y.",
        "constraints": "1 <= M <= 12; 1 <= Y <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): Năm Y nằm trong khoảng từ 1900 đến 2100.",
            "Subtest 2 (60%): Năm Y lên đến 10^5, bao gồm các năm thế kỷ đặc biệt.",
        ],
        "examples": [
            {
                "input": "2 2024",
                "explanation": (
                    "Năm 2024 chia hết cho 4 và không chia hết cho 100 nên đây là năm nhuận. "
                    "Vì vậy tháng 2 của năm 2024 có đủ 29 ngày."
                ),
            },
            {
                "input": "4 2025",
                "explanation": (
                    "Tháng 4 thuộc nhóm các tháng luôn có ba mươi ngày không phụ thuộc năm nhuận hay năm thường. "
                    "Do đó số ngày của tháng 4 năm 2025 là 30."
                ),
            },
        ],
        "solution": (
            "# Xác định số ngày theo tháng và quy tắc năm nhuận dương lịch\n"
            "m, y = map(int, input().split())\n"
            "if m in (1, 3, 5, 7, 8, 10, 12):\n"
            "    print(31)\n"
            "elif m in (4, 6, 9, 11):\n"
            "    print(30)\n"
            "else:\n"
            "    if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):\n"
            "        print(29)\n"
            "    else:\n"
            "        print(28)"
        ),
        "starterCode": (
            "m, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 2024", 1),
            ("4 2025", 1),
            ("2 2023", 1),
            ("8 2025", 1),
            ("2 1900", 2),
            ("2 2000", 2),
            ("2 2400", 2),
            ("2 1", 2),
            ("11 99999", 2),
            ("2 100000", 2),
        ],
    },
    # 8. TG012
    {
        "id": "TG012",
        "title": "Giờ kết thúc chiếu phim",
        "filename": "CHIEUPHIM.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tối cuối tuần, rạp chiếu phim thiếu nhi gần công viên 29/3 ở Đà Nẵng tổ chức buổi chiếu liền mạch nhiều tập phim hoạt hình khoa học cho học sinh tiểu học. "
            "Mỗi tập có thời lượng như nhau và giữa hai tập liên tiếp có một khoảng nghỉ ngắn để các bạn thư giãn mắt. "
            "Bố của bạn Bảo Ngọc muốn biết chính xác giờ và phút kết thúc của cả đợt chiếu để đến đón con đúng lúc. "
            "Em hãy tính giúp gia đình bạn theo đồng hồ 24 giờ."
        ),
        "requirement": (
            "Buổi chiếu bắt đầu lúc H giờ M phút và chiếu liên tiếp K tập phim, mỗi tập dài L phút, giữa hai tập liên tiếp nghỉ đúng R phút (không tính nghỉ sau tập cuối). "
            "Hãy tính giờ và phút kết thúc buổi chiếu theo đồng hồ 24 giờ (từ 0 giờ 0 phút đến 23 giờ 59 phút)."
        ),
        "inputDesc": "Một dòng chứa năm số nguyên H, M, K, L, R cách nhau bởi dấu cách.",
        "outputDesc": "Hai số nguyên cách nhau một dấu cách là giờ và phút kết thúc.",
        "constraints": "0 <= H <= 23; 0 <= M <= 59; 1 <= K <= 1000; 1 <= L <= 300; 0 <= R <= 60.",
        "subtests": [
            "Subtest 1 (40%): K <= 10 và buổi chiếu kết thúc trong cùng ngày.",
            "Subtest 2 (60%): K <= 1000, thời gian chiếu có thể kéo dài qua nửa đêm sang ngày hôm sau.",
        ],
        "examples": [
            {
                "input": "19 30 2 45 10",
                "explanation": (
                    "Hai tập phim kéo dài 2 nhân 45 bằng 90 phút, cộng thêm 1 lần nghỉ giữa hai tập là 10 phút nên tổng thời lượng là 100 phút. "
                    "Bắt đầu từ 19 giờ 30 phút cộng thêm 100 phút (1 giờ 40 phút) sẽ kết thúc đúng lúc 21 giờ 10 phút. "
                    "Vì vậy hai số cần tìm là 21 và 10."
                ),
            },
            {
                "input": "22 40 3 35 5",
                "explanation": (
                    "Ba tập phim chiếm 3 nhân 35 bằng 105 phút cùng 2 lần nghỉ giữa các tập là 10 phút, tổng cộng 115 phút. "
                    "Cộng 115 phút vào mốc 22 giờ 40 phút sẽ vượt qua 24 giờ và sang ngày mới lúc 0 giờ 35 phút. "
                    "Do đó đồng hồ 24 giờ hiển thị 0 và 35."
                ),
            },
        ],
        "solution": (
            "# Quy đổi sang phút trong ngày, cộng tổng thời lượng rồi lấy dư cho 1440\n"
            "h, m, k, l, r = map(int, input().split())\n"
            "thoi_luong = k * l + (k - 1) * r\n"
            "ket_thuc = (h * 60 + m + thoi_luong) % 1440\n"
            "print(ket_thuc // 60, ket_thuc % 60)"
        ),
        "starterCode": (
            "h, m, k, l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("19 30 2 45 10", 1),
            ("22 40 3 35 5", 1),
            ("8 0 1 50 15", 1),
            ("14 15 4 20 0", 1),
            ("23 59 1 1 60", 2),
            ("0 0 10 144 0", 2),
            ("20 5 100 25 5", 2),
            ("12 30 500 40 10", 2),
            ("23 55 1000 300 60", 2),
            ("6 45 365 60 15", 2),
        ],
    },
    # 9. TG013
    {
        "id": "TG013",
        "title": "Khoảng cách giữa hai ngày",
        "filename": "HIEUNGAY.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê phát động phong trào trồng cây xanh tại vườn trường từ một ngày khởi công cho đến ngày tổng kết trong cùng năm học. "
            "Ban chỉ huy Liên đội muốn biết đợt thi đua diễn ra trong đúng bao nhiêu ngày chênh lệch giữa hai mốc lịch để phân công lịch tưới cây đều đặn cho các lớp. "
            "Vì các tháng có số ngày khác nhau và năm nhuận còn thêm ngày 29 tháng 2 nên tính nhẩm rất dễ sai lệch. "
            "Em hãy viết chương trình tính giúp Liên đội."
        ),
        "requirement": (
            "Cho năm Y và hai ngày hợp lệ (d1, m1) và (d2, m2) trong cùng năm Y sao cho ngày thứ nhất không muộn hơn ngày thứ hai. "
            "Hãy tính số ngày chênh lệch từ ngày (d1, m1) đến ngày (d2, m2)."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương Y là số năm. "
            "Dòng 2 chứa hai số nguyên dương d1 và m1 là ngày và tháng của mốc thứ nhất. "
            "Dòng 3 chứa hai số nguyên dương d2 và m2 là ngày và tháng của mốc thứ hai."
        ),
        "outputDesc": "Một số nguyên duy nhất là số ngày chênh lệch giữa hai mốc lịch.",
        "constraints": "1 <= Y <= 10^5; hai ngày đều hợp lệ trong năm Y và ngày 1 <= ngày 2.",
        "subtests": [
            "Subtest 1 (40%): Hai ngày thuộc cùng một tháng hoặc hai tháng liền kề.",
            "Subtest 2 (60%): Hai ngày bất kỳ trong cùng năm Y, có xét cả năm thường và năm nhuận.",
        ],
        "examples": [
            {
                "input": "2024\n25 2\n5 3",
                "explanation": (
                    "Năm 2024 là năm nhuận nên tháng 2 có 29 ngày. "
                    "Từ ngày 25 tháng 2 đến hết ngày 29 tháng 2 là 4 ngày, cộng thêm 5 ngày đầu tháng 3 được tổng cộng 9 ngày. "
                    "Vì vậy khoảng cách giữa hai ngày là 9."
                ),
            },
            {
                "input": "2025\n10 1\n10 4",
                "explanation": (
                    "Năm 2025 là năm thường nên tháng 2 chỉ có 28 ngày. "
                    "Số ngày chênh lệch gồm 21 ngày còn lại của tháng 1, cộng 28 ngày tháng 2, cộng 31 ngày tháng 3 và 10 ngày tháng 4. "
                    "Tổng bốn khoảng này bằng 90 ngày."
                ),
            },
        ],
        "solution": (
            "# Tính thứ tự từng ngày trong năm rồi lấy hiệu hai thứ tự đó\n"
            "y = int(input())\n"
            "d1, m1 = map(int, input().split())\n"
            "d2, m2 = map(int, input().split())\n"
            "ngay_thang = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):\n"
            "    ngay_thang[2] = 29\n"
            "thu_tu_1 = d1\n"
            "for th in range(1, m1):\n"
            "    thu_tu_1 += ngay_thang[th]\n"
            "thu_tu_2 = d2\n"
            "for th in range(1, m2):\n"
            "    thu_tu_2 += ngay_thang[th]\n"
            "print(thu_tu_2 - thu_tu_1)"
        ),
        "starterCode": (
            "y = int(input())\n"
            "d1, m1 = map(int, input().split())\n"
            "d2, m2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2024\n25 2\n5 3", 1),
            ("2025\n10 1\n10 4", 1),
            ("2025\n12 6\n12 6", 1),
            ("2023\n28 2\n1 3", 1),
            ("1900\n28 2\n1 3", 2),
            ("2000\n28 2\n1 3", 2),
            ("2024\n1 1\n31 12", 2),
            ("2025\n1 1\n31 12", 2),
            ("100000\n15 2\n20 11", 2),
            ("99999\n31 1\n30 9", 2),
        ],
    },
    # 10. TG014
    {
        "id": "TG014",
        "title": "Đồng hồ sau một giây",
        "filename": "SAUMOTGIAY.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trên bến tàu du lịch sông Hàn gần cầu Rồng, bảng đồng hồ điện tử hiển thị thời gian đếm giờ xuất bến theo định dạng đủ hai chữ số cho từng mục giờ, phút và giây. "
            "Khi tham quan cùng lớp 5A Trường Tiểu học Huỳnh Ngọc Huệ, bạn Tuấn Kiệt rất thích cách nhảy số ở thời khắc chuyển phút, chuyển giờ và nhất là lúc nửa đêm. "
            "Kiệt muốn tự lập trình mô phỏng bước nhảy kế tiếp của chiếc đồng hồ sau đúng một giây. "
            "Em hãy viết chương trình giúp bạn hiển thị thật chuẩn xác."
        ),
        "requirement": (
            "Cho thời điểm hiện tại gồm ba số nguyên H (giờ), M (phút) và S (giây) trên đồng hồ 24 giờ. "
            "Hãy in ra thời điểm sau đúng 1 giây ở định dạng chuẩn HH:MM:SS, trong đó mỗi thành phần luôn có đủ 2 chữ số (thêm chữ số 0 ở trước nếu nhỏ hơn 10)."
        ),
        "inputDesc": "Một dòng chứa ba số nguyên H, M, S cách nhau bởi dấu cách.",
        "outputDesc": "Một xâu duy nhất biểu diễn thời điểm sau 1 giây theo đúng định dạng HH:MM:SS.",
        "constraints": "0 <= H <= 23; 0 <= M <= 59; 0 <= S <= 59.",
        "subtests": [
            "Subtest 1 (40%): Giây S nhỏ hơn 59 nên không xảy ra nhớ sang phút.",
            "Subtest 2 (60%): Mọi thời điểm hợp lệ kể cả khi chuyển phút, chuyển giờ hoặc qua 00:00:00.",
        ],
        "examples": [
            {
                "input": "7 59 59",
                "explanation": (
                    "Cộng thêm 1 giây vào 59 giây làm giây quay về 00 và nhớ 1 sang phút. "
                    "Phút từ 59 tăng thành 60 nên quay về 00 và nhớ 1 sang giờ, nâng 7 giờ lên 08 giờ. "
                    "Do đó đồng hồ hiển thị 08:00:00."
                ),
            },
            {
                "input": "23 59 59",
                "explanation": (
                    "Thời điểm 23 giờ 59 phút 59 giây là giây cuối cùng của một ngày. "
                    "Sau đúng 1 giây nữa, giây, phút và giờ lần lượt quay tròn về không để bước sang ngày mới. "
                    "Định dạng chuẩn hai chữ số cho mỗi phần sẽ là 00:00:00."
                ),
            },
        ],
        "solution": (
            "# Tăng thêm 1 giây và xử lý tràn phút, tràn giờ rồi định dạng đủ 2 chữ số\n"
            "h, m, s = map(int, input().split())\n"
            "s += 1\n"
            "if s == 60:\n"
            "    s = 0\n"
            "    m += 1\n"
            "    if m == 60:\n"
            "        m = 0\n"
            "        h += 1\n"
            "        if h == 24:\n"
            "            h = 0\n"
            "print(f'{h:02d}:{m:02d}:{s:02d}')"
        ),
        "starterCode": (
            "h, m, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("0 0 0", 1),
            ("8 15 30", 1),
            ("9 9 8", 1),
            ("23 45 58", 1),
            ("7 59 59", 2),
            ("23 59 59", 2),
            ("12 34 59", 2),
            ("0 59 59", 2),
            ("9 9 9", 2),
            ("19 0 59", 2),
        ],
    },
    # 11. TG015
    {
        "id": "TG015",
        "title": "Kiểm tra ngày hợp lệ",
        "filename": "NGAYHOPLE.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Khi thu phiếu đăng ký tham gia hội thi kể chuyện lịch sử tại Bảo tàng Đà Nẵng, cô phụ trách thấy một số bạn ghi nhầm ngày sinh như ngày 31 tháng 4 hoặc ngày 29 tháng 2 của năm thường. "
            "Bạn Phương Anh được nhờ rà soát toàn bộ bộ ba ngày, tháng, năm trên danh sách trước khi in giấy chứng nhận cho thí sinh. "
            "Để tránh bỏ sót các lỗi khó nhận ra ở những năm thế kỷ, Phương Anh muốn dùng máy tính kiểm tra tự động. "
            "Em hãy viết chương trình giúp bạn xác thực từng ngày lịch."
        ),
        "requirement": (
            "Cho ba số nguyên dương D, M, Y lần lượt là ngày, tháng và năm. "
            "Hãy kiểm tra xem bộ ba (D, M, Y) có tạo thành một ngày hợp lệ theo lịch dương hay không."
        ),
        "inputDesc": "Một dòng chứa ba số nguyên dương D, M, Y cách nhau bởi dấu cách.",
        "outputDesc": "In ra YES nếu (D, M, Y) là ngày hợp lệ theo dương lịch, ngược lại in ra NO.",
        "constraints": "1 <= D, M <= 100; 1 <= Y <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): Tháng M khác 2 (không phụ thuộc năm nhuận).",
            "Subtest 2 (60%): Mọi bộ ba D, M, Y kể cả tháng 2 của năm nhuận và năm thế kỷ.",
        ],
        "examples": [
            {
                "input": "29 2 2024",
                "explanation": (
                    "Tháng 2 nằm trong phạm vi từ 1 đến 12 và năm 2024 chia hết cho 4 mà không chia hết cho 100 nên là năm nhuận. "
                    "Trong năm nhuận tháng 2 có 29 ngày, vì vậy ngày 29 hoàn toàn hợp lệ và đáp án là YES."
                ),
            },
            {
                "input": "31 4 2025",
                "explanation": (
                    "Tháng 4 theo dương lịch chỉ có tối đa 30 ngày. "
                    "Giá trị ngày bằng 31 vượt quá số ngày của tháng 4 nên mốc lịch này không tồn tại, ứng với NO."
                ),
            },
        ],
        "solution": (
            "# Kiểm tra tháng trong 1..12 rồi so sánh ngày với số ngày tối đa của tháng đó\n"
            "d, m, y = map(int, input().split())\n"
            "hop_le = False\n"
            "if 1 <= m <= 12:\n"
            "    ngay_toi_da = 31\n"
            "    if m in (4, 6, 9, 11):\n"
            "        ngay_toi_da = 30\n"
            "    elif m == 2:\n"
            "        if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):\n"
            "            ngay_toi_da = 29\n"
            "        else:\n"
            "            ngay_toi_da = 28\n"
            "    if 1 <= d <= ngay_toi_da:\n"
            "        hop_le = True\n"
            "if hop_le:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "d, m, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("31 4 2025", 1),
            ("31 7 2025", 1),
            ("15 13 2025", 1),
            ("32 1 2025", 1),
            ("29 2 2024", 2),
            ("29 2 1900", 2),
            ("29 2 2000", 2),
            ("30 2 2024", 2),
            ("28 2 99999", 2),
            ("29 2 100000", 2),
        ],
    },
    # 12. TG016
    {
        "id": "TG016",
        "title": "Hai đồng hồ vang cùng lúc",
        "filename": "CHUONGCUNGLUC.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong phòng thí nghiệm nhỏ ở phường Liên Chiểu, câu lạc bộ STEM của Trường Tiểu học Huỳnh Ngọc Huệ đặt hai chiếc đồng hồ hẹn giờ cùng khởi chạy tại đúng mốc 0 giờ 0 phút. "
            "Đồng hồ bấm chuông kêu đều đặn sau mỗi P phút, còn đồng hồ báo thức lại rung nhẹ sau mỗi Q phút. "
            "Các bạn muốn biết trong suốt T ngày liên tiếp có bao nhiêu lần cả hai thiết bị cùng phát tín hiệu đúng một phút để ghi chép chu kỳ thí nghiệm. "
            "Em hãy viết chương trình tính thật nhanh kết quả đó."
        ),
        "requirement": (
            "Bắt đầu từ phút 0, đồng hồ thứ nhất phát tín hiệu sau mỗi P phút (tại các phút P, 2P, 3P, ...) và đồng hồ thứ hai phát tín hiệu sau mỗi Q phút (tại các phút Q, 2Q, 3Q, ...). "
            "Hãy đếm số lần cả hai đồng hồ vang lên cùng một lúc trong khoảng thời gian từ phút 1 đến phút T nhân 1440 (tức trong T ngày)."
        ),
        "inputDesc": "Một dòng chứa ba số nguyên dương P, Q, T cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên duy nhất là số lần hai đồng hồ vang lên cùng lúc trong T ngày.",
        "constraints": "1 <= P, Q <= 10^6; 1 <= T <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): T <= 100 và P, Q <= 1000.",
            "Subtest 2 (60%): P, Q <= 10^6 và T lên đến 10^9.",
        ],
        "examples": [
            {
                "input": "12 18 1",
                "explanation": (
                    "Bội chung nhỏ nhất của 12 và 18 là 36, nên cứ sau mỗi 36 phút cả hai đồng hồ lại vang lên cùng lúc. "
                    "Trong 1 ngày có đúng 1440 phút, lấy 1440 chia nguyên cho 36 được 40. "
                    "Như vậy có 40 lần cả hai vang lên đồng thời."
                ),
            },
            {
                "input": "15 25 2",
                "explanation": (
                    "Chu kỳ trùng khớp của 15 phút và 25 phút là bội chung nhỏ nhất bằng 75 phút. "
                    "Trong 2 ngày có tổng cộng 2880 phút, và phần nguyên của 2880 chia cho 75 là 38. "
                    "Tổng số lần hai đồng hồ cùng vang trong hai ngày là 38."
                ),
            },
        ],
        "solution": (
            "# Tìm ước chung lớn nhất bằng thuật toán Euclid để tính bội chung nhỏ nhất\n"
            "p, q, t = map(int, input().split())\n"
            "a = p\n"
            "b = q\n"
            "while b > 0:\n"
            "    a, b = b, a % b\n"
            "bcnn = (p // a) * q\n"
            "tong_phut = t * 1440\n"
            "print(tong_phut // bcnn)"
        ),
        "starterCode": (
            "p, q, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("12 18 1", 1),
            ("15 25 2", 1),
            ("7 11 1", 1),
            ("60 60 10", 1),
            ("1 1 1000000000", 2),
            ("999983 999979 1000000000", 2),
            ("1000000 999999 500000000", 2),
            ("10000 10001 1", 2),
            ("360 540 123456789", 2),
            ("987654 654321 987654321", 2),
        ],
    },
    # 13. TG017
    {
        "id": "TG017",
        "title": "Gộp khung giờ ôn luyện",
        "filename": "GOPKHUNGGIO.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho kỳ thi Tin học trẻ thành phố Đà Nẵng, phòng thực hành tại Trường Tiểu học Huỳnh Ngọc Huệ đăng ký nhiều ca ôn luyện của các nhóm học sinh trong cùng một ngày. "
            "Một số khung giờ các nhóm đặt bị trùng chéo hoặc nối tiếp sát nhau khiến cô quản lý khó theo dõi tổng thời gian phòng thực sự hoạt động. "
            "Bạn Đức Anh muốn gộp các khoảng thời gian giao nhau hoặc chạm đầu mút thành từng khung liên tục. "
            "Em hãy tính tổng số phút phòng có tiết học và số khung giờ tách biệt sau khi gộp."
        ),
        "requirement": (
            "Cho N tiết ôn luyện trong ngày, mỗi tiết diễn ra trên đoạn thời gian [L_i, R_i] tính bằng phút kể từ 0 giờ (0 <= L_i < R_i <= 1440). "
            "Gộp mọi khoảng thời gian chồng lấn hoặc nối tiếp chạm đầu mút nhau thành một khung giờ liên tục; hãy tính tổng số phút có ít nhất một tiết diễn ra và số khung giờ tách biệt sau khi gộp."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N là số tiết ôn luyện. "
            "N dòng tiếp theo, mỗi dòng chứa hai số nguyên L_i và R_i cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng 1 in tổng số phút lớp học có ít nhất một tiết diễn ra. "
            "Dòng 2 in số khung giờ liên tục tách biệt sau khi đã gộp."
        ),
        "constraints": "1 <= N <= 10^4; 0 <= L_i < R_i <= 1440.",
        "subtests": [
            "Subtest 1 (40%): N <= 50 tiết ôn luyện.",
            "Subtest 2 (60%): N lên đến 10^4 tiết ôn luyện với nhiều khoảng chồng lấn phức tạp.",
        ],
        "examples": [
            {
                "input": "3\n480 540\n510 600\n660 720",
                "explanation": (
                    "Hai tiết [480, 540] và [510, 600] giao nhau nên gộp thành khung [480, 600] dài 120 phút. "
                    "Tiết [660, 720] tách rời phía sau tạo thành khung thứ hai dài 60 phút. "
                    "Tổng thời gian học là 180 phút và có tất cả 2 khung giờ tách biệt."
                ),
            },
            {
                "input": "4\n450 510\n510 550\n600 660\n700 740",
                "explanation": (
                    "Hai khoảng [450, 510] và [510, 550] nối tiếp chạm đầu mút 510 nên gộp thành một khung [450, 550] dài 100 phút. "
                    "Hai khoảng còn lại [600, 660] dài 60 phút và [700, 740] dài 40 phút không giao nhau. "
                    "Do đó tổng số phút hoạt động là 200 và số khung giờ sau gộp bằng 3."
                ),
            },
        ],
        "solution": (
            "# Sắp xếp các khoảng theo thời điểm bắt đầu rồi gộp các khoảng giao nhau\n"
            "n = int(input())\n"
            "ds_khoang = []\n"
            "for _ in range(n):\n"
            "    l, r = map(int, input().split())\n"
            "    ds_khoang.append((l, r))\n"
            "ds_khoang.sort()\n"
            "tong_phut = 0\n"
            "so_khung = 0\n"
            "cur_l, cur_r = ds_khoang[0]\n"
            "for idx in range(1, n):\n"
            "    l, r = ds_khoang[idx]\n"
            "    if l <= cur_r:\n"
            "        if r > cur_r:\n"
            "            cur_r = r\n"
            "    else:\n"
            "        tong_phut += cur_r - cur_l\n"
            "        so_khung += 1\n"
            "        cur_l = l\n"
            "        cur_r = r\n"
            "tong_phut += cur_r - cur_l\n"
            "so_khung += 1\n"
            "print(tong_phut)\n"
            "print(so_khung)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds_khoang = []\n"
            "for _ in range(n):\n"
            "    l, r = map(int, input().split())\n"
            "    ds_khoang.append((l, r))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3\n480 540\n510 600\n660 720", 1),
            ("4\n450 510\n510 550\n600 660\n700 740", 1),
            ("1\n0 1440", 1),
            ("4\n100 500\n150 200\n250 400\n120 480", 1),
            ("5\n300 350\n100 150\n200 250\n400 450\n500 550", 2),
            ("6\n10 50\n50 100\n100 200\n200 300\n300 400\n400 500", 2),
            ("5\n600 700\n550 650\n500 600\n700 800\n450 500", 2),
            (_gen_tg017(300, seed=17), 2),
            (_gen_tg017(1000, seed=31), 2),
            (_gen_tg017(2000, seed=43), 2),
        ],
    },
    # 14. DL011
    {
        "id": "DL011",
        "title": "Kiểm tra dãy số đối xứng",
        "filename": "DAYDOIXUNG.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "yes_no",
        "largeLimit": True,
        "story": (
            "Trong buổi thiết kế hàng đèn trang trí dọc sân Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, các bạn đánh mã số màu cho từng bóng đèn xếp thành một hàng thẳng. "
            "Cô Tổng phụ trách đề nghị hàng đèn phải có tính đối xứng, nghĩa là đọc dãy mã màu từ đầu này sang đầu kia giống hệt khi đọc ngược lại. "
            "Lớp trưởng Hoàng Phúc cần kiểm tra xem bản thiết kế dài hàng nghìn bóng đèn của lớp đã đạt yêu cầu đối xứng hay chưa. "
            "Em hãy viết chương trình kiểm tra giúp bạn."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Hãy kiểm tra xem dãy số đó có phải là dãy đối xứng (a_i = a_{N+1-i} với mọi vị trí i) hay không."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N là số lượng phần tử của dãy. "
            "Dòng 2 chứa N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra YES nếu dãy số đối xứng, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): N không quá 100 phần tử.",
            "Subtest 2 (60%): N lên đến 10^5 phần tử.",
        ],
        "examples": [
            {
                "input": "5\n3 8 5 8 3",
                "explanation": (
                    "Cặp phần tử đầu và cuối đều bằng 3, cặp tiếp theo đều bằng 8 và số chính giữa là 5. "
                    "Đọc dãy từ trái sang phải hay từ phải sang trái đều thu được 3 8 5 8 3 nên kết quả là YES."
                ),
            },
            {
                "input": "4\n2 7 9 2",
                "explanation": (
                    "Hai số ở hai đầu đều bằng 2 nhưng phần tử thứ hai là 7 lại khác phần tử thứ ba là 9. "
                    "Vì hai chiều đọc không trùng khớp nhau nên dãy không đối xứng, tương ứng NO."
                ),
            },
        ],
        "solution": (
            "# So sánh từng cặp phần tử đối xứng từ hai đầu tiến dần vào giữa\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "trai = 0\n"
            "phai = n - 1\n"
            "doi_xung = True\n"
            "while trai < phai:\n"
            "    if a[trai] != a[phai]:\n"
            "        doi_xung = False\n"
            "        break\n"
            "    trai += 1\n"
            "    phai -= 1\n"
            "if doi_xung:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n3 8 5 8 3", 1),
            ("4\n2 7 9 2", 1),
            ("1\n42", 1),
            ("2\n10 10", 1),
            ("2\n10 11", 2),
            ("6\n0 0 0 0 0 0", 2),
            (_gen_palin_arr(500, 10000, center=777), 2),
            (_gen_palin_arr(500, 10000, center=777, break_idx=499), 2),
            (_gen_palin_arr(1500, 1000000), 2),
            (_gen_palin_arr(1500, 1000000, break_idx=1200), 2),
        ],
    },
    # 15. DL012
    {
        "id": "DL012",
        "title": "Sắp xếp chẵn trước lẻ sau",
        "filename": "TACHCHANLE.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Ngày hội thể thao của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê tổ chức diễu hành qua hai cổng riêng cho các bạn đeo số báo danh chẵn và số báo danh lẻ. "
            "Ban tổ chức muốn gom toàn bộ số chẵn lên đầu danh sách rồi xếp tiếp toàn bộ số lẻ ra phía sau, nhưng vẫn giữ nguyên thứ tự đăng ký ban đầu trong mỗi nhóm. "
            "Bạn Quỳnh Anh phụ trách bảng danh sách điện tử muốn tự động sắp lại thật nhanh gọn. "
            "Em hãy viết chương trình giúp Quỳnh Anh."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên. "
            "Hãy sắp xếp lại dãy sao cho tất cả các số chẵn đứng ở phía trước theo đúng thứ tự ban đầu, tiếp theo là tất cả các số lẻ cũng giữ nguyên thứ tự ban đầu."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N. "
            "Dòng 2 chứa N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một dòng duy nhất in N số của dãy kết quả cách nhau bởi một dấu cách.",
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): N không quá 100 phần tử.",
            "Subtest 2 (60%): N lên đến 10^5 phần tử.",
        ],
        "examples": [
            {
                "input": "6\n5 2 9 4 7 6",
                "explanation": (
                    "Các số chẵn xuất hiện theo thứ tự từ trái sang phải là 2, 4 và 6. "
                    "Các số lẻ theo thứ tự ban đầu là 5, 9 và 7. "
                    "Đặt nhóm chẵn trước nhóm lẻ ta nhận được dãy 2 4 6 5 9 7."
                ),
            },
            {
                "input": "5\n1 8 3 0 11",
                "explanation": (
                    "Số 0 chia hết cho 2 nên cùng với 8 tạo thành nhóm số chẵn theo thứ tự là 8 rồi 0. "
                    "Ba số lẻ giữ nguyên vị trí tương đối là 1, 3 và 11. "
                    "Ghép hai nhóm lại ta thu được 8 0 1 3 11."
                ),
            },
        ],
        "solution": (
            "# Tách các số thành hai danh sách chẵn và lẻ rồi ghép lại\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "chan = []\n"
            "le = []\n"
            "for x in a:\n"
            "    if x % 2 == 0:\n"
            "        chan.append(str(x))\n"
            "    else:\n"
            "        le.append(str(x))\n"
            "print(' '.join(chan + le))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6\n5 2 9 4 7 6", 1),
            ("5\n1 8 3 0 11", 1),
            ("1\n7", 1),
            ("4\n2 4 6 8", 1),
            ("5\n9 7 5 3 1", 2),
            ("1\n0", 2),
            ("8\n1000000000 999999999 0 1 2 3 4 5", 2),
            (f"500\n{_gen_nonneg_arr(500, 1000, seed=11)}", 2),
            (f"1500\n{_gen_nonneg_arr(1500, 100000, seed=23)}", 2),
            (f"3000\n{_gen_nonneg_arr(3000, 1000000000, seed=37)}", 2),
        ],
    },
    # 16. DL013
    {
        "id": "DL013",
        "title": "Tìm số bị mất trong dãy",
        "filename": "SOBIMAT.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Thư viện Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê đánh số thứ tự liên tiếp từ 1 đến N+1 cho bộ thẻ mượn sách mới in. "
            "Khi bạn Nhật Minh kiểm kê lại hộp thẻ trước giờ ra chơi, Minh phát hiện hộp chỉ còn đúng N tấm thẻ xếp lộn xộn và bị rơi mất một thẻ duy nhất. "
            "Thay vì phải dò lần lượt từng số từ đầu đến cuối trong hàng chục nghìn tấm thẻ, Nhật Minh muốn nhờ máy tính chỉ ra ngay mã số thẻ còn thiếu. "
            "Em hãy viết chương trình giúp bạn."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương đôi một khác nhau, chứa đầy đủ tất cả các số từ 1 đến N+1 ngoại trừ đúng một số bị mất. "
            "Hãy tìm giá trị của số bị mất đó."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N. "
            "Dòng 2 chứa N số nguyên dương phân biệt nằm trong đoạn từ 1 đến N+1."
        ),
        "outputDesc": "Một số nguyên duy nhất là số bị mất trong đoạn từ 1 đến N+1.",
        "constraints": "1 <= N <= 10^5; các phần tử đôi một khác nhau và thuộc [1, N+1].",
        "subtests": [
            "Subtest 1 (40%): N không quá 1000.",
            "Subtest 2 (60%): N lên đến 10^5.",
        ],
        "examples": [
            {
                "input": "4\n3 1 5 2",
                "explanation": (
                    "Bộ số đầy đủ từ 1 đến 5 gồm 1, 2, 3, 4 và 5 có tổng bằng 15. "
                    "Bốn số hiện có là 3, 1, 5 và 2 cộng lại chỉ bằng 11. "
                    "Lấy 15 trừ 11 ta tìm ngay ra số bị thiếu là 4."
                ),
            },
            {
                "input": "5\n6 2 4 1 5",
                "explanation": (
                    "Tổng của sáu số liên tiếp từ 1 đến 6 bằng 21. "
                    "Năm số trong danh sách có tổng là 6 + 2 + 4 + 1 + 5 bằng 18. "
                    "Hiệu 21 trừ 18 cho thấy số bị mất là 3."
                ),
            },
        ],
        "solution": (
            "# Tính tổng đủ từ 1 đến N+1 rồi trừ đi tổng các phần tử hiện có\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong_du = (n + 1) * (n + 2) // 2\n"
            "tong_hien_co = sum(a)\n"
            "print(tong_du - tong_hien_co)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\n3 1 5 2", 1),
            ("5\n6 2 4 1 5", 1),
            ("1\n2", 1),
            ("1\n1", 1),
            ("6\n1 2 3 4 5 6", 2),
            ("6\n2 3 4 5 6 7", 2),
            (_gen_missing_seq(100, 57, step=13), 2),
            (_gen_missing_seq(500, 1, step=29), 2),
            (_gen_missing_seq(1500, 1501, step=37), 2),
            (_gen_missing_seq(3000, 1842, step=43), 2),
        ],
    },
    # 17. DL014
    {
        "id": "DL014",
        "title": "Loại bỏ số trùng lặp",
        "filename": "LOAITRUNGLAP.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Tại quầy bán vé tham quan Công viên Châu Á ở Đà Nẵng, máy quét mã thẻ đoàn học sinh tiểu học thỉnh thoảng quét lặp một mã nhiều lần khi các bạn đi qua cổng. "
            "Cô giáo phụ trách đoàn Trường Tiểu học Huỳnh Ngọc Huệ muốn lọc bỏ toàn bộ các mã bị ghi trùng để biết đúng danh sách học sinh đã vào cổng, đồng thời giữ nguyên thứ tự xuất hiện đầu tiên của từng em. "
            "Vì số lượt quét rất lớn nên việc dò bằng tay mất rất nhiều thời gian. "
            "Em hãy viết chương trình lọc giúp cô."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên. "
            "Hãy loại bỏ các phần tử trùng lặp trong dãy sao cho mỗi giá trị chỉ giữ lại đúng một lần ở vị trí xuất hiện đầu tiên của nó."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N. "
            "Dòng 2 chứa N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một dòng duy nhất in các phần tử duy nhất theo đúng thứ tự xuất hiện đầu tiên, cách nhau bởi một dấu cách.",
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): N không quá 500 phần tử.",
            "Subtest 2 (60%): N lên đến 10^5 phần tử.",
        ],
        "examples": [
            {
                "input": "7\n4 2 4 7 2 9 7",
                "explanation": (
                    "Duyệt từ trái sang phải, ta lần lượt ghi nhận các giá trị mới là 4, 2, 7 và 9. "
                    "Những lần xuất hiện lại của 4, 2 và 7 ở phía sau đều bị bỏ qua. "
                    "Dãy kết quả giữ nguyên thứ tự đầu tiên là 4 2 7 9."
                ),
            },
            {
                "input": "6\n10 5 10 10 3 5",
                "explanation": (
                    "Số 10 xuất hiện đầu tiên được giữ lại, kế tiếp là số 5 rồi đến số 3 ở vị trí thứ năm. "
                    "Các số 10 và 5 lặp lại sau đó không được thêm nữa. "
                    "Danh sách thu gọn cuối cùng là 10 5 3."
                ),
            },
        ],
        "solution": (
            "# Dùng tập hợp set để đánh dấu những giá trị đã gặp trong khi duyệt dãy\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "da_gap = set()\n"
            "ket_qua = []\n"
            "for x in a:\n"
            "    if x not in da_gap:\n"
            "        da_gap.add(x)\n"
            "        ket_qua.append(str(x))\n"
            "print(' '.join(ket_qua))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7\n4 2 4 7 2 9 7", 1),
            ("6\n10 5 10 10 3 5", 1),
            ("1\n99", 1),
            ("5\n8 8 8 8 8", 1),
            ("6\n0 1 2 3 4 5", 2),
            ("7\n1000000000 0 1000000000 5 0 9 5", 2),
            (f"500\n{_gen_nonneg_arr(500, 60, seed=7)}", 2),
            (f"1500\n{_gen_nonneg_arr(1500, 120, seed=19)}", 2),
            (f"2500\n{_gen_nonneg_arr(2500, 500, seed=31)}", 2),
            (f"3000\n{_gen_nonneg_arr(3000, 100000, seed=41)}", 2),
        ],
    },
    # 18. DL015
    {
        "id": "DL015",
        "title": "Đoạn con dài nhất có tổng không quá S",
        "filename": "DOANCONTONGS.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hội chợ sách thiếu nhi ven bờ đông sông Hàn bày bán một dãy N cuốn truyện đặt nối tiếp nhau trên giá dài, mỗi cuốn đều ghi rõ giá tiền nguyên dương. "
            "Bạn Thiên Ân mang theo số tiền S đồng và muốn chọn mua một đoạn gồm nhiều cuốn sách đứng liền kề nhau nhất sao cho tổng giá tiền không vượt quá số tiền đang có. "
            "Thiên Ân chỉ cần biết số lượng cuốn sách nhiều nhất có thể mua được trong một đoạn liên tiếp như vậy. "
            "Em hãy viết chương trình tìm giúp bạn."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N và số nguyên dương S. "
            "Hãy tìm độ dài lớn nhất của một đoạn con gồm các phần tử đứng liên tiếp nhau có tổng không vượt quá S (nếu không có đoạn nào thỏa mãn thì in 0)."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương N và S cách nhau bởi dấu cách. "
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N."
        ),
        "outputDesc": "Một số nguyên duy nhất là độ dài lớn nhất của đoạn con liên tiếp thỏa mãn.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9; 1 <= S <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): N không quá 500 phần tử.",
            "Subtest 2 (60%): N lên đến 10^5 phần tử.",
        ],
        "examples": [
            {
                "input": "6 10\n3 1 4 2 5 2",
                "explanation": (
                    "Đoạn con gồm bốn phần tử đầu tiên là 3, 1, 4, 2 có tổng bằng 10, đúng bằng giới hạn cho phép. "
                    "Mọi đoạn dài năm phần tử đều có tổng lớn hơn 10 nên không hợp lệ. "
                    "Vì vậy độ dài đoạn con liên tiếp lớn nhất là 4."
                ),
            },
            {
                "input": "5 7\n4 2 2 3 5",
                "explanation": (
                    "Đoạn ba phần tử liên tiếp 2, 2, 3 có tổng bằng 7 thỏa mãn điều kiện không vượt quá 7. "
                    "Không có đoạn bốn phần tử nào có tổng nhỏ hơn hoặc bằng 7. "
                    "Do đó đáp án tìm được bằng 3."
                ),
            },
        ],
        "solution": (
            "# Áp dụng kỹ thuật hai con trỏ cửa sổ trượt trên dãy số nguyên dương\n"
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "trai = 0\n"
            "tong = 0\n"
            "dai_nhat = 0\n"
            "for phai in range(n):\n"
            "    tong += a[phai]\n"
            "    while tong > s and trai <= phai:\n"
            "        tong -= a[trai]\n"
            "        trai += 1\n"
            "    do_dai = phai - trai + 1\n"
            "    if do_dai > dai_nhat:\n"
            "        dai_nhat = do_dai\n"
            "print(dai_nhat)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 10\n3 1 4 2 5 2", 1),
            ("5 7\n4 2 2 3 5", 1),
            ("4 3\n5 6 7 8", 1),
            ("5 100\n10 20 30 15 25", 1),
            ("1 10\n10", 2),
            ("1 9\n10", 2),
            ("5 2000000000\n1000000000 1000000000 1000000000 500000000 500000000", 2),
            (f"500 2500\n{_gen_pos_arr(500, 100, seed=13)}", 2),
            (f"1500 12000\n{_gen_pos_arr(1500, 300, seed=29)}", 2),
            (f"3000 5000000000\n{_gen_pos_arr(3000, 100000000, seed=47)}", 2),
        ],
    },
    # 19. DL016
    {
        "id": "DL016",
        "title": "Vị trí cân bằng đầu tiên",
        "filename": "VITRICANBANG.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trong giờ thực hành khoa học tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, lớp 5C xếp N thùng quà thành một hàng ngang từ trái sang phải, mỗi thùng ghi rõ khối lượng tính bằng gam. "
            "Cô giáo đố các bạn tìm vị trí đầu tiên trên hàng sao cho tổng khối lượng các thùng ở bên trái nó bằng đúng tổng khối lượng các thùng ở bên phải nó. "
            "Bạn Mỹ Duyên muốn xác định vị trí cân bằng đó cùng tổng khối lượng mỗi bên để đặt tấm biển chia khu vực. "
            "Em hãy viết chương trình tìm giúp Duyên."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N (đánh số từ 1 đến N). "
            "Vị trí i được gọi là vị trí cân bằng nếu tổng các phần tử đứng trước i bằng tổng các phần tử đứng sau i (nếu không có phần tử nào ở một phía thì tổng phía đó bằng 0). "
            "Hãy tìm vị trí cân bằng đầu tiên; nếu tồn tại thì in vị trí đó ở dòng 1 và tổng một bên ở dòng 2, ngược lại in 0 ở dòng 1 và tổng cả dãy ở dòng 2."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N. "
            "Dòng 2 chứa N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Nếu có vị trí cân bằng: dòng 1 in vị trí cân bằng nhỏ nhất (từ 1 đến N), dòng 2 in tổng các phần tử ở một bên. "
            "Nếu không có: dòng 1 in 0, dòng 2 in tổng tất cả các phần tử của dãy."
        ),
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): N không quá 1000 phần tử.",
            "Subtest 2 (60%): N lên đến 10^5 phần tử.",
        ],
        "examples": [
            {
                "input": "5\n2 4 7 1 5",
                "explanation": (
                    "Xét vị trí thứ 3 có giá trị là 7, tổng các số bên trái là 2 + 4 bằng 6. "
                    "Tổng các số bên phải vị trí này là 1 + 5 cũng bằng 6. "
                    "Đây là vị trí cân bằng đầu tiên nên dòng một in 3 và dòng hai in 6."
                ),
            },
            {
                "input": "6\n4 2 3 8 5 4",
                "explanation": (
                    "Tại vị trí thứ 4 mang giá trị 8, ba số bên trái cộng lại là 4 + 2 + 3 bằng 9. "
                    "Hai số bên phải là 5 và 4 cũng có tổng bằng 9. "
                    "Do đó vị trí cân bằng đầu tiên là 4 với tổng mỗi bên bằng 9."
                ),
            },
        ],
        "solution": (
            "# Duyệt từ trái sang phải, cập nhật tổng bên trái và suy ra tổng bên phải\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong_all = sum(a)\n"
            "tong_trai = 0\n"
            "vi_tri = 0\n"
            "gia_tri_dong_2 = tong_all\n"
            "for i in range(n):\n"
            "    tong_phai = tong_all - tong_trai - a[i]\n"
            "    if tong_trai == tong_phai:\n"
            "        vi_tri = i + 1\n"
            "        gia_tri_dong_2 = tong_trai\n"
            "        break\n"
            "    tong_trai += a[i]\n"
            "print(vi_tri)\n"
            "print(gia_tri_dong_2)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n2 4 7 1 5", 1),
            ("6\n4 2 3 8 5 4", 1),
            ("4\n1 2 3 4", 1),
            ("1\n15", 1),
            ("5\n9 0 0 0 0", 2),
            ("5\n0 0 0 0 12", 2),
            ("7\n3 2 0 5 0 2 3", 2),
            (_gen_palin_arr(400, 5000, center=999), 2),
            (f"1500\n{_gen_pos_arr(1500, 200, seed=17)}", 2),
            (_gen_palin_arr(1500, 100000, center=12345), 2),
        ],
    },
    # 20. DT011
    {
        "id": "DT011",
        "title": "Phối bộ trang phục biểu diễn",
        "filename": "PHOITRANGPHUC.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đội văn nghệ Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê chuẩn bị trang phục cho đêm diễn chào mừng lễ hội pháo hoa quốc tế Đà Nẵng. "
            "Tủ đồ của đội có A kiểu áo, B kiểu quần và C đôi giày khác nhau để phối thành từng bộ gồm đủ một áo, một quần và một đôi giày. "
            "Tuy nhiên cô biên đạo loại bỏ đúng K cặp áo quần không hợp màu với nhau để tiết mục lên sân khấu đẹp mắt hơn. "
            "Em hãy giúp đội tính xem có tất cả bao nhiêu cách phối trang phục hợp lệ."
        ),
        "requirement": (
            "Có A chiếc áo khác nhau, B chiếc quần khác nhau và C đôi giày khác nhau. "
            "Biết rằng có đúng K cặp (áo, quần) không hợp màu bị loại bỏ, hãy đếm số bộ trang phục khác nhau gồm 1 áo, 1 quần và 1 đôi giày có thể chọn."
        ),
        "inputDesc": "Một dòng chứa bốn số nguyên A, B, C, K cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên duy nhất là số bộ trang phục hợp lệ có thể phối.",
        "constraints": "1 <= A, B, C <= 10^4; 0 <= K < A * B.",
        "subtests": [
            "Subtest 1 (40%): A, B, C không quá 50.",
            "Subtest 2 (60%): A, B, C lên đến 10^4.",
        ],
        "examples": [
            {
                "input": "3 4 2 2",
                "explanation": (
                    "Với 3 áo và 4 quần có tổng cộng 3 nhân 4 bằng 12 cặp áo quần, trừ đi 2 cặp không hợp màu còn lại 10 cặp hợp lệ. "
                    "Mỗi cặp hợp lệ ghép cùng 2 đôi giày tạo thành 10 nhân 2 bằng 20 bộ trang phục. "
                    "Vì vậy số cách phối là 20."
                ),
            },
            {
                "input": "5 3 4 3",
                "explanation": (
                    "Số cặp áo quần ban đầu là 5 nhân 3 bằng 15 cặp, bỏ đi 3 cặp không hợp còn 12 cặp. "
                    "Kết hợp mỗi cặp với 4 kiểu giày khác nhau cho ra 12 nhân 4 bằng 48 bộ. "
                    "Tổng số bộ trang phục chọn được là 48."
                ),
            },
        ],
        "solution": (
            "# Tính số cặp áo quần hợp lệ rồi nhân với số đôi giày\n"
            "a, b, c, k = map(int, input().split())\n"
            "cap_hop_le = a * b - k\n"
            "tong_cach = cap_hop_le * c\n"
            "print(tong_cach)"
        ),
        "starterCode": (
            "a, b, c, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4 2 2", 1),
            ("5 3 4 3", 1),
            ("1 1 1 0", 1),
            ("6 5 3 0", 1),
            ("4 5 7 19", 2),
            ("100 100 100 2500", 2),
            ("1000 500 200 123456", 2),
            ("9999 8888 7777 1000000", 2),
            ("10000 10000 10000 0", 2),
            ("10000 10000 10000 99999999", 2),
        ],
    },
    # 21. DT012
    {
        "id": "DT012",
        "title": "Số hai chữ số chia hết cho A hoặc B",
        "filename": "SO2CSCHIA.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong trò chơi bốc thăm trúng thưởng ngày hội mùa xuân tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, thùng phiếu chứa đầy đủ các thẻ đánh số có đúng hai chữ số từ 10 đến 99. "
            "Ban tổ chức quy định những tấm thẻ mang số chia hết cho A hoặc chia hết cho B đều được nhận phần quà sách thiếu nhi. "
            "Bạn Minh Triết tò mò muốn biết có bao nhiêu tấm thẻ trúng quà trong thùng để chuẩn bị đủ phần thưởng. "
            "Em hãy viết chương trình đếm giúp Triết."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B. "
            "Hãy đếm xem trong các số tự nhiên có đúng hai chữ số (từ 10 đến 99) có bao nhiêu số chia hết cho A hoặc chia hết cho B (số chia hết cho cả hai chỉ tính một lần)."
        ),
        "inputDesc": "Một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên duy nhất là số lượng số có hai chữ số thỏa mãn điều kiện.",
        "constraints": "1 <= A, B <= 50.",
        "subtests": [
            "Subtest 1 (40%): A và B đều lớn hơn hoặc bằng 10.",
            "Subtest 2 (60%): Mọi cặp A, B bất kỳ trong đoạn từ 1 đến 50.",
        ],
        "examples": [
            {
                "input": "15 20",
                "explanation": (
                    "Các số có hai chữ số chia hết cho 15 là 15, 30, 45, 60, 75 và 90 (gồm 6 số). "
                    "Các số có hai chữ số chia hết cho 20 là 20, 40, 60 và 80 (gồm 4 số), trong đó số 60 xuất hiện ở cả hai nhóm. "
                    "Vì mỗi số chỉ tính một lần nên tổng số thẻ hợp lệ là 6 + 4 - 1 bằng 9."
                ),
            },
            {
                "input": "12 18",
                "explanation": (
                    "Có 8 số hai chữ số chia hết cho 12 và 5 số hai chữ số chia hết cho 18. "
                    "Hai số 36 và 72 chia hết cho cả 12 lẫn 18 nên bị trùng ở cả hai danh sách. "
                    "Lấy 8 + 5 - 2 ta được đúng 11 số thỏa mãn."
                ),
            },
        ],
        "solution": (
            "# Duyệt toàn bộ các số có hai chữ số từ 10 đến 99 và kiểm tra chia hết\n"
            "a, b = map(int, input().split())\n"
            "dem = 0\n"
            "for so in range(10, 100):\n"
            "    if so % a == 0 or so % b == 0:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("15 20", 1),
            ("12 18", 1),
            ("25 30", 1),
            ("50 49", 1),
            ("1 50", 2),
            ("2 3", 2),
            ("7 7", 2),
            ("5 9", 2),
            ("11 13", 2),
            ("4 6", 2),
        ],
    },
    # 22. DT013
    {
        "id": "DT013",
        "title": "Đếm nghiệm nguyên dương phương trình",
        "filename": "NGHIEMDUONG.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại quầy quà lưu niệm Làng đá mỹ nghệ Non Nước ở phường Ngũ Hành Sơn, lớp 5D góp được đúng C nghìn đồng để mua hai loại móc khóa tặng các bạn trường kết nghĩa. "
            "Móc khóa hình Cầu Rồng có giá A nghìn đồng một chiếc và móc khóa hình Ngũ Hành Sơn có giá B nghìn đồng một chiếc. "
            "Cô giáo dặn phải mua ít nhất một chiếc mỗi loại và tiêu vừa khít hết C nghìn đồng không thừa đồng nào. "
            "Em hãy giúp lớp đếm xem có tất cả bao nhiêu phương án mua hàng như vậy."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B và C. "
            "Hãy đếm số cặp số nguyên dương (x, y) với x >= 1 và y >= 1 thỏa mãn phương trình A * x + B * y = C."
        ),
        "inputDesc": "Một dòng chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên duy nhất là số nghiệm nguyên dương của phương trình.",
        "constraints": "1 <= A, B <= 1000; 1 <= C <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): C không quá 1000.",
            "Subtest 2 (60%): C lên đến 10^5.",
        ],
        "examples": [
            {
                "input": "2 3 18",
                "explanation": (
                    "Ta cần tìm các cặp số nguyên dương (x, y) sao cho 2x + 3y = 18. "
                    "Thử từng giá trị x nguyên dương, chỉ có hai cặp thỏa mãn là (x = 3, y = 4) và (x = 6, y = 2), còn x = 9 cho y = 0 không hợp lệ. "
                    "Vậy phương trình có đúng 2 nghiệm nguyên dương."
                ),
            },
            {
                "input": "3 5 55",
                "explanation": (
                    "Với phương trình 3x + 5y = 55, các cặp nguyên dương thỏa mãn lần lượt là (5, 8), (10, 5) và (15, 2). "
                    "Mọi giá trị x khác từ 1 đến 18 đều không cho y nguyên dương. "
                    "Do đó tổng số nghiệm tìm được là 3."
                ),
            },
        ],
        "solution": (
            "# Thử lần lượt mọi giá trị nguyên dương của x và kiểm tra y tương ứng\n"
            "a, b, c = map(int, input().split())\n"
            "so_nghiem = 0\n"
            "gioi_han = c // a\n"
            "for x in range(1, gioi_han + 1):\n"
            "    du = c - a * x\n"
            "    if du > 0 and du % b == 0:\n"
            "        so_nghiem += 1\n"
            "print(so_nghiem)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 3 18", 1),
            ("3 5 55", 1),
            ("4 6 15", 1),
            ("10 20 25", 1),
            ("1 1 100000", 2),
            ("7 11 100000", 2),
            ("12 18 99996", 2),
            ("997 991 98900", 2),
            ("1000 1000 2000", 2),
            ("13 17 85000", 2),
        ],
    },
    # 23. DT014
    {
        "id": "DT014",
        "title": "Ghép cặp bạn cùng tầm chiều cao",
        "filename": "CAPCHIEUCAO.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hai lớp 5A và 5B của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê chuẩn bị tiết mục đồng diễn múa sạp đôi nhân ngày khai giảng. "
            "Mỗi cặp nhảy gồm đúng một bạn lớp 5A đứng cùng một bạn lớp 5B và để đội hình đều đẹp, độ chênh lệch chiều cao giữa hai bạn trong cặp không được vượt quá D mi-li-mét. "
            "Thầy giáo thể dục muốn biết có tất cả bao nhiêu cặp học sinh hợp lệ có thể ghép từ hai lớp. "
            "Em hãy viết chương trình đếm thật nhanh giúp thầy."
        ),
        "requirement": (
            "Cho danh sách chiều cao của N bạn lớp A và M bạn lớp B cùng ngưỡng chênh lệch D. "
            "Hãy đếm số cặp gồm một bạn lớp A và một bạn lớp B sao cho hiệu chiều cao giữa hai bạn không vượt quá D (tức |a_i - b_j| <= D)."
        ),
        "inputDesc": (
            "Dòng 1 chứa ba số nguyên N, M, D cách nhau bởi dấu cách. "
            "Dòng 2 chứa N số nguyên dương là chiều cao các bạn lớp A. "
            "Dòng 3 chứa M số nguyên dương là chiều cao các bạn lớp B."
        ),
        "outputDesc": "Một số nguyên duy nhất là số cặp học sinh thỏa mãn điều kiện chiều cao.",
        "constraints": "1 <= N, M <= 2000; 0 <= D <= 10^9; 1 <= a_i, b_j <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): N và M không quá 100 học sinh.",
            "Subtest 2 (60%): N và M lên đến 2000 học sinh.",
        ],
        "examples": [
            {
                "input": "3 4 5\n130 138 145\n128 135 142 150",
                "explanation": (
                    "Với ngưỡng chênh lệch không quá 5, bạn cao 130 ghép được với 128 và 135 (2 cặp), bạn cao 138 ghép được với 135 và 142 (2 cặp). "
                    "Bạn cao 145 ghép được với 142 và 150 (thêm 2 cặp nữa). "
                    "Tổng cộng hai lớp tạo được 6 cặp hợp lệ."
                ),
            },
            {
                "input": "4 3 3\n125 130 132 140\n129 133 145",
                "explanation": (
                    "Hai bạn cao 125 và 140 ở lớp A đều cách mọi bạn lớp B lớn hơn 3 nên không ghép được cặp nào. "
                    "Bạn cao 130 và bạn cao 132 mỗi người đều ghép vừa với hai bạn cao 129 và 133 ở lớp B. "
                    "Vì vậy tổng số cặp thỏa mãn bằng 4."
                ),
            },
        ],
        "solution": (
            "# Sắp xếp hai dãy chiều cao rồi dùng hai con trỏ đếm khoảng hợp lệ trong lớp B\n"
            "n, m, d = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "a.sort()\n"
            "b.sort()\n"
            "trai = 0\n"
            "phai = 0\n"
            "tong_cap = 0\n"
            "for x in a:\n"
            "    while trai < m and b[trai] < x - d:\n"
            "        trai += 1\n"
            "    while phai < m and b[phai] <= x + d:\n"
            "        phai += 1\n"
            "    tong_cap += phai - trai\n"
            "print(tong_cap)"
        ),
        "starterCode": (
            "n, m, d = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4 5\n130 138 145\n128 135 142 150", 1),
            ("4 3 3\n125 130 132 140\n129 133 145", 1),
            ("3 3 0\n140 140 150\n140 145 150", 1),
            ("2 2 2\n100 105\n200 205", 1),
            ("1 1 1000000000\n1\n1000000000", 2),
            ("5 5 10\n150 150 150 150 150\n140 150 160 150 145", 2),
            (f"200 200 15\n{_gen_pos_arr(200, 300, seed=5)}\n{_gen_pos_arr(200, 300, seed=17)}", 2),
            (f"800 900 40\n{_gen_pos_arr(800, 1000, seed=11)}\n{_gen_pos_arr(900, 1000, seed=29)}", 2),
            (f"1500 1500 0\n{_gen_pos_arr(1500, 200, seed=23)}\n{_gen_pos_arr(1500, 200, seed=31)}", 2),
            (f"2000 2000 500\n{_gen_pos_arr(2000, 5000, seed=37)}\n{_gen_pos_arr(2000, 5000, seed=53)}", 2),
        ],
    },
    # 24. DT015
    {
        "id": "DT015",
        "title": "Dãy đèn tín hiệu không sáng kề nhau",
        "filename": "DENDOCLAP.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dọc theo hành lang Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, ban tổ chức gắn một dãy gồm N bóng đèn led đánh số từ 1 đến N. "
            "Mỗi bóng đèn chỉ có hai trạng thái là tắt (ký hiệu 0) hoặc bật sáng (ký hiệu 1). "
            "Để tránh chói mắt và tiết kiệm điện năng, quy tắc thiết kế yêu cầu không được có hai bóng đèn đứng kề nhau cùng bật sáng một lúc. "
            "Bạn Gia Bảo muốn đếm tổng số cách thiết lập trạng thái hợp lệ cho dãy N bóng đèn, lấy phần dư khi chia cho 10^9 + 7."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm số lượng xâu nhị phân độ dài N không chứa hai ký tự '1' đứng cạnh nhau, kết quả chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "Một số nguyên duy nhất là số cách hợp lệ chia lấy dư cho 1000000007.",
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Với 3 bóng đèn, các cấu hình không có hai số 1 cạnh nhau gồm 000, 001, 010, 100 và 101. "
                    "Có tất cả 5 cách bật tắt hợp lệ nên kết quả bằng 5."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Khi N bằng 4, ta liệt kê được 8 chuỗi hợp lệ là 0000, 0001, 0010, 0100, 0101, 1000, 1001 và 1010. "
                    "Do đó số cách thỏa mãn yêu cầu là 8."
                ),
            },
        ],
        "steps": [
            "Nhận xét số xâu nhị phân độ dài N không có hai số 1 kề nhau thỏa hệ thức F(1)=2, F(2)=3 và F(N)=F(N-1)+F(N-2).",
            "Biểu diễn bước chuyển bằng ma trận 2x2 [[1, 1], [1, 0]] rồi tính lũy thừa bậc N bằng kỹ thuật bình phương và nhân trong O(log N).",
            "Nhân ma trận kết quả với trạng thái khởi đầu theo modulo 1000000007 để lấy F(N) và in ra màn hình.",
        ],
        "solution": (
            "# Đếm xâu nhị phân không có '11' kề nhau bằng lũy thừa ma trận 2x2 trong O(log N)\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "r00, r01, r10, r11 = 1, 0, 0, 1\n"
            "a00, a01, a10, a11 = 1, 1, 1, 0\n"
            "k = n\n"
            "while k > 0:\n"
            "    if k % 2 == 1:\n"
            "        n00 = (r00 * a00 + r01 * a10) % mod\n"
            "        n01 = (r00 * a01 + r01 * a11) % mod\n"
            "        n10 = (r10 * a00 + r11 * a10) % mod\n"
            "        n11 = (r10 * a01 + r11 * a11) % mod\n"
            "        r00, r01, r10, r11 = n00, n01, n10, n11\n"
            "    b00 = (a00 * a00 + a01 * a10) % mod\n"
            "    b01 = (a00 * a01 + a01 * a11) % mod\n"
            "    b10 = (a10 * a00 + a11 * a10) % mod\n"
            "    b11 = (a10 * a01 + a11 * a11) % mod\n"
            "    a00, a01, a10, a11 = b00, b01, b10, b11\n"
            "    k //= 2\n"
            "ket_qua = (r00 + r01) % mod\n"
            "print(ket_qua)"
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
            ("20", 2),
            ("100", 2),
            ("100000", 2),
            ("1000000000", 2),
            ("999999999999999", 2),
            ("1000000000000000", 2),
        ],
    },
    # 25. DT016
    {
        "id": "DT016",
        "title": "Chọn hai số có hiệu không quá K",
        "filename": "CAPHIEUK.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sân vận động Hòa Xuân tại Đà Nẵng sắp đón giải chạy giao lưu thiếu nhi với N học sinh đeo số báo danh liên tiếp từ 1 đến N. "
            "Ban tổ chức muốn lập các cặp chạy xuất phát chung gồm hai bạn có số báo danh khác nhau sao cho độ chênh lệch giữa hai số báo danh không vượt quá K. "
            "Vì số vận động viên mô phỏng trong bài toán có thể lên đến hàng tỷ, bạn Quang Minh cần cách tính ngay tổng số cặp hợp lệ mà không phải duyệt từng đôi một. "
            "Em hãy viết chương trình giúp Quang Minh."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K (1 <= K < N). "
            "Hãy đếm số cách chọn ra hai số khác nhau từ tập hợp {1, 2, ..., N} (không phân biệt thứ tự) sao cho hiệu giữa số lớn hơn và số nhỏ hơn không vượt quá K."
        ),
        "inputDesc": "Một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên duy nhất là số cặp hai số khác nhau thỏa mãn điều kiện.",
        "constraints": "2 <= N <= 10^9; 1 <= K < N.",
        "subtests": [
            "Subtest 1 (40%): N không quá 2000.",
            "Subtest 2 (60%): N lên đến 10^9.",
        ],
        "examples": [
            {
                "input": "5 2",
                "explanation": (
                    "Từ tập {1, 2, 3, 4, 5}, có 4 cặp có hiệu bằng 1 là (1, 2), (2, 3), (3, 4), (4, 5). "
                    "Có thêm 3 cặp có hiệu bằng 2 là (1, 3), (2, 4) và (3, 5). "
                    "Cộng lại ta có đúng 7 cặp thỏa mãn điều kiện."
                ),
            },
            {
                "input": "6 3",
                "explanation": (
                    "Trong tập từ 1 đến 6, số cặp có hiệu bằng 1 là 5 cặp, hiệu bằng 2 là 4 cặp và hiệu bằng 3 là 3 cặp. "
                    "Tổng số cách chọn hai số khác nhau có hiệu không vượt quá 3 là 5 + 4 + 3 bằng 12."
                ),
            },
        ],
        "solution": (
            "# Tổng các số từ (N - 1) giảm dần về (N - K) tính theo công thức cấp số cộng\n"
            "n, k = map(int, input().split())\n"
            "ket_qua = k * n - k * (k + 1) // 2\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 2", 1),
            ("6 3", 1),
            ("2 1", 1),
            ("10 9", 1),
            ("100 1", 2),
            ("2000 1000", 2),
            ("1000000 500000", 2),
            ("1000000000 1", 2),
            ("1000000000 500000000", 2),
            ("1000000000 999999999", 2),
        ],
    },
]
