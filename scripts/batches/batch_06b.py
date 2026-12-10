# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 6 - Phần 2 (6B): 25 bài gốc (XK030..XK036, TG030..TG035, DL030..DL035, DT030..DT035).
"""


def _join_nums(vals):
    return " ".join(str(v) for v in vals)


def _gen_pangram_text(length, include_all=True, missing_ch="q", seed=17):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    pool = alphabet if include_all else alphabet.replace(missing_ch, "")
    out = []
    if include_all:
        # Đảm bảo đủ 26 chữ cái rải đều trước
        for idx in range(26):
            out.append(alphabet[(idx * 7 + seed) % 26])
            if idx % 5 == 4:
                out.append(" ")
    cur = seed
    while len(out) < length:
        cur = (cur * 41 + 13) % len(pool)
        out.append(pool[cur])
        if len(out) < length - 1 and (cur % 8 == 0) and out[-1] != " ":
            out.append(" ")
    s = "".join(out[:length]).strip()
    return s if s else "a"


def _gen_snake(num_words, seed=19):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    words = []
    cur = seed
    for i in range(num_words):
        cur = (cur * 37 + 11) % 997
        wlen = (cur % 6) + 2
        chars = []
        for _ in range(wlen):
            cur = (cur * 29 + 7) % 26
            chars.append(alphabet[cur])
        words.append("".join(chars))
    return "_".join(words)


def _gen_sentence(num_words, seed=23):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    words = []
    cur = seed
    for _ in range(num_words):
        cur = (cur * 43 + 17) % 1009
        wlen = (cur % 8) + 1
        chars = []
        for _ in range(wlen):
            cur = (cur * 31 + 5) % 26
            chars.append(alphabet[cur])
        words.append("".join(chars))
    return " ".join(words)


def _gen_lcp_case(n, prefix, extra_len, seed=13):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    lines = [str(n)]
    cur = seed
    for i in range(n):
        chars = [prefix]
        # Tạo khác biệt ngay sau tiền tố ở các vị trí khác nhau
        first_diff = alphabet[(i + seed) % 26]
        chars.append(first_diff)
        for _ in range(extra_len - 1):
            cur = (cur * 37 + 19) % 26
            chars.append(alphabet[cur])
        lines.append("".join(chars))
    return "\n".join(lines)


def _gen_subset_str(length, letters, seed=29):
    out = []
    cur = seed
    m = len(letters)
    for _ in range(length):
        cur = (cur * 47 + 11) % m
        out.append(letters[cur])
    return "".join(out)


def _gen_nested_pairs(half_len, core="", seed=31):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    left = []
    cur = seed
    for _ in range(half_len):
        cur = (cur * 53 + 7) % 26
        left.append(alphabet[cur])
    return "".join(left) + core + "".join(reversed(left))


def _gen_k_distinct_str(length, k_pool, seed=37):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    out = []
    cur = seed
    for i in range(length):
        if (i // 400) % 2 == 0:
            # Đoạn dài chỉ dùng k_pool ký tự
            cur = (cur * 29 + 13) % k_pool
            out.append(alphabet[cur])
        else:
            cur = (cur * 43 + 17) % 26
            out.append(alphabet[cur])
    return "".join(out)


def _gen_meetings(n, seed=41):
    lines = [str(n)]
    cur = seed
    for i in range(n):
        cur = (cur * 1103 + 211) % 1380
        dur = ((cur * 37 + i * 13) % 180) + 15
        s = cur
        e = min(1440, s + dur)
        if e <= s:
            s = 0
            e = 30
        lines.append(f"{s} {e}")
    return "\n".join(lines)


def _gen_perm_case(n, valid=True, seed=19):
    arr = list(range(1, n + 1))
    for i in range(n):
        j = (i * 37 + seed) % n
        arr[i], arr[j] = arr[j], arr[i]
    if not valid and n >= 2:
        arr[n // 2] = arr[0]
    return f"{n}\n{_join_nums(arr)}"


def _gen_zeros_arr(n, zero_mod=4, seed=23):
    arr = []
    cur = seed
    for i in range(n):
        if i % zero_mod == 0:
            arr.append(0)
        else:
            cur = (cur * 73 + 19) % 100000
            arr.append(cur + 1)
    return f"{n}\n{_join_nums(arr)}"


def _gen_majority_arr(n, maj_val, has_maj=True, seed=29):
    arr = []
    cur = seed
    need = (n // 2) + 1 if has_maj else (n // 2)
    for i in range(n):
        if i < need:
            arr.append(maj_val)
        else:
            cur = (cur * 59 + 17) % 5000 + 1
            if cur == maj_val:
                cur += 1
            arr.append(cur)
    for i in range(n):
        j = (i * 41 + seed) % n
        arr[i], arr[j] = arr[j], arr[i]
    return f"{n}\n{_join_nums(arr)}"


def _gen_diff1_arr(n, seed=31):
    arr = []
    cur = seed
    val = 100
    for i in range(n):
        block = i // 150
        if block % 3 == 0:
            base = 200 + (block % 7) * 5
            cur = (cur * 17 + 3) % 2
            arr.append(base + cur)
        else:
            cur = (cur * 53 + 11) % 30
            val = 10 + cur
            arr.append(val)
    return f"{n}\n{_join_nums(arr)}"


def _gen_range_queries_case(n, q, max_val=100000, seed=43):
    arr = []
    cur = seed
    for _ in range(n):
        cur = (cur * 1103 + 97) % max_val
        arr.append(cur + 1)
    lines = [f"{n} {q}", _join_nums(arr)]
    for i in range(q):
        cur = (cur * 1009 + 37) % n
        a = cur + 1
        cur = (cur * 1013 + 53) % n
        b = cur + 1
        if a > b:
            a, b = b, a
        lines.append(f"{a} {b}")
    return "\n".join(lines)


def _gen_ap_arr(n, seed=47):
    arr = []
    cur = seed
    for i in range(n):
        if i % 7 in (0, 1, 2, 3):
            arr.append(10 + (i % 7) * 5)
        else:
            cur = (cur * 61 + 13) % 1000
            arr.append(cur)
    return f"{n}\n{_join_nums(arr)}"


PROBLEMS = [
    # 1. XK030
    {
        "id": "XK030",
        "title": "Kiểm tra câu đủ hai mươi sáu chữ cái",
        "filename": "PANGRAM.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy, câu lạc bộ Tiếng Anh tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê tổ chức trò chơi đánh máy nhanh. "
            "Cô giáo phụ trách giới thiệu một kiểu câu tiếng Anh rất thú vị vì trong câu xuất hiện trọn vẹn toàn bộ bảng chữ cái Latinh. "
            "Các bạn nhỏ hào hứng tự sáng tác nhiều câu ngắn dài khác nhau rồi gõ vào máy tính để thi xem câu nào đủ chuẩn. "
            "Tuy nhiên, kiểm tra bằng mắt thường rất dễ bỏ sót một chữ cái hiếm gặp như chữ q hoặc chữ z. "
            "Em hãy viết chương trình giúp ban tổ chức chấm nhanh từng câu."
        ),
        "requirement": (
            "Cho một xâu ký tự S chỉ gồm các chữ cái tiếng Anh viết thường ('a' đến 'z') và dấu cách. "
            "Xâu S được gọi là pangram nếu mọi chữ cái trong bảng chữ cái tiếng Anh gồm 26 chữ cái từ 'a' đến 'z' đều xuất hiện ít nhất một lần trong S. "
            "Hãy kiểm tra xem xâu S có phải là pangram hay không; in YES nếu đúng, ngược lại in NO."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa xâu S gồm các chữ cái tiếng Anh viết thường và dấu cách."
        ),
        "outputDesc": (
            "In ra YES nếu S chứa đủ tất cả 26 chữ cái từ 'a' đến 'z', ngược lại in ra NO."
        ),
        "constraints": "1 <= |S| <= 10^4; S chỉ chứa các ký tự từ 'a' đến 'z' và dấu cách.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 100.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "the quick brown fox jumps over the lazy dog",
                "explanation": (
                    "Khi duyệt toàn bộ các chữ cái thường trong câu này và bỏ qua dấu cách, ta thu được đủ 26 chữ cái phân biệt từ a đến z. "
                    "Không có chữ cái tiếng Anh nào bị thiếu nên câu thỏa mãn điều kiện pangram và chương trình in YES."
                ),
            },
            {
                "input": "hoc sinh da nang yeu tin hoc tre",
                "explanation": (
                    "Câu này chỉ xuất hiện 14 chữ cái phân biệt gồm a, c, d, e, g, h, i, n, o, r, s, t, u và y. "
                    "Nhiều chữ cái như b, f, k, q, z không có mặt nên câu chưa đủ 26 chữ cái và chương trình in NO."
                ),
            },
        ],
        "solution": (
            "s = input()\n"
            "da_thay = [False] * 26\n"
            "so_loai = 0\n"
            "for ch in s:\n"
            "    if 'a' <= ch <= 'z':\n"
            "        vi_tri = ord(ch) - ord('a')\n"
            "        if not da_thay[vi_tri]:\n"
            "            da_thay[vi_tri] = True\n"
            "            so_loai = so_loai + 1\n"
            "if so_loai == 26:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("the quick brown fox jumps over the lazy dog", 1),
            ("hoc sinh da nang yeu tin hoc tre", 1),
            ("abcdefghijklmnopqrstuvwxyz", 1),
            ("abcdefghijklmnopqrstuvwxy", 1),
            ("pack my box with five dozen liquor jugs", 2),
            ("sphinx of black quartz judge my vow", 2),
            ("   a b c d e f g h i j k l m n o p q r s t u v w x y   ", 2),
            (_gen_pangram_text(2000, include_all=True, seed=11), 2),
            (_gen_pangram_text(6000, include_all=False, missing_ch="z", seed=19), 2),
            (_gen_pangram_text(10000, include_all=True, seed=29), 2),
        ],
    },
    # 2. XK031
    {
        "id": "XK031",
        "title": "Đổi tên tệp sang kiểu lạc đà",
        "filename": "SANGCAMEL.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành tin học tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, lớp Năm được giao nhiệm vụ sắp xếp kho tài liệu học tập. "
            "Trước đây các bạn đặt tên thư mục theo kiểu chữ thường nối nhau bằng dấu gạch dưới nên danh sách nhìn khá dài dòng. "
            "Thầy giáo đề nghị đổi toàn bộ sang kiểu viết liền, trong đó chữ cái mở đầu của mỗi từ được viết in hoa để dễ đọc hơn. "
            "Vì có hàng trăm mục cần chỉnh sửa, cả lớp muốn dùng Python để tự động chuyển đổi tên chính xác."
        ),
        "requirement": (
            "Cho xâu S ở dạng snake_case gồm một hoặc nhiều từ viết bằng chữ cái tiếng Anh thường, "
            "các từ nối liền nhau bởi đúng một dấu gạch dưới '_' (không có dấu '_' ở đầu, cuối hoặc hai dấu '_' đứng cạnh nhau). "
            "Hãy chuyển xâu S sang dạng CamelCase viết liền không còn dấu gạch dưới bằng cách viết in hoa chữ cái đầu tiên của mỗi từ."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa xâu S ở dạng snake_case."
        ),
        "outputDesc": (
            "Một dòng duy nhất là xâu kết quả sau khi đã chuyển sang dạng CamelCase."
        ),
        "constraints": "1 <= |S| <= 1000; S chỉ gồm các chữ cái thường 'a'..'z' và dấu gạch dưới '_'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 50.",
            "Subtest 2 (60%): 1 <= |S| <= 1000.",
        ],
        "examples": [
            {
                "input": "tin_hoc_tre",
                "explanation": (
                    "Xâu ban đầu tách theo dấu gạch dưới gồm ba từ là tin, hoc và tre. "
                    "Viết in hoa chữ cái đầu từng từ thành Tin, Hoc, Tre rồi ghép liền lại ta thu được TinHocTre."
                ),
            },
            {
                "input": "thanh_pho_da_nang",
                "explanation": (
                    "Bốn từ nối bởi dấu gạch dưới là thanh, pho, da và nang. "
                    "Sau khi viết hoa chữ cái mở đầu mỗi từ và bỏ hết dấu gạch dưới, chuỗi nhận được là ThanhPhoDaNang."
                ),
            },
        ],
        "solution": (
            "s = input().strip()\n"
            "cac_tu = s.split('_')\n"
            "ket_qua = []\n"
            "for tu in cac_tu:\n"
            "    if len(tu) > 0:\n"
            "        ket_qua.append(tu[0].upper() + tu[1:])\n"
            "print(''.join(ket_qua))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("tin_hoc_tre", 1),
            ("thanh_pho_da_nang", 1),
            ("python", 1),
            ("a_b_c_d_e", 1),
            ("cau_rong_phun_lua_cuoi_tuan", 2),
            ("z", 2),
            ("bien_my_khe_song_han_son_tra_ngu_hanh_son", 2),
            (_gen_snake(40, seed=13), 2),
            (_gen_snake(100, seed=27), 2),
            (_gen_snake(160, seed=41), 2),
        ],
    },
    # 3. XK032
    {
        "id": "XK032",
        "title": "Mật thư đảo ngược từng từ",
        "filename": "DAOTUNGTU.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Cuối tuần qua, chi đội lớp Năm Trường Tiểu học Huỳnh Ngọc Huệ tổ chức trò chơi lớn tìm kho báu trong khuôn viên công viên 29 tháng 3. "
            "Ở trạm giải mã bên bờ hồ, mỗi đội nhận được một câu gợi ý viết không dấu nhưng tất cả các từ đều bị viết ngược từ cuối lên đầu. "
            "Điều thú vị là vị trí đứng của các từ trong câu vẫn giữ nguyên như ban đầu để người chơi khỏi bị rối. "
            "Nhóm của Minh muốn viết chương trình Python đảo ngược từng từ nhằm tạo đề đố tương tự cho buổi sinh hoạt tuần tới."
        ),
        "requirement": (
            "Cho một câu S gồm một hoặc nhiều từ chỉ chứa các chữ cái tiếng Anh viết thường, "
            "giữa hai từ liên tiếp cách nhau bởi đúng một dấu cách (không có dấu cách thừa ở đầu và cuối). "
            "Hãy đảo ngược thứ tự các ký tự bên trong từng từ riêng lẻ nhưng vẫn giữ nguyên thứ tự xuất hiện của các từ trong câu."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa câu S."
        ),
        "outputDesc": (
            "Một dòng duy nhất là câu sau khi đã đảo ngược từng từ riêng lẻ, các từ cách nhau bởi một dấu cách."
        ),
        "constraints": "1 <= |S| <= 10^4; S chỉ gồm các chữ cái thường 'a'..'z' và dấu cách đơn giữa các từ.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^4.",
        ],
        "examples": [
            {
                "input": "da nang dep",
                "explanation": (
                    "Câu gồm ba từ theo thứ tự là da, nang và dep. "
                    "Đảo ngược từng từ riêng biệt ta lần lượt được ad, gnan và ped. "
                    "Giữ nguyên vị trí các từ rồi ghép cách nhau một dấu cách sẽ ra xâu ad gnan ped."
                ),
            },
            {
                "input": "tin hoc tre",
                "explanation": (
                    "Ba từ trong câu là tin, hoc và tre. "
                    "Khi viết ngược mỗi từ ta được nit, coh và ert, tạo thành câu mã hóa nit coh ert."
                ),
            },
        ],
        "solution": (
            "s = input().strip()\n"
            "danh_sach_tu = s.split(' ')\n"
            "da_dao = []\n"
            "for tu in danh_sach_tu:\n"
            "    tu_nguoc = ''\n"
            "    for idx in range(len(tu) - 1, -1, -1):\n"
            "        tu_nguoc = tu_nguoc + tu[idx]\n"
            "    da_dao.append(tu_nguoc)\n"
            "print(' '.join(da_dao))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("da nang dep", 1),
            ("tin hoc tre", 1),
            ("songhan", 1),
            ("a bb aba noon level", 1),
            ("x y z w", 2),
            ("ban dao son tra co khi vang", 2),
            ("cau rong phun lua vao toi thu bay va chu nhat", 2),
            (_gen_sentence(200, seed=17), 2),
            (_gen_sentence(800, seed=31), 2),
            (_gen_sentence(1600, seed=47), 2),
        ],
    },
    # 4. XK033
    {
        "id": "XK033",
        "title": "Độ dài tiền tố chung dài nhất",
        "filename": "TIENTOCHUNG.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại thư viện Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô thủ thư quản lý sách theo các mã chữ cái viết thường. "
            "Những cuốn sách cùng thuộc một tủ hoặc một chuyên đề thường có phần chữ mở đầu hoàn toàn giống nhau. "
            "Khi gom một chồng sách lại để dán nhãn chung cho kệ mới, cô muốn biết phần chữ mở đầu trùng khớp dài nhất của cả chồng sách gồm bao nhiêu ký tự. "
            "Nhóm trực thư viện lớp Năm nhận nhiệm vụ viết chương trình tính nhanh con số này."
        ),
        "requirement": (
            "Cho N xâu ký tự chỉ gồm các chữ cái tiếng Anh viết thường. "
            "Tiền tố chung của N xâu là đoạn ký tự bắt đầu từ vị trí đầu tiên xuất hiện giống hệt nhau ở tất cả N xâu. "
            "Hãy tìm độ dài của tiền tố chung dài nhất của cả N xâu (nếu không có ký tự đầu nào giống nhau thì độ dài bằng 0)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "N dòng tiếp theo, mỗi dòng chứa một xâu chữ cái tiếng Anh viết thường."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là độ dài tiền tố chung dài nhất của N xâu."
        ),
        "constraints": "1 <= N <= 500; mỗi xâu có độ dài từ 1 đến 200 ký tự thường 'a'..'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20; độ dài mỗi xâu không quá 30.",
            "Subtest 2 (60%): 1 <= N <= 500; độ dài mỗi xâu không quá 200.",
        ],
        "examples": [
            {
                "input": "3\nhoa\nhoang\nhoahong",
                "explanation": (
                    "Cả ba xâu hoa, hoang và hoahong đều bắt đầu bằng ba chữ cái h, o, a giống hệt nhau. "
                    "Xâu đầu tiên chỉ có độ dài 3 nên phần mở đầu chung không thể dài hơn 3 ký tự. "
                    "Do đó độ dài tiền tố chung dài nhất bằng 3."
                ),
            },
            {
                "input": "4\ndanang\ndanangxanh\ndanangdep\ndatnuoc",
                "explanation": (
                    "Ba xâu đầu cùng bắt đầu bằng danang nhưng xâu thứ tư là datnuoc khác ở chữ cái thứ ba. "
                    "Hai chữ cái mở đầu d và a xuất hiện ở tất cả bốn xâu nên độ dài tiền tố chung dài nhất bằng 2."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "ds = []\n"
            "ngan_nhat = 10**9\n"
            "for _ in range(n):\n"
            "    s = input().strip()\n"
            "    ds.append(s)\n"
            "    if len(s) < ngan_nhat:\n"
            "        ngan_nhat = len(s)\n"
            "do_dai = 0\n"
            "for pos in range(ngan_nhat):\n"
            "    ch = ds[0][pos]\n"
            "    giong = True\n"
            "    for i in range(1, n):\n"
            "        if ds[i][pos] != ch:\n"
            "            giong = False\n"
            "            break\n"
            "    if giong:\n"
            "        do_dai = do_dai + 1\n"
            "    else:\n"
            "        break\n"
            "print(do_dai)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = []\n"
            "for _ in range(n):\n"
            "    ds.append(input().strip())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3\nhoa\nhoang\nhoahong", 1),
            ("4\ndanang\ndanangxanh\ndanangdep\ndatnuoc", 1),
            ("1\ntinhoctre", 1),
            ("3\nsonghan\ncaurong\nmykhe", 1),
            ("5\npython\npython\npython\npython\npython", 2),
            ("4\nabcdefg\nabcdef\nabcde\nabcd", 2),
            (_gen_lcp_case(50, "truongtieuhocdanang", 20, seed=7), 2),
            (_gen_lcp_case(200, "a" * 120, 40, seed=13), 2),
            (_gen_lcp_case(350, "", 30, seed=19), 2),
            (_gen_lcp_case(500, "danangthanhphodangsong" * 4, 50, seed=29), 2),
        ],
    },
    # 5. XK034
    {
        "id": "XK034",
        "title": "Chữ cái chung và chữ cái riêng",
        "filename": "CHUNGVARIENG.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong buổi giao lưu giữa hai lớp Năm của Trường Tiểu học Huỳnh Ngọc Huệ và Trường Tiểu học Huỳnh Ngọc Huệ ở Đà Nẵng, "
            "hai đội cùng chơi trò ghép bảng chữ cái theo khẩu hiệu của đội mình. "
            "Mỗi đội chọn một chuỗi chữ cái viết thường làm biểu ngữ đại diện cho tinh thần thi đấu. "
            "Ban giám khảo muốn so sánh hai khẩu hiệu xem có bao nhiêu loại chữ cái cùng xuất hiện ở cả hai đội "
            "và bao nhiêu loại chữ cái chỉ riêng một đội sử dụng."
        ),
        "requirement": (
            "Cho hai xâu ký tự A và B chỉ gồm các chữ cái tiếng Anh viết thường ('a'..'z'). "
            "Mỗi chữ cái chỉ tính một lần theo loại (không tính số lần lặp lại trong cùng một xâu). "
            "Hãy đếm hai giá trị: thứ nhất là số loại chữ cái xuất hiện ở cả A lẫn B; "
            "thứ hai là số loại chữ cái chỉ xuất hiện ở đúng một trong hai xâu A hoặc B."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa xâu A. "
            "Dòng thứ hai chứa xâu B."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên không âm cách nhau bởi một dấu cách: "
            "số loại chữ cái chung của hai xâu và số loại chữ cái chỉ thuộc đúng một xâu."
        ),
        "constraints": "1 <= |A|, |B| <= 10^5; A và B chỉ gồm chữ cái thường 'a'..'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |A|, |B| <= 200.",
            "Subtest 2 (60%): 1 <= |A|, |B| <= 10^5.",
        ],
        "examples": [
            {
                "input": "danang\nsonghan",
                "explanation": (
                    "Xâu thứ nhất gồm các loại chữ cái a, d, g, n; xâu thứ hai gồm a, g, h, n, o, s. "
                    "Các chữ cái xuất hiện ở cả hai xâu là a, g, n gồm 3 loại. "
                    "Các chữ cái chỉ có ở đúng một xâu là d, h, o, s gồm 4 loại, nên chương trình in 3 4."
                ),
            },
            {
                "input": "tinhoctre\nbanga",
                "explanation": (
                    "Xâu tinhoctre có tám loại chữ cái là c, e, h, i, n, o, r, t còn xâu banga có bốn loại là a, b, g, n. "
                    "Chỉ có duy nhất chữ n xuất hiện ở cả hai xâu và có 10 loại chữ cái xuất hiện ở đúng một xâu, nên in ra 1 10."
                ),
            },
        ],
        "solution": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "co_a = [False] * 26\n"
            "co_b = [False] * 26\n"
            "for ch in a:\n"
            "    co_a[ord(ch) - ord('a')] = True\n"
            "for ch in b:\n"
            "    co_b[ord(ch) - ord('a')] = True\n"
            "chung = 0\n"
            "rieng = 0\n"
            "for i in range(26):\n"
            "    if co_a[i] and co_b[i]:\n"
            "        chung = chung + 1\n"
            "    elif co_a[i] or co_b[i]:\n"
            "        rieng = rieng + 1\n"
            "print(chung, rieng)"
        ),
        "starterCode": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("danang\nsonghan", 1),
            ("tinhoctre\nbanga", 1),
            ("aaa\naaaaa", 1),
            ("abcde\nfghij", 1),
            ("z\nz", 2),
            ("abcdefghijklmnopqrstuvwxyz\nzyxwvutsrqponmlkjihgfedcba", 2),
            (_gen_subset_str(5000, "abcdefghijkl", seed=11) + "\n" + _gen_subset_str(5000, "ghijklmnopqr", seed=17), 2),
            (_gen_subset_str(15000, "aeiou", seed=23) + "\n" + _gen_subset_str(15000, "bcdfghjklmnpqrstvwxyz", seed=31), 2),
            (_gen_subset_str(25000, "abcdefghijklmnopqrst", seed=37) + "\n" + _gen_subset_str(25000, "opqrstuvwxyz", seed=41), 2),
            (_gen_subset_str(30000, "abcdefghijklmnopqrstuvwxyz", seed=43) + "\n" + _gen_subset_str(30000, "acegikmoqsuwy", seed=53), 2),
        ],
    },
    # 6. XK035
    {
        "id": "XK035",
        "title": "Xóa liên tiếp cặp ký tự kề nhau",
        "filename": "XOACAPKE.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trên máy tính phòng câu lạc bộ Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, bạn Khoa đang thử nghiệm một trò chơi xếp chữ vui nhộn. "
            "Các khối chữ cái viết thường được xếp thành một hàng dài từ trái sang phải. "
            "Hễ có hai khối giống hệt nhau đứng sát cạnh nhau thì cặp đó tự động biến mất, khiến hai phần còn lại xích sát vào nhau và có thể tạo ra cặp giống nhau mới. "
            "Quá trình cứ tiếp diễn cho đến khi không còn cặp liền kề nào giống nhau nữa. "
            "Em hãy viết chương trình xác định hàng chữ cuối cùng."
        ),
        "requirement": (
            "Cho xâu S chỉ gồm các chữ cái tiếng Anh viết thường. "
            "Ta thực hiện thao tác sau lặp đi lặp lại: chọn hai ký tự giống hệt nhau đang đứng liền kề trong xâu rồi xóa cả hai ký tự đó đi, "
            "phần bên trái và phần bên phải ghép sát lại với nhau. "
            "Quá trình dừng khi không còn hai ký tự liền kề nào giống nhau. "
            "Hãy in ra xâu còn lại cuối cùng; nếu mọi ký tự đều bị xóa hết thì in ra RONG."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa xâu S chỉ gồm các chữ cái tiếng Anh viết thường."
        ),
        "outputDesc": (
            "Một dòng duy nhất là xâu kết quả sau khi xóa hết các cặp liền kề giống nhau, hoặc in RONG nếu xâu kết quả rỗng."
        ),
        "constraints": "1 <= |S| <= 10^5; S chỉ gồm các chữ cái thường 'a'..'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 1000.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abbaca",
                "explanation": (
                    "Ban đầu cặp bb đứng cạnh nhau bị xóa khiến xâu trở thành aaca. "
                    "Tiếp theo hai chữ a đứng đầu lại sát nhau nên tiếp tục bị xóa, chỉ còn lại ca. "
                    "Trong xâu ca không còn cặp liền kề nào giống nhau nữa nên kết quả cuối cùng là ca."
                ),
            },
            {
                "input": "azxxzya",
                "explanation": (
                    "Trước tiên cặp xx bị xóa đi làm xâu rút gọn thành azzya. "
                    "Ngay sau đó hai chữ z đứng cạnh nhau cũng biến mất, để lại xâu aya. "
                    "Ba ký tự a, y, a không có cặp nào kề nhau giống nhau nên chương trình in aya."
                ),
            },
        ],
        "solution": (
            "s = input().strip()\n"
            "ngan_xep = []\n"
            "for ch in s:\n"
            "    if len(ngan_xep) > 0 and ngan_xep[-1] == ch:\n"
            "        ngan_xep.pop()\n"
            "    else:\n"
            "        ngan_xep.append(ch)\n"
            "if len(ngan_xep) == 0:\n"
            "    print('RONG')\n"
            "else:\n"
            "    print(''.join(ngan_xep))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("abbaca", 1),
            ("azxxzya", 1),
            ("abba", 1),
            ("z", 1),
            ("aaaaa", 2),
            ("abcdefgfedcba", 2),
            ("aabbccddeeffgg", 2),
            (_gen_nested_pairs(5000, core="", seed=13), 2),
            (_gen_nested_pairs(10000, core="danang", seed=23), 2),
            ("ab" * 10000 + _gen_nested_pairs(8000, core="xyz", seed=31), 2),
        ],
    },
    # 7. XK036
    {
        "id": "XK036",
        "title": "Đoạn con dài nhất tối đa K loại ký tự",
        "filename": "DOANKLOAI.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều chủ nhật, các bạn đội mỹ thuật Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê xâu một dây cờ chữ cái trang trí dọc hành lang lớp học. "
            "Mỗi lá cờ mang một chữ cái viết thường đại diện cho một màu sơn khác nhau. "
            "Cô phụ trách muốn cắt lấy một đoạn cờ liên tiếp dài nhất có thể để treo trên bảng tin, nhưng bảng tin chỉ hợp khi đoạn cờ dùng không quá K màu chữ cái phân biệt. "
            "Dây cờ rất dài nên đếm thủ công mất nhiều thời gian. "
            "Em hãy viết chương trình tìm độ dài đoạn cờ dài nhất thỏa điều kiện."
        ),
        "requirement": (
            "Cho số nguyên dương K và xâu ký tự S chỉ gồm các chữ cái tiếng Anh viết thường. "
            "Hãy tìm độ dài lớn nhất của một đoạn con gồm các ký tự đứng liên tiếp nhau trong S "
            "sao cho trong đoạn con đó có không quá K loại chữ cái phân biệt."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương K. "
            "Dòng thứ hai chứa xâu S chỉ gồm các chữ cái thường 'a'..'z'."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là độ dài đoạn con liên tiếp dài nhất chứa tối đa K loại chữ cái phân biệt."
        ),
        "constraints": "1 <= K <= 26; 1 <= |S| <= 10^5; S chỉ gồm các chữ cái thường 'a'..'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 500.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "2\neceba",
                "explanation": (
                    "Với giới hạn tối đa 2 loại chữ cái, đoạn con ece ở đầu xâu chỉ dùng hai chữ cái là e và c, có độ dài bằng 3. "
                    "Mọi đoạn liên tiếp dài 4 ký tự như eceb hay ceba đều chứa ít nhất 3 loại chữ cái nên không hợp lệ. "
                    "Vì vậy độ dài đoạn con dài nhất đạt được là 3."
                ),
            },
            {
                "input": "3\naabbccddaa",
                "explanation": (
                    "Ta có thể chọn đoạn aabbcc gồm ba loại chữ cái a, b, c hoặc đoạn bbccdd gồm b, c, d, mỗi đoạn đều dài 6 ký tự. "
                    "Bất kỳ đoạn liên tiếp dài 7 ký tự nào trong xâu cũng chứa cả bốn chữ cái a, b, c, d vượt quá 3 loại. "
                    "Do đó độ dài lớn nhất cần tìm bằng 6."
                ),
            },
        ],
        "solution": (
            "k = int(input())\n"
            "s = input().strip()\n"
            "dem = {}\n"
            "trai = 0\n"
            "dai_nhat = 0\n"
            "for phai in range(len(s)):\n"
            "    ch = s[phai]\n"
            "    if ch in dem:\n"
            "        dem[ch] = dem[ch] + 1\n"
            "    else:\n"
            "        dem[ch] = 1\n"
            "    while len(dem) > k:\n"
            "        cu = s[trai]\n"
            "        dem[cu] = dem[cu] - 1\n"
            "        if dem[cu] == 0:\n"
            "            del dem[cu]\n"
            "        trai = trai + 1\n"
            "    do_dai = phai - trai + 1\n"
            "    if do_dai > dai_nhat:\n"
            "        dai_nhat = do_dai\n"
            "print(dai_nhat)"
        ),
        "starterCode": (
            "k = int(input())\n"
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2\neceba", 1),
            ("3\naabbccddaa", 1),
            ("1\naabbbccccdd", 1),
            ("26\ndanangxanhsachdep", 1),
            ("1\nz", 2),
            ("2\nababababababacccccccc", 2),
            ("4\n" + _gen_k_distinct_str(4000, 4, seed=13), 2),
            ("5\n" + _gen_k_distinct_str(12000, 5, seed=29), 2),
            ("2\n" + _gen_k_distinct_str(25000, 2, seed=41), 2),
            ("6\n" + _gen_k_distinct_str(40000, 6, seed=53), 2),
        ],
    },
    # 8. TG030
    {
        "id": "TG030",
        "title": "Thời gian hành trình đội tàu qua đêm",
        "filename": "CHUYENTAU.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tối cuối tuần, bạn Nam cùng bố ra bến du thuyền sông Hàn gần cầu Rồng đón chuyến tàu du lịch biển khởi hành từ Đà Nẵng. "
            "Có những chuyến đi ngắn kết thúc ngay trong cùng một ngày, nhưng cũng có chuyến chạy xuyên đêm đến rạng sáng hôm sau mới cập bến. "
            "Trên bảng điện tử chỉ ghi giờ phút xuất phát và giờ phút cập bến mà không ghi tổng thời gian di chuyển. "
            "Biết mỗi hành trình đều kéo dài chưa đầy một ngày đêm, Nam muốn viết chương trình đổi thời lượng chuyến tàu ra phút."
        ),
        "requirement": (
            "Một chuyến tàu xuất phát lúc h1 giờ m1 phút và cập bến lúc h2 giờ m2 phút (theo đồng hồ 24 giờ). "
            "Quy ước mọi chuyến đi đều kéo dài ít hơn 24 giờ và khác 0 phút: "
            "nếu thời điểm cập bến lớn hơn thời điểm xuất phát thì chuyến tàu đến trong cùng ngày; "
            "nếu thời điểm cập bến nhỏ hơn thời điểm xuất phát thì chuyến tàu cập bến vào ngày hôm sau. "
            "Hãy tính tổng thời gian di chuyển của chuyến tàu theo đơn vị phút."
        ),
        "inputDesc": (
            "Một dòng duy nhất gồm bốn số nguyên không âm h1, m1, h2, m2 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số phút di chuyển của chuyến tàu."
        ),
        "constraints": "0 <= h1, h2 <= 23; 0 <= m1, m2 <= 59; hai mốc (h1, m1) và (h2, m2) luôn khác nhau.",
        "subtests": [
            "Subtest 1 (40%): Chuyến tàu khởi hành và cập bến trong cùng một ngày.",
            "Subtest 2 (60%): Chuyến tàu có thể đi xuyên qua nửa đêm sang ngày hôm sau.",
        ],
        "examples": [
            {
                "input": "22 30 6 15",
                "explanation": (
                    "Tàu rời bến lúc 22 giờ 30 phút (tức phút thứ 1350 trong ngày) và cập bến lúc 6 giờ 15 phút sáng hôm sau (phút thứ 375). "
                    "Từ 22 giờ 30 đến nửa đêm mất 90 phút, cộng thêm 375 phút của ngày hôm sau. "
                    "Tổng thời gian di chuyển của chuyến tàu là 90 + 375 = 465 phút."
                ),
            },
            {
                "input": "8 20 11 5",
                "explanation": (
                    "Mốc cập bến 11 giờ 5 phút đứng sau mốc xuất phát 8 giờ 20 phút nên chuyến tàu kết thúc trong cùng ngày. "
                    "Đổi ra phút từ đầu ngày ta có 11 * 60 + 5 = 665 phút và 8 * 60 + 20 = 500 phút. "
                    "Hiệu hai mốc thời gian cho ra thời lượng chuyến đi là 665 - 500 = 165 phút."
                ),
            },
        ],
        "solution": (
            "h1, m1, h2, m2 = map(int, input().split())\n"
            "xuat_phat = h1 * 60 + m1\n"
            "cap_ben = h2 * 60 + m2\n"
            "if cap_ben <= xuat_phat:\n"
            "    cap_ben = cap_ben + 1440\n"
            "thoi_gian = cap_ben - xuat_phat\n"
            "print(thoi_gian)"
        ),
        "starterCode": (
            "h1, m1, h2, m2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("8 20 11 5", 1),
            ("0 0 23 59", 1),
            ("10 15 10 45", 1),
            ("6 5 18 55", 1),
            ("22 30 6 15", 2),
            ("23 59 0 0", 2),
            ("23 59 0 1", 2),
            ("10 30 10 29", 2),
            ("15 45 7 10", 2),
            ("12 0 11 59", 2),
        ],
    },
    # 9. TG031
    {
        "id": "TG031",
        "title": "Tổng giờ phút tự học trong tuần",
        "filename": "GIOHOCTUAN.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Bạn Lan học sinh lớp Bốn Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê có thói quen ghi chép thời gian tự học mỗi tối vào cuốn sổ nhỏ. "
            "Từ thứ Hai đến Chủ Nhật, mỗi ngày Lan đều ghi chính xác số phút mình đọc sách và luyện lập trình Python. "
            "Cuối tuần, mẹ muốn cùng Lan tổng kết xem cả bảy ngày vừa qua em đã chăm chỉ học được tất cả bao nhiêu giờ tròn và còn lẻ bao nhiêu phút. "
            "Em hãy viết chương trình giúp Lan quy đổi nhanh tổng thời gian cả tuần."
        ),
        "requirement": (
            "Cho bảy số nguyên dương tương ứng với số phút tự học của một học sinh trong bảy ngày của tuần. "
            "Hãy tính tổng thời gian tự học cả tuần rồi đổi sang dạng gồm hai số: số giờ nguyên và số phút lẻ còn lại (từ 0 đến 59)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bảy số nguyên dương cách nhau bởi dấu cách là số phút học của bảy ngày trong tuần."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên không âm cách nhau bởi dấu cách: tổng số giờ nguyên và số phút lẻ còn lại."
        ),
        "constraints": "Mỗi ngày học từ 1 đến 10^4 phút.",
        "subtests": [
            "Subtest 1 (40%): Số phút mỗi ngày không quá 120.",
            "Subtest 2 (60%): Số phút mỗi ngày không quá 10^4.",
        ],
        "examples": [
            {
                "input": "45 60 50 40 55 90 80",
                "explanation": (
                    "Cộng số phút học của cả bảy ngày ta có 45 + 60 + 50 + 40 + 55 + 90 + 80 = 420 phút. "
                    "Chia 420 cho 60 được đúng 7 giờ nguyên và dư 0 phút, nên chương trình in ra 7 0."
                ),
            },
            {
                "input": "30 45 50 35 40 65 55",
                "explanation": (
                    "Tổng thời gian tự học cả tuần bằng 30 + 45 + 50 + 35 + 40 + 65 + 55 = 320 phút. "
                    "Đổi sang giờ và phút ta được 5 giờ nguyên (300 phút) và còn thừa 20 phút lẻ, nên kết quả là 5 20."
                ),
            },
        ],
        "solution": (
            "phut_tuan = list(map(int, input().split()))\n"
            "tong_phut = 0\n"
            "for p in phut_tuan:\n"
            "    tong_phut = tong_phut + p\n"
            "so_gio = tong_phut // 60\n"
            "phut_le = tong_phut % 60\n"
            "print(so_gio, phut_le)"
        ),
        "starterCode": (
            "phut_tuan = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("45 60 50 40 55 90 80", 1),
            ("30 45 50 35 40 65 55", 1),
            ("5 5 5 5 5 5 5", 1),
            ("120 120 120 120 120 120 120", 1),
            ("1 1 1 1 1 1 53", 2),
            ("10 20 30 40 50 60 70", 2),
            ("500 600 700 800 900 1000 1100", 2),
            ("1234 2345 3456 4567 5678 6789 7890", 2),
            ("9999 9999 9999 9999 9999 9999 9999", 2),
            ("10000 10000 10000 10000 10000 10000 10000", 2),
        ],
    },
    # 10. TG032
    {
        "id": "TG032",
        "title": "Xác định ngày hôm qua trên tờ lịch",
        "filename": "NGAYHOMQUA.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tại phòng truyền thống Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, các bạn lớp Năm đang số hóa sổ nhật ký hoạt động Đội qua nhiều năm. "
            "Khi đối chiếu ảnh chụp các sự kiện, nhiều bức ảnh chỉ ghi mốc ngày tổng kết mà quên ghi ngày chuẩn bị diễn ra ngay hôm trước đó. "
            "Nếu mốc ngày rơi vào mùng một đầu tháng, đầu năm hay ngay sau cuối tháng hai của năm nhuận thì việc lùi lịch bằng tay rất dễ nhầm lẫn. "
            "Em hãy viết chương trình tự động tìm chính xác ngày hôm qua."
        ),
        "requirement": (
            "Cho ba số nguyên dương D, M, Y biểu diễn một ngày hợp lệ theo lịch dương (ngày D, tháng M, năm Y). "
            "Biết năm nhuận là năm chia hết cho 400, hoặc chia hết cho 4 nhưng không chia hết cho 100 (tháng 2 năm nhuận có 29 ngày, năm thường có 28 ngày). "
            "Hãy tìm ngày liền trước đó đúng 1 ngày (ngày hôm qua) và in theo định dạng DD/MM/YYYY (ngày và tháng đủ 2 chữ số, năm đủ 4 chữ số)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương D, M, Y cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất là ngày hôm qua theo định dạng DD/MM/YYYY."
        ),
        "constraints": "1000 <= Y <= 9999; 1 <= M <= 12; D hợp lệ với tháng M và năm Y.",
        "subtests": [
            "Subtest 1 (40%): D > 1 (không phải ngày đầu tháng).",
            "Subtest 2 (60%): D >= 1 (bao gồm ngày đầu tháng, đầu năm và đầu tháng 3 năm nhuận/không nhuận).",
        ],
        "examples": [
            {
                "input": "1 3 2024",
                "explanation": (
                    "Năm 2024 chia hết cho 4 và không chia hết cho 100 nên là năm nhuận, do đó tháng 2 có 29 ngày. "
                    "Lùi lại một ngày từ mùng 1 tháng 3 năm 2024 sẽ rơi vào ngày cuối cùng của tháng 2. "
                    "Định dạng đủ hai chữ số cho ngày và tháng ta thu được kết quả 29/02/2024."
                ),
            },
            {
                "input": "1 1 2025",
                "explanation": (
                    "Ngày 1 tháng 1 năm 2025 là ngày đầu tiên của năm mới. "
                    "Khi lùi lại đúng một ngày, lịch chuyển về ngày cuối cùng của tháng 12 thuộc năm trước đó là 31/12/2024."
                ),
            },
        ],
        "solution": (
            "d, m, y = map(int, input().split())\n"
            "ngay_trong_thang = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "la_nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "if la_nhuan:\n"
            "    ngay_trong_thang[2] = 29\n"
            "if d > 1:\n"
            "    d = d - 1\n"
            "else:\n"
            "    m = m - 1\n"
            "    if m == 0:\n"
            "        m = 12\n"
            "        y = y - 1\n"
            "        d = 31\n"
            "    else:\n"
            "        d = ngay_trong_thang[m]\n"
            "print(f'{d:02d}/{m:02d}/{y:04d}')"
        ),
        "starterCode": (
            "d, m, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("15 8 2026", 1),
            ("29 2 2024", 1),
            ("31 12 9999", 1),
            ("10 5 2025", 1),
            ("1 3 2024", 2),
            ("1 3 2023", 2),
            ("1 3 1900", 2),
            ("1 3 2000", 2),
            ("1 1 2025", 2),
            ("1 5 2026", 2),
        ],
    },
    # 11. TG033
    {
        "id": "TG033",
        "title": "Số phòng họp ít nhất trong ngày hội",
        "filename": "PHONGHOP.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tháng tư, Nhà Thiếu nhi thành phố Đà Nẵng tổ chức ngày hội sáng tạo với nhiều buổi sinh hoạt chuyên đề cho học sinh tiểu học. "
            "Mỗi câu lạc bộ đã đăng ký trước khung giờ bắt đầu và kết thúc buổi họp của mình tính theo số phút kể từ lúc nửa đêm. "
            "Nếu một nhóm vừa kết thúc đúng phút đó thì nhóm khác có thể vào dùng ngay phòng đó mà không cần phòng mới. "
            "Ban quản lý cần tính số phòng họp ít nhất phải chuẩn bị để mọi buổi sinh hoạt diễn ra đúng giờ."
        ),
        "requirement": (
            "Cho N cuộc họp trong cùng một ngày, cuộc họp thứ i bắt đầu tại phút s_i và kết thúc tại phút e_i (0 <= s_i < e_i <= 1440). "
            "Nếu một cuộc họp kết thúc đúng thời điểm một cuộc họp khác bắt đầu (e_i = s_j) thì hai cuộc họp này được phép dùng chung một phòng (không tính là chồng lấn). "
            "Hãy tìm số phòng họp ít nhất cần dùng để tất cả N cuộc họp đều có phòng."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "N dòng tiếp theo, mỗi dòng chứa hai số nguyên s_i và e_i cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số phòng họp ít nhất cần chuẩn bị."
        ),
        "constraints": "1 <= N <= 1000; 0 <= s_i < e_i <= 1440.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50.",
            "Subtest 2 (60%): 1 <= N <= 1000.",
        ],
        "examples": [
            {
                "input": "4\n60 120\n90 150\n120 180\n100 130",
                "explanation": (
                    "Trong khoảng từ phút 100 đến phút 119 có ba cuộc họp diễn ra cùng lúc gồm [60, 120), [90, 150) và [100, 130). "
                    "Đến phút 120 cuộc họp đầu kết thúc và nhường phòng cho cuộc họp [120, 180) nên số phòng đang dùng vẫn là 3. "
                    "Không có thời điểm nào cần nhiều hơn 3 phòng, do đó số phòng họp ít nhất là 3."
                ),
            },
            {
                "input": "3\n480 540\n540 600\n510 570",
                "explanation": (
                    "Cuộc họp [480, 540) và [540, 600) nối tiếp nhau nên có thể dùng chung một phòng. "
                    "Tuy nhiên cuộc họp [510, 570) trùng thời gian với cả hai cuộc họp kia nên cần thêm đúng một phòng thứ hai. "
                    "Tổng cộng ban tổ chức cần ít nhất 2 phòng họp."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "thay_doi = [0] * 1442\n"
            "for _ in range(n):\n"
            "    s, e = map(int, input().split())\n"
            "    thay_doi[s] = thay_doi[s] + 1\n"
            "    thay_doi[e] = thay_doi[e] - 1\n"
            "dang_dung = 0\n"
            "can_nhat = 0\n"
            "for phut in range(1441):\n"
            "    dang_dung = dang_dung + thay_doi[phut]\n"
            "    if dang_dung > can_nhat:\n"
            "        can_nhat = dang_dung\n"
            "print(can_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = []\n"
            "for _ in range(n):\n"
            "    s, e = map(int, input().split())\n"
            "    ds.append((s, e))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\n60 120\n90 150\n120 180\n100 130", 1),
            ("3\n480 540\n540 600\n510 570", 1),
            ("1\n0 1440", 1),
            ("4\n0 100\n100 200\n200 300\n300 400", 1),
            ("5\n100 500\n100 500\n100 500\n100 500\n100 500", 2),
            ("6\n0 1440\n10 20\n20 30\n15 25\n1400 1440\n1420 1430", 2),
            (_gen_meetings(100, seed=11), 2),
            (_gen_meetings(300, seed=23), 2),
            (_gen_meetings(700, seed=37), 2),
            (_gen_meetings(1000, seed=53), 2),
        ],
    },
    # 12. TG034
    {
        "id": "TG034",
        "title": "Tổng số ngày trong nhiều năm liên tiếp",
        "filename": "TONGSONGAY.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong chuyến tham quan Bảo tàng Đà Nẵng, các bạn lớp Năm Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê rất thích khu trưng bày biên niên lịch sử. "
            "Hướng dẫn viên đố các bạn một câu toán lịch thú vị: giữa hai mốc năm rất xa nhau, tổng cộng có chính xác bao nhiêu ngày tính trọn vẹn từ đầu năm đầu tiên đến hết năm cuối cùng. "
            "Bình thường mỗi năm có 365 ngày nhưng các năm nhuận lại có thêm ngày 29 tháng 2. "
            "Khi hai mốc năm lên tới hàng trăm triệu, em hãy viết chương trình tính thật nhanh kết quả."
        ),
        "requirement": (
            "Cho hai số nguyên dương Y1 và Y2 (1 <= Y1 <= Y2 <= 10^9). "
            "Hãy tính tổng số ngày từ ngày 01/01/Y1 đến hết ngày 31/12/Y2 theo quy tắc lịch dương "
            "(năm nhuận chia hết cho 400 hoặc chia hết cho 4 nhưng không chia hết cho 100 có 366 ngày, các năm còn lại có 365 ngày)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương Y1 và Y2 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số ngày từ 01/01/Y1 đến hết 31/12/Y2."
        ),
        "constraints": "1 <= Y1 <= Y2 <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= Y1 <= Y2 <= 10^5.",
            "Subtest 2 (60%): 1 <= Y1 <= Y2 <= 10^9.",
        ],
        "examples": [
            {
                "input": "2024 2024",
                "explanation": (
                    "Khoảng thời gian chỉ gồm duy nhất năm 2024. "
                    "Vì 2024 chia hết cho 4 và không chia hết cho 100 nên đây là năm nhuận có đúng 366 ngày."
                ),
            },
            {
                "input": "2023 2025",
                "explanation": (
                    "Từ đầu năm 2023 đến hết năm 2025 có tất cả 3 năm là 2023, 2024 và 2025. "
                    "Trong đó năm 2023 và 2025 có 365 ngày còn năm 2024 nhuận có 366 ngày. "
                    "Tổng số ngày của giai đoạn này là 365 + 366 + 365 = 1096 ngày."
                ),
            },
        ],
        "solution": (
            "y1, y2 = map(int, input().split())\n"
            "so_nam = y2 - y1 + 1\n"
            "truoc = y1 - 1\n"
            "nhuan_den_y2 = y2 // 4 - y2 // 100 + y2 // 400\n"
            "nhuan_truoc_y1 = truoc // 4 - truoc // 100 + truoc // 400\n"
            "tong_nhuan = nhuan_den_y2 - nhuan_truoc_y1\n"
            "tong_ngay = so_nam * 365 + tong_nhuan\n"
            "print(tong_ngay)"
        ),
        "starterCode": (
            "y1, y2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2024 2024", 1),
            ("2023 2025", 1),
            ("1900 1900", 1),
            ("1 400", 1),
            ("2000 2000", 2),
            ("1999 2001", 2),
            ("1 1000000", 2),
            ("2025 10000000", 2),
            ("500000000 1000000000", 2),
            ("1 1000000000", 2),
        ],
    },
    # 13. TG035
    {
        "id": "TG035",
        "title": "Lịch rung cố định của đồng hồ nhắc giờ",
        "filename": "BAOTHUCRUNG.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Ở khu vườn thực nghiệm của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, thầy phụ trách gắn một chiếc đồng hồ nhắc tưới cây tự động. "
            "Mỗi ngày đồng hồ được cài đặt rung đúng ba lần vào các mốc 6 giờ đúng, 12 giờ đúng và 18 giờ đúng. "
            "Khi bắt đầu một đợt theo dõi dài nhiều giờ liên tục từ một mốc giờ phút cho trước, cả lớp muốn biết đồng hồ sẽ rung bao nhiêu lần và đợt theo dõi kết thúc vào khung giờ nào trong ngày. "
            "Em hãy viết chương trình tính nhanh cả hai thông tin ngay cả khi thời gian theo dõi kéo dài cực lớn."
        ),
        "requirement": (
            "Một đồng hồ mỗi ngày rung cố định 3 lần vào lúc 06:00, 12:00 và 18:00. "
            "Bắt đầu theo dõi từ ngày 1 lúc H giờ M phút và kéo dài liên tục đúng K giờ (tính cả thời điểm bắt đầu và thời điểm kết thúc). "
            "Hãy in hai dòng: dòng thứ nhất là tổng số lần đồng hồ rung trong khoảng thời gian đó; "
            "dòng thứ hai là giá trị giờ (từ 0 đến 23) của thời điểm kết thúc."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên không âm H, M và số nguyên dương K cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng 1: Tổng số lần đồng hồ rung trong khoảng theo dõi (tính cả hai đầu mút). "
            "Dòng 2: Giá trị giờ (từ 0 đến 23) tại thời điểm kết thúc."
        ),
        "constraints": "0 <= H <= 23; 0 <= M <= 59; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 10^4.",
            "Subtest 2 (60%): 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "6 0 12",
                "explanation": (
                    "Đợt theo dõi bắt đầu từ 06:00 và kéo dài 12 giờ nên kết thúc lúc 18:00 cùng ngày. "
                    "Vì tính cả hai đầu mút, đồng hồ rung ở cả ba mốc 06:00, 12:00 và 18:00, tức tổng cộng 3 lần. "
                    "Thời điểm kết thúc có giá trị giờ bằng 18 nên hai dòng kết quả lần lượt là 3 và 18."
                ),
            },
            {
                "input": "10 30 26",
                "explanation": (
                    "Bắt đầu từ 10:30 ngày thứ nhất và cộng thêm 26 giờ sẽ kết thúc vào 12:30 ngày thứ hai. "
                    "Trong khoảng này đồng hồ rung vào lúc 12:00, 18:00 ngày đầu và 06:00, 12:00 ngày hôm sau, tổng cộng 4 lần. "
                    "Giờ của thời điểm kết thúc là 12 nên chương trình in 4 ở dòng đầu và 12 ở dòng hai."
                ),
            },
        ],
        "solution": (
            "h, m, k = map(int, input().split())\n"
            "bat_dau = h * 60 + m\n"
            "ket_thuc = bat_dau + k * 60\n"
            "truoc_bd = bat_dau - 1\n"
            "tong_rung = 0\n"
            "for moc in [360, 720, 1080]:\n"
            "    den_kt = 0\n"
            "    if ket_thuc >= moc:\n"
            "        den_kt = (ket_thuc - moc) // 1440 + 1\n"
            "    truoc = 0\n"
            "    if truoc_bd >= moc:\n"
            "        truoc = (truoc_bd - moc) // 1440 + 1\n"
            "    tong_rung = tong_rung + (den_kt - truoc)\n"
            "gio_kt = (h + k) % 24\n"
            "print(tong_rung)\n"
            "print(gio_kt)"
        ),
        "starterCode": (
            "h, m, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 0 12", 1),
            ("10 30 26", 1),
            ("0 0 1", 1),
            ("6 1 12", 1),
            ("5 0 1", 2),
            ("18 1 11", 2),
            ("23 59 24", 2),
            ("12 0 1000000", 2),
            ("17 45 999999999999", 2),
            ("6 0 1000000000000", 2),
        ],
    },
    # 14. DL030
    {
        "id": "DL030",
        "title": "Phần tử chia hết cho số thứ tự đứng",
        "filename": "CHIAVITRI.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sáng thứ hai, lớp Năm Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê xếp thành một hàng dọc ngay ngắn dưới sân trường để phát phiếu điểm thi đua. "
            "Mỗi bạn đứng ở một vị trí đánh số lần lượt từ 1 trở đi và cầm trên tay tấm thẻ ghi số điểm của tổ mình. "
            "Cô giáo chủ nhiệm tổ chức một trò chơi nhỏ: bạn nào có số điểm ghi trên thẻ chia hết cho đúng số thứ tự vị trí đứng của mình sẽ nhận một ngôi sao khen thưởng. "
            "Em hãy đếm xem cả hàng có bao nhiêu bạn nhận được ngôi sao."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N được đánh số thứ tự từ 1 đến N. "
            "Hãy đếm xem có bao nhiêu vị trí i (1 <= i <= N) sao cho phần tử a_i chia hết cho chính chỉ số i của nó (a_i % i == 0)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số lượng phần tử chia hết cho chỉ số vị trí của nó."
        ),
        "constraints": "1 <= N <= 10^4; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "5\n7 4 9 10 15",
                "explanation": (
                    "Xét từng vị trí từ 1 đến 5: ở vị trí 1 có 7 chia hết cho 1, vị trí 2 có 4 chia hết cho 2, vị trí 3 có 9 chia hết cho 3 và vị trí 5 có 15 chia hết cho 5. "
                    "Riêng ở vị trí 4 thì 10 không chia hết cho 4. "
                    "Như vậy có tổng cộng 4 phần tử thỏa điều kiện."
                ),
            },
            {
                "input": "6\n3 5 6 7 8 12",
                "explanation": (
                    "Các vị trí thỏa mãn gồm vị trí 1 với số 3, vị trí 3 với số 6 và vị trí 6 với số 12. "
                    "Tại các vị trí 2, 4, 5 các giá trị 5, 7, 8 đều không chia hết cho chỉ số tương ứng nên tổng số phần tử đếm được là 3."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = 0\n"
            "for i in range(n):\n"
            "    chi_so = i + 1\n"
            "    if a[i] % chi_so == 0:\n"
            "        dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n7 4 9 10 15", 1),
            ("6\n3 5 6 7 8 12", 1),
            ("1\n99", 1),
            ("5\n0 0 0 0 0", 1),
            ("7\n1 3 5 7 9 11 13", 2),
            ("10\n10 20 30 40 50 60 70 80 90 100", 2),
            ("500\n" + _join_nums([(i * 3) if i % 4 == 0 else (i * 3 + 1) for i in range(1, 501)]), 2),
            ("2000\n" + _join_nums([i * 100000 for i in range(1, 2001)]), 2),
            ("5000\n" + _join_nums([((i * 17 + 13) % 1000000000) for i in range(1, 5001)]), 2),
            ("10000\n" + _join_nums([0 if i % 2 == 0 else i for i in range(1, 10001)]), 2),
        ],
    },
    # 15. DL031
    {
        "id": "DL031",
        "title": "Kiểm tra bộ thẻ hoán vị từ 1 đến N",
        "filename": "HOANVI1N.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "yes_no",
        "largeLimit": True,
        "story": (
            "Sau buổi thi đấu cờ vua cấp trường tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, ban trọng tài thu gom lại bộ thẻ đánh số bàn thi từ 1 đến N. "
            "Do học sinh nộp thẻ lộn xộn nên các con số không còn nằm theo thứ tự tăng dần nữa. "
            "Thầy phụ trách muốn kiểm tra xem trong xấp N tấm thẻ vừa thu có đủ tất cả các số từ 1 đến N mà không bị thiếu số nào hay thừa tấm thẻ trùng số hay không. "
            "Em hãy viết chương trình giúp thầy rà soát thật nhanh."
        ),
        "requirement": (
            "Cho số nguyên dương N và dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Hãy kiểm tra xem dãy số này có phải là một hoán vị của các số nguyên từ 1 đến N hay không "
            "(tức là mọi số từ 1 đến N đều xuất hiện đúng một lần trong dãy). "
            "In YES nếu đúng, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra YES nếu dãy đã cho là hoán vị của 1..N, ngược lại in ra NO."
        ),
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n3 1 5 2 4",
                "explanation": (
                    "Dãy có 5 phần tử và chứa đầy đủ các số 1, 2, 3, 4, 5, mỗi số xuất hiện đúng một lần. "
                    "Do đó đây là một hoán vị hợp lệ từ 1 đến 5 và chương trình in YES."
                ),
            },
            {
                "input": "4\n1 2 2 4",
                "explanation": (
                    "Với 4 phần tử thì dãy cần có đủ các số 1, 2, 3, 4, nhưng ở đây số 2 xuất hiện hai lần còn số 3 bị thiếu. "
                    "Vì vậy dãy không phải hoán vị từ 1 đến 4 và chương trình in NO."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "da_co = [False] * (n + 1)\n"
            "hop_le = True\n"
            "for x in a:\n"
            "    if x < 1 or x > n or da_co[x]:\n"
            "        hop_le = False\n"
            "        break\n"
            "    da_co[x] = True\n"
            "if hop_le:\n"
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
            ("5\n3 1 5 2 4", 1),
            ("4\n1 2 2 4", 1),
            ("1\n1", 1),
            ("1\n0", 1),
            ("4\n1 3 3 3", 2),
            ("5\n1 2 3 4 6", 2),
            (_gen_perm_case(1000, valid=True, seed=11), 2),
            (_gen_perm_case(5000, valid=False, seed=17), 2),
            (_gen_perm_case(12000, valid=True, seed=29), 2),
            (_gen_perm_case(20000, valid=True, seed=37), 2),
        ],
    },
    # 16. DL032
    {
        "id": "DL032",
        "title": "Dồn các ô trống về cuối hàng",
        "filename": "DONKHONG.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Giờ ra chơi tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, lớp Bốn sắp xếp lại tủ đựng hộp màu vẽ nằm dọc theo một kệ dài. "
            "Mỗi ngăn trên kệ ghi số lượng bút màu bên trong; những ngăn đã dùng hết bút được ghi bằng số 0. "
            "Cô giáo dặn các bạn đẩy toàn bộ những hộp còn bút sang phía đầu kệ theo đúng thứ tự ban đầu, còn tất cả những ngăn trống ghi số 0 thì dồn hết về phía cuối kệ cho gọn gàng. "
            "Em hãy viết chương trình in ra trạng thái kệ sau khi dồn xong."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Hãy thực hiện thao tác dồn tất cả các phần tử bằng 0 về cuối dãy sao cho các phần tử khác 0 vẫn giữ nguyên thứ tự đứng trước sau như ban đầu. "
            "In dãy kết quả trên một dòng."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất chứa N số của dãy sau khi đã dồn toàn bộ các số 0 về cuối, cách nhau bởi một dấu cách."
        ),
        "constraints": "1 <= N <= 10^4; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "6\n0 4 0 2 5 0",
                "explanation": (
                    "Trong dãy ban đầu có ba số khác 0 xuất hiện theo đúng thứ tự là 4, 2, 5 và có ba số 0. "
                    "Khi giữ nguyên thứ tự các số khác 0 ở đầu rồi xếp ba số 0 ra phía sau, ta nhận được dãy 4 2 5 0 0 0."
                ),
            },
            {
                "input": "5\n3 0 1 0 7",
                "explanation": (
                    "Các phần tử khác 0 lần lượt là 3, 1, 7 còn hai phần tử bằng 0 nằm xen giữa. "
                    "Sau khi đưa hai số 0 về cuối dãy, kết quả in ra là 3 1 7 0 0."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "kq = []\n"
            "so_khong = 0\n"
            "for x in a:\n"
            "    if x == 0:\n"
            "        so_khong = so_khong + 1\n"
            "    else:\n"
            "        kq.append(str(x))\n"
            "for _ in range(so_khong):\n"
            "    kq.append('0')\n"
            "print(' '.join(kq))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6\n0 4 0 2 5 0", 1),
            ("5\n3 0 1 0 7", 1),
            ("1\n0", 1),
            ("4\n0 0 0 0", 1),
            ("5\n9 8 7 6 5", 2),
            ("6\n0 0 0 12 34 56", 2),
            (_gen_zeros_arr(500, zero_mod=3, seed=11), 2),
            (_gen_zeros_arr(2000, zero_mod=2, seed=19), 2),
            (_gen_zeros_arr(5000, zero_mod=5, seed=29), 2),
            (_gen_zeros_arr(10000, zero_mod=4, seed=41), 2),
        ],
    },
    # 17. DL033
    {
        "id": "DL033",
        "title": "Tìm mã áo được bình chọn quá bán",
        "filename": "PHANTUDASO.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị cho hội trại hè trên bãi biển Mỹ Khê, các bạn khối Năm Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê tổ chức bỏ phiếu chọn mẫu áo đồng phục. "
            "Mỗi học sinh viết mã số mẫu áo mình thích nhất vào một tờ phiếu bầu. "
            "Theo quy định của liên đội, một mẫu áo chỉ được chọn chính thức nếu nhận được nhiều hơn một nửa tổng số phiếu bầu. "
            "Nếu không có mẫu áo nào đạt quá bán thì lớp sẽ phải bỏ phiếu lại. "
            "Em hãy viết chương trình tìm mã mẫu áo thắng cử."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. "
            "Một giá trị được gọi là phần tử đa số nếu số lần xuất hiện của nó trong dãy lớn hơn hẳn N // 2 (tức là xuất hiện nhiều hơn một nửa số phần tử). "
            "Hãy tìm và in ra phần tử đa số của dãy; nếu dãy không có phần tử đa số thì in ra 0."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là phần tử đa số của dãy, hoặc 0 nếu không tồn tại."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "7\n2 5 2 3 2 2 4",
                "explanation": (
                    "Dãy có 7 phần tử nên một giá trị cần xuất hiện nhiều hơn 7 // 2 = 3 lần mới là phần tử đa số. "
                    "Số 2 xuất hiện đúng 4 lần trong dãy, vượt quá ngưỡng 3 lần. "
                    "Do đó phần tử đa số tìm được là 2."
                ),
            },
            {
                "input": "5\n8 9 8 8 1",
                "explanation": (
                    "Với 5 phần tử, ngưỡng quá bán là lớn hơn 5 // 2 = 2 lần. "
                    "Giá trị 8 xuất hiện 3 lần nên thỏa mãn điều kiện đa số và chương trình in 8."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "ung_vien = 0\n"
            "phieu = 0\n"
            "for x in a:\n"
            "    if phieu == 0:\n"
            "        ung_vien = x\n"
            "        phieu = 1\n"
            "    elif x == ung_vien:\n"
            "        phieu = phieu + 1\n"
            "    else:\n"
            "        phieu = phieu - 1\n"
            "so_lan = 0\n"
            "for x in a:\n"
            "    if x == ung_vien:\n"
            "        so_lan = so_lan + 1\n"
            "if so_lan > n // 2:\n"
            "    print(ung_vien)\n"
            "else:\n"
            "    print(0)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7\n2 5 2 3 2 2 4", 1),
            ("5\n8 9 8 8 1", 1),
            ("1\n42", 1),
            ("4\n1 2 1 2", 1),
            ("2\n7 7", 2),
            ("6\n3 3 3 4 5 6", 2),
            (_gen_majority_arr(1001, 999999999, has_maj=True, seed=13), 2),
            (_gen_majority_arr(5000, 12345, has_maj=False, seed=23), 2),
            (_gen_majority_arr(12000, 777, has_maj=True, seed=31), 2),
            (_gen_majority_arr(20001, 888888, has_maj=True, seed=47), 2),
        ],
    },
    # 18. DL034
    {
        "id": "DL034",
        "title": "Đoạn cây chênh lệch chiều cao tối đa một",
        "filename": "DOANCHENH1.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dọc con đường dẫn vào Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê có một hàng cây xanh dài được trồng thẳng tắp. "
            "Trong giờ khoa học, các bạn học sinh đo chiều cao từng cây làm tròn theo đơn vị đề-xi-mét và ghi lại thành một dãy số. "
            "Thầy giáo muốn chọn một đoạn gồm nhiều cây đứng liền kề nhau nhất để chụp ảnh giới thiệu góc trường xanh, "
            "với điều kiện trong đoạn được chọn, cây cao nhất và cây thấp nhất không được chênh nhau quá 1 đề-xi-mét. "
            "Em hãy viết chương trình tìm số cây nhiều nhất có thể chọn."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Hãy tìm độ dài lớn nhất của một đoạn con gồm các phần tử đứng liên tiếp nhau trong dãy "
            "sao cho hiệu giữa phần tử lớn nhất và phần tử nhỏ nhất trong đoạn đó không vượt quá 1."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là độ dài đoạn con liên tiếp dài nhất có hiệu lớn nhất trừ nhỏ nhất không quá 1."
        ),
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "8\n3 4 4 3 4 6 6 7",
                "explanation": (
                    "Năm phần tử đầu tiên là 3, 4, 4, 3, 4 chỉ gồm hai giá trị 3 và 4 nên hiệu lớn nhất trừ nhỏ nhất bằng 4 - 3 = 1, thỏa yêu cầu. "
                    "Nếu mở rộng thêm số 6 ở vị trí thứ sáu thì độ chênh tăng lên 6 - 3 = 3 không hợp lệ; đoạn cuối 6, 6, 7 chỉ dài 3 phần tử. "
                    "Vì vậy đoạn con liên tiếp dài nhất có độ dài bằng 5."
                ),
            },
            {
                "input": "7\n10 12 11 11 12 14 14",
                "explanation": (
                    "Đoạn gồm bốn số liên tiếp 12, 11, 11, 12 có giá trị lớn nhất là 12 và nhỏ nhất là 11, chênh lệch đúng bằng 1. "
                    "Mọi đoạn dài hơn đều phải lấy thêm số 10 hoặc số 14 làm độ chênh vượt quá 1, nên độ dài lớn nhất bằng 4."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "khoi_gt = []\n"
            "khoi_sl = []\n"
            "for x in a:\n"
            "    if len(khoi_gt) > 0 and khoi_gt[-1] == x:\n"
            "        khoi_sl[-1] = khoi_sl[-1] + 1\n"
            "    else:\n"
            "        khoi_gt.append(x)\n"
            "        khoi_sl.append(1)\n"
            "v1 = khoi_gt[0]\n"
            "v2 = -1\n"
            "hien_tai = khoi_sl[0]\n"
            "tot_nhat = hien_tai\n"
            "for i in range(1, len(khoi_gt)):\n"
            "    g = khoi_gt[i]\n"
            "    sl = khoi_sl[i]\n"
            "    if g == v1 or g == v2:\n"
            "        hien_tai = hien_tai + sl\n"
            "    elif v2 == -1 and abs(g - v1) == 1:\n"
            "        v2 = g\n"
            "        hien_tai = hien_tai + sl\n"
            "    elif abs(g - khoi_gt[i - 1]) == 1:\n"
            "        v1 = khoi_gt[i - 1]\n"
            "        v2 = g\n"
            "        hien_tai = khoi_sl[i - 1] + sl\n"
            "    else:\n"
            "        v1 = g\n"
            "        v2 = -1\n"
            "        hien_tai = sl\n"
            "    if hien_tai > tot_nhat:\n"
            "        tot_nhat = hien_tai\n"
            "print(tot_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("8\n3 4 4 3 4 6 6 7", 1),
            ("7\n10 12 11 11 12 14 14", 1),
            ("1\n5", 1),
            ("6\n0 1 0 1 2 1", 1),
            ("5\n10 20 30 40 50", 2),
            ("7\n100 100 100 100 100 100 100", 2),
            ("9\n5 6 5 6 7 6 7 6 7", 2),
            (_gen_diff1_arr(2000, seed=17), 2),
            (_gen_diff1_arr(8000, seed=29), 2),
            (_gen_diff1_arr(18000, seed=43), 2),
        ],
    },
    # 19. DL035
    {
        "id": "DL035",
        "title": "Truy vấn tổng sản lượng các đoạn gian hàng",
        "filename": "TRUYVANMANG.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trong hội chợ xuân gây quỹ ủng hộ bạn nghèo tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "có N gian hàng xếp nối tiếp nhau dọc sân trường, mỗi gian ghi nhận số sản phẩm bán được trong ngày. "
            "Ban tổ chức thực hiện Q lượt kiểm tra nhanh, mỗi lượt hỏi tổng số sản phẩm của một đoạn các gian hàng liên tiếp từ vị trí L đến vị trí R. "
            "Để bản báo cáo cuối ngày thật gọn gàng, cô hiệu trưởng muốn biết tổng cộng kết quả của tất cả Q lượt hỏi cùng giá trị lớn nhất trong số đó."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N và Q truy vấn. "
            "Mỗi truy vấn gồm hai chỉ số L, R (1 <= L <= R <= N) yêu cầu tính tổng các phần tử từ a_L đến a_R. "
            "Hãy in ra hai dòng: dòng thứ nhất là tổng của tất cả Q kết quả truy vấn; "
            "dòng thứ hai là giá trị lớn nhất trong số Q kết quả truy vấn đó."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và Q cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách. "
            "Q dòng tiếp theo, mỗi dòng chứa hai số nguyên dương L và R (1 <= L <= R <= N)."
        ),
        "outputDesc": (
            "Dòng 1: Tổng tất cả các kết quả của Q truy vấn. "
            "Dòng 2: Kết quả lớn nhất trong số Q truy vấn."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= Q <= 50000; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, Q <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= Q <= 50000.",
        ],
        "examples": [
            {
                "input": "5 3\n2 4 1 5 3\n1 3\n2 5\n3 4",
                "explanation": (
                    "Truy vấn đầu từ vị trí 1 đến 3 có tổng 2 + 4 + 1 = 7; truy vấn hai từ 2 đến 5 có tổng 4 + 1 + 5 + 3 = 13; truy vấn ba từ 3 đến 4 có tổng 1 + 5 = 6. "
                    "Cộng cả ba kết quả lại ta được 7 + 13 + 6 = 26 và giá trị lớn nhất trong ba đoạn là 13. "
                    "Chương trình in 26 ở dòng đầu và 13 ở dòng hai."
                ),
            },
            {
                "input": "4 2\n10 5 8 7\n1 2\n2 4",
                "explanation": (
                    "Đoạn từ vị trí 1 đến 2 có tổng 10 + 5 = 15, còn đoạn từ vị trí 2 đến 4 có tổng 5 + 8 + 7 = 20. "
                    "Tổng của hai truy vấn là 15 + 20 = 35 và truy vấn lớn nhất đạt 20, nên hai dòng kết quả là 35 và 20."
                ),
            },
        ],
        "solution": (
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "tien_to = [0] * (n + 1)\n"
            "for i in range(n):\n"
            "    tien_to[i + 1] = tien_to[i] + a[i]\n"
            "tong_tat_ca = 0\n"
            "lon_nhat = -1\n"
            "for _ in range(q):\n"
            "    l, r = map(int, input().split())\n"
            "    gia_tri = tien_to[r] - tien_to[l - 1]\n"
            "    tong_tat_ca = tong_tat_ca + gia_tri\n"
            "    if gia_tri > lon_nhat:\n"
            "        lon_nhat = gia_tri\n"
            "print(tong_tat_ca)\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "n, q = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "truy_van = []\n"
            "for _ in range(q):\n"
            "    l, r = map(int, input().split())\n"
            "    truy_van.append((l, r))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 3\n2 4 1 5 3\n1 3\n2 5\n3 4", 1),
            ("4 2\n10 5 8 7\n1 2\n2 4", 1),
            ("1 1\n1000000000\n1 1", 1),
            ("5 4\n0 0 0 0 0\n1 5\n2 3\n4 4\n1 2", 1),
            ("6 3\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n1 6\n2 5\n3 3", 2),
            (_gen_range_queries_case(500, 500, max_val=10000, seed=11), 2),
            (_gen_range_queries_case(2000, 1500, max_val=100000, seed=19), 2),
            (_gen_range_queries_case(5000, 3000, max_val=1000000, seed=29), 2),
            (_gen_range_queries_case(10000, 5000, max_val=10000000, seed=37), 2),
            (_gen_range_queries_case(15000, 8000, max_val=100000000, seed=53), 2),
        ],
    },
    # 20. DT030
    {
        "id": "DT030",
        "title": "Đếm vé xe buýt bốn chữ số may mắn",
        "filename": "VEXEMAYMAN.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, hai chị em Thảo học sinh Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê đi tuyến xe buýt trợ giá Đà Nẵng lên trung tâm đọc sách. "
            "Mỗi cuộn vé xe buýt in dãy số thứ tự gồm đúng bốn chữ số từ 1000 đến 9999. "
            "Các bạn học sinh thường gọi vui một tấm vé là vé may mắn nếu tổng hai chữ số đầu tiên bằng đúng tổng hai chữ số cuối cùng. "
            "Nhìn số vé đầu và số vé cuối của một xấp vé mới, Thảo tò mò muốn biết trong xấp đó có bao nhiêu tấm vé may mắn."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B thỏa mãn 1000 <= A <= B <= 9999. "
            "Một số tự nhiên có 4 chữ số được gọi là số may mắn nếu tổng hai chữ số đầu tiên (hàng nghìn và hàng trăm) "
            "bằng tổng hai chữ số cuối cùng (hàng chục và hàng đơn vị). "
            "Hãy đếm xem trong đoạn từ A đến B (tính cả A và B) có bao nhiêu số may mắn."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương A và B cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số lượng vé may mắn trong đoạn [A, B]."
        ),
        "constraints": "1000 <= A <= B <= 9999.",
        "subtests": [
            "Subtest 1 (40%): B - A <= 200.",
            "Subtest 2 (60%): 1000 <= A <= B <= 9999.",
        ],
        "examples": [
            {
                "input": "1000 1020",
                "explanation": (
                    "Trong đoạn từ 1000 đến 1020, mọi số đều có hai chữ số đầu là 1 và 0 nên tổng hai chữ số đầu bằng 1. "
                    "Các số có tổng hai chữ số cuối cũng bằng 1 là 1001 (0 + 1 = 1) và 1010 (1 + 0 = 1). "
                    "Do đó đoạn này có đúng 2 vé may mắn."
                ),
            },
            {
                "input": "1200 1230",
                "explanation": (
                    "Hai chữ số đầu là 1 và 2 có tổng bằng 3. "
                    "Trong khoảng từ 1200 đến 1230 có bốn số sở hữu hai chữ số cuối cộng lại bằng 3 là 1203, 1212, 1221 và 1230. "
                    "Vậy tổng số vé may mắn đếm được là 4."
                ),
            },
        ],
        "solution": (
            "a, b = map(int, input().split())\n"
            "dem = 0\n"
            "for so in range(a, b + 1):\n"
            "    nghin = so // 1000\n"
            "    tram = (so // 100) % 10\n"
            "    chuc = (so // 10) % 10\n"
            "    don_vi = so % 10\n"
            "    if nghin + tram == chuc + don_vi:\n"
            "        dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1000 1020", 1),
            ("1200 1230", 1),
            ("1212 1212", 1),
            ("1234 1234", 1),
            ("1000 1001", 2),
            ("9990 9999", 2),
            ("2000 3500", 2),
            ("4500 7890", 2),
            ("5000 9999", 2),
            ("1000 9999", 2),
        ],
    },
    # 21. DT031
    {
        "id": "DT031",
        "title": "Đếm bộ ba số liên tiếp tạo cấp số cộng",
        "filename": "BOBACAPSO.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong tiết toán vui tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo bày ra một hàng gồm N thẻ số tự nhiên trên bảng từ. "
            "Cô đố cả lớp quan sát thật tinh xem có bao nhiêu nhóm gồm đúng ba thẻ đứng liền kề nhau mà khoảng cách giữa thẻ thứ nhất với thẻ thứ hai "
            "bằng đúng khoảng cách giữa thẻ thứ hai với thẻ thứ ba theo cùng chiều tăng, chiều giảm hoặc giữ nguyên. "
            "Những nhóm ba thẻ đều đặn như vậy được cô gọi là bộ ba nhịp bước đều. "
            "Em hãy viết chương trình đếm nhanh tất cả các bộ ba ấy."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N (N >= 3). "
            "Hãy đếm số vị trí i (1 <= i <= N - 2) sao cho ba phần tử liên tiếp (a_i, a_{i+1}, a_{i+2}) lập thành một cấp số cộng, "
            "tức là thỏa mãn điều kiện a_{i+1} - a_i = a_{i+2} - a_{i+1} (có thể tăng đều, giảm đều hoặc cả ba số bằng nhau)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số bộ ba liên tiếp tạo thành cấp số cộng."
        ),
        "constraints": "3 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 500.",
            "Subtest 2 (60%): 3 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6\n2 4 6 8 5 2",
                "explanation": (
                    "Xét bốn bộ ba liên tiếp trong dãy là (2, 4, 6), (4, 6, 8), (6, 8, 5) và (8, 5, 2). "
                    "Ba bộ (2, 4, 6) tăng đều 2, (4, 6, 8) tăng đều 2 và (8, 5, 2) giảm đều 3 đều là cấp số cộng, còn (6, 8, 5) thì không. "
                    "Tổng cộng có 3 bộ ba thỏa mãn."
                ),
            },
            {
                "input": "5\n1 3 5 5 5",
                "explanation": (
                    "Trong ba bộ liên tiếp (1, 3, 5), (3, 5, 5) và (5, 5, 5), có bộ đầu tiên tăng đều 2 và bộ cuối cùng giữ nguyên cùng giá trị 5. "
                    "Bộ ở giữa có bước nhảy 2 rồi 0 nên không đều, vì vậy kết quả bằng 2."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = 0\n"
            "for i in range(n - 2):\n"
            "    if a[i + 1] - a[i] == a[i + 2] - a[i + 1]:\n"
            "        dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6\n2 4 6 8 5 2", 1),
            ("5\n1 3 5 5 5", 1),
            ("3\n10 20 30", 1),
            ("3\n10 20 25", 1),
            ("6\n7 7 7 7 7 7", 2),
            ("6\n1 2 1 2 1 2", 2),
            ("7\n100 90 80 70 60 50 40", 2),
            (_gen_ap_arr(1000, seed=13), 2),
            (_gen_ap_arr(8000, seed=29), 2),
            (_gen_ap_arr(20000, seed=47), 2),
        ],
    },
    # 22. DT032
    {
        "id": "DT032",
        "title": "Số cách đổi tiền bằng xu 1, 2 và 5 nghìn",
        "filename": "DOIXU125.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tuần, câu lạc bộ Toán học Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê bày gian hàng trò chơi mua sắm bằng xu giấy tự làm. "
            "Ngân hàng lớp chỉ phát hành ba loại xu có mệnh giá lần lượt là 1 nghìn, 2 nghìn và 5 nghìn đồng với số lượng thoải mái. "
            "Khi bạn Phúc muốn đổi một tờ phiếu trị giá N nghìn đồng thành các đồng xu này, em nhận ra có rất nhiều tổ hợp đồng xu khác nhau cùng tạo đúng số tiền ấy. "
            "Em hãy viết chương trình đếm tất cả các cách đổi tiền không phân biệt thứ tự đồng xu."
        ),
        "requirement": (
            "Cho số nguyên dương N (đơn vị nghìn đồng). "
            "Có ba loại đồng xu mệnh giá 1, 2 và 5 nghìn đồng, mỗi loại có số lượng không giới hạn. "
            "Hãy đếm số cách khác nhau để ghép các đồng xu đó sao cho tổng giá trị đúng bằng N (hai cách chỉ khác nhau về thứ tự sắp xếp các đồng xu được tính là một cách)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương N."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số cách đổi số tiền N nghìn đồng bằng các đồng xu mệnh giá 1, 2 và 5."
        ),
        "constraints": "1 <= N <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 30.",
            "Subtest 2 (60%): 1 <= N <= 1000.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Để tạo tổng 5 nghìn đồng từ các xu 1, 2 và 5 ta có bốn tổ hợp phân biệt: "
                    "một xu 5; hai xu 2 cùng một xu 1; một xu 2 cùng ba xu 1; hoặc năm xu 1. "
                    "Vì không phân biệt thứ tự nên số cách đổi bằng 4."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Các cách ghép ra tổng 6 nghìn đồng gồm: (5, 1), (2, 2, 2), (2, 2, 1, 1), (2, 1, 1, 1, 1) và sáu xu 1. "
                    "Đếm đủ toàn bộ các tổ hợp này ta thu được 5 cách đổi."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "dp = [0] * (n + 1)\n"
            "dp[0] = 1\n"
            "for menh_gia in [1, 2, 5]:\n"
            "    for tien in range(menh_gia, n + 1):\n"
            "        dp[tien] = dp[tien] + dp[tien - menh_gia]\n"
            "print(dp[n])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5", 1),
            ("6", 1),
            ("1", 1),
            ("10", 1),
            ("2", 2),
            ("4", 2),
            ("25", 2),
            ("100", 2),
            ("500", 2),
            ("1000", 2),
        ],
    },
    # 23. DT033
    {
        "id": "DT033",
        "title": "Tính hệ số tổ hợp trên tam giác Pascal",
        "filename": "TOHOPPASCAL.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi bồi dưỡng đội tuyển Tin học trẻ tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "thầy giáo vẽ lên bảng một tháp số cân đối gọi là tam giác Pascal, trong đó mỗi số bên trong bằng tổng hai số ngay phía trên nó. "
            "Thầy bật mí rằng các con số trên hàng thứ N cho biết chính xác số cách chọn ra K bạn từ một nhóm gồm N bạn để lập đội thi. "
            "Khi N lên tới vài chục, con số trở nên rất lớn nên không thể vẽ tay hết cả tháp số. "
            "Em hãy viết chương trình tính chính xác giá trị tổ hợp đó."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K (1 <= K <= N <= 50). "
            "Hãy tính chính xác hệ số tổ hợp C(N, K) — số cách chọn ra K phần tử khác nhau từ một tập hợp gồm N phần tử phân biệt (không tính thứ tự)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương N và K cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là giá trị chính xác của tổ hợp C(N, K)."
        ),
        "constraints": "1 <= K <= N <= 50.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 15.",
            "Subtest 2 (60%): 1 <= K <= N <= 50.",
        ],
        "examples": [
            {
                "input": "5 2",
                "explanation": (
                    "Trên tam giác Pascal, hàng thứ năm gồm các số 1, 5, 10, 10, 5, 1 tương ứng với K từ 0 đến 5. "
                    "Ở vị trí K = 2 ta đọc được số 10, tức có 10 cách chọn 2 bạn từ 5 bạn."
                ),
            },
            {
                "input": "6 3",
                "explanation": (
                    "Hàng thứ sáu của tam giác Pascal được tạo từ hàng thứ năm gồm các số 1, 6, 15, 20, 15, 6, 1. "
                    "Giá trị tại vị trí K = 3 bằng 10 + 10 = 20, nên kết quả C(6, 3) là 20."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "hang = [1]\n"
            "for bac in range(1, n + 1):\n"
            "    hang_moi = [1]\n"
            "    for j in range(1, bac):\n"
            "        hang_moi.append(hang[j - 1] + hang[j])\n"
            "    hang_moi.append(1)\n"
            "    hang = hang_moi\n"
            "print(hang[k])"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 2", 1),
            ("6 3", 1),
            ("1 1", 1),
            ("10 5", 1),
            ("15 15", 2),
            ("20 1", 2),
            ("25 12", 2),
            ("35 17", 2),
            ("50 49", 2),
            ("50 25", 2),
        ],
    },
    # 24. DT034
    {
        "id": "DT034",
        "title": "Ghép cặp hai hộp thẻ có tổng chia hết cho K",
        "filename": "GHEPCAPCHIAK.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hôm hội thi rung chuông vàng tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, ban tổ chức chuẩn bị hai chiếc hộp lớn đựng thẻ số. "
            "Hộp thứ nhất chứa đầy đủ các thẻ đánh số nguyên liên tiếp từ 1 đến N, còn hộp thứ hai chứa các thẻ đánh số từ 1 đến M. "
            "Một cặp thẻ gồm một thẻ lấy từ hộp thứ nhất và một thẻ lấy từ hộp thứ hai được gọi là cặp ăn ý nếu tổng hai số trên thẻ chia hết cho K. "
            "Vì số lượng thẻ trong mỗi hộp có thể lên đến một tỉ, em hãy viết chương trình tính thật nhanh số cặp ăn ý."
        ),
        "requirement": (
            "Cho ba số nguyên dương N, M và K (2 <= K <= 10^5). "
            "Hãy đếm số cặp số nguyên dương (a, b) thỏa mãn 1 <= a <= N, 1 <= b <= M sao cho tổng (a + b) chia hết cho K."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương N, M và K cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số lượng cặp (a, b) thỏa mãn điều kiện."
        ),
        "constraints": "1 <= N, M <= 10^9; 2 <= K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M <= 500; 2 <= K <= 100.",
            "Subtest 2 (60%): 1 <= N, M <= 10^9; 2 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "4 5 3",
                "explanation": (
                    "Với a trong đoạn 1..4 và b trong đoạn 1..5, ta liệt kê các cặp có tổng chia hết cho 3: "
                    "(1, 2), (1, 5), (2, 1), (2, 4), (3, 3), (4, 2) và (4, 5). "
                    "Đếm tất cả ta có đúng 7 cặp thỏa mãn."
                ),
            },
            {
                "input": "6 4 4",
                "explanation": (
                    "Những cặp (a, b) có a từ 1 đến 6 và b từ 1 đến 4 với tổng chia hết cho 4 là: "
                    "(1, 3), (2, 2), (3, 1), (4, 4), (5, 3) và (6, 2). "
                    "Tổng cộng có 6 cặp ăn ý."
                ),
            },
        ],
        "solution": (
            "n, m, k = map(int, input().split())\n"
            "qn = n // k\n"
            "rn = n % k\n"
            "qm = m // k\n"
            "rm = m % k\n"
            "tong_cap = qn * qm\n"
            "for du in range(1, k):\n"
            "    so_a = qn\n"
            "    if du <= rn:\n"
            "        so_a = so_a + 1\n"
            "    bu = k - du\n"
            "    so_b = qm\n"
            "    if bu <= rm:\n"
            "        so_b = so_b + 1\n"
            "    tong_cap = tong_cap + so_a * so_b\n"
            "print(tong_cap)"
        ),
        "starterCode": (
            "n, m, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4 5 3", 1),
            ("6 4 4", 1),
            ("1 1 2", 1),
            ("1 1 3", 1),
            ("10 10 2", 2),
            ("123 456 7", 2),
            ("1000000 1000000 99991", 2),
            ("1000000000 1000000000 2", 2),
            ("1000000000 999999999 100000", 2),
            ("1000000000 1000000000 100000", 2),
        ],
    },
    # 25. DT035
    {
        "id": "DT035",
        "title": "Đếm xâu ba chữ cái có số chữ A chẵn",
        "filename": "XAUCHANA.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi sinh hoạt ngoại khóa bên bờ sông Hàn, đội tuyển Tin học Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê thiết kế chuỗi đèn tín hiệu gồm N bóng liên tiếp. "
            "Mỗi bóng đèn có thể bật một trong ba chữ cái mã màu là A, B hoặc C. "
            "Để bảng điều khiển tự kiểm tra lỗi truyền tin, người thiết kế quy định số bóng hiển thị chữ A trên toàn dải đèn bắt buộc phải là một số chẵn. "
            "Khi số bóng đèn N rất lớn, em hãy tính số kiểu chuỗi đèn hợp lệ sau khi chia lấy dư cho 1000000007."
        ),
        "requirement": (
            "Cho số nguyên dương N (1 <= N <= 10^9). "
            "Hãy đếm số lượng xâu ký tự độ dài đúng N chỉ gồm ba chữ cái in hoa 'A', 'B', 'C' sao cho số lần xuất hiện của chữ cái 'A' trong xâu là một số chẵn (0, 2, 4, ...). "
            "Vì kết quả có thể rất lớn, hãy in ra phần dư của kết quả khi chia cho 1000000007."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương N."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số xâu hợp lệ chia lấy dư cho 1000000007."
        ),
        "constraints": "1 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 15.",
            "Subtest 2 (60%): 1 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "2",
                "explanation": (
                    "Với độ dài 2, các xâu không chứa chữ A nào gồm BB, BC, CB, CC (4 xâu) và xâu chứa đúng 2 chữ A là AA (1 xâu). "
                    "Bốn xâu còn lại là AB, AC, BA, CA đều có đúng 1 chữ A là số lẻ nên bị loại. "
                    "Tổng cộng có 4 + 1 = 5 xâu hợp lệ."
                ),
            },
            {
                "input": "3",
                "explanation": (
                    "Các xâu độ dài 3 không có chữ A nào gồm 2 * 2 * 2 = 8 xâu chỉ dùng chữ B và C. "
                    "Các xâu có đúng 2 chữ A gồm 3 vị trí cho chữ còn lại và mỗi vị trí có 2 cách chọn B hoặc C, tạo thêm 3 * 2 = 6 xâu. "
                    "Cộng lại ta thu được 8 + 6 = 14 xâu thỏa mãn."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "mod = 1000000007\n"
            "ba_mu_n = pow(3, n, mod)\n"
            "nghich_dao_2 = (mod + 1) // 2\n"
            "ket_qua = ((ba_mu_n + 1) * nghich_dao_2) % mod\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2", 1),
            ("3", 1),
            ("1", 1),
            ("4", 1),
            ("10", 2),
            ("20", 2),
            ("1000", 2),
            ("1000000", 2),
            ("123456789", 2),
            ("1000000000", 2),
        ],
    },
]
