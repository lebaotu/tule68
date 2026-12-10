# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 5 - Phần 3 (5C): 25 bài gốc (MP024..MP029, LH024..LH029, TU023..TU029, TT024..TT029).
"""

PROBLEMS = [
    # 1. MP024
    {
        "id": "MP024",
        "title": "Cây tre lớn nhanh trong vườn trường",
        "filename": "CAYTRE.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu tháng ba, các bạn lớp Bốn Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê trồng một khóm tre cảnh nơi góc sân nắng ấm. "
            "Nhờ đất màu mỡ cùng bàn tay tưới nước đều đặn mỗi sáng, thân tre vươn cao từng ngày. "
            "Cô giáo hướng dẫn cả lớp đo chiều cao ban đầu rồi ghi chép vào sổ theo dõi thiên nhiên. "
            "Vào ngày thứ tự lẻ, tre lớn thêm một khoảng cố định; còn vào ngày thứ tự chẵn, tre vươn thêm một khoảng khác. "
            "Cả lớp rất muốn biết sau nhiều ngày chăm bón, thân tre sẽ đạt chiều cao bao nhiêu."
        ),
        "requirement": (
            "Ban đầu một cây tre cao H cm. Trong N ngày tiếp theo được đánh số từ ngày 1 đến ngày N: "
            "vào mỗi ngày có số thứ tự lẻ (1, 3, 5, ...) cây cao thêm A cm; vào mỗi ngày có số thứ tự chẵn (2, 4, 6, ...) cây cao thêm B cm. "
            "Hãy tính chiều cao của cây tre sau khi kết thúc ngày thứ N."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương H, A, B và N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là chiều cao của cây tre (đơn vị cm) sau N ngày."
        ),
        "constraints": "1 <= H, A, B <= 10^4; 1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "50 4 6 5",
                "explanation": (
                    "Cây tre bắt đầu ở mức 50 cm và trải qua 5 ngày gồm ba ngày lẻ là ngày 1, 3, 5 cùng hai ngày chẵn là ngày 2, 4. "
                    "Ba ngày lẻ giúp cây tăng thêm 3 * 4 = 12 cm, còn hai ngày chẵn giúp cây tăng thêm 2 * 6 = 12 cm. "
                    "Cộng vào chiều cao ban đầu 50 cm, kết thúc ngày thứ năm cây cao 50 + 12 + 12 = 74 cm."
                ),
            },
            {
                "input": "20 3 5 4",
                "explanation": (
                    "Trong 4 ngày theo dõi có hai ngày lẻ và hai ngày chẵn xen kẽ nhau. "
                    "Sau ngày 1 cây lên 23 cm, ngày 2 lên 28 cm, ngày 3 đạt 31 cm và hết ngày 4 đạt 36 cm."
                ),
            },
        ],
        "solution": (
            "h, a, b, n = map(int, input().split())\n"
            "cao = h\n"
            "for ngay in range(1, n + 1):\n"
            "    if ngay % 2 == 1:\n"
            "        cao = cao + a\n"
            "    else:\n"
            "        cao = cao + b\n"
            "print(cao)"
        ),
        "starterCode": (
            "h, a, b, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("50 4 6 5", 1),
            ("20 3 5 4", 1),
            ("1 1 1 1", 1),
            ("100 10 25 10", 1),
            ("35 7 3 99", 2),
            ("500 12 18 1000", 2),
            ("1000 50 50 5000", 2),
            ("250 1 100 9999", 2),
            ("10000 9999 8888 50000", 2),
            ("10000 10000 10000 100000", 2),
        ],
    },
    # 2. MP025
    {
        "id": "MP025",
        "title": "Chuỗi ghi điểm ném bóng rổ",
        "filename": "NEMBONGRO.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu mát mẻ, đội bóng rổ nhí Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê thi ném phạt ngoài sân. "
            "Thầy huấn luyện viên đặt luật tính điểm thưởng khuyến khích phong độ ổn định qua từng lượt ném. "
            "Cứ mỗi lần ném trúng rổ liên tiếp, điểm cộng thêm ở cú sau lại cao hơn cú trước một điểm. "
            "Khi chẳng may ném trượt, chuỗi phong độ quay về từ đầu cho lần ghi điểm kế tiếp. "
            "Bạn trọng tài cần tính tổng điểm đạt được và độ dài chuỗi ném trúng liên tiếp dài nhất."
        ),
        "requirement": (
            "Cho số nguyên dương N và xâu S độ dài N chỉ gồm hai ký tự 'V' (ném vào rổ) và 'T' (ném trượt), mô tả kết quả N lượt ném liên tiếp. "
            "Mỗi khi gặp ký tự 'V', độ dài chuỗi ném vào hiện tại tăng thêm 1 và tổng điểm được cộng thêm đúng bằng độ dài chuỗi đó "
            "(cú vào thứ nhất trong chuỗi cộng 1 điểm, cú thứ hai liên tiếp cộng 2 điểm, cú thứ ba liên tiếp cộng 3 điểm, ...). "
            "Khi gặp ký tự 'T', chuỗi ném vào hiện tại trở về 0 và không được cộng điểm. "
            "Hãy in ra tổng điểm đạt được và độ dài chuỗi ném vào liên tiếp dài nhất."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa xâu S độ dài N chỉ gồm các chữ cái in hoa 'V' và 'T'."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên không âm cách nhau bởi một dấu cách: tổng điểm và độ dài chuỗi ném vào liên tiếp dài nhất."
        ),
        "constraints": "1 <= N <= 10^5; S chỉ gồm hai ký tự 'V' và 'T'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "7\nVVTVVVT",
                "explanation": (
                    "Hai cú ném đầu tiên đều vào rổ nên nhận lần lượt 1 và 2 điểm, sau đó lượt ba trượt làm chuỗi đặt lại về 0. "
                    "Ba lượt tiếp theo liên tiếp vào rổ đem về 1, 2 và 3 điểm, còn lượt cuối cùng trượt. "
                    "Tổng điểm thu được là 1 + 2 + 1 + 2 + 3 = 9 điểm và chuỗi ném vào dài nhất gồm 3 lượt liên tiếp."
                ),
            },
            {
                "input": "5\nTVVVV",
                "explanation": (
                    "Lượt đầu tiên bị trượt nên chưa có điểm nào. "
                    "Bốn lượt còn lại đều trúng rổ liên tiếp, nhận lần lượt 1, 2, 3 và 4 điểm. "
                    "Tổng cộng người chơi ghi được 10 điểm với chuỗi dài nhất là 4."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "s = input().strip()\n"
            "tong = 0\n"
            "chuoi = 0\n"
            "dai_nhat = 0\n"
            "for ch in s:\n"
            "    if ch == 'V':\n"
            "        chuoi = chuoi + 1\n"
            "        tong = tong + chuoi\n"
            "        if chuoi > dai_nhat:\n"
            "            dai_nhat = chuoi\n"
            "    else:\n"
            "        chuoi = 0\n"
            "print(tong, dai_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7\nVVTVVVT", 1),
            ("5\nTVVVV", 1),
            ("1\nV", 1),
            ("4\nTTTT", 1),
            ("10\nVTVTVTVTVT", 2),
            ("12\nVVVVTTVVVVVV", 2),
            ("20\nTVVTVVVTVVVVTVVVVVTV", 2),
            ("50\n" + "V" * 50, 2),
            ("1000\n" + ("VVVTVVTVVV" * 100), 2),
            ("20000\n" + ("VVVVVTVVVV" * 2000), 2),
        ],
    },
    # 3. MP026
    {
        "id": "MP026",
        "title": "Trò chơi chọn thẻ ở hai đầu",
        "filename": "HAIDAUHANG.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Giờ ngoại khóa tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, An và Bình chơi trò rút thẻ số trên bàn gỗ. "
            "Một hàng thẻ bìa màu ghi điểm thưởng được xếp thẳng trước mặt hai bạn. "
            "Hai người chơi luân phiên nhau, An luôn mở màn lượt đầu tiên. "
            "Mỗi lượt, người tới phiên chỉ nhìn vào hai lá thẻ ở tận cùng bên trái và bên phải hàng còn lại rồi chọn lá điểm cao hơn. "
            "Khi rút hết thẻ, hai bạn muốn so sánh tổng điểm cuối cùng của mỗi người."
        ),
        "requirement": (
            "Cho một hàng gồm N thẻ số có giá trị lần lượt từ trái sang phải là a_1, a_2, ..., a_N. "
            "An và Bình luân phiên rút thẻ (An đi trước) cho đến khi hết thẻ. "
            "Ở mỗi lượt, người chơi lấy thẻ có giá trị lớn hơn trong hai thẻ ở đầu trái và đầu phải của đoạn thẻ còn lại "
            "(nếu hai thẻ ở hai đầu bằng nhau hoặc chỉ còn một thẻ thì lấy thẻ ở đầu trái). "
            "Hãy tính tổng điểm của An và tổng điểm của Bình sau khi trò chơi kết thúc."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Gồm hai dòng: dòng thứ nhất ghi tổng điểm của An; dòng thứ hai ghi tổng điểm của Bình."
        ),
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4\n4 1 2 10",
                "explanation": (
                    "Lượt một An so sánh 4 và 10 nên lấy 10, hàng còn [4, 1, 2]. "
                    "Lượt hai Bình so sánh 4 và 2 nên lấy 4, hàng còn [1, 2]. "
                    "Lượt ba An lấy 2 và lượt cuối Bình lấy 1; chung cuộc An được 10 + 2 = 12 điểm còn Bình được 4 + 1 = 5 điểm."
                ),
            },
            {
                "input": "5\n7 3 8 5 7",
                "explanation": (
                    "Đầu tiên hai đầu đều là 7 nên An lấy thẻ 7 bên trái, kế đó Bình so sánh 3 và 7 nên lấy 7 bên phải. "
                    "Tiếp theo An so sánh 3 và 5 nên lấy 5, Bình so sánh 3 và 8 nên lấy 8, cuối cùng An lấy thẻ 3. "
                    "Tổng điểm An đạt 7 + 5 + 3 = 15 và Bình đạt 7 + 8 = 15."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "trai = 0\n"
            "phai = n - 1\n"
            "diem_an = 0\n"
            "diem_binh = 0\n"
            "luot_an = True\n"
            "while trai <= phai:\n"
            "    if a[trai] >= a[phai]:\n"
            "        chon = a[trai]\n"
            "        trai = trai + 1\n"
            "    else:\n"
            "        chon = a[phai]\n"
            "        phai = phai - 1\n"
            "    if luot_an:\n"
            "        diem_an = diem_an + chon\n"
            "        luot_an = False\n"
            "    else:\n"
            "        diem_binh = diem_binh + chon\n"
            "        luot_an = True\n"
            "print(diem_an)\n"
            "print(diem_binh)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\n4 1 2 10", 1),
            ("5\n7 3 8 5 7", 1),
            ("2\n9 15", 1),
            ("6\n1 2 3 4 5 6", 1),
            ("7\n10 20 30 40 30 20 10", 2),
            ("8\n5 5 5 5 5 5 5 5", 2),
            ("10\n100 1 99 2 98 3 97 4 96 5", 2),
            ("15\n12 45 7 88 23 56 91 34 67 19 82 41 15 63 29", 2),
            ("1000\n" + " ".join(str((i * 37) % 1000 + 1) for i in range(1000)), 2),
            ("20000\n" + " ".join(str((i * 997 + 13) % 1000000 + 1) for i in range(20000)), 2),
        ],
    },
    # 4. MP027
    {
        "id": "MP027",
        "title": "Robot gom rác trên đường phố",
        "filename": "ROBOTRAC.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong dự án công nghệ xanh ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, nhóm học sinh thử nghiệm chú robot dọn rác dọc tuyến đường ven biển. "
            "Con đường thẳng có nhiều điểm tập kết rác mà robot phải đi qua theo đúng thứ tự từ đầu đến cuối. "
            "Khoang chứa sau lưng robot chỉ đựng được khối lượng tối đa cố định. "
            "Mỗi khi điểm kế tiếp làm thùng không đủ chỗ, robot quay về trạm đổ sạch rồi mới gom tiếp. "
            "Các em cần đếm tổng số chuyến đổ rác để dọn sạch toàn tuyến."
        ),
        "requirement": (
            "Một robot có thùng rác sức chứa tối đa C kg đi lần lượt qua N điểm gom rác đánh số từ 1 đến N, tại điểm thứ i có a_i kg rác (1 <= a_i <= C). "
            "Ban đầu thùng rác rỗng. Khi đến điểm i, nếu lượng rác hiện có trong thùng cộng thêm a_i vượt quá C, "
            "robot phải quay về trạm đổ sạch thùng (tính 1 chuyến đổ rác) rồi mới thu gom hết a_i kg rác tại điểm i vào thùng rỗng; "
            "ngược lại robot thu gom trực tiếp a_i kg rác vào thùng. "
            "Sau khi thu gom xong điểm thứ N, robot quay về trạm đổ nốt phần rác đang mang trong thùng (tính thêm 1 chuyến). "
            "Hãy đếm tổng số chuyến đổ rác robot cần thực hiện."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và C cách nhau bởi một dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số chuyến đổ rác cần thực hiện."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= C <= 10^9; 1 <= a_i <= C.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; 1 <= C <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= C <= 10^9.",
        ],
        "examples": [
            {
                "input": "4 10\n4 5 3 6",
                "explanation": (
                    "Robot gom điểm 1 được 4 kg rồi gom thêm điểm 2 thành 9 kg, chưa vượt quá sức chứa 10 kg. "
                    "Tới điểm 3 có 3 kg thì 9 + 3 = 12 vượt quá 10 nên robot quay về đổ chuyến thứ nhất rồi mới gom 3 kg ở điểm 3. "
                    "Điểm 4 thêm 6 kg thành 9 kg vừa đủ thùng, cuối cùng robot về trạm đổ chuyến thứ hai nên tổng cộng cần 2 chuyến."
                ),
            },
            {
                "input": "5 7\n5 4 3 6 2",
                "explanation": (
                    "Điểm 1 có 5 kg, sang điểm 2 thêm 4 kg sẽ thành 9 vượt quá 7 nên phải đổ chuyến 1 rồi lấy 4 kg. "
                    "Điểm 3 thêm 3 kg vừa khít 7 kg; tới điểm 4 có 6 kg vượt quá 7 nên đổ chuyến 2 rồi lấy 6 kg. "
                    "Sang điểm 5 thêm 2 kg vượt 7 nên đổ chuyến 3 rồi lấy 2 kg, kết thúc hành trình đổ nốt chuyến 4."
                ),
            },
        ],
        "solution": (
            "n, c = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "chuyen = 1\n"
            "dang_chua = 0\n"
            "for x in a:\n"
            "    if dang_chua + x > c:\n"
            "        chuyen = chuyen + 1\n"
            "        dang_chua = x\n"
            "    else:\n"
            "        dang_chua = dang_chua + x\n"
            "print(chuyen)"
        ),
        "starterCode": (
            "n, c = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4 10\n4 5 3 6", 1),
            ("5 7\n5 4 3 6 2", 1),
            ("1 5\n5", 1),
            ("6 10\n10 10 10 10 10 10", 1),
            ("6 20\n3 4 5 2 3 3", 2),
            ("8 15\n7 8 6 9 5 10 4 11", 2),
            ("10 100\n25 25 25 25 50 50 30 40 30 100", 2),
            ("12 1000000000\n300000000 400000000 500000000 500000000 200000000 800000000 1000000000 1 999999999 500000000 500000000 1", 2),
            ("500 1000\n" + " ".join(str((i * 73) % 500 + 1) for i in range(500)), 2),
            ("20000 100000\n" + " ".join(str((i * 197 + 11) % 30000 + 1) for i in range(20000)), 2),
        ],
    },
    # 5. MP028
    {
        "id": "MP028",
        "title": "Sự phát triển của đàn ong mật",
        "filename": "DANONGMAT.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuyến tham quan trang trại tại xã Hòa Phú xã Hòa Vang, các bạn lớp Năm được bác nuôi ong giới thiệu một thùng ong mật khỏe mạnh. "
            "Nhờ mùa hoa rừng nở rộ quanh đồi, đàn ong sinh sản cực nhanh vào mỗi cuối tuần. "
            "Cứ hết một tuần, số ong trong đàn tăng lên đúng gấp đôi so với đầu tuần. "
            "Ngay sau đó, luôn có một lượng ong cố định tách đàn bay đi dựng tổ mới. "
            "Bác chủ trại muốn biết cần đợi tối thiểu bao nhiêu tuần để đàn ong chạm quy mô mong muốn."
        ),
        "requirement": (
            "Ban đầu đàn ong có A con. Sau mỗi tuần, số ong trong đàn tăng gấp đôi, ngay sau đó có đúng B con tách đàn bay đi (biết A > B). "
            "Hãy tìm số tuần ít nhất để số lượng ong trong đàn đạt ít nhất M con."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương A, B và M cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số tuần ít nhất cần thiết để đàn ong đạt từ M con trở lên."
        ),
        "constraints": "2 <= A <= 10^9; 1 <= B < A; 1 <= M <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A <= 10^3; 1 <= M <= 10^6.",
            "Subtest 2 (60%): 2 <= A <= 10^9; 1 <= M <= 10^15.",
        ],
        "examples": [
            {
                "input": "10 4 30",
                "explanation": (
                    "Kết thúc tuần thứ nhất, 10 con ong tăng gấp đôi thành 20 con rồi 4 con tách đàn nên còn 16 con. "
                    "Hết tuần thứ hai, 16 con nhân đôi lên 32 con và giảm đi 4 con còn 28 con, vẫn chưa tới mốc 30. "
                    "Sang hết tuần thứ ba, đàn đạt 28 * 2 - 4 = 52 con vượt mốc 30 nên cần tối thiểu 3 tuần."
                ),
            },
            {
                "input": "5 3 20",
                "explanation": (
                    "Sau tuần một số ong là 5 * 2 - 3 = 7 con, sau tuần hai là 7 * 2 - 3 = 11 con. "
                    "Hết tuần ba đàn lên 11 * 2 - 3 = 19 con và hết tuần bốn đạt 19 * 2 - 3 = 35 con. "
                    "Do đó cần ít nhất 4 tuần để đàn ong có từ 20 con trở lên."
                ),
            },
        ],
        "solution": (
            "a, b, m = map(int, input().split())\n"
            "tuan = 0\n"
            "so_ong = a\n"
            "while so_ong < m:\n"
            "    so_ong = so_ong * 2 - b\n"
            "    tuan = tuan + 1\n"
            "print(tuan)"
        ),
        "starterCode": (
            "a, b, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 4 30", 1),
            ("5 3 20", 1),
            ("15 5 10", 1),
            ("2 1 100", 1),
            ("100 99 1000000", 2),
            ("50 20 1000000000", 2),
            ("1000000 999999 1000000000000", 2),
            ("1000000000 999999999 1000000000000000", 2),
            ("1000000000 1 1000000000000000", 2),
            ("2 1 1000000000000000", 2),
        ],
    },
    # 6. MP029
    {
        "id": "MP029",
        "title": "Chiến thuật trò chơi hai đống sỏi",
        "filename": "NIMHAIDONG.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": True,
        "story": (
            "Cuối tuần bên bãi biển Non Nước phường Ngũ Hành Sơn, hai anh em An và Bình xếp sỏi trắng thành hai đống để thi tài trí tuệ. "
            "Hai bạn luân phiên chọn đúng một đống rồi nhặt ra bao nhiêu viên tùy thích, ít nhất một viên mỗi lượt. "
            "Ai nhặt viên sỏi cuối cùng sẽ chiến thắng, và An luôn đi nước đầu tiên. "
            "Cả hai đều suy tính chặt chẽ không hề mắc sai lầm trong suốt ván đấu. "
            "Em hãy dự đoán người thắng cuộc và nước bốc mở màn của An nếu An chắc thắng."
        ),
        "requirement": (
            "Có hai đống sỏi chứa A viên và B viên. An và Bình luân phiên đi (An đi trước). "
            "Mỗi lượt, người chơi chọn một trong hai đống và bốc đi một số lượng viên sỏi nguyên dương bất kỳ (không vượt quá số sỏi hiện có của đống đó). "
            "Người bốc được viên sỏi cuối cùng là người chiến thắng. Giả sử cả hai bạn đều chơi tối ưu. "
            "Nếu Bình chắc chắn thắng, in ra chuỗi BINH THANG. "
            "Nếu An chắc chắn thắng, in ra chuỗi AN THANG X trong đó X là số viên sỏi An phải bốc ở nước đi đầu tiên để đảm bảo chiến thắng."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương A và B cách nhau bởi một dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất ghi BINH THANG hoặc AN THANG X theo đúng yêu cầu bài toán."
        ),
        "constraints": "1 <= A, B <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B <= 10^15.",
        ],
        "examples": [
            {
                "input": "10 6",
                "explanation": (
                    "Hai đống sỏi đang chênh lệch nhau 4 viên nên An nắm chắc lợi thế khi đi trước. "
                    "Ở lượt mở màn, An bốc đúng 4 viên từ đống 10 viên để đưa hai đống về trạng thái cân bằng cùng có 6 viên. "
                    "Từ đó về sau hễ Bình bốc bao nhiêu viên ở đống này thì An bốc bấy nhiêu viên ở đống kia nên An chắc thắng."
                ),
            },
            {
                "input": "8 8",
                "explanation": (
                    "Ngay từ lúc bắt đầu, hai đống sỏi đã có số lượng hoàn toàn bằng nhau là 8 viên. "
                    "Dù An chọn bốc bao nhiêu viên ở một đống bất kỳ, Bình chỉ việc bốc số viên tương ứng ở đống còn lại để luôn là người lấy viên cuối cùng. "
                    "Do vậy Bình chắc chắn giành chiến thắng."
                ),
            },
        ],
        "solution": (
            "a, b = map(int, input().split())\n"
            "if a == b:\n"
            "    print('BINH THANG')\n"
            "elif a > b:\n"
            "    print('AN THANG', a - b)\n"
            "else:\n"
            "    print('AN THANG', b - a)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 6", 1),
            ("8 8", 1),
            ("1 1", 1),
            ("12 25", 1),
            ("100000 99999", 2),
            ("500000000000 500000000000", 2),
            ("1000000000000 1", 2),
            ("123456789012345 987654321098765", 2),
            ("1000000000000000 1000000000000000", 2),
            ("1000000000000000 999999999999999", 2),
        ],
    },
    # 7. LH024
    {
        "id": "LH024",
        "title": "Diện tích lối đi quanh vườn hoa",
        "filename": "LOIDIVUON.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuẩn bị chào đón ngày khai giảng, Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê cải tạo mảnh vườn hoa cúc hình chữ nhật nằm giữa sân trước. "
            "Để học sinh có thể đi dạo ngắm hoa mà không giẫm lên thảm cỏ non, nhà trường lát thêm một lối đi bằng gạch đá mài chạy bao quanh trọn vẹn bên ngoài cả bốn phía mảnh vườn. "
            "Chiều rộng của lối đi được thiết kế đều nhau ở mọi cạnh cho cân đối và đẹp mắt. "
            "Thầy quản trị muốn tính chính xác diện tích phần lối đi mới xây để đặt mua đủ số gạch."
        ),
        "requirement": (
            "Cho mảnh vườn hình chữ nhật có chiều dài A mét và chiều rộng B mét. "
            "Người ta xây thêm một lối đi rộng đều W mét bao quanh sát bên ngoài cả bốn cạnh của mảnh vườn. "
            "Hãy tính diện tích phần lối đi đó (đơn vị mét vuông)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương A, B và W cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là diện tích phần lối đi (mét vuông)."
        ),
        "constraints": "1 <= A, B, W <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, W <= 100.",
            "Subtest 2 (60%): 1 <= A, B, W <= 10^4.",
        ],
        "examples": [
            {
                "input": "10 6 2",
                "explanation": (
                    "Mảnh vườn bên trong có diện tích 10 * 6 = 60 mét vuông. "
                    "Khi mở rộng thêm lối đi rộng 2 mét ở mỗi phía, hình chữ nhật bao ngoài dài 10 + 4 = 14 mét và rộng 6 + 4 = 10 mét, diện tích 140 mét vuông. "
                    "Lấy diện tích toàn phần trừ đi phần vườn, ta thu được diện tích lối đi là 140 - 60 = 80 mét vuông."
                ),
            },
            {
                "input": "5 4 1",
                "explanation": (
                    "Phần vườn có diện tích 5 * 4 = 20 mét vuông, còn khung chữ nhật bao ngoài lối đi có kích thước 7 * 6 = 42 mét vuông. "
                    "Hiệu hai diện tích là 42 - 20 = 22 mét vuông chính là diện tích lối đi bao quanh."
                ),
            },
        ],
        "solution": (
            "a, b, w = map(int, input().split())\n"
            "dai_ngoai = a + 2 * w\n"
            "rong_ngoai = b + 2 * w\n"
            "dien_tich = dai_ngoai * rong_ngoai - a * b\n"
            "print(dien_tich)"
        ),
        "starterCode": (
            "a, b, w = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 6 2", 1),
            ("5 4 1", 1),
            ("1 1 1", 1),
            ("20 15 3", 1),
            ("100 50 10", 2),
            ("250 120 15", 2),
            ("1000 1000 1", 2),
            ("5000 3000 200", 2),
            ("9999 8888 777", 2),
            ("10000 10000 10000", 2),
        ],
    },
    # 8. LH025
    {
        "id": "LH025",
        "title": "Tìm tọa độ góc vườn còn thiếu",
        "filename": "DINHTHUTU.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Giờ thực hành địa lý, nhóm học sinh Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê lập bản đồ lưới cho khu vườn sinh thái hình chữ nhật của trường. "
            "Các hàng rào của khu vườn chạy song song với hai trục tọa độ trên giấy kẻ ô. "
            "Kiểm tra lại tờ ghi chép, bạn Minh thấy góc giấy bị nhòe mực làm mất tọa độ đúng một chiếc cọc góc. "
            "May mắn là tọa độ ba chiếc cọc góc còn lại vẫn rõ nét. "
            "Em hãy giúp nhóm khôi phục tọa độ góc vườn thứ tư."
        ),
        "requirement": (
            "Trên mặt phẳng lưới tọa độ nguyên không âm, cho tọa độ của ba đỉnh (x1, y1), (x2, y2), (x3, y3) "
            "của một hình chữ nhật có các cạnh song song với hai trục tọa độ. "
            "Hãy tìm tọa độ (x4, y4) của đỉnh thứ tư còn thiếu."
        ),
        "inputDesc": (
            "Gồm ba dòng, mỗi dòng chứa hai số nguyên không âm là tọa độ x và y của một đỉnh hình chữ nhật cách nhau bởi một dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên không âm x4 và y4 cách nhau bởi một dấu cách."
        ),
        "constraints": "0 <= x1, y1, x2, y2, x3, y3 <= 10^5; dữ liệu luôn tạo thành ba đỉnh hợp lệ của một hình chữ nhật có diện tích dương.",
        "subtests": [
            "Subtest 1 (40%): 0 <= x_i, y_i <= 100.",
            "Subtest 2 (60%): 0 <= x_i, y_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "2 3\n2 8\n7 3",
                "explanation": (
                    "Trong ba hoành độ 2, 2, 7 thì giá trị 2 xuất hiện đủ hai lần nên đỉnh còn lại phải có hoành độ 7. "
                    "Tương tự, giữa ba tung độ 3, 8, 3 thì giá trị 3 lặp hai lần nên tung độ còn thiếu là 8. "
                    "Ghép lại ta tìm được đỉnh thứ tư nằm tại tọa độ (7, 8)."
                ),
            },
            {
                "input": "10 5\n4 9\n4 5",
                "explanation": (
                    "Hoành độ 4 đã xuất hiện ở hai đỉnh nên hoành độ còn thiếu của đỉnh thứ tư bằng 10. "
                    "Tung độ 5 đã có ở hai đỉnh nên tung độ cần tìm bằng 9, cho ta tọa độ (10, 9)."
                ),
            },
        ],
        "solution": (
            "x1, y1 = map(int, input().split())\n"
            "x2, y2 = map(int, input().split())\n"
            "x3, y3 = map(int, input().split())\n"
            "if x1 == x2:\n"
            "    x4 = x3\n"
            "elif x1 == x3:\n"
            "    x4 = x2\n"
            "else:\n"
            "    x4 = x1\n"
            "if y1 == y2:\n"
            "    y4 = y3\n"
            "elif y1 == y3:\n"
            "    y4 = y2\n"
            "else:\n"
            "    y4 = y1\n"
            "print(x4, y4)"
        ),
        "starterCode": (
            "x1, y1 = map(int, input().split())\n"
            "x2, y2 = map(int, input().split())\n"
            "x3, y3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 3\n2 8\n7 3", 1),
            ("10 5\n4 9\n4 5", 1),
            ("0 0\n0 1\n1 1", 1),
            ("50 20\n80 20\n80 90", 1),
            ("120 350\n120 800\n900 800", 2),
            ("500 500\n1200 500\n500 10", 2),
            ("10000 20000\n30000 40000\n10000 40000", 2),
            ("0 100000\n100000 0\n0 0", 2),
            ("77777 12345\n77777 99999\n54321 12345", 2),
            ("100000 100000\n99999 100000\n99999 99999", 2),
        ],
    },
    # 9. LH026
    {
        "id": "LH026",
        "title": "Vùng đất cao nhất trên bản đồ lưới",
        "filename": "OVUONG2X2.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Câu lạc bộ Khoa học Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê khảo sát mô hình địa hình đồi núi dạng lưới ô vuông. "
            "Mỗi ô trên bản đồ ghi một con số dương thể hiện độ cao trung bình của khu vực đó. "
            "Nhóm dự định đặt một trạm quan sát gió hình vuông chiếm trọn bốn ô kề nhau theo kiểu hai hàng hai cột. "
            "Trạm cần đặt tại nơi có tổng độ cao bốn ô lớn nhất để đón gió thoáng nhất. "
            "Em hãy tìm tổng độ cao lớn nhất của một vùng vuông hai nhân hai."
        ),
        "requirement": (
            "Cho bảng lưới số gồm M hàng và N cột, mỗi ô ghi một số nguyên dương biểu thị độ cao. "
            "Hãy tìm tổng lớn nhất của một hình vuông con kích thước 2 x 2 (gồm 4 ô liền kề) nằm hoàn toàn bên trong bảng."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương M và N cách nhau bởi một dấu cách. "
            "Trong M dòng tiếp theo, mỗi dòng chứa N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng lớn nhất của một hình vuông con kích thước 2 x 2."
        ),
        "constraints": "2 <= M, N <= 100; 1 <= a_{i,j} <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 15.",
            "Subtest 2 (60%): 2 <= M, N <= 100.",
        ],
        "examples": [
            {
                "input": "3 3\n1 4 2\n5 8 3\n2 6 9",
                "explanation": (
                    "Bảng 3 x 3 chứa tất cả bốn hình vuông con 2 x 2 với các tổng lần lượt là 1 + 4 + 5 + 8 = 18, "
                    "4 + 2 + 8 + 3 = 17, 5 + 8 + 2 + 6 = 21 và 8 + 3 + 6 + 9 = 26. "
                    "So sánh bốn vùng này, tổng lớn nhất đạt được là 26 ở góc dưới bên phải."
                ),
            },
            {
                "input": "2 4\n7 3 5 6\n2 9 4 1",
                "explanation": (
                    "Với 2 hàng và 4 cột có ba hình vuông con 2 x 2 nằm ngang kề nhau. "
                    "Tổng của từng hình vuông từ trái sang phải lần lượt là 7 + 3 + 2 + 9 = 21, 3 + 5 + 9 + 4 = 21 và 5 + 6 + 4 + 1 = 16. "
                    "Giá trị lớn nhất trong ba tổng này là 21."
                ),
            },
        ],
        "solution": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for i in range(m):\n"
            "    hang = list(map(int, input().split()))\n"
            "    bang.append(hang)\n"
            "lon_nhat = 0\n"
            "for r in range(m - 1):\n"
            "    for c in range(n - 1):\n"
            "        tong = bang[r][c] + bang[r][c + 1] + bang[r + 1][c] + bang[r + 1][c + 1]\n"
            "        if tong > lon_nhat:\n"
            "            lon_nhat = tong\n"
            "print(lon_nhat)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for i in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 3\n1 4 2\n5 8 3\n2 6 9", 1),
            ("2 4\n7 3 5 6\n2 9 4 1", 1),
            ("2 2\n10 20\n30 40", 1),
            ("4 3\n9 1 2\n8 7 3\n1 2 9\n4 5 8", 1),
            ("4 4\n5 5 5 5\n5 9 9 5\n5 9 9 5\n5 5 5 5", 2),
            ("5 5\n1 2 3 4 5\n6 7 8 9 10\n11 12 13 14 15\n16 17 18 19 20\n21 22 23 24 25", 2),
            ("3 6\n100 1 1 1 50 60\n200 1 1 1 70 80\n1 1 1 1 90 100", 2),
            ("10 10\n" + "\n".join(" ".join(str((r * 13 + c * 7) % 100 + 1) for c in range(10)) for r in range(10)), 2),
            ("30 30\n" + "\n".join(" ".join(str((r * 31 + c * 17) % 10000 + 1) for c in range(30)) for r in range(30)), 2),
            ("50 50\n" + "\n".join(" ".join(str((r * 97 + c * 53) % 100000 + 1) for c in range(50)) for r in range(50)), 2),
        ],
    },
    # 10. LH027
    {
        "id": "LH027",
        "title": "Tổng hai đường chéo bảng số vuông",
        "filename": "TONGHAICHEO.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Tiết toán vui tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê mở ra với trò giải mã tấm bảng ô vuông kỳ diệu. "
            "Cô giáo điền vào từng ô một số tự nhiên ngay ngắn theo hàng và cột bằng nhau. "
            "Hai đội chơi cần tính riêng tổng điểm trên hai tuyến xuyên chéo của bảng: một tuyến nối góc trên trái xuống dưới phải, tuyến kia nối góc trên phải xuống dưới trái. "
            "Đội tính nhanh và đúng cả hai tổng sẽ mở được hộp quà bí mật. "
            "Em hãy tính đồng thời hai tổng đường chéo ấy."
        ),
        "requirement": (
            "Cho bảng số vuông kích thước N x N gồm các số nguyên không âm. "
            "Đường chéo chính gồm các ô có chỉ số (i, i) từ góc trên trái đến góc dưới phải; "
            "đường chéo phụ gồm các ô có chỉ số (i, N - 1 - i) từ góc trên phải đến góc dưới trái (theo chỉ số từ 0 đến N - 1). "
            "Hãy tính tổng các phần tử trên đường chéo chính và tổng các phần tử trên đường chéo phụ."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Trong N dòng tiếp theo, mỗi dòng chứa N số nguyên không âm cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Gồm hai dòng: dòng thứ nhất ghi tổng các phần tử trên đường chéo chính; dòng thứ hai ghi tổng các phần tử trên đường chéo phụ."
        ),
        "constraints": "1 <= N <= 100; 0 <= a_{i,j} <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 15.",
            "Subtest 2 (60%): 1 <= N <= 100.",
        ],
        "examples": [
            {
                "input": "3\n2 5 8\n1 4 7\n6 3 9",
                "explanation": (
                    "Đường chéo chính đi qua ba số 2, 4 và 9 nên có tổng 2 + 4 + 9 = 15. "
                    "Đường chéo phụ đi qua ba số 8, 4 và 6 nên có tổng 8 + 4 + 6 = 18. "
                    "Lưu ý ô giữa mang số 4 được tính vào cả hai đường chéo."
                ),
            },
            {
                "input": "2\n10 3\n5 12",
                "explanation": (
                    "Bảng vuông cỡ 2 x 2 có đường chéo chính gồm hai số 10 và 12, tổng bằng 22. "
                    "Đường chéo phụ gồm hai số 3 và 5 nên tổng bằng 8."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "chinh = 0\n"
            "phu = 0\n"
            "for i in range(n):\n"
            "    hang = list(map(int, input().split()))\n"
            "    chinh = chinh + hang[i]\n"
            "    phu = phu + hang[n - 1 - i]\n"
            "print(chinh)\n"
            "print(phu)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "bang = []\n"
            "for i in range(n):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3\n2 5 8\n1 4 7\n6 3 9", 1),
            ("2\n10 3\n5 12", 1),
            ("1\n42", 1),
            ("4\n1 2 3 4\n5 6 7 8\n9 10 11 12\n13 14 15 16", 1),
            ("5\n10 0 0 0 5\n0 20 0 15 0\n0 0 30 0 0\n0 25 0 40 0\n35 0 0 0 50", 2),
            ("6\n" + "\n".join(" ".join(str((r + 1) * (c + 2)) for c in range(6)) for r in range(6)), 2),
            ("10\n" + "\n".join(" ".join(str((r * 11 + c * 3) % 50) for c in range(10)) for r in range(10)), 2),
            ("25\n" + "\n".join(" ".join(str((r * 29 + c * 13) % 1000) for c in range(25)) for r in range(25)), 2),
            ("50\n" + "\n".join(" ".join(str((r * 41 + c * 19) % 10000) for c in range(50)) for r in range(50)), 2),
            ("100\n" + "\n".join(" ".join(str((r * 101 + c * 37) % 100000) for c in range(100)) for r in range(100)), 2),
        ],
    },
    # 11. LH028
    {
        "id": "LH028",
        "title": "Bóng đèn sáng đúng một lần trên bảng lớn",
        "filename": "DENSANGDON.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đêm lễ hội ánh sáng dọc bờ đông sông Hàn, màn hình đèn cỡ lớn tạo thành lưới ô vuông khổng lồ với hàng tỷ bóng ban đầu cùng tắt. "
            "Kỹ sư điều khiển thực hiện liên tiếp hai lệnh đảo đèn cho hai khung hình chữ nhật theo tọa độ hàng và cột. "
            "Bóng chỉ thuộc một khung sẽ chuyển sang sáng, còn bóng ở phần chồng lấp bị đảo hai lần nên lại tắt tối. "
            "Nhóm học sinh Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê muốn đếm nhanh số bóng sáng sau hai lệnh."
        ),
        "requirement": (
            "Trên lưới ô vuông vô hạn đánh số hàng và cột bằng các số nguyên dương, cho hai vùng hình chữ nhật: "
            "vùng thứ nhất gồm các ô (r, c) thỏa mãn r1 <= r <= r2 và c1 <= c <= c2; "
            "vùng thứ hai gồm các ô (r, c) thỏa mãn r3 <= r <= r4 và c3 <= c <= c4. "
            "Hãy đếm số ô nằm trong ĐÚNG MỘT trong hai vùng hình chữ nhật đó (tức thuộc vùng 1 hoặc thuộc vùng 2, nhưng không thuộc đồng thời cả hai vùng)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa bốn số nguyên dương r1, c1, r2, c2 cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa bốn số nguyên dương r3, c3, r4, c4 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số ô nằm trong đúng một trong hai vùng hình chữ nhật."
        ),
        "constraints": "1 <= r1 <= r2 <= 10^9; 1 <= c1 <= c2 <= 10^9; 1 <= r3 <= r4 <= 10^9; 1 <= c3 <= c4 <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= r1, c1, r2, c2, r3, c3, r4, c4 <= 1000.",
            "Subtest 2 (60%): 1 <= r1, c1, r2, c2, r3, c3, r4, c4 <= 10^9.",
        ],
        "examples": [
            {
                "input": "1 1 3 4\n2 3 4 5",
                "explanation": (
                    "Vùng thứ nhất có 3 hàng và 4 cột nên chứa 12 ô; vùng thứ hai có 3 hàng và 3 cột nên chứa 9 ô. "
                    "Phần giao của hai vùng gồm các hàng 2 đến 3 và các cột 3 đến 4, tức 2 * 2 = 4 ô bị chồng lên nhau. "
                    "Số ô chỉ thuộc đúng một vùng là 12 + 9 - 2 * 4 = 13 ô."
                ),
            },
            {
                "input": "1 1 2 3\n5 5 6 6",
                "explanation": (
                    "Vùng thứ nhất chứa 2 * 3 = 6 ô và vùng thứ hai chứa 2 * 2 = 4 ô. "
                    "Hai vùng hoàn toàn tách rời nhau nên không có ô chung nào. "
                    "Tổng số ô nằm trong đúng một vùng bằng 6 + 4 = 10 ô."
                ),
            },
        ],
        "solution": (
            "r1, c1, r2, c2 = map(int, input().split())\n"
            "r3, c3, r4, c4 = map(int, input().split())\n"
            "s1 = (r2 - r1 + 1) * (c2 - c1 + 1)\n"
            "s2 = (r4 - r3 + 1) * (c4 - c3 + 1)\n"
            "trai_r = max(r1, r3)\n"
            "phai_r = min(r2, r4)\n"
            "trai_c = max(c1, c3)\n"
            "phai_c = min(c2, c4)\n"
            "giao = 0\n"
            "if trai_r <= phai_r and trai_c <= phai_c:\n"
            "    giao = (phai_r - trai_r + 1) * (phai_c - trai_c + 1)\n"
            "print(s1 + s2 - 2 * giao)"
        ),
        "starterCode": (
            "r1, c1, r2, c2 = map(int, input().split())\n"
            "r3, c3, r4, c4 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 1 3 4\n2 3 4 5", 1),
            ("1 1 2 3\n5 5 6 6", 1),
            ("2 2 5 5\n2 2 5 5", 1),
            ("1 1 10 10\n3 3 7 7", 1),
            ("1 1 100 100\n100 100 200 200", 2),
            ("1 1 1000000 1000000\n500001 500001 1500000 1500000", 2),
            ("1 1 1000000000 1000000000\n1 1 500000000 1000000000", 2),
            ("100 200 500000000 600000000\n600000000 700000000 900000000 1000000000", 2),
            ("1 1 1000000000 1000000000\n2 2 999999999 999999999", 2),
            ("12345 67890 800000000 900000000\n400000000 500000000 1000000000 1000000000", 2),
        ],
    },
    # 12. LH029
    {
        "id": "LH029",
        "title": "Lắp cột đèn đều quanh sân vận động",
        "filename": "COTDENSAN.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sân vận động Hòa Xuân ở phường Cẩm Lệ chuẩn bị nâng cấp hệ thống chiếu sáng bao quanh bốn cạnh đường chạy hình chữ nhật rộng lớn. "
            "Ban quản lý yêu cầu tại cả bốn góc sân đều phải dựng cột đèn cố định để đảm bảo ánh sáng tỏa đều. "
            "Khoảng cách dọc theo mép sân giữa hai cột đèn kề nhau bất kỳ phải bằng nhau và là một số nguyên mét lớn nhất có thể để tiết kiệm chi phí lắp đặt. "
            "Nhóm học sinh yêu thích hình học muốn tính xem cần chuẩn bị ít nhất bao nhiêu cột đèn."
        ),
        "requirement": (
            "Một sân vận động hình chữ nhật có chiều dài L mét và chiều rộng W mét. "
            "Người ta cần lắp các cột đèn dọc theo cả bốn cạnh viền của sân sao cho tại bốn góc đều có cột đèn "
            "và khoảng cách giữa hai cột đèn liên tiếp bất kỳ dọc theo chu vi đều bằng nhau là D mét (D là số nguyên dương lớn nhất có thể). "
            "Hãy tính số lượng cột đèn ít nhất cần lắp."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương L và W cách nhau bởi một dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số cột đèn ít nhất cần lắp quanh sân."
        ),
        "constraints": "1 <= L, W <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L, W <= 10^4.",
            "Subtest 2 (60%): 1 <= L, W <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 4",
                "explanation": (
                    "Khoảng cách nguyên lớn nhất vừa chia hết 6 vừa chia hết 4 là 2 mét để bốn góc đều có cột đèn. "
                    "Chu vi của sân hình chữ nhật bằng 2 * (6 + 4) = 20 mét. "
                    "Chia đều chu vi 20 mét cho khoảng cách 2 mét, ta cần ít nhất 20 // 2 = 10 cột đèn."
                ),
            },
            {
                "input": "15 6",
                "explanation": (
                    "Khoảng cách nguyên lớn nhất vừa chia hết 15 vừa chia hết 6 là 3 mét để bốn góc sân đều có cột đèn. "
                    "Chu vi của sân hình chữ nhật bằng 2 * (15 + 6) = 42 mét. "
                    "Chia đều chu vi 42 mét cho khoảng cách 3 mét, số cột đèn ít nhất cần lắp là 42 // 3 = 14 cột."
                ),
            },
        ],
        "solution": (
            "l, w = map(int, input().split())\n"
            "x = l\n"
            "y = w\n"
            "while y != 0:\n"
            "    du = x % y\n"
            "    x = y\n"
            "    y = du\n"
            "so_cot = 2 * (l + w) // x\n"
            "print(so_cot)"
        ),
        "starterCode": (
            "l, w = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 4", 1),
            ("15 6", 1),
            ("1 1", 1),
            ("100 100", 1),
            ("1000 750", 2),
            ("123456 789012", 2),
            ("1000000000 500000000", 2),
            ("1000000000 999999999", 2),
            ("999999937 999999929", 2),
            ("840000000 630000000", 2),
        ],
    },
    # 13. TU023
    {
        "id": "TU023",
        "title": "Chia bánh tạo chênh lệch lớn nhất",
        "filename": "CHIABANH.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Hội chợ ẩm thực cuối học kỳ tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê bày ra một khay bánh nướng thơm lừng với độ ngon khác nhau. "
            "Ban tổ chức muốn chia toàn bộ số bánh vào đúng hai giỏ theo số lượng định sẵn để mang tới hai gian hàng thử nghiệm trò chơi đoán điểm. "
            "Cô phụ trách đố cả lớp tìm cách phân chia sao cho sự chênh lệch tổng độ ngon giữa hai giỏ đạt mức cách biệt lớn nhất có thể. "
            "Mỗi chiếc bánh phải đặt trọn vào một trong hai giỏ và không được cắt nhỏ."
        ),
        "requirement": (
            "Cho N chiếc bánh với điểm độ ngon lần lượt là a_1, a_2, ..., a_N và một số nguyên dương K (1 <= K < N). "
            "Hãy chia N chiếc bánh thành hai phần: phần thứ nhất gồm đúng K chiếc và phần thứ hai gồm N - K chiếc còn lại, "
            "sao cho hiệu tuyệt đối giữa tổng điểm độ ngon của hai phần là LỚN NHẤT có thể."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và K cách nhau bởi một dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là chênh lệch lớn nhất có thể giữa tổng điểm hai phần bánh."
        ),
        "constraints": "2 <= N <= 10^4; 1 <= K < N; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "5 2\n8 4 5 2 10",
                "explanation": (
                    "Sắp xếp năm chiếc bánh theo độ ngon tăng dần ta có 2, 4, 5, 8, 10 với tổng tất cả là 29. "
                    "Đặt 2 chiếc nhỏ nhất là 2 và 4 vào phần một được tổng 6, còn 3 chiếc lớn nhất 5, 8, 10 vào phần hai được tổng 23. "
                    "Hiệu giữa hai phần đạt 23 - 6 = 17, lớn hơn phương án chọn 2 chiếc lớn nhất là 18 so với 11."
                ),
            },
            {
                "input": "4 3\n3 9 1 7",
                "explanation": (
                    "Bốn chiếc bánh sắp tăng dần là 1, 3, 7, 9 có tổng bằng 20. "
                    "Đưa 3 chiếc lớn nhất là 3, 7, 9 vào nhóm một được tổng 19 và để chiếc nhỏ nhất 1 ở nhóm hai. "
                    "Chênh lệch lớn nhất giữa hai nhóm bằng 19 - 1 = 18."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "tong = sum(a)\n"
            "nho = k\n"
            "if n - k < nho:\n"
            "    nho = n - k\n"
            "tong_nho = 0\n"
            "for i in range(nho):\n"
            "    tong_nho = tong_nho + a[i]\n"
            "print(tong - 2 * tong_nho)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 2\n8 4 5 2 10", 1),
            ("4 3\n3 9 1 7", 1),
            ("2 1\n15 4", 1),
            ("4 2\n5 5 5 5", 1),
            ("6 3\n1 100 2 99 3 98", 2),
            ("7 1\n10 20 30 40 50 60 70", 2),
            ("8 7\n1000 2000 5 3000 4000 5000 6000 7000", 2),
            ("10 4\n50 12 88 3 91 44 27 65 19 73", 2),
            ("500 123\n" + " ".join(str((i * 89) % 1000 + 1) for i in range(500)), 2),
            ("5000 2500\n" + " ".join(str((i * 457 + 7) % 100000 + 1) for i in range(5000)), 2),
        ],
    },
    # 14. TU024
    {
        "id": "TU024",
        "title": "Dùng ít đồng xu nhất mua quà",
        "filename": "MUAQUAXU.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Sáng chủ nhật, bé Huy học sinh Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê đập ống tiết kiệm lấy ra những đồng xu lưu niệm đủ mệnh giá để mua bộ ghép hình tặng em trai. "
            "Cửa hàng đồ chơi niêm yết giá bán rõ ràng và luôn trả lại tiền thừa nếu khách đưa dư. "
            "Huy muốn mang theo càng ít đồng xu càng tốt mà tổng giá trị vẫn đủ thanh toán món quà. "
            "Em hãy giúp Huy tính xem cần rút tối thiểu bao nhiêu đồng xu và sau khi trả tiền sẽ được thối lại bao nhiêu đồng."
        ),
        "requirement": (
            "Cho N đồng xu có mệnh giá c_1, c_2, ..., c_N và giá món quà là P đồng (đảm bảo tổng tất cả N đồng xu không nhỏ hơn P). "
            "Hãy chọn một số lượng ít nhất các đồng xu sao cho tổng mệnh giá của chúng lớn hơn hoặc bằng P. "
            "Nếu có nhiều cách chọn cùng số đồng xu ít nhất, ưu tiên cách chọn các đồng xu mệnh giá lớn nhất lần lượt từ lớn đến bé cho đến khi đạt ít nhất P. "
            "In ra số đồng xu đã chọn và số tiền thừa (tổng mệnh giá đã chọn trừ đi P)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và P cách nhau bởi một dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương c_1, c_2, ..., c_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên không âm cách nhau bởi một dấu cách: số đồng xu ít nhất cần dùng và số tiền thừa sau khi trả."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= P <= 10^9; 1 <= c_i <= 10^6; tổng các c_i luôn lớn hơn hoặc bằng P.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= P <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= P <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 23\n5 10 2 15 8",
                "explanation": (
                    "Xếp các đồng xu theo mệnh giá giảm dần được 15, 10, 8, 5, 2. "
                    "Lấy đồng 15 chưa đủ 23, lấy thêm đồng 10 được tổng 25 đã vượt giá món quà 23 đồng. "
                    "Như vậy Huy chỉ cần dùng 2 đồng xu và được trả lại 25 - 23 = 2 đồng tiền thừa."
                ),
            },
            {
                "input": "4 30\n12 7 15 10",
                "explanation": (
                    "Thứ tự mệnh giá giảm dần của bốn đồng xu là 15, 12, 10, 7. "
                    "Chọn hai đồng lớn nhất là 15 và 12 mới được 27, chọn thêm đồng 10 được 37 đủ mua món quà 30 đồng. "
                    "Tổng cộng cần 3 đồng xu và số tiền thừa là 37 - 30 = 7 đồng."
                ),
            },
        ],
        "solution": (
            "n, p = map(int, input().split())\n"
            "xu = list(map(int, input().split()))\n"
            "xu.sort(reverse=True)\n"
            "tong = 0\n"
            "dem = 0\n"
            "for gia in xu:\n"
            "    if tong < p:\n"
            "        tong = tong + gia\n"
            "        dem = dem + 1\n"
            "    else:\n"
            "        break\n"
            "print(dem, tong - p)"
        ),
        "starterCode": (
            "n, p = map(int, input().split())\n"
            "xu = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 23\n5 10 2 15 8", 1),
            ("4 30\n12 7 15 10", 1),
            ("1 50\n50", 1),
            ("5 100\n20 20 20 20 20", 1),
            ("6 15\n1 2 3 4 5 100", 2),
            ("8 500\n100 80 120 90 150 60 40 200", 2),
            ("10 1000\n50 100 150 200 250 300 350 400 450 500", 2),
            ("500 50000\n" + " ".join(str((i * 31) % 500 + 10) for i in range(500)), 2),
            ("2000 5000000\n" + " ".join(str((i * 193) % 10000 + 100) for i in range(2000)), 2),
            ("5000 900000000\n" + " ".join(str(500000 + (i * 17) % 500000) for i in range(5000)), 2),
        ],
    },
    # 15. TU025
    {
        "id": "TU025",
        "title": "Phân chia tệp cho hai máy in",
        "filename": "HAIMAYIN.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trước ngày hội thi viết chữ đẹp, phòng giáo vụ Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê cần in gấp nhiều tập đề luyện cho các khối lớp. "
            "Phòng có sẵn hai máy in tốc độ như nhau cùng khởi động từ một thời điểm. "
            "Thầy phụ trách áp dụng mẹo điều phối quen thuộc: ưu tiên lấy các tệp tốn thời gian dài nhất trước rồi giao lần lượt cho chiếc máy nào đang rảnh sớm hơn. "
            "Thầy muốn dự tính đúng thời điểm cả hai máy hoàn thành hết toàn bộ số tài liệu."
        ),
        "requirement": (
            "Có N tệp tài liệu với thời gian in lần lượt là t_1, t_2, ..., t_N giây cần in trên 2 máy in giống hệt nhau. "
            "Áp dụng quy tắc phân công: sắp xếp N tệp theo thời gian in giảm dần; sau đó duyệt lần lượt từng tệp, "
            "giao tệp đang xét cho máy hiện có tổng thời gian in nhỏ hơn (nếu hai máy bằng nhau thì giao cho máy 1). "
            "Hãy cho biết thời điểm hoàn thành của máy xong muộn hơn (tức giá trị lớn hơn trong tổng thời gian của hai máy)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương t_1, t_2, ..., t_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng thời gian hoàn thành toàn bộ công việc in ấn (tính bằng giây)."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= t_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "5\n4 7 2 5 6",
                "explanation": (
                    "Sắp xếp năm tệp giảm dần được 7, 6, 5, 4, 2. "
                    "Máy 1 nhận tệp 7, máy 2 nhận tệp 6, tiếp theo máy 2 đang ít hơn nên nhận thêm tệp 5 thành 11 giây. "
                    "Sau đó máy 1 nhận tệp 4 thành 11 giây, cuối cùng hai máy bằng nhau nên máy 1 nhận tệp 2 thành 13 giây; thời điểm xong muộn hơn là 13."
                ),
            },
            {
                "input": "4\n10 3 4 3",
                "explanation": (
                    "Thứ tự giảm dần của bốn tệp là 10, 4, 3, 3. "
                    "Máy 1 nhận tệp 10, còn máy 2 lần lượt nhận cả ba tệp 4, 3 và 3 để đạt tổng 10 giây. "
                    "Hai máy cùng kết thúc ở giây thứ 10 nên thời gian hoàn thành là 10."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "t = list(map(int, input().split()))\n"
            "t.sort(reverse=True)\n"
            "may1 = 0\n"
            "may2 = 0\n"
            "for x in t:\n"
            "    if may1 <= may2:\n"
            "        may1 = may1 + x\n"
            "    else:\n"
            "        may2 = may2 + x\n"
            "if may1 >= may2:\n"
            "    print(may1)\n"
            "else:\n"
            "    print(may2)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "t = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n4 7 2 5 6", 1),
            ("4\n10 3 4 3", 1),
            ("1\n25", 1),
            ("2\n12 18", 1),
            ("6\n8 8 8 8 8 8", 2),
            ("7\n100 5 5 5 5 5 5", 2),
            ("8\n15 14 13 12 11 10 9 8", 2),
            ("12\n31 29 27 25 23 21 19 17 15 13 11 9", 2),
            ("500\n" + " ".join(str((i * 53) % 1000 + 1) for i in range(500)), 2),
            ("5000\n" + " ".join(str((i * 211 + 19) % 100000 + 1) for i in range(5000)), 2),
        ],
    },
    # 16. TU026
    {
        "id": "TU026",
        "title": "Trồng thêm hoa trên luống dài",
        "filename": "TRONGHOALUONG.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Hưởng ứng phong trào trường học xanh sạch đẹp, lớp Năm Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê chăm sóc một luống đất dài chia thành nhiều ô đều nhau trước hiên lớp. "
            "Một số ô trên luống đã được trồng sẵn hoa mười giờ từ tuần trước, còn lại là những ô đất trống mới xới tơi. "
            "Cô giáo dặn rằng cây hoa cần khoảng thoáng nên không được trồng hai khóm hoa ở hai ô nằm sát cạnh nhau. "
            "Cả lớp muốn tận dụng tối đa khoảng trống hiện có để trồng thêm càng nhiều khóm hoa mới càng tốt."
        ),
        "requirement": (
            "Cho một luống đất gồm N ô liên tiếp đánh số từ 1 đến N, ô thứ i có trạng thái a_i bằng 0 (đang trống) hoặc 1 (đã có hoa). "
            "Dữ liệu đầu vào đảm bảo ban đầu không có hai ô kề nhau nào cùng bằng 1. "
            "Theo quy tắc không được trồng hai khóm hoa ở hai ô kề nhau, hãy tính số khóm hoa tối đa có thể trồng THÊM vào các ô trống."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên a_1, a_2, ..., a_N (mỗi số là 0 hoặc 1) cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số khóm hoa tối đa có thể trồng thêm."
        ),
        "constraints": "1 <= N <= 10^5; a_i thuộc {0, 1}; không có hai vị trí kề nhau cùng bằng 1.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "7\n1 0 0 0 1 0 0",
                "explanation": (
                    "Ở khoảng giữa hai hoa tại vị trí 1 và 5, ta chỉ có thể trồng thêm một khóm vào chính giữa là ô số 3. "
                    "Ở cuối luống có hai ô trống 6 và 7 nhưng ô 6 sát hoa tại vị trí 5 nên chỉ trồng thêm được vào ô số 7. "
                    "Tổng cộng có thể trồng thêm tối đa 2 khóm hoa."
                ),
            },
            {
                "input": "8\n0 0 0 0 0 0 0 1",
                "explanation": (
                    "Bảy ô đầu tiên từ vị trí 1 đến vị trí 7 đều trống, riêng ô số 7 sát bên hoa ở ô 8 nên không được trồng thêm. "
                    "Trong sáu ô đầu tiên từ 1 đến 6, ta có thể trồng xen kẽ vào các ô số 1, 3 và 5 mà không có hai khóm nào kề nhau. "
                    "Như vậy có thể trồng thêm tối đa 3 khóm hoa mới."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "them = 0\n"
            "for i in range(n):\n"
            "    if a[i] == 0:\n"
            "        trai_trong = (i == 0) or (a[i - 1] == 0)\n"
            "        phai_trong = (i == n - 1) or (a[i + 1] == 0)\n"
            "        if trai_trong and phai_trong:\n"
            "            a[i] = 1\n"
            "            them = them + 1\n"
            "print(them)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7\n1 0 0 0 1 0 0", 1),
            ("8\n0 0 0 0 0 0 0 1", 1),
            ("1\n0", 1),
            ("1\n1", 1),
            ("5\n1 0 1 0 1", 2),
            ("6\n0 0 0 0 0 0", 2),
            ("9\n0 0 1 0 0 0 0 0 0", 2),
            ("15\n0 0 0 1 0 0 0 0 1 0 0 0 0 0 0", 2),
            ("1000\n" + " ".join("0" for _ in range(1000)), 2),
            ("20000\n" + " ".join("1" if i % 5 == 2 else "0" for i in range(20000)), 2),
        ],
    },
    # 17. TU027
    {
        "id": "TU027",
        "title": "Thử thách nhảy đến ô đích",
        "filename": "NHAYQUAO.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Ngày hội thể thao tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, thầy thể dục kẻ trên sân một hàng ô vuông chơi nhảy lò cò chiến thuật. "
            "Mỗi ô ghi con số cho biết sức bật tối đa người chơi có thể nhảy tiến khi đứng tại đó. "
            "Xuất phát từ ô đầu tiên, bạn nhỏ tùy ý chọn bước nhảy không vượt quá số ghi trên ô hiện tại. "
            "Nếu rơi vào ô ghi số không thì hành trình dừng hẳn. "
            "Em hãy kiểm tra xem người chơi có thể tới được ô đích cuối cùng hay không."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên không âm a_0, a_1, ..., a_{N-1} tương ứng với N ô xếp thành một hàng. "
            "Xuất phát ở ô 0, khi đang đứng tại ô i bạn có thể nhảy tiến sang bất kỳ ô nào từ i + 1 đến i + a_i (nếu a_i = 0 thì không thể nhảy tiếp từ ô i). "
            "Hãy xác định xem có tồn tại cách nhảy từ ô 0 đến được ô cuối cùng N - 1 hay không. In YES nếu có thể, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên không âm a_0, a_1, ..., a_{N-1} cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất ghi YES nếu có thể đến được ô cuối cùng, ngược lại ghi NO."
        ),
        "constraints": "2 <= N <= 10^5; 0 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n2 3 1 1 4",
                "explanation": (
                    "Từ ô 0 có thể nhảy tối đa 2 bước sang ô 1 hoặc ô 2. "
                    "Nếu nhảy tới ô 1 mang giá trị 3, bạn nhỏ có thể bật một mạch 3 bước từ ô 1 thẳng đến ô đích số 4. "
                    "Vì tồn tại đường nhảy hợp lệ tới ô cuối cùng nên kết quả là YES."
                ),
            },
            {
                "input": "5\n3 2 1 0 4",
                "explanation": (
                    "Dù xuất phát từ ô 0 nhảy sang ô 1, ô 2 hay ô 3 thì bước nhảy xa nhất cũng chỉ chạm tới ô số 3. "
                    "Tại ô số 3 giá trị bằng 0 nên không thể nhảy thêm bước nào sang ô đích số 4. "
                    "Do không có cách nào vượt qua ô 3 nên câu trả lời là NO."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "xa_nhat = 0\n"
            "den_duoc = True\n"
            "for i in range(n):\n"
            "    if i > xa_nhat:\n"
            "        den_duoc = False\n"
            "        break\n"
            "    if i + a[i] > xa_nhat:\n"
            "        xa_nhat = i + a[i]\n"
            "if den_duoc:\n"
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
            ("5\n2 3 1 1 4", 1),
            ("5\n3 2 1 0 4", 1),
            ("2\n0 5", 1),
            ("2\n1 0", 1),
            ("6\n2 0 1 0 1 1", 2),
            ("6\n2 0 2 0 1 0", 2),
            ("8\n4 0 0 0 3 0 0 0", 2),
            ("8\n3 0 0 0 3 0 0 0", 2),
            ("10000\n" + " ".join("1" for _ in range(10000)), 2),
            ("20000\n" + " ".join("0" if i == 15000 else "1" for i in range(20000)), 2),
        ],
    },
    # 18. TU028
    {
        "id": "TU028",
        "title": "Chênh lệch số phòng thi hợp lệ",
        "filename": "PHONGTHI.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị cho vòng chung kết Tin học trẻ toàn thành phố Đà Nẵng, ban tổ chức lên kế hoạch bố trí phòng máy cho đông đảo thí sinh đăng ký. "
            "Theo quy chế, mỗi phòng thi được mở ra không được quá thưa người mà cũng không được xếp vượt quá sức chứa tối đa của dàn máy tính. "
            "Tùy cách sắp xếp, số lượng phòng cần mở có thể ít đi khi dồn sát mức trần hoặc nhiều lên khi chia gần mức sàn. "
            "Thầy trưởng ban muốn biết khoảng chênh lệch giữa số phòng nhiều nhất và số phòng ít nhất có thể sử dụng."
        ),
        "requirement": (
            "Có N thí sinh cần chia hết vào các phòng thi sao cho mỗi phòng có ít nhất A thí sinh và nhiều nhất B thí sinh (1 <= A <= B). "
            "Dữ liệu luôn đảm bảo tồn tại ít nhất một cách chia hợp lệ. "
            "Hãy tính hiệu giữa số phòng nhiều nhất có thể dùng và số phòng ít nhất có thể dùng."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương N, A và B cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là hiệu giữa số phòng nhiều nhất và số phòng ít nhất có thể dùng."
        ),
        "constraints": "1 <= A <= B <= 10^9; A <= N <= 10^14; luôn tồn tại ít nhất một cách chia hợp lệ.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= B <= 10^4; A <= N <= 10^6.",
            "Subtest 2 (60%): 1 <= A <= B <= 10^9; A <= N <= 10^14.",
        ],
        "examples": [
            {
                "input": "25 4 7",
                "explanation": (
                    "Với mỗi phòng chứa từ 4 đến 7 thí sinh, để dùng ít phòng nhất ta xếp tối đa 7 bạn mỗi phòng nên cần ít nhất 4 phòng (chẳng hạn 7, 7, 7, 4). "
                    "Để dùng nhiều phòng nhất ta xếp gần mức tối thiểu 4 bạn mỗi phòng nên mở được tối đa 25 // 4 = 6 phòng (chẳng hạn 5, 4, 4, 4, 4, 4). "
                    "Hiệu giữa số phòng nhiều nhất và ít nhất là 6 - 4 = 2."
                ),
            },
            {
                "input": "30 3 6",
                "explanation": (
                    "Khi xếp tối đa 6 thí sinh một phòng, 30 thí sinh chỉ cần ít nhất 30 // 6 = 5 phòng. "
                    "Khi xếp tối thiểu 3 thí sinh một phòng, ta có thể chia thành nhiều nhất 30 // 3 = 10 phòng. "
                    "Chênh lệch giữa hai phương án bằng 10 - 5 = 5 phòng."
                ),
            },
        ],
        "solution": (
            "n, a, b = map(int, input().split())\n"
            "nhieu_nhat = n // a\n"
            "it_nhat = (n + b - 1) // b\n"
            "print(nhieu_nhat - it_nhat)"
        ),
        "starterCode": (
            "n, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("25 4 7", 1),
            ("30 3 6", 1),
            ("10 10 10", 1),
            ("12 5 6", 1),
            ("1000 15 25", 2),
            ("1000000 30 50", 2),
            ("10000000000 100 200", 2),
            ("1000000000000 12345 67890", 2),
            ("100000000000000 100000 1000000000", 2),
            ("99999999999999 7 9", 2),
        ],
    },
    # 19. TU029
    {
        "id": "TU029",
        "title": "Sức chứa nhỏ nhất của xe chở sách",
        "filename": "CHOHANGXE.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Thư viện Khoa học Tổng hợp Đà Nẵng chuyển một lô thùng sách thiếu nhi về các trường vùng xa ở Hòa Vang. "
            "Các thùng sách xếp theo thứ tự cố định trên băng chuyền nên xe tải phải bốc xếp đúng trình tự ấy từng ngày. "
            "Mỗi ngày xe chỉ chạy một chuyến và không được chở quá tải trọng thùng xe. "
            "Để kịp lễ khai mạc tuần đọc sách, toàn bộ thùng phải giao xong trong số ngày quy định. "
            "Ban vận chuyển cần tìm tải trọng nhỏ nhất của chiếc xe đáp ứng tiến độ."
        ),
        "requirement": (
            "Có N kiện hàng xếp theo đúng thứ tự với khối lượng lần lượt là w_1, w_2, ..., w_N và số ngày tối đa D (1 <= D <= N). "
            "Mỗi ngày xe tải chỉ được chở một đoạn liên tiếp các kiện hàng tiếp theo chưa chở sao cho tổng khối lượng trong ngày không vượt quá sức chứa C của xe. "
            "Hãy tìm sức chứa C nguyên dương NHỎ NHẤT để có thể chở hết toàn bộ N kiện hàng trong không quá D ngày."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và D cách nhau bởi một dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương w_1, w_2, ..., w_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là sức chứa nhỏ nhất của xe tải."
        ),
        "constraints": "1 <= D <= N <= 10^4; 1 <= w_i <= 10^7.",
        "subtests": [
            "Subtest 1 (40%): 1 <= D <= N <= 100; 1 <= w_i <= 1000.",
            "Subtest 2 (60%): 1 <= D <= N <= 10^4; 1 <= w_i <= 10^7.",
        ],
        "examples": [
            {
                "input": "6 3\n3 2 2 4 1 4",
                "explanation": (
                    "Với sức chứa C = 6, ngày 1 xe chở [3, 2] tổng 5, ngày 2 chở [2, 4] tổng 6, ngày 3 chở [1, 4] tổng 5 nên xong trong đúng 3 ngày. "
                    "Nếu giảm sức chứa xuống 5 thì không thể xếp hết sáu kiện theo đúng thứ tự trong 3 ngày (tối thiểu phải mất 4 ngày). "
                    "Vì thế sức chứa nhỏ nhất thỏa mãn yêu cầu bằng 6."
                ),
            },
            {
                "input": "5 2\n7 2 5 10 8",
                "explanation": (
                    "Nếu chọn sức chứa 18, ngày 1 chở [7, 2, 5] được 14 và ngày 2 chở [10, 8] được 18, hoàn thành trọn vẹn sau 2 ngày. "
                    "Với sức chứa 17 trở xuống, hai kiện cuối 10 và 8 không thể đi chung một ngày nên cần ít nhất 3 ngày. "
                    "Do đó tải trọng nhỏ nhất cần chọn là 18."
                ),
            },
        ],
        "solution": (
            "n, d = map(int, input().split())\n"
            "w = list(map(int, input().split()))\n"
            "trai = max(w)\n"
            "phai = sum(w)\n"
            "while trai < phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    ngay = 1\n"
            "    tong = 0\n"
            "    for x in w:\n"
            "        if tong + x > giua:\n"
            "            ngay = ngay + 1\n"
            "            tong = x\n"
            "        else:\n"
            "            tong = tong + x\n"
            "    if ngay <= d:\n"
            "        phai = giua\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "print(trai)"
        ),
        "starterCode": (
            "n, d = map(int, input().split())\n"
            "w = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 3\n3 2 2 4 1 4", 1),
            ("5 2\n7 2 5 10 8", 1),
            ("4 1\n10 20 30 40", 1),
            ("4 4\n10 20 30 40", 1),
            ("10 5\n1 2 3 4 5 6 7 8 9 10", 2),
            ("8 3\n1000000 2000000 3000000 4000000 5000000 6000000 7000000 8000000", 2),
            ("6 2\n10000000 10000000 10000000 10000000 10000000 10000000", 2),
            ("100 10\n" + " ".join(str((i * 131 + 17) % 1000000 + 1) for i in range(100)), 2),
            ("1000 50\n" + " ".join(str((i * 997 + 31) % 5000000 + 1) for i in range(1000)), 2),
            ("5000 100\n" + " ".join(str((i * 1237 + 53) % 10000000 + 1) for i in range(5000)), 2),
        ],
    },
    # 20. TT024
    {
        "id": "TT024",
        "title": "Pha nước chanh cho ngày hội",
        "filename": "NUOCCHANH.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy nắng rực rỡ, gian hàng giải khát lớp Bốn Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê tất bật pha nước chanh mát lạnh phục vụ ngày hội thiếu nhi. "
            "Cô giáo hướng dẫn công thức chuẩn để mỗi bình nước chanh đều có vị chua ngọt hài hòa từ đúng lượng đường và số quả chanh quy định. "
            "Mỗi bình pha xong sẽ được rót đều ra một số cốc cố định bán gây quỹ từ thiện. "
            "Các bạn kiểm kê lượng đường và chanh hiện có trong bếp để tính xem có thể rót tối đa bao nhiêu cốc."
        ),
        "requirement": (
            "Để pha trọn vẹn một bình nước chanh cần A gam đường và B quả chanh; mỗi bình pha xong rót được đúng C cốc. "
            "Hiện tại nhóm có X gam đường và Y quả chanh (không pha lẻ một phần bình). "
            "Hãy tính tổng số cốc nước chanh tối đa nhóm có thể pha và rót ra."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số nguyên dương A, B và C cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa hai số nguyên không âm X và Y cách nhau bởi một dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng số cốc nước chanh tối đa rót được."
        ),
        "constraints": "1 <= A, B, C <= 1000; 0 <= X, Y <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 50; 0 <= X, Y <= 1000.",
            "Subtest 2 (60%): 1 <= A, B, C <= 1000; 0 <= X, Y <= 10^6.",
        ],
        "examples": [
            {
                "input": "50 3 6\n230 10",
                "explanation": (
                    "Với 230 gam đường, lượng đường đủ pha 230 // 50 = 4 bình; còn với 10 quả chanh chỉ đủ pha 10 // 3 = 3 bình. "
                    "Do cần đủ cả hai nguyên liệu nên tối đa nhóm pha được 3 bình hoàn chỉnh. "
                    "Mỗi bình rót 6 cốc nên tổng số cốc nước chanh thu được là 3 * 6 = 18 cốc."
                ),
            },
            {
                "input": "40 2 5\n150 20",
                "explanation": (
                    "Lượng đường 150 gam đủ cho 150 // 40 = 3 bình, trong khi 20 quả chanh đủ cho 10 bình. "
                    "Bị giới hạn bởi đường, nhóm chỉ pha được tối đa 3 bình và rót ra 3 * 5 = 15 cốc."
                ),
            },
        ],
        "solution": (
            "a, b, c = map(int, input().split())\n"
            "x, y = map(int, input().split())\n"
            "binh_duong = x // a\n"
            "binh_chanh = y // b\n"
            "so_binh = binh_duong\n"
            "if binh_chanh < so_binh:\n"
            "    so_binh = binh_chanh\n"
            "print(so_binh * c)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "x, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("50 3 6\n230 10", 1),
            ("40 2 5\n150 20", 1),
            ("10 5 4\n5 100", 1),
            ("10 5 8\n10 5", 1),
            ("25 4 10\n500 80", 2),
            ("100 7 12\n9999 700", 2),
            ("1 1 1000\n1000000 1000000", 2),
            ("333 17 25\n500000 100000", 2),
            ("1000 1000 1000\n999999 1000000", 2),
            ("75 6 15\n450000 36000", 2),
        ],
    },
    # 21. TT025
    {
        "id": "TT025",
        "title": "Mua vé công viên nước theo đoàn",
        "filename": "VECONGVIEN.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Đầu kỳ nghỉ hè, hội phụ huynh và học sinh Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê đi vui chơi tại công viên nước. "
            "Quầy vé có mức giá riêng cho người lớn và trẻ em, kèm ưu đãi dành cho đoàn đông. "
            "Cứ tính gộp đủ mỗi nhóm mười thành viên trong đoàn thì công viên miễn phí một vé trẻ em, nhưng không vượt quá số bạn nhỏ có mặt. "
            "Bác trưởng đoàn muốn tính số vé trẻ em được miễn phí cùng tổng tiền phải thanh toán."
        ),
        "requirement": (
            "Một đoàn tham quan gồm A người lớn (giá vé P1 đồng/người) và B trẻ em (giá vé P2 đồng/người). "
            "Tính chung cả đoàn có A + B người: cứ mỗi nhóm đủ 10 người thì đoàn được tặng miễn phí 1 vé trẻ em, nhưng số vé miễn phí tối đa không vượt quá B. "
            "Hãy tính số vé trẻ em được miễn phí và tổng số tiền đoàn phải trả."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương A và B cách nhau bởi một dấu cách. "
            "Dòng thứ hai chứa hai số nguyên dương P1 và P2 cách nhau bởi một dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên không âm cách nhau bởi một dấu cách: số vé trẻ em được miễn phí và tổng số tiền phải trả."
        ),
        "constraints": "1 <= A, B <= 10^4; 1000 <= P2 <= P1 <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 100; 1000 <= P2 <= P1 <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B <= 10^4; 1000 <= P2 <= P1 <= 10^6.",
        ],
        "examples": [
            {
                "input": "6 18\n100000 60000",
                "explanation": (
                    "Tổng số thành viên trong đoàn là 6 + 18 = 24 người, chứa 24 // 10 = 2 nhóm đủ 10 người nên được tặng 2 vé trẻ em miễn phí. "
                    "Đoàn cần mua 6 vé người lớn tốn 600000 đồng và 18 - 2 = 16 vé trẻ em tốn 960000 đồng. "
                    "Tổng số tiền phải trả bằng 600000 + 960000 = 1560000 đồng."
                ),
            },
            {
                "input": "28 2\n120000 50000",
                "explanation": (
                    "Cả đoàn có 28 + 2 = 30 người tương ứng mức ưu đãi 3 vé trẻ em, nhưng đoàn chỉ có 2 trẻ em nên số vé miễn phí thực nhận là 2 vé. "
                    "Toàn bộ trẻ em đều được miễn vé, đoàn chỉ trả tiền cho 28 người lớn hết 28 * 120000 = 3360000 đồng."
                ),
            },
        ],
        "solution": (
            "a, b = map(int, input().split())\n"
            "p1, p2 = map(int, input().split())\n"
            "duoc_tang = (a + b) // 10\n"
            "if duoc_tang > b:\n"
            "    duoc_tang = b\n"
            "tong_tien = a * p1 + (b - duoc_tang) * p2\n"
            "print(duoc_tang, tong_tien)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "p1, p2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 18\n100000 60000", 1),
            ("28 2\n95000 50000", 1),
            ("4 5\n80000 40000", 1),
            ("5 5\n90000 50000", 1),
            ("50 40\n150000 80000", 2),
            ("95 5\n200000 100000", 2),
            ("120 35\n250000 120000", 2),
            ("500 1000\n300000 150000", 2),
            ("5000 5000\n500000 250000", 2),
            ("10000 10000\n1000000 1000000", 2),
        ],
    },
    # 22. TT026
    {
        "id": "TT026",
        "title": "Kế hoạch đọc hết cuốn truyện dày",
        "filename": "DOCSACHMOI.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Bé Lan lớp Năm Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê vừa mượn ở thư viện một cuốn truyện phiêu lưu hấp dẫn. "
            "Lan lập kế hoạch rèn thói quen đọc sách đều đặn mỗi tối trước khi ngủ. "
            "Ngày đầu em đọc vừa sức một số trang, những ngày kế tiếp em tăng thêm một mức cố định nhờ đọc quen tay hơn. "
            "Tuy nhiên mẹ dặn mỗi tối không được đọc vượt giới hạn tối đa để giữ mắt khỏe. "
            "Lan muốn biết cần ít nhất bao nhiêu ngày để đọc hết cuốn truyện."
        ),
        "requirement": (
            "Một cuốn sách dày P trang. Ngày đầu tiên Lan đọc A trang. "
            "Từ ngày thứ hai trở đi, mỗi ngày Lan đọc nhiều hơn ngày liền trước D trang nhưng mỗi ngày tối đa không vượt quá M trang (1 <= A <= M). "
            "Hãy tính số ngày ít nhất để Lan đọc xong toàn bộ P trang sách."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên P, A, D và M cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số ngày ít nhất để đọc hết cuốn sách."
        ),
        "constraints": "1 <= P <= 10^6; 1 <= A <= M <= 10^4; 0 <= D <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P <= 1000; 1 <= A <= M <= 100.",
            "Subtest 2 (60%): 1 <= P <= 10^6; 1 <= A <= M <= 10^4.",
        ],
        "examples": [
            {
                "input": "20 3 2 6",
                "explanation": (
                    "Ngày đầu tiên Lan đọc 3 trang, ngày thứ hai tăng thêm 2 thành 5 trang nên tổng đã đọc 8 trang. "
                    "Ngày thứ ba theo đà tăng lên 7 nhưng bị giới hạn tối đa 6 trang nên tổng đạt 14 trang. "
                    "Ngày thứ tư đọc thêm 6 trang nữa đạt đủ 20 trang, vậy Lan cần đúng 4 ngày."
                ),
            },
            {
                "input": "32 4 3 10",
                "explanation": (
                    "Ba ngày đầu tiên Lan đọc lần lượt 4, 7 và 10 trang, tổng cộng đạt 4 + 7 + 10 = 21 trang. "
                    "Ngày thứ tư đạt giới hạn tối đa 10 trang nâng tổng lên 31 trang, còn dư đúng 1 trang cuối. "
                    "Sang ngày thứ năm đọc nốt trang còn lại nên Lan cần ít nhất 5 ngày."
                ),
            },
        ],
        "solution": (
            "p, a, d, m = map(int, input().split())\n"
            "da_doc = 0\n"
            "ngay = 0\n"
            "hom_nay = a\n"
            "while da_doc < p:\n"
            "    if hom_nay >= m or d == 0:\n"
            "        con_lai = p - da_doc\n"
            "        ngay = ngay + (con_lai + hom_nay - 1) // hom_nay\n"
            "        da_doc = p\n"
            "    else:\n"
            "        da_doc = da_doc + hom_nay\n"
            "        ngay = ngay + 1\n"
            "        hom_nay = hom_nay + d\n"
            "        if hom_nay > m:\n"
            "            hom_nay = m\n"
            "print(ngay)"
        ),
        "starterCode": (
            "p, a, d, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("20 3 2 6", 1),
            ("32 4 3 10", 1),
            ("5 10 2 15", 1),
            ("15 5 0 10", 1),
            ("100 1 1 10", 2),
            ("500 10 5 25", 2),
            ("10000 5 3 100", 2),
            ("100000 1 0 10000", 2),
            ("1000000 1 1 10000", 2),
            ("1000000 10 20 500", 2),
        ],
    },
    # 23. TT027
    {
        "id": "TT027",
        "title": "Trao huy hiệu sao câu lạc bộ",
        "filename": "HUYHIEUCLB.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Cuối học kỳ một, Câu lạc bộ Tin học Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê tổ chức lễ tổng kết trao thưởng thành viên tích cực. "
            "Ban chủ nhiệm dựa vào điểm rèn luyện tích lũy của từng học sinh để xét hai hạng huy hiệu danh dự. "
            "Bạn đạt mức điểm cao nhất nhận huy hiệu Vàng gắn hai ngôi sao, còn bạn đạt mức khá nhận huy hiệu Bạc gắn một ngôi sao. "
            "Cô phụ trách cần thống kê số bạn đạt mỗi hạng và tổng số ngôi sao phải chuẩn bị."
        ),
        "requirement": (
            "Cho N học sinh với số điểm rèn luyện s_1, s_2, ..., s_N cùng hai ngưỡng điểm M và T (M < T). "
            "Học sinh đạt từ T điểm trở lên nhận huy hiệu Vàng (cần 2 ngôi sao); học sinh đạt từ M đến T - 1 điểm nhận huy hiệu Bạc (cần 1 ngôi sao); "
            "học sinh có điểm nhỏ hơn M không nhận huy hiệu. "
            "Hãy đếm số học sinh đạt huy hiệu Vàng, số học sinh đạt huy hiệu Bạc và tổng số ngôi sao cần chuẩn bị."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa ba số nguyên dương N, M và T cách nhau bởi dấu cách (M < T). "
            "Dòng thứ hai chứa N số nguyên không âm s_1, s_2, ..., s_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Gồm hai dòng: dòng thứ nhất ghi hai số cách nhau bởi dấu cách là số học sinh đạt Vàng và số học sinh đạt Bạc; "
            "dòng thứ hai ghi tổng số ngôi sao cần chuẩn bị."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= M < T <= 1000; 0 <= s_i <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 60 85\n90 72 55 85 60 40",
                "explanation": (
                    "Hai học sinh đạt 90 và 85 điểm (từ 85 trở lên) nhận huy hiệu Vàng; hai học sinh đạt 72 và 60 điểm (từ 60 đến 84) nhận huy hiệu Bạc. "
                    "Hai bạn còn lại đạt 55 và 40 điểm nên chưa được trao huy hiệu. "
                    "Tổng số ngôi sao cần chuẩn bị là 2 * 2 + 2 * 1 = 6 ngôi sao."
                ),
            },
            {
                "input": "5 50 80\n81 95 100 79 49",
                "explanation": (
                    "Có ba học sinh đạt mức Vàng với các số điểm 81, 95, 100 và đúng một học sinh đạt mức Bạc với 79 điểm. "
                    "Bạn có 49 điểm chưa đủ ngưỡng 50 nên không nhận thưởng. "
                    "Số ngôi sao cần dùng tổng cộng là 3 * 2 + 1 * 1 = 7 ngôi sao."
                ),
            },
        ],
        "solution": (
            "n, m, t = map(int, input().split())\n"
            "diem = list(map(int, input().split()))\n"
            "vang = 0\n"
            "bac = 0\n"
            "for s in diem:\n"
            "    if s >= t:\n"
            "        vang = vang + 1\n"
            "    elif s >= m:\n"
            "        bac = bac + 1\n"
            "sao = vang * 2 + bac\n"
            "print(vang, bac)\n"
            "print(sao)"
        ),
        "starterCode": (
            "n, m, t = map(int, input().split())\n"
            "diem = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 60 85\n90 72 55 85 60 40", 1),
            ("5 50 80\n81 95 100 79 49", 1),
            ("3 50 90\n10 20 30", 1),
            ("4 10 20\n20 19 10 9", 1),
            ("8 70 90\n90 95 100 89 70 75 69 0", 2),
            ("10 1 1000\n0 1 500 999 1000 1000 1 0 500 999", 2),
            ("12 40 80\n80 80 80 80 40 40 40 39 39 100 0 79", 2),
            ("500 300 700\n" + " ".join(str((i * 79) % 1001) for i in range(500)), 2),
            ("5000 400 800\n" + " ".join(str((i * 173 + 11) % 1001) for i in range(5000)), 2),
            ("20000 500 900\n" + " ".join(str((i * 317 + 7) % 1001) for i in range(20000)), 2),
        ],
    },
    # 24. TT028
    {
        "id": "TT028",
        "title": "Thuê máy chiếu hội trường tiết kiệm",
        "filename": "THUEMAYCHIEU.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trung tâm Văn hóa Thiếu nhi Đà Nẵng cần thuê dài hạn một dàn máy chiếu phục vụ chuỗi buổi chiếu phim khoa học cho học sinh. "
            "Đơn vị cho thuê có ba gói cước: tính lẻ từng giờ, thuê trọn một ngày hoặc thuê trọn cả tuần lễ. "
            "Khách hàng có thể kết hợp tùy ý các gói miễn tổng thời gian thuê không ít hơn nhu cầu, thậm chí thuê dư nếu tổng tiền rẻ hơn. "
            "Cô kế toán muốn tìm phương án chi trả tiết kiệm nhất."
        ),
        "requirement": (
            "Cần thuê máy chiếu ít nhất T giờ liên tục. Biết giá thuê lẻ là H đồng mỗi giờ, "
            "giá thuê trọn gói 1 ngày (24 giờ) là D đồng và giá thuê trọn gói 1 tuần (7 ngày = 168 giờ) là W đồng. "
            "Được phép kết hợp nhiều gói bất kỳ sao cho tổng số giờ thuê >= T. "
            "Hãy tính tổng chi phí RẺ NHẤT (đơn vị đồng)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương T, H, D và W cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng chi phí thuê máy chiếu rẻ nhất."
        ),
        "constraints": "1 <= T <= 10^12; 1 <= H, D, W <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T <= 10^4; 1 <= H, D, W <= 10^5.",
            "Subtest 2 (60%): 1 <= T <= 10^12; 1 <= H, D, W <= 10^9.",
        ],
        "examples": [
            {
                "input": "26 10 180 1000",
                "explanation": (
                    "Cần thuê 26 giờ gồm 1 ngày (24 giờ) và dư 2 giờ lẻ. "
                    "Thuê 1 gói ngày giá 180 đồng cộng 2 giờ lẻ giá 20 đồng tốn 200 đồng, rẻ hơn thuê 2 gói ngày (360 đồng) hay thuê 26 giờ lẻ (260 đồng). "
                    "Vậy tổng chi phí thấp nhất là 200 đồng."
                ),
            },
            {
                "input": "160 10 200 1000",
                "explanation": (
                    "Trong 160 giờ có 6 ngày đầy đủ và dư 16 giờ lẻ. "
                    "Nếu mua 6 gói ngày cùng 16 giờ lẻ sẽ hết 6 * 200 + 16 * 10 = 1360 đồng, còn mua 7 gói ngày hết 1400 đồng. "
                    "Chọn mua hẳn 1 gói tuần (168 giờ) chỉ tốn đúng 1000 đồng nên chi phí rẻ nhất là 1000 đồng."
                ),
            },
        ],
        "solution": (
            "t, h, d, w = map(int, input().split())\n"
            "gia_ngay = d\n"
            "if 24 * h < gia_ngay:\n"
            "    gia_ngay = 24 * h\n"
            "gia_tuan = w\n"
            "if 7 * gia_ngay < gia_tuan:\n"
            "    gia_tuan = 7 * gia_ngay\n"
            "so_tuan = t // 168\n"
            "du_tuan = t % 168\n"
            "so_ngay = du_tuan // 24\n"
            "du_gio = du_tuan % 24\n"
            "pa1 = so_ngay * gia_ngay + du_gio * h\n"
            "pa2 = (so_ngay + 1) * gia_ngay\n"
            "pa3 = gia_tuan\n"
            "them = pa1\n"
            "if pa2 < them:\n"
            "    them = pa2\n"
            "if pa3 < them:\n"
            "    them = pa3\n"
            "print(so_tuan * gia_tuan + them)"
        ),
        "starterCode": (
            "t, h, d, w = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("26 10 180 1000", 1),
            ("160 10 200 1000", 1),
            ("22 10 180 1000", 1),
            ("168 10 200 1500", 1),
            ("500 5 150 900", 2),
            ("1000 100 500 2000", 2),
            ("1000000 10 200 1200", 2),
            ("1000000000000 1000000000 1000000000 1000000000", 2),
            ("999999999999 500000000 900000000 1000000000", 2),
            ("123456789012 7 150 950", 2),
        ],
    },
    # 25. TT029
    {
        "id": "TT029",
        "title": "Tích lũy xu trong chuỗi bài luyện tập",
        "filename": "TICHLUYXU.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên cổng luyện tập trực tuyến của học sinh tiểu học Đà Nẵng, khi các em giải đúng liên tiếp nhiều bài toán, hệ thống tự động thưởng xu tích điểm rất hấp dẫn. "
            "Bài đầu tiên trong chuỗi nhận mức xu khởi điểm, còn mỗi bài đúng liền sau lại được cộng thêm một phần thưởng tăng đều so với bài trước. "
            "Ngoài ra, cứ vượt qua một cột mốc chu kỳ bài đúng cố định, học sinh còn được tặng thêm gói xu thưởng đặc biệt. "
            "Em hãy tính tổng số xu nhận được sau chuỗi bài đúng rất dài."
        ),
        "requirement": (
            "Khi học sinh làm đúng liên tiếp N bài tập: bài đúng thứ k (k = 1, 2, ..., N) nhận được A + (k - 1) * B xu; "
            "đồng thời cứ sau mỗi chu kỳ đủ C bài đúng (tại các bài thứ C, 2C, 3C, ...) hệ thống thưởng thêm E xu. "
            "Hãy tính tổng số xu nhận được sau chuỗi N bài làm đúng liên tiếp."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa năm số nguyên dương N, A, B, C và E cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số xu nhận được."
        ),
        "constraints": "1 <= N, A, B, C, E <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, A, B, C, E <= 10^3.",
            "Subtest 2 (60%): 1 <= N, A, B, C, E <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 10 2 2 15",
                "explanation": (
                    "Năm bài làm đúng liên tiếp đem về lần lượt 10, 12, 14, 16 và 18 xu, tổng phần cơ bản đạt 70 xu. "
                    "Với chu kỳ 2 bài, chuỗi 5 bài vượt qua 5 // 2 = 2 cột mốc thưởng nên nhận thêm 2 * 15 = 30 xu. "
                    "Cộng cả hai khoản, tổng số xu tích lũy là 70 + 30 = 100 xu."
                ),
            },
            {
                "input": "4 5 3 3 20",
                "explanation": (
                    "Bốn bài đúng liên tiếp nhận lần lượt 5, 8, 11 và 14 xu, tổng cộng 38 xu. "
                    "Chuỗi 4 bài vượt qua đúng 1 cột mốc 3 bài nên được thưởng thêm 20 xu. "
                    "Tổng số xu học sinh thu về bằng 38 + 20 = 58 xu."
                ),
            },
        ],
        "solution": (
            "n, a, b, c, e = map(int, input().split())\n"
            "xu_bai = n * a + b * n * (n - 1) // 2\n"
            "xu_moc = (n // c) * e\n"
            "print(xu_bai + xu_moc)"
        ),
        "starterCode": (
            "n, a, b, c, e = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 10 2 2 15", 1),
            ("4 5 3 3 20", 1),
            ("1 100 50 5 10", 1),
            ("6 1 1 3 10", 1),
            ("100 10 5 7 50", 2),
            ("10000 50 3 25 1000", 2),
            ("1000000 100 10 1000 5000", 2),
            ("1000000000 1 1 1000000000 1000000000", 2),
            ("1000000000 1000000000 1000000000 1 1000000000", 2),
            ("987654321 12345 6789 100000 54321", 2),
        ],
    },
]
