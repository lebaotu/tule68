# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 5 - Phần 2: 25 bài gốc (XK024..XK029, TG024..TG029, DL024..DL029, DT023..DT029).
"""


def _join_nums(vals):
    return " ".join(str(v) for v in vals)


def _gen_upper_code(length, seed=13):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    out = []
    cur = seed
    for _ in range(length):
        cur = (cur * 37 + 19) % len(alphabet)
        out.append(alphabet[cur])
    return "".join(out)


def _gen_mutate_code(base, step=7, seed=11):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    out = list(base)
    cur = seed
    for i in range(0, len(out), step):
        cur = (cur * 29 + 17) % len(alphabet)
        out[i] = alphabet[cur]
    return "".join(out)


def _gen_pal_rearrangeable(half_len, extra_odd=0, seed=19):
    out = []
    cur = seed
    for _ in range(half_len):
        cur = (cur * 41 + 13) % 26
        ch = chr(ord("a") + cur)
        out.append(ch)
        out.append(ch)
    for k in range(extra_odd):
        out.append(chr(ord("a") + ((seed + k * 5) % 26)))
    # Xáo trộn đơn giản mang tính quyết định
    n = len(out)
    for i in range(n):
        j = (i * 17 + seed) % n
        out[i], out[j] = out[j], out[i]
    return "".join(out)


def _gen_lower_str(length, seed=23):
    out = []
    cur = seed
    for _ in range(length):
        cur = (cur * 43 + 7) % 26
        out.append(chr(ord("a") + cur))
    return "".join(out)


def _gen_cipher_with_nums(num_blocks, seed=31):
    letters = "abcdefghiklmnopqrstuvxyz"
    out = []
    cur = seed
    for i in range(num_blocks):
        cur = (cur * 53 + 17) % 1000000
        l_len = (cur % 3) + 1
        for _ in range(l_len):
            cur = (cur * 31 + 11) % len(letters)
            out.append(letters[cur])
        val = (cur * 1009 + i * 37) % 1000000000
        if i % 9 == 0:
            out.append("00" + str(val % 1000))
        else:
            out.append(str(val))
    out.append("dn")
    return "".join(out)


def _gen_arr(n, mod, mul=47, add=23, seed=11, offset=0):
    res = []
    cur = seed
    for _ in range(n):
        cur = (cur * mul + add) % mod
        res.append(cur + offset)
    return _join_nums(res)


def _gen_mex_arr(n, missing_val, seed=17):
    vals = []
    for i in range(1, n + 1):
        if i == missing_val:
            vals.append(n + 50)
        else:
            vals.append(i)
    for i in range(n):
        j = (i * 37 + seed) % n
        vals[i], vals[j] = vals[j], vals[i]
    return f"{n}\n{_join_nums(vals)}"


def _gen_desc_with_ties(n, seed=19):
    res = []
    cur = n * 3
    st = seed
    for _ in range(n):
        st = (st * 29 + 7) % 5
        if st > 1:
            cur = max(0, cur - st)
        res.append(cur)
    return f"{n}\n{_join_nums(res)}"


PROBLEMS = [
    # 1. XK024
    {
        "id": "XK024",
        "title": "Tạo tên viết tắt học sinh",
        "filename": "TENVIETTAT.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Đầu học kỳ hai tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô tổng phụ trách tổ chức giải cờ vua giao lưu giữa các lớp khối bốn và năm. "
            "Do bảng điện tử đặt ở sân trường khá hẹp nên danh sách họ tên đầy đủ của thí sinh thường bị tràn khỏi khung hiển thị. "
            "Ban tổ chức muốn chuyển mỗi họ tên không dấu sang dạng viết tắt gọn gàng để mọi cổ động viên dễ theo dõi từng ván đấu. "
            "Em hãy viết chương trình giúp bạn Bảo Khánh tự động tạo tên viết tắt cho thí sinh."
        ),
        "requirement": (
            "Cho một xâu ký tự là họ và tên tiếng Việt không dấu gồm ít nhất hai từ, chỉ chứa các chữ cái tiếng Anh và khoảng trắng (có thể có nhiều khoảng trắng giữa các từ hoặc ở hai đầu). "
            "Hãy tạo tên viết tắt theo quy tắc: ghép chữ cái đầu tiên (viết in HOA) của tất cả các từ đứng trước từ cuối cùng, theo sau là một dấu chấm (.), "
            "rồi đến toàn bộ từ cuối cùng với chữ cái đầu viết in HOA và các chữ cái còn lại của từ đó viết in thường."
        ),
        "inputDesc": "Một dòng duy nhất chứa họ tên không dấu gồm ít nhất hai từ.",
        "outputDesc": "In ra tên viết tắt đúng theo quy tắc quy định.",
        "constraints": "Độ dài xâu không vượt quá 200 ký tự; số từ trong họ tên từ 2 đến 10 từ.",
        "subtests": [
            "Subtest 1 (40%): Họ tên viết chữ thường sẵn và giữa các từ chỉ có đúng một dấu cách.",
            "Subtest 2 (60%): Họ tên có chữ hoa thường lẫn lộn và có thể có nhiều dấu cách thừa.",
        ],
        "examples": [
            {
                "input": "nguyen van an",
                "explanation": (
                    "Họ tên gồm ba từ là nguyen, van và an nên hai từ đứng trước từ cuối là nguyen và van. "
                    "Lấy chữ cái đầu viết hoa của hai từ này ta được cụm NV, sau đó nối thêm dấu chấm. "
                    "Từ cuối là an được viết hoa chữ cái đầu thành An nên tên viết tắt thu được là NV.An."
                ),
            },
            {
                "input": "  TRAN   thi   MINH   chau  ",
                "explanation": (
                    "Sau khi bỏ các khoảng trắng thừa, họ tên có bốn từ gồm TRAN, thi, MINH và chau. "
                    "Ba từ đứng trước từ cuối có các chữ cái đầu viết hoa lần lượt là T, T và M nên ghép thành TTM. "
                    "Từ cuối cùng chau đổi sang dạng chuẩn là Chau, kết hợp cùng dấu chấm tạo thành TTM.Chau."
                ),
            },
        ],
        "solution": (
            "# Tách các từ trong họ tên rồi ghép chữ đầu viết hoa cùng tên chính\n"
            "tu = input().split()\n"
            "viet_tat = ''\n"
            "for i in range(len(tu) - 1):\n"
            "    viet_tat = viet_tat + tu[i][0].upper()\n"
            "ten_cuoi = tu[-1]\n"
            "ten_chuan = ten_cuoi[0].upper() + ten_cuoi[1:].lower()\n"
            "print(viet_tat + '.' + ten_chuan)"
        ),
        "starterCode": (
            "dong = input()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("nguyen van an", 1),
            ("le binh", 1),
            ("pham thi thu ha", 1),
            ("vo thi y", 1),
            ("  TRAN   thi   MINH   chau  ", 2),
            ("hOaNg   QUOC   vIeT", 2),
            ("NGUYEN   VAN   K", 2),
            ("  doan   ngoc   bao   ngan   anh  ", 2),
            ("bui   duc   thien   an   phuc   long", 2),
            ("   LE    HOANG    NHAT    MINH    KHANG   ", 2),
        ],
    },
    # 2. XK025
    {
        "id": "XK025",
        "title": "Khoảng cách Hamming giữa hai xâu",
        "filename": "HAMMING.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại câu lạc bộ robot Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, hai chiếc xe tự hành cùng nhận bản tin điều khiển gửi từ trạm trung tâm. "
            "Do tín hiệu không dây đôi lúc bị nhiễu nhẹ trên sân trường nên hai chuỗi lưu trong bộ nhớ của hai xe có thể lệch nhau ở vài vị trí. "
            "Thầy phụ trách yêu cầu nhóm học sinh kiểm tra mức độ sai khác giữa hai chuỗi tín hiệu cùng độ dài để đánh giá mạch thu phát. "
            "Em hãy viết chương trình giúp nhóm đếm chính xác số vị trí khác nhau."
        ),
        "requirement": (
            "Cho hai xâu ký tự A và B có cùng độ dài N (không chứa khoảng trắng). "
            "Khoảng cách Hamming giữa A và B được định nghĩa là số lượng vị trí i (từ 0 đến N - 1) sao cho ký tự thứ i của xâu A khác với ký tự thứ i của xâu B. "
            "Hãy tính khoảng cách Hamming giữa hai xâu đã cho."
        ),
        "inputDesc": "Dòng thứ nhất chứa xâu A; dòng thứ hai chứa xâu B có cùng độ dài với A.",
        "outputDesc": "In ra một số nguyên duy nhất là khoảng cách Hamming giữa A và B.",
        "constraints": "1 <= độ dài A = độ dài B <= 10^5; hai xâu chỉ gồm chữ cái tiếng Anh in hoa và chữ số.",
        "subtests": [
            "Subtest 1 (40%): Độ dài mỗi xâu không vượt quá 100 ký tự.",
            "Subtest 2 (60%): Độ dài mỗi xâu lên đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "DANANG\nDALATN",
                "explanation": (
                    "So sánh từng vị trí của hai xâu DANANG và DALATN độ dài 6, các vị trí thứ nhất, thứ hai và thứ tư giống nhau. "
                    "Ba vị trí khác nhau nằm ở vị trí thứ ba (N và L), vị trí thứ năm (N và T) và vị trí thứ sáu (G và N). "
                    "Do đó khoảng cách Hamming giữa hai xâu bằng 3."
                ),
            },
            {
                "input": "TINHOC26\nTICHOC26",
                "explanation": (
                    "Đối chiếu từng ký tự của TINHOC26 với TICHOC26, bảy vị trí đều hoàn toàn trùng khớp. "
                    "Chỉ duy nhất vị trí thứ ba có ký tự N ở xâu đầu khác với ký tự C ở xâu sau. "
                    "Vì vậy số vị trí sai khác giữa hai xâu là 1."
                ),
            },
        ],
        "solution": (
            "# So sánh từng cặp ký tự ở cùng chỉ số của hai xâu\n"
            "a = input().strip()\n"
            "b = input().strip()\n"
            "khac = 0\n"
            "for i in range(len(a)):\n"
            "    if a[i] != b[i]:\n"
            "        khac += 1\n"
            "print(khac)"
        ),
        "starterCode": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("DANANG\nDALATN", 1),
            ("TINHOC26\nTICHOC26", 1),
            ("SONTRA\nSONTRA", 1),
            ("A\nB", 1),
            ("1234567890\n0987654321", 2),
            ("ABCDE12345" * 10 + "\n" + "ABCDE12345" * 10, 2),
            (_gen_upper_code(500, 11) + "\n" + _gen_mutate_code(_gen_upper_code(500, 11), 4, 19), 2),
            (_gen_upper_code(4000, 17) + "\n" + _gen_mutate_code(_gen_upper_code(4000, 17), 3, 23), 2),
            (_gen_upper_code(12000, 29) + "\n" + _gen_mutate_code(_gen_upper_code(12000, 29), 5, 31), 2),
            (_gen_upper_code(20000, 37) + "\n" + _gen_mutate_code(_gen_upper_code(20000, 37), 2, 41), 2),
        ],
    },
    # 3. XK026
    {
        "id": "XK026",
        "title": "Sắp xếp thành xâu đối xứng",
        "filename": "GHEPDOIXUNG.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong ngày hội STEM cuối tuần tại Cung Thiếu nhi Đà Nẵng, khu trò chơi chữ cái thu hút rất đông học sinh tiểu học tham gia. "
            "Mỗi đội được phát một khay gồm nhiều miếng gỗ in chữ cái thường và có quyền đổi chỗ tự do các miếng gỗ trên bàn. "
            "Để ghi điểm thưởng ở vòng thử thách, đội bạn Gia Huy phải xếp hết toàn bộ miếng gỗ thành một hàng đọc xuôi hay ngược đều giống hệt nhau. "
            "Em hãy viết chương trình kiểm tra bộ chữ cái đó có xếp thành công hay không."
        ),
        "requirement": (
            "Cho một xâu S chỉ gồm các chữ cái tiếng Anh in thường (a..z). "
            "Hãy kiểm tra xem ta có thể sắp xếp lại thứ tự các ký tự trong xâu S (sử dụng đúng tất cả các ký tự hiện có, không thêm và không bớt) "
            "để tạo thành một xâu đối xứng hay không."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu S gồm các chữ cái tiếng Anh in thường.",
        "outputDesc": "In ra YES nếu có thể sắp xếp thành xâu đối xứng, ngược lại in ra NO.",
        "constraints": "1 <= độ dài S <= 10^5; S chỉ gồm các chữ cái từ a đến z.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không vượt quá 100 ký tự.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "aabbc",
                "explanation": (
                    "Xâu aabbc có hai chữ a, hai chữ b và một chữ c. "
                    "Ta có thể đổi chỗ các ký tự này để xếp thành xâu abcba đọc từ trái sang phải hay từ phải sang trái đều giống nhau. "
                    "Vì xếp được thành xâu đối xứng nên chương trình in YES."
                ),
            },
            {
                "input": "aabbcd",
                "explanation": (
                    "Trong xâu aabbcd, các chữ a và b đều xuất hiện 2 lần, nhưng cả chữ c lẫn chữ d đều chỉ xuất hiện 1 lần. "
                    "Khi đặt đối xứng hai bên thì tối đa chỉ có một chữ cái lẻ nằm ở chính giữa nên không thể ghép cùng lúc cả c và d. "
                    "Do đó không có cách xếp hợp lệ và kết quả là NO."
                ),
            },
        ],
        "solution": (
            "# Đếm số lần xuất hiện của từng chữ cái thường từ a đến z\n"
            "s = input().strip()\n"
            "dem = [0] * 26\n"
            "for ch in s:\n"
            "    dem[ord(ch) - ord('a')] += 1\n"
            "so_le = 0\n"
            "for c in dem:\n"
            "    if c % 2 == 1:\n"
            "        so_le += 1\n"
            "if so_le <= 1:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("aabbc", 1),
            ("aabbcd", 1),
            ("z", 1),
            ("ab", 1),
            ("danangdanang", 2),
            ("mmyykhh", 2),
            (_gen_pal_rearrangeable(1500, 0, 11), 2),
            (_gen_pal_rearrangeable(2500, 1, 17), 2),
            (_gen_pal_rearrangeable(5000, 2, 23), 2),
            (_gen_pal_rearrangeable(12000, 1, 31), 2),
        ],
    },
    # 4. XK027
    {
        "id": "XK027",
        "title": "Chèn dấu chấm trước phụ âm",
        "filename": "PHUAMCHAM.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Ở câu lạc bộ Tiếng Anh Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, học sinh lớp năm đang thiết kế bộ thẻ mật mã cho trò chơi tìm kho báu. "
            "Mỗi từ khóa tiếng Anh in thường sẽ được biến đổi bằng cách lược bỏ hết nguyên âm rồi đánh dấu chấm nhỏ ngay trước từng phụ âm còn giữ lại. "
            "Khi cả lớp chuẩn bị hàng trăm thẻ từ dài cho buổi sinh hoạt toàn khối, việc chép tay rất dễ nhầm sót. "
            "Em hãy viết chương trình giúp bạn Thảo Vy chuyển đổi các từ khóa."
        ),
        "requirement": (
            "Cho một xâu S chỉ gồm các chữ cái tiếng Anh in thường (a..z). "
            "Hãy xóa bỏ tất cả các chữ cái nguyên âm gồm a, e, i, o, u khỏi xâu S, giữ nguyên thứ tự các phụ âm còn lại và chèn thêm một dấu chấm (.) vào ngay phía trước mỗi phụ âm đó. "
            "Nếu sau khi xóa nguyên âm không còn phụ âm nào thì in ra chữ RONG."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu chữ cái thường S.",
        "outputDesc": "In ra xâu kết quả sau khi biến đổi, hoặc in RONG nếu xâu chỉ toàn nguyên âm.",
        "constraints": "1 <= độ dài S <= 10^5; S chỉ gồm các chữ cái từ a đến z.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không vượt quá 100 ký tự.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "danang",
                "explanation": (
                    "Xâu danang chứa hai nguyên âm là hai chữ a nên khi xóa bỏ còn lại bốn phụ âm theo thứ tự d, n, n, g. "
                    "Đặt thêm dấu chấm vào phía trước mỗi phụ âm này, ta lần lượt có .d, .n, .n và .g. "
                    "Ghép nối liên tiếp lại thu được chuỗi .d.n.n.g."
                ),
            },
            {
                "input": "sontra",
                "explanation": (
                    "Trong từ sontra có hai chữ cái nguyên âm là o và a cần bị loại bỏ. "
                    "Bốn phụ âm giữ lại theo đúng thứ tự ban đầu là s, n, t và r. "
                    "Chèn dấu chấm trước từng phụ âm tạo thành xâu .s.n.t.r."
                ),
            },
        ],
        "solution": (
            "# Lọc bỏ nguyên âm và ghép dấu chấm trước từng phụ âm bằng danh sách\n"
            "s = input().strip()\n"
            "nguyen_am = 'aeiou'\n"
            "ket_qua = []\n"
            "for ch in s:\n"
            "    if ch not in nguyen_am:\n"
            "        ket_qua.append('.')\n"
            "        ket_qua.append(ch)\n"
            "if len(ket_qua) == 0:\n"
            "    print('RONG')\n"
            "else:\n"
            "    print(''.join(ket_qua))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("danang", 1),
            ("sontra", 1),
            ("aeiouuaeio", 1),
            ("b", 1),
            ("e", 2),
            ("haichau", 2),
            ("aeiou" * 200, 2),
            (_gen_lower_str(1000, 13), 2),
            (_gen_lower_str(5000, 29), 2),
            (_gen_lower_str(12000, 41), 2),
        ],
    },
    # 5. XK028
    {
        "id": "XK028",
        "title": "Số phép xóa tạo hai xâu đảo chữ",
        "filename": "XOADAOCHU.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi giao lưu Tin học giữa Trường Tiểu học Huỳnh Ngọc Huệ và Lê Lai ở Đà Nẵng, hai đội chơi được phát hai dải thẻ chữ cái in thường. "
            "Ban giám khảo đưa ra thử thách cân bằng bộ thẻ: hai đội có thể bỏ bớt từng thẻ bất kỳ cho đến khi bộ chữ cái còn lại của hai đội có thể đổi chỗ để trùng khớp hoàn toàn. "
            "Đội nào giữ lại nhiều thẻ nhất, tức bỏ đi ít thẻ nhất, sẽ giành điểm tối đa. "
            "Em hãy viết chương trình tìm số thẻ ít nhất cần xóa bỏ ở hai dải."
        ),
        "requirement": (
            "Cho hai xâu S1 và S2 chỉ gồm các chữ cái tiếng Anh in thường (a..z). "
            "Trong mỗi bước, ta được chọn xóa đi một ký tự bất kỳ ở xâu S1 hoặc ở xâu S2. "
            "Hãy tìm số bước xóa ít nhất để hai xâu còn lại trở thành xâu đảo chữ của nhau (tức là có số lần xuất hiện của mỗi chữ cái hoàn toàn giống nhau; hai xâu rỗng cũng được xem là đảo chữ của nhau)."
        ),
        "inputDesc": "Dòng thứ nhất chứa xâu S1; dòng thứ hai chứa xâu S2.",
        "outputDesc": "In ra một số nguyên duy nhất là số ký tự ít nhất cần xóa bỏ từ cả hai xâu.",
        "constraints": "1 <= độ dài S1, độ dài S2 <= 10^5; cả hai xâu chỉ gồm chữ cái từ a đến z.",
        "subtests": [
            "Subtest 1 (40%): Độ dài mỗi xâu không vượt quá 200 ký tự.",
            "Subtest 2 (60%): Độ dài mỗi xâu lên đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "danang\ndalat",
                "explanation": (
                    "Xâu danang có 1 chữ d, 2 chữ a, 2 chữ n và 1 chữ g; xâu dalat có 1 chữ d, 2 chữ a, 1 chữ l và 1 chữ t. "
                    "Phần chữ cái chung lớn nhất giữ lại được ở mỗi xâu là một chữ d và hai chữ a. "
                    "Ta cần xóa 3 chữ (n, n, g) ở xâu đầu và 2 chữ (l, t) ở xâu sau nên tổng số phép xóa ít nhất bằng 5."
                ),
            },
            {
                "input": "sontra\ntran",
                "explanation": (
                    "Tất cả bốn chữ cái t, r, a, n của xâu thứ hai đều có mặt trong xâu sontra. "
                    "Chỉ cần xóa hai chữ cái s và o ở xâu sontra thì hai xâu còn lại là ntra và tran là đảo chữ của nhau. "
                    "Như vậy số ký tự cần xóa ít nhất là 2."
                ),
            },
        ],
        "solution": (
            "# Đếm tần suất 26 chữ cái ở hai xâu rồi cộng độ chênh lệch tuyệt đối\n"
            "s1 = input().strip()\n"
            "s2 = input().strip()\n"
            "dem1 = [0] * 26\n"
            "dem2 = [0] * 26\n"
            "for ch in s1:\n"
            "    dem1[ord(ch) - ord('a')] += 1\n"
            "for ch in s2:\n"
            "    dem2[ord(ch) - ord('a')] += 1\n"
            "can_xoa = 0\n"
            "for i in range(26):\n"
            "    can_xoa += abs(dem1[i] - dem2[i])\n"
            "print(can_xoa)"
        ),
        "starterCode": (
            "s1 = input().strip()\n"
            "s2 = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("danang\ndalat", 1),
            ("sontra\ntran", 1),
            ("hoian\nhanoi", 1),
            ("abc\nxyz", 1),
            ("a\na", 2),
            ("aaaaabbb\nbbbaaaaa", 2),
            (_gen_lower_str(800, 11) + "\n" + _gen_lower_str(900, 19), 2),
            (_gen_lower_str(5000, 23) + "\n" + _gen_lower_str(4500, 29), 2),
            (_gen_lower_str(12000, 31) + "\n" + _gen_lower_str(12000, 37), 2),
            (_gen_lower_str(20000, 41) + "\n" + _gen_lower_str(18000, 43), 2),
        ],
    },
    # 6. XK029
    {
        "id": "XK029",
        "title": "Tìm số lớn nhất và đếm số chẵn trong mật thư",
        "filename": "TACHSOCHAN.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trong chuyến dã ngoại tìm hiểu lịch sử tại Bảo tàng Đà Nẵng, học sinh khối năm được tham gia trò chơi giải mật thư theo đội. "
            "Mỗi bức mật thư là một chuỗi dài trộn lẫn chữ cái cùng nhiều cụm chữ số tự nhiên nằm rải rác bên trong. "
            "Để mở hộp gợi ý chặng tiếp theo, đội bạn Nhật Minh cần tách mọi số tự nhiên ẩn trong chuỗi, tìm số lớn nhất và đếm xem có bao nhiêu số chẵn xuất hiện. "
            "Em hãy viết chương trình hỗ trợ đội giải mã thật chính xác."
        ),
        "requirement": (
            "Cho một xâu S độ dài không quá 10^5 gồm các chữ cái tiếng Anh in thường và chữ số (đảm bảo xâu có ít nhất một chữ số). "
            "Mỗi dãy chữ số liên tiếp dài nhất tạo thành một số tự nhiên (các chữ số 0 vô nghĩa ở đầu được bỏ qua khi xét giá trị, ví dụ 007 có giá trị là 7, còn 00 có giá trị là 0). "
            "Hãy tìm giá trị của số tự nhiên lớn nhất xuất hiện trong S và đếm số lượng các số tự nhiên là số chẵn tìm được trong S."
        ),
        "inputDesc": "Một dòng duy nhất chứa xâu mật thư S không có khoảng trắng.",
        "outputDesc": "Dòng thứ nhất in số tự nhiên lớn nhất trong S; dòng thứ hai in số lượng số tự nhiên chẵn xuất hiện trong S.",
        "constraints": "1 <= độ dài S <= 10^5; mỗi số tự nhiên trong xâu có không quá 15 chữ số; đảm bảo có ít nhất một số.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu S không vượt quá 200 ký tự.",
            "Subtest 2 (60%): Độ dài xâu S lên đến 10^5 ký tự.",
        ],
        "examples": [
            {
                "input": "dn12a45b8c0",
                "explanation": (
                    "Tách các cụm chữ số liên tiếp trong xâu dn12a45b8c0 ta thu được bốn số tự nhiên là 12, 45, 8 và 0. "
                    "Trong bốn số này, giá trị lớn nhất là 45. "
                    "Ba số chia hết cho 2 gồm 12, 8 và 0 nên dòng thứ hai in 3."
                ),
            },
            {
                "input": "lop5a100va37va204",
                "explanation": (
                    "Xâu lop5a100va37va204 chứa bốn số tự nhiên lần lượt là 5, 100, 37 và 204. "
                    "Số tự nhiên lớn nhất tìm được là 204. "
                    "Có hai số chẵn trong danh sách này là 100 và 204 nên số lượng số chẵn bằng 2."
                ),
            },
        ],
        "solution": (
            "# Duyệt xâu bằng cờ trạng thái để tách từng số tự nhiên liên tiếp\n"
            "s = input().strip()\n"
            "dang_doc = False\n"
            "gia_tri = 0\n"
            "lon_nhat = 0\n"
            "dem_chan = 0\n"
            "for ch in s:\n"
            "    if '0' <= ch <= '9':\n"
            "        gia_tri = gia_tri * 10 + (ord(ch) - ord('0'))\n"
            "        dang_doc = True\n"
            "    else:\n"
            "        if dang_doc:\n"
            "            if gia_tri > lon_nhat:\n"
            "                lon_nhat = gia_tri\n"
            "            if gia_tri % 2 == 0:\n"
            "                dem_chan += 1\n"
            "            gia_tri = 0\n"
            "            dang_doc = False\n"
            "if dang_doc:\n"
            "    if gia_tri > lon_nhat:\n"
            "        lon_nhat = gia_tri\n"
            "    if gia_tri % 2 == 0:\n"
            "        dem_chan += 1\n"
            "print(lon_nhat)\n"
            "print(dem_chan)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("dn12a45b8c0", 1),
            ("lop5a100va37va204", 1),
            ("007abc000xyz99", 1),
            ("987654321", 1),
            ("a0b0c0d", 2),
            ("x1y3z5w7k9", 2),
            ("m1000000000000n2000000000001p500", 2),
            (_gen_cipher_with_nums(200, 17), 2),
            (_gen_cipher_with_nums(1000, 29), 2),
            (_gen_cipher_with_nums(2500, 41), 2),
        ],
    },
    # 7. TG024
    {
        "id": "TG024",
        "title": "Thời gian học thực tế trong ca",
        "filename": "CAHOCTHUC.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Mỗi sáng thứ Bảy, đội tuyển Tin học trẻ của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê lại tập trung ôn luyện tại phòng máy lạnh tầng hai. "
            "Giữa mỗi ca thực hành kéo dài, cô giáo luôn dành đúng 15 phút giải lao để các em đứng dậy vận động mắt và uống nước cho tỉnh táo. "
            "Cuối buổi, cô cần ghi vào sổ theo dõi tổng thời lượng ngồi lập trình thực tế sau khi trừ thời gian nghỉ giữa giờ. "
            "Em hãy viết chương trình giúp lớp trưởng tính nhanh số giờ và số phút học thực tế."
        ),
        "requirement": (
            "Cho thời điểm bắt đầu ca học là h1 giờ m1 phút và thời điểm kết thúc ca học là h2 giờ m2 phút trong cùng một ngày. "
            "Biết rằng tổng thời gian từ lúc bắt đầu đến lúc kết thúc lớn hơn 15 phút và trong ca có đúng 15 phút giải lao. "
            "Hãy tính thời gian học thực tế (không tính 15 phút giải lao) theo đơn vị giờ và phút."
        ),
        "inputDesc": "Dòng thứ nhất chứa hai số nguyên h1 và m1; dòng thứ hai chứa hai số nguyên h2 và m2.",
        "outputDesc": "In ra hai số nguyên trên một dòng cách nhau bởi một dấu cách là số giờ và số phút học thực tế.",
        "constraints": "0 <= h1, h2 <= 23; 0 <= m1, m2 <= 59; tổng thời gian ca học lớn hơn 15 phút.",
        "subtests": [
            "Subtest 1 (40%): Số phút m2 lớn hơn hoặc bằng m1 và m2 - m1 >= 15.",
            "Subtest 2 (60%): Mọi cặp mốc giờ hợp lệ trong ngày thỏa mãn điều kiện bài toán.",
        ],
        "examples": [
            {
                "input": "7 30\n10 0",
                "explanation": (
                    "Khoảng thời gian từ 7 giờ 30 phút đến 10 giờ 0 phút kéo dài đúng 150 phút. "
                    "Trừ đi 15 phút giải lao giữa buổi, thời gian học thực tế còn lại 135 phút. "
                    "Đổi 135 phút sang giờ và phút ta được 2 giờ 15 phút nên in 2 15."
                ),
            },
            {
                "input": "13 45\n16 10",
                "explanation": (
                    "Từ 13 giờ 45 phút đến 16 giờ 10 phút có tổng cộng 145 phút. "
                    "Sau khi trừ 15 phút giải lao, số phút học thực tế bằng 130 phút. "
                    "Đổi 130 phút được 2 giờ 10 phút nên chương trình in ra 2 10."
                ),
            },
        ],
        "solution": (
            "# Quy đổi hai mốc giờ ra phút, trừ 15 phút giải lao rồi đổi lại giờ và phút\n"
            "h1, m1 = map(int, input().split())\n"
            "h2, m2 = map(int, input().split())\n"
            "thuc_te = (h2 * 60 + m2) - (h1 * 60 + m1) - 15\n"
            "gio = thuc_te // 60\n"
            "phut = thuc_te % 60\n"
            "print(gio, phut)"
        ),
        "starterCode": (
            "h1, m1 = map(int, input().split())\n"
            "h2, m2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7 30\n10 0", 1),
            ("8 10\n9 40", 1),
            ("14 0\n16 45", 1),
            ("7 0\n8 35", 1),
            ("13 45\n16 10", 2),
            ("7 0\n7 16", 2),
            ("8 0\n9 15", 2),
            ("9 50\n10 10", 2),
            ("0 0\n23 59", 2),
            ("6 59\n11 14", 2),
        ],
    },
    # 8. TG025
    {
        "id": "TG025",
        "title": "Xác định quý và nửa tháng",
        "filename": "QUYNUATHANG.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Phòng thư viện Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê thường phân loại phiếu mượn sách theo từng quý trong năm để tổng kết phong trào đọc sách toàn trường. "
            "Ngoài việc biết ngày mượn thuộc quý nào, cô thủ thư còn đánh dấu thêm phiếu đó rơi vào nửa đầu tháng hay nửa cuối tháng để tiện xếp lịch kiểm kê kệ sách định kỳ. "
            "Nhóm trực nhật thư viện muốn nhập nhanh tháng và ngày từ sổ ghi chép để máy tự gắn nhãn phân loại. "
            "Em hãy viết chương trình giúp các bạn thực hiện công việc này."
        ),
        "requirement": (
            "Cho hai số nguyên dương M và D lần lượt là tháng và ngày hợp lệ trong năm (1 <= M <= 12). "
            "Quy ước phân quý: tháng 1 đến 3 là QUY 1, tháng 4 đến 6 là QUY 2, tháng 7 đến 9 là QUY 3, tháng 10 đến 12 là QUY 4. "
            "Quy ước nửa tháng: nếu D <= 15 là DAU THANG, nếu D > 15 là CUOI THANG. "
            "Hãy in ra nhãn theo đúng mẫu QUY X - TRANG THAI."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương M và D cách nhau bởi dấu cách (M là tháng, D là ngày).",
        "outputDesc": "In ra chuỗi nhãn gồm quý và trạng thái nửa tháng theo đúng định dạng (ví dụ: QUY 2 - DAU THANG).",
        "constraints": "1 <= M <= 12; D là ngày hợp lệ của tháng M (1 <= D <= 31).",
        "subtests": [
            "Subtest 1 (40%): Tháng M thuộc nửa đầu năm (1 <= M <= 6).",
            "Subtest 2 (60%): Tháng M bất kỳ từ 1 đến 12 và ngày D hợp lệ.",
        ],
        "examples": [
            {
                "input": "5 10",
                "explanation": (
                    "Tháng 5 nằm trong khoảng từ tháng 4 đến tháng 6 nên thuộc QUY 2. "
                    "Ngày 10 nhỏ hơn hoặc bằng 15 nên được xếp vào nhóm DAU THANG. "
                    "Kết hợp hai phần theo đúng quy định ta thu được QUY 2 - DAU THANG."
                ),
            },
            {
                "input": "11 20",
                "explanation": (
                    "Tháng 11 nằm trong khoảng từ tháng 10 đến tháng 12 nên thuộc QUY 4. "
                    "Ngày 20 lớn hơn 15 nên thuộc trạng thái CUOI THANG. "
                    "Chuỗi nhãn đầy đủ cần xuất ra là QUY 4 - CUOI THANG."
                ),
            },
        ],
        "solution": (
            "# Xác định quý từ tháng M và nửa tháng từ ngày D\n"
            "m, d = map(int, input().split())\n"
            "quy = (m - 1) // 3 + 1\n"
            "if d <= 15:\n"
            "    nua = 'DAU THANG'\n"
            "else:\n"
            "    nua = 'CUOI THANG'\n"
            "print('QUY ' + str(quy) + ' - ' + nua)"
        ),
        "starterCode": (
            "m, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 10", 1),
            ("1 1", 1),
            ("3 15", 1),
            ("4 16", 1),
            ("11 20", 2),
            ("6 30", 2),
            ("7 15", 2),
            ("9 16", 2),
            ("10 1", 2),
            ("12 31", 2),
        ],
    },
    # 9. TG026
    {
        "id": "TG026",
        "title": "Đồng hồ điện tử tổng chữ số chia hết 9",
        "filename": "DONGHOCHIA9.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại hành lang khu học mới Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê có treo một chiếc đồng hồ điện tử hiển thị đầy đủ giờ, phút và giây dạng HH:MM:SS. "
            "Trong giờ ra chơi, bạn Minh Quân phát hiện đôi lúc tổng cả sáu chữ số sáng trên màn hình chia hết cho 9 và gọi đó là giây may mắn. "
            "Cả nhóm tò mò muốn biết trong một khoảng thời gian quan sát, đồng hồ sẽ hiển thị bao nhiêu giây may mắn như thế. "
            "Em hãy viết chương trình giúp Minh Quân đếm chính xác."
        ),
        "requirement": (
            "Cho hai mốc thời gian trong cùng một ngày dưới dạng HH:MM:SS là h1 m1 s1 và h2 m2 s2 (mốc thứ hai lớn hơn hoặc bằng mốc thứ nhất, chênh lệch không quá 36000 giây). "
            "Mỗi giây đồng hồ hiển thị đủ 6 chữ số gồm hai chữ số giờ, hai chữ số phút và hai chữ số giây (có chữ số 0 ở đầu nếu nhỏ hơn 10). "
            "Hãy đếm xem trong đoạn từ mốc đầu đến mốc cuối (tính cả hai mốc) có bao nhiêu giây mà tổng 6 chữ số chia hết cho 9."
        ),
        "inputDesc": "Dòng thứ nhất chứa ba số nguyên h1, m1, s1; dòng thứ hai chứa ba số nguyên h2, m2, s2.",
        "outputDesc": "In ra một số nguyên duy nhất là số giây có tổng 6 chữ số chia hết cho 9.",
        "constraints": "0 <= h1, h2 <= 23; 0 <= m1, m2, s1, s2 <= 59; mốc 1 <= mốc 2 và chênh lệch tối đa 36000 giây.",
        "subtests": [
            "Subtest 1 (40%): Khoảng thời gian giữa hai mốc không vượt quá 600 giây.",
            "Subtest 2 (60%): Khoảng thời gian giữa hai mốc lên đến 36000 giây.",
        ],
        "examples": [
            {
                "input": "0 0 0\n0 0 20",
                "explanation": (
                    "Trong 21 giây từ 00:00:00 đến 00:00:20, hai phần giờ và phút đều bằng 00 nên ta chỉ cần xét tổng chữ số của giây. "
                    "Các mốc thỏa tổng 6 chữ số chia hết cho 9 là 00:00:00 (tổng 0), 00:00:09 (tổng 9) và 00:00:18 (tổng 9). "
                    "Tổng cộng có 3 giây thỏa mãn yêu cầu."
                ),
            },
            {
                "input": "8 10 0\n8 10 15",
                "explanation": (
                    "Ở khoảng thời gian từ 08:10:00 đến 08:10:15, tổng bốn chữ số phần giờ và phút luôn bằng 0 + 8 + 1 + 0 = 9. "
                    "Để tổng 6 chữ số chia hết cho 9 thì tổng hai chữ số giây phải chia hết cho 9, tức là 00 và 09. "
                    "Hai mốc 08:10:00 và 08:10:09 thỏa mãn nên kết quả bằng 2."
                ),
            },
        ],
        "solution": (
            "# Đổi hai mốc sang giây rồi duyệt từng giây và cộng 6 chữ số hiển thị\n"
            "h1, m1, s1 = map(int, input().split())\n"
            "h2, m2, s2 = map(int, input().split())\n"
            "bat_dau = h1 * 3600 + m1 * 60 + s1\n"
            "ket_thuc = h2 * 3600 + m2 * 60 + s2\n"
            "dem = 0\n"
            "for t in range(bat_dau, ket_thuc + 1):\n"
            "    h = t // 3600\n"
            "    m = (t % 3600) // 60\n"
            "    s = t % 60\n"
            "    tong_cs = (h // 10) + (h % 10) + (m // 10) + (m % 10) + (s // 10) + (s % 10)\n"
            "    if tong_cs % 9 == 0:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "h1, m1, s1 = map(int, input().split())\n"
            "h2, m2, s2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("0 0 0\n0 0 20", 1),
            ("8 10 0\n8 10 15", 1),
            ("12 34 50\n12 34 50", 1),
            ("7 30 0\n7 39 59", 1),
            ("0 0 1\n0 0 8", 2),
            ("9 0 0\n10 0 0", 2),
            ("11 55 0\n12 15 30", 2),
            ("6 0 0\n11 0 0", 2),
            ("13 59 59\n23 59 59", 2),
            ("8 15 20\n18 15 20", 2),
        ],
    },
    # 10. TG027
    {
        "id": "TG027",
        "title": "Lịch học ngoại khóa buổi sáng",
        "filename": "NGOAIKHOA.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng Chủ Nhật cuối tháng, Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê tổ chức ngày hội kỹ năng sống gồm nhiều chuyên đề ngoại khóa nối tiếp nhau. "
            "Chương trình luôn bắt đầu lúc 7 giờ 30 phút sáng và giữa hai chuyên đề liền nhau các em có khoảng nghỉ ngắn để đổi phòng. "
            "Nhà trường quy định toàn bộ hoạt động buổi sáng không được quá 11 giờ 30 phút để học sinh kịp về ăn trưa cùng gia đình. "
            "Em hãy viết chương trình xác định số chuyên đề tổ chức được và giờ kết thúc."
        ),
        "requirement": (
            "Nhà trường dự kiến tổ chức N buổi ngoại khóa, mỗi buổi kéo dài đúng P phút, bắt đầu từ 7 giờ 30 phút sáng; giữa hai buổi liên tiếp có Q phút nghỉ giải lao. "
            "Nếu một buổi có thời điểm kết thúc vượt quá 11 giờ 30 phút thì dừng lại và không tổ chức buổi đó cùng các buổi sau nữa. "
            "Hãy in ra 3 số nguyên: số buổi tổ chức được tối đa, giờ kết thúc và phút kết thúc của buổi cuối cùng (không tính giờ nghỉ sau buổi cuối)."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số nguyên N, P, Q cách nhau bởi dấu cách.",
        "outputDesc": "In ra 3 số nguyên trên một dòng lần lượt là số buổi tổ chức được, giờ kết thúc và phút kết thúc.",
        "constraints": "1 <= N <= 50; 1 <= P <= 240; 0 <= Q <= 60 (đảm bảo luôn tổ chức được ít nhất 1 buổi).",
        "subtests": [
            "Subtest 1 (40%): Tất cả N buổi dự kiến đều kết thúc trước hoặc đúng 11 giờ 30 phút.",
            "Subtest 2 (60%): Có các trường hợp cần dừng sớm trước khi hết N buổi hoặc chạm đúng mốc 11 giờ 30 phút.",
        ],
        "examples": [
            {
                "input": "4 45 10",
                "explanation": (
                    "Buổi 1 học từ 7:30 đến 8:15, buổi 2 từ 8:25 đến 9:10, buổi 3 từ 9:20 đến 10:05 và buổi 4 từ 10:15 đến 11:00. "
                    "Cả 4 buổi đều xong trước mốc 11 giờ 30 phút. "
                    "Vì vậy số buổi tổ chức được là 4 và kết thúc lúc 11 giờ 0 phút nên in 4 11 0."
                ),
            },
            {
                "input": "6 50 15",
                "explanation": (
                    "Ba buổi đầu lần lượt kết thúc lúc 8:20, 9:25 và 10:30 đều nằm trong khung giờ buổi sáng. "
                    "Nếu học tiếp buổi 4 từ 10:45 thì phải đến 11:35 mới xong, vượt quá 11 giờ 30 phút nên nhà trường dừng lại sau buổi 3. "
                    "Do đó tối đa chỉ tổ chức được 3 buổi và kết thúc lúc 10 giờ 30 phút, in 3 10 30."
                ),
            },
        ],
        "solution": (
            "# Mô phỏng từng buổi học từ mốc 7:30 (450 phút) đến giới hạn 11:30 (690 phút)\n"
            "n, p, q = map(int, input().split())\n"
            "gioi_han = 11 * 60 + 30\n"
            "ket_thuc = 7 * 60 + 30 + p\n"
            "so_buoi = 1\n"
            "for i in range(2, n + 1):\n"
            "    moc_moi = ket_thuc + q + p\n"
            "    if moc_moi <= gioi_han:\n"
            "        ket_thuc = moc_moi\n"
            "        so_buoi += 1\n"
            "    else:\n"
            "        break\n"
            "print(so_buoi, ket_thuc // 60, ket_thuc % 60)"
        ),
        "starterCode": (
            "n, p, q = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4 45 10", 1),
            ("2 30 15", 1),
            ("1 60 10", 1),
            ("5 40 5", 1),
            ("6 50 15", 2),
            ("1 240 30", 2),
            ("10 240 0", 2),
            ("4 60 0", 2),
            ("20 25 10", 2),
            ("50 15 5", 2),
        ],
    },
    # 11. TG028
    {
        "id": "TG028",
        "title": "Đếm số ngày Chủ Nhật trong đợt tập huấn",
        "filename": "DEMCHUNHAT.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đoàn học sinh năng khiếu bơi lội ở phường Sơn Trà lập kế hoạch rèn luyện thể lực liên tiếp nhiều ngày để chuẩn bị cho giải thể thao học đường Đà Nẵng. "
            "Theo quy định bảo vệ sức khỏe, cứ đến ngày Chủ Nhật thì cả đội được nghỉ tập hoàn toàn để phục hồi năng lượng. "
            "Khi biết tổng số ngày tập huấn cùng thứ của ngày đầu tiên, bạn Quốc Bảo muốn tính nhanh có bao nhiêu ngày Chủ Nhật trong suốt kế hoạch dài hạn đó. "
            "Em hãy viết chương trình giúp Quốc Bảo tính toán."
        ),
        "requirement": (
            "Cho một đợt hoạt động kéo dài đúng N ngày liên tiếp được đánh số từ ngày 1 đến ngày N, biết rằng ngày 1 rơi vào thứ S "
            "(S nhận giá trị từ 2 đến 7 tương ứng thứ Hai đến thứ Bảy, còn S = 8 tương ứng Chủ Nhật). "
            "Hãy đếm xem trong N ngày đó có bao nhiêu ngày là Chủ Nhật."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương N và S cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số ngày Chủ Nhật trong đoạn N ngày đã cho.",
        "constraints": "1 <= N <= 10^14; 2 <= S <= 8.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 10^5 < N <= 10^14.",
        ],
        "examples": [
            {
                "input": "15 5",
                "explanation": (
                    "Ngày 1 là thứ Năm nên ngày 2 là thứ Sáu, ngày 3 là thứ Bảy và ngày 4 là Chủ Nhật đầu tiên. "
                    "Trong 15 ngày liên tiếp, các ngày Chủ Nhật lần lượt rơi vào ngày 4 và ngày 11 (ngày 18 vượt quá 15). "
                    "Do đó đợt tập huấn này có đúng 2 ngày Chủ Nhật."
                ),
            },
            {
                "input": "30 8",
                "explanation": (
                    "Vì S bằng 8 nên ngay ngày thứ nhất đã là Chủ Nhật. "
                    "Cứ cách 7 ngày lại gặp thêm một ngày Chủ Nhật nên các ngày Chủ Nhật trong 30 ngày là 1, 8, 15, 22 và 29. "
                    "Tổng cộng có 5 ngày Chủ Nhật."
                ),
            },
        ],
        "solution": (
            "# Tìm chỉ số ngày Chủ Nhật đầu tiên rồi chia chu kỳ 7 ngày trong O(1)\n"
            "n, s = map(int, input().split())\n"
            "cn_dau = 9 - s\n"
            "if n < cn_dau:\n"
            "    print(0)\n"
            "else:\n"
            "    print((n - cn_dau) // 7 + 1)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("15 5", 1),
            ("30 8", 1),
            ("5 2", 1),
            ("7 2", 1),
            ("1 8", 2),
            ("1 7", 2),
            ("1000000 4", 2),
            ("1000000000000 3", 2),
            ("99999999999997 6", 2),
            ("100000000000000 8", 2),
        ],
    },
    # 12. TG029
    {
        "id": "TG029",
        "title": "Nhật ký trạm cảm biến môi trường",
        "filename": "CAMBIENNGAY.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trạm quan trắc gần bãi biển Mỹ Khê ở Đà Nẵng đặt một cảm biến tự động ghi nhiệt độ và độ ẩm phục vụ đề tài khoa học học sinh. "
            "Ngay lúc khởi động tại giây 0, cảm biến ghi bản ghi đầu tiên và sau đó cứ đều đặn mỗi K giây lại ghi thêm một bản ghi mới. "
            "Sau đúng D ngày hoạt động liên tục, nhóm học sinh muốn biết tổng số bản ghi đã lưu cùng số giây dư sau bản ghi cuối cùng. "
            "Em hãy viết chương trình giúp nhóm tính hai thông số này."
        ),
        "requirement": (
            "Biết mỗi ngày có đúng 86400 giây. Một cảm biến hoạt động liên tục trong D ngày (từ giây 0 đến hết giây D * 86400) và ghi nhật ký định kỳ sau mỗi K giây bắt đầu từ giây 0 "
            "(các mốc ghi là 0, K, 2K, ... miễn không vượt quá D * 86400). "
            "Hãy tính tổng số bản ghi được tạo ra (kể cả mốc 0 và mốc cuối nếu trùng đúng thời điểm kết thúc) và số giây dư tính từ bản ghi cuối cùng đến hết ngày thứ D."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương D và K cách nhau bởi dấu cách.",
        "outputDesc": "Dòng thứ nhất in tổng số bản ghi được tạo; dòng thứ hai in số giây dư từ bản ghi cuối cùng đến hết ngày thứ D.",
        "constraints": "1 <= D <= 10^9; 1 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= D <= 1000.",
            "Subtest 2 (60%): 1000 < D <= 10^9.",
        ],
        "examples": [
            {
                "input": "1 5000",
                "explanation": (
                    "Một ngày có tổng cộng 86400 giây nên với chu kỳ 5000 giây, cảm biến ghi ở các mốc 0, 5000, 10000 cho đến 85000. "
                    "Có 86400 chia nguyên cho 5000 bằng 17 khoảng, cộng thêm mốc 0 ban đầu được 18 bản ghi. "
                    "Từ giây 85000 đến hết giây 86400 còn dư 1400 giây."
                ),
            },
            {
                "input": "2 3600",
                "explanation": (
                    "Trong 2 ngày liên tiếp có tất cả 172800 giây, chia hết đúng cho 3600 được 48 khoảng. "
                    "Tính cả bản ghi khởi đầu tại giây 0 và bản ghi đúng lúc kết thúc giây 172800 thì tổng số bản ghi là 49. "
                    "Vì bản ghi cuối trùng khít thời điểm kết thúc ngày thứ 2 nên số giây dư bằng 0."
                ),
            },
        ],
        "solution": (
            "# Đổi D ngày ra tổng giây rồi dùng phép chia nguyên và chia dư trong O(1)\n"
            "d, k = map(int, input().split())\n"
            "tong_giay = d * 86400\n"
            "ban_ghi = tong_giay // k + 1\n"
            "giay_du = tong_giay % k\n"
            "print(ban_ghi)\n"
            "print(giay_du)"
        ),
        "starterCode": (
            "d, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 5000", 1),
            ("2 3600", 1),
            ("1 86400", 1),
            ("3 100000", 1),
            ("1 1", 2),
            ("365 777", 2),
            ("100000 99991", 2),
            ("10000000 1000000", 2),
            ("987654321 123457", 2),
            ("1000000000 999983", 2),
        ],
    },
    # 13. DL024
    {
        "id": "DL024",
        "title": "Cặp phần tử liền kề cùng chẵn lẻ",
        "filename": "LIENKECHANLE.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi đồng diễn thể dục giữa giờ tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, học sinh xếp một hàng dài và mỗi em đeo thẻ số báo danh trên áo. "
            "Thầy thể dục muốn xem mức độ xen kẽ giữa số chẵn và số lẻ dọc hàng đứng để sắp xếp đội hình cho đều mắt. "
            "Mỗi lần có hai bạn đứng sát cạnh nhau mà số áo cùng chẵn hoặc cùng lẻ thì tính là một cặp liền kề cùng chẵn lẻ. "
            "Em hãy viết chương trình giúp thầy đếm nhanh số cặp đó."
        ),
        "requirement": (
            "Cho một dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Hãy đếm số lượng chỉ số i (từ 1 đến N - 1) sao cho hai phần tử đứng liền kề nhau là a_i và a_{i+1} có cùng tính chẵn lẻ (tức là cả hai đều chẵn hoặc cả hai đều lẻ)."
        ),
        "inputDesc": "Dòng thứ nhất chứa số nguyên dương N; dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số cặp phần tử liền kề cùng tính chẵn lẻ.",
        "constraints": "2 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1000.",
            "Subtest 2 (60%): 1000 < N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6\n2 4 7 9 11 8",
                "explanation": (
                    "Xét năm cặp liền kề trong dãy 2, 4, 7, 9, 11, 8 gồm (2, 4), (4, 7), (7, 9), (9, 11) và (11, 8). "
                    "Cặp (2, 4) cùng là số chẵn, còn hai cặp (7, 9) và (9, 11) cùng là số lẻ. "
                    "Do đó có tất cả 3 cặp phần tử liền kề cùng tính chẵn lẻ."
                ),
            },
            {
                "input": "5\n1 3 4 6 5",
                "explanation": (
                    "Trong dãy gồm năm số 1, 3, 4, 6, 5, cặp liền kề đầu tiên (1, 3) đều là số lẻ và cặp thứ ba (4, 6) đều là số chẵn. "
                    "Hai cặp còn lại là (3, 4) và (6, 5) gồm một số chẵn và một số lẻ nên không được tính. "
                    "Tổng số cặp thỏa mãn là 2."
                ),
            },
        ],
        "solution": (
            "# Duyệt từng cặp phần tử liên tiếp và so sánh số dư khi chia cho 2\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = 0\n"
            "for i in range(n - 1):\n"
            "    if a[i] % 2 == a[i + 1] % 2:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6\n2 4 7 9 11 8", 1),
            ("5\n1 3 4 6 5", 1),
            ("4\n1 2 3 4", 1),
            ("2\n0 1000000000", 1),
            ("5\n7 7 7 7 7", 2),
            ("6\n0 2 4 6 8 10", 2),
            ("1000\n" + _gen_arr(1000, 100, 31, 13, 5), 2),
            ("5000\n" + _gen_arr(5000, 10000, 37, 17, 11), 2),
            ("12000\n" + _gen_arr(12000, 100000, 41, 19, 23), 2),
            ("20000\n" + _gen_arr(20000, 1000000, 43, 29, 31), 2),
        ],
    },
    # 14. DL025
    {
        "id": "DL025",
        "title": "Dãy tổng tiền tố tích lũy",
        "filename": "TONGTIENTO.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Hưởng ứng phong trào Kế hoạch nhỏ thu gom giấy vụn tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, chi đội lớp 5B lập bảng ghi số ki-lô-gam giấy nộp vào mỗi ngày học. "
            "Để mọi thành viên nhìn vào bảng là biết ngay tổng lượng giấy lớp đã gom được tính từ ngày đầu tiên cho đến từng ngày, bạn lớp trưởng cần tạo thêm một dòng số liệu cộng dồn. "
            "Khi đợt phát động kéo dài nhiều tuần lễ, việc cộng nhẩm từng cột dễ gây sai sót. "
            "Em hãy viết chương trình giúp bạn ấy tính nhanh dãy tổng tích lũy đó."
        ),
        "requirement": (
            "Cho một dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Dãy tổng tiền tố (tổng tích lũy) gồm N số S_1, S_2, ..., S_N trong đó S_k = a_1 + a_2 + ... + a_k với mọi k từ 1 đến N. "
            "Hãy tính và in ra toàn bộ N phần tử của dãy tổng tiền tố trên một dòng."
        ),
        "inputDesc": "Dòng thứ nhất chứa số nguyên dương N; dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách.",
        "outputDesc": "In ra N số nguyên của dãy tổng tiền tố trên một dòng, cách nhau bởi một dấu cách.",
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000.",
            "Subtest 2 (60%): 1000 < N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n3 1 4 2 5",
                "explanation": (
                    "Bắt đầu từ phần tử đầu tiên là 3, cộng tiếp 1 được 4 và cộng tiếp 4 được 8. "
                    "Cộng lần lượt hai số cuối 2 và 5 ta thu được 10 và 15. "
                    "Vậy dãy tổng tiền tố gồm năm số là 3 4 8 10 15."
                ),
            },
            {
                "input": "4\n10 0 5 15",
                "explanation": (
                    "Tổng tích lũy tại vị trí thứ nhất bằng 10, sang vị trí thứ hai cộng thêm 0 nên vẫn giữ nguyên là 10. "
                    "Tiếp tục cộng 5 được 15 và cộng 15 ở cuối dãy đạt 30. "
                    "Dãy kết quả đầy đủ là 10 10 15 30."
                ),
            },
        ],
        "solution": (
            "# Cộng dồn từng phần tử từ trái sang phải để tạo dãy tổng tiền tố\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = 0\n"
            "kq = []\n"
            "for x in a:\n"
            "    tong += x\n"
            "    kq.append(str(tong))\n"
            "print(' '.join(kq))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n3 1 4 2 5", 1),
            ("4\n10 0 5 15", 1),
            ("1\n42", 1),
            ("5\n0 0 0 0 0", 1),
            ("3\n1000000000 1000000000 1000000000", 2),
            ("10\n" + _gen_arr(10, 50, 29, 11, 7), 2),
            ("500\n" + _gen_arr(500, 1000, 31, 13, 9), 2),
            ("2000\n" + _gen_arr(2000, 5000, 37, 17, 13), 2),
            ("5000\n" + _gen_arr(5000, 10000, 41, 19, 17), 2),
            ("8000\n" + _gen_arr(8000, 50000, 43, 23, 19), 2),
        ],
    },
    # 15. DL026
    {
        "id": "DL026",
        "title": "Hai phần tử có tích lớn nhất",
        "filename": "TICHLONNHAT.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Tại hội chợ khoa học cuối năm của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, gian hàng trò chơi toán học bày ra một dãy dài các thẻ điểm số tự nhiên. "
            "Mỗi người chơi được quyền chọn lấy hai thẻ ở hai vị trí khác nhau trên bàn sao cho tích hai số ghi trên hai thẻ đạt giá trị lớn nhất có thể để đổi lấy phần quà đặc biệt. "
            "Lưu ý rằng trên bàn có thể có nhiều thẻ ghi cùng một con số giống nhau. "
            "Em hãy viết chương trình giúp bạn Hải Đăng tìm nhanh hai con số cần chọn."
        ),
        "requirement": (
            "Cho một dãy gồm N số tự nhiên a_1, a_2, ..., a_N (N >= 2). "
            "Hãy tìm hai phần tử ở hai vị trí khác nhau i != j sao cho tích a_i * a_j đạt giá trị lớn nhất, "
            "rồi in ra hai số đó theo thứ tự không giảm (số nhỏ hơn hoặc bằng đứng trước, số lớn hơn hoặc bằng đứng sau)."
        ),
        "inputDesc": "Dòng thứ nhất chứa số nguyên dương N; dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên trên một dòng theo thứ tự không giảm là hai phần tử tạo tích lớn nhất.",
        "constraints": "2 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1000.",
            "Subtest 2 (60%): 1000 < N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n4 9 2 7 5",
                "explanation": (
                    "Trong năm số tự nhiên 4, 9, 2, 7 và 5, hai phần tử lớn nhất ở hai vị trí khác nhau là 9 và 7. "
                    "Tích của chúng bằng 63, lớn hơn tích của mọi cặp số khác trong dãy. "
                    "Xếp hai số này theo thứ tự không giảm ta in ra 7 9."
                ),
            },
            {
                "input": "4\n8 3 8 6",
                "explanation": (
                    "Dãy số có hai số 8 nằm ở vị trí thứ nhất và vị trí thứ ba nên hoàn toàn hợp lệ để chọn cùng nhau. "
                    "Tích hai số này bằng 64, vượt trội so với mọi cặp số còn lại. "
                    "In hai số đã chọn theo thứ tự không giảm cho kết quả 8 8."
                ),
            },
        ],
        "solution": (
            "# Tìm vị trí phần tử lớn nhất trước, sau đó tìm phần tử lớn nhất trong phần còn lại\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "vi_tri = 0\n"
            "for i in range(1, n):\n"
            "    if a[i] > a[vi_tri]:\n"
            "        vi_tri = i\n"
            "lon_nhat = a[vi_tri]\n"
            "lon_nhi = -1\n"
            "for i in range(n):\n"
            "    if i != vi_tri and a[i] > lon_nhi:\n"
            "        lon_nhi = a[i]\n"
            "print(lon_nhi, lon_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n4 9 2 7 5", 1),
            ("4\n8 3 8 6", 1),
            ("2\n15 4", 1),
            ("3\n0 0 0", 1),
            ("5\n0 1000000000 0 999999999 0", 2),
            ("6\n10 10 10 10 10 10", 2),
            ("1000\n" + _gen_arr(1000, 10000, 31, 13, 5), 2),
            ("5000\n" + _gen_arr(5000, 100000, 37, 17, 11), 2),
            ("12000\n" + _gen_arr(12000, 1000000, 41, 19, 23), 2),
            ("20000\n" + _gen_arr(20000, 1000000000, 43, 29, 31), 2),
        ],
    },
    # 16. DL027
    {
        "id": "DL027",
        "title": "Đếm phần tử vượt trội bên phải",
        "filename": "VUOTTROI.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đứng trên ban công Trường Tiểu học Huỳnh Ngọc Huệ nhìn ra cầu Rồng, bạn Gia Bảo thích thú quan sát dãy tòa nhà cao tầng nối tiếp dọc bờ sông Hàn. "
            "Từ phía biển nhìn vào thành phố, một tòa nhà gọi là vượt trội nếu nó cao hơn hẳn mọi tòa nhà đứng phía bên phải nó. "
            "Khi có danh sách chiều cao nhiều tòa nhà mẫu trong bài thực hành địa lý, nhóm bạn muốn đếm nhanh số tòa nhà vượt trội. "
            "Em hãy viết chương trình giúp Gia Bảo giải bài toán này."
        ),
        "requirement": (
            "Cho một dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Một phần tử a_i được gọi là vượt trội nếu nó lớn hơn hẳn (>) mọi phần tử đứng ở phía bên phải nó, tức là a_i > a_j với mọi j > i "
            "(phần tử cuối cùng a_N không có phần tử nào đứng bên phải nên luôn được tính là vượt trội). "
            "Hãy đếm số lượng phần tử vượt trội trong dãy."
        ),
        "inputDesc": "Dòng thứ nhất chứa số nguyên dương N; dòng thứ hai chứa N số tự nhiên cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số lượng phần tử vượt trội trong dãy.",
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000.",
            "Subtest 2 (60%): 1000 < N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6\n16 17 4 3 5 2",
                "explanation": (
                    "Xét dãy 16, 17, 4, 3, 5, 2 từ phải sang trái: số 2 ở cuối luôn là phần tử vượt trội. "
                    "Tiếp theo số 5 lớn hơn 2 và số 17 lớn hơn toàn bộ các số bên phải nó gồm 4, 3, 5, 2; các số 3, 4 và 16 đều không lớn hơn số lớn nhất bên phải chúng. "
                    "Vậy có đúng 3 phần tử vượt trội là 17, 5 và 2."
                ),
            },
            {
                "input": "5\n9 7 7 4 1",
                "explanation": (
                    "Trong dãy 9, 7, 7, 4, 1, các số 1, 4, số 7 ở vị trí thứ ba và số 9 đều lớn hơn hẳn mọi số nằm phía sau chúng. "
                    "Riêng số 7 ở vị trí thứ hai chỉ bằng chứ không lớn hơn hẳn số 7 đứng ngay sau nó nên không được tính. "
                    "Tổng cộng có 4 phần tử vượt trội."
                ),
            },
        ],
        "solution": (
            "# Duyệt ngược từ cuối dãy về đầu dãy và cập nhật giá trị lớn nhất bên phải\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "max_phai = -1\n"
            "dem = 0\n"
            "for i in range(n - 1, -1, -1):\n"
            "    if a[i] > max_phai:\n"
            "        dem += 1\n"
            "        max_phai = a[i]\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6\n16 17 4 3 5 2", 1),
            ("5\n9 7 7 4 1", 1),
            ("1\n0", 1),
            ("5\n1 2 3 4 5", 1),
            ("6\n5 5 5 5 5 5", 2),
            ("5\n100 80 60 40 20", 2),
            ("1000\n" + _gen_arr(1000, 5000, 31, 13, 5), 2),
            (_gen_desc_with_ties(4000, 17), 2),
            ("12000\n" + _gen_arr(12000, 100000, 41, 19, 23), 2),
            ("20000\n" + _gen_arr(20000, 1000000, 43, 29, 31), 2),
        ],
    },
    # 17. DL028
    {
        "id": "DL028",
        "title": "Số nguyên dương nhỏ nhất bị thiếu",
        "filename": "SONHONHATTHIEU.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Thư viện Thiếu nhi phường Ngũ Hành Sơn vừa tiếp nhận một thùng sách truyện mới và mỗi cuốn cần được dán mã số nguyên dương bắt đầu từ 1, 2, 3 tăng dần. "
            "Khi kiểm tra lại danh sách mã số đã dán trên kệ, bạn Khánh Linh phát hiện có vài mã bị trùng lặp hoặc nhảy vọt lên số rất lớn khiến một số mã nhỏ bị bỏ trống. "
            "Cô thủ thư muốn cấp cho cuốn truyện tiếp theo mã số nguyên dương nhỏ nhất chưa từng xuất hiện trên kệ. "
            "Em hãy viết chương trình giúp Khánh Linh tìm nhanh mã số đó."
        ),
        "requirement": (
            "Cho một dãy gồm N số nguyên dương a_1, a_2, ..., a_N (các phần tử có thể trùng nhau và giá trị có thể lên đến 10^9). "
            "Hãy tìm số nguyên dương nhỏ nhất (lớn hơn hoặc bằng 1) không xuất hiện trong dãy đã cho."
        ),
        "inputDesc": "Dòng thứ nhất chứa số nguyên dương N; dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên dương duy nhất là số nhỏ nhất chưa xuất hiện trong dãy.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000 và a_i <= 1000.",
            "Subtest 2 (60%): 1000 < N <= 10^5 và a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5\n3 1 4 1 6",
                "explanation": (
                    "Kiểm tra lần lượt các số nguyên dương từ 1 trở đi trong dãy 3, 1, 4, 1, 6. "
                    "Số 1 có xuất hiện (thậm chí xuất hiện hai lần), nhưng số 2 hoàn toàn vắng mặt trong dãy. "
                    "Do đó số nguyên dương nhỏ nhất bị thiếu là 2."
                ),
            },
            {
                "input": "4\n4 2 1 3",
                "explanation": (
                    "Dãy số gồm bốn phần tử 4, 2, 1 và 3 đã chứa đầy đủ tất cả các số nguyên dương từ 1 đến 4. "
                    "Số nguyên dương tiếp theo là 5 không có trong dãy này. "
                    "Vì vậy kết quả cần tìm bằng 5."
                ),
            },
        ],
        "solution": (
            "# Chỉ cần đánh dấu các giá trị nằm trong đoạn từ 1 đến N + 1\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "co = [0] * (n + 2)\n"
            "for x in a:\n"
            "    if 1 <= x <= n + 1:\n"
            "        co[x] = 1\n"
            "thieu = n + 1\n"
            "for v in range(1, n + 2):\n"
            "    if co[v] == 0:\n"
            "        thieu = v\n"
            "        break\n"
            "print(thieu)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n3 1 4 1 6", 1),
            ("4\n4 2 1 3", 1),
            ("3\n2 3 4", 1),
            ("1\n1", 1),
            ("1\n1000000000", 2),
            ("5\n100 200 300 400 500", 2),
            (_gen_mex_arr(1000, 777, 13), 2),
            (_gen_mex_arr(4000, 4001, 19), 2),
            (_gen_mex_arr(10000, 6543, 29), 2),
            (_gen_mex_arr(18000, 17999, 37), 2),
        ],
    },
    # 18. DL029
    {
        "id": "DL029",
        "title": "Giao của hai tập mã số học sinh",
        "filename": "GIAOHAIDAY.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê vừa tổng hợp hai danh sách mã số học sinh đăng ký câu lạc bộ Tin học sáng tạo và Mỹ thuật ứng dụng. "
            "Do vài em nộp phiếu nhiều lần nên mỗi danh sách có thể xuất hiện các mã số bị ghi lặp lại. "
            "Nhà trường cần biết có bao nhiêu mã số phân biệt góp mặt ở cả hai câu lạc bộ và tổng các mã số chung đó để lập bảng đối chiếu. "
            "Em hãy viết chương trình giúp ban phụ trách tính hai giá trị này."
        ),
        "requirement": (
            "Cho hai dãy số nguyên dương A gồm N phần tử và B gồm M phần tử (mỗi dãy có thể chứa các giá trị trùng lặp). "
            "Gọi tập giao của A và B là tập hợp các giá trị phân biệt cùng xuất hiện trong cả hai dãy. "
            "Hãy in ra số lượng phần tử của tập giao đó ở dòng thứ nhất và tổng các phần tử phân biệt thuộc tập giao ở dòng thứ hai (nếu không có phần tử chung thì in 0 ở cả hai dòng)."
        ),
        "inputDesc": "Dòng thứ nhất chứa N và M; dòng thứ hai chứa N số của dãy A; dòng thứ ba chứa M số của dãy B.",
        "outputDesc": "Dòng thứ nhất in số lượng giá trị phân biệt chung; dòng thứ hai in tổng các giá trị phân biệt chung đó.",
        "constraints": "1 <= N, M <= 10^5; 1 <= A_i, B_j <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M <= 1000.",
            "Subtest 2 (60%): 1000 < N, M <= 10^5.",
        ],
        "examples": [
            {
                "input": "5 6\n2 5 2 8 3\n8 3 9 3 1 8",
                "explanation": (
                    "Dãy A chứa các giá trị phân biệt là 2, 3, 5, 8 còn dãy B chứa các giá trị 1, 3, 8, 9. "
                    "Hai giá trị cùng xuất hiện ở cả hai dãy là 3 và 8 (mỗi giá trị chung chỉ tính đúng một lần). "
                    "Do đó số lượng phần tử chung là 2 và tổng của chúng bằng 3 + 8 = 11."
                ),
            },
            {
                "input": "4 5\n10 20 30 40\n20 10 25 40 20",
                "explanation": (
                    "Đối chiếu hai danh sách, ba mã số xuất hiện đồng thời trong cả A và B là 10, 20 và 40. "
                    "Dù mã 20 lặp hai lần ở dãy B nhưng tập giao chỉ tính một lần nên số lượng giá trị chung bằng 3. "
                    "Tổng ba giá trị này là 10 + 20 + 40 = 70."
                ),
            },
        ],
        "solution": (
            "# Chuyển hai dãy thành tập hợp set rồi lấy phép giao trong O(N + M)\n"
            "n, m = map(int, input().split())\n"
            "tap_a = set(map(int, input().split()))\n"
            "tap_b = set(map(int, input().split()))\n"
            "giao = tap_a & tap_b\n"
            "print(len(giao))\n"
            "print(sum(giao))"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 6\n2 5 2 8 3\n8 3 9 3 1 8", 1),
            ("4 5\n10 20 30 40\n20 10 25 40 20", 1),
            ("3 3\n1 2 3\n4 5 6", 1),
            ("1 1\n99\n99", 1),
            ("4 4\n1000000000 500000000 1000000000 7\n7 1000000000 9 500000000", 2),
            ("5 3\n5 5 5 5 5\n5 5 5", 2),
            ("1000 1000\n" + _gen_arr(1000, 1200, 31, 13, 5, 1) + "\n" + _gen_arr(1000, 1200, 37, 17, 11, 1), 2),
            ("4000 4000\n" + _gen_arr(4000, 5000, 41, 19, 17, 1) + "\n" + _gen_arr(4000, 5000, 43, 23, 29, 1), 2),
            ("8000 7000\n" + _gen_arr(8000, 10000, 47, 29, 31, 1) + "\n" + _gen_arr(7000, 10000, 53, 31, 37, 1), 2),
            ("12000 12000\n" + _gen_arr(12000, 15000, 59, 37, 41, 1) + "\n" + _gen_arr(12000, 15000, 61, 41, 43, 1), 2),
        ],
    },
    # 19. DT023
    {
        "id": "DT023",
        "title": "Đếm cặp số có tổng là số nguyên tố",
        "filename": "CAPTONGNT.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt câu lạc bộ Toán tuổi thơ tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo chuẩn bị hai hộp thẻ bài màu xanh và vàng. "
            "Hộp xanh đựng các thẻ đánh số từ 1 đến A, còn hộp vàng đựng các thẻ đánh số từ 1 đến B. "
            "Mỗi lượt, học sinh rút một thẻ xanh và một thẻ vàng; cặp thẻ thắng cuộc nếu tổng hai số là một số nguyên tố. "
            "Em hãy viết chương trình giúp bạn Anh Thư đếm số cách rút cặp thẻ thắng."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B. "
            "Hãy đếm số lượng cặp số nguyên dương có thứ tự (x, y) thỏa mãn 1 <= x <= A, 1 <= y <= B và tổng x + y là một số nguyên tố "
            "(số nguyên tố là số tự nhiên lớn hơn 1 chỉ chia hết cho 1 và chính nó)."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số cặp (x, y) có tổng là số nguyên tố.",
        "constraints": "1 <= A, B <= 500.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 50.",
            "Subtest 2 (60%): 50 < A, B <= 500.",
        ],
        "examples": [
            {
                "input": "3 3",
                "explanation": (
                    "Với x từ 1 đến 3 và y từ 1 đến 3, các cặp cho tổng là số nguyên tố gồm (1, 1) có tổng 2, (1, 2) và (2, 1) có tổng 3. "
                    "Ngoài ra còn có hai cặp (2, 3) và (3, 2) cùng cho tổng bằng 5. "
                    "Đếm tất cả lại ta được đúng 5 cặp thỏa mãn."
                ),
            },
            {
                "input": "4 3",
                "explanation": (
                    "Xét mọi cặp (x, y) với x từ 1 đến 4 và y từ 1 đến 3, ta tìm được (1, 1) tổng 2 và hai cặp (1, 2), (2, 1) tổng 3. "
                    "Các cặp cho tổng 5 là (2, 3), (3, 2), (4, 1) và cặp cho tổng 7 là (4, 3). "
                    "Tổng cộng có 1 + 2 + 3 + 1 = 7 cặp thỏa yêu cầu."
                ),
            },
        ],
        "solution": (
            "# Sàng số nguyên tố đến A + B rồi đếm số cặp có tổng là số nguyên tố\n"
            "a, b = map(int, input().split())\n"
            "gioi_han = a + b\n"
            "la_nt = [True] * (gioi_han + 1)\n"
            "la_nt[0] = False\n"
            "if gioi_han >= 1:\n"
            "    la_nt[1] = False\n"
            "i = 2\n"
            "while i * i <= gioi_han:\n"
            "    if la_nt[i]:\n"
            "        for j in range(i * i, gioi_han + 1, i):\n"
            "            la_nt[j] = False\n"
            "    i += 1\n"
            "dem = 0\n"
            "for x in range(1, a + 1):\n"
            "    for y in range(1, b + 1):\n"
            "        if la_nt[x + y]:\n"
            "            dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 3", 1),
            ("4 3", 1),
            ("1 1", 1),
            ("10 15", 1),
            ("50 50", 2),
            ("100 75", 2),
            ("1 500", 2),
            ("250 300", 2),
            ("400 450", 2),
            ("500 500", 2),
        ],
    },
    # 20. DT024
    {
        "id": "DT024",
        "title": "Số chẵn có tổng chữ số chia hết cho K",
        "filename": "SOCHANTONGK.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhân dịp tổ chức giải chạy bộ học sinh quanh công viên 29 tháng 3 ở Đà Nẵng, ban tổ chức in bộ số báo danh liên tiếp từ 1 đến N. "
            "Thầy trưởng ban muốn chọn riêng những số báo danh đặc biệt cho nhóm vận động viên dẫn đường: số đó phải tận cùng bằng chữ số chẵn và có tổng các chữ số chia hết cho một số K cho trước. "
            "Để biết chính xác cần chuẩn bị bao nhiêu chiếc áo riêng cho nhóm này, cô giáo nhờ cả lớp viết chương trình đếm nhanh. "
            "Em hãy giúp cô hoàn thành phép đếm."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. "
            "Hãy đếm có bao nhiêu số tự nhiên x nằm trong đoạn từ 1 đến N đồng thời thỏa mãn hai điều kiện: "
            "chữ số tận cùng của x là chữ số chẵn (0, 2, 4, 6 hoặc 8) và tổng tất cả các chữ số của x chia hết cho K."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số lượng số tự nhiên thỏa mãn cả hai điều kiện.",
        "constraints": "1 <= N <= 10^5; 1 <= K <= 45.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000.",
            "Subtest 2 (60%): 1000 < N <= 10^5.",
        ],
        "examples": [
            {
                "input": "20 3",
                "explanation": (
                    "Trong các số chẵn từ 1 đến 20 gồm 2, 4, 6, 8, 10, 12, 14, 16, 18 và 20, ta tính tổng chữ số của từng số. "
                    "Có ba số sở hữu tổng chữ số chia hết cho 3 là 6 (tổng 6), 12 (tổng 3) và 18 (tổng 9). "
                    "Vì vậy số lượng số thỏa mãn bằng 3."
                ),
            },
            {
                "input": "30 4",
                "explanation": (
                    "Xét tất cả các số chẵn không vượt quá 30, ta lọc ra những số có tổng chữ số chia hết cho 4. "
                    "Các số đạt yêu cầu gồm 4 (tổng 4), 8 (tổng 8), 22 (tổng 4) và 26 (tổng 8). "
                    "Tổng cộng có đúng 4 số thỏa mãn bài toán."
                ),
            },
        ],
        "solution": (
            "# Chỉ duyệt các số chẵn từ 2 đến N với bước nhảy 2 và tính tổng chữ số\n"
            "n, k = map(int, input().split())\n"
            "dem = 0\n"
            "for x in range(2, n + 1, 2):\n"
            "    tam = x\n"
            "    tong_cs = 0\n"
            "    while tam > 0:\n"
            "        tong_cs += tam % 10\n"
            "        tam //= 10\n"
            "    if tong_cs % k == 0:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("20 3", 1),
            ("30 4", 1),
            ("1 1", 1),
            ("100 9", 1),
            ("500 7", 2),
            ("999 45", 2),
            ("10000 1", 2),
            ("25000 11", 2),
            ("65432 13", 2),
            ("100000 9", 2),
        ],
    },
    # 21. DT025
    {
        "id": "DT025",
        "title": "Chọn nhóm ba học sinh đủ cả nam và nữ",
        "filename": "NHOMBANAMNU.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho hội thi Rung chuông vàng cấp thành phố tại Đà Nẵng, đội tuyển mở rộng của phường Cẩm Lệ có N bạn nam và M bạn nữ cùng tham gia luyện tập. "
            "Thầy phụ trách muốn chọn ra một nhóm đại diện gồm đúng 3 học sinh lên sân khấu giao lưu khởi động. "
            "Để đội hình giao lưu luôn sôi nổi và cân đối, thầy quy định nhóm 3 bạn được chọn phải có ít nhất một bạn nam và ít nhất một bạn nữ. "
            "Em hãy viết chương trình đếm tất cả số cách chọn nhóm hợp lệ."
        ),
        "requirement": (
            "Cho N học sinh nam phân biệt và M học sinh nữ phân biệt. "
            "Hãy đếm số cách chọn ra một nhóm không phân biệt thứ tự gồm đúng 3 học sinh từ tổng số N + M học sinh sao cho trong nhóm có ít nhất 1 bạn nam và ít nhất 1 bạn nữ."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương N và M cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số cách chọn nhóm 3 học sinh thỏa mãn yêu cầu.",
        "constraints": "1 <= N, M <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M <= 50.",
            "Subtest 2 (60%): 50 < N, M <= 10^4.",
        ],
        "examples": [
            {
                "input": "2 2",
                "explanation": (
                    "Với 2 bạn nam và 2 bạn nữ, tổng số học sinh là 4 nên có 4 cách chọn bất kỳ nhóm 3 bạn. "
                    "Do chỉ có 2 nam và 2 nữ nên không thể nào chọn ra nhóm 3 bạn toàn nam hay toàn nữ. "
                    "Tất cả 4 cách chọn đều có đủ cả nam và nữ nên kết quả là 4."
                ),
            },
            {
                "input": "3 2",
                "explanation": (
                    "Từ 5 học sinh gồm 3 nam và 2 nữ, tổng số cách chọn 3 học sinh bất kỳ là 10 cách. "
                    "Trong số đó có duy nhất 1 cách chọn phải toàn bộ 3 bạn nam và không có cách nào chọn được 3 bạn nữ. "
                    "Loại bỏ trường hợp toàn nam đi còn lại 10 - 1 = 9 cách hợp lệ."
                ),
            },
        ],
        "solution": (
            "# Lấy tổng số cách chọn 3 em trừ đi số cách toàn nam và số cách toàn nữ\n"
            "n, m = map(int, input().split())\n"
            "tong = n + m\n"
            "tat_ca = tong * (tong - 1) * (tong - 2) // 6\n"
            "toan_nam = n * (n - 1) * (n - 2) // 6\n"
            "toan_nu = m * (m - 1) * (m - 2) // 6\n"
            "print(tat_ca - toan_nam - toan_nu)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 2", 1),
            ("3 2", 1),
            ("1 1", 1),
            ("1 5", 1),
            ("10 10", 2),
            ("50 30", 2),
            ("200 300", 2),
            ("1000 1000", 2),
            ("5432 6789", 2),
            ("10000 10000", 2),
        ],
    },
    # 22. DT026
    {
        "id": "DT026",
        "title": "Chia bi vào ba hộp có định mức",
        "filename": "CHIABI3HOP.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Ở góc trò chơi dân gian của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, bạn Tuấn Kiệt có một túi gồm N viên bi thủy tinh giống hệt nhau. "
            "Tuấn Kiệt muốn chia hết toàn bộ số bi này vào ba chiếc hộp màu Đỏ, Vàng và Xanh để chuẩn bị cho ba bàn thi đấu ô ăn quan. "
            "Để bàn nào cũng có đủ bi chơi ngay từ lượt đầu, mỗi chiếc hộp bắt buộc phải nhận ít nhất K viên bi. "
            "Em hãy viết chương trình giúp Tuấn Kiệt đếm xem có bao nhiêu cách phân chia số bi vào ba chiếc hộp."
        ),
        "requirement": (
            "Cho hai số nguyên N và K thỏa mãn 3 * K <= N. "
            "Hãy đếm số cách chia hết N viên bi giống hệt nhau vào 3 hộp phân biệt (hộp 1, hộp 2, hộp 3) sao cho mỗi hộp chứa ít nhất K viên bi "
            "(hai cách chia được xem là khác nhau nếu tồn tại ít nhất một hộp có số viên bi khác nhau)."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số cách chia bi thỏa mãn yêu cầu.",
        "constraints": "0 <= K <= 300000; 3 * K <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): N <= 500.",
            "Subtest 2 (60%): 500 < N <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 1",
                "explanation": (
                    "Đặt trước 1 viên bi vào mỗi hộp thì còn lại 2 viên bi tự do để chia tiếp cho 3 hộp. "
                    "Có 3 cách bỏ cả 2 viên vào cùng một hộp là (3, 1, 1), (1, 3, 1), (1, 1, 3) và 3 cách bỏ mỗi hộp 1 viên là (2, 2, 1), (2, 1, 2), (1, 2, 2). "
                    "Tổng cộng có 6 cách chia hợp lệ."
                ),
            },
            {
                "input": "9 2",
                "explanation": (
                    "Sau khi chia sẵn 2 viên bi vào từng hộp trong ba hộp, số bi còn lại là 9 - 6 = 3 viên. "
                    "Chia 3 viên bi giống nhau vào 3 hộp phân biệt cho các bộ số thêm vào có tổng bằng 3, gồm 10 phương án khác nhau. "
                    "Vì vậy đáp số của bài toán bằng 10."
                ),
            },
        ],
        "solution": (
            "# Chia trước K viên mỗi hộp rồi áp dụng công thức chia phần dư vào 3 hộp\n"
            "n, k = map(int, input().split())\n"
            "con_lai = n - 3 * k\n"
            "so_cach = (con_lai + 2) * (con_lai + 1) // 2\n"
            "print(so_cach)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 1", 1),
            ("9 2", 1),
            ("6 2", 1),
            ("10 0", 1),
            ("0 0", 2),
            ("100 15", 2),
            ("5000 1000", 2),
            ("100000 12345", 2),
            ("900000 300000", 2),
            ("1000000 1", 2),
        ],
    },
    # 23. DT027
    {
        "id": "DT027",
        "title": "Đếm bộ ba tăng dần có tổng cho trước",
        "filename": "BOBATANGTONG.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong vòng chung kết đố vui Toán học Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, mỗi đội được cấp bộ thẻ số nguyên dương đánh số từ 1 đến N. "
            "Ban giám khảo đọc một số mục tiêu S và yêu cầu các đội chọn ra ba thẻ hoàn toàn khác nhau có tổng đúng bằng S. "
            "Để tránh đếm lặp cùng một bộ ba thẻ, quy ước luôn xếp ba số theo thứ tự tăng dần từ bé đến lớn. "
            "Em hãy viết chương trình giúp bạn Thanh Trúc đếm tất cả bộ ba hợp lệ."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và S. "
            "Hãy đếm số lượng bộ ba số nguyên dương (a, b, c) thỏa mãn đồng thời 1 <= a < b < c <= N và a + b + c = S."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương N và S cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số bộ ba (a, b, c) thỏa mãn yêu cầu.",
        "constraints": "3 <= N <= 500; 6 <= S <= 3 * N.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 80.",
            "Subtest 2 (60%): 80 < N <= 500.",
        ],
        "examples": [
            {
                "input": "6 10",
                "explanation": (
                    "Với các số từ 1 đến 6, ta liệt kê những bộ ba tăng dần có tổng bằng 10. "
                    "Có ba bộ thỏa mãn gồm (1, 3, 6), (1, 4, 5) và (2, 3, 5). "
                    "Như vậy số lượng bộ ba tìm được là 3."
                ),
            },
            {
                "input": "8 15",
                "explanation": (
                    "Trong phạm vi từ 1 đến 8, các bộ ba tăng dần có tổng đúng bằng 15 gồm (1, 6, 8), (2, 5, 8) và (2, 6, 7). "
                    "Tiếp theo còn ba bộ nữa là (3, 4, 8), (3, 5, 7) và (4, 5, 6). "
                    "Tổng cộng có tất cả 6 bộ ba hợp lệ."
                ),
            },
        ],
        "solution": (
            "# Duyệt phần tử nhỏ nhất a rồi tính trực tiếp khoảng hợp lệ của b trong O(N)\n"
            "n, s = map(int, input().split())\n"
            "dem = 0\n"
            "for a in range(1, n - 1):\n"
            "    con_lai = s - a\n"
            "    b_min = a + 1\n"
            "    if con_lai - n > b_min:\n"
            "        b_min = con_lai - n\n"
            "    b_max = (con_lai - 1) // 2\n"
            "    if b_max >= b_min:\n"
            "        dem += b_max - b_min + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 10", 1),
            ("8 15", 1),
            ("3 6", 1),
            ("5 15", 1),
            ("10 27", 2),
            ("80 120", 2),
            ("200 300", 2),
            ("350 525", 2),
            ("500 750", 2),
            ("500 1497", 2),
        ],
    },
    # 24. DT028
    {
        "id": "DT028",
        "title": "Đếm cặp số có tổng chẵn",
        "filename": "CAPTONGCHAN.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhóm học sinh yêu thích Tin học ở Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê đang thiết kế một trò chơi ghép đôi chữ số trên máy tính bảng. "
            "Người chơi chọn hai số nguyên dương a và b từ 1 đến N sao cho a không vượt quá b để lập cặp khóa bí mật. "
            "Cặp khóa chỉ mở được cửa kho báu khi tổng a + b là số chẵn. "
            "Với giới hạn N lên tới một tỷ, em hãy viết chương trình giúp bạn Quang Minh đếm tổng số cặp khóa mở cửa."
        ),
        "requirement": (
            "Cho một số nguyên dương N. "
            "Hãy đếm số lượng cặp số nguyên dương (a, b) thỏa mãn 1 <= a <= b <= N và tổng a + b là một số chẵn."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên duy nhất là số cặp (a, b) thỏa mãn yêu cầu.",
        "constraints": "1 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000.",
            "Subtest 2 (60%): 1000 < N <= 10^9.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Trong đoạn từ 1 đến 4 có hai số lẻ là 1, 3 và hai số chẵn là 2, 4. "
                    "Ghép hai số lẻ không giảm cho 3 cặp là (1, 1), (1, 3), (3, 3) và ghép hai số chẵn cho 3 cặp là (2, 2), (2, 4), (4, 4). "
                    "Tổng cộng có 6 cặp có tổng chẵn."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Từ 1 đến 5 gồm ba số lẻ (1, 3, 5) và hai số chẵn (2, 4). "
                    "Ba số lẻ tạo được 6 cặp không giảm có tổng chẵn, còn hai số chẵn tạo được 3 cặp có tổng chẵn. "
                    "Cộng cả hai loại lại thu được 9 cặp thỏa mãn."
                ),
            },
        ],
        "solution": (
            "# Tổng chẵn khi hai số cùng chẵn hoặc cùng lẻ; tính trực tiếp theo số lượng chẵn, lẻ\n"
            "n = int(input())\n"
            "so_chan = n // 2\n"
            "so_le = n - so_chan\n"
            "cap_chan = so_chan * (so_chan + 1) // 2\n"
            "cap_le = so_le * (so_le + 1) // 2\n"
            "print(cap_chan + cap_le)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4", 1),
            ("5", 1),
            ("1", 1),
            ("100", 1),
            ("999", 2),
            ("10000", 2),
            ("123456", 2),
            ("10000000", 2),
            ("999999999", 2),
            ("1000000000", 2),
        ],
    },
    # 25. DT029
    {
        "id": "DT029",
        "title": "Tô màu dãy gạch bằng ba màu",
        "filename": "TOMAUGACH.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Lối nhỏ dẫn vào vườn sinh học Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê được lát bằng một hàng thẳng gồm N viên gạch vuông nối tiếp nhau. "
            "Thầy hiệu trưởng dự định sơn từng viên gạch bằng một trong ba màu Đỏ, Vàng hoặc Xanh để tạo điểm nhấn cho khuôn viên trường. "
            "Để lối đi trông thật hài hòa, hai viên gạch nằm sát cạnh nhau không bao giờ được sơn cùng một màu. "
            "Em hãy viết chương trình tính số cách sơn hợp lệ lấy phần dư khi chia 10^9 + 7."
        ),
        "requirement": (
            "Cho một hàng gồm N viên gạch liên tiếp (1 <= N <= 10^9). "
            "Mỗi viên gạch cần được tô bằng đúng một trong 3 màu (Đỏ, Vàng, Xanh) sao cho hai viên gạch kề nhau luôn có màu khác nhau. "
            "Hãy tính số cách tô màu khác nhau và in ra phần dư của kết quả đó khi chia cho 1000000007 (10^9 + 7)."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên duy nhất là số cách tô màu sau khi chia lấy dư cho 1000000007.",
        "constraints": "1 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 25.",
            "Subtest 2 (60%): 25 < N <= 10^9.",
        ],
        "examples": [
            {
                "input": "2",
                "explanation": (
                    "Viên gạch thứ nhất có 3 lựa chọn màu là Đỏ, Vàng hoặc Xanh. "
                    "Với mỗi màu đã chọn cho viên thứ nhất, viên thứ hai chỉ còn 2 màu khác để không bị trùng màu kề nhau. "
                    "Do đó có tổng cộng 3 nhân 2 bằng 6 cách tô màu."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Viên đầu tiên có 3 cách tô, còn mỗi viên từ viên thứ hai đến viên thứ tư đều có 2 cách chọn khác màu viên liền trước. "
                    "Nhân lần lượt các lựa chọn lại ta được 3 x 2 x 2 x 2 = 24 cách. "
                    "Vì 24 nhỏ hơn 1000000007 nên kết quả in ra là 24."
                ),
            },
        ],
        "solution": (
            "# Tính 3 * 2^(N - 1) mod (10^9 + 7) bằng vòng lặp lũy thừa nhị phân\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "mu = n - 1\n"
            "co_so = 2\n"
            "luy_thua = 1\n"
            "while mu > 0:\n"
            "    if mu % 2 == 1:\n"
            "        luy_thua = (luy_thua * co_so) % mod\n"
            "    co_so = (co_so * co_so) % mod\n"
            "    mu = mu // 2\n"
            "ket_qua = (3 * luy_thua) % mod\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2", 1),
            ("4", 1),
            ("1", 1),
            ("10", 1),
            ("25", 2),
            ("35", 2),
            ("1000", 2),
            ("1000000", 2),
            ("987654321", 2),
            ("1000000000", 2),
        ],
    },
]
