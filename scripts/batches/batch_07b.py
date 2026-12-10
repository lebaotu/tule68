# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 7 - Phần 2 (7B): 25 bài gốc (XK037..XK042, TG036..TG041, DL036..DL041, DT036..DT042).
"""

PROBLEMS = [
    # 1. XK037
    {
        "id": "XK037",
        "title": "Kiểm tra vòng chữ xoay tròn",
        "filename": "XOAYVONGXAU.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Chiều thứ tư tại phòng tin học Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, lớp 5A chơi trò ghép thẻ chữ thành vòng tròn. "
            "Mỗi học sinh dán các chữ cái thường lên một dải giấy rồi nối hai đầu lại tạo thành chiếc vòng khép kín. "
            "Khi đọc chiếc vòng theo chiều kim đồng hồ từ các vị trí khác nhau, cùng một chiếc vòng sẽ cho ra nhiều chuỗi ký tự khác nhau. "
            "Minh và Thảo muốn biết dải chữ thứ nhất có thể tạo ra bằng cách xoay vòng dải chữ thứ hai không."
        ),
        "requirement": (
            "Cho hai xâu ký tự A và B chỉ gồm các chữ cái tiếng Anh in thường. "
            "Một phép xoay vòng cho phép chuyển ký tự đầu tiên của xâu xuống cuối xâu (có thể thực hiện 0, 1 hoặc nhiều lần liên tiếp). "
            "Hãy kiểm tra xem xâu A có thể tạo thành từ xâu B bằng một số lần xoay vòng như vậy hay không. "
            "Nếu có thì in YES, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa xâu A gồm các chữ cái in thường. "
            "Dòng thứ hai chứa xâu B gồm các chữ cái in thường."
        ),
        "outputDesc": (
            "In ra YES nếu A là bản xoay vòng của B, ngược lại in ra NO."
        ),
        "constraints": "1 <= |A|, |B| <= 10^5; A và B chỉ gồm các chữ cái 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |A|, |B| <= 500.",
            "Subtest 2 (60%): 1 <= |A|, |B| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abcde\ncdeab",
                "explanation": (
                    "Từ xâu cdeab, ta chuyển lần lượt ba ký tự c, d và e ở đầu xuống cuối xâu sẽ nhận được đúng xâu abcde. "
                    "Vì hai xâu cùng độ dài 5 và xoay vòng khớp hoàn toàn nên chương trình in YES."
                ),
            },
            {
                "input": "abcde\nabced",
                "explanation": (
                    "Thử mọi vị trí xoay vòng của abced ta chỉ thu được abced, bceda, cedab, edabc và dabce. "
                    "Không có bản xoay nào trùng với abcde nên kết luận là NO."
                ),
            },
        ],
        "solution": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "if len(a) == len(b) and a in (b + b):\n"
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
            ("abcde\ncdeab", 1),
            ("abcde\nabced", 1),
            ("z\nz", 1),
            ("aaaa\naaa", 1),
            ("danang\nnangda", 2),
            ("hoian\nhoina", 2),
            ("ababab\nbababa", 2),
            ("a" * 400 + "b" + "a" * 99 + "\n" + "a" * 200 + "b" + "a" * 299, 2),
            ("abcde" * 5000 + "\n" + "cdeab" * 5000, 2),
            ("xyz" * 10000 + "a\n" + "xyz" * 10000 + "b", 2),
        ],
    },
    # 2. XK038
    {
        "id": "XK038",
        "title": "Điểm vị trí bảng chữ cái mật mã",
        "filename": "TONGCHUCAI.PY",
        "difficulty": "easy",
        "category": "xau-ky-tu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt câu lạc bộ Em yêu Tin học tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, thầy giáo phát cho mỗi tổ một tấm thẻ ghi chuỗi mật mã chữ thường. "
            "Theo luật chơi, mỗi chữ cái tiếng Anh mang số điểm bằng đúng vị trí của nó trong bảng chữ cái từ a đến z. "
            "Mỗi đội cần nhanh chóng cộng toàn bộ điểm của chuỗi và chỉ ra điểm số lớn nhất của một chữ cái trên thẻ. "
            "Em hãy viết chương trình giúp các bạn tính chuẩn xác hai số đó."
        ),
        "requirement": (
            "Cho một xâu ký tự S chỉ gồm các chữ cái tiếng Anh in thường từ 'a' đến 'z'. "
            "Quy ước giá trị của mỗi chữ cái bằng vị trí của nó trong bảng chữ cái: 'a' = 1, 'b' = 2, ..., 'z' = 26. "
            "Hãy tính tổng giá trị của tất cả các ký tự trong xâu S và tìm giá trị lớn nhất của một ký tự xuất hiện trong S."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa xâu S chỉ gồm các chữ cái in thường."
        ),
        "outputDesc": (
            "Một dòng gồm hai số nguyên dương cách nhau bởi một dấu cách: tổng giá trị các chữ cái và giá trị chữ cái lớn nhất xuất hiện trong S."
        ),
        "constraints": "1 <= |S| <= 10^5; S chỉ gồm các chữ cái từ 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 500.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "abc",
                "explanation": (
                    "Ba chữ cái a, b, c lần lượt mang giá trị 1, 2 và 3 nên tổng điểm bằng 1 + 2 + 3 = 6. "
                    "Trong các ký tự xuất hiện, chữ c có vị trí cao nhất là 3, vì vậy hai số cần in là 6 và 3."
                ),
            },
            {
                "input": "danang",
                "explanation": (
                    "Từng chữ cái trong xâu danang có giá trị lần lượt là 4, 1, 14, 1, 14 và 7, cộng lại bằng 41. "
                    "Giá trị lớn nhất thuộc về chữ n bằng 14 nên chương trình xuất 41 14."
                ),
            },
        ],
        "solution": (
            "s = input().strip()\n"
            "tong = 0\n"
            "lon_nhat = 0\n"
            "for ch in s:\n"
            "    gia_tri = ord(ch) - ord('a') + 1\n"
            "    tong = tong + gia_tri\n"
            "    if gia_tri > lon_nhat:\n"
            "        lon_nhat = gia_tri\n"
            "print(tong, lon_nhat)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("abc", 1),
            ("danang", 1),
            ("a", 1),
            ("z", 1),
            ("songhan", 2),
            ("caurongmykhe", 2),
            ("abcdefghijklmnopqrstuvwxyz", 2),
            ("m" * 1000, 2),
            ("abcdz" * 4000, 2),
            ("z" * 50000 + "a" * 50000, 2),
        ],
    },
    # 3. XK039
    {
        "id": "XK039",
        "title": "Mã hóa bàn phím điện thoại cổ điển",
        "filename": "PHIMSODT.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tuần qua, Khôi lớp 5C Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê cùng ông nội ghé thăm bảo tàng bưu điện gần cầu sông Hàn. "
            "Khôi thích thú khi thấy chiếc điện thoại bấm phím thời xưa in sẵn ba hoặc bốn chữ cái in hoa bên cạnh từng phím số từ 2 đến 9. "
            "Ông kể xưa kia người ta hay nhớ số tổng đài bằng một từ tiếng Anh rồi đổi từng chữ cái sang phím số tương ứng. "
            "Khôi muốn viết chương trình chuyển bất kỳ chuỗi chữ in hoa nào sang dãy phím số đó."
        ),
        "requirement": (
            "Cho một xâu S chỉ gồm các chữ cái tiếng Anh in hoa từ 'A' đến 'Z'. "
            "Hãy chuyển mỗi chữ cái trong S sang chữ số tương ứng trên bàn phím điện thoại cổ điển theo quy tắc: "
            "A, B, C -> 2; D, E, F -> 3; G, H, I -> 4; J, K, L -> 5; M, N, O -> 6; P, Q, R, S -> 7; T, U, V -> 8; W, X, Y, Z -> 9. "
            "In ra chuỗi chữ số thu được sau khi mã hóa toàn bộ xâu S."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa xâu S chỉ gồm các chữ cái in hoa từ 'A' đến 'Z'."
        ),
        "outputDesc": (
            "Một dòng duy nhất là chuỗi chữ số mã hóa có độ dài bằng |S|."
        ),
        "constraints": "1 <= |S| <= 10^5; S chỉ gồm các chữ cái in hoa 'A' đến 'Z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 500.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "DANANG",
                "explanation": (
                    "Quy đổi từng ký tự: D thuộc nhóm phím 3, A thuộc phím 2, N thuộc phím 6 và G thuộc phím 4. "
                    "Ghép lần lượt sáu chữ số lại theo đúng thứ tự, ta thu được chuỗi 326264."
                ),
            },
            {
                "input": "HOCSINH",
                "explanation": (
                    "Các chữ cái H, O, C, S, I, N, H tương ứng lần lượt với các phím số 4, 6, 2, 7, 4, 6 và 4. "
                    "Khi nối liền bảy chữ số này lại, chuỗi mã hóa hoàn chỉnh là 4627464."
                ),
            },
        ],
        "solution": (
            "s = input().strip()\n"
            "bang = '22233344455566677778889999'\n"
            "kq = []\n"
            "for ch in s:\n"
            "    kq.append(bang[ord(ch) - ord('A')])\n"
            "print(''.join(kq))"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("DANANG", 1),
            ("HOCSINH", 1),
            ("A", 1),
            ("Z", 1),
            ("ABCDEFGHIJKLMNOPQRSTUVWXYZ", 2),
            ("SONTRA", 2),
            ("PQRSWXYZ", 2),
            ("TINHOCTRE" * 100, 2),
            ("ADGJMPTW" * 5000, 2),
            ("CFILOSVZ" * 10000, 2),
        ],
    },
    # 4. XK040
    {
        "id": "XK040",
        "title": "Đếm xâu con đầu cuối giống nhau",
        "filename": "XAUCONCUNGDAU.PY",
        "difficulty": "medium",
        "category": "xau-ky-tu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ mỹ thuật kết hợp tin học ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, lớp 5B trang trí dải cờ giấy chữ cái treo ngang hành lang. "
            "Mỗi lá cờ in một chữ cái thường xếp nối tiếp thành một hàng dài rực rỡ. "
            "Cô giáo đố cả lớp đếm xem có bao nhiêu đoạn cờ liên tiếp có lá cờ đầu và lá cờ cuối cùng mang một chữ cái, tính cả đoạn chỉ gồm một lá cờ. "
            "Lan muốn lập trình đếm thật nhanh con số này cho những dải cờ rất dài."
        ),
        "requirement": (
            "Cho một xâu S chỉ gồm các chữ cái tiếng Anh in thường. "
            "Một xâu con liên tiếp được xác định bởi cặp chỉ số (L, R) với 1 <= L <= R <= |S| gồm các ký tự từ vị trí L đến vị trí R. "
            "Hãy đếm tổng số xâu con liên tiếp của S sao cho ký tự đầu tiên (vị trí L) và ký tự cuối cùng (vị trí R) giống hệt nhau. "
            "Lưu ý rằng hai xâu con ở hai vị trí (L, R) khác nhau luôn được tính là hai cách riêng biệt."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa xâu S gồm các chữ cái in thường từ 'a' đến 'z'."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số lượng xâu con liên tiếp có ký tự đầu và ký tự cuối giống nhau."
        ),
        "constraints": "1 <= |S| <= 10^5; S chỉ gồm các chữ cái in thường 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 500.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "aba",
                "explanation": (
                    "Ba xâu con độ dài 1 tại vị trí 1, 2, 3 là a, b và a đều có đầu cuối trùng nhau. "
                    "Ngoài ra còn có cả xâu aba từ vị trí 1 đến vị trí 3 bắt đầu và kết thúc cùng bằng chữ a, nên tổng cộng có 4 xâu con thỏa mãn."
                ),
            },
            {
                "input": "ababa",
                "explanation": (
                    "Chữ a xuất hiện 3 lần tạo ra 6 đoạn con có hai đầu đều là a, gồm 3 đoạn độ dài 1, 2 đoạn aba và 1 đoạn ababa. "
                    "Chữ b xuất hiện 2 lần tạo thêm 3 đoạn con là hai chữ b đơn lẻ và đoạn bab, nâng tổng số lên 9."
                ),
            },
        ],
        "solution": (
            "s = input().strip()\n"
            "dem = [0] * 26\n"
            "for ch in s:\n"
            "    vt = ord(ch) - ord('a')\n"
            "    dem[vt] = dem[vt] + 1\n"
            "tong = 0\n"
            "for c in dem:\n"
            "    tong = tong + c * (c + 1) // 2\n"
            "print(tong)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("aba", 1),
            ("ababa", 1),
            ("x", 1),
            ("abcdef", 1),
            ("aaaaa", 2),
            ("danang", 2),
            ("mississippi", 2),
            ("ab" * 250, 2),
            ("a" * 100000, 2),
            ("abcdefghijklmnopqrstuvwxyz" * 2000, 2),
        ],
    },
    # 5. XK041
    {
        "id": "XK041",
        "title": "Hai mật thư đẳng cấu một đối một",
        "filename": "XAUDANGCAU.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Đội tuyển tin học Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê tập giải mật thư thay thế chữ cái trước hội trại hè trên bán đảo Sơn Trà. "
            "Người mã hóa lập bảng quy ước sao cho mỗi chữ cái gốc luôn đổi sang đúng một chữ cái mật mã cố định và không có hai chữ gốc nào dùng chung một chữ mật mã. "
            "Một chữ cái vẫn được phép giữ nguyên chính nó. "
            "Cho bản gốc và bản mật mã cùng độ dài, em hãy kiểm tra xem chúng có khớp một quy tắc hợp lệ không."
        ),
        "requirement": (
            "Cho hai xâu A và B có cùng độ dài chỉ gồm các chữ cái tiếng Anh in thường. "
            "Hai xâu A và B được gọi là đẳng cấu nếu tồn tại một phép ánh xạ một-một giữa các chữ cái xuất hiện trong A và các chữ cái xuất hiện trong B sao cho khi thay từng ký tự A[i] bằng ảnh của nó ta thu được đúng B[i] với mọi vị trí i. "
            "Nói cách khác, hai vị trí có cùng ký tự trong A phải có cùng ký tự trong B, và hai vị trí khác ký tự trong A phải khác ký tự trong B. "
            "Hãy in YES nếu A và B đẳng cấu, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa xâu A gồm các chữ cái in thường. "
            "Dòng thứ hai chứa xâu B gồm các chữ cái in thường có cùng độ dài với A."
        ),
        "outputDesc": (
            "In ra YES nếu hai xâu đẳng cấu, ngược lại in ra NO."
        ),
        "constraints": "1 <= |A| = |B| <= 10^5; A và B chỉ gồm các chữ cái 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |A| = |B| <= 500.",
            "Subtest 2 (60%): 1 <= |A| = |B| <= 10^5.",
        ],
        "examples": [
            {
                "input": "egg\nadd",
                "explanation": (
                    "Ta ghép chữ e sang a và chữ g sang d thì cả ba vị trí của egg đều biến đổi trùng khớp sang add. "
                    "Hai chữ cái khác nhau e và g được gán cho hai chữ khác nhau a và d, do đó kết quả là YES."
                ),
            },
            {
                "input": "foo\nbar",
                "explanation": (
                    "Ở vị trí thứ hai chữ o phải đổi sang a, nhưng sang vị trí thứ ba chính chữ o đó lại phải đổi sang r. "
                    "Một chữ cái không thể ánh xạ tới hai chữ khác nhau nên hai xâu không đẳng cấu và chương trình in NO."
                ),
            },
        ],
        "solution": (
            "a = input().strip()\n"
            "b = input().strip()\n"
            "ab = {}\n"
            "ba = {}\n"
            "hop_le = True\n"
            "for i in range(len(a)):\n"
            "    ca = a[i]\n"
            "    cb = b[i]\n"
            "    if ca in ab and ab[ca] != cb:\n"
            "        hop_le = False\n"
            "        break\n"
            "    if cb in ba and ba[cb] != ca:\n"
            "        hop_le = False\n"
            "        break\n"
            "    ab[ca] = cb\n"
            "    ba[cb] = ca\n"
            "if hop_le:\n"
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
            ("egg\nadd", 1),
            ("foo\nbar", 1),
            ("ab\naa", 1),
            ("paper\ntitle", 1),
            ("a\nz", 2),
            ("badc\nbaba", 2),
            ("abacaba\nxyxzyxy", 2),
            ("abcdefghijklmnopqrstuvwxyz" * 1000 + "\n" + "zyxwvutsrqponmlkjihgfedcba" * 1000, 2),
            ("abcd" * 20000 + "e\n" + "wxyz" * 20000 + "w", 2),
            ("abac" * 25000 + "\n" + "cdce" * 25000, 2),
        ],
    },
    # 6. XK042
    {
        "id": "XK042",
        "title": "Đoạn ký tự giống nhau dài nhất",
        "filename": "DOANKYTUDAI.PY",
        "difficulty": "hard",
        "category": "xau-ky-tu",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật tại thư viện Khoa học Tổng hợp Đà Nẵng bên bờ sông Hàn, nhóm học sinh Trường Tiểu học Huỳnh Ngọc Huệ phân tích chuỗi dữ liệu thời tiết bằng chữ cái. "
            "Mỗi ngày được ghi bằng một ký tự thường biểu thị trạng thái bầu trời như nắng, mây hoặc mưa. "
            "Nhóm muốn tìm khoảng thời gian dài nhất mà cùng một trạng thái lặp lại liền mạch không đứt quãng. "
            "Nếu nhiều khoảng dài bằng nhau, nhóm chọn khoảng xuất hiện sớm nhất từ đầu chuỗi."
        ),
        "requirement": (
            "Cho một xâu S chỉ gồm các chữ cái tiếng Anh in thường, các vị trí được đánh số từ 1 đến |S| từ trái sang phải. "
            "Hãy tìm đoạn con gồm các ký tự giống hệt nhau đứng liền kề có độ dài lớn nhất trong S. "
            "Nếu có nhiều đoạn cùng đạt độ dài lớn nhất, hãy chọn đoạn có vị trí bắt đầu nhỏ nhất. "
            "In ra ký tự của đoạn đó, độ dài đoạn và vị trí bắt đầu (tính từ 1) của nó."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa xâu S gồm các chữ cái in thường."
        ),
        "outputDesc": (
            "Dòng đầu tiên in ký tự tạo nên đoạn liên tiếp dài nhất tìm được. "
            "Dòng thứ hai in hai số nguyên dương cách nhau bởi một dấu cách: độ dài của đoạn đó và vị trí bắt đầu (1-based) của đoạn trong xâu S."
        ),
        "constraints": "1 <= |S| <= 10^5; S chỉ gồm các chữ cái in thường 'a' đến 'z'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 500.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "aabbbcc",
                "explanation": (
                    "Xâu gồm ba đoạn liền kề là aa dài 2 từ vị trí 1, bbb dài 3 từ vị trí 3 và cc dài 2 từ vị trí 6. "
                    "Đoạn dài nhất thuộc về chữ b với độ dài 3 bắt đầu tại vị trí 3."
                ),
            },
            {
                "input": "xxyyzzzzw",
                "explanation": (
                    "Các đoạn ký tự giống nhau lần lượt là xx (dài 2), yy (dài 2), zzzz (dài 4 bắt đầu tại vị trí 5) và w (dài 1). "
                    "Do đó dòng đầu in z và dòng sau in 4 5."
                ),
            },
        ],
        "solution": (
            "s = input().strip()\n"
            "n = len(s)\n"
            "best_ch = s[0]\n"
            "best_len = 1\n"
            "best_pos = 1\n"
            "cur_len = 1\n"
            "cur_pos = 1\n"
            "for i in range(1, n):\n"
            "    if s[i] == s[i - 1]:\n"
            "        cur_len = cur_len + 1\n"
            "    else:\n"
            "        cur_len = 1\n"
            "        cur_pos = i + 1\n"
            "    if cur_len > best_len:\n"
            "        best_len = cur_len\n"
            "        best_ch = s[i]\n"
            "        best_pos = cur_pos\n"
            "print(best_ch)\n"
            "print(best_len, best_pos)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("aabbbcc", 1),
            ("xxyyzzzzw", 1),
            ("k", 1),
            ("aabbccdd", 1),
            ("abcdefg", 2),
            ("pppqqqqrrrr", 2),
            ("abbbbbbbbbba", 2),
            ("a" * 1000 + "b" * 1000, 2),
            ("xy" * 10000 + "m" * 25 + "z" * 25, 2),
            ("q" * 50000, 2),
        ],
    },
    # 7. TG036
    {
        "id": "TG036",
        "title": "Kiểm tra hai khung giờ trùng lịch",
        "filename": "TRUNGLICHHOC.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Vào sáng thứ bảy, bạn Vy lớp 4B Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê muốn đăng ký tham gia cả lớp vẽ tranh cầu Rồng lẫn lớp đàn piano tại Cung Thiếu nhi Đà Nẵng. "
            "Mỗi lớp đều ghi rõ giờ bắt đầu và giờ kết thúc theo đồng hồ 24 giờ trong cùng một ngày. "
            "Mẹ dặn Vy chỉ có thể học cả hai lớp nếu thời gian của hai lớp không bị chồng lấn lên nhau dù chỉ một phút. "
            "Nếu lớp trước vừa tan học đúng vào phút lớp sau mở cửa thì Vy vẫn kịp chạy sang phòng bên cạnh."
        ),
        "requirement": (
            "Cho hai khung giờ trong cùng một ngày dưới dạng 24 giờ: khung giờ thứ nhất từ h1 giờ m1 phút đến h2 giờ m2 phút, và khung giờ thứ hai từ h3 giờ m3 phút đến h4 giờ m4 phút (đảm bảo giờ bắt đầu nhỏ hơn giờ kết thúc ở mỗi khung giờ). "
            "Hai khung giờ được gọi là bị trùng lịch nếu chúng có phần thời gian giao nhau từ 1 phút trở lên (nếu khung giờ này kết thúc đúng tại thời điểm khung giờ kia bắt đầu thì không tính là trùng). "
            "Hãy in YES nếu hai khung giờ bị trùng lịch, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa bốn số nguyên h1, m1, h2, m2 cách nhau bởi dấu cách là giờ, phút bắt đầu và kết thúc của khung giờ thứ nhất. "
            "Dòng thứ hai chứa bốn số nguyên h3, m3, h4, m4 cách nhau bởi dấu cách là giờ, phút bắt đầu và kết thúc của khung giờ thứ hai."
        ),
        "outputDesc": (
            "In ra YES nếu hai khung giờ có ít nhất 1 phút trùng nhau, ngược lại in ra NO."
        ),
        "constraints": "0 <= h1, h2, h3, h4 <= 23; 0 <= m1, m2, m3, m4 <= 59; h1*60 + m1 < h2*60 + m2; h3*60 + m3 < h4*60 + m4.",
        "subtests": [
            "Subtest 1 (40%): m1 = m2 = m3 = m4 = 0 (các mốc giờ tròn).",
            "Subtest 2 (60%): giờ và phút bất kỳ trong ngày.",
        ],
        "examples": [
            {
                "input": "8 0 10 30\n9 45 11 15",
                "explanation": (
                    "Khung giờ thứ nhất kéo dài từ 8:00 đến 10:30 và khung giờ thứ hai từ 9:45 đến 11:15. "
                    "Hai lịch cùng diễn ra trong 45 phút từ 9:45 đến 10:30 nên bị trùng lịch và kết quả là YES."
                ),
            },
            {
                "input": "7 30 9 0\n9 0 10 30",
                "explanation": (
                    "Khung giờ thứ nhất kết thúc lúc 9:00 và khung giờ thứ hai bắt đầu ngay lúc 9:00. "
                    "Số phút giao nhau bằng 0 nên hai lịch không bị chồng lấn và chương trình in NO."
                ),
            },
        ],
        "solution": (
            "h1, m1, h2, m2 = map(int, input().split())\n"
            "h3, m3, h4, m4 = map(int, input().split())\n"
            "bd1 = h1 * 60 + m1\n"
            "kt1 = h2 * 60 + m2\n"
            "bd2 = h3 * 60 + m3\n"
            "kt2 = h4 * 60 + m4\n"
            "giao = min(kt1, kt2) - max(bd1, bd2)\n"
            "if giao >= 1:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "h1, m1, h2, m2 = map(int, input().split())\n"
            "h3, m3, h4, m4 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("8 0 10 0\n9 0 11 0", 1),
            ("7 0 9 0\n9 0 11 0", 1),
            ("14 0 16 0\n8 0 12 0", 1),
            ("6 0 18 0\n10 0 12 0", 1),
            ("8 0 10 30\n9 45 11 15", 2),
            ("7 30 9 0\n9 0 10 30", 2),
            ("13 15 15 0\n14 59 16 30", 2),
            ("10 20 12 10\n8 0 10 19", 2),
            ("0 0 23 59\n23 58 23 59", 2),
            ("12 30 14 45\n11 0 12 30", 2),
        ],
    },
    # 8. TG037
    {
        "id": "TG037",
        "title": "Số buổi tập bóng đá ngày chẵn",
        "filename": "NGAYCHANHE.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Mỗi dịp nghỉ hè tại sân cỏ nhân tạo gần công viên 29/3 ở phường Thanh Khê, đội bóng nhi đồng Trường Tiểu học Huỳnh Ngọc Huệ lại tổ chức lớp tập luyện rèn thể lực. "
            "Huấn luyện viên quy định rất dễ nhớ: trong suốt đợt tập huấn thuộc cùng một năm không nhuận, đội sẽ ra sân tập vào tất cả những ngày mang số chẵn trên tờ lịch như ngày 2, ngày 4 hay ngày 6. "
            "Biết ngày khai giảng và ngày bế giảng của khóa tập hè, đội trưởng Nam muốn đếm trước xem cả đội sẽ có tất cả bao nhiêu buổi tập."
        ),
        "requirement": (
            "Trong một năm không nhuận (365 ngày, tháng 2 có 28 ngày), khóa tập huấn bắt đầu từ ngày D1 tháng M1 và kết thúc vào ngày D2 tháng M2 (tính cả ngày bắt đầu và ngày kết thúc). "
            "Đội bóng tập luyện vào mọi ngày trong khoảng thời gian đó có số ngày D là số chẵn (chia hết cho 2). "
            "Hãy đếm tổng số buổi tập bóng đá của đội trong suốt khóa tập huấn."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương D1 và M1 cách nhau bởi dấu cách là ngày và tháng bắt đầu. "
            "Dòng thứ hai chứa hai số nguyên dương D2 và M2 cách nhau bởi dấu cách là ngày và tháng kết thúc."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng số ngày chẵn trong khoảng từ ngày D1/M1 đến hết ngày D2/M2."
        ),
        "constraints": "1 <= M1 <= M2 <= 12; D1, D2 là các ngày hợp lệ trong năm không nhuận; mốc D1/M1 không muộn hơn mốc D2/M2.",
        "subtests": [
            "Subtest 1 (40%): M1 = M2 (cùng trong một tháng).",
            "Subtest 2 (60%): 1 <= M1 <= M2 <= 12 bất kỳ trong năm không nhuận.",
        ],
        "examples": [
            {
                "input": "28 5\n3 6",
                "explanation": (
                    "Khoảng thời gian đi qua bảy ngày liên tiếp gồm 28/5, 29/5, 30/5, 31/5, 1/6, 2/6 và 3/6. "
                    "Trong đó có ba ngày mang số chẵn là 28/5, 30/5 và 2/6 nên đội bóng có 3 buổi tập."
                ),
            },
            {
                "input": "1 6\n10 6",
                "explanation": (
                    "Từ ngày 1 tháng 6 đến ngày 10 tháng 6 gồm các ngày chẵn 2, 4, 6, 8 và 10. "
                    "Đếm đầy đủ ta có đúng 5 buổi tập trong khoảng thời gian này."
                ),
            },
        ],
        "solution": (
            "d1, m1 = map(int, input().split())\n"
            "d2, m2 = map(int, input().split())\n"
            "ngay_thang = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "d = d1\n"
            "m = m1\n"
            "dem = 0\n"
            "while True:\n"
            "    if d % 2 == 0:\n"
            "        dem = dem + 1\n"
            "    if d == d2 and m == m2:\n"
            "        break\n"
            "    d = d + 1\n"
            "    if d > ngay_thang[m]:\n"
            "        d = 1\n"
            "        m = m + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "d1, m1 = map(int, input().split())\n"
            "d2, m2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 6\n10 6", 1),
            ("5 7\n5 7", 1),
            ("4 8\n4 8", 1),
            ("1 2\n28 2", 1),
            ("28 5\n3 6", 2),
            ("27 2\n2 3", 2),
            ("30 4\n31 5", 2),
            ("1 6\n31 8", 2),
            ("15 1\n15 12", 2),
            ("1 1\n31 12", 2),
        ],
    },
    # 9. TG038
    {
        "id": "TG038",
        "title": "Tờ lịch ngày mai và nhãn chuyển kỳ",
        "filename": "NGAYMAIKEMNHAN.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Ở góc học tập lớp 5D Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê có đặt một chiếc lịch điện tử tự động nhắc lịch trực nhật mỗi ngày. "
            "Cuối buổi chiều, lớp trưởng thường bấm nút xem trước ngày mai để ghi danh sách bạn trực bảng lên góc phải tấm bảng xanh. "
            "Chiếc lịch thông minh không chỉ hiện ngày tháng năm của ngày kế tiếp mà còn hiện thêm một dòng thông báo đặc biệt mỗi khi ngày mai bước sang tháng mới hoặc đón chào năm mới. "
            "Em hãy lập trình mô phỏng chính xác màn hình hiển thị của chiếc lịch này."
        ),
        "requirement": (
            "Cho một ngày hợp lệ gồm ba số nguyên dương D (ngày), M (tháng) và Y (năm) theo lịch dương (năm nhuận là năm chia hết cho 400, hoặc chia hết cho 4 nhưng không chia hết cho 100). "
            "Hãy xác định ngày kế tiếp (ngày mai) và in theo định dạng DD-MM-YYYY ở dòng thứ nhất (ngày và tháng luôn đủ 2 chữ số, năm đủ 4 chữ số, có thêm số 0 phía trước nếu cần). "
            "Ở dòng thứ hai, in nhãn chuyển kỳ: in CUNG THANG nếu ngày mai vẫn cùng tháng M, in SANG THANG MOI nếu ngày mai sang tháng mới trong cùng năm Y, hoặc in SANG NAM MOI nếu ngày mai bước sang năm Y + 1."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương D, M, Y cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng thứ nhất in ngày kế tiếp theo định dạng DD-MM-YYYY. "
            "Dòng thứ hai in đúng một trong ba cụm chữ in hoa: CUNG THANG, SANG THANG MOI hoặc SANG NAM MOI."
        ),
        "constraints": "1000 <= Y <= 9998; 1 <= M <= 12; D là ngày hợp lệ của tháng M năm Y.",
        "subtests": [
            "Subtest 1 (40%): D <= 27 (không rơi vào các ngày cuối tháng).",
            "Subtest 2 (60%): D, M, Y bất kỳ trong giới hạn, có cả tháng 2 năm nhuận và năm không nhuận.",
        ],
        "examples": [
            {
                "input": "28 2 2024",
                "explanation": (
                    "Năm 2024 chia hết cho 4 và không chia hết cho 100 nên là năm nhuận, vì vậy tháng 2 có đủ 29 ngày. "
                    "Ngày kế tiếp là 29-02-2024 vẫn nằm trong tháng 2 nên dòng thứ hai in CUNG THANG."
                ),
            },
            {
                "input": "31 12 2025",
                "explanation": (
                    "Ngày 31 tháng 12 là ngày cuối cùng của năm 2025 nên sang hôm sau sẽ chuyển sang ngày đầu năm mới 01-01-2026. "
                    "Vì đã bước sang năm mới nên nhãn thông báo ở dòng dưới là SANG NAM MOI."
                ),
            },
        ],
        "solution": (
            "d, m, y = map(int, input().split())\n"
            "nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "if m in (1, 3, 5, 7, 8, 10, 12):\n"
            "    max_d = 31\n"
            "elif m in (4, 6, 9, 11):\n"
            "    max_d = 30\n"
            "else:\n"
            "    if nhuan:\n"
            "        max_d = 29\n"
            "    else:\n"
            "        max_d = 28\n"
            "if d < max_d:\n"
            "    nd, nm, ny = d + 1, m, y\n"
            "    nhan = 'CUNG THANG'\n"
            "elif m < 12:\n"
            "    nd, nm, ny = 1, m + 1, y\n"
            "    nhan = 'SANG THANG MOI'\n"
            "else:\n"
            "    nd, nm, ny = 1, 1, y + 1\n"
            "    nhan = 'SANG NAM MOI'\n"
            "print(str(nd).zfill(2) + '-' + str(nm).zfill(2) + '-' + str(ny).zfill(4))\n"
            "print(nhan)"
        ),
        "starterCode": (
            "d, m, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("15 5 2025", 1),
            ("1 1 2026", 1),
            ("9 9 2024", 1),
            ("27 2 2023", 1),
            ("28 2 2024", 2),
            ("28 2 2025", 2),
            ("28 2 1900", 2),
            ("29 2 2000", 2),
            ("30 4 2025", 2),
            ("31 12 2025", 2),
        ],
    },
    # 10. TG039
    {
        "id": "TG039",
        "title": "Lập lịch làm tối đa bài tập buổi tối",
        "filename": "LICHLAMBAI.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tối thứ sáu tại khu dân cư gần bãi biển Mỹ Khê phường Ngũ Hành Sơn, bạn Phúc lớp 5A Trường Tiểu học Huỳnh Ngọc Huệ chuẩn bị ôn tập trước kỳ kiểm tra cuối tháng. "
            "Trên bàn học có một danh sách nhiều phiếu bài tập nhỏ, mỗi phiếu ghi rõ số phút cần thiết để làm xong trọn vẹn. "
            "Mẹ quy định Phúc có tổng quỹ thời gian ôn bài cố định gồm một số giờ và phút trước khi đi ngủ. "
            "Phúc muốn hoàn thành được nhiều phiếu bài tập nhất có thể và đồng thời còn dư nhiều phút nghỉ ngơi nhất."
        ),
        "requirement": (
            "Cho N bài tập, bài thứ i cần đúng t_i phút để hoàn thành trọn vẹn (không được làm dở dang), và tổng quỹ thời gian hiện có là H giờ M phút. "
            "Bạn học sinh có thể chọn làm các bài tập theo bất kỳ thứ tự nào sao cho tổng thời gian làm không vượt quá quỹ thời gian cho phép. "
            "Hãy xác định số lượng bài tập tối đa có thể hoàn thành trọn vẹn, và khi đạt số bài tối đa đó thì thời gian còn dư lớn nhất là bao nhiêu phút."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số nguyên N, H, M cách nhau bởi dấu cách là số bài tập, số giờ và số phút của quỹ thời gian. "
            "Dòng thứ hai chứa N số nguyên dương t_1, t_2, ..., t_N cách nhau bởi dấu cách là thời lượng (tính theo phút) của từng bài tập."
        ),
        "outputDesc": (
            "Một dòng duy nhất chứa hai số nguyên không âm cách nhau bởi một dấu cách: số bài tập tối đa hoàn thành được và số phút còn thừa lớn nhất."
        ),
        "constraints": "1 <= N <= 10^5; 0 <= H <= 1000; 0 <= M <= 59; H*60 + M >= 1; 1 <= t_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5 1 0\n25 10 30 15 20",
                "explanation": (
                    "Quỹ thời gian 1 giờ 0 phút tương ứng với 60 phút. "
                    "Chọn ba bài ngắn nhất tốn 10 + 15 + 20 = 45 phút, nếu thêm bài 25 phút nữa sẽ thành 70 phút vượt giới hạn. "
                    "Như vậy hoàn thành tối đa 3 bài và còn thừa 60 - 45 = 15 phút."
                ),
            },
            {
                "input": "4 0 40\n12 18 10 25",
                "explanation": (
                    "Với quỹ 40 phút, ba bài tập ngắn nhất cần 10 + 12 + 18 = 40 phút vừa khít quỹ thời gian. "
                    "Do đó số bài tối đa là 3 và thời gian còn dư là 0 phút."
                ),
            },
        ],
        "solution": (
            "n, h, m = map(int, input().split())\n"
            "t = list(map(int, input().split()))\n"
            "t.sort()\n"
            "quy = h * 60 + m\n"
            "so_bai = 0\n"
            "da_dung = 0\n"
            "for x in t:\n"
            "    if da_dung + x <= quy:\n"
            "        da_dung = da_dung + x\n"
            "        so_bai = so_bai + 1\n"
            "    else:\n"
            "        break\n"
            "print(so_bai, quy - da_dung)"
        ),
        "starterCode": (
            "n, h, m = map(int, input().split())\n"
            "t = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 1 0\n25 10 30 15 20", 1),
            ("4 0 40\n12 18 10 25", 1),
            ("3 0 10\n15 20 30", 1),
            ("1 2 30\n150", 1),
            ("6 1 30\n5 5 5 5 5 5", 2),
            ("8 2 15\n40 15 25 10 35 20 50 30", 2),
            ("10 0 55\n9 8 7 6 5 4 3 2 1 10", 2),
            ("500 10 0\n" + " ".join(str((i % 20) + 1) for i in range(500)), 2),
            ("10000 100 30\n" + " ".join(str((i * 7) % 50 + 1) for i in range(10000)), 2),
            ("50000 500 0\n" + " ".join(str((i * 13) % 100 + 1) for i in range(50000)), 2),
        ],
    },
    # 11. TG040
    {
        "id": "TG040",
        "title": "Số lần hai kim đồng hồ trùng khít",
        "filename": "KIMDONGHO.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên tháp đồng hồ lớn gần quảng trường trung tâm phường Hải Châu, hai chiếc kim giờ và kim phút quay đều đặn không ngừng suốt ngày đêm. "
            "Nhóm học sinh Trường Tiểu học Huỳnh Ngọc Huệ rất tò mò muốn theo dõi những khoảnh khắc hai chiếc kim nằm chồng khít lên nhau tạo thành một đường thẳng duy nhất. "
            "Các bạn bắt đầu tính từ đúng 0 giờ 0 phút của ngày thứ nhất, khi cả hai kim cùng chỉ thẳng lên số 12. "
            "Hãy giúp các bạn đếm số lần hai kim trùng nhau cho tới một thời điểm rất xa trong tương lai."
        ),
        "requirement": (
            "Một chiếc đồng hồ kim tiêu chuẩn chạy liên tục và đều đặn (kim giờ và kim phút đều di chuyển liên tục, không giật từng nấc) bắt đầu từ thời điểm 00:00 của ngày thứ 1. "
            "Cho thời điểm kết thúc là H giờ M phút của ngày thứ D (theo hệ 24 giờ, 0 <= H <= 23, 0 <= M <= 59). "
            "Hãy đếm tổng số lần kim giờ và kim phút trùng khít lên nhau trong suốt khoảng thời gian từ 00:00 ngày thứ 1 đến đúng H giờ M phút ngày thứ D, tính cả hai mốc đầu và cuối nếu tại đó hai kim trùng nhau."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên D, H, M cách nhau bởi dấu cách là thứ tự ngày, giờ và phút của thời điểm kết thúc."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số lần kim giờ và kim phút trùng khít lên nhau."
        ),
        "constraints": "1 <= D <= 10^9; 0 <= H <= 23; 0 <= M <= 59.",
        "subtests": [
            "Subtest 1 (40%): 1 <= D <= 100.",
            "Subtest 2 (60%): 1 <= D <= 10^9.",
        ],
        "examples": [
            {
                "input": "1 12 0",
                "explanation": (
                    "Từ 00:00 đến 12:00 cùng ngày thứ nhất là tròn 12 giờ đồng hồ. "
                    "Hai kim trùng nhau tại mốc 00:00, thêm 10 lần trong khoảng từ sau 1 giờ đến trước 11 giờ, và một lần nữa đúng lúc 12:00 nên có tất cả 12 lần."
                ),
            },
            {
                "input": "2 0 0",
                "explanation": (
                    "Khoảng thời gian này dài trọn vẹn 24 giờ từ 00:00 ngày 1 đến 00:00 ngày 2. "
                    "Trong ngày 1 hai kim gặp nhau 22 lần, cộng thêm mốc 00:00 ở đầu ngày 2 nên tổng số lần trùng khít là 23."
                ),
            },
        ],
        "solution": (
            "d, h, m = map(int, input().split())\n"
            "tong_phut = (d - 1) * 1440 + h * 60 + m\n"
            "so_lan = (tong_phut * 11) // 720 + 1\n"
            "print(so_lan)"
        ),
        "starterCode": (
            "d, h, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 12 0", 1),
            ("2 0 0", 1),
            ("1 0 0", 1),
            ("1 1 5", 1),
            ("1 1 6", 2),
            ("1 23 59", 2),
            ("10 6 30", 2),
            ("365 18 45", 2),
            ("1000000 12 0", 2),
            ("1000000000 23 59", 2),
        ],
    },
    # 12. TG041
    {
        "id": "TG041",
        "title": "Khoảng cách ngày qua nhiều thiên niên kỷ",
        "filename": "KHOANGCACHNGAY.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Câu lạc bộ Thiên văn nhí Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê lập bảng theo dõi các kỳ nhật thực trải dài hàng trăm triệu năm theo lịch Gregory. "
            "Để đo chu kỳ Trái Đất và Mặt Trăng, các bạn cần biết giữa hai mốc ngày tháng năm rất xa nhau có đúng bao nhiêu ngày cách biệt. "
            "Do số năm có thể lên tới hàng trăm triệu nên việc đếm từng ngày một sẽ không bao giờ kịp. "
            "Em hãy viết chương trình tính nhanh khoảng cách chính xác giữa hai mốc lịch ấy."
        ),
        "requirement": (
            "Cho hai mốc thời gian hợp lệ theo quy tắc lịch Gregory (năm nhuận là năm chia hết cho 400, hoặc chia hết cho 4 nhưng không chia hết cho 100): "
            "mốc thứ nhất là ngày D1 tháng M1 năm Y1 và mốc thứ hai là ngày D2 tháng M2 năm Y2, đảm bảo mốc thứ nhất không muộn hơn mốc thứ hai. "
            "Hãy tính chính xác số ngày chênh lệch từ mốc D1/M1/Y1 đến mốc D2/M2/Y2 (nếu hai mốc trùng nhau thì khoảng cách bằng 0)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số nguyên dương D1, M1, Y1 cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa ba số nguyên dương D2, M2, Y2 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số ngày chênh lệch giữa hai mốc lịch."
        ),
        "constraints": "1 <= Y1 <= Y2 <= 10^9; 1 <= M1, M2 <= 12; hai ngày đều hợp lệ theo lịch Gregory và mốc 1 không muộn hơn mốc 2.",
        "subtests": [
            "Subtest 1 (40%): 1 <= Y1 <= Y2 <= 5000.",
            "Subtest 2 (60%): 1 <= Y1 <= Y2 <= 10^9.",
        ],
        "examples": [
            {
                "input": "28 2 2024\n1 3 2024",
                "explanation": (
                    "Năm 2024 là năm nhuận nên tháng 2 có thêm ngày 29. "
                    "Từ ngày 28/2/2024 sang 29/2/2024 là 1 ngày và sang 1/3/2024 là thêm 1 ngày nữa, tổng khoảng cách bằng 2 ngày."
                ),
            },
            {
                "input": "1 1 2024\n1 1 2026",
                "explanation": (
                    "Năm 2024 là năm nhuận gồm 366 ngày, còn năm 2025 là năm thường gồm 365 ngày. "
                    "Cộng số ngày của cả hai năm lại, khoảng cách từ 1/1/2024 đến 1/1/2026 là 366 + 365 = 731 ngày."
                ),
            },
        ],
        "solution": (
            "d1, m1, y1 = map(int, input().split())\n"
            "d2, m2, y2 = map(int, input().split())\n"
            "if m1 <= 2:\n"
            "    y1 = y1 - 1\n"
            "    m1 = m1 + 12\n"
            "if m2 <= 2:\n"
            "    y2 = y2 - 1\n"
            "    m2 = m2 + 12\n"
            "s1 = 365 * y1 + y1 // 4 - y1 // 100 + y1 // 400 + (153 * m1 - 457) // 5 + d1\n"
            "s2 = 365 * y2 + y2 // 4 - y2 // 100 + y2 // 400 + (153 * m2 - 457) // 5 + d2\n"
            "print(s2 - s1)"
        ),
        "starterCode": (
            "d1, m1, y1 = map(int, input().split())\n"
            "d2, m2, y2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("28 2 2024\n1 3 2024", 1),
            ("1 1 2024\n1 1 2026", 1),
            ("15 8 2025\n15 8 2025", 1),
            ("28 2 1900\n1 3 1900", 1),
            ("28 2 2000\n1 3 2000", 2),
            ("1 1 1\n31 12 400", 2),
            ("29 2 2024\n29 2 2424", 2),
            ("1 1 2000\n1 1 1000000", 2),
            ("15 5 123456\n20 10 987654321", 2),
            ("1 1 1\n31 12 1000000000", 2),
        ],
    },
    # 13. DL036
    {
        "id": "DL036",
        "title": "Tổng chênh lệch các bậc cầu thang",
        "filename": "TONGKHOANGCACH.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuyến dã ngoại sáng chủ nhật đưa lớp 4C Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê đến tham quan khu danh thắng Ngũ Hành Sơn. "
            "Dọc lối đi ngắm cảnh có nhiều cột mốc đo độ cao ghi lại cao độ của từng điểm dừng chân nối tiếp nhau theo đúng lộ trình đoàn đi qua. "
            "Khi đi từ điểm này sang điểm liền sau, các bạn có lúc leo lên dốc, có lúc bước xuống bậc đá. "
            "Cô giáo hỏi tổng độ cao lên xuống giữa mọi cặp điểm dừng kế tiếp nhau suốt hành trình là bao nhiêu."
        ),
        "requirement": (
            "Cho một dãy gồm N số tự nhiên a_1, a_2, ..., a_N (N >= 2). "
            "Hãy tính tổng khoảng cách tuyệt đối giữa mọi cặp phần tử đứng liền kề nhau trong dãy: "
            "|a_2 - a_1| + |a_3 - a_2| + ... + |a_N - a_{N-1}|."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N là số phần tử của dãy. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng khoảng cách tuyệt đối giữa các phần tử liền kề."
        ),
        "constraints": "2 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500; 0 <= a_i <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 0 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5\n3 7 2 2 9",
                "explanation": (
                    "Bốn khoảng cách giữa các cặp số kế tiếp lần lượt là |7 - 3| = 4, |2 - 7| = 5, |2 - 2| = 0 và |9 - 2| = 7. "
                    "Cộng tất cả bốn giá trị này lại, ta được tổng bằng 4 + 5 + 0 + 7 = 16."
                ),
            },
            {
                "input": "4\n10 4 8 1",
                "explanation": (
                    "Các chênh lệch liên tiếp gồm |4 - 10| = 6, |8 - 4| = 4 và |1 - 8| = 7. "
                    "Tổng ba khoảng cách này là 6 + 4 + 7 = 17."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = 0\n"
            "for i in range(1, n):\n"
            "    tong = tong + abs(a[i] - a[i - 1])\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n3 7 2 2 9", 1),
            ("4\n10 4 8 1", 1),
            ("2\n5 5", 1),
            ("6\n1 2 3 4 5 6", 1),
            ("5\n100 0 100 0 100", 2),
            ("3\n0 1000000000 0", 2),
            ("8\n50 20 80 10 90 30 70 40", 2),
            ("1000\n" + " ".join(str((i * 17) % 100) for i in range(1000)), 2),
            ("20000\n" + " ".join(str(0 if i % 2 == 0 else 1000000) for i in range(20000)), 2),
            ("50000\n" + " ".join(str((i * 997) % 1000000000) for i in range(50000)), 2),
        ],
    },
    # 14. DL037
    {
        "id": "DL037",
        "title": "Kiểm tra dãy cột mốc cách đều nhau",
        "filename": "CAPSOCONG.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "yes_no",
        "largeLimit": True,
        "story": (
            "Chiều thứ năm, đội xe đạp thiếu nhi Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê đạp xe dọc con đường ven biển Hoàng Sa thoáng gió. "
            "Hàng cây dừa mới trồng dọc vỉa hè được gắn bảng đánh dấu khoảng cách tính từ đầu tuyến đường theo đúng thứ tự đi qua. "
            "Các bạn muốn kiểm tra xem ban quản lý công viên có đặt các tấm bảng cách đều đặn nhau từng khoảng bằng nhau (theo chiều tăng đều, giảm đều hoặc giữ nguyên) hay không. "
            "Em hãy viết chương trình kiểm tra nhanh dãy số đo đó."
        ),
        "requirement": (
            "Cho một dãy gồm N số tự nhiên a_1, a_2, ..., a_N (N >= 2) giữ nguyên theo thứ tự đã cho. "
            "Dãy số được gọi là một cấp số cộng nếu hiệu giữa hai phần tử liền kề a_{i+1} - a_i luôn bằng nhau với mọi i từ 1 đến N - 1 (hiệu này có thể dương, âm hoặc bằng 0). "
            "Hãy kiểm tra và in YES nếu dãy tạo thành cấp số cộng, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N là số lượng phần tử của dãy. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In ra YES nếu dãy đã cho là cấp số cộng, ngược lại in ra NO."
        ),
        "constraints": "2 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500; 0 <= a_i <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 0 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5\n4 9 14 19 24",
                "explanation": (
                    "Hiệu giữa các số liền kề lần lượt là 9 - 4 = 5, 14 - 9 = 5, 19 - 14 = 5 và 24 - 19 = 5. "
                    "Mọi bước nhảy đều không đổi bằng 5 nên dãy là cấp số cộng và chương trình in YES."
                ),
            },
            {
                "input": "4\n2 6 10 15",
                "explanation": (
                    "Hai hiệu đầu đều bằng 4 (6 - 2 = 4 và 10 - 6 = 4), nhưng hiệu cuối cùng là 15 - 10 = 5 lại khác 4. "
                    "Vì khoảng cách không đồng đều nên dãy không phải cấp số cộng và kết quả là NO."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "hieu = a[1] - a[0]\n"
            "dung = True\n"
            "for i in range(2, n):\n"
            "    if a[i] - a[i - 1] != hieu:\n"
            "        dung = False\n"
            "        break\n"
            "if dung:\n"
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
            ("5\n4 9 14 19 24", 1),
            ("4\n2 6 10 15", 1),
            ("2\n100 3", 1),
            ("5\n7 7 7 7 7", 1),
            ("6\n20 17 14 11 8 5", 2),
            ("5\n1 3 5 7 8", 2),
            ("4\n10 20 10 20", 2),
            ("10000\n" + " ".join(str(5 + 3 * i) for i in range(10000)), 2),
            ("20000\n" + " ".join(str(1000000000 - 1000 * i) for i in range(20000)), 2),
            ("50000\n" + " ".join(str(i * 10 if i < 49999 else i * 10 + 1) for i in range(50000)), 2),
        ],
    },
    # 15. DL038
    {
        "id": "DL038",
        "title": "Phân nhóm điểm thưởng theo mức chuẩn",
        "filename": "CHIANHOMTHEOK.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong ngày hội Đọc sách mùa xuân tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, học sinh quyên góp nhiều truyện tranh và sách khoa học. "
            "Thư viện ghi số trang từng quyển rồi chia toàn bộ sách mới thành hai kệ theo một ngưỡng số trang chuẩn. "
            "Những cuốn mỏng hơn ngưỡng xếp lên kệ khởi động, còn những cuốn từ ngưỡng trở lên xếp lên kệ khám phá. "
            "Cô thủ thư cần thống kê số cuốn và tổng số trang kệ khởi động cùng tổng số trang kệ khám phá."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N và một số nguyên dương K. "
            "Chia các phần tử của dãy thành hai nhóm: nhóm thứ nhất gồm các số nhỏ hơn hẳn K (a_i < K), nhóm thứ hai gồm các số lớn hơn hoặc bằng K (a_i >= K). "
            "Hãy tính và in ra ba số: số lượng phần tử thuộc nhóm nhỏ hơn K, tổng các phần tử thuộc nhóm nhỏ hơn K, và tổng các phần tử thuộc nhóm lớn hơn hoặc bằng K."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất chứa ba số nguyên không âm cách nhau bởi dấu cách: số phần tử nhỏ hơn K, tổng các phần tử nhỏ hơn K và tổng các phần tử lớn hơn hoặc bằng K."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= K <= 10^9; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; 0 <= a_i, K <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= a_i <= 10^9; 1 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 10\n4 12 9 10 3 15",
                "explanation": (
                    "Các số nhỏ hơn 10 gồm 4, 9 và 3 nên nhóm này có 3 phần tử với tổng bằng 4 + 9 + 3 = 16. "
                    "Các số lớn hơn hoặc bằng 10 gồm 12, 10 và 15 có tổng bằng 37, vì vậy ba số cần in là 3, 16 và 37."
                ),
            },
            {
                "input": "5 7\n7 2 5 8 1",
                "explanation": (
                    "Nhóm nhỏ hơn 7 có 3 số là 2, 5 và 1 với tổng bằng 8. "
                    "Nhóm từ 7 trở lên gồm 7 và 8 có tổng bằng 15 nên chương trình xuất 3 8 15."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "dem_nho = 0\n"
            "tong_nho = 0\n"
            "tong_lon = 0\n"
            "for x in a:\n"
            "    if x < k:\n"
            "        dem_nho = dem_nho + 1\n"
            "        tong_nho = tong_nho + x\n"
            "    else:\n"
            "        tong_lon = tong_lon + x\n"
            "print(dem_nho, tong_nho, tong_lon)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 10\n4 12 9 10 3 15", 1),
            ("5 7\n7 2 5 8 1", 1),
            ("4 1\n0 0 0 0", 1),
            ("4 5\n5 6 7 8", 1),
            ("5 100\n10 20 30 40 50", 2),
            ("1 50\n50", 2),
            ("6 1000000000\n999999999 1000000000 0 500000000 1000000000 1", 2),
            ("1000 500\n" + " ".join(str(i) for i in range(1000)), 2),
            ("20000 100000\n" + " ".join(str((i * 17) % 200000) for i in range(20000)), 2),
            ("50000 500000000\n" + " ".join(str((i * 1234567) % 1000000000) for i in range(50000)), 2),
        ],
    },
    # 16. DL039
    {
        "id": "DL039",
        "title": "Đoạn số chẵn liên tiếp tổng lớn nhất",
        "filename": "DOANCHANMAX.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại hội chợ khoa học Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, nhóm bạn làm trò chơi gom viên năng lượng dọc một hàng ô vuông. "
            "Mỗi ô chứa một số tự nhiên viên năng lượng, nhưng chiếc xe đồ chơi chỉ được gom liên tiếp các ô mang số chẵn đứng sát nhau. "
            "Hễ gặp ô mang số lẻ, xe phải kết thúc lượt gom đó và bắt đầu lượt mới ở phía sau. "
            "Các bạn muốn tìm tổng năng lượng lớn nhất gom được trong một lượt duy nhất."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Hãy tìm tổng lớn nhất của một đoạn con liên tiếp chỉ gồm toàn các số chẵn trong dãy. "
            "Nếu trong dãy không có số chẵn nào (tất cả đều là số lẻ) thì in ra 0."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N là số lượng phần tử của dãy. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng lớn nhất của đoạn con liên tiếp gồm toàn số chẵn."
        ),
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; 0 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "7\n2 4 3 6 8 1 10",
                "explanation": (
                    "Dãy chứa ba đoạn toàn số chẵn là [2, 4] có tổng 6, [6, 8] có tổng 14 và [10] có tổng 10. "
                    "Trong ba đoạn đó, tổng lớn nhất đạt được là 14."
                ),
            },
            {
                "input": "6\n5 4 6 2 7 8",
                "explanation": (
                    "Hai đoạn chẵn liên tiếp trong dãy là [4, 6, 2] có tổng 12 và [8] có tổng 8. "
                    "So sánh hai tổng này ta nhận giá trị lớn nhất là 12."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "hien_tai = 0\n"
            "lon_nhat = 0\n"
            "for x in a:\n"
            "    if x % 2 == 0:\n"
            "        hien_tai = hien_tai + x\n"
            "        if hien_tai > lon_nhat:\n"
            "            lon_nhat = hien_tai\n"
            "    else:\n"
            "        hien_tai = 0\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7\n2 4 3 6 8 1 10", 1),
            ("6\n5 4 6 2 7 8", 1),
            ("5\n1 3 5 7 9", 1),
            ("4\n0 0 0 0", 1),
            ("1\n18", 2),
            ("5\n2 4 6 8 10", 2),
            ("7\n1000000000 1000000000 1 800000000 800000000 800000000 3", 2),
            ("1000\n" + " ".join(str(2 if i % 10 != 0 else 1) for i in range(1000)), 2),
            ("20000\n" + " ".join(str((i * 4) if i % 25 != 0 else 3) for i in range(20000)), 2),
            ("50000\n" + " ".join(str(1000000000 if i != 25000 else 1) for i in range(50000)), 2),
        ],
    },
    # 17. DL040
    {
        "id": "DL040",
        "title": "Đếm cặp số đứng sai thứ tự",
        "filename": "CAPNGHICHTHE.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trước lễ chào cờ tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, thầy tổng phụ trách xếp hàng học sinh lớp 5 theo chiều cao tăng dần để chụp ảnh. "
            "Lúc mới tập hợp, hàng đứng còn lộn xộn nên nhiều bạn cao lại đứng trước những bạn thấp hơn mình. "
            "Mỗi cặp gồm một bạn đứng trước nhưng có chiều cao lớn hơn hẳn một bạn đứng sau được thầy gọi vui là cặp ngược trật tự. "
            "Thầy đố cả lớp đếm xem hàng hiện tại có bao nhiêu cặp ngược trật tự."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Một cặp chỉ số (i, j) được gọi là cặp nghịch thế nếu 1 <= i < j <= N và a_i > a_j. "
            "Hãy đếm tổng số cặp nghịch thế xuất hiện trong dãy đã cho."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N là độ dài của dãy số. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng số cặp nghịch thế trong dãy."
        ),
        "constraints": "2 <= N <= 1000; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100.",
            "Subtest 2 (60%): 2 <= N <= 1000.",
        ],
        "examples": [
            {
                "input": "5\n3 1 4 2 5",
                "explanation": (
                    "Xét mọi cặp đứng trước lớn hơn đứng sau trong dãy: số 3 đứng trước 1 và 2 tạo 2 cặp, số 4 đứng trước 2 tạo thêm 1 cặp. "
                    "Không còn cặp nào khác thỏa mãn nên tổng số cặp nghịch thế là 3."
                ),
            },
            {
                "input": "4\n9 7 5 2",
                "explanation": (
                    "Vì dãy đang giảm chặt hoàn toàn nên mọi cặp hai số bất kỳ đều là cặp nghịch thế. "
                    "Ta có sáu cặp là (9, 7), (9, 5), (9, 2), (7, 5), (7, 2) và (5, 2), nên kết quả là 6."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = 0\n"
            "for i in range(n - 1):\n"
            "    ai = a[i]\n"
            "    for j in range(i + 1, n):\n"
            "        if ai > a[j]:\n"
            "            dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n3 1 4 2 5", 1),
            ("4\n9 7 5 2", 1),
            ("5\n1 2 3 4 5", 1),
            ("4\n5 5 5 5", 1),
            ("6\n2 4 1 3 5 0", 2),
            ("8\n10 10 5 5 2 2 1 1", 2),
            ("200\n" + " ".join(str(200 - i) for i in range(200)), 2),
            ("500\n" + " ".join(str((i * 37) % 100) for i in range(500)), 2),
            ("800\n" + " ".join(str(i % 2) for i in range(800)), 2),
            ("1000\n" + " ".join(str(1000 - i) for i in range(1000)), 2),
        ],
    },
    # 18. DL041
    {
        "id": "DL041",
        "title": "Đoạn liên tiếp ngắn nhất đủ mục tiêu",
        "filename": "DOANNGANNHATK.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Chi đội Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê phát động phong trào nuôi heo đất quyên góp tặng bạn vùng cao Hòa Bắc. "
            "Mỗi ngày suốt cả học kỳ, lớp ghi vào sổ tay số nghìn đồng cả lớp góp thêm vào ống heo. "
            "Ban chỉ huy liên đội muốn vinh danh khoảng ngày liên tiếp ngắn nhất mà tổng số tiền lớp góp trong khoảng đó đạt từ mức chỉ tiêu đề ra trở lên. "
            "Nếu có nhiều khoảng ngắn bằng nhau, lớp sẽ chọn khoảng diễn ra sớm nhất trong sổ ghi chép."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, a_2, ..., a_N (đánh số vị trí từ 1 đến N) và một số nguyên dương K. "
            "Hãy tìm một đoạn con liên tiếp từ vị trí L đến vị trí R (1 <= L <= R <= N) có tổng các phần tử lớn hơn hoặc bằng K sao cho độ dài (R - L + 1) là nhỏ nhất có thể. "
            "Nếu có nhiều đoạn cùng đạt độ dài nhỏ nhất, hãy chọn đoạn có vị trí bắt đầu L nhỏ nhất. "
            "Nếu không tồn tại đoạn con nào có tổng >= K thì dòng 1 in 0 và dòng 2 in 0 0."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng thứ nhất in độ dài ngắn nhất tìm được (hoặc 0 nếu không tồn tại). "
            "Dòng thứ hai in hai số nguyên L và R cách nhau bởi một dấu cách là vị trí bắt đầu và kết thúc (1-based) của đoạn đó (hoặc 0 0 nếu không tồn tại)."
        ),
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^9; 1 <= K <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 11\n2 3 1 5 4 3",
                "explanation": (
                    "Đoạn gồm ba phần tử từ vị trí 4 đến vị trí 6 là [5, 4, 3] có tổng bằng 12 đạt mức tối thiểu 11. "
                    "Mọi đoạn độ dài 1 hoặc 2 đều có tổng tối đa là 9 nên nhỏ hơn 11, vì vậy độ dài ngắn nhất là 3 tại đoạn 4 6."
                ),
            },
            {
                "input": "5 7\n1 4 4 2 3",
                "explanation": (
                    "Không có phần tử đơn lẻ nào từ 7 trở lên nên độ dài tối thiểu phải từ 2 trở lên. "
                    "Đoạn hai phần tử [4, 4] tại vị trí 2 đến 3 có tổng 8 >= 7 và là đoạn ngắn nhất duy nhất, nên chương trình in 2 rồi 2 3."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "trai = 0\n"
            "tong = 0\n"
            "best_len = n + 1\n"
            "best_l = 0\n"
            "best_r = 0\n"
            "for phai in range(n):\n"
            "    tong = tong + a[phai]\n"
            "    while tong >= k:\n"
            "        do_dai = phai - trai + 1\n"
            "        if do_dai < best_len:\n"
            "            best_len = do_dai\n"
            "            best_l = trai + 1\n"
            "            best_r = phai + 1\n"
            "        tong = tong - a[trai]\n"
            "        trai = trai + 1\n"
            "if best_len == n + 1:\n"
            "    print(0)\n"
            "    print(0, 0)\n"
            "else:\n"
            "    print(best_len)\n"
            "    print(best_l, best_r)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 11\n2 3 1 5 4 3", 1),
            ("5 7\n1 4 4 2 3", 1),
            ("4 100\n10 20 30 15", 1),
            ("5 5\n1 5 1 5 1", 1),
            ("4 5\n3 2 4 1", 2),
            ("6 21\n1 2 3 4 5 6", 2),
            ("5 10000000000\n1000000000 1000000000 1000000000 1000000000 1000000000", 2),
            ("1000 500\n" + " ".join(str((i % 10) + 1) for i in range(1000)), 2),
            ("20000 100000\n" + " ".join(str((i % 50) + 1) for i in range(20000)), 2),
            ("50000 5000000000\n" + " ".join(str(1000000000 if 24995 <= i <= 25000 else 1) for i in range(50000)), 2),
        ],
    },
    # 19. DT036
    {
        "id": "DT036",
        "title": "Chọn cặp thẻ chia hết cho nhau",
        "filename": "CAPCHIAHETNHAU.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong tiết Toán vui cuối tuần ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, cô giáo trải lên bàn một dãy thẻ gỗ in các số nguyên dương. "
            "Các bạn chơi trò ghép đôi bằng cách chọn ra hai tấm thẻ nằm ở hai vị trí khác nhau bất kỳ trong hàng. "
            "Một cặp thẻ được tính là cặp ăn ý nếu số lớn hơn chia hết cho số nhỏ hơn, kể cả trường hợp hai tấm thẻ ghi hai số bằng hệt nhau. "
            "Bạn Bảo muốn đếm xem từ dãy thẻ trên bàn có bao nhiêu cặp ăn ý như thế."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. "
            "Hãy đếm số cặp chỉ số (i, j) thỏa mãn 1 <= i < j <= N sao cho a_i chia hết cho a_j hoặc a_j chia hết cho a_i."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N là số lượng tấm thẻ. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số cặp chỉ số (i, j) với i < j thỏa mãn điều kiện chia hết."
        ),
        "constraints": "2 <= N <= 100; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 20; 1 <= a_i <= 100.",
            "Subtest 2 (60%): 2 <= N <= 100; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n2 4 5 8",
                "explanation": (
                    "Xét sáu cặp vị trí (i, j), ta có 4 chia hết cho 2, 8 chia hết cho 2 và 8 chia hết cho 4. "
                    "Số 5 không tạo cặp chia hết với số nào khác nên tổng số cặp hợp lệ là 3."
                ),
            },
            {
                "input": "5\n6 3 6 9 2",
                "explanation": (
                    "Thẻ 6 đầu tiên ghép ăn ý với 3, 6 và 2 (3 cặp); thẻ 3 ghép với 6 và 9 (2 cặp); thẻ 6 thứ hai ghép với 2 (1 cặp). "
                    "Cộng tất cả các cặp vị trí khác nhau lại, ta thu được 6 cặp."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem = 0\n"
            "for i in range(n - 1):\n"
            "    for j in range(i + 1, n):\n"
            "        x = a[i]\n"
            "        y = a[j]\n"
            "        if x % y == 0 or y % x == 0:\n"
            "            dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\n2 4 5 8", 1),
            ("5\n6 3 6 9 2", 1),
            ("4\n3 5 7 11", 1),
            ("5\n1 1 1 1 1", 1),
            ("6\n1 2 4 8 16 32", 2),
            ("7\n12 4 6 3 2 9 18", 2),
            ("10\n1000000 500000 250000 100000 10 5 2 1 3 7", 2),
            ("50\n" + " ".join(str(i + 1) for i in range(50)), 2),
            ("80\n" + " ".join(str(2 ** (i % 10)) for i in range(80)), 2),
            ("100\n" + " ".join(str(i + 1) for i in range(100)), 2),
        ],
    },
    # 20. DT037
    {
        "id": "DT037",
        "title": "Số ba chữ số có tích chữ số lẻ",
        "filename": "TICH3CHUSOLE.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho hội thi Rung chuông vàng tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, ban tổ chức in hàng loạt thẻ báo danh đánh số liên tiếp gồm đúng ba chữ số. "
            "Theo quy ước vui của đội cổ vũ, những tấm thẻ có tích ba chữ số là một số lẻ được gọi là thẻ năng lượng. "
            "Biết dãy thẻ phát cho khối lớp 5 chạy từ một số bắt đầu đến một số kết thúc cho trước, bạn Thư muốn đếm nhanh có bao nhiêu thẻ năng lượng trong khối mình."
        ),
        "requirement": (
            "Cho hai số tự nhiên L và R thỏa mãn 100 <= L <= R <= 999. "
            "Hãy đếm có bao nhiêu số tự nhiên x trong đoạn từ L đến R (tính cả L và R) sao cho tích của cả ba chữ số tạo nên x là một số lẻ."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương L và R cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số lượng số trong đoạn [L, R] có tích ba chữ số là số lẻ."
        ),
        "constraints": "100 <= L <= R <= 999.",
        "subtests": [
            "Subtest 1 (40%): R - L <= 100.",
            "Subtest 2 (60%): 100 <= L <= R <= 999.",
        ],
        "examples": [
            {
                "input": "110 120",
                "explanation": (
                    "Trong đoạn từ 110 đến 120 chỉ có năm số có tích ba chữ số là số lẻ gồm 111, 113, 115, 117 và 119. "
                    "Mọi số còn lại đều chứa chữ số 0 hoặc chữ số chẵn nên tích chữ số là số chẵn, do đó đáp số là 5."
                ),
            },
            {
                "input": "110 135",
                "explanation": (
                    "Từ 110 đến 129 có năm số thỏa mãn là 111, 113, 115, 117 và 119 vì các số hàng chục 2 đều có tích chẵn. "
                    "Trong phần từ 130 đến 135 có thêm ba số 131, 133 và 135 nên tổng cộng tìm được 8 số."
                ),
            },
        ],
        "solution": (
            "l, r = map(int, input().split())\n"
            "dem = 0\n"
            "for x in range(l, r + 1):\n"
            "    tram = x // 100\n"
            "    chuc = (x // 10) % 10\n"
            "    don_vi = x % 10\n"
            "    if (tram * chuc * don_vi) % 2 == 1:\n"
            "        dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("110 120", 1),
            ("110 135", 1),
            ("200 299", 1),
            ("111 111", 1),
            ("100 199", 2),
            ("300 599", 2),
            ("750 999", 2),
            ("500 800", 2),
            ("100 999", 2),
            ("900 999", 2),
        ],
    },
    # 21. DT038
    {
        "id": "DT038",
        "title": "Đường đi chú kiến tránh ô gạch hỏng",
        "filename": "DUONGDITRANHO.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sau cơn mưa rào buổi sáng, sân gạch chữ nhật của Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê có một viên gạch đọng vũng nước nhỏ. "
            "Một chú kiến đứng ở ô góc trên bên trái muốn tha mẩu bánh về tổ ở ô góc dưới bên phải. "
            "Chú kiến luôn đi ngắn nhất bằng cách chỉ bò sang phải hoặc xuống dưới từng ô một và tuyệt đối tránh ô có vũng nước. "
            "Em hãy đếm xem chú kiến có bao nhiêu tuyến đường khác nhau về tới tổ."
        ),
        "requirement": (
            "Cho một bảng lưới chữ nhật gồm M hàng (đánh số từ 1 đến M từ trên xuống dưới) và N cột (đánh số từ 1 đến N từ trái sang phải). "
            "Trên lưới có đúng một ô bị hỏng tại hàng bx, cột by không được đi qua (đảm bảo ô hỏng khác ô xuất phát (1, 1) và khác ô đích (M, N)). "
            "Mỗi bước chú kiến chỉ được đi từ ô (r, c) sang ô (r, c + 1) hoặc xuống ô (r + 1, c) mà không ra ngoài lưới và không đi vào ô (bx, by). "
            "Hãy đếm tổng số cách đi khác nhau từ ô (1, 1) đến ô (M, N)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương M và N cách nhau bởi dấu cách là số hàng và số cột của lưới. "
            "Dòng thứ hai chứa hai số nguyên dương bx và by cách nhau bởi dấu cách là tọa độ hàng và cột của ô bị hỏng."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số cách đi hợp lệ từ ô (1, 1) đến ô (M, N)."
        ),
        "constraints": "2 <= M, N <= 15; 1 <= bx <= M; 1 <= by <= N; (bx, by) khác (1, 1) và khác (M, N).",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 6.",
            "Subtest 2 (60%): 2 <= M, N <= 15.",
        ],
        "examples": [
            {
                "input": "3 3\n2 2",
                "explanation": (
                    "Lưới 3 hàng 3 cột bị chặn ngay ô chính giữa (2, 2) nên chú kiến không thể đi xuyên qua tâm lưới. "
                    "Chú chỉ còn đúng 2 con đường vòng dọc theo mép trên sang phải rồi xuống, hoặc dọc theo mép trái xuống dưới rồi sang phải."
                ),
            },
            {
                "input": "3 4\n2 3",
                "explanation": (
                    "Nếu không có ô hỏng thì lưới 3x4 có tất cả 10 đường đi từ (1, 1) đến (3, 4). "
                    "Có 6 đường đi xuyên qua ô (2, 3) bị loại bỏ nên số đường hợp lệ còn lại là 10 - 6 = 4."
                ),
            },
        ],
        "solution": (
            "m, n = map(int, input().split())\n"
            "bx, by = map(int, input().split())\n"
            "dp = []\n"
            "for i in range(m + 1):\n"
            "    dp.append([0] * (n + 1))\n"
            "dp[1][1] = 1\n"
            "for i in range(1, m + 1):\n"
            "    for j in range(1, n + 1):\n"
            "        if i == 1 and j == 1:\n"
            "            continue\n"
            "        if i == bx and j == by:\n"
            "            dp[i][j] = 0\n"
            "        else:\n"
            "            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]\n"
            "print(dp[m][n])"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bx, by = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 3\n2 2", 1),
            ("3 4\n2 3", 1),
            ("2 2\n1 2", 1),
            ("4 4\n1 2", 1),
            ("5 5\n3 3", 2),
            ("6 8\n1 4", 2),
            ("8 6\n5 1", 2),
            ("10 10\n5 5", 2),
            ("12 14\n6 7", 2),
            ("15 15\n8 8", 2),
        ],
    },
    # 22. DT039
    {
        "id": "DT039",
        "title": "Số cách tách kẹo thành các phần",
        "filename": "PHANTICHTONG.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhân buổi liên hoan cuối học kỳ tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo mang đến một hộp kẹo dẻo giống hệt nhau để chia vào các túi quà nhỏ. "
            "Các bạn có thể gom tất cả vào một túi lớn hoặc chia thành nhiều túi nhỏ hơn miễn sao mỗi túi có ít nhất một viên kẹo. "
            "Hai cách chia chỉ đổi thứ tự đặt các túi với nhau được xem là hoàn toàn giống nhau. "
            "Em hãy tính xem với một số lượng viên kẹo cho trước, lớp có tất cả bao nhiêu cách chia khác nhau."
        ),
        "requirement": (
            "Cho một số nguyên dương N. "
            "Hãy đếm số cách phân tích N thành tổng của một hoặc nhiều số nguyên dương sao cho thứ tự các số hạng không quan trọng (nói cách khác, số cách viết N = x_1 + x_2 + ... + x_k với k >= 1 và 1 <= x_1 <= x_2 <= ... <= x_k)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương N."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số cách phân tích N thành tổng các số nguyên dương không giảm."
        ),
        "constraints": "1 <= N <= 60.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 15.",
            "Subtest 2 (60%): 1 <= N <= 60.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Số 4 có thể tách thành tổng không giảm theo đúng năm cách: 4, 1 + 3, 2 + 2, 1 + 1 + 2 và 1 + 1 + 1 + 1. "
                    "Vì hai cách 1 + 3 và 3 + 1 tính là một nên tổng số cách phân tích là 5."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Liệt kê đầy đủ các tổng không giảm có giá trị bằng 5 gồm: 5, 1 + 4, 2 + 3, 1 + 1 + 3, 1 + 2 + 2, 1 + 1 + 1 + 2 và 1 + 1 + 1 + 1 + 1. "
                    "Đếm trọn vẹn tất cả, ta nhận được đúng 7 cách."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "dp = []\n"
            "for i in range(n + 1):\n"
            "    dp.append([0] * (n + 1))\n"
            "for lon_nhat in range(n + 1):\n"
            "    dp[0][lon_nhat] = 1\n"
            "for tong in range(1, n + 1):\n"
            "    for lon_nhat in range(1, n + 1):\n"
            "        dp[tong][lon_nhat] = dp[tong][lon_nhat - 1]\n"
            "        if tong >= lon_nhat:\n"
            "            dp[tong][lon_nhat] = dp[tong][lon_nhat] + dp[tong - lon_nhat][lon_nhat]\n"
            "print(dp[n][n])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4", 1),
            ("5", 1),
            ("1", 1),
            ("10", 1),
            ("15", 2),
            ("20", 2),
            ("30", 2),
            ("40", 2),
            ("50", 2),
            ("60", 2),
        ],
    },
    # 23. DT040
    {
        "id": "DT040",
        "title": "Đếm bộ ba vị trí tăng dần chặt",
        "filename": "BOBATANGCHAT.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sáng thứ bảy tại vườn ươm Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, câu lạc bộ Xanh đặt một hàng dài các chậu hoa giấy dọc lối vào. "
            "Mỗi chậu cây được đo chiều cao cẩn thận và ghi thành một dãy số tự nhiên. "
            "Nhóm trang trí muốn chọn ra đúng ba chậu giữ nguyên thứ tự đứng sao cho chậu trước thấp hơn hẳn chậu giữa, còn chậu giữa thấp hơn hẳn chậu sau. "
            "Các bạn nhờ em đếm xem có tất cả bao nhiêu cách chọn bộ ba ấy."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Hãy đếm số bộ ba chỉ số (i, j, k) thỏa mãn 1 <= i < j < k <= N và a_i < a_j < a_k."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N là số phần tử của dãy. "
            "Dòng thứ hai chứa N số tự nhiên a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số bộ ba chỉ số (i, j, k) tăng chặt tìm được."
        ),
        "constraints": "3 <= N <= 100; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 20.",
            "Subtest 2 (60%): 3 <= N <= 100.",
        ],
        "examples": [
            {
                "input": "5\n2 5 3 4 6",
                "explanation": (
                    "Các bộ ba giữ nguyên thứ tự đứng và tăng dần chặt gồm (2, 5, 6), (2, 3, 4), (2, 3, 6), (2, 4, 6) và (3, 4, 6). "
                    "Đếm đầy đủ ta thu được đúng 5 bộ ba thỏa mãn."
                ),
            },
            {
                "input": "4\n1 2 3 4",
                "explanation": (
                    "Vì cả dãy đã tăng dần chặt nên bất kỳ cách chọn ba vị trí khác nhau nào cũng tạo thành bộ ba hợp lệ. "
                    "Các bộ ba là (1, 2, 3), (1, 2, 4), (1, 3, 4) và (2, 3, 4), tức có tất cả 4 cách."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = 0\n"
            "for j in range(1, n - 1):\n"
            "    trai = 0\n"
            "    for i in range(j):\n"
            "        if a[i] < a[j]:\n"
            "            trai = trai + 1\n"
            "    phai = 0\n"
            "    for k in range(j + 1, n):\n"
            "        if a[k] > a[j]:\n"
            "            phai = phai + 1\n"
            "    tong = tong + trai * phai\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n2 5 3 4 6", 1),
            ("4\n1 2 3 4", 1),
            ("5\n9 7 5 3 1", 1),
            ("5\n4 4 4 4 4", 1),
            ("6\n1 3 2 4 3 5", 2),
            ("8\n10 20 10 30 20 40 30 50", 2),
            ("30\n" + " ".join(str((i * 11) % 25) for i in range(30)), 2),
            ("60\n" + " ".join(str(i) for i in range(60)), 2),
            ("80\n" + " ".join(str((i * 19) % 40) for i in range(80)), 2),
            ("100\n" + " ".join(str(i * 10000000) for i in range(100)), 2),
        ],
    },
    # 24. DT041
    {
        "id": "DT041",
        "title": "Đếm tam giác nguyên theo chu vi",
        "filename": "TAMGIACCHUVI.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong xưởng thủ công của câu lạc bộ STEM Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, các bạn uốn dây thép có chiều dài nguyên xăng-ti-mét thành khung tam giác treo đèn lồng. "
            "Mỗi khung phải có cả ba cạnh là số nguyên dương và dùng khít hết chiều dài sợi dây ban đầu. "
            "Hai khung có cùng bộ ba độ dài cạnh chỉ khác hướng đặt được xem là một mẫu duy nhất. "
            "Với sợi dây rất dài, em hãy giúp câu lạc bộ đếm nhanh số mẫu tam giác tạo được."
        ),
        "requirement": (
            "Cho số nguyên dương N là chu vi của hình tam giác. "
            "Hãy đếm số bộ ba số nguyên dương (a, b, c) thỏa mãn đồng thời ba điều kiện: "
            "a <= b <= c, a + b + c = N, và a + b > c (tạo thành một tam giác không suy biến)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương N là chu vi của tam giác."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số lượng tam giác khác nhau có chu vi bằng N."
        ),
        "constraints": "3 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 1000.",
            "Subtest 2 (60%): 3 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "7",
                "explanation": (
                    "Với chu vi bằng 7, các bộ ba cạnh nguyên không giảm thỏa bất đẳng thức tam giác gồm (1, 3, 3) và (2, 2, 3). "
                    "Bộ (1, 2, 4) không hợp lệ vì 1 + 2 không lớn hơn 4, do đó chỉ có 2 tam giác."
                ),
            },
            {
                "input": "11",
                "explanation": (
                    "Liệt kê mọi bộ ba cạnh nguyên có tổng 11 và a + b > c ta được bốn mẫu là (1, 5, 5), (2, 4, 5), (3, 3, 5) và (3, 4, 4). "
                    "Như vậy tổng số mẫu tam giác khác nhau tạo thành là 4."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "if n % 2 == 0:\n"
            "    kq = (n * n + 24) // 48\n"
            "else:\n"
            "    kq = ((n + 3) * (n + 3) + 24) // 48\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7", 1),
            ("11", 1),
            ("3", 1),
            ("4", 1),
            ("12", 2),
            ("100", 2),
            ("999", 2),
            ("100000", 2),
            ("999999999", 2),
            ("1000000000", 2),
        ],
    },
    # 25. DT042
    {
        "id": "DT042",
        "title": "Chọn ba số phân biệt lập cấp số cộng",
        "filename": "CHONCAPSOCONG.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị cho lễ hội toán học tại Cung Văn hóa Thiếu nhi Đà Nẵng, nhóm học sinh Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê làm bộ thẻ số từ 1 đến N. "
            "Người chơi rút ba tấm thẻ khác nhau rồi xếp tăng dần; bộ thẻ được thưởng nếu hai khoảng cách giữa các số kề nhau bằng đúng nhau. "
            "Khi số tấm thẻ lên tới hàng trăm triệu, nhóm muốn biết có bao nhiêu bộ thẻ thưởng. "
            "Vì kết quả rất lớn nên chỉ cần in phần dư khi chia cho 1000000007."
        ),
        "requirement": (
            "Cho số nguyên dương N. "
            "Hãy đếm số bộ ba số nguyên dương (a, b, c) thỏa mãn 1 <= a < b < c <= N sao cho ba số a, b, c lập thành một cấp số cộng (tức là b - a = c - b). "
            "Do kết quả có thể rất lớn, hãy in ra phần dư của số lượng bộ ba tìm được khi chia cho 1000000007."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương N."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số lượng bộ ba cấp số cộng sau khi chia lấy dư cho 1000000007."
        ),
        "constraints": "3 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 10^6.",
            "Subtest 2 (60%): 3 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Từ tập năm số {1, 2, 3, 4, 5}, các bộ ba tăng dần tạo cấp số cộng gồm (1, 2, 3), (2, 3, 4), (3, 4, 5) với công sai 1 và (1, 3, 5) với công sai 2. "
                    "Tổng cộng có 4 bộ ba hợp lệ nên phần dư chia 1000000007 vẫn là 4."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Ngoài bốn bộ ba của tập từ 1 đến 5, khi thêm số 6 ta có thêm hai bộ mới là (4, 5, 6) và (2, 4, 6). "
                    "Tất cả hợp lại tạo thành đúng 6 bộ ba cấp số cộng."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "mod = 1000000007\n"
            "so_chan = n // 2\n"
            "so_le = (n + 1) // 2\n"
            "cach_chan = so_chan * (so_chan - 1) // 2\n"
            "cach_le = so_le * (so_le - 1) // 2\n"
            "print((cach_chan + cach_le) % mod)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5", 1),
            ("6", 1),
            ("3", 1),
            ("4", 1),
            ("7", 2),
            ("100", 2),
            ("100000", 2),
            ("1000000", 2),
            ("999999999", 2),
            ("1000000000", 2),
        ],
    },
]
