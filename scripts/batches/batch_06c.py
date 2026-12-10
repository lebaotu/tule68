# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 6 - Phần 3 (6C): 25 bài gốc (MP030..MP036, LH030..LH035, TU030..TU035, TT030..TT035).
"""

PROBLEMS = [
    # 1. MP030
    {
        "id": "MP030",
        "title": "Robot hút bụi dọc hành lang",
        "filename": "HUTBUI.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng thứ hai, câu lạc bộ Khoa học Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê thử nghiệm chiếc robot hút bụi mini dọc hành lang thư viện. "
            "Hành lang thẳng tắp được chia thành nhiều ô gạch nối tiếp nhau từ trái sang phải, trên một số ô còn vương những hạt bụi giấy nhỏ. "
            "Nhóm học sinh đặt robot tại một ô xuất phát rồi bấm bảng điều khiển gửi từng lệnh sang trái hoặc sang phải. "
            "Nếu đến sát tường hai đầu hành lang, robot chỉ đứng yên tại chỗ chứ không đi ra ngoài. "
            "Các bạn muốn biết sau chuỗi lệnh điều khiển, robot đã hút sạch bao nhiêu hạt bụi."
        ),
        "requirement": (
            "Hành lang một chiều gồm N ô đánh số từ 1 đến N từ trái sang phải; ô thứ i ban đầu có a_i hạt bụi (a_i bằng 0 hoặc 1). "
            "Robot bắt đầu tại ô S và lập tức hút hạt bụi ở ô S nếu ô đó có bụi. "
            "Tiếp theo, robot thực hiện lần lượt các lệnh trong xâu lệnh chỉ gồm hai ký tự 'L' (lùi sang trái 1 ô, nếu đang ở ô 1 thì đứng yên tại ô 1) "
            "và 'R' (tiến sang phải 1 ô, nếu đang ở ô N thì đứng yên tại ô N). "
            "Mỗi khi robot dừng ở ô nào có bụi chưa hút, robot hút sạch hạt bụi đó (mỗi ô chỉ hút tối đa một lần). "
            "Hãy đếm tổng số hạt bụi robot hút được."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và S cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên a_1, a_2, ..., a_N (mỗi số bằng 0 hoặc 1) cách nhau bởi dấu cách. "
            "Dòng thứ ba chứa xâu lệnh gồm các ký tự 'L' và 'R'."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng số hạt bụi robot hút được."
        ),
        "constraints": "1 <= S <= N <= 10^5; độ dài xâu lệnh từ 1 đến 10^5; a_i thuộc {0, 1}.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; độ dài xâu lệnh <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5; độ dài xâu lệnh <= 10^5.",
        ],
        "examples": [
            {
                "input": "5 2\n1 0 1 1 0\nRRL",
                "explanation": (
                    "Robot khởi hành tại ô 2 không có bụi rồi đi sang phải tới ô 3 hút được 1 hạt bụi. "
                    "Tiếp theo robot sang phải tới ô 4 hút thêm 1 hạt bụi nữa, rồi quay trái về ô 3 nhưng ô 3 đã sạch nên không hút thêm. "
                    "Sau toàn bộ ba lệnh, tổng số hạt bụi thu được là 2."
                ),
            },
            {
                "input": "4 1\n1 1 0 1\nLRRR",
                "explanation": (
                    "Ngay tại ô xuất phát 1, robot hút hạt bụi đầu tiên; lệnh L giữ nguyên robot tại ô 1 vì đã chạm tường trái. "
                    "Ba lệnh R liên tiếp đưa robot qua ô 2 (hút thêm 1 hạt), ô 3 (trống) và ô 4 (hút thêm 1 hạt). "
                    "Cộng tất cả lại, robot hút được đúng 3 hạt bụi."
                ),
            },
        ],
        "solution": (
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "lenh = input().strip()\n"
            "vi_tri = s - 1\n"
            "tong_bui = a[vi_tri]\n"
            "a[vi_tri] = 0\n"
            "for ch in lenh:\n"
            "    if ch == 'L':\n"
            "        if vi_tri > 0:\n"
            "            vi_tri = vi_tri - 1\n"
            "    else:\n"
            "        if vi_tri < n - 1:\n"
            "            vi_tri = vi_tri + 1\n"
            "    if a[vi_tri] == 1:\n"
            "        tong_bui = tong_bui + 1\n"
            "        a[vi_tri] = 0\n"
            "print(tong_bui)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "lenh = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 2\n1 0 1 1 0\nRRL", 1),
            ("4 1\n1 1 0 1\nLRRR", 1),
            ("1 1\n1\nLLRR", 1),
            ("6 6\n1 1 1 1 1 1\nRRLLLLL", 1),
            ("8 4\n0 0 0 0 0 0 0 0\nLRLRLR", 2),
            ("10 5\n1 0 1 0 1 0 1 0 1 0\nLLLLRRRRRRRRR", 2),
            ("12 1\n0 1 1 0 1 0 0 1 1 1 0 1\nRRRRRLLRRRRRR", 2),
            ("500 250\n" + " ".join(str(i % 2) for i in range(500)) + "\n" + "L" * 120 + "R" * 300, 2),
            ("5000 1\n" + " ".join(str((i * 3) % 2) for i in range(5000)) + "\n" + "RLR" * 2000, 2),
            ("20000 10000\n" + " ".join(str(1 if i % 5 == 0 else 0) for i in range(20000)) + "\n" + "L" * 15000 + "R" * 25000, 2),
        ],
    },
    # 2. MP031
    {
        "id": "MP031",
        "title": "Trò chơi đổ nước giữa ba bình",
        "filename": "DONUOC3BINH.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ Khoa học vui tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, cô giáo bày lên bàn thí nghiệm ba bình thủy tinh trong suốt có vạch chia mi-li-lít. "
            "Mỗi bình có sức chứa tối đa riêng và đang đựng sẵn một lượng nước màu xanh biếc khác nhau. "
            "Trò chơi yêu cầu các nhóm thực hiện đúng ba lượt rót nước nối tiếp nhau theo vòng tròn từ bình thứ nhất sang bình thứ hai, sang bình thứ ba rồi quay về bình thứ nhất. "
            "Ở mỗi lượt, người chơi rót mạnh tay nhất có thể nhưng tuyệt đối không để tràn ra ngoài. "
            "Em hãy tính lượng nước cuối cùng trong cả ba bình."
        ),
        "requirement": (
            "Có ba bình nước đánh số 1, 2, 3 với dung tích tối đa lần lượt là C1, C2, C3 và lượng nước ban đầu lần lượt là W1, W2, W3 (0 <= W1 <= C1, 0 <= W2 <= C2, 0 <= W3 <= C3). "
            "Thực hiện đúng ba bước cố định theo thứ tự: "
            "bước 1 đổ nước từ bình 1 sang bình 2 cho đến khi bình 1 cạn hoặc bình 2 đầy; "
            "bước 2 đổ nước từ bình 2 sang bình 3 cho đến khi bình 2 cạn hoặc bình 3 đầy; "
            "bước 3 đổ nước từ bình 3 sang bình 1 cho đến khi bình 3 cạn hoặc bình 1 đầy. "
            "Hãy in lượng nước còn lại ở bình 1, bình 2 và bình 3 sau ba bước trên."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số nguyên dương C1, C2, C3 cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa ba số nguyên không âm W1, W2, W3 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất chứa ba số nguyên không âm cách nhau bởi một dấu cách là lượng nước cuối cùng của bình 1, bình 2 và bình 3."
        ),
        "constraints": "1 <= C1, C2, C3 <= 10^6; 0 <= W1 <= C1; 0 <= W2 <= C2; 0 <= W3 <= C3.",
        "subtests": [
            "Subtest 1 (40%): 1 <= C1, C2, C3 <= 100.",
            "Subtest 2 (60%): 1 <= C1, C2, C3 <= 10^6.",
        ],
        "examples": [
            {
                "input": "10 10 10\n7 5 4",
                "explanation": (
                    "Ở bước 1, bình 2 còn trống 5 đơn vị nên nhận 5 từ bình 1, các bình trở thành 2, 10 và 4. "
                    "Ở bước 2, bình 3 còn trống 6 đơn vị nên nhận 6 từ bình 2, các bình trở thành 2, 4 và 10. "
                    "Ở bước 3, bình 1 còn trống 8 đơn vị nên nhận 8 từ bình 3, kết thúc với lượng nước lần lượt là 10, 4 và 2."
                ),
            },
            {
                "input": "8 5 12\n6 2 3",
                "explanation": (
                    "Bước 1 rót 3 đơn vị từ bình 1 sang đầy bình 2 nên ba bình còn 3, 5 và 3. "
                    "Bước 2 rót toàn bộ 5 đơn vị của bình 2 sang bình 3 nên ba bình là 3, 0 và 8. "
                    "Bước 3 rót 5 đơn vị từ bình 3 sang đầy bình 1, thu được trạng thái cuối cùng 8, 0 và 3."
                ),
            },
        ],
        "solution": (
            "c1, c2, c3 = map(int, input().split())\n"
            "w1, w2, w3 = map(int, input().split())\n"
            "rot12 = min(w1, c2 - w2)\n"
            "w1 = w1 - rot12\n"
            "w2 = w2 + rot12\n"
            "rot23 = min(w2, c3 - w3)\n"
            "w2 = w2 - rot23\n"
            "w3 = w3 + rot23\n"
            "rot31 = min(w3, c1 - w1)\n"
            "w3 = w3 - rot31\n"
            "w1 = w1 + rot31\n"
            "print(w1, w2, w3)"
        ),
        "starterCode": (
            "c1, c2, c3 = map(int, input().split())\n"
            "w1, w2, w3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 10 10\n7 5 4", 1),
            ("8 5 12\n6 2 3", 1),
            ("5 5 5\n0 0 0", 1),
            ("10 20 30\n10 20 30", 1),
            ("100 10 100\n90 0 0", 2),
            ("50 60 70\n50 0 0", 2),
            ("1000 500 200\n999 499 199", 2),
            ("100000 250000 150000\n80000 120000 90000", 2),
            ("1000000 1 1000000\n1000000 0 500000", 2),
            ("999999 888888 777777\n500000 400000 300000", 2),
        ],
    },
    # 3. MP032
    {
        "id": "MP032",
        "title": "Thẻ bài đấu sức liên tiếp",
        "filename": "THEDAUSUC.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Giờ ra chơi dưới tán phượng sân Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, nhóm bạn tổ chức trò chơi đấu thẻ bài nhân vật cổ tích. "
            "Mỗi tấm thẻ ghi một chỉ số sức mạnh riêng biệt và toàn bộ bộ bài được xếp thành một hàng dọc ngay ngắn. "
            "Mỗi lượt, hai tấm thẻ đứng đầu hàng so sức với nhau: thẻ mạnh hơn trụ lại vị trí dẫn đầu, còn thẻ yếu hơn chuyển xuống tận cuối hàng. "
            "Tấm thẻ nào giành chiến thắng liên tiếp đúng số lượt quy định trước tiên sẽ trở thành nhà vô địch. "
            "Các bạn nhờ em tìm ra chỉ số của tấm thẻ vô địch đó."
        ),
        "requirement": (
            "Cho N lá bài xếp thành một hàng với chỉ số sức mạnh đôi một khác nhau a_1, a_2, ..., a_N và số nguyên dương K. "
            "Ở mỗi vòng đấu, hai lá bài ở vị trí đầu hàng (vị trí 1 và vị trí 2) so sánh sức mạnh với nhau: "
            "lá có sức mạnh lớn hơn sẽ thắng và giữ vị trí đầu hàng, lá nhỏ hơn bị chuyển xuống cuối hàng. "
            "Trò chơi dừng lại ngay khi có một lá bài thắng liên tiếp đủ K vòng. "
            "Hãy tìm sức mạnh của lá bài chiến thắng."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương đôi một khác nhau a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là sức mạnh của lá bài đầu tiên thắng liên tiếp K vòng."
        ),
        "constraints": "2 <= N <= 10^5; 1 <= K <= 10^6; 1 <= a_i <= 10^9; các a_i đôi một khác nhau.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500; 1 <= K <= 500.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 2\n2 1 3 5 4",
                "explanation": (
                    "Vòng 1 lá 2 thắng lá 1 (chuỗi thắng của 2 là 1); vòng 2 lá 3 thắng lá 2 (chuỗi của 3 là 1); vòng 3 lá 5 thắng lá 3 (chuỗi của 5 là 1). "
                    "Tới vòng 4, lá 5 tiếp tục thắng lá 4 để đạt đúng 2 trận thắng liên tiếp. "
                    "Vì vậy lá bài có sức mạnh 5 là nhà vô địch."
                ),
            },
            {
                "input": "4 1\n3 7 4 9",
                "explanation": (
                    "Chỉ cần thắng liên tiếp đúng 1 vòng là giành cúp vô địch. "
                    "Ngay ở vòng đầu tiên giữa hai lá đầu hàng là 3 và 7, lá 7 lớn hơn nên thắng ngay lập tức. "
                    "Do đó sức mạnh của lá bài vô địch là 7."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "dang_giu = a[0]\n"
            "lien_tiep = 0\n"
            "for i in range(1, n):\n"
            "    if dang_giu > a[i]:\n"
            "        lien_tiep = lien_tiep + 1\n"
            "    else:\n"
            "        dang_giu = a[i]\n"
            "        lien_tiep = 1\n"
            "    if lien_tiep == k:\n"
            "        break\n"
            "print(dang_giu)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 2\n2 1 3 5 4", 1),
            ("4 1\n3 7 4 9", 1),
            ("2 100\n10 20", 1),
            ("6 3\n10 4 8 2 15 1", 1),
            ("5 1000000\n1 2 3 4 5", 2),
            ("7 4\n50 10 20 30 40 60 5", 2),
            ("8 2\n9 8 7 6 5 4 3 2", 2),
            ("10 5\n11 22 3 4 5 6 7 8 99 1", 2),
            ("5000 3000\n" + " ".join(str(i + 1) for i in range(5000)), 2),
            ("20000 1000000\n" + " ".join(str((i * 10007) % 1000000 + i + 1) for i in range(20000)), 2),
        ],
    },
    # 4. MP033
    {
        "id": "MP033",
        "title": "Nhường chỗ xếp hàng ở căn-tin",
        "filename": "XEPHANGCANTIN.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Đến giờ ăn xế tại căn-tin Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, học sinh xếp thành một hàng dài ngay ngắn trước quầy phát sữa chua. "
            "Các bạn nam trong hàng rất lịch sự nên hễ thấy ngay sau lưng mình là một bạn nữ thì liền nhường chỗ bước lùi lại một bước. "
            "Mỗi giây trôi qua, tất cả các cặp bạn nam đứng ngay trước bạn nữ trong hàng đều đồng loạt đổi vị trí cho nhau cùng lúc. "
            "Sau một số giây nhất định, cô phụ trách muốn biết thứ tự nam và nữ trong hàng lúc đó trông như thế nào."
        ),
        "requirement": (
            "Cho số nguyên dương N, số giây T và xâu S độ dài N biểu diễn hàng xếp ban đầu từ đầu hàng đến cuối hàng, "
            "trong đó ký tự 'B' là bạn nam và ký tự 'G' là bạn nữ. "
            "Trong mỗi giây, mọi cặp ký tự 'BG' đứng cạnh nhau (tức vị trí i là 'B' và vị trí i + 1 là 'G') đồng thời đổi chỗ cho nhau thành 'GB' "
            "(mỗi bạn chỉ đổi chỗ tối đa một lần trong cùng một giây). "
            "Hãy in xâu biểu diễn hàng xếp sau đúng T giây."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và T cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa xâu S độ dài N chỉ gồm hai ký tự in hoa 'B' và 'G'."
        ),
        "outputDesc": (
            "Một xâu độ dài N duy nhất mô tả trạng thái hàng xếp sau đúng T giây."
        ),
        "constraints": "1 <= N <= 200; 1 <= T <= 200; S chỉ gồm các ký tự 'B' và 'G'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20; 1 <= T <= 20.",
            "Subtest 2 (60%): 1 <= N <= 200; 1 <= T <= 200.",
        ],
        "examples": [
            {
                "input": "5 1\nBGGBG",
                "explanation": (
                    "Ban đầu hàng là BGGBG, trong đó có hai cặp BG kề nhau ở vị trí (1, 2) và vị trí (4, 5). "
                    "Sau giây thứ nhất, cả hai cặp này cùng đổi thành GB nên hàng xếp trở thành GBGGB."
                ),
            },
            {
                "input": "5 2\nBGGBG",
                "explanation": (
                    "Sau giây 1 hàng biến thành GBGGB với một cặp BG ở vị trí (2, 3) và một cặp BG ở vị trí (4, 5)? Không, vị trí (4, 5) là GB còn vị trí (2, 3) là BG và (3, 4) là GG. "
                    "Chính xác ở hàng GBGGB chỉ có một cặp BG tại vị trí (2, 3) và không còn cặp nào khác, không đúng, hãy xét kỹ: G-B-G-G-B có cặp BG duy nhất ở vị trí (2, 3) đổi thành GB tạo thành GGBGB. "
                    "Do đó sau đúng 2 giây, trạng thái của hàng là GGBGB."
                ),
            },
        ],
        "solution": (
            "n, t = map(int, input().split())\n"
            "hang = list(input().strip())\n"
            "for _ in range(t):\n"
            "    i = 0\n"
            "    while i < n - 1:\n"
            "        if hang[i] == 'B' and hang[i + 1] == 'G':\n"
            "            hang[i], hang[i + 1] = 'G', 'B'\n"
            "            i = i + 2\n"
            "        else:\n"
            "            i = i + 1\n"
            "print(''.join(hang))"
        ),
        "starterCode": (
            "n, t = map(int, input().split())\n"
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 1\nBGGBG", 1),
            ("5 2\nBGGBG", 1),
            ("4 1\nGGGB", 1),
            ("1 5\nB", 1),
            ("6 10\nBBBGGG", 2),
            ("8 3\nBGBGBGBG", 2),
            ("10 2\nBBGGBBGGGB", 2),
            ("20 7\nBBBBGGGGGBBGGGBBGGGB", 2),
            ("100 50\n" + "B" * 50 + "G" * 50, 2),
            ("200 200\n" + "BG" * 100, 2),
        ],
    },
    # 5. MP034
    {
        "id": "MP034",
        "title": "Truyền bóng trên vòng tròn",
        "filename": "TRUYENBONGVONG.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Chiều thứ tư nắng dịu bên công viên gần sông Hàn, lớp Năm B Trường Tiểu học Huỳnh Ngọc Huệ tổ chức trò chơi chuyền bóng tập thể. "
            "Tất cả học sinh đứng thành một vòng tròn rộng, đánh số thứ tự nối tiếp nhau theo chiều kim đồng hồ. "
            "Ban đầu bạn mang số hiệu nhỏ nhất cầm quả bóng nhựa trên tay chờ hiệu lệnh còi của thầy giáo. "
            "Ở mỗi lượt thổi còi, người đang giữ bóng đếm tiến một số bước theo chiều kim đồng hồ rồi chuyền sang người dừng lại. "
            "Thầy muốn biết ai giữ bóng cuối cùng và ai nhận bóng nhiều lần nhất."
        ),
        "requirement": (
            "Có N học sinh đánh số từ 1 đến N đứng thành vòng tròn theo chiều kim đồng hồ (bạn N đứng liền trước bạn 1). "
            "Ban đầu bạn số 1 cầm sẵn bóng (chưa tính là một lần nhận bóng). "
            "Có M lượt chuyền: ở lượt thứ i (1 <= i <= M), bạn đang cầm bóng chuyền tiến thêm a_i vị trí theo chiều kim đồng hồ "
            "cho bạn mới và bạn nhận bóng đó được tính thêm 1 lần nhận bóng. "
            "Hãy tìm số hiệu của bạn giữ bóng sau khi kết thúc M lượt chuyền và số hiệu của bạn có số lần nhận bóng nhiều nhất "
            "(nếu nhiều bạn cùng nhận nhiều lần nhất thì chọn bạn có số hiệu nhỏ nhất)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và M cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa M số nguyên dương a_1, a_2, ..., a_M cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Gồm hai dòng: dòng đầu tiên in số hiệu của bạn giữ bóng cuối cùng; "
            "dòng thứ hai in số hiệu nhỏ nhất của bạn nhận bóng nhiều lần nhất."
        ),
        "constraints": "2 <= N <= 10^5; 1 <= M <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500; 1 <= M <= 500; 1 <= a_i <= 500.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= M <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 5\n2 2 1 2 1",
                "explanation": (
                    "Bắt đầu từ bạn 1, quả bóng lần lượt được chuyền tới các bạn 3, 5, 1, 3 và cuối cùng dừng ở bạn 4. "
                    "Trong năm lượt này, bạn 3 nhận bóng 2 lần, còn các bạn 5, 1 và 4 mỗi người chỉ nhận 1 lần. "
                    "Như vậy bạn giữ bóng sau cùng là 4 và bạn nhận bóng nhiều nhất là 3."
                ),
            },
            {
                "input": "4 5\n1 1 2 1 1",
                "explanation": (
                    "Từ bạn 1, năm lượt chuyền liên tiếp đưa bóng đến các bạn 2, 3, 1, 2 và 3. "
                    "Bạn 2 và bạn 3 đều nhận bóng 2 lần nhiều nhất, còn bạn 1 nhận 1 lần. "
                    "Vì hai bạn hòa nhau nên chọn số hiệu nhỏ hơn là 2, còn bạn cầm bóng cuối cùng là 3."
                ),
            },
        ],
        "solution": (
            "n, m = map(int, input().split())\n"
            "buoc = list(map(int, input().split()))\n"
            "dem = [0] * (n + 1)\n"
            "hien_tai = 1\n"
            "for x in buoc:\n"
            "    hien_tai = (hien_tai - 1 + x) % n + 1\n"
            "    dem[hien_tai] = dem[hien_tai] + 1\n"
            "tot_nhat = 1\n"
            "for i in range(2, n + 1):\n"
            "    if dem[i] > dem[tot_nhat]:\n"
            "        tot_nhat = i\n"
            "print(hien_tai)\n"
            "print(tot_nhat)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "buoc = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 5\n2 2 1 2 1", 1),
            ("4 5\n1 1 2 1 1", 1),
            ("2 1\n1", 1),
            ("6 4\n6 6 6 6", 1),
            ("7 6\n10 20 30 40 50 60", 2),
            ("10 8\n1000000000 999999999 3 7 11 13 17 19", 2),
            ("100 10\n15 25 35 45 55 65 75 85 95 105", 2),
            ("500 500\n" + " ".join(str((i * 7 + 3) % 500 + 1) for i in range(500)), 2),
            ("10000 10000\n" + " ".join(str((i * 98765 + 7) % 1000000000 + 1) for i in range(10000)), 2),
            ("20000 20000\n" + " ".join(str(1000000000 - i) for i in range(20000)), 2),
        ],
    },
    # 6. MP035
    {
        "id": "MP035",
        "title": "Đếm số lần mở van an toàn hồ chứa",
        "filename": "VANANTOAN.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong chuyến tham quan trạm cấp nước Hòa Liên ở xã Hòa Vang, học sinh Trường Tiểu học Huỳnh Ngọc Huệ được nghe kỹ sư giới thiệu về hệ thống van tự động bảo vệ hồ chứa. "
            "Hồ khởi đầu hoàn toàn cạn và mỗi giờ tiếp nhận lượng nước chảy vào lớn hơn lượng nước cấp ra cho thành phố nên mực nước tăng đều đặn. "
            "Để tránh tràn bờ, mỗi khi cuối giờ mực nước chạm hoặc vượt mức giới hạn an toàn, van xả tự động sẽ lập tức xả bớt từng đợt nước cố định. "
            "Các bạn muốn tính tổng số lần van đã kích hoạt sau nhiều giờ vận hành."
        ),
        "requirement": (
            "Ban đầu hồ chứa có 0 lít nước. Trong mỗi giờ suốt T giờ liên tiếp, hồ nhận thêm A lít nước và đồng thời cấp ra B lít nước (với A > B), "
            "nên cuối mỗi giờ lượng nước tăng ròng thêm đúng A - B lít. "
            "Ngay cuối mỗi giờ, hễ lượng nước trong hồ lớn hơn hoặc bằng mức trần H lít, van an toàn lập tức kích hoạt xả bớt C lít nước (1 <= C < H), "
            "và nếu vẫn còn từ H lít trở lên thì tiếp tục kích hoạt xả thêm từng đợt C lít nữa cho đến khi lượng nước trong hồ nhỏ hơn H lít. "
            "Hãy tính tổng số lần van an toàn đã kích hoạt sau T giờ."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa năm số nguyên dương A, B, H, C và T cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng số lần van an toàn kích hoạt sau T giờ."
        ),
        "constraints": "1 <= B < A <= 10^6; 1 <= C < H <= 10^9; 1 <= T <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T <= 10^4.",
            "Subtest 2 (60%): 1 <= T <= 10^12.",
        ],
        "examples": [
            {
                "input": "5 2 10 4 6",
                "explanation": (
                    "Mỗi giờ mực nước tăng ròng 5 - 2 = 3 lít nên sau 3 giờ đầu mực nước đạt lần lượt 3, 6 và 9 lít, van chưa mở. "
                    "Giờ thứ 4 nước lên 12 >= 10 nên van mở lần 1 còn 8 lít; giờ thứ 5 lên 11 nên van mở lần 2 còn 7 lít. "
                    "Giờ thứ 6 nước chạm đúng 10 lít nên van mở lần 3 còn 6 lít, tổng cộng kích hoạt 3 lần."
                ),
            },
            {
                "input": "8 3 12 6 7",
                "explanation": (
                    "Mỗi giờ hồ tăng ròng 8 - 3 = 5 lít; sau 2 giờ mực nước đạt 10 lít nên chưa tới mức trần 12. "
                    "Ở các giờ 3, 4, 5 và 6, mực nước lần lượt đạt 15, 14, 13 và 12 lít nên van mở đúng 4 lần, đưa nước về 6 lít sau giờ 6. "
                    "Đến giờ thứ 7 nước tăng lên 11 lít nhỏ hơn 12 nên không mở thêm, tổng số lần mở là 4."
                ),
            },
        ],
        "solution": (
            "a, b, h, c, t = map(int, input().split())\n"
            "tang = a - b\n"
            "tong_vao = tang * t\n"
            "if tong_vao < h:\n"
            "    so_lan = 0\n"
            "else:\n"
            "    so_lan = (tong_vao - h) // c + 1\n"
            "print(so_lan)"
        ),
        "starterCode": (
            "a, b, h, c, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 2 10 4 6", 1),
            ("8 3 12 6 7", 1),
            ("4 3 100 10 50", 1),
            ("10 2 15 5 10", 1),
            ("100 20 50 15 1", 2),
            ("7 2 1000000000 1 200000000", 2),
            ("15 5 100 3 1000000", 2),
            ("1000 1 500000000 12345 1000000000", 2),
            ("500000 100000 999999999 777777 500000000000", 2),
            ("1000000 1 1000000000 999999999 1000000000000", 2),
        ],
    },
    # 7. MP036
    {
        "id": "MP036",
        "title": "Đóng gói kẹo theo bậc tăng dần",
        "filename": "DONGGOIKEO.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Chuẩn bị hội chợ mùa xuân của Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, các bạn nhỏ mang đến một thùng kẹo dừa lớn để tự tay đóng gói làm quà. "
            "Nhóm trang trí nghĩ ra cách đóng gói thật thú vị: túi đầu tiên bỏ đúng một viên, túi thứ hai bỏ hai viên, túi thứ ba bỏ ba viên và cứ tăng dần một viên cho mỗi túi kế tiếp. "
            "Khi số kẹo còn lại không đủ lấp đầy túi tiếp theo, các bạn dừng lại và giữ riêng phần kẹo dư. "
            "Em hãy tính số túi đóng đủ và số kẹo còn dư."
        ),
        "requirement": (
            "Có tổng cộng S viên kẹo (1 <= S <= 10^14). Người ta chia kẹo lần lượt vào các túi đánh số 1, 2, 3, ... sao cho túi thứ i chứa đúng i viên kẹo. "
            "Quá trình đóng túi dừng lại ngay khi số kẹo còn lại nhỏ hơn số kẹo cần cho túi kế tiếp. "
            "Hãy tìm số lượng túi đầy đủ đóng được và số viên kẹo còn dư sau khi dừng."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa một số nguyên dương S là tổng số viên kẹo ban đầu."
        ),
        "outputDesc": (
            "Một dòng duy nhất chứa hai số nguyên không âm cách nhau bởi một dấu cách: số túi đầy đủ đóng được và số viên kẹo còn dư."
        ),
        "constraints": "1 <= S <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 10^6.",
            "Subtest 2 (60%): 1 <= S <= 10^14.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Bốn túi đầu tiên lần lượt cần 1, 2, 3 và 4 viên kẹo, có tổng đúng bằng 1 + 2 + 3 + 4 = 10 viên. "
                    "Sau khi đóng xong túi thứ 4 thì hết vừa khít số kẹo nên đóng được 4 túi và dư 0 viên."
                ),
            },
            {
                "input": "13",
                "explanation": (
                    "Đóng đủ 4 túi đầu tiên hết 1 + 2 + 3 + 4 = 10 viên, còn lại 3 viên kẹo. "
                    "Vì túi thứ 5 đòi hỏi 5 viên mà chỉ còn 3 viên không đủ nên dừng lại với 4 túi đầy đủ và dư 3 viên."
                ),
            },
        ],
        "solution": (
            "s = int(input())\n"
            "trai = 1\n"
            "phai = 20000000\n"
            "so_tui = 0\n"
            "while trai <= phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    can = giua * (giua + 1) // 2\n"
            "    if can <= s:\n"
            "        so_tui = giua\n"
            "        trai = giua + 1\n"
            "    else:\n"
            "        phai = giua - 1\n"
            "du = s - so_tui * (so_tui + 1) // 2\n"
            "print(so_tui, du)"
        ),
        "starterCode": (
            "s = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10", 1),
            ("13", 1),
            ("1", 1),
            ("2", 1),
            ("500500", 2),
            ("1000000", 2),
            ("1000000000", 2),
            ("50000000500000", 2),
            ("99999999999999", 2),
            ("100000000000000", 2),
        ],
    },
    # 8. LH030
    {
        "id": "LH030",
        "title": "Kiểm tra điểm trong khung hình chữ nhật",
        "filename": "DIEMTRONGHCN.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong buổi thực hành bản đồ tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, học sinh dùng lưới tọa độ để khoanh vùng khu vườn hoa hình chữ nhật của trường. "
            "Hai bạn phụ trách đo đạc chỉ ghi lại tọa độ của hai góc đối diện bất kỳ trên khung hàng rào song song với hai trục lưới. "
            "Sau đó tổ kỹ thuật đánh dấu thêm tọa độ của một vòi tưới nước tự động trên bản đồ. "
            "Các bạn cần kiểm tra xem vòi nước này có nằm bên trong hoặc ngay trên đường viền của khu vườn hoa hay không."
        ),
        "requirement": (
            "Trên lưới tọa độ nguyên, cho một hình chữ nhật có các cạnh song song với hai trục tọa độ, được xác định bởi hai đỉnh đối diện (x1, y1) và (x2, y2) "
            "(không nhất thiết x1 < x2 hay y1 < y2, nhưng đảm bảo x1 != x2 và y1 != y2). "
            "Cho thêm điểm P có tọa độ (px, py). Hãy kiểm tra xem điểm P có nằm bên trong hoặc nằm trên cạnh (kể cả đỉnh) của hình chữ nhật đó hay không."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa bốn số nguyên không âm x1, y1, x2, y2 cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa hai số nguyên không âm px, py cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In YES nếu điểm (px, py) nằm trong hoặc trên cạnh của hình chữ nhật, ngược lại in NO."
        ),
        "constraints": "0 <= x1, y1, x2, y2, px, py <= 10^6; x1 != x2; y1 != y2.",
        "subtests": [
            "Subtest 1 (40%): 0 <= x1, y1, x2, y2, px, py <= 100.",
            "Subtest 2 (60%): 0 <= x1, y1, x2, y2, px, py <= 10^6.",
        ],
        "examples": [
            {
                "input": "8 2 3 9\n5 9",
                "explanation": (
                    "Hai đỉnh đối diện (8, 2) và (3, 9) tạo thành hình chữ nhật có hoành độ từ 3 đến 8 và tung độ từ 2 đến 9. "
                    "Điểm (5, 9) thỏa mãn 3 <= 5 <= 8 và 2 <= 9 <= 9 nên nằm ngay trên cạnh trên của hình chữ nhật, do đó in YES."
                ),
            },
            {
                "input": "2 4 7 1\n8 3",
                "explanation": (
                    "Hình chữ nhật trải dài theo trục ngang từ 2 đến 7 và theo trục dọc từ 1 đến 4. "
                    "Điểm (8, 3) có hoành độ 8 vượt quá biên phải 7 nên nằm ngoài khung hình chữ nhật, vì vậy in NO."
                ),
            },
        ],
        "solution": (
            "x1, y1, x2, y2 = map(int, input().split())\n"
            "px, py = map(int, input().split())\n"
            "trai = min(x1, x2)\n"
            "phai = max(x1, x2)\n"
            "duoi = min(y1, y2)\n"
            "tren = max(y1, y2)\n"
            "if trai <= px <= phai and duoi <= py <= tren:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "x1, y1, x2, y2 = map(int, input().split())\n"
            "px, py = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("8 2 3 9\n5 9", 1),
            ("2 4 7 1\n8 3", 1),
            ("0 0 10 10\n0 0", 1),
            ("5 1 1 5\n3 3", 1),
            ("10 20 30 40\n10 41", 2),
            ("100 500 500 100\n500 100", 2),
            ("1000 2000 3000 4000\n999 3000", 2),
            ("500000 900000 100000 200000\n300000 500000", 2),
            ("1000000 0 0 1000000\n1000000 1000000", 2),
            ("999999 888888 111111 222222\n111110 555555", 2),
        ],
    },
    # 9. LH031
    {
        "id": "LH031",
        "title": "Tổng lớn nhất theo hàng và cột",
        "filename": "TONGHANGCOTMAX.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Khu vườn sinh học của Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê trồng rau xanh trên những ô đất hình chữ nhật chia thành nhiều hàng và cột ngay ngắn. "
            "Cuối tuần, các tổ học sinh thu hoạch và cân số ki-lô-gam rau ở từng ô đất rồi điền vào bảng thống kê chung của trường. "
            "Ban thi đua muốn chọn ra một đường thẳng dọc theo trọn một hàng ngang hoặc trọn một cột dọc đạt sản lượng thu hoạch cao nhất. "
            "Em hãy giúp nhà trường tìm tổng sản lượng lớn nhất đó."
        ),
        "requirement": (
            "Cho bảng số kích thước M hàng và N cột gồm các số nguyên dương. "
            "Hãy tính tổng các số trên từng hàng (gồm M tổng hàng) và tổng các số trên từng cột (gồm N tổng cột), "
            "sau đó in ra giá trị lớn nhất trong tất cả M + N tổng đó."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng chứa N số nguyên dương cách nhau bởi dấu cách biểu diễn các phần tử của bảng."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là giá trị lớn nhất trong số tổng của tất cả các hàng và tất cả các cột."
        ),
        "constraints": "1 <= M, N <= 100; giá trị mỗi ô từ 1 đến 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 10.",
            "Subtest 2 (60%): 1 <= M, N <= 100.",
        ],
        "examples": [
            {
                "input": "2 3\n4 5 2\n3 8 1",
                "explanation": (
                    "Hai hàng có tổng lần lượt là 4 + 5 + 2 = 11 và 3 + 8 + 1 = 12. "
                    "Ba cột có tổng lần lượt là 4 + 3 = 7, 5 + 8 = 13 và 2 + 1 = 3. "
                    "So sánh cả năm giá trị này, tổng lớn nhất thuộc về cột thứ hai bằng 13."
                ),
            },
            {
                "input": "2 4\n5 6 4 3\n1 2 3 1",
                "explanation": (
                    "Tổng của hai hàng lần lượt là 5 + 6 + 4 + 3 = 18 và 1 + 2 + 3 + 1 = 7. "
                    "Tổng của bốn cột lần lượt là 6, 8, 7 và 4, đều nhỏ hơn hàng đầu tiên. "
                    "Vì vậy giá trị lớn nhất tìm được là 18."
                ),
            },
        ],
        "solution": (
            "m, n = map(int, input().split())\n"
            "tong_cot = [0] * n\n"
            "lon_nhat = 0\n"
            "for i in range(m):\n"
            "    hang = list(map(int, input().split()))\n"
            "    tong_hang = 0\n"
            "    for j in range(n):\n"
            "        tong_hang = tong_hang + hang[j]\n"
            "        tong_cot[j] = tong_cot[j] + hang[j]\n"
            "    if tong_hang > lon_nhat:\n"
            "        lon_nhat = tong_hang\n"
            "for j in range(n):\n"
            "    if tong_cot[j] > lon_nhat:\n"
            "        lon_nhat = tong_cot[j]\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for _ in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 3\n4 5 2\n3 8 1", 1),
            ("2 4\n5 6 4 3\n1 2 3 1", 1),
            ("1 1\n42", 1),
            ("3 1\n10\n20\n30", 1),
            ("1 5\n7 8 9 10 11", 2),
            ("4 4\n1 2 3 4\n5 6 7 8\n9 1 2 3\n4 5 6 7", 2),
            ("5 3\n100 1 1\n100 1 1\n100 1 1\n100 1 1\n100 1 1", 2),
            ("3 5\n50 50 50 50 50\n1 2 3 4 5\n6 7 8 9 10", 2),
            ("20 20\n" + "\n".join(" ".join(str((i * 17 + j * 13) % 999 + 1) for j in range(20)) for i in range(20)), 2),
            ("100 100\n" + "\n".join(" ".join(str((i + j) * 500 + 1) for j in range(100)) for i in range(100)), 2),
        ],
    },
    # 10. LH032
    {
        "id": "LH032",
        "title": "Đếm điểm yên ngựa trên bảng số",
        "filename": "DIEMYENNGUA.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong chuyến ngoại khóa tìm hiểu địa hình bán đảo Sơn Trà, học sinh Trường Tiểu học Huỳnh Ngọc Huệ cùng thầy địa lý xem bản đồ độ cao chia thành các ô lưới vuông vức. "
            "Thầy giới thiệu một dạng địa hình rất đặc biệt gọi là vị trí yên ngựa, nơi có độ cao thấp nhất nếu đi dọc theo hàng ngang nhưng lại cao nhất nếu nhìn dọc theo cột dọc. "
            "Nhóm nghiên cứu nhỏ muốn tự lập trình đếm nhanh xem trên bản đồ có bao nhiêu ô đất mang đặc điểm thú vị này."
        ),
        "requirement": (
            "Cho bảng số kích thước M hàng và N cột gồm các số nguyên dương. "
            "Một ô ở hàng i, cột j được gọi là điểm yên ngựa nếu giá trị a[i][j] đồng thời là giá trị nhỏ nhất trên hàng i "
            "(a[i][j] <= a[i][c] với mọi cột c) và là giá trị lớn nhất trên cột j (a[i][j] >= a[r][j] với mọi hàng r). "
            "Hãy đếm tổng số ô là điểm yên ngựa trên toàn bộ bảng số."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng chứa N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số lượng điểm yên ngựa trên bảng."
        ),
        "constraints": "1 <= M, N <= 100; giá trị mỗi ô từ 1 đến 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 10.",
            "Subtest 2 (60%): 1 <= M, N <= 100.",
        ],
        "examples": [
            {
                "input": "3 3\n3 7 8\n9 11 13\n15 16 17",
                "explanation": (
                    "Giá trị nhỏ nhất của ba hàng lần lượt là 3, 9 và 15; giá trị lớn nhất của ba cột lần lượt là 15, 16 và 17. "
                    "Chỉ có ô ở hàng 3 cột 1 mang giá trị 15 vừa nhỏ nhất hàng 3 vừa lớn nhất cột 1. "
                    "Do đó bảng số có đúng 1 điểm yên ngựa."
                ),
            },
            {
                "input": "2 3\n5 8 5\n2 4 3",
                "explanation": (
                    "Hàng 1 có giá trị nhỏ nhất là 5 tại cột 1 và cột 3; hàng 2 có giá trị nhỏ nhất là 2. "
                    "Ba cột có giá trị lớn nhất lần lượt là 5, 8 và 5, nên hai ô (1, 1) và (1, 3) cùng mang giá trị 5 đều thỏa mãn điều kiện. "
                    "Tổng cộng trên bảng có 2 điểm yên ngựa."
                ),
            },
        ],
        "solution": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "min_hang = []\n"
            "for i in range(m):\n"
            "    hang = list(map(int, input().split()))\n"
            "    bang.append(hang)\n"
            "    min_hang.append(min(hang))\n"
            "max_cot = []\n"
            "for j in range(n):\n"
            "    ln = bang[0][j]\n"
            "    for i in range(1, m):\n"
            "        if bang[i][j] > ln:\n"
            "            ln = bang[i][j]\n"
            "    max_cot.append(ln)\n"
            "dem = 0\n"
            "for i in range(m):\n"
            "    for j in range(n):\n"
            "        if bang[i][j] == min_hang[i] and bang[i][j] == max_cot[j]:\n"
            "            dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for _ in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 3\n3 7 8\n9 11 13\n15 16 17", 1),
            ("2 3\n5 8 5\n2 4 3", 1),
            ("1 1\n7", 1),
            ("2 2\n1 4\n3 2", 1),
            ("3 3\n5 5 5\n5 5 5\n5 5 5", 2),
            ("4 4\n10 20 30 40\n5 15 25 35\n12 22 32 42\n8 18 28 38", 2),
            ("1 5\n9 4 4 7 4", 2),
            ("5 1\n3\n8\n8\n2\n5", 2),
            ("30 30\n" + "\n".join(" ".join(str(100 + i + j) for j in range(30)) for i in range(30)), 2),
            ("80 80\n" + "\n".join(" ".join(str((i * 11 + j * 7) % 50 + 1) for j in range(80)) for i in range(80)), 2),
        ],
    },
    # 11. LH033
    {
        "id": "LH033",
        "title": "Nước nhảy của quân mã trên bàn cờ",
        "filename": "QUANMANHAY.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Câu lạc bộ Cờ vua Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê mới chế tạo một bàn cờ khổng lồ ngay giữa sân trường để các bạn nhỏ thi giải thế cờ. "
            "Các hàng ngang được đánh số từ trên xuống dưới, còn các cột dọc được đánh số từ trái sang phải. "
            "Thầy huấn luyện viên đặt một quân mã gỗ vào một ô bất kỳ rồi đố học sinh xác định tất cả những ô hợp lệ quân mã có thể nhảy tới trong đúng một nước đi. "
            "Để kiểm tra kết quả nhanh gọn, thầy yêu cầu tính số ô nhảy tới được cùng tổng chỉ số hàng của chúng."
        ),
        "requirement": (
            "Trên bàn cờ vua kích thước N x N có các hàng đánh số từ 1 đến N và các cột đánh số từ 1 đến N, một quân mã đang đứng tại ô (r, c). "
            "Trong một nước đi, quân mã nhảy theo hình chữ L: thay đổi hàng đi 2 và cột đi 1, hoặc thay đổi hàng đi 1 và cột đi 2 (theo cả hai hướng tăng hoặc giảm), "
            "sao cho ô đích (r', c') vẫn nằm trong phạm vi bàn cờ (1 <= r' <= N và 1 <= c' <= N). "
            "Hãy in hai số: số ô hợp lệ quân mã có thể nhảy tới sau một nước đi và tổng chỉ số hàng r' của tất cả các ô hợp lệ đó."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương N, r, c cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất chứa hai số nguyên không âm cách nhau bởi một dấu cách: số ô hợp lệ có thể nhảy tới và tổng chỉ số hàng của các ô đó."
        ),
        "constraints": "3 <= N <= 10^5; 1 <= r, c <= N.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 20.",
            "Subtest 2 (60%): 3 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "8 1 1",
                "explanation": (
                    "Đứng tại góc trên bên trái (1, 1) của bàn cờ 8 x 8, quân mã chỉ có thể nhảy tới hai ô hợp lệ là (3, 2) và (2, 3). "
                    "Số ô hợp lệ là 2 và tổng chỉ số hàng của hai ô này bằng 3 + 2 = 5."
                ),
            },
            {
                "input": "8 4 4",
                "explanation": (
                    "Từ ô giữa bàn cờ (4, 4), cả 8 nước đi hình chữ L đều nằm gọn trong bàn cờ 8 x 8. "
                    "Tám ô đích có chỉ số hàng lần lượt là 2, 2, 3, 3, 5, 5, 6 và 6, tạo nên tổng bằng 32. "
                    "Vì vậy chương trình in 8 và 32."
                ),
            },
        ],
        "solution": (
            "n, r, c = map(int, input().split())\n"
            "buoc = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]\n"
            "dem = 0\n"
            "tong_hang = 0\n"
            "for dr, dc in buoc:\n"
            "    nr = r + dr\n"
            "    nc = c + dc\n"
            "    if 1 <= nr <= n and 1 <= nc <= n:\n"
            "        dem = dem + 1\n"
            "        tong_hang = tong_hang + nr\n"
            "print(dem, tong_hang)"
        ),
        "starterCode": (
            "n, r, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("8 1 1", 1),
            ("8 4 4", 1),
            ("3 2 2", 1),
            ("8 1 2", 1),
            ("8 8 8", 2),
            ("5 2 3", 2),
            ("100 1 50", 2),
            ("1000 999 2", 2),
            ("100000 50000 50000", 2),
            ("100000 100000 99999", 2),
        ],
    },
    # 12. LH034
    {
        "id": "LH034",
        "title": "Đặt thanh gỗ thẳng trên mặt sân lưới",
        "filename": "DATTHANHGO.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhân dịp ngày hội STEM của Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, nhóm thiết kế mô hình lát gạch làm một mặt sân hình chữ nhật chia đều thành lưới các ô vuông nhỏ. "
            "Các bạn có một thanh gỗ phẳng bề rộng đúng bằng một ô gạch và chiều dài bằng một số ô liên tiếp. "
            "Thanh gỗ có thể đặt nằm ngang dọc theo một hàng ô hoặc đặt nằm dọc theo một cột ô sao cho toàn bộ thanh gỗ nằm gọn trên mặt sân. "
            "Nhóm muốn đếm xem có bao nhiêu vị trí đặt khác nhau trên toàn bộ mặt sân."
        ),
        "requirement": (
            "Cho mặt sân lưới hình chữ nhật kích thước M hàng và N cột gồm M x N ô vuông đơn vị, cùng một thanh gỗ thẳng dài K ô. "
            "Ta muốn đặt thanh gỗ lên mặt sân sao cho thanh gỗ che phủ đúng K ô vuông liên tiếp trên cùng một hàng (kích thước 1 x K) "
            "hoặc K ô vuông liên tiếp trên cùng một cột (kích thước K x 1), nằm hoàn toàn bên trong mặt sân. "
            "Hai cách đặt được xem là khác nhau nếu tập hợp các ô vuông bị che phủ khác nhau. "
            "Hãy đếm tổng số cách đặt thanh gỗ hợp lệ."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương M, N và K cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng số cách đặt thanh gỗ hợp lệ."
        ),
        "constraints": "1 <= M, N, K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N, K <= 500.",
            "Subtest 2 (60%): 1 <= M, N, K <= 10^9.",
        ],
        "examples": [
            {
                "input": "3 4 2",
                "explanation": (
                    "Thanh gỗ dài 2 ô có thể đặt nằm ngang theo 3 hàng, mỗi hàng có 4 - 2 + 1 = 3 vị trí nên được 9 cách. "
                    "Đặt nằm dọc theo 4 cột, mỗi cột có 3 - 2 + 1 = 2 vị trí nên có thêm 8 cách nữa. "
                    "Tổng cộng trên mặt sân 3 x 4 có 9 + 8 = 17 cách đặt thanh gỗ."
                ),
            },
            {
                "input": "2 5 3",
                "explanation": (
                    "Theo chiều ngang, mỗi hàng trong 2 hàng có 5 - 3 + 1 = 3 vị trí đặt vừa thanh gỗ dài 3 ô nên được 2 * 3 = 6 cách. "
                    "Theo chiều dọc chỉ có 2 hàng nhỏ hơn 3 nên không thể đặt thanh gỗ đứng dọc. "
                    "Do đó tổng số cách đặt hợp lệ là 6."
                ),
            },
        ],
        "solution": (
            "m, n, k = map(int, input().split())\n"
            "if k == 1:\n"
            "    kq = m * n\n"
            "else:\n"
            "    ngang = 0\n"
            "    if n >= k:\n"
            "        ngang = m * (n - k + 1)\n"
            "    doc = 0\n"
            "    if m >= k:\n"
            "        doc = n * (m - k + 1)\n"
            "    kq = ngang + doc\n"
            "print(kq)"
        ),
        "starterCode": (
            "m, n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4 2", 1),
            ("2 5 3", 1),
            ("4 5 1", 1),
            ("3 3 4", 1),
            ("5 5 5", 2),
            ("1 100 10", 2),
            ("1000 1000 1", 2),
            ("100000 200000 50000", 2),
            ("1000000000 1000000000 2", 2),
            ("1000000000 500000000 500000000", 2),
        ],
    },
    # 13. LH035
    {
        "id": "LH035",
        "title": "Tổng hai đường chéo bảng xoắn ốc",
        "filename": "DUONGCHEOXOAN.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại phòng truyền thống Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, nhóm học sinh thích thú quan sát tấm bảng gạch vuông có số hàng và số cột đều là số lẻ N. "
            "Các ô vuông được đánh số tăng dần từ số 1 ngay chính giữa, bước sang phải ghi số 2 rồi xoắn tròn theo chiều kim đồng hồ mở rộng ra bốn mép ngoài. "
            "Thầy giáo chỉ dọc hai đường chéo cắt nhau tại tâm bảng và đố cả nhóm tính tổng mọi số nằm trên hai đường chéo ấy chia lấy dư cho 10^9 + 7."
        ),
        "requirement": (
            "Cho số nguyên dương lẻ N. Ta điền các số tự nhiên từ 1 đến N^2 vào bảng vuông N x N theo hình xoắn ốc từ ô chính giữa ra ngoài: "
            "ô tâm ghi số 1, ô ngay bên phải ô tâm ghi số 2, rồi đi theo chiều kim đồng hồ (xuống, trái, lên, phải, ...) lần lượt phủ kín các vòng vuông 3 x 3, 5 x 5, ..., N x N. "
            "Hãy tính tổng tất cả các số nằm trên hai đường chéo chính và phụ của bảng (ô chính giữa chứa số 1 chỉ tính một lần) "
            "và in ra phần dư của tổng đó khi chia cho 10^9 + 7 (tức 1000000007)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa một số nguyên dương lẻ N."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là phần dư khi chia tổng các số trên hai đường chéo cho 1000000007."
        ),
        "constraints": "1 <= N <= 10^9; N là số lẻ.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; N là số lẻ.",
            "Subtest 2 (60%): 1 <= N <= 10^9; N là số lẻ.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Bảng xoắn ốc 3 x 3 có ô tâm là 1 và bốn góc vòng ngoài lần lượt là 3, 5, 7 và 9. "
                    "Cộng ô tâm cùng bốn góc này lại, tổng các số trên hai đường chéo là 1 + 3 + 5 + 7 + 9 = 25."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Bên trong bảng 5 x 5 có sẵn phần 3 x 3 với tổng hai đường chéo bằng 25. "
                    "Bốn góc của vòng ngoài cùng 5 x 5 lần lượt là 13, 17, 21 và 25 có tổng bằng 76. "
                    "Cộng cả hai phần thu được tổng hai đường chéo bằng 25 + 76 = 101."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "mod = 1000000007\n"
            "k = (n - 1) // 2\n"
            "phan1 = 8 * k * (k + 1) * (2 * k + 1) // 3\n"
            "phan2 = 2 * k * (k + 1)\n"
            "phan3 = 4 * k + 1\n"
            "tong = (phan1 + phan2 + phan3) % mod\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3", 1),
            ("5", 1),
            ("1", 1),
            ("7", 1),
            ("11", 2),
            ("101", 2),
            ("1001", 2),
            ("99999", 2),
            ("10000001", 2),
            ("999999999", 2),
        ],
    },
    # 14. TU030
    {
        "id": "TU030",
        "title": "Chia bánh hợp ý cho các bạn nhỏ",
        "filename": "PHANPHATBANH.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhân dịp liên hoan cuối học kỳ ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, phụ huynh mang đến rất nhiều chiếc bánh bông lan tròn với kích cỡ lớn nhỏ khác nhau. "
            "Mỗi bạn nhỏ trong lớp đều có sức ăn riêng và chỉ thực sự hài lòng nếu được chia một chiếc bánh lớn tối thiểu bằng mong muốn của mình. "
            "Vì mỗi chiếc bánh chỉ trao trọn cho một người và mỗi bạn chỉ nhận tối đa một chiếc, lớp trưởng muốn phân phát thật khéo léo. "
            "Em hãy tính số bạn nhiều nhất có thể được chia bánh đúng ý."
        ),
        "requirement": (
            "Có N chiếc bánh với kích thước a_1, a_2, ..., a_N và M bạn nhỏ với nhu cầu kích thước tối thiểu b_1, b_2, ..., b_M. "
            "Mỗi chiếc bánh chỉ được tặng cho tối đa một bạn và mỗi bạn chỉ nhận tối đa một chiếc bánh. "
            "Bạn thứ j được thỏa mãn nếu nhận được chiếc bánh có kích thước lớn hơn hoặc bằng b_j. "
            "Hãy tìm số lượng bạn nhỏ tối đa có thể được thỏa mãn."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và M cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N là kích thước các chiếc bánh. "
            "Dòng thứ ba chứa M số nguyên dương b_1, b_2, ..., b_M là nhu cầu tối thiểu của các bạn."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số bạn tối đa được thỏa mãn."
        ),
        "constraints": "1 <= N, M <= 10^5; 1 <= a_i, b_j <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M <= 500.",
            "Subtest 2 (60%): 1 <= N, M <= 10^5.",
        ],
        "examples": [
            {
                "input": "4 3\n3 6 2 8\n5 2 9",
                "explanation": (
                    "Bốn chiếc bánh có kích thước 2, 3, 6, 8 và ba bạn cần bánh từ 2, 5 và 9 trở lên. "
                    "Có thể tặng bánh 2 cho bạn cần 2 và bánh 6 cho bạn cần 5, còn bạn cần 9 không có chiếc bánh nào đủ lớn. "
                    "Như vậy nhiều nhất chỉ làm hài lòng được 2 bạn."
                ),
            },
            {
                "input": "5 4\n4 7 1 5 9\n2 4 6 8",
                "explanation": (
                    "Xếp các bánh tăng dần là 1, 4, 5, 7, 9 và nhu cầu các bạn là 2, 4, 6, 8. "
                    "Ta ghép lần lượt bánh 4 cho bạn cần 2, bánh 5 cho bạn cần 4, bánh 7 cho bạn cần 6 và bánh 9 cho bạn cần 8. "
                    "Cả 4 bạn đều vui vẻ nhận được bánh phù hợp nên số bạn tối đa là 4."
                ),
            },
        ],
        "solution": (
            "n, m = map(int, input().split())\n"
            "banh = list(map(int, input().split()))\n"
            "nhu_cau = list(map(int, input().split()))\n"
            "banh.sort()\n"
            "nhu_cau.sort()\n"
            "i = 0\n"
            "j = 0\n"
            "dem = 0\n"
            "while i < n and j < m:\n"
            "    if banh[i] >= nhu_cau[j]:\n"
            "        dem = dem + 1\n"
            "        i = i + 1\n"
            "        j = j + 1\n"
            "    else:\n"
            "        i = i + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "banh = list(map(int, input().split()))\n"
            "nhu_cau = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4 3\n3 6 2 8\n5 2 9", 1),
            ("5 4\n4 7 1 5 9\n2 4 6 8", 1),
            ("3 3\n1 2 3\n4 5 6", 1),
            ("1 5\n10\n12 10 15 20 11", 1),
            ("5 1\n1 2 3 4 5\n5", 2),
            ("6 6\n5 5 5 5 5 5\n5 5 5 5 5 5", 2),
            ("8 5\n100 10 20 30 40 50 60 70\n15 25 35 75 95", 2),
            ("10 10\n1 3 5 7 9 11 13 15 17 19\n2 4 6 8 10 12 14 16 18 20", 2),
            ("5000 5000\n" + " ".join(str((i * 19) % 10000 + 1) for i in range(5000)) + "\n" + " ".join(str((i * 23) % 10000 + 1) for i in range(5000)), 2),
            ("15000 15000\n" + " ".join(str((i * 997) % 1000000 + 1) for i in range(15000)) + "\n" + " ".join(str((i * 991) % 1000000 + 1) for i in range(15000)), 2),
        ],
    },
    # 15. TU031
    {
        "id": "TU031",
        "title": "San bằng mức điểm cao nhất",
        "filename": "SANBANGDIEM.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Cuối tháng thi đua làm việc tốt ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, cô tổng phụ trách ghi lại số bông hoa điểm tốt hiện có của từng tổ. "
            "Để mọi tổ đều phấn đấu đạt cùng thành tích ngang với tổ đang dẫn đầu, cô phát động tuần lễ thi đua thưởng thêm hoa cho những tổ còn thiếu. "
            "Mỗi bông hoa mới kiếm thêm chỉ giúp tăng thành tích của một tổ lên đúng một đơn vị. "
            "Cô muốn biết mức điểm cao nhất hiện nay và tổng số bông hoa ít nhất cả lớp cần kiếm thêm."
        ),
        "requirement": (
            "Cho dãy gồm N số tự nhiên a_1, a_2, ..., a_N. "
            "Mỗi thao tác cho phép tăng một số bất kỳ trong dãy lên thêm 1 đơn vị. "
            "Ta muốn thực hiện ít thao tác nhất để toàn bộ N số trong dãy đều bằng đúng giá trị lớn nhất ban đầu của dãy. "
            "Hãy in hai số trên một dòng: giá trị lớn nhất ban đầu của dãy và tổng số đơn vị cần tăng thêm ít nhất."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên không âm a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất chứa hai số nguyên không âm cách nhau bởi một dấu cách: giá trị lớn nhất ban đầu và tổng số đơn vị cần tăng thêm."
        ),
        "constraints": "1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; 0 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "4\n3 7 5 7",
                "explanation": (
                    "Giá trị lớn nhất ban đầu của dãy là 7. "
                    "Số 3 cần tăng thêm 4 đơn vị, số 5 cần tăng thêm 2 đơn vị, còn hai số 7 không cần tăng thêm. "
                    "Tổng số đơn vị cần tăng là 4 + 0 + 2 + 0 = 6 nên in ra 7 và 6."
                ),
            },
            {
                "input": "5\n10 4 6 8 2",
                "explanation": (
                    "Số lớn nhất trong năm số là 10. "
                    "Các số còn lại lần lượt cần tăng thêm 6, 4, 2 và 8 đơn vị để cùng đạt mức 10. "
                    "Cộng lại được tổng cần tăng là 20 nên hai số phải in là 10 và 20."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "lon_nhat = max(a)\n"
            "tong_tang = 0\n"
            "for x in a:\n"
            "    tong_tang = tong_tang + (lon_nhat - x)\n"
            "print(lon_nhat, tong_tang)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\n3 7 5 7", 1),
            ("5\n10 4 6 8 2", 1),
            ("1\n5", 1),
            ("4\n8 8 8 8", 1),
            ("6\n0 0 0 0 0 100", 2),
            ("5\n1000000000 0 500000000 1000000000 250000000", 2),
            ("7\n12 45 33 89 67 10 89", 2),
            ("10\n1 2 3 4 5 6 7 8 9 10", 2),
            ("5000\n" + " ".join(str(i * 100) for i in range(5000)), 2),
            ("20000\n" + " ".join(str((i * 100003) % 1000000000) for i in range(20000)), 2),
        ],
    },
    # 16. TU032
    {
        "id": "TU032",
        "title": "Xếp lồng hộp vuông ít chồng nhất",
        "filename": "LONGHOPVUONG.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sau buổi quyên góp đồ dùng học tập tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, nhà kho còn lại rất nhiều hộp giấy hình vuông rỗng đủ kích thước. "
            "Để tiết kiệm diện tích mặt sàn, thầy bảo vệ xếp các hộp nhỏ nằm gọn vào bên trong hộp lớn hơn hẳn, tạo thành từng chồng hộp lồng nhau gọn gàng. "
            "Mỗi chiếc hộp chỉ chứa trực tiếp tối đa một hộp nhỏ hơn nằm ngay trong lòng nó, tuy nhiên hộp bên trong đó lại có thể tiếp tục chứa hộp bé hơn nữa. "
            "Em hãy tính số chồng hộp ít nhất còn nhìn thấy sau khi xếp khéo léo nhất."
        ),
        "requirement": (
            "Có N chiếc hộp vuông rỗng với độ dài cạnh lần lượt là a_1, a_2, ..., a_N. "
            "Một chiếc hộp có cạnh x có thể đặt lọt vào bên trong một chiếc hộp có cạnh y nếu x < y (nhỏ hơn hẳn) và hộp cạnh y chưa chứa trực tiếp chiếc hộp nào khác bên trong nó. "
            "Các hộp lồng nối tiếp nhau tạo thành một chồng hộp (hộp ngoài cùng bao bọc tất cả các hộp bên trong). "
            "Hãy tìm số lượng chồng hộp ít nhất có thể sau khi thực hiện các thao tác lồng hộp tối ưu."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách là độ dài cạnh của các chiếc hộp."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số chồng hộp ít nhất còn lại."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5\n4 2 4 3 4",
                "explanation": (
                    "Có ba chiếc hộp cùng kích thước 4 không thể lồng vào nhau nên chắc chắn cần ít nhất 3 chồng riêng biệt. "
                    "Ta đặt hộp cạnh 2 vào trong hộp cạnh 3 rồi đặt cả hai vào một hộp cạnh 4, hai hộp cạnh 4 còn lại đứng riêng. "
                    "Do đó số chồng hộp ít nhất sau khi lồng là 3."
                ),
            },
            {
                "input": "6\n5 1 2 5 3 2",
                "explanation": (
                    "Kích thước xuất hiện nhiều nhất là cạnh 2 và cạnh 5, mỗi loại có đúng 2 chiếc hộp. "
                    "Ta ghép thành 2 chồng: chồng một lồng 1 -> 2 -> 3 -> 5 và chồng hai lồng 2 -> 5. "
                    "Như vậy chỉ cần tối thiểu 2 chồng hộp."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "it_nhat = 1\n"
            "chuoi = 1\n"
            "for i in range(1, n):\n"
            "    if a[i] == a[i - 1]:\n"
            "        chuoi = chuoi + 1\n"
            "        if chuoi > it_nhat:\n"
            "            it_nhat = chuoi\n"
            "    else:\n"
            "        chuoi = 1\n"
            "print(it_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n4 2 4 3 4", 1),
            ("6\n5 1 2 5 3 2", 1),
            ("1\n9", 1),
            ("5\n1 2 3 4 5", 1),
            ("6\n7 7 7 7 7 7", 2),
            ("8\n10 20 10 30 20 10 40 20", 2),
            ("10\n1000000000 5 1000000000 5 5 1000000000 5 9 8 7", 2),
            ("12\n3 1 4 1 5 9 2 6 5 3 5 8", 2),
            ("5000\n" + " ".join(str((i * 13) % 100 + 1) for i in range(5000)), 2),
            ("20000\n" + " ".join(str((i * 7) % 1000 + 1) for i in range(20000)), 2),
        ],
    },
    # 17. TU033
    {
        "id": "TU033",
        "title": "Ghép cặp đồng đội cân bằng nhất",
        "filename": "GHEPCAPCANBANG.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hội thao cầu lông đôi của Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê có một số chẵn thí sinh tham dự, mỗi em đã được chấm sẵn một điểm kỹ năng riêng. "
            "Ban tổ chức muốn chia toàn bộ các bạn thành các đôi thi đấu sao cho không có đội nào quá áp đảo so với mặt bằng chung. "
            "Sức mạnh của mỗi đội được tính bằng tổng điểm kỹ năng của hai thành viên trong đội đó. "
            "Thầy thể dục cần tìm cách ghép cặp sao cho sức mạnh của đội mạnh nhất đạt mức thấp nhất có thể."
        ),
        "requirement": (
            "Cho số nguyên dương N và 2*N số nguyên dương a_1, a_2, ..., a_{2N} là điểm kỹ năng của 2*N học sinh. "
            "Cần chia toàn bộ 2*N học sinh thành đúng N cặp (mỗi học sinh thuộc đúng một cặp). "
            "Gọi sức mạnh của một cặp là tổng điểm kỹ năng của hai học sinh trong cặp đó. "
            "Hãy tìm giá trị nhỏ nhất có thể của sức mạnh lớn nhất trong số N cặp được ghép."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N (số cặp cần ghép). "
            "Dòng thứ hai chứa 2*N số nguyên dương a_1, a_2, ..., a_{2N} cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là giá trị nhỏ nhất có thể của tổng điểm cặp mạnh nhất."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "2\n3 5 2 6",
                "explanation": (
                    "Bốn học sinh có điểm kỹ năng sắp xếp là 2, 3, 5 và 6. "
                    "Ghép bạn 2 với bạn 6 được tổng 8, đồng thời ghép bạn 3 với bạn 5 cũng được tổng 8. "
                    "Cách chia này giúp tổng lớn nhất trong hai cặp đạt mức nhỏ nhất là 8."
                ),
            },
            {
                "input": "3\n4 1 9 2 7 3",
                "explanation": (
                    "Sáu điểm kỹ năng tăng dần là 1, 2, 3, 4, 7 và 9. "
                    "Ta ghép đối xứng đầu với cuối thành ba cặp (1, 9) tổng 10, (2, 7) tổng 9 và (3, 4) tổng 7. "
                    "Cặp mạnh nhất có tổng bằng 10 và không có cách ghép nào làm tổng lớn nhất nhỏ hơn 10."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "kq = 0\n"
            "for i in range(n):\n"
            "    tong_cap = a[i] + a[2 * n - 1 - i]\n"
            "    if tong_cap > kq:\n"
            "        kq = tong_cap\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2\n3 5 2 6", 1),
            ("3\n4 1 9 2 7 3", 1),
            ("1\n15 25", 1),
            ("3\n5 5 5 5 5 5", 1),
            ("4\n1 1 1 1 100 100 100 100", 2),
            ("5\n10 20 30 40 50 60 70 80 90 100", 2),
            ("4\n1000000000 1 999999999 2 500000000 500000001 3 999999998", 2),
            ("6\n12 7 25 3 19 8 14 2 21 6 11 16", 2),
            ("2500\n" + " ".join(str((i * 31) % 10000 + 1) for i in range(5000)), 2),
            ("10000\n" + " ".join(str((i * 9973) % 1000000000 + 1) for i in range(20000)), 2),
        ],
    },
    # 18. TU034
    {
        "id": "TU034",
        "title": "Tốc độ ăn kẹo chậm nhất vừa kịp giờ",
        "filename": "TOCDOANKEO.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong trò chơi dân gian ngày hội Trung thu tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, trên bàn bày sẵn nhiều hộp kẹo trái cây với số viên khác nhau. "
            "Đội chơi có một quỹ thời gian cố định tính theo từng giờ để thưởng thức hết toàn bộ các hộp kẹo trên bàn. "
            "Mỗi giờ, đội chỉ chọn đúng một hộp còn kẹo và ăn một lượng tối đa cố định; nếu hộp đó còn ít hơn định mức thì ăn hết hộp rồi chờ sang giờ tiếp theo. "
            "Các bạn muốn biết tốc độ ăn mỗi giờ nhỏ nhất là bao nhiêu để vẫn hoàn thành đúng hạn."
        ),
        "requirement": (
            "Có N hộp kẹo, hộp thứ i chứa a_i viên kẹo, và bạn có tổng cộng H giờ (H >= N). "
            "Trong mỗi giờ, bạn chọn một hộp còn kẹo và ăn tối đa K viên từ hộp đó; nếu hộp còn ít hơn K viên thì bạn ăn hết phần còn lại của hộp đó rồi dừng lại trong giờ ấy "
            "(không chuyển sang hộp khác trong cùng một giờ). "
            "Hãy tìm số nguyên dương K nhỏ nhất để có thể ăn hết cả N hộp kẹo trong không quá H giờ."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và H cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tốc độ ăn K nhỏ nhất thỏa mãn yêu cầu."
        ),
        "constraints": "1 <= N <= 10^5; N <= H <= 10^14; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; N <= H <= 10^14; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "4 8\n3 6 7 11",
                "explanation": (
                    "Với tốc độ K = 4 viên mỗi giờ, bốn hộp lần lượt tốn 1, 2, 2 và 3 giờ, tổng cộng đúng 8 giờ nên kịp hạn. "
                    "Nếu hạ xuống K = 3 viên mỗi giờ thì cần tới 1 + 2 + 3 + 4 = 10 giờ, vượt quá 8 giờ cho phép. "
                    "Do đó tốc độ K nhỏ nhất cần tìm là 4."
                ),
            },
            {
                "input": "3 6\n10 5 8",
                "explanation": (
                    "Nếu chọn K = 5 viên mỗi giờ, ba hộp kẹo tốn lần lượt 2, 1 và 2 giờ, tổng bằng 5 giờ không vượt quá 6 giờ. "
                    "Nếu thử K = 4 viên mỗi giờ thì cần 3 + 2 + 2 = 7 giờ, không kịp thời gian quy định. "
                    "Vì vậy tốc độ tối ưu nhỏ nhất là 5."
                ),
            },
        ],
        "solution": (
            "n, h = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "trai = 1\n"
            "phai = max(a)\n"
            "kq = phai\n"
            "while trai <= phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    tong_gio = 0\n"
            "    for x in a:\n"
            "        tong_gio = tong_gio + (x + giua - 1) // giua\n"
            "    if tong_gio <= h:\n"
            "        kq = giua\n"
            "        phai = giua - 1\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, h = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4 8\n3 6 7 11", 1),
            ("3 6\n10 5 8", 1),
            ("1 10\n7", 1),
            ("4 4\n5 12 3 9", 1),
            ("5 100000000000000\n1000000000 1000000000 1000000000 1000000000 1000000000", 2),
            ("3 5\n1000000000 1000000000 1000000000", 2),
            ("5 7\n30 11 23 4 20", 2),
            ("6 10\n100 200 300 400 500 600", 2),
            ("2000 5000\n" + " ".join(str((i * 12345 + 67) % 100000 + 1) for i in range(2000)), 2),
            ("10000 25000\n" + " ".join(str((i * 1000003 + 7) % 1000000000 + 1) for i in range(10000)), 2),
        ],
    },
    # 19. TU035
    {
        "id": "TU035",
        "title": "Đưa hai số về cùng một bội số",
        "filename": "VEBOICHUNG.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi sinh hoạt câu lạc bộ Toán tuổi thơ Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, cô giáo viết lên bảng hai số tự nhiên dương rất lớn cùng một ước số mục tiêu. "
            "Người chơi được phép bấm nút tăng hoặc giảm từng số trên bảng đi đúng một đơn vị ở mỗi bước. "
            "Nhiệm vụ đặt ra là đưa cả hai số về gặp nhau tại cùng một số nguyên dương chia hết cho số mục tiêu đã cho. "
            "Các bạn nhỏ cần tính tổng số bước bấm ít nhất có thể để hoàn thành thử thách."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B và K. Ở mỗi bước, bạn có thể tăng hoặc giảm A đi 1 đơn vị, hoặc tăng hoặc giảm B đi 1 đơn vị. "
            "Bạn cần chọn một số nguyên dương X chia hết cho K (tức X >= K và X chia hết cho K) sao cho tổng số bước biến đổi A thành X và B thành X, "
            "tức là |A - X| + |B - X|, là nhỏ nhất có thể. Hãy in tổng số bước nhỏ nhất đó."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương A, B và K cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng số bước biến đổi ít nhất."
        ),
        "constraints": "1 <= A, B, K <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, K <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B, K <= 10^14.",
        ],
        "examples": [
            {
                "input": "5 9 4",
                "explanation": (
                    "Các số nguyên dương chia hết cho 4 gần nhất là 4, 8 và 12. "
                    "Nếu chọn X = 8 nằm giữa 5 và 9 thì số bước biến đổi là |5 - 8| + |9 - 8| = 3 + 1 = 4 bước. "
                    "Chọn X = 4 cần 6 bước và X = 12 cần 10 bước nên kết quả nhỏ nhất là 4."
                ),
            },
            {
                "input": "2 3 10",
                "explanation": (
                    "Số nguyên dương nhỏ nhất chia hết cho 10 là X = 10 vì không được chọn X = 0. "
                    "Khi đưa 2 và 3 cùng lên 10, tổng số bước cần dùng là |2 - 10| + |3 - 10| = 8 + 7 = 15 bước. "
                    "Mọi bội dương lớn hơn của 10 đều tốn nhiều bước hơn nên đáp số là 15."
                ),
            },
        ],
        "solution": (
            "a, b, k = map(int, input().split())\n"
            "nho = min(a, b)\n"
            "lon = max(a, b)\n"
            "x_tren = ((nho + k - 1) // k) * k\n"
            "kq = abs(a - x_tren) + abs(b - x_tren)\n"
            "q_duoi = nho // k\n"
            "if q_duoi >= 1:\n"
            "    x_duoi = q_duoi * k\n"
            "    chi_phi = abs(a - x_duoi) + abs(b - x_duoi)\n"
            "    if chi_phi < kq:\n"
            "        kq = chi_phi\n"
            "print(kq)"
        ),
        "starterCode": (
            "a, b, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 9 4", 1),
            ("2 3 10", 1),
            ("12 12 6", 1),
            ("11 13 10", 1),
            ("17 19 10", 2),
            ("100 200 7", 2),
            ("1 1 100000000000000", 2),
            ("99999999999991 99999999999993 100000000000000", 2),
            ("99999999999997 99999999999999 100000000000000", 2),
            ("12345678901234 98765432109876 1000000007", 2),
        ],
    },
    # 20. TT030
    {
        "id": "TT030",
        "title": "Mua sách giáo khoa trọn bộ giảm giá",
        "filename": "MUABOSACH.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu năm học mới, thư viện Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê đặt mua bổ sung sách giáo khoa ba môn Toán, Tiếng Việt và Tin học tại nhà sách trung tâm thành phố. "
            "Mỗi đầu sách có đơn giá bán lẻ riêng, tuy nhiên nhà sách áp dụng ưu đãi hấp dẫn cho mỗi bộ đủ cả ba cuốn khác môn mua kèm nhau. "
            "Thầy thủ thư cần mua một số lượng nhất định cho từng môn học và muốn ghép trọn bộ khéo nhất để tiết kiệm tối đa ngân sách. "
            "Em hãy tính tổng số tiền ít nhất nhà trường phải thanh toán."
        ),
        "requirement": (
            "Giá bán lẻ của một quyển sách Toán là P1 đồng, Tiếng Việt là P2 đồng và Tin học là P3 đồng. "
            "Mỗi khi ghép đủ một bộ gồm đúng 1 sách Toán, 1 sách Tiếng Việt và 1 sách Tin học, cửa hàng giảm giá G đồng cho bộ đó (1 <= G < P1 + P2 + P3). "
            "Nhà trường cần mua đúng A quyển Toán, B quyển Tiếng Việt và C quyển Tin học. "
            "Hãy tính tổng số tiền ít nhất phải trả."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa bốn số nguyên dương P1, P2, P3 và G cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa ba số nguyên không âm A, B và C cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng số tiền ít nhất nhà trường cần trả (đơn vị đồng)."
        ),
        "constraints": "1 <= P1, P2, P3 <= 10^6; 1 <= G < P1 + P2 + P3; 0 <= A, B, C <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 0 <= A, B, C <= 100; 1 <= P1, P2, P3 <= 10^5.",
            "Subtest 2 (60%): 0 <= A, B, C <= 10^5; 1 <= P1, P2, P3 <= 10^6.",
        ],
        "examples": [
            {
                "input": "15000 12000 18000 5000\n4 3 5",
                "explanation": (
                    "Tổng tiền mua lẻ là 4 * 15000 + 3 * 12000 + 5 * 18000 = 186000 đồng. "
                    "Với 4 Toán, 3 Tiếng Việt và 5 Tin học, nhà trường ghép được nhiều nhất 3 bộ đầy đủ nên được giảm 3 * 5000 = 15000 đồng. "
                    "Số tiền ít nhất cần thanh toán là 186000 - 15000 = 171000 đồng."
                ),
            },
            {
                "input": "20000 15000 10000 4000\n2 5 2",
                "explanation": (
                    "Tiền mua lẻ chưa giảm là 2 * 20000 + 5 * 15000 + 2 * 10000 = 135000 đồng. "
                    "Số bộ tối đa ghép được bằng min(2, 5, 2) = 2 bộ, giúp tiết kiệm 2 * 4000 = 8000 đồng. "
                    "Vì vậy tổng tiền phải trả còn lại 135000 - 8000 = 127000 đồng."
                ),
            },
        ],
        "solution": (
            "p1, p2, p3, g = map(int, input().split())\n"
            "a, b, c = map(int, input().split())\n"
            "so_bo = min(a, b, c)\n"
            "tong_le = a * p1 + b * p2 + c * p3\n"
            "phai_tra = tong_le - so_bo * g\n"
            "print(phai_tra)"
        ),
        "starterCode": (
            "p1, p2, p3, g = map(int, input().split())\n"
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("15000 12000 18000 5000\n4 3 5", 1),
            ("20000 15000 10000 4000\n2 5 2", 1),
            ("10000 10000 10000 3000\n5 0 4", 1),
            ("100 200 300 50\n1 1 1", 1),
            ("25000 22000 18000 10000\n0 0 0", 2),
            ("50000 40000 30000 25000\n100 100 100", 2),
            ("120000 150000 180000 90000\n500 300 400", 2),
            ("500000 600000 700000 450000\n10000 20000 15000", 2),
            ("1000000 1000000 1000000 2999999\n100000 100000 100000", 2),
            ("999999 888888 777777 500000\n100000 50000 75000", 2),
        ],
    },
    # 21. TT031
    {
        "id": "TT031",
        "title": "Xếp giải Hội thi Tin học trẻ",
        "filename": "XEPLOAITHT.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Hội thi Tin học trẻ cấp thành phố Đà Nẵng vừa khép lại tại Trường Tiểu học Huỳnh Ngọc Huệ trong không khí hồi hộp và hào hứng của hàng trăm thí sinh nhí. "
            "Sau khi chấm xong toàn bộ bài thi thực hành Python trên thang điểm trăm, ban giám khảo công bố bảng quy đổi mức giải thưởng theo điểm tổng kết. "
            "Để bộ phận thư ký in giấy khen thật nhanh và không nhầm lẫn, thầy phụ trách nhờ các bạn viết chương trình tự động đọc điểm và xuất tên giải tương ứng."
        ),
        "requirement": (
            "Cho số nguyên S (0 <= S <= 100) là điểm tổng kết của một thí sinh trong Hội thi Tin học trẻ. "
            "Hãy xếp giải theo đúng quy định sau (in chữ hoa không dấu): "
            "nếu S >= 90 in GIAI NHAT; "
            "nếu 75 <= S <= 89 in GIAI NHI; "
            "nếu 60 <= S <= 74 in GIAI BA; "
            "nếu 45 <= S <= 59 in KHUYEN KHICH; "
            "nếu S < 45 in CHUA DAT GIAI."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa một số nguyên S trong đoạn từ 0 đến 100."
        ),
        "outputDesc": (
            "Một dòng duy nhất là tên mức giải viết hoa không dấu tương ứng với điểm S."
        ),
        "constraints": "0 <= S <= 100.",
        "subtests": [
            "Subtest 1 (40%): S không rơi vào các mốc biên 45, 60, 75, 90.",
            "Subtest 2 (60%): 0 <= S <= 100 bao gồm đầy đủ các mốc biên.",
        ],
        "examples": [
            {
                "input": "92",
                "explanation": (
                    "Thí sinh đạt 92 điểm, lớn hơn hoặc bằng mốc 90 điểm theo quy chế chấm giải. "
                    "Do đó hệ thống xếp mức cao nhất và in GIAI NHAT."
                ),
            },
            {
                "input": "68",
                "explanation": (
                    "Điểm số 68 nằm trong khoảng từ 60 đến 74 điểm. "
                    "Đối chiếu bảng quy định của hội thi, thí sinh nhận danh hiệu GIAI BA."
                ),
            },
        ],
        "solution": (
            "s = int(input())\n"
            "if s >= 90:\n"
            "    print('GIAI NHAT')\n"
            "elif s >= 75:\n"
            "    print('GIAI NHI')\n"
            "elif s >= 60:\n"
            "    print('GIAI BA')\n"
            "elif s >= 45:\n"
            "    print('KHUYEN KHICH')\n"
            "else:\n"
            "    print('CHUA DAT GIAI')"
        ),
        "starterCode": (
            "s = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("92", 1),
            ("68", 1),
            ("80", 1),
            ("50", 1),
            ("90", 2),
            ("89", 2),
            ("75", 2),
            ("60", 2),
            ("45", 2),
            ("0", 2),
        ],
    },
    # 22. TT032
    {
        "id": "TT032",
        "title": "Chi quỹ lớp mua quà và vở thưởng",
        "filename": "QUYLOPTHUONG.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Kết thúc học kỳ một, lớp Năm A Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê tổng kết quỹ lớp để chuẩn bị phần thưởng cho buổi họp mặt phụ huynh. "
            "Trước hết, cô chủ nhiệm dành tiền mua đủ số phần quà chính có giá như nhau để trao cho các bạn đạt danh hiệu xuất sắc. "
            "Toàn bộ số tiền còn dư sau khi mua quà chính sẽ được dùng để mua thêm thật nhiều quyển vở ô li làm quà khích lệ cho cả lớp. "
            "Ban cán sự lớp cần báo cáo rõ tiền mua quà, số vở mua thêm và tiền dư cuối cùng."
        ),
        "requirement": (
            "Lớp có tổng quỹ M đồng. Đầu tiên lớp mua đúng K phần quà chính, mỗi phần giá P đồng (dữ liệu luôn đảm bảo M >= K * P). "
            "Sau đó, dùng toàn bộ số tiền còn lại để mua thêm nhiều quyển vở nhất có thể, mỗi quyển giá Q đồng. "
            "Hãy in ba số trên cùng một dòng: tổng số tiền mua K phần quà chính, số quyển vở mua thêm được và số tiền còn thừa cuối cùng."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương M, K, P và Q cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất chứa ba số nguyên không âm cách nhau bởi một dấu cách: tiền mua quà chính, số quyển vở mua thêm và số tiền còn thừa."
        ),
        "constraints": "1 <= P, Q <= 10^6; 1 <= K <= 10^5; K * P <= M <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M <= 10^6; 1 <= K <= 100.",
            "Subtest 2 (60%): 1 <= M <= 10^12; 1 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "200000 3 45000 12000",
                "explanation": (
                    "Mua 3 phần quà chính giá 45000 đồng hết 3 * 45000 = 135000 đồng, quỹ còn dư 200000 - 135000 = 65000 đồng. "
                    "Với 65000 đồng và giá vở 12000 đồng một quyển, lớp mua thêm được 5 quyển hết 60000 đồng và còn thừa 5000 đồng. "
                    "Ba số cần báo cáo lần lượt là 135000, 5 và 5000."
                ),
            },
            {
                "input": "500000 4 80000 15000",
                "explanation": (
                    "Tổng tiền mua 4 phần quà chính là 4 * 80000 = 320000 đồng, còn lại 180000 đồng. "
                    "Chia đều cho giá vở 15000 đồng thì mua vừa tròn 12 quyển vở và không thừa đồng nào. "
                    "Do đó ba số in ra là 320000, 12 và 0."
                ),
            },
        ],
        "solution": (
            "m, k, p, q = map(int, input().split())\n"
            "tien_qua = k * p\n"
            "con_lai = m - tien_qua\n"
            "so_vo = con_lai // q\n"
            "tien_thua = con_lai % q\n"
            "print(tien_qua, so_vo, tien_thua)"
        ),
        "starterCode": (
            "m, k, p, q = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("200000 3 45000 12000", 1),
            ("500000 4 80000 15000", 1),
            ("100000 5 20000 8000", 1),
            ("50000 1 45000 10000", 1),
            ("1000000 10 55000 7000", 2),
            ("5000000 25 120000 13000", 2),
            ("100000000 1000 50000 9999", 2),
            ("10000000000 50000 100000 12500", 2),
            ("1000000000000 100000 1000000 1", 2),
            ("987654321000 12345 678900 123456", 2),
        ],
    },
    # 23. TT033
    {
        "id": "TT033",
        "title": "Tổng doanh thu bãi gửi xe đạp",
        "filename": "GUIXEDAP.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhà xe gần cổng Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê phục vụ học sinh gửi xe đạp cả ngày thường lẫn hai ngày cuối tuần học câu lạc bộ. "
            "Giá vé gửi mỗi lượt vào ngày thường thấp hơn giá vé vào thứ bảy và chủ nhật. "
            "Để khuyến khích các bạn đi xe đạp đều đặn bảo vệ môi trường, chú trông xe áp dụng chính sách hoàn lại một khoản tiền cố định cho những bạn có tổng số lượt gửi trong tuần từ mười lượt trở lên. "
            "Cuối tuần, chú muốn cộng nhanh tổng số tiền thực thu của cả bãi xe."
        ),
        "requirement": (
            "Bãi gửi xe có N học sinh gửi xe trong tuần với mức phí P1 đồng mỗi lượt ngày thường và P2 đồng mỗi lượt cuối tuần. "
            "Học sinh thứ i gửi a_i lượt ngày thường và b_i lượt cuối tuần. "
            "Nếu tổng số lượt gửi của học sinh đó trong tuần thỏa mãn a_i + b_i >= 10 thì học sinh đó được hoàn lại đúng R đồng "
            "(dữ liệu đảm bảo R <= 10 * min(P1, P2)). "
            "Hãy tính tổng số tiền thực thu của bãi xe từ tất cả N học sinh."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa bốn số nguyên dương N, P1, P2 và R cách nhau bởi dấu cách. "
            "N dòng tiếp theo, dòng thứ i chứa hai số nguyên không âm a_i và b_i cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng số tiền bãi xe thu được (đơn vị đồng)."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= P1, P2 <= 10^5; 1 <= R <= 10 * min(P1, P2); 0 <= a_i, b_i <= 50.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "3 2000 3000 5000\n5 2\n8 3\n4 6",
                "explanation": (
                    "Bạn thứ nhất gửi 7 lượt nên trả 5 * 2000 + 2 * 3000 = 16000 đồng. "
                    "Bạn thứ hai gửi 11 lượt được hoàn 5000 đồng nên trả 8 * 2000 + 3 * 3000 - 5000 = 20000 đồng; bạn thứ ba gửi đúng 10 lượt cũng được hoàn 5000 đồng nên trả 21000 đồng. "
                    "Tổng tiền thu được từ cả ba bạn là 16000 + 20000 + 21000 = 57000 đồng."
                ),
            },
            {
                "input": "2 3000 4000 6000\n6 4\n3 1",
                "explanation": (
                    "Bạn đầu tiên gửi 6 + 4 = 10 lượt nên hưởng mức hoàn 6000 đồng, phải trả 18000 + 16000 - 6000 = 28000 đồng. "
                    "Bạn thứ hai chỉ gửi 4 lượt nên trả nguyên giá 3 * 3000 + 1 * 4000 = 13000 đồng. "
                    "Cộng lại, bãi xe thu được tổng cộng 28000 + 13000 = 41000 đồng."
                ),
            },
        ],
        "solution": (
            "n, p1, p2, r = map(int, input().split())\n"
            "tong_thu = 0\n"
            "for _ in range(n):\n"
            "    a, b = map(int, input().split())\n"
            "    tien = a * p1 + b * p2\n"
            "    if a + b >= 10:\n"
            "        tien = tien - r\n"
            "    tong_thu = tong_thu + tien\n"
            "print(tong_thu)"
        ),
        "starterCode": (
            "n, p1, p2, r = map(int, input().split())\n"
            "ds = []\n"
            "for _ in range(n):\n"
            "    a, b = map(int, input().split())\n"
            "    ds.append((a, b))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 2000 3000 5000\n5 2\n8 3\n4 6", 1),
            ("2 3000 4000 6000\n6 4\n3 1", 1),
            ("1 2000 2000 20000\n5 5", 1),
            ("2 1000 1500 5000\n0 0\n5 4", 1),
            ("5 2500 3500 4000\n9 0\n9 1\n0 10\n10 0\n5 5", 2),
            ("4 10000 15000 20000\n20 10\n5 5\n4 5\n12 0", 2),
            ("6 5000 7000 10000\n50 50\n0 9\n9 0\n1 9\n8 2\n3 3", 2),
            ("100 3000 5000 8000\n" + "\n".join(f"{i % 12} {i % 5}" for i in range(100)), 2),
            ("2000 4000 6000 10000\n" + "\n".join(f"{(i * 3) % 15} {(i * 2) % 6}" for i in range(2000)), 2),
            ("10000 100000 100000 50000\n" + "\n".join(f"{(i % 20) + 1} {i % 10}" for i in range(10000)), 2),
        ],
    },
    # 24. TT034
    {
        "id": "TT034",
        "title": "Tiết kiệm có thưởng định kỳ mua xe đạp",
        "filename": "TIETKIEMXEDAP.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Bạn Minh Anh học lớp Năm Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê ấp ủ ước mơ tự dành dụm tiền mua một chiếc xe đạp thể thao mới để đạp xe đi học mỗi sáng. "
            "Mỗi ngày em đều đặn bỏ vào heo đất một số tiền nhỏ từ tiền ăn sáng dư ra. "
            "Thấy con gái kiên trì, bố hứa cuối mỗi tuần sẽ thưởng thêm một khoản khuyến khích, còn ông ngoại hứa cứ cuối mỗi chu kỳ ba mươi ngày sẽ lì xì thêm một khoản lớn hơn. "
            "Minh Anh muốn biết mình cần kiên trì ít nhất bao nhiêu ngày để đủ tiền mua xe."
        ),
        "requirement": (
            "Bắt đầu từ ngày 1 với 0 đồng, mỗi ngày bạn bỏ vào ống tiết kiệm đúng K đồng. "
            "Ngoài ra, vào cuối mỗi tuần (các ngày thứ 7, 14, 21, ...) bạn được thưởng thêm W đồng, "
            "và vào cuối mỗi đợt 30 ngày (các ngày thứ 30, 60, 90, ...) bạn được thưởng thêm M đồng "
            "(vào những ngày vừa chia hết cho 7 vừa chia hết cho 30 thì được nhận cả hai khoản thưởng). "
            "Hãy tìm số ngày ít nhất để tổng số tiền trong ống đạt từ S đồng trở lên."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương K, W, M và S cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số ngày ít nhất để có ít nhất S đồng."
        ),
        "constraints": "1 <= K, W, M <= 10^9; 1 <= S <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 10^6.",
            "Subtest 2 (60%): 1 <= S <= 10^14.",
        ],
        "examples": [
            {
                "input": "10000 20000 50000 100000",
                "explanation": (
                    "Hết ngày thứ 7, bạn có 7 * 10000 = 70000 đồng tiền hằng ngày cộng thêm 1 lần thưởng tuần 20000 đồng, tổng mới đạt 90000 đồng chưa đủ 100000 đồng. "
                    "Sang ngày thứ 8 bỏ thêm 10000 đồng nữa thì đạt vừa tròn 100000 đồng nên cần ít nhất 8 ngày."
                ),
            },
            {
                "input": "5000 15000 40000 250000",
                "explanation": (
                    "Đến hết ngày 29, tổng tiền gồm 29 * 5000 = 145000 đồng hằng ngày và 4 lần thưởng tuần 4 * 15000 = 60000 đồng, mới được 205000 đồng. "
                    "Vào ngày thứ 30, cộng thêm 5000 đồng cùng thưởng đợt ba mươi ngày 40000 đồng giúp tổng đạt đúng 250000 đồng. "
                    "Do đó số ngày ít nhất cần tiết kiệm là 30."
                ),
            },
        ],
        "solution": (
            "k, w, m, s = map(int, input().split())\n"
            "trai = 1\n"
            "phai = (s + k - 1) // k\n"
            "kq = phai\n"
            "while trai <= phai:\n"
            "    ngay = (trai + phai) // 2\n"
            "    tong = ngay * k + (ngay // 7) * w + (ngay // 30) * m\n"
            "    if tong >= s:\n"
            "        kq = ngay\n"
            "        phai = ngay - 1\n"
            "    else:\n"
            "        trai = ngay + 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "k, w, m, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10000 20000 50000 100000", 1),
            ("5000 15000 40000 250000", 1),
            ("500 100 200 300", 1),
            ("1000 5000 10000 12000", 1),
            ("1 1 1 1000000", 2),
            ("100 1000 5000 210000", 2),
            ("1000 5000 20000 1000000000", 2),
            ("50000 200000 1000000 50000000000000", 2),
            ("1 1000000000 1000000000 100000000000000", 2),
            ("1000000000 1000000000 1000000000 100000000000000", 2),
        ],
    },
    # 25. TT035
    {
        "id": "TT035",
        "title": "Dây chuyền đóng hộp sữa có bảo trì",
        "filename": "DONGHOPSUA.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Trong chuyến trải nghiệm hướng nghiệp tại khu công nghiệp Hòa Khánh phường Liên Chiểu, các bạn học sinh Trường Tiểu học Huỳnh Ngọc Huệ được tận mắt chứng kiến xưởng sữa đóng hộp tự động. "
            "Xưởng vận hành song song hai dây chuyền chạy suốt từng phút tròn với năng suất riêng biệt. "
            "Để máy móc luôn bền bỉ, cứ sau một khoảng thời gian chạy liên tục quy định thì cả hai dây chuyền cùng tạm dừng bảo trì trong vài phút rồi mới chạy chu kỳ mới. "
            "Các bạn muốn tính thời gian ngắn nhất hoàn thành đơn hàng và tổng số hộp thực tế đã đóng được."
        ),
        "requirement": (
            "Xưởng vận hành đồng thời hai dây chuyền: dây chuyền 1 đóng được A hộp mỗi phút và dây chuyền 2 đóng được B hộp mỗi phút. "
            "Cứ sau mỗi C phút vận hành liên tục, cả hai dây chuyền cùng nghỉ bảo trì D phút rồi mới tiếp tục chu kỳ mới gồm C phút chạy và D phút nghỉ. "
            "Xưởng cần đóng được ít nhất N hộp sữa (mỗi phút vận hành đều chạy trọn vẹn cả phút và dừng ngay khi hết phút đạt hoặc vượt N hộp; "
            "nếu đạt mục tiêu ngay cuối phút chạy thứ C của một chu kỳ thì không tính D phút nghỉ phía sau). "
            "Hãy in hai dòng: dòng đầu là tổng số phút nguyên ít nhất cần thiết (bao gồm các lần nghỉ đã diễn ra), dòng hai là tổng số hộp sữa thực tế đã đóng được đến hết phút đó."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa năm số nguyên dương A, B, C, D và N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Gồm hai dòng: dòng đầu tiên in tổng số phút nguyên ít nhất cần thiết; "
            "dòng thứ hai in tổng số hộp sữa thực tế đã đóng được đến hết phút đó."
        ),
        "constraints": "1 <= A, B, C, D <= 10^6; 1 <= N <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "3 2 4 2 21",
                "explanation": (
                    "Mỗi phút chạy cả hai dây chuyền đóng tổng cộng 3 + 2 = 5 hộp sữa nên để có ít nhất 21 hộp cần 5 phút vận hành, đóng ra 25 hộp. "
                    "Sau 4 phút vận hành đầu tiên máy phải nghỉ bảo trì 2 phút rồi mới chạy phút vận hành thứ 5. "
                    "Tổng thời gian thực tế là 5 + 2 = 7 phút và số hộp đóng được là 25."
                ),
            },
            {
                "input": "4 6 3 5 30",
                "explanation": (
                    "Hai dây chuyền đạt tổng năng suất 4 + 6 = 10 hộp mỗi phút nên chỉ cần đúng 3 phút vận hành là đóng vừa tròn 30 hộp. "
                    "Vì đơn hàng hoàn thành ngay khi kết thúc phút thứ 3 của chu kỳ đầu nên không phải tính 5 phút nghỉ phía sau. "
                    "Do đó tổng thời gian là 3 phút và tổng số hộp đã đóng là 30."
                ),
            },
        ],
        "solution": (
            "a, b, c, d, n = map(int, input().split())\n"
            "nang_suat = a + b\n"
            "phut_chay = (n + nang_suat - 1) // nang_suat\n"
            "so_lan_nghi = (phut_chay - 1) // c\n"
            "tong_phut = phut_chay + so_lan_nghi * d\n"
            "tong_hop = phut_chay * nang_suat\n"
            "print(tong_phut)\n"
            "print(tong_hop)"
        ),
        "starterCode": (
            "a, b, c, d, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 2 4 2 21", 1),
            ("4 6 3 5 30", 1),
            ("5 5 10 100 1", 1),
            ("2 3 1 4 16", 1),
            ("10 15 5 3 250", 2),
            ("7 8 4 6 100000", 2),
            ("1 1 1 1 1000000000", 2),
            ("100 250 60 15 1000000000000", 2),
            ("1000000 1000000 1 1000000 100000000000000", 2),
            ("12345 67890 123 456 99999999999999", 2),
        ],
    },
]
