# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 4 - Phần 3 (4C): 25 bài gốc (MP018..MP023, LH017..LH023, TU017..TU022, TT018..TT023).
"""

PROBLEMS = [
    # 1. MP018
    {
        "id": "MP018",
        "title": "Hành trình xúc xắc trên bảng số",
        "filename": "XUCXAC.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ bảy, nhóm bạn lớp Năm Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê trải bảng cờ giấy trên sân chơi. "
            "Các ô được đánh số liên tiếp từ một đến hết và quân cờ gỗ xuất phát ngay tại ô đầu tiên. "
            "Mỗi khi gieo xúc xắc, quân cờ tiến thẳng về phía trước theo số chấm vừa hiện ra. "
            "Nếu bước đi vượt khỏi ô cuối bảng, người chơi giữ nguyên quân tại vị trí cũ để chờ lượt sau. "
            "Cả nhóm muốn biết vị trí cuối cùng và số lượt quân cờ bị đứng yên."
        ),
        "requirement": (
            "Trên bảng gồm M ô được đánh số từ 1 đến M, quân cờ bắt đầu tại ô số 1. "
            "Cho N lượt gieo xúc xắc với kết quả lần lượt là d_1, d_2, ..., d_N. "
            "Ở mỗi lượt, nếu vị trí hiện tại cộng thêm d_i không vượt quá M thì quân cờ tiến tới ô mới; ngược lại quân cờ đứng nguyên tại chỗ. "
            "Hãy tìm vị trí ô cuối cùng của quân cờ và số lượt bị đứng nguyên do vượt quá M."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương M và N cách nhau bởi một dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương d_1, d_2, ..., d_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên không âm cách nhau bởi một dấu cách: vị trí ô cuối cùng và số lượt bị đứng nguyên."
        ),
        "constraints": "2 <= M <= 10^5; 1 <= N <= 10^4; 1 <= d_i <= 6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M <= 100; 1 <= N <= 50.",
            "Subtest 2 (60%): 2 <= M <= 10^5; 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "10 5\n4 3 5 2 3",
                "explanation": (
                    "Quân cờ xuất phát ở ô 1, tiến thêm 4 bước lên ô 5 rồi thêm 3 bước lên ô 8. "
                    "Ở lượt ba gieo được 5 sẽ tới ô 13 vượt quá 10 nên quân cờ đứng yên tại ô 8 và ghi nhận 1 lượt đứng nguyên. "
                    "Lượt bốn thêm 2 bước đưa quân cờ vừa khít ô 10, còn lượt năm gieo được 3 lại vượt quá 10 nên đứng yên lần thứ hai. "
                    "Chung cuộc quân cờ dừng tại ô 10 với tổng cộng 2 lượt bị đứng nguyên."
                ),
            },
            {
                "input": "12 4\n6 4 3 1",
                "explanation": (
                    "Từ ô 1, hai lượt đầu tiên đưa quân cờ lần lượt qua ô 7 rồi tới ô 11. "
                    "Ở lượt thứ ba gieo ra 3 sẽ vượt quá ô 12 nên quân cờ phải đứng lại tại ô 11, tính là 1 lượt bị chặn. "
                    "Đến lượt cuối cùng gieo được 1, quân cờ nhích thêm một bước vừa chạm đích ô 12. "
                    "Sau bốn lượt, quân cờ nằm ở ô 12 và chỉ có đúng 1 lượt đứng nguyên."
                ),
            },
        ],
        "solution": (
            "m, n = map(int, input().split())\n"
            "buoc = list(map(int, input().split()))\n"
            "vi_tri = 1\n"
            "dung_yen = 0\n"
            "for d in buoc:\n"
            "    if vi_tri + d <= m:\n"
            "        vi_tri = vi_tri + d\n"
            "    else:\n"
            "        dung_yen = dung_yen + 1\n"
            "print(vi_tri, dung_yen)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "buoc = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 5\n4 3 5 2 3", 1),
            ("12 4\n6 4 3 1", 1),
            ("2 3\n2 1 1", 1),
            ("20 6\n1 2 3 4 5 6", 1),
            ("15 8\n6 6 6 2 1 3 1 5", 2),
            ("5 10\n5 5 5 5 5 5 5 5 5 5", 2),
            ("50 12\n6 5 6 4 6 5 6 6 4 3 2 1", 2),
            ("30 15\n3 4 5 6 2 1 6 5 4 3 2 1 6 5 4", 2),
            ("100000 10\n6 6 6 6 6 6 6 6 6 6", 2),
            ("25 14\n6 6 6 6 6 1 2 3 4 5 6 2 1 1", 2),
        ],
    },
    # 2. MP019
    {
        "id": "MP019",
        "title": "Bể cá bảy màu góc lớp",
        "filename": "NUOICA.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu học kỳ mới, các bạn lớp Bốn Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê chăm sóc một bể cá bảy màu đặt cạnh cửa sổ. "
            "Nhờ thay nước sạch và cho ăn đúng giờ, đàn cá sinh sôi rất đều vào mỗi dịp cuối tuần. "
            "Hết mỗi tuần, bể đón thêm đúng một nửa số cá hiện có, tính tròn phần nguyên. "
            "Sau đó lớp tặng bớt một lượng cá cố định cho các lớp bạn cùng nuôi. "
            "Bạn lớp trưởng muốn dự tính đàn cá còn bao nhiêu con sau nhiều tuần chăm sóc."
        ),
        "requirement": (
            "Ban đầu bể có A con cá. Cuối mỗi tuần, số cá trong bể tăng thêm đúng bằng phần nguyên một nửa số cá đang có (tức cộng thêm s // 2), "
            "sau đó lớp tặng đi đúng B con cá cho lớp bạn. "
            "Dữ liệu luôn đảm bảo số cá còn lại sau mỗi tuần là số nguyên dương. "
            "Hãy tính số con cá có trong bể sau đúng K tuần."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương A, B và K cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số con cá trong bể sau K tuần."
        ),
        "constraints": "2 <= A <= 10^4; 1 <= B <= 10^4; 1 <= K <= 50; luôn đảm bảo sau mỗi tuần số cá lớn hơn 0.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A <= 100; 1 <= K <= 10.",
            "Subtest 2 (60%): 2 <= A <= 10^4; 1 <= K <= 50.",
        ],
        "examples": [
            {
                "input": "10 3 2",
                "explanation": (
                    "Cuối tuần đầu tiên, từ 10 con cá tăng thêm một nửa là 5 con thành 15 con, sau khi tặng 3 con thì còn 12 con. "
                    "Sang cuối tuần thứ hai, 12 con cá tăng thêm 6 con thành 18 con, rồi tặng đi 3 con nên bể còn lại 15 con cá."
                ),
            },
            {
                "input": "7 2 3",
                "explanation": (
                    "Kết thúc tuần một, 7 con tăng thêm 3 con (phần nguyên của 7 chia 2) thành 10 con, tặng 2 con còn 8 con. "
                    "Tuần hai, 8 con tăng thêm 4 con thành 12 con, tặng 2 con còn 10 con. "
                    "Tuần ba, 10 con tăng thêm 5 con thành 15 con, tặng 2 con nên cuối cùng còn 13 con cá."
                ),
            },
        ],
        "solution": (
            "a, b, k = map(int, input().split())\n"
            "so_ca = a\n"
            "for tuan in range(k):\n"
            "    so_ca = so_ca + so_ca // 2 - b\n"
            "print(so_ca)"
        ),
        "starterCode": (
            "a, b, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 3 2", 1),
            ("7 2 3", 1),
            ("4 2 1", 1),
            ("20 5 5", 1),
            ("6 3 10", 2),
            ("15 4 15", 2),
            ("100 20 20", 2),
            ("50 10 30", 2),
            ("12 5 40", 2),
            ("1000 300 50", 2),
        ],
    },
    # 3. MP020
    {
        "id": "MP020",
        "title": "Công tắc đèn dọc hành lang",
        "filename": "DENHANHLANG.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Dọc hành lang tầng hai Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê lắp một hàng bóng đèn tiết kiệm điện đánh số thứ tự rõ ràng. "
            "Đầu giờ sáng khi mở cửa trường, toàn bộ dãy bóng đều đang tắt. "
            "Chú bảo vệ kiểm tra mạch điện theo từng lượt bấm rất quy củ. "
            "Ở mỗi lượt, chú đảo công tắc mọi bóng có số thứ tự chia hết cho số lượt đó, làm bóng tắt bật sáng và bóng sáng chuyển tắt. "
            "Các em hãy thống kê tình trạng dãy đèn sau khi chú hoàn tất việc kiểm tra."
        ),
        "requirement": (
            "Có N bóng đèn đánh số từ 1 đến N ban đầu đều ở trạng thái TẮT. "
            "Thực hiện K lượt bấm công tắc đánh số từ 1 đến K: ở lượt thứ i, đảo trạng thái của mọi bóng đèn có số thứ tự chia hết cho i. "
            "Hãy cho biết sau K lượt có bao nhiêu bóng đèn đang SÁNG và số thứ tự lớn nhất trong các bóng đang SÁNG."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương N và K cách nhau bởi một dấu cách."
        ),
        "outputDesc": (
            "Gồm hai dòng: dòng đầu tiên ghi số lượng bóng đèn đang SÁNG; dòng thứ hai ghi số thứ tự lớn nhất của bóng đèn đang SÁNG."
        ),
        "constraints": "1 <= N <= 1000; 1 <= K <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, K <= 50.",
            "Subtest 2 (60%): 1 <= N, K <= 1000.",
        ],
        "examples": [
            {
                "input": "6 3",
                "explanation": (
                    "Sau lượt 1 cả 6 bóng cùng sáng; lượt 2 làm tắt các bóng 2, 4, 6 nên còn bóng 1, 3, 5 sáng. "
                    "Sang lượt 3, bóng 3 chuyển sang tắt còn bóng 6 bật sáng trở lại. "
                    "Kết thúc ba lượt, các bóng sáng gồm 1, 5, 6 nên có tổng cộng 3 bóng sáng và bóng sáng số lớn nhất là 6."
                ),
            },
            {
                "input": "10 10",
                "explanation": (
                    "Khi thực hiện đủ 10 lượt trên 10 bóng đèn, chỉ những bóng có số lần bị bấm lẻ mới còn sáng ở cuối cùng. "
                    "Trong phạm vi từ 1 đến 10, đúng 3 bóng mang số 1, 4 và 9 vẫn sáng sau lượt cuối. "
                    "Vì vậy số bóng đang sáng là 3 và bóng sáng có thứ tự lớn nhất mang số 9."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "den = [0] * (n + 1)\n"
            "gioi_han = k\n"
            "if gioi_han > n:\n"
            "    gioi_han = n\n"
            "for i in range(1, gioi_han + 1):\n"
            "    for j in range(i, n + 1, i):\n"
            "        den[j] = 1 - den[j]\n"
            "dem = 0\n"
            "lon_nhat = 0\n"
            "for idx in range(1, n + 1):\n"
            "    if den[idx] == 1:\n"
            "        dem = dem + 1\n"
            "        lon_nhat = idx\n"
            "print(dem)\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 3", 1),
            ("10 10", 1),
            ("1 1", 1),
            ("25 12", 1),
            ("100 100", 2),
            ("120 1", 2),
            ("250 15", 2),
            ("500 800", 2),
            ("999 45", 2),
            ("1000 1000", 2),
        ],
    },
    # 4. MP021
    {
        "id": "MP021",
        "title": "Trọng tài bàn cờ caro nhỏ",
        "filename": "CAROMINI.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Giờ nghỉ trưa tại câu lạc bộ Tin học Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, hai bạn nhỏ thi đấu cờ caro trên tấm bảng vuông chỉ gồm chín ô. "
            "Một bạn đi quân X, bạn còn lại đi quân O, còn ô trống được đánh dấu bằng dấu chấm. "
            "Hễ ai xếp được ba quân giống nhau liền thành một hàng ngang, cột dọc hoặc đường chéo sẽ thắng ngay. "
            "Các bạn muốn viết chương trình quan sát bàn cờ hiện tại và thông báo kết quả phân định thắng thua."
        ),
        "requirement": (
            "Cho trạng thái một bàn cờ caro kích thước 3x3 gồm ba dòng, mỗi dòng gồm ba ký tự thuộc tập {'X', 'O', '.'}. "
            "Một người chơi thắng nếu có ít nhất một hàng ngang, một cột dọc hoặc một trong hai đường chéo chính chứa đủ ba ký tự của mình. "
            "Dữ liệu luôn đảm bảo không có trường hợp cả hai người cùng thắng một lúc. "
            "Hãy in X THANG nếu X thắng, O THANG nếu O thắng, hoặc CHUA AI THANG nếu chưa có bên nào thắng."
        ),
        "inputDesc": (
            "Gồm 3 dòng, mỗi dòng là một xâu có đúng 3 ký tự thuộc tập {'X', 'O', '.'} mô tả từng hàng của bàn cờ."
        ),
        "outputDesc": (
            "Một dòng duy nhất ghi X THANG, O THANG hoặc CHUA AI THANG."
        ),
        "constraints": "Bàn cờ luôn có đúng 3 dòng, mỗi dòng đúng 3 ký tự trong {'X', 'O', '.'}; tối đa một bên đạt 3 ô thẳng hàng.",
        "subtests": [
            "Subtest 1 (40%): Bàn cờ có nhiều ô trống hoặc thắng theo hàng ngang, cột dọc.",
            "Subtest 2 (60%): Đầy đủ mọi trường hợp hàng ngang, cột dọc, hai đường chéo và chưa ai thắng.",
        ],
        "examples": [
            {
                "input": "XOX\n.XO\nO.X",
                "explanation": (
                    "Quan sát đường chéo chính từ góc trên bên trái xuống góc dưới bên phải gồm ba ô (1,1), (2,2) và (3,3). "
                    "Cả ba ô này đều chứa ký tự X liên tiếp nhau. "
                    "Do đó người chơi X giành chiến thắng và kết quả là X THANG."
                ),
            },
            {
                "input": "XO.\nXO.\nOX.",
                "explanation": (
                    "Cả ba hàng ngang và ba cột dọc đều không có dòng hay cột nào chứa ba ký tự giống hệt nhau. "
                    "Hai đường chéo cũng đều chứa lẫn lộn ký tự khác nhau hoặc ô trống. "
                    "Vì chưa bên nào tạo được đường ba quân thẳng hàng nên kết quả là CHUA AI THANG."
                ),
            },
        ],
        "solution": (
            "bang = []\n"
            "for i in range(3):\n"
            "    bang.append(input().strip())\n"
            "nguoi_thang = ''\n"
            "for r in range(3):\n"
            "    if bang[r][0] != '.' and bang[r][0] == bang[r][1] and bang[r][1] == bang[r][2]:\n"
            "        nguoi_thang = bang[r][0]\n"
            "for c in range(3):\n"
            "    if bang[0][c] != '.' and bang[0][c] == bang[1][c] and bang[1][c] == bang[2][c]:\n"
            "        nguoi_thang = bang[0][c]\n"
            "if bang[0][0] != '.' and bang[0][0] == bang[1][1] and bang[1][1] == bang[2][2]:\n"
            "    nguoi_thang = bang[0][0]\n"
            "if bang[0][2] != '.' and bang[0][2] == bang[1][1] and bang[1][1] == bang[2][0]:\n"
            "    nguoi_thang = bang[0][2]\n"
            "if nguoi_thang == 'X':\n"
            "    print('X THANG')\n"
            "elif nguoi_thang == 'O':\n"
            "    print('O THANG')\n"
            "else:\n"
            "    print('CHUA AI THANG')"
        ),
        "starterCode": (
            "bang = []\n"
            "for i in range(3):\n"
            "    bang.append(input().strip())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("XOX\n.XO\nO.X", 1),
            ("XO.\nXO.\nOX.", 1),
            ("XXX\nOO.\n...", 1),
            ("O..\nOX.\nO.X", 1),
            ("..O\n.OX\nOXX", 2),
            ("...\n...\n...", 2),
            ("XOX\nXOO\nOXO", 2),
            (".X.\n.X.\nOXO", 2),
            ("XXO\nOOX\nOOO", 2),
            ("XOX\nOXO\nOXO", 2),
        ],
    },
    # 5. MP022
    {
        "id": "MP022",
        "title": "Gian hàng bán táo cuối mùa",
        "filename": "BANTAO.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dịp hội chợ nông sản sạch bên bờ đông sông Hàn phường Sơn Trà, gia đình bạn Minh mang theo một kho táo chín đỏ rất lớn để bán suốt nhiều ngày. "
            "Khách mua đều đặn khiến mỗi ngày lượng táo bán ra luôn chiếm đúng một nửa số táo đang có trong kho. "
            "Những hôm số táo là số lẻ, bác chủ hàng bán trội thêm một quả cho tròn phần nửa trên. "
            "Minh thắc mắc với lượng táo ban đầu khổng lồ như vậy thì cần chính xác bao nhiêu ngày mới bán hết sạch."
        ),
        "requirement": (
            "Ban đầu cửa hàng có N quả táo. Mỗi ngày cửa hàng bán đi đúng (x + 1) // 2 quả táo, trong đó x là số táo đang có vào đầu ngày hôm đó. "
            "Hãy tính tổng số ngày cần thiết để bán hết toàn bộ N quả táo (khi số táo còn lại bằng 0)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương N là số quả táo ban đầu."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số ngày để bán hết sạch táo."
        ),
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Ngày đầu tiên có 5 quả nên bán (5 + 1) // 2 = 3 quả, kho còn lại 2 quả. "
                    "Ngày thứ hai bán 1 quả nên còn lại 1 quả, và sang ngày thứ ba bán nốt 1 quả cuối cùng. "
                    "Tổng cộng cửa hàng cần đúng 3 ngày để bán hết sạch táo."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Ngày một bán 5 quả còn 5 quả, ngày hai bán 3 quả còn 2 quả. "
                    "Tiếp theo ngày ba bán 1 quả còn 1 quả và ngày bốn bán hết 1 quả còn lại. "
                    "Như vậy toàn bộ 10 quả táo được bán hết sau đúng 4 ngày."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "ngay = 0\n"
            "con_lai = n\n"
            "while con_lai > 0:\n"
            "    ban = (con_lai + 1) // 2\n"
            "    con_lai = con_lai - ban\n"
            "    ngay = ngay + 1\n"
            "print(ngay)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5", 1),
            ("10", 1),
            ("1", 1),
            ("1024", 1),
            ("1023", 2),
            ("1000000", 2),
            ("1000000000", 2),
            ("1099511627775", 2),
            ("1099511627776", 2),
            ("1000000000000000", 2),
        ],
    },
    # 6. MP023
    {
        "id": "MP023",
        "title": "Hai robot tiến về phía nhau",
        "filename": "HAIROBOT.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Tại phòng thực hành Robotics Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, thầy giáo cho hai chú robot chạy ngược chiều nhau trên đường ray thẳng có vạch tọa độ. "
            "Robot A đứng ở vị trí nhỏ hơn và mỗi nhịp tiến đều về phía bên phải một quãng cố định. "
            "Cùng lúc đó, robot B xuất phát ở vị trí lớn hơn và mỗi nhịp lùi đều về phía bên trái theo bước nhảy riêng. "
            "Thầy yêu cầu xác định lượt đầu tiên hai robot gặp hoặc vượt nhau cùng khoảng cách ngay sau lượt đó."
        ),
        "requirement": (
            "Trên trục số, robot A xuất phát tại tọa độ X1 và mỗi lượt tăng tọa độ thêm D1; robot B xuất phát tại tọa độ X2 (X2 > X1) và mỗi lượt giảm tọa độ đi D2. "
            "Hai robot di chuyển đồng thời ở từng lượt 1, 2, 3, ... "
            "Hãy tìm số thứ tự lượt đầu tiên mà tọa độ robot A lớn hơn hoặc bằng tọa độ robot B, và khoảng cách tuyệt đối giữa hai robot ngay sau lượt đó."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương X1, X2, D1, D2 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên không âm cách nhau bởi dấu cách: lượt đầu tiên hai robot gặp hoặc vượt qua nhau và khoảng cách giữa chúng ngay sau lượt đó."
        ),
        "constraints": "1 <= X1 < X2 <= 10^12; 1 <= D1, D2 <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= X1 < X2 <= 10^5; 1 <= D1, D2 <= 10^4.",
            "Subtest 2 (60%): 1 <= X1 < X2 <= 10^12; 1 <= D1, D2 <= 10^9.",
        ],
        "examples": [
            {
                "input": "2 15 3 2",
                "explanation": (
                    "Sau lượt 1 và lượt 2, hai robot lần lượt ở cặp vị trí (5, 13) và (8, 11) nên chưa gặp nhau. "
                    "Đến lượt 3, robot A tiến tới 11 còn robot B lùi về 9, lúc này A đã vượt qua B. "
                    "Khoảng cách giữa hai robot sau lượt 3 là 11 trừ 9 bằng 2, nên kết quả là 3 và 2."
                ),
            },
            {
                "input": "10 30 6 4",
                "explanation": (
                    "Khoảng cách ban đầu giữa hai robot là 20 đơn vị và mỗi lượt khoảng cách đó thu hẹp đúng 10 đơn vị. "
                    "Sau đúng 2 lượt, robot A tiến đến vạch 22 còn robot B lùi về đúng vạch 22 nên hai robot gặp nhau tại một điểm. "
                    "Lượt gặp nhau là 2 và khoảng cách giữa hai robot lúc đó bằng 0."
                ),
            },
        ],
        "solution": (
            "x1, x2, d1, d2 = map(int, input().split())\n"
            "khoang = x2 - x1\n"
            "tong_buoc = d1 + d2\n"
            "luot = (khoang + tong_buoc - 1) // tong_buoc\n"
            "vt_a = x1 + luot * d1\n"
            "vt_b = x2 - luot * d2\n"
            "lech = vt_a - vt_b\n"
            "print(luot, lech)"
        ),
        "starterCode": (
            "x1, x2, d1, d2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 15 3 2", 1),
            ("10 30 6 4", 1),
            ("1 2 5 5", 1),
            ("100 500 7 9", 1),
            ("1 1000000000000 1 1", 2),
            ("500 1000000000000 123456 654321", 2),
            ("1000000000 999999999999 1000000000 999999999", 2),
            ("12345 123456789012 98765 43210", 2),
            ("7 100000000007 3 7", 2),
            ("999999999990 1000000000000 1000000000 1000000000", 2),
        ],
    },
    # 7. LH017
    {
        "id": "LH017",
        "title": "Đặt khung ảnh vào hộp quà",
        "filename": "DATLOT.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho ngày Nhà giáo Việt Nam, lớp Năm Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê chọn một khung ảnh kỷ niệm thật đẹp tặng cô chủ nhiệm. "
            "Ghé tiệm gói quà trên đường Phan Châu Trinh, các bạn thấy một chiếc hộp chữ nhật cứng cáp rất ưng ý. "
            "Các bạn muốn đặt khung ảnh nằm phẳng lọt vào đáy hộp và có thể xoay ngang chín mươi độ cho vừa chiều hộp. "
            "Trước khi mua, lớp cần kiểm tra xem khung ảnh có đặt vừa khít vào đáy hộp hay không."
        ),
        "requirement": (
            "Cho kích thước hai cạnh của khung ảnh hình chữ nhật là A, B và kích thước đáy hộp hình chữ nhật là C, D. "
            "Khung ảnh được phép xoay 90 độ sao cho hai cạnh song song với hai cạnh đáy hộp (cạnh khung có thể bằng đúng cạnh hộp). "
            "Hãy kiểm tra xem khung ảnh có đặt lọt vào trong đáy hộp hay không; nếu được in YES, ngược lại in NO."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương A, B, C, D cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất ghi YES nếu đặt lọt được, ngược lại ghi NO."
        ),
        "constraints": "1 <= A, B, C, D <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C, D <= 100.",
            "Subtest 2 (60%): 1 <= A, B, C, D <= 10^6.",
        ],
        "examples": [
            {
                "input": "20 12 15 25",
                "explanation": (
                    "Nếu giữ nguyên hướng thì cạnh 20 lớn hơn cạnh 15 của hộp nên không đặt vừa. "
                    "Tuy nhiên khi xoay khung ảnh 90 độ, cạnh 12 nhỏ hơn 15 và cạnh 20 nhỏ hơn 25 nên lọt hẳn vào trong đáy hộp. "
                    "Vì vậy khung ảnh đặt vừa hộp và kết quả là YES."
                ),
            },
            {
                "input": "18 14 20 12",
                "explanation": (
                    "Cạnh nhỏ nhất của khung ảnh là 14, trong khi cạnh nhỏ nhất của đáy hộp chỉ dài 12. "
                    "Dù xoay khung ảnh theo chiều nào cũng luôn có một cạnh vượt quá chiều rộng 12 của hộp. "
                    "Do đó không thể đặt lọt khung ảnh và kết quả là NO."
                ),
            },
        ],
        "solution": (
            "a, b, c, d = map(int, input().split())\n"
            "min_ab = a\n"
            "max_ab = b\n"
            "if a > b:\n"
            "    min_ab = b\n"
            "    max_ab = a\n"
            "min_cd = c\n"
            "max_cd = d\n"
            "if c > d:\n"
            "    min_cd = d\n"
            "    max_cd = c\n"
            "if min_ab <= min_cd and max_ab <= max_cd:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "a, b, c, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("20 12 15 25", 1),
            ("18 14 20 12", 1),
            ("10 10 10 10", 1),
            ("5 12 12 5", 1),
            ("1000000 500000 500000 1000000", 2),
            ("1000000 500001 500000 1000000", 2),
            ("1 999999 1000000 1", 2),
            ("450000 450000 449999 900000", 2),
            ("300000 700000 800000 300000", 2),
            ("999999 999999 999998 999999", 2),
        ],
    },
    # 8. LH018
    {
        "id": "LH018",
        "title": "Dán giấy màu và tính thể tích hộp gỗ",
        "filename": "HINHHOP.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong tiết Kỹ thuật tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, mỗi tổ học sinh lắp ghép một chiếc hộp gỗ hình hộp chữ nhật đựng phấn màu. "
            "Sau khi ghép kín sáu mặt, các bạn định mua giấy hoa văn dán phủ toàn bộ mặt ngoài cho hộp thật rực rỡ. "
            "Cô giáo cũng dặn cả tổ tính thêm sức chứa bên trong để chọn đúng số hộp phấn bỏ vừa. "
            "Em hãy giúp tổ tính nhanh diện tích giấy cần dán và thể tích chiếc hộp gỗ này."
        ),
        "requirement": (
            "Cho hình hộp chữ nhật có ba kích thước nguyên dương là chiều dài A, chiều rộng B và chiều cao C (cùng đơn vị đo). "
            "Hãy tính diện tích toàn phần (tổng diện tích cả 6 mặt ngoài) và thể tích của hình hộp chữ nhật đó."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên dương cách nhau bởi một dấu cách lần lượt là diện tích toàn phần và thể tích của hình hộp chữ nhật."
        ),
        "constraints": "1 <= A, B, C <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 50.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 4 5",
                "explanation": (
                    "Ba cặp mặt đối diện có diện tích lần lượt là 3 x 4 = 12, 4 x 5 = 20 và 5 x 3 = 15, nên diện tích toàn phần bằng 2 x (12 + 20 + 15) = 94. "
                    "Thể tích của hình hộp chữ nhật bằng 3 x 4 x 5 = 60. "
                    "Do đó chương trình in ra hai số 94 và 60."
                ),
            },
            {
                "input": "2 2 10",
                "explanation": (
                    "Diện tích toàn phần của chiếc hộp bằng 2 x (2 x 2 + 2 x 10 + 10 x 2) = 2 x 44 = 88. "
                    "Thể tích bên trong của hộp bằng 2 x 2 x 10 = 40. "
                    "Kết quả thu được lần lượt là 88 và 40."
                ),
            },
        ],
        "solution": (
            "a, b, c = map(int, input().split())\n"
            "dien_tich = 2 * (a * b + b * c + c * a)\n"
            "the_tich = a * b * c\n"
            "print(dien_tich, the_tich)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4 5", 1),
            ("2 2 10", 1),
            ("1 1 1", 1),
            ("20 15 10", 1),
            ("100 200 300", 2),
            ("1000 1000 1000", 2),
            ("1 10000 10000", 2),
            ("2500 4000 6000", 2),
            ("9999 9998 9997", 2),
            ("10000 10000 10000", 2),
        ],
    },
    # 9. LH019
    {
        "id": "LH019",
        "title": "Hàng rào bao quanh vườn cây xanh",
        "filename": "CHUVICAY.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Khu vườn sinh thái sau dãy lớp học Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê được chia thành lưới các ô đất vuông cạnh một mét. "
            "Trên bản đồ của thầy phụ trách, ô đã trồng cây xanh đánh số một, còn ô đất trống đánh số không. "
            "Để bảo vệ cây non khỏi bóng đá bay vào, trường dự định căng dây rào dọc toàn bộ các cạnh tiếp giáp giữa vùng cây xanh với đất trống hoặc mép ngoài vườn. "
            "Em hãy tính tổng chiều dài dây rào bao quanh vùng cây xanh."
        ),
        "requirement": (
            "Cho lưới chữ nhật kích thước M hàng, N cột gồm các ô có giá trị 0 (đất trống) hoặc 1 (cây xanh). "
            "Mỗi ô cây xanh là một hình vuông cạnh 1; các cạnh chung giữa hai ô cây xanh kề nhau (trên, dưới, trái, phải) không cần rào, "
            "còn mọi cạnh tiếp giáp với ô 0 hoặc nằm trên biên ngoài của lưới đều cần căng dây rào độ dài 1. "
            "Hãy tính tổng chu vi (tổng số đoạn rào độ dài 1) của toàn bộ các ô cây xanh trên lưới."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng chứa N số nguyên (0 hoặc 1) cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng chu vi của vùng cây xanh."
        ),
        "constraints": "1 <= M, N <= 100; mỗi ô chỉ nhận giá trị 0 hoặc 1.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 10.",
            "Subtest 2 (60%): 1 <= M, N <= 100.",
        ],
        "examples": [
            {
                "input": "2 3\n1 1 0\n0 1 0",
                "explanation": (
                    "Lưới có 3 ô cây xanh ở vị trí (1,1), (1,2) và (2,2), ban đầu mỗi ô góp 4 cạnh nên tổng cộng là 12 cạnh. "
                    "Có 2 cặp ô cây xanh kề cạnh nhau là (1,1)-(1,2) và (1,2)-(2,2), mỗi cặp bớt đi 2 cạnh chung nên bớt tổng cộng 4 cạnh. "
                    "Vậy tổng chu vi vùng cây xanh cần rào bằng 12 trừ 4 bằng 8."
                ),
            },
            {
                "input": "3 3\n1 0 1\n0 1 0\n1 0 1",
                "explanation": (
                    "Bản đồ có 5 ô cây xanh nằm so le nhau kiểu bàn cờ nên không có bất kỳ hai ô cây xanh nào kề cạnh chung. "
                    "Mỗi ô cây xanh giữ nguyên cả 4 cạnh ngoài cần rào chắn. "
                    "Tổng chu vi thu được bằng 5 x 4 = 20."
                ),
            },
        ],
        "solution": (
            "m, n = map(int, input().split())\n"
            "luoi = []\n"
            "for i in range(m):\n"
            "    hang = list(map(int, input().split()))\n"
            "    luoi.append(hang)\n"
            "chu_vi = 0\n"
            "for r in range(m):\n"
            "    for c in range(n):\n"
            "        if luoi[r][c] == 1:\n"
            "            chu_vi = chu_vi + 4\n"
            "            if r > 0 and luoi[r - 1][c] == 1:\n"
            "                chu_vi = chu_vi - 2\n"
            "            if c > 0 and luoi[r][c - 1] == 1:\n"
            "                chu_vi = chu_vi - 2\n"
            "print(chu_vi)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "luoi = []\n"
            "for i in range(m):\n"
            "    luoi.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 3\n1 1 0\n0 1 0", 1),
            ("3 3\n1 0 1\n0 1 0\n1 0 1", 1),
            ("1 1\n1", 1),
            ("2 2\n1 1\n1 1", 1),
            ("3 4\n0 0 0 0\n0 0 0 0\n0 0 0 0", 2),
            ("4 4\n1 1 1 1\n1 0 0 1\n1 0 0 1\n1 1 1 1", 2),
            ("1 6\n1 1 0 1 1 1", 2),
            ("5 1\n1\n1\n0\n1\n1", 2),
            ("4 5\n1 1 0 1 0\n1 1 0 1 1\n0 0 1 0 1\n1 0 1 1 1", 2),
            ("5 5\n1 1 1 1 1\n1 1 1 1 1\n1 1 0 1 1\n1 1 1 1 1\n1 1 1 1 1", 2),
        ],
    },
    # 10. LH020
    {
        "id": "LH020",
        "title": "Ngôi nhà gần trường và xa trường nhất",
        "filename": "GANXATRUONG.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Khu đô thị mới ở phường Ngũ Hành Sơn có các tuyến đường ngang dọc giao vuông góc hệt như một bàn cờ lớn. "
            "Trường Tiểu học Huỳnh Ngọc Huệ đặt tại một nút giao trung tâm, còn nhà học sinh trong lớp nằm rải rác ở nhiều nút giao quanh khu phố. "
            "Khi đạp xe đi học, các bạn luôn phải đi men theo các đoạn phố ngang và dọc chứ không thể đi cắt chéo. "
            "Cô chủ nhiệm muốn biết quãng đường ngắn nhất và dài nhất từ trường tới nhà các bạn."
        ),
        "requirement": (
            "Trên lưới tọa độ nguyên, trường học đặt tại điểm (xs, ys) và có N ngôi nhà đặt tại các tọa độ (x_i, y_i). "
            "Khoảng cách di chuyển dọc theo các đường phố ngang dọc (khoảng cách Manhattan) từ trường tới ngôi nhà thứ i là |x_i - xs| + |y_i - ys|. "
            "Hãy tìm khoảng cách của ngôi nhà gần trường nhất và khoảng cách của ngôi nhà xa trường nhất."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số nguyên không âm N, xs, ys cách nhau bởi dấu cách. "
            "N dòng tiếp theo, mỗi dòng chứa hai số nguyên không âm x_i và y_i cách nhau bởi dấu cách là tọa độ ngôi nhà thứ i."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên không âm cách nhau bởi một dấu cách: khoảng cách của ngôi nhà gần trường nhất và xa trường nhất."
        ),
        "constraints": "1 <= N <= 500; 0 <= xs, ys, x_i, y_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; 0 <= xs, ys, x_i, y_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 500; 0 <= xs, ys, x_i, y_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "3 2 3\n2 6\n5 4\n0 0",
                "explanation": (
                    "Khoảng cách Manhattan từ trường (2, 3) tới ba ngôi nhà lần lượt là |2-2|+|6-3| = 3, |5-2|+|4-3| = 4 và |0-2|+|0-3| = 5. "
                    "Ngôi nhà gần trường nhất cách 3 đơn vị, còn ngôi nhà xa trường nhất cách 5 đơn vị. "
                    "Do đó hai số cần tìm là 3 và 5."
                ),
            },
            {
                "input": "4 10 10\n10 12\n15 10\n4 7\n10 10",
                "explanation": (
                    "Khoảng cách từ trường (10, 10) đến bốn ngôi nhà lần lượt bằng 2, 5, 9 và 0. "
                    "Nhà gần nhất nằm ngay tại nút giao của trường với khoảng cách 0, còn nhà xa nhất ở tọa độ (4, 7) với khoảng cách 9. "
                    "Vì thế cặp kết quả thu được là 0 và 9."
                ),
            },
        ],
        "solution": (
            "n, xs, ys = map(int, input().split())\n"
            "gan_nhat = -1\n"
            "xa_nhat = -1\n"
            "for i in range(n):\n"
            "    x, y = map(int, input().split())\n"
            "    kc = abs(x - xs) + abs(y - ys)\n"
            "    if gan_nhat == -1 or kc < gan_nhat:\n"
            "        gan_nhat = kc\n"
            "    if xa_nhat == -1 or kc > xa_nhat:\n"
            "        xa_nhat = kc\n"
            "print(gan_nhat, xa_nhat)"
        ),
        "starterCode": (
            "n, xs, ys = map(int, input().split())\n"
            "for i in range(n):\n"
            "    x, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 2 3\n2 6\n5 4\n0 0", 1),
            ("4 10 10\n10 12\n15 10\n4 7\n10 10", 1),
            ("1 5 5\n8 9", 1),
            ("3 0 0\n1 2\n2 1\n3 0", 1),
            ("5 500 500\n0 0\n1000 1000\n500 501\n499 500\n1000 0", 2),
            ("4 100000 200000\n100000 200000\n100000 200000\n100000 200000\n100000 200000", 2),
            ("6 0 1000000\n1000000 0\n500000 500000\n1 999999\n1000000 1000000\n0 0\n250000 750000", 2),
            ("5 123456 654321\n200000 600000\n100000 700000\n123450 654320\n999999 1\n555555 555555", 2),
            ("7 500000 500000\n500010 500000\n499990 500000\n500000 500020\n500000 499970\n600000 600000\n400000 300000\n500001 500002", 2),
            ("8 999999 999999\n0 0\n999999 0\n0 999999\n999998 999999\n500000 500000\n123 456\n888888 777777\n999999 999998", 2),
        ],
    },
    # 11. LH021
    {
        "id": "LH021",
        "title": "Cắt giấy thủ công thành hình vuông",
        "filename": "CATVUONG.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Giờ Mỹ thuật tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, các bạn dùng tờ giấy màu hình chữ nhật cắt thành nhiều mảnh hình vuông làm đèn lồng trang trí. "
            "Theo hướng dẫn của cô giáo, mỗi lần cắt các bạn luôn cắt ra hình vuông lớn nhất có cạnh bằng đúng cạnh ngắn hơn của phần giấy hiện có. "
            "Phần chữ nhật còn dư tiếp tục được cắt theo quy tắc đó cho tới khi hết sạch giấy. "
            "Các bạn muốn biết từ tờ giấy ban đầu thu được tất cả bao nhiêu hình vuông."
        ),
        "requirement": (
            "Cho mảnh giấy hình chữ nhật có hai cạnh nguyên dương A và B. "
            "Lặp lại thao tác: nếu mảnh giấy vẫn còn diện tích dương, cắt bỏ một hình vuông có cạnh bằng cạnh nhỏ hơn của mảnh giấy hiện tại, rồi tiếp tục với phần chữ nhật còn dư cho đến khi hết hẳn giấy. "
            "Hãy đếm tổng số hình vuông cắt được từ mảnh giấy ban đầu."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương A và B cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số hình vuông cắt được."
        ),
        "constraints": "1 <= A, B <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 1000.",
            "Subtest 2 (60%): 1 <= A, B <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 4",
                "explanation": (
                    "Từ mảnh giấy 6x4, lần đầu cắt được 1 hình vuông cạnh 4 nên còn lại mảnh 4x2. "
                    "Với mảnh 4x2, các bạn cắt liên tiếp được 2 hình vuông cạnh 2 thì vừa hết sạch giấy. "
                    "Tổng số hình vuông cắt được là 1 + 2 = 3."
                ),
            },
            {
                "input": "11 3",
                "explanation": (
                    "Mảnh 11x3 cắt được 3 hình vuông cạnh 3 và còn dư mảnh 3x2. "
                    "Mảnh 3x2 cắt tiếp 1 hình vuông cạnh 2 còn mảnh 2x1, rồi cắt nốt 2 hình vuông cạnh 1 là hết. "
                    "Tổng cộng thu được 3 + 1 + 2 = 6 hình vuông."
                ),
            },
        ],
        "solution": (
            "a, b = map(int, input().split())\n"
            "tong_vuong = 0\n"
            "while b > 0:\n"
            "    so_cat = a // b\n"
            "    tong_vuong = tong_vuong + so_cat\n"
            "    du = a % b\n"
            "    a = b\n"
            "    b = du\n"
            "print(tong_vuong)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 4", 1),
            ("11 3", 1),
            ("5 5", 1),
            ("1 100", 1),
            ("1000000000 1", 2),
            ("1000000000 999999999", 2),
            ("144 89", 2),
            ("987654321 123456789", 2),
            ("500000000 250000000", 2),
            ("701408733 433494437", 2),
        ],
    },
    # 12. LH022
    {
        "id": "LH022",
        "title": "Khối lập phương sơn đỏ và cắt nhỏ",
        "filename": "SONLAPPHUONG.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Tại xưởng đồ chơi gỗ ở phường Thanh Khê, các bạn câu lạc bộ Toán quan sát một khối lập phương lớn được sơn đỏ kín cả sáu mặt ngoài. "
            "Khi sơn khô, bác thợ mộc cưa khối gỗ thành những khối lập phương đơn vị đều tăm tắp. "
            "Tách các khối nhỏ ra khay, có khối bị dính sơn nhiều mặt, có khối chỉ đỏ đúng một mặt, và nhiều khối bên trong vẫn còn nguyên màu gỗ mộc. "
            "Các bạn muốn tính nhanh hai nhóm khối đặc biệt này kể cả khi cạnh khối gỗ rất lớn."
        ),
        "requirement": (
            "Cho khối lập phương lớn kích thước N x N x N được sơn đỏ toàn bộ 6 mặt ngoài, sau đó cắt thành N x N x N khối lập phương đơn vị 1 x 1 x 1. "
            "Hãy tính hai giá trị: số khối đơn vị được sơn đúng 1 mặt và số khối đơn vị không bị sơn mặt nào."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương N là độ dài cạnh của khối lập phương lớn."
        ),
        "outputDesc": (
            "Gồm hai dòng: dòng đầu tiên ghi số khối đơn vị được sơn đúng 1 mặt; dòng thứ hai ghi số khối đơn vị không sơn mặt nào."
        ),
        "constraints": "2 <= N <= 10^7.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^7.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Với khối lập phương cạnh 3, trên mỗi mặt ngoài chỉ có đúng 1 ô trung tâm được sơn 1 mặt nên cả 6 mặt có 6 khối sơn 1 mặt. "
                    "Ở phần lõi bên trong chỉ có duy nhất 1 khối nằm chính giữa không chạm mặt ngoài nào. "
                    "Vì vậy hai dòng kết quả lần lượt là 6 và 1."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Trên mỗi mặt ngoài của khối cạnh 4 có vùng lõi 2 x 2 = 4 khối được sơn đúng 1 mặt, nên tổng cả 6 mặt là 6 x 4 = 24 khối. "
                    "Phần lõi không sơn bên trong là khối lập phương cạnh 2 nên gồm 2 x 2 x 2 = 8 khối. "
                    "Hai dòng kết quả tương ứng là 24 và 8."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "loi = n - 2\n"
            "mot_mat = 6 * loi * loi\n"
            "khong_mat = loi * loi * loi\n"
            "print(mot_mat)\n"
            "print(khong_mat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3", 1),
            ("4", 1),
            ("2", 1),
            ("50", 1),
            ("100", 2),
            ("1000", 2),
            ("12345", 2),
            ("500000", 2),
            ("9999999", 2),
            ("10000000", 2),
        ],
    },
    # 13. LH023
    {
        "id": "LH023",
        "title": "Đường chéo xuyên qua sân gạch vuông",
        "filename": "DUONGCHEO.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sân chơi thể chất hình chữ nhật của Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê được lát kín bằng các viên gạch vuông đều nhau xếp thẳng hàng. "
            "Chuẩn bị hội khỏe Phù Đổng, thầy thể dục căng một sợi dây thẳng nối góc trên bên trái sang góc dưới bên phải sân để phân khu trò chơi. "
            "Sợi dây đi vắt qua miền trong của nhiều viên gạch, đôi khi lại đi qua đúng giao điểm góc gạch. "
            "Các bạn nhỏ muốn đếm chính xác số viên gạch có phần miền trong bị sợi dây đi qua."
        ),
        "requirement": (
            "Cho bảng ô vuông kích thước M hàng và N cột (gồm M x N ô vuông đơn vị). "
            "Kẻ một đoạn thẳng nối góc trên bên trái với góc dưới bên phải của bảng. "
            "Một ô vuông được tính là bị đường chéo đi qua nếu đoạn thẳng đi qua phần miền trong của ô đó (chỉ chạm đúng một đỉnh góc thì không tính). "
            "Hãy tính tổng số ô vuông đơn vị mà đường chéo đi qua."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương M và N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số ô vuông đơn vị mà đường chéo đi qua miền trong."
        ),
        "constraints": "1 <= M, N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 1000.",
            "Subtest 2 (60%): 1 <= M, N <= 10^9.",
        ],
        "examples": [
            {
                "input": "2 3",
                "explanation": (
                    "Trên lưới 2x3, đường chéo nối hai góc đối diện không đi qua đỉnh lưới trung gian nào ở bên trong. "
                    "Đường chéo lần lượt cắt qua miền trong của 4 ô vuông đơn vị trên hành trình từ góc đầu đến góc cuối. "
                    "Số ô vuông bị đường chéo đi qua là 2 + 3 - 1 = 4."
                ),
            },
            {
                "input": "4 6",
                "explanation": (
                    "Bảng 4x6 có thể chia dọc chéo thành 2 khối nhỏ 2x3 giống hệt nhau vì ước chung lớn nhất của 4 và 6 là 2. "
                    "Trong mỗi khối 2x3 đường chéo đi qua 4 ô vuông, nên trên toàn bảng đường chéo đi qua đúng 8 ô vuông đơn vị. "
                    "Áp dụng công thức cũng cho 4 + 6 - 2 = 8."
                ),
            },
        ],
        "solution": (
            "m, n = map(int, input().split())\n"
            "x = m\n"
            "y = n\n"
            "while y != 0:\n"
            "    x, y = y, x % y\n"
            "ket_qua = m + n - x\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 3", 1),
            ("4 6", 1),
            ("1 1", 1),
            ("7 7", 1),
            ("1 1000000000", 2),
            ("1000000000 1000000000", 2),
            ("999999999 1000000000", 2),
            ("120000000 180000000", 2),
            ("345678912 654321088", 2),
            ("999999937 999999929", 2),
        ],
    },
    # 14. TU017
    {
        "id": "TU017",
        "title": "Chọn vật phẩm trưng bày hội chợ",
        "filename": "CHONDOVAT.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tham gia Ngày hội STEM tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, lớp Năm sưu tầm nhiều món đồ tái chế đẹp mắt. "
            "Mỗi món đồ được thầy cô chấm một số điểm nghệ thuật riêng để tính điểm thi đua cho gian hàng. "
            "Tuy nhiên chiếc bàn trưng bày chỉ đặt được tối đa một số món nhất định, và ban tổ chức chỉ nhận những món đạt từ mức điểm chuẩn trở lên. "
            "Các bạn cần chọn ra các món phù hợp để tổng điểm trưng bày đạt cao nhất."
        ),
        "requirement": (
            "Cho N đồ vật với giá trị v_1, v_2, ..., v_N, số lượng chọn tối đa K và ngưỡng tối thiểu M. "
            "Chỉ được phép chọn những đồ vật có giá trị lớn hơn hoặc bằng M, và chọn nhiều nhất K đồ vật (nếu có ít hơn K đồ vật thỏa mãn thì chọn tất cả các đồ vật đó). "
            "Hãy tính tổng giá trị lớn nhất có thể đạt được."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số nguyên dương N, K và số nguyên không âm M cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên không âm v_1, v_2, ..., v_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng giá trị lớn nhất của các đồ vật được chọn."
        ),
        "constraints": "1 <= K <= N <= 10^4; 0 <= M, v_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 100; 0 <= M, v_i <= 1000.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^4; 0 <= M, v_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "6 3 10\n5 18 12 8 25 10",
                "explanation": (
                    "Các đồ vật đạt ngưỡng từ 10 trở lên gồm 18, 12, 25 và 10. "
                    "Do chỉ được chọn tối đa 3 món nên ta chọn ba món có điểm cao nhất là 25, 18 và 12. "
                    "Tổng giá trị lớn nhất thu được là 25 + 18 + 12 = 55."
                ),
            },
            {
                "input": "5 4 15\n10 20 14 30 9",
                "explanation": (
                    "Trong 5 đồ vật chỉ có đúng 2 món đạt từ 15 điểm trở lên là 20 và 30. "
                    "Dù bàn trưng bày chứa tối đa 4 món, lớp chỉ có thể chọn cả 2 món đủ điều kiện này. "
                    "Tổng giá trị đạt được là 20 + 30 = 50."
                ),
            },
        ],
        "solution": (
            "n, k, m = map(int, input().split())\n"
            "gt = list(map(int, input().split()))\n"
            "dat = []\n"
            "for v in gt:\n"
            "    if v >= m:\n"
            "        dat.append(v)\n"
            "dat.sort(reverse=True)\n"
            "tong = 0\n"
            "dem = 0\n"
            "for v in dat:\n"
            "    if dem == k:\n"
            "        break\n"
            "    tong = tong + v\n"
            "    dem = dem + 1\n"
            "print(tong)"
        ),
        "starterCode": (
            "n, k, m = map(int, input().split())\n"
            "gt = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 3 10\n5 18 12 8 25 10", 1),
            ("5 4 15\n10 20 14 30 9", 1),
            ("4 2 50\n10 20 30 40", 1),
            ("5 5 0\n3 1 4 1 5", 1),
            ("8 3 100\n100 100 100 99 101 200 50 150", 2),
            ("1 1 1000000\n1000000", 2),
            ("10 4 500\n100 200 600 700 800 900 1000 499 500 501", 2),
            ("7 6 100000\n99999 100000 250000 500000 750000 1000000 80000", 2),
            ("12 5 300\n10 20 30 40 50 60 70 80 90 100 300 301", 2),
            ("10 10 1\n1000000 999999 999998 999997 999996 999995 999994 999993 999992 999991", 2),
        ],
    },
    # 15. TU018
    {
        "id": "TU018",
        "title": "Rót sữa vào cốc không để tràn",
        "filename": "ROTSUA.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Bữa xế chiều thứ năm tại bếp ăn bán trú Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê có món sữa tươi thơm ngon. "
            "Trên khay xếp sẵn một số hộp sữa dung tích khác nhau và đúng bằng đó chiếc cốc với sức chứa lớn nhỏ không đều. "
            "Cô cấp dưỡng muốn ghép từng hộp sữa với đúng một chiếc cốc riêng sao cho khi rót hết sữa vào cốc thì không cốc nào bị tràn. "
            "Em hãy kiểm tra xem có cách ghép đôi hợp lý cho cả khay sữa hay không."
        ),
        "requirement": (
            "Cho N hộp sữa có dung tích lần lượt là a_1, a_2, ..., a_N và N chiếc cốc có sức chứa lần lượt là b_1, b_2, ..., b_N. "
            "Mỗi hộp sữa phải được rót toàn bộ vào đúng một chiếc cốc riêng biệt (mỗi cốc nhận đúng một hộp) sao cho dung tích hộp không vượt quá sức chứa của cốc. "
            "Hãy in YES nếu tồn tại cách ghép thỏa mãn, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N là dung tích các hộp sữa. "
            "Dòng thứ ba chứa N số nguyên dương b_1, b_2, ..., b_N là sức chứa các chiếc cốc."
        ),
        "outputDesc": (
            "Một dòng duy nhất ghi YES nếu có thể rót hết mà không cốc nào tràn, ngược lại ghi NO."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= a_i, b_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i, b_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= a_i, b_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "3\n180 250 120\n200 150 250",
                "explanation": (
                    "Sắp xếp dung tích các hộp sữa tăng dần được 120, 180, 250 và sức chứa các cốc tăng dần được 150, 200, 250. "
                    "Ghép từng cặp theo thứ tự ta thấy 120 <= 150, 180 <= 200 và 250 <= 250 nên không cốc nào bị tràn. "
                    "Do đó hoàn toàn có thể rót đủ và kết quả là YES."
                ),
            },
            {
                "input": "3\n200 150 300\n250 180 280",
                "explanation": (
                    "Hộp sữa lớn nhất có dung tích 300, trong khi chiếc cốc lớn nhất chỉ chứa được tối đa 280. "
                    "Dù ghép hộp sữa 300 với bất kỳ chiếc cốc nào thì sữa vẫn bị tràn ra ngoài. "
                    "Vì vậy không tồn tại cách ghép phù hợp và kết quả là NO."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "hop = list(map(int, input().split()))\n"
            "coc = list(map(int, input().split()))\n"
            "hop.sort()\n"
            "coc.sort()\n"
            "duoc = True\n"
            "for i in range(n):\n"
            "    if hop[i] > coc[i]:\n"
            "        duoc = False\n"
            "        break\n"
            "if duoc:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "hop = list(map(int, input().split()))\n"
            "coc = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3\n180 250 120\n200 150 250", 1),
            ("3\n200 150 300\n250 180 280", 1),
            ("1\n100\n100", 1),
            ("4\n10 20 30 40\n40 30 20 10", 1),
            ("5\n100 200 300 400 500\n100 200 299 400 500", 2),
            ("6\n500 400 300 200 100 600\n650 550 450 350 250 150", 2),
            ("5\n1000000 999999 500000 250000 1\n1 250000 500000 999999 1000000", 2),
            ("5\n1000000 999999 500000 250000 2\n1 250000 500000 999999 1000000", 2),
            ("8\n12 45 23 67 89 34 56 78\n90 80 70 60 50 40 30 20", 2),
            ("7\n100 100 100 200 200 300 300\n300 300 200 200 100 100 99", 2),
        ],
    },
    # 16. TU019
    {
        "id": "TU019",
        "title": "Hành trình xe điện qua các trạm sạc",
        "filename": "TRAMSAC.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, gia đình bạn Khoa đi xe điện du lịch dọc tuyến đường ven biển Đà Nẵng từ bán đảo Sơn Trà đến khu du lịch cuối tuyến. "
            "Mỗi lần nạp đầy pin, xe chạy liên tục được tối đa một quãng đường cố định trước khi phải dừng sạc. "
            "Dọc cung đường thẳng đã đặt sẵn nhiều trạm sạc nhanh theo thứ tự khoảng cách tăng dần từ điểm khởi hành. "
            "Để tiết kiệm thời gian mà vẫn tới đích an toàn, Khoa muốn tính số lần ghé trạm sạc ít nhất."
        ),
        "requirement": (
            "Đoạn đường thẳng dài L km tính từ vị trí 0 đến vị trí L. Xe xuất phát ở vị trí 0 với bình pin đầy và đi được tối đa D km mỗi lần sạc đầy. "
            "Trên đường có N trạm sạc đặt tại các vị trí tăng dần x_1 < x_2 < ... < x_N (0 < x_i < L). "
            "Mỗi lần ghé trạm, xe được sạc đầy pin trở lại. Dữ liệu luôn đảm bảo xe có thể đi tới đích L. "
            "Hãy tìm số lần dừng sạc pin ít nhất để đi từ 0 đến L."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số nguyên dương L, D, N cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương x_1, x_2, ..., x_N tăng dần cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số lần sạc pin ít nhất."
        ),
        "constraints": "1 <= D, L <= 10^6; 1 <= N <= 10^4; 0 < x_1 < x_2 < ... < x_N < L; luôn có cách đi tới L.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= 1000; 1 <= N <= 50.",
            "Subtest 2 (60%): 1 <= L <= 10^6; 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "10 4 4\n2 4 6 8",
                "explanation": (
                    "Xuất phát ở vị trí 0 với tầm chạy 4 km, xe đi thẳng tới trạm xa nhất trong tầm là vị trí 4 để sạc lần thứ nhất. "
                    "Từ vị trí 4, xe tiếp tục chạy tới trạm ở vị trí 8 để sạc lần thứ hai. "
                    "Từ vị trí 8 chỉ còn cách đích 2 km nhỏ hơn 4 km nên xe về thẳng vị trí 10, tổng cộng cần ít nhất 2 lần sạc."
                ),
            },
            {
                "input": "25 8 5\n5 8 14 16 21",
                "explanation": (
                    "Từ điểm xuất phát 0 với tầm chạy tối đa 8 km, xe chạy thẳng tới trạm xa nhất trong tầm là vị trí 8 để sạc lần thứ nhất. "
                    "Tiếp đó xe đi tới trạm ở vị trí 16 để sạc lần thứ hai, rồi đi tiếp đến trạm ở vị trí 21 để sạc lần thứ ba. "
                    "Từ vị trí 21 chỉ còn cách đích 4 km nên xe về tới đích 25 an toàn, tổng cộng cần ít nhất 3 lần sạc."
                ),
            },
        ],
        "solution": (
            "l, d, n = map(int, input().split())\n"
            "tram = list(map(int, input().split()))\n"
            "tram.append(l)\n"
            "vi_tri = 0\n"
            "so_lan = 0\n"
            "i = 0\n"
            "while vi_tri + d < l:\n"
            "    tot_nhat = vi_tri\n"
            "    while i < n and tram[i] <= vi_tri + d:\n"
            "        tot_nhat = tram[i]\n"
            "        i = i + 1\n"
            "    vi_tri = tot_nhat\n"
            "    so_lan = so_lan + 1\n"
            "print(so_lan)"
        ),
        "starterCode": (
            "l, d, n = map(int, input().split())\n"
            "tram = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 4 4\n2 4 6 8", 1),
            ("25 8 5\n5 8 14 16 21", 1),
            ("10 10 2\n3 7", 1),
            ("15 5 3\n5 10 12", 1),
            ("100 20 8\n10 18 35 40 55 70 80 95", 2),
            ("1000 100 12\n50 99 180 250 340 420 510 600 695 790 885 950", 2),
            ("500 500 3\n100 250 400", 2),
            ("1000000 300000 5\n200000 300000 550000 600000 850000", 2),
            ("1000000 250000 6\n100000 250000 400000 500000 750000 900000", 2),
            ("30 6 9\n3 6 9 12 15 18 21 24 27", 2),
        ],
    },
    # 17. TU020
    {
        "id": "TU020",
        "title": "Ghép đôi nhảy múa sân trường",
        "filename": "GHEPDOI.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuẩn bị đêm văn nghệ tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, cô tổng phụ trách tuyển chọn một đội nhảy gồm số bạn nam và số bạn nữ bằng nhau. "
            "Khi biểu diễn, mỗi bạn nam ghép cặp nhảy cùng đúng một bạn nữ để đội hình thật đồng đều. "
            "Cô muốn chọn cách ghép đôi sao cho tổng độ chênh lệch chiều cao giữa hai bạn trong tất cả các cặp là nhỏ nhất. "
            "Em hãy tính giúp cô tổng độ chênh lệch chiều cao nhỏ nhất của cả đội."
        ),
        "requirement": (
            "Cho chiều cao của N bạn nam là a_1, a_2, ..., a_N và chiều cao của N bạn nữ là b_1, b_2, ..., b_N. "
            "Cần ghép mỗi bạn nam với đúng một bạn nữ thành N cặp đôi. "
            "Độ chênh lệch của một cặp (nam, nữ) là |chiều cao nam - chiều cao nữ|. "
            "Hãy tìm giá trị nhỏ nhất có thể của tổng độ chênh lệch chiều cao trên tất cả N cặp."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N là chiều cao các bạn nam. "
            "Dòng thứ ba chứa N số nguyên dương b_1, b_2, ..., b_N là chiều cao các bạn nữ."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng độ chênh lệch chiều cao nhỏ nhất."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= a_i, b_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i, b_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= a_i, b_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "3\n145 130 140\n132 148 138",
                "explanation": (
                    "Xếp chiều cao các bạn nam tăng dần được 130, 140, 145 và các bạn nữ tăng dần được 132, 138, 148. "
                    "Ghép từng cặp tương ứng cho độ chênh lệch lần lượt là |130-132| = 2, |140-138| = 2 và |145-148| = 3. "
                    "Tổng độ chênh lệch nhỏ nhất bằng 2 + 2 + 3 = 7."
                ),
            },
            {
                "input": "4\n150 120 135 140\n125 142 150 130",
                "explanation": (
                    "Sau khi xếp tăng dần, dãy nam là 120, 135, 140, 150 còn dãy nữ là 125, 130, 142, 150. "
                    "Độ chênh lệch của bốn cặp ghép tối ưu lần lượt là 5, 5, 2 và 0. "
                    "Cộng lại ta thu được tổng chênh lệch nhỏ nhất bằng 12."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "nam = list(map(int, input().split()))\n"
            "nu = list(map(int, input().split()))\n"
            "nam.sort()\n"
            "nu.sort()\n"
            "tong_lech = 0\n"
            "for i in range(n):\n"
            "    tong_lech = tong_lech + abs(nam[i] - nu[i])\n"
            "print(tong_lech)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "nam = list(map(int, input().split()))\n"
            "nu = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3\n145 130 140\n132 148 138", 1),
            ("4\n150 120 135 140\n125 142 150 130", 1),
            ("1\n140\n135", 1),
            ("3\n100 100 100\n100 100 100", 1),
            ("5\n10 20 30 40 50\n55 45 35 25 15", 2),
            ("6\n1000000 1 500000 250000 750000 10\n2 1000000 500005 249995 750010 20", 2),
            ("5\n100 200 300 400 500\n1000 1000 1000 1000 1000", 2),
            ("8\n141 139 152 148 133 160 144 137\n140 150 135 162 145 136 149 142", 2),
            ("7\n900000 800000 700000 600000 500000 400000 300000\n310000 410000 510000 610000 710000 810000 910000", 2),
            ("10\n1 2 3 4 5 6 7 8 9 10\n20 19 18 17 16 15 14 13 12 11", 2),
        ],
    },
    # 18. TU021
    {
        "id": "TU021",
        "title": "Cắt thanh gỗ làm cọc hàng rào",
        "filename": "CATTHANHGO.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Để dựng hàng rào gỗ quanh bồn hoa sân Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, bác bảo vệ tập kết nhiều thanh gỗ thẳng có chiều dài khác nhau. "
            "Hàng rào cần đủ một số lượng lớn các chiếc cọc có độ dài nguyên bằng hệt nhau. "
            "Mỗi thanh gỗ được phép cắt thành nhiều đoạn bằng nhau và bỏ phần thừa, nhưng không được nối ghép các mẩu thừa lại. "
            "Bác muốn tìm độ dài cọc lớn nhất có thể mà vẫn cắt đủ số cọc cần dùng."
        ),
        "requirement": (
            "Cho N thanh gỗ có độ dài nguyên dương a_1, a_2, ..., a_N và số nguyên dương K. "
            "Cần cắt từ các thanh gỗ này ít nhất K đoạn gỗ có cùng độ dài nguyên dương D (từ thanh dài a_i cắt được a_i // D đoạn, không được nối ghép các phần dư). "
            "Hãy tìm độ dài nguyên D lớn nhất có thể; nếu ngay cả với D = 1 vẫn không cắt đủ K đoạn thì in 0."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là độ dài nguyên D lớn nhất tìm được."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= K, a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000; 1 <= K, a_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= K, a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "3 7\n10 15 20",
                "explanation": (
                    "Nếu chọn độ dài mỗi cọc bằng 5 thì ba thanh gỗ cắt được lần lượt 2, 3 và 4 đoạn, tổng cộng 9 đoạn (đủ 7 đoạn). "
                    "Thử nâng lên độ dài 6 thì chỉ cắt được 1 + 2 + 3 = 6 đoạn, thiếu 1 đoạn so với yêu cầu. "
                    "Vậy độ dài cọc lớn nhất có thể cắt đủ 7 đoạn là 5."
                ),
            },
            {
                "input": "4 5\n8 12 14 20",
                "explanation": (
                    "Với độ dài mỗi đoạn bằng 8, bốn thanh gỗ cắt ra được 1 + 1 + 1 + 2 = 5 đoạn vừa đủ yêu cầu. "
                    "Nếu tăng độ dài lên 9 thì tổng số đoạn cắt được giảm xuống còn 0 + 1 + 1 + 2 = 4 đoạn nên không đủ. "
                    "Do đó độ dài lớn nhất tìm được bằng 8."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "thanh = list(map(int, input().split()))\n"
            "trai = 1\n"
            "phai = max(thanh)\n"
            "dap_an = 0\n"
            "while trai <= phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    so_doan = 0\n"
            "    for x in thanh:\n"
            "        so_doan = so_doan + x // giua\n"
            "    if so_doan >= k:\n"
            "        dap_an = giua\n"
            "        trai = giua + 1\n"
            "    else:\n"
            "        phai = giua - 1\n"
            "print(dap_an)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "thanh = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 7\n10 15 20", 1),
            ("4 5\n8 12 14 20", 1),
            ("2 100\n10 20", 1),
            ("1 1\n500", 1),
            ("5 10\n1000000000 1000000000 1000000000 1000000000 1000000000", 2),
            ("4 1000000000\n1000000000 1000000000 1000000000 1000000000", 2),
            ("6 15\n123456789 234567890 345678901 456789012 567890123 678901234", 2),
            ("5 7\n999999999 500000000 250000000 125000000 62500000", 2),
            ("8 25\n800000000 700000000 600000000 500000000 400000000 300000000 200000000 100000000", 2),
            ("3 999999999\n333333333 333333333 333333333", 2),
        ],
    },
    # 19. TU022
    {
        "id": "TU022",
        "title": "Đóng gói kẹo hộp ba và hộp năm",
        "filename": "HOPKEO35.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dịp Tết Trung thu, xưởng bánh kẹo gần chợ Hàn phường Hải Châu đóng gói kẹo dừa theo hai loại hộp duy nhất là hộp ba viên và hộp năm viên. "
            "Đoàn thanh niên thành phố đặt mua chính xác một lượng lớn viên kẹo để phát đều cho các em nhỏ mà không thừa hay thiếu dù chỉ một viên. "
            "Nhằm tiết kiệm vỏ hộp giấy bảo vệ môi trường, ban tổ chức muốn chọn cách kết hợp hai loại hộp sao cho tổng số hộp mang đi ít nhất."
        ),
        "requirement": (
            "Cần mua đúng N viên kẹo (N >= 8) bằng cách chỉ sử dụng hộp 3 viên và hộp 5 viên (số lượng mỗi loại không giới hạn). "
            "Hãy tính tổng số hộp ít nhất cần mua để có chính xác N viên kẹo."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương N là tổng số viên kẹo cần mua."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số hộp ít nhất cần dùng."
        ),
        "constraints": "8 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 8 <= N <= 10^5.",
            "Subtest 2 (60%): 8 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "11",
                "explanation": (
                    "Để có đúng 11 viên kẹo, ta không thể dùng 2 hộp 5 viên vì còn dư 1 viên không đóng được vào hộp 3 viên. "
                    "Cách tối ưu là lấy 1 hộp 5 viên và 2 hộp 3 viên vì 5 + 3 + 3 = 11. "
                    "Tổng số hộp ít nhất cần mua là 1 + 2 = 3 hộp."
                ),
            },
            {
                "input": "17",
                "explanation": (
                    "Với 17 viên kẹo, ta không thể chọn 3 hộp 5 viên (dư 2) hay 2 hộp 5 viên (dư 7), mà cần chọn 1 hộp 5 viên và 4 hộp 3 viên vì 5 + 12 = 17. "
                    "Mọi cách dùng ít hộp hơn đều không thể ghép ra đúng 17 viên. "
                    "Vậy tổng số hộp ít nhất phải mua là 1 + 4 = 5 hộp."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "du = n % 5\n"
            "if du == 0:\n"
            "    hop3 = 0\n"
            "elif du == 3:\n"
            "    hop3 = 1\n"
            "elif du == 1:\n"
            "    hop3 = 2\n"
            "elif du == 4:\n"
            "    hop3 = 3\n"
            "else:\n"
            "    hop3 = 4\n"
            "hop5 = (n - 3 * hop3) // 5\n"
            "print(hop3 + hop5)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("11", 1),
            ("17", 1),
            ("8", 1),
            ("9", 1),
            ("12", 2),
            ("1000000000000000", 2),
            ("999999999999996", 2),
            ("999999999999997", 2),
            ("999999999999998", 2),
            ("999999999999999", 2),
        ],
    },
    # 20. TT018
    {
        "id": "TT018",
        "title": "Chia tiền liên hoan cuối học kỳ",
        "filename": "CHIATIEN.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Kết thúc học kỳ một, nhóm bạn lớp Năm Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê tổ chức buổi liên hoan nhỏ với bánh mì và nước mía. "
            "Khi nhận tờ hóa đơn tính tròn theo nghìn đồng, cả nhóm muốn chia đều để ai cũng đóng số tiền nguyên nghìn đồng gọn gàng. "
            "Nếu chia đều vẫn còn lẻ vài nghìn đồng, bạn lớp trưởng vui vẻ nhận gánh thêm toàn bộ phần tiền dư đó. "
            "Em hãy tính số tiền mỗi bạn đóng và tổng số tiền lớp trưởng phải đóng."
        ),
        "requirement": (
            "Tổng hóa đơn là T nghìn đồng được chia cho N bạn (bao gồm cả lớp trưởng). "
            "Mỗi bạn góp phần nguyên của T chia cho N nghìn đồng; riêng lớp trưởng góp phần của mình cộng thêm toàn bộ phần dư (nếu có) để trả đủ hóa đơn T nghìn đồng. "
            "Hãy in hai số: số tiền mỗi bạn bình thường phải đóng và tổng số tiền lớp trưởng phải đóng."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương T và N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên không âm cách nhau bởi một dấu cách: số tiền mỗi bạn đóng và số tiền lớp trưởng đóng (đơn vị nghìn đồng)."
        ),
        "constraints": "1 <= N <= 10^4; N <= T <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 50; N <= T <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^4; N <= T <= 10^9.",
        ],
        "examples": [
            {
                "input": "100 6",
                "explanation": (
                    "Chia 100 nghìn đồng cho 6 bạn được thương là 16 và dư 4 nghìn đồng. "
                    "Mỗi bạn bình thường đóng 16 nghìn đồng, còn lớp trưởng đóng 16 + 4 = 20 nghìn đồng. "
                    "Kiểm tra lại thấy 5 x 16 + 20 = 100 nghìn đồng, nên hai số cần in là 16 và 20."
                ),
            },
            {
                "input": "120 8",
                "explanation": (
                    "Vì 120 chia hết cho 8 được đúng 15 và không có tiền dư nên cả nhóm đóng hoàn toàn bằng nhau. "
                    "Mỗi bạn đóng 15 nghìn đồng và lớp trưởng cũng đóng đúng 15 nghìn đồng. "
                    "Hai số thu được đều là 15 và 15."
                ),
            },
        ],
        "solution": (
            "t, n = map(int, input().split())\n"
            "moi_ban = t // n\n"
            "lop_truong = moi_ban + (t % n)\n"
            "print(moi_ban, lop_truong)"
        ),
        "starterCode": (
            "t, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("100 6", 1),
            ("120 8", 1),
            ("15 1", 1),
            ("50 50", 1),
            ("999 10", 2),
            ("1000000 3", 2),
            ("1000000000 9999", 2),
            ("1000000000 10000", 2),
            ("987654321 1234", 2),
            ("777777777 7777", 2),
        ],
    },
    # 21. TT019
    {
        "id": "TT019",
        "title": "Tính cước xe taxi theo trăm mét",
        "filename": "CUOCTAXI.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều cuối tuần, mẹ chở bạn Thảo đi taxi từ nhà ở phường Cẩm Lệ ra Bảo tàng Điêu khắc Chăm tham quan. "
            "Ngồi trên xe, Thảo chăm chú theo dõi đồng hồ tính cước nhảy đều theo từng chặng trăm mét. "
            "Bảng giá niêm yết ghi rõ giá mở cửa trọn gói cho ki-lô-mét đầu tiên, tiếp đến là đơn giá cho chín ki-lô-mét kế tiếp và mức giá thấp nhất cho đoạn đường dài hơn nữa. "
            "Thảo muốn tự lập trình tính lại tiền cước để đối chiếu cùng đồng hồ bác tài."
        ),
        "requirement": (
            "Cho quãng đường đi taxi là D (tính theo đơn vị trăm mét, tức 10 đơn vị ứng với 1 km) và ba mức giá nguyên dương P1, P2, P3: "
            "từ 1 đến 10 trăm mét đầu tiên tính giá cố định trọn gói là P1 đồng (đi dưới 10 trăm mét vẫn tính đủ P1 đồng); "
            "từ trăm mét thứ 11 đến trăm mét thứ 100 tính P2 đồng cho mỗi trăm mét; "
            "từ trăm mét thứ 101 trở đi tính P3 đồng cho mỗi trăm mét. "
            "Hãy tính tổng số tiền cước taxi phải trả."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương D, P1, P2, P3 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số tiền cước taxi (đồng)."
        ),
        "constraints": "1 <= D <= 10^5; 1000 <= P1 <= 10^6; 100 <= P3 <= P2 <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= D <= 100.",
            "Subtest 2 (60%): 1 <= D <= 10^5.",
        ],
        "examples": [
            {
                "input": "25 15000 1400 1100",
                "explanation": (
                    "Quãng đường 25 trăm mét gồm 10 trăm mét đầu tính trọn gói 15000 đồng và 15 trăm mét tiếp theo nằm trong bậc thứ hai. "
                    "Tiền cước cho 15 trăm mét bậc hai là 15 x 1400 = 21000 đồng. "
                    "Tổng số tiền taxi phải trả là 15000 + 21000 = 36000 đồng."
                ),
            },
            {
                "input": "120 12000 1500 1000",
                "explanation": (
                    "Chặng mở cửa 10 trăm mét đầu có giá 12000 đồng, tiếp theo 90 trăm mét từ mức 11 đến 100 tốn 90 x 1500 = 135000 đồng. "
                    "Còn lại 20 trăm mét vượt mức 100 được tính theo bậc ba là 20 x 1000 = 20000 đồng. "
                    "Cộng ba phần ta được tổng tiền cước bằng 12000 + 135000 + 20000 = 167000 đồng."
                ),
            },
        ],
        "solution": (
            "d, p1, p2, p3 = map(int, input().split())\n"
            "tien = p1\n"
            "bac2 = min(d, 100) - 10\n"
            "if bac2 > 0:\n"
            "    tien = tien + bac2 * p2\n"
            "bac3 = d - 100\n"
            "if bac3 > 0:\n"
            "    tien = tien + bac3 * p3\n"
            "print(tien)"
        ),
        "starterCode": (
            "d, p1, p2, p3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("25 15000 1400 1100", 1),
            ("120 12000 1500 1000", 1),
            ("1 15000 1400 1100", 1),
            ("10 15000 1400 1100", 1),
            ("100 14000 1300 1000", 2),
            ("101 14000 1300 1000", 2),
            ("500 20000 1800 1200", 2),
            ("10000 15000 1500 1200", 2),
            ("99999 50000 3000 2000", 2),
            ("100000 1000000 100000 100000", 2),
        ],
    },
    # 22. TT020
    {
        "id": "TT020",
        "title": "Chọn gói cước Internet tiết kiệm cho trường",
        "filename": "GOICUOC.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "string",
        "largeLimit": True,
        "story": (
            "Đầu năm học mới, phòng Tin học Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê cần chọn đăng ký đường truyền Internet cho các buổi thi trực tuyến. "
            "Nhà mạng giới thiệu hai gói cước đều gồm phí thuê bao cố định hằng tháng kèm một hạn mức dung lượng miễn phí. "
            "Khi lượng dữ liệu sử dụng thực tế vượt quá hạn mức đó, mỗi đơn vị vượt thêm sẽ tính theo đơn giá riêng của từng gói. "
            "Thầy phụ trách nhờ học sinh so sánh tổng chi phí hai gói để tư vấn chọn gói tiết kiệm hơn."
        ),
        "requirement": (
            "Gói A có phí thuê bao cố định F1 đồng, bao gồm G1 GB miễn phí, và mỗi GB vượt quá G1 tính thêm P1 đồng. "
            "Gói B có phí thuê bao cố định F2 đồng, bao gồm G2 GB miễn phí, và mỗi GB vượt quá G2 tính thêm P2 đồng. "
            "Với mức sử dụng thực tế là U GB trong tháng, hãy tính tổng cước mỗi gói và in GOI A nếu gói A rẻ hơn, GOI B nếu gói B rẻ hơn, hoặc BANG NHAU nếu hai gói có tổng cước bằng nhau."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số nguyên không âm F1, G1, P1 của gói A. "
            "Dòng thứ hai chứa ba số nguyên không âm F2, G2, P2 của gói B. "
            "Dòng thứ ba chứa một số nguyên không âm U là dung lượng sử dụng thực tế (GB)."
        ),
        "outputDesc": (
            "Một dòng duy nhất ghi GOI A, GOI B hoặc BANG NHAU."
        ),
        "constraints": "0 <= F1, F2 <= 10^9; 0 <= G1, G2, P1, P2, U <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 0 <= F1, F2 <= 10^6; 0 <= G1, G2, P1, P2, U <= 1000.",
            "Subtest 2 (60%): 0 <= F1, F2 <= 10^9; 0 <= G1, G2, P1, P2, U <= 10^6.",
        ],
        "examples": [
            {
                "input": "200000 50 5000\n250000 80 3000\n70",
                "explanation": (
                    "Với 70 GB sử dụng, gói A vượt 20 GB nên tốn 200000 + 20 x 5000 = 300000 đồng. "
                    "Trong khi đó gói B vẫn nằm trong hạn mức 80 GB miễn phí nên chỉ tốn đúng phí cố định 250000 đồng. "
                    "Vì 250000 nhỏ hơn 300000 nên phương án rẻ hơn là GOI B."
                ),
            },
            {
                "input": "180000 40 4000\n220000 60 3000\n50",
                "explanation": (
                    "Ở mức dùng 50 GB, gói A vượt 10 GB nên có tổng chi phí là 180000 + 10 x 4000 = 220000 đồng. "
                    "Gói B chưa vượt ngưỡng 60 GB nên tổng chi phí cũng đúng bằng 220000 đồng. "
                    "Hai gói bằng tiền nhau nên kết quả là BANG NHAU."
                ),
            },
        ],
        "solution": (
            "f1, g1, p1 = map(int, input().split())\n"
            "f2, g2, p2 = map(int, input().split())\n"
            "u = int(input())\n"
            "vuot1 = u - g1\n"
            "if vuot1 < 0:\n"
            "    vuot1 = 0\n"
            "vuot2 = u - g2\n"
            "if vuot2 < 0:\n"
            "    vuot2 = 0\n"
            "cuoc1 = f1 + vuot1 * p1\n"
            "cuoc2 = f2 + vuot2 * p2\n"
            "if cuoc1 < cuoc2:\n"
            "    print('GOI A')\n"
            "elif cuoc2 < cuoc1:\n"
            "    print('GOI B')\n"
            "else:\n"
            "    print('BANG NHAU')"
        ),
        "starterCode": (
            "f1, g1, p1 = map(int, input().split())\n"
            "f2, g2, p2 = map(int, input().split())\n"
            "u = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("200000 50 5000\n250000 80 3000\n70", 1),
            ("180000 40 4000\n220000 60 3000\n50", 1),
            ("150000 30 5000\n200000 50 4000\n25", 1),
            ("100000 10 2000\n120000 20 1000\n0", 1),
            ("300000 100 2000\n100000 50 5000\n200", 2),
            ("500000000 500000 1000\n600000000 700000 500\n1000000", 2),
            ("500000000 500000 1000\n600000000 700000 500\n600000", 2),
            ("1000000000 0 1000000\n1000000000 1 1000000\n1000000", 2),
            ("250000 100 10000\n250000 100 10000\n500", 2),
            ("400000 200 1500\n350000 150 2000\n300", 2),
        ],
    },
    # 23. TT021
    {
        "id": "TT021",
        "title": "Ưu đãi mua ba tính tiền hai ở nhà sách",
        "filename": "MUASACH32.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhân tuần lễ khuyến đọc tại Nhà sách Đà Nẵng trên đường Bạch Đằng, các bạn lớp Năm chọn mua nhiều cuốn truyện khoa học cho tủ sách lớp. "
            "Nhà sách áp dụng ưu đãi cứ mỗi nhóm ba cuốn thanh toán cùng nhau thì cuốn rẻ nhất trong nhóm được miễn phí. "
            "Khách hàng được tự do chia các cuốn trong giỏ thành nhóm ba cuốn tùy ý, còn cuốn lẻ thanh toán đúng giá bìa. "
            "Các bạn muốn tính tổng số tiền ít nhất phải trả khi ghép nhóm khéo léo nhất."
        ),
        "requirement": (
            "Cho giỏ hàng gồm N cuốn sách với giá lần lượt là p_1, p_2, ..., p_N. "
            "Có thể phân chia các cuốn sách thành các nhóm gồm đúng 3 cuốn (có thể dư 0, 1 hoặc 2 cuốn lẻ ngoài nhóm). "
            "Trong mỗi nhóm 3 cuốn, cuốn rẻ nhất trong nhóm được miễn phí; các cuốn lẻ không thuộc nhóm nào phải trả đủ tiền. "
            "Hãy tìm tổng số tiền ít nhất phải thanh toán."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương p_1, p_2, ..., p_N cách nhau bởi dấu cách là giá của từng cuốn sách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số tiền ít nhất phải trả."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= p_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= p_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= p_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n30 50 20 40",
                "explanation": (
                    "Để giảm được nhiều tiền nhất, ta ghép ba cuốn đắt nhất là 50, 40 và 30 vào một nhóm để được miễn phí cuốn giá 30. "
                    "Cuốn còn lẻ có giá 20 phải trả đủ tiền. "
                    "Tổng số tiền ít nhất cần thanh toán là 50 + 40 + 20 = 110."
                ),
            },
            {
                "input": "6\n10 20 30 40 50 60",
                "explanation": (
                    "Xếp giá sách giảm dần ta ghép nhóm đầu gồm (60, 50, 40) được miễn phí cuốn 40 và nhóm thứ hai gồm (30, 20, 10) được miễn phí cuốn 10. "
                    "Các cuốn phải trả tiền là 60, 50, 30 và 20. "
                    "Tổng tiền tối thiểu phải trả bằng 60 + 50 + 30 + 20 = 160."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "gia = list(map(int, input().split()))\n"
            "gia.sort(reverse=True)\n"
            "tong_tra = 0\n"
            "for i in range(n):\n"
            "    if i % 3 != 2:\n"
            "        tong_tra = tong_tra + gia[i]\n"
            "print(tong_tra)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "gia = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\n30 50 20 40", 1),
            ("6\n10 20 30 40 50 60", 1),
            ("2\n45 55", 1),
            ("3\n100 100 100", 1),
            ("1\n999", 2),
            ("7\n15 45 30 60 90 75 10", 2),
            ("9\n1000000 900000 800000 700000 600000 500000 400000 300000 200000", 2),
            ("8\n500 500 500 500 500 500 500 500", 2),
            ("5\n12000 45000 33000 89000 67000", 2),
            ("10\n100 200 300 400 500 600 700 800 900 1000", 2),
        ],
    },
    # 24. TT022
    {
        "id": "TT022",
        "title": "Đổi tem tích điểm nhận thêm sản phẩm",
        "filename": "DOITEM.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Siêu thị gần cầu Rồng ở phường Sơn Trà mở chương trình tích điểm cho khách mua đồ dùng học tập. "
            "Mỗi lần mua một bộ bút sáp màu theo giá niêm yết, khách được nhân viên dán tặng một con tem lên thẻ. "
            "Gom đủ số tem quy định sẽ đổi được một bộ bút miễn phí, và ngay cả bộ bút đổi miễn phí cũng tiếp tục được tặng thêm một con tem mới. "
            "Với ngân sách mua quà phát thưởng rất lớn, em hãy tính tổng số bộ bút tối đa nhận được."
        ),
        "requirement": (
            "Có ngân sách B đồng, mỗi sản phẩm có giá P đồng và khi mua mỗi sản phẩm được tặng 1 tem tích điểm. "
            "Cứ M tem (M >= 2) đổi được 1 sản phẩm miễn phí, và mỗi sản phẩm đổi miễn phí lại được tặng tiếp 1 tem tích điểm mới (có thể tiếp tục gom đổi nhiều vòng). "
            "Hãy tìm tổng số sản phẩm tối đa có thể nhận được với số tiền B đồng."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương B, P, M cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng số sản phẩm tối đa nhận được."
        ),
        "constraints": "1 <= B <= 10^14; 1 <= P <= 10^12; 2 <= M <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= B <= 10^6; 1 <= P <= 10^4; 2 <= M <= 100.",
            "Subtest 2 (60%): 1 <= B <= 10^14; 1 <= P <= 10^12; 2 <= M <= 10^9.",
        ],
        "examples": [
            {
                "input": "50 10 2",
                "explanation": (
                    "Với 50 đồng mua giá 10 đồng được 5 sản phẩm ban đầu và có 5 tem. "
                    "Đổi 4 tem lấy 2 sản phẩm cộng thêm 2 tem thành 3 tem, rồi đổi 2 tem lấy 1 sản phẩm thành 2 tem, cuối cùng đổi 2 tem lấy thêm 1 sản phẩm nữa và còn dư 1 tem. "
                    "Tổng cộng nhận được tối đa 5 + 2 + 1 + 1 = 9 sản phẩm."
                ),
            },
            {
                "input": "105 10 3",
                "explanation": (
                    "Số tiền 105 đồng mua được 10 sản phẩm và có 10 tem ban đầu. "
                    "Đổi 9 tem lấy 3 sản phẩm kèm 3 tem mới thành 4 tem, sau đó đổi tiếp 3 tem lấy thêm 1 sản phẩm nữa rồi còn lại 2 tem không đủ đổi tiếp. "
                    "Vậy tổng số sản phẩm tối đa nhận được là 10 + 3 + 1 = 14."
                ),
            },
        ],
        "solution": (
            "b, p, m = map(int, input().split())\n"
            "mua = b // p\n"
            "if mua == 0:\n"
            "    print(0)\n"
            "else:\n"
            "    doi_them = (mua - 1) // (m - 1)\n"
            "    print(mua + doi_them)"
        ),
        "starterCode": (
            "b, p, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("50 10 2", 1),
            ("105 10 3", 1),
            ("5 10 2", 1),
            ("10 10 2", 1),
            ("100000000000000 1 2", 2),
            ("100000000000000 7 3", 2),
            ("99999999999999 1000000 10", 2),
            ("100000000000000 1000000000000 100", 2),
            ("50000000000000 123456 789", 2),
            ("100000000000000 1 1000000000", 2),
        ],
    },
    # 25. TT023
    {
        "id": "TT023",
        "title": "Kế hoạch tiết kiệm mua máy tính học tập",
        "filename": "TIETKIEMMT.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Bạn Nam học sinh Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê ấp ủ ước mơ tự tiết kiệm mua bộ máy tính luyện lập trình Python. "
            "Bắt đầu từ ngày thứ Hai, mỗi ngày đi học từ thứ Hai đến thứ Sáu Nam bỏ ống heo một khoản tiền cố định. "
            "Riêng thứ Bảy và Chủ Nhật, nhờ phụ giúp việc nhà nên Nam bỏ ống được khoản tiền nhiều hơn. "
            "Biết mục tiêu rất lớn, Nam muốn tính số tuần trọn vẹn và tổng số ngày chính xác để lần đầu chạm đích."
        ),
        "requirement": (
            "Cần tiết kiệm đạt ít nhất M đồng, bắt đầu từ ngày thứ Hai. "
            "Từ thứ Hai đến thứ Sáu (5 ngày đầu mỗi tuần), mỗi ngày tiết kiệm D đồng; vào thứ Bảy và Chủ Nhật (2 ngày cuối mỗi tuần), mỗi ngày tiết kiệm E đồng (E >= D). "
            "Hãy xác định tổng số ngày ít nhất cần tiết kiệm để tổng số tiền lần đầu đạt lớn hơn hoặc bằng M đồng, và số tuần trọn vẹn (mỗi tuần 7 ngày) có trong khoảng thời gian đó (tức tổng số ngày chia lấy phần nguyên cho 7)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương M, D, E cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Gồm hai dòng: dòng đầu tiên ghi số tuần trọn vẹn (tổng số ngày // 7); dòng thứ hai ghi tổng số ngày chính xác để lần đầu đạt ít nhất M đồng."
        ),
        "constraints": "1 <= M <= 10^14; 1 <= D <= E <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M <= 10^6; 1 <= D <= E <= 10^4.",
            "Subtest 2 (60%): 1 <= M <= 10^14; 1 <= D <= E <= 10^9.",
        ],
        "examples": [
            {
                "input": "100 10 20",
                "explanation": (
                    "Mỗi tuần trọn vẹn 7 ngày bạn Nam tiết kiệm được 5 x 10 + 2 x 20 = 90 đồng. "
                    "Hết tuần đầu tiên có 90 đồng nên còn thiếu 10 đồng, sang ngày thứ Hai của tuần kế tiếp Nam bỏ thêm 10 đồng là vừa đủ 100 đồng. "
                    "Tổng thời gian là 8 ngày, chứa đúng 1 tuần trọn vẹn, nên hai dòng kết quả là 1 và 8."
                ),
            },
            {
                "input": "250 10 25",
                "explanation": (
                    "Một tuần trọn vẹn tiết kiệm được 5 x 10 + 2 x 25 = 100 đồng, nên sau 2 tuần trọn vẹn (14 ngày) Nam gom được 200 đồng và còn thiếu 50 đồng. "
                    "Sang tuần thứ ba, 5 ngày đầu từ thứ Hai đến thứ Sáu cho thêm đúng 5 x 10 = 50 đồng vừa chạm mốc 250 đồng ở ngày thứ 19. "
                    "Vậy có 2 tuần trọn vẹn và tổng cộng cần 19 ngày."
                ),
            },
        ],
        "solution": (
            "m, d, e = map(int, input().split())\n"
            "tien_tuan = 5 * d + 2 * e\n"
            "tuan_du = m // tien_tuan\n"
            "con_thieu = m % tien_tuan\n"
            "tong_ngay = tuan_du * 7\n"
            "if con_thieu > 0:\n"
            "    for thu in range(1, 8):\n"
            "        if thu <= 5:\n"
            "            con_thieu = con_thieu - d\n"
            "        else:\n"
            "            con_thieu = con_thieu - e\n"
            "        tong_ngay = tong_ngay + 1\n"
            "        if con_thieu <= 0:\n"
            "            break\n"
            "print(tong_ngay // 7)\n"
            "print(tong_ngay)"
        ),
        "starterCode": (
            "m, d, e = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("100 10 20", 1),
            ("250 10 25", 1),
            ("30 10 20", 1),
            ("90 10 20", 1),
            ("85 10 20", 2),
            ("100000000000000 1000 2000", 2),
            ("100000000000000 1000000000 1000000000", 2),
            ("99999999999999 12345 67890", 2),
            ("100000000000000 1 1", 2),
            ("70000000000001 500000 2500000", 2),
        ],
    },
]
