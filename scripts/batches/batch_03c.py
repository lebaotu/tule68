# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 3 - Phần 3 (3C): 25 bài gốc (MP011..MP017, LH011..LH016, TU011..TU016, TT012..TT017).
"""

PROBLEMS = [
    # 1. MP011
    {
        "id": "MP011",
        "title": "So điểm rút thẻ hai đội",
        "filename": "RUTTHE.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu cuối tuần, câu lạc bộ Toán vui Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê tổ chức trò chơi rút thẻ cho hai đội Xanh và Đỏ. "
            "Mỗi lượt, đại diện hai đội cùng lật một lá thẻ ghi số điểm ngay trước bàn giám khảo. "
            "Đội có số lớn hơn được cộng ba điểm, còn nếu hai thẻ bằng nhau thì mỗi đội nhận một điểm. "
            "Thầy phụ trách nhờ học sinh tính tổng điểm cuối cùng của cả hai đội sau khi hết các lượt chơi."
        ),
        "requirement": (
            "Cho N lượt chơi, ở lượt thứ i đội Xanh rút được số a_i và đội Đỏ rút được số b_i. "
            "Ở mỗi lượt, đội có số lớn hơn được 3 điểm, đội thua được 0 điểm, nếu bằng nhau thì mỗi đội được 1 điểm. "
            "Hãy tính tổng điểm của đội Xanh và tổng điểm của đội Đỏ sau N lượt."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N là số lượt chơi. "
            "N dòng tiếp theo, mỗi dòng chứa hai số tự nhiên a_i và b_i cách nhau bởi một dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số tự nhiên cách nhau bởi một dấu cách lần lượt là tổng điểm của đội Xanh và tổng điểm của đội Đỏ."
        ),
        "constraints": "1 <= N <= 10^4; 0 <= a_i, b_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 0 <= a_i, b_i <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 0 <= a_i, b_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "3\n5 2\n4 4\n1 9",
                "explanation": (
                    "Ở lượt thứ nhất, đội Xanh có 5 lớn hơn 2 nên nhận 3 điểm, đội Đỏ nhận 0 điểm. "
                    "Sang lượt thứ hai, hai lá thẻ đều bằng 4 nên mỗi đội cùng được cộng 1 điểm. "
                    "Ở lượt cuối, đội Đỏ có 9 lớn hơn 1 nên nhận 3 điểm, chung cuộc cả hai đội đều đạt 4 điểm."
                ),
            },
            {
                "input": "4\n8 3\n7 7\n6 2\n3 5",
                "explanation": (
                    "Đội Xanh giành chiến thắng ở lượt một và lượt ba nên được 6 điểm, cộng thêm 1 điểm hòa ở lượt hai thành 7 điểm. "
                    "Đội Đỏ thắng duy nhất lượt bốn được 3 điểm và cộng 1 điểm hòa ở lượt hai thành 4 điểm. "
                    "Tổng điểm cuối cùng của đội Xanh là 7 và của đội Đỏ là 4."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "xanh = 0\n"
            "do = 0\n"
            "for i in range(n):\n"
            "    a, b = map(int, input().split())\n"
            "    if a > b:\n"
            "        xanh = xanh + 3\n"
            "    elif a < b:\n"
            "        do = do + 3\n"
            "    else:\n"
            "        xanh = xanh + 1\n"
            "        do = do + 1\n"
            "print(xanh, do)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "for i in range(n):\n"
            "    a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1\n10 5", 1),
            ("3\n5 2\n4 4\n1 9", 1),
            ("4\n8 3\n7 7\n6 2\n3 5", 1),
            ("5\n0 0\n1 1\n2 2\n3 3\n4 4", 1),
            ("6\n100 0\n200 100\n300 200\n400 300\n500 400\n600 500", 2),
            ("6\n1 9999\n2 8888\n3 7777\n4 6666\n5 5555\n6 4444", 2),
            ("10\n50 50\n12 90\n88 11\n45 45\n73 72\n19 20\n1000 1000\n500 499\n250 251\n9999 10000", 2),
            ("8\n0 1\n1 0\n0 0\n10000 10000\n9999 10000\n10000 9999\n555 555\n777 111", 2),
            ("12\n10 20\n30 20\n40 40\n50 10\n60 70\n80 80\n90 85\n15 25\n35 35\n45 40\n55 60\n65 65", 2),
            ("15\n1 2\n2 3\n3 4\n4 5\n5 6\n6 5\n5 4\n4 3\n3 2\n2 1\n9 9\n8 8\n7 7\n100 50\n50 100", 2),
        ],
    },
    # 2. MP012
    {
        "id": "MP012",
        "title": "Giải đấu kéo búa bao",
        "filename": "KEOBUABAO.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong giờ ra chơi dưới tán phượng sân Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, hai bạn An và Bình rủ nhau đấu trò kéo búa bao quen thuộc. "
            "Cả lớp cùng xúm lại làm trọng tài và ghi chép ký hiệu mỗi ván bằng ba chữ cái in hoa K cho kéo, B cho búa và G cho giấy. "
            "Theo luật chơi từ xưa, kéo cắt được giấy, búa đập hỏng kéo và giấy gói gọn được búa. "
            "Sau một loạt ván đấu sôi nổi, các bạn muốn máy tính phân định xem An thắng, Bình thắng hay hai bạn hòa nhau."
        ),
        "requirement": (
            "Cho N ván chơi kéo búa bao giữa An và Bình, mỗi ván gồm hai ký tự trong tập {K, B, G} tương ứng nước đi của An và Bình. "
            "Biết K thắng G, B thắng K, G thắng B; nếu hai ký tự giống nhau thì ván đó hòa. "
            "Hãy in AN nếu An thắng nhiều ván hơn, BINH nếu Bình thắng nhiều ván hơn, hoặc HOA nếu số ván thắng bằng nhau."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N là số ván chơi. "
            "N dòng tiếp theo, mỗi dòng chứa hai ký tự in hoa x và y cách nhau bởi dấu cách là nước đi của An và Bình."
        ),
        "outputDesc": "Một dòng duy nhất ghi xâu AN, BINH hoặc HOA.",
        "constraints": "1 <= N <= 10^4; x, y thuộc {K, B, G}.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "3\nK G\nB K\nG G",
                "explanation": (
                    "Ở ván một An ra kéo thắng giấy của Bình, còn ván hai An ra búa thắng kéo của Bình. "
                    "Ván ba cả hai cùng ra giấy nên hòa nhau. "
                    "Chung cuộc An thắng 2 ván còn Bình chưa thắng ván nào nên người chiến thắng là AN."
                ),
            },
            {
                "input": "4\nK B\nG K\nB G\nB K",
                "explanation": (
                    "Trong ba ván đầu tiên, Bình lần lượt thắng nhờ búa đập kéo, kéo cắt giấy và giấy bọc búa. "
                    "Sang ván bốn, An gỡ lại một ván thắng bằng búa trước kéo. "
                    "Vì Bình dẫn 3 ván so với 1 ván của An nên chung cuộc BINH chiến thắng."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "thang_an = 0\n"
            "thang_binh = 0\n"
            "for i in range(n):\n"
            "    x, y = input().split()\n"
            "    if x == y:\n"
            "        continue\n"
            "    elif (x == 'K' and y == 'G') or (x == 'B' and y == 'K') or (x == 'G' and y == 'B'):\n"
            "        thang_an = thang_an + 1\n"
            "    else:\n"
            "        thang_binh = thang_binh + 1\n"
            "if thang_an > thang_binh:\n"
            "    print('AN')\n"
            "elif thang_binh > thang_an:\n"
            "    print('BINH')\n"
            "else:\n"
            "    print('HOA')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "for i in range(n):\n"
            "    x, y = input().split()\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1\nK K", 1),
            ("3\nK G\nB K\nG G", 1),
            ("4\nK B\nG K\nB G\nB K", 1),
            ("2\nK G\nG K", 1),
            ("5\nG B\nG B\nK B\nK B\nB B", 2),
            ("6\nB K\nG B\nK G\nK B\nB G\nG K", 2),
            ("7\nK G\nB K\nG B\nK G\nB K\nK B\nG K", 2),
            ("7\nG K\nK B\nB G\nG K\nK B\nG B\nK G", 2),
            ("9\nK K\nB B\nG G\nK G\nG K\nB K\nK B\nG B\nB G", 2),
            ("10\nG B\nB K\nK G\nG K\nB G\nK B\nB K\nG B\nK K\nG B", 2),
        ],
    },
    # 3. MP013
    {
        "id": "MP013",
        "title": "Hàng đợi mua vé hội chợ",
        "filename": "THOITIEN.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật ở công viên 29 tháng 3 giữa trung tâm thành phố Đà Nẵng, hội chợ sách thiếu nhi mở cổng bán vé đồng giá năm nghìn đồng. "
            "Một hàng dài học sinh đứng xếp hàng ngay ngắn trước quầy, mỗi bạn chỉ mang đúng một tờ tiền mệnh giá năm nghìn hoặc mười nghìn đồng. "
            "Do vừa mới mở cửa nên hộp thu ngân của cô bán vé hoàn toàn chưa có sẵn đồng tiền lẻ nào để trả lại. "
            "Cô bán vé cần biết quầy phục vụ liên tiếp được bao nhiêu bạn đầu hàng trước khi gặp trường hợp không đủ tiền thối."
        ),
        "requirement": (
            "Có N học sinh xếp hàng mua vé giá 5 nghìn đồng, bạn thứ i trả tờ tiền mệnh giá a_i (chỉ bằng 5 hoặc 10). "
            "Ban đầu quầy không có tiền lẻ; khi thu tờ 5 nghìn quầy giữ lại để thối, khi thu tờ 10 nghìn quầy phải trả lại 1 tờ 5 nghìn. "
            "Hãy tìm số học sinh đầu tiên liên tiếp tối đa được phục vụ trước khi quầy hết tiền thối (hoặc bằng N nếu phục vụ hết)."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N là số học sinh xếp hàng. "
            "Dòng 2 chứa N số nguyên a_1, a_2, ..., a_N cách nhau bởi dấu cách, mỗi số chỉ nhận giá trị 5 hoặc 10."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là số học sinh liên tiếp từ đầu hàng được phục vụ.",
        "constraints": "1 <= N <= 10^5; a_i thuộc {5, 10}.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n5 10 5 10 10",
                "explanation": (
                    "Bạn thứ nhất trả 5 nghìn nên quầy có 1 tờ tiền lẻ, rồi bạn thứ hai trả 10 nghìn được thối lại khiến tiền lẻ về 0. "
                    "Tương tự, bạn thứ ba nộp 5 nghìn đủ để thối cho bạn thứ tư trả 10 nghìn. "
                    "Đến bạn thứ năm đưa tờ 10 nghìn thì quầy không còn tờ 5 nghìn nào, nên chỉ phục vụ liên tiếp được 4 bạn đầu tiên."
                ),
            },
            {
                "input": "6\n5 5 10 10 5 10",
                "explanation": (
                    "Hai bạn đầu cùng trả tờ 5 nghìn giúp quầy tích lũy được 2 tờ tiền lẻ. "
                    "Hai bạn tiếp theo đều đưa 10 nghìn và được thối đủ, sau đó bạn thứ năm trả 5 nghìn đủ thối cho bạn thứ sáu. "
                    "Quầy bán vé phục vụ trọn vẹn cả 6 học sinh trong hàng."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "tien = list(map(int, input().split()))\n"
            "to5 = 0\n"
            "dem = 0\n"
            "for x in tien:\n"
            "    if x == 5:\n"
            "        to5 = to5 + 1\n"
            "        dem = dem + 1\n"
            "    else:\n"
            "        if to5 > 0:\n"
            "            to5 = to5 - 1\n"
            "            dem = dem + 1\n"
            "        else:\n"
            "            break\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "tien = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1\n10", 1),
            ("1\n5", 1),
            ("5\n5 10 5 10 10", 1),
            ("6\n5 5 10 10 5 10", 1),
            ("8\n5 5 5 10 10 10 10 5", 2),
            ("10\n5 10 10 5 5 5 5 5 5 5", 2),
            ("10\n5 5 5 5 5 5 5 5 5 5", 2),
            ("12\n5 5 10 5 10 10 5 10 5 5 10 10", 2),
            ("14\n5 5 5 10 5 10 10 10 5 5 10 10 10 5", 2),
            ("20\n5 5 10 5 10 5 5 10 10 5 10 5 5 10 10 10 5 5 5 5", 2),
        ],
    },
    # 4. MP014
    {
        "id": "MP014",
        "title": "Hành trình thang máy thư viện",
        "filename": "THANGMAY.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Thư viện Khoa học Tổng hợp Đà Nẵng bên bờ sông Hàn có chiếc thang máy kính phục vụ bạn đọc di chuyển giữa các tầng. "
            "Mỗi sáng, thang máy bắt đầu từ tầng 1 rồi lần lượt đến đúng các tầng trong danh sách yêu cầu đã nhấn. "
            "Theo thông số kỹ thuật, đi lên mỗi tầng tốn hai giây, đi xuống mỗi tầng tốn một giây và mỗi lần dừng đón khách tốn năm giây mở cửa. "
            "Chú kỹ thuật viên muốn biết tổng số tầng thang đã di chuyển và tổng thời gian hoạt động."
        ),
        "requirement": (
            "Thang máy xuất phát tại tầng 1 và phục vụ lần lượt N yêu cầu dừng tại các tầng f_1, f_2, ..., f_N. "
            "Di chuyển lên tốn 2 giây mỗi tầng, di chuyển xuống tốn 1 giây mỗi tầng, và mỗi yêu cầu dừng mở cửa tốn đúng 5 giây (kể cả khi tầng kế tiếp trùng tầng đang đứng). "
            "Hãy tính tổng số tầng thang máy đã di chuyển và tổng thời gian tính bằng giây."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N là số yêu cầu dừng tầng. "
            "Dòng 2 chứa N số nguyên dương f_1, f_2, ..., f_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số tự nhiên cách nhau bởi dấu cách là tổng số tầng di chuyển và tổng thời gian (giây)."
        ),
        "constraints": "1 <= N <= 10^4; 1 <= f_i <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= f_i <= 20.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= f_i <= 100.",
        ],
        "examples": [
            {
                "input": "3\n4 2 5",
                "explanation": (
                    "Từ tầng 1 lên tầng 4 thang đi 3 tầng mất 6 giây và dừng 5 giây; sau đó xuống tầng 2 đi 2 tầng mất 2 giây và dừng 5 giây. "
                    "Chặng cuối từ tầng 2 lên tầng 5 đi 3 tầng mất 6 giây cùng 5 giây dừng cửa. "
                    "Tổng cộng thang đã di chuyển 8 tầng trong thời gian 29 giây."
                ),
            },
            {
                "input": "4\n3 3 1 6",
                "explanation": (
                    "Thang lên tầng 3 đi 2 tầng tốn 4 giây, yêu cầu kế tiếp vẫn ở tầng 3 nên đi 0 tầng, rồi xuống tầng 1 đi 2 tầng tốn 2 giây và lên tầng 6 đi 5 tầng tốn 10 giây. "
                    "Cộng thêm 4 lần dừng mở cửa tốn 20 giây, tổng thời gian đạt 36 giây. "
                    "Tổng số tầng di chuyển qua các chặng là 9 tầng."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "yeu_cau = list(map(int, input().split()))\n"
            "tang_hien_tai = 1\n"
            "tong_tang = 0\n"
            "tong_giay = 0\n"
            "for f in yeu_cau:\n"
            "    if f > tang_hien_tai:\n"
            "        buoc = f - tang_hien_tai\n"
            "        tong_tang = tong_tang + buoc\n"
            "        tong_giay = tong_giay + buoc * 2 + 5\n"
            "    else:\n"
            "        buoc = tang_hien_tai - f\n"
            "        tong_tang = tong_tang + buoc\n"
            "        tong_giay = tong_giay + buoc + 5\n"
            "    tang_hien_tai = f\n"
            "print(tong_tang, tong_giay)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "yeu_cau = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1\n1", 1),
            ("3\n4 2 5", 1),
            ("4\n3 3 1 6", 1),
            ("5\n10 1 10 1 10", 1),
            ("6\n100 1 50 50 75 25", 2),
            ("8\n2 4 6 8 10 8 6 4", 2),
            ("7\n1 1 1 1 1 1 1", 2),
            ("10\n99 2 98 3 97 4 96 5 95 6", 2),
            ("9\n15 30 45 60 75 90 100 50 1", 2),
            ("12\n50 100 1 100 1 50 50 25 75 10 90 1", 2),
        ],
    },
    # 5. MP015
    {
        "id": "MP015",
        "title": "Thử thách gấp đôi tờ giấy",
        "filename": "GAPGIAY.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong tiết thực hành Khoa học vui tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, cô giáo mang đến một cuộn giấy mỏng để minh họa sức mạnh của phép nhân đôi. "
            "Ban đầu tờ giấy phẳng có độ dày đo bằng đơn vị micromet rất nhỏ mà mắt thường khó nhận ra. "
            "Cô đố cả lớp rằng cứ mỗi lần gấp đôi chồng giấy lại thì bề dày lập tức tăng gấp hai lần so với ngay trước đó. "
            "Các bạn nhỏ muốn biết cần thực hiện tối thiểu bao nhiêu lần gấp để độ dày đạt tới hoặc vượt qua chiều cao mục tiêu."
        ),
        "requirement": (
            "Cho độ dày ban đầu T (micromet) của một tờ giấy và độ dày mục tiêu H (micromet). "
            "Mỗi lần gấp đôi, độ dày hiện tại tăng lên gấp 2 lần. "
            "Hãy tìm số lần gấp ít nhất để độ dày đạt hoặc vượt quá H."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương T và H cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là số lần gấp ít nhất cần thực hiện.",
        "constraints": "1 <= T <= H <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T <= H <= 1000.",
            "Subtest 2 (60%): 1 <= T <= H <= 10^6.",
        ],
        "examples": [
            {
                "input": "2 15",
                "explanation": (
                    "Từ độ dày ban đầu 2 micromet, sau lần gấp đầu tiên tờ giấy dày 4 và sau lần gấp thứ hai dày 8. "
                    "Tiếp tục gấp lần thứ ba, độ dày đạt 16 micromet đã vượt qua mức mục tiêu 15. "
                    "Do đó cần thực hiện ít nhất 3 lần gấp đôi."
                ),
            },
            {
                "input": "3 50",
                "explanation": (
                    "Độ dày của tờ giấy qua các lần gấp liên tiếp tăng từ 3 lên 6, 12, 24, 48 và đạt 96 ở lần thứ năm. "
                    "Tại lần gấp thứ tư bề dày mới là 48 chưa chạm mốc 50 nên chưa đủ yêu cầu. "
                    "Số lần gấp nhỏ nhất để vượt ngưỡng 50 là 5."
                ),
            },
        ],
        "solution": (
            "t, h = map(int, input().split())\n"
            "lan = 0\n"
            "day = t\n"
            "while day < h:\n"
            "    day = day * 2\n"
            "    lan = lan + 1\n"
            "print(lan)"
        ),
        "starterCode": (
            "t, h = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 10", 1),
            ("2 15", 1),
            ("3 50", 1),
            ("1 512", 1),
            ("1 524288", 2),
            ("1 524289", 2),
            ("1 1000000", 2),
            ("7 999999", 2),
            ("500000 1000000", 2),
            ("999999 1000000", 2),
        ],
    },
    # 6. MP016
    {
        "id": "MP016",
        "title": "Cân bằng hai hộp kẹo",
        "filename": "CANKEO.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dịp Trung thu ở phường Sơn Trà, đội tình nguyện Trường Tiểu học Huỳnh Ngọc Huệ chuẩn bị hai thùng kẹo lớn để chia thành các phần quà đều nhau. "
            "Do hai thùng đang chênh lệch khá nhiều nên các bạn đặt ra quy tắc san bớt thật công bằng. "
            "Mỗi bước, nhóm lấy từ thùng nhiều kẹo hơn đúng bằng số viên đang có trong thùng ít hơn để đóng gói riêng. "
            "Quá trình dừng lại ngay khi hai thùng có số kẹo bằng nhau, và cả nhóm muốn đếm trước tổng số bước."
        ),
        "requirement": (
            "Cho hai hộp kẹo ban đầu chứa A viên và B viên kẹo. "
            "Mỗi bước, nếu hai hộp có số viên khác nhau thì lấy bớt từ hộp nhiều hơn đúng bằng số viên của hộp ít hơn, dừng lại khi hai hộp bằng nhau. "
            "Hãy đếm tổng số bước cần thực hiện."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là tổng số bước thực hiện để hai hộp bằng nhau.",
        "constraints": "1 <= A, B <= 10^14.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B <= 10^14.",
        ],
        "examples": [
            {
                "input": "7 2",
                "explanation": (
                    "Từ trạng thái (7, 2), ba bước đầu liên tiếp bớt 2 viên ở hộp thứ nhất đưa hai hộp lần lượt về (5, 2), (3, 2) rồi (1, 2). "
                    "Ở bước thứ tư, hộp thứ hai nhiều hơn nên bớt 1 viên thành (1, 1) và hai hộp bằng nhau. "
                    "Tổng cộng quá trình cân bằng trải qua 4 bước."
                ),
            },
            {
                "input": "10 4",
                "explanation": (
                    "Bước một giảm hộp thứ nhất đi 4 viên còn (6, 4), bước hai tiếp tục giảm 4 viên còn (2, 4). "
                    "Bước ba giảm hộp thứ hai đi 2 viên để đạt trạng thái cân bằng (2, 2). "
                    "Hai hộp kẹo có số viên bằng nhau sau đúng 3 bước."
                ),
            },
        ],
        "solution": (
            "a, b = map(int, input().split())\n"
            "buoc = 0\n"
            "while a != b:\n"
            "    if a > b:\n"
            "        if a % b == 0:\n"
            "            buoc = buoc + a // b - 1\n"
            "            a = b\n"
            "        else:\n"
            "            buoc = buoc + a // b\n"
            "            a = a % b\n"
            "    else:\n"
            "        if b % a == 0:\n"
            "            buoc = buoc + b // a - 1\n"
            "            b = a\n"
            "        else:\n"
            "            buoc = buoc + b // a\n"
            "            b = b % a\n"
            "print(buoc)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 5", 1),
            ("7 2", 1),
            ("10 4", 1),
            ("100 1", 1),
            ("100000000000000 1", 2),
            ("100000000000000 100000000000000", 2),
            ("99999999999989 61803398874989", 2),
            ("12345678901234 98765432109876", 2),
            ("89000000000000 55000000000000", 2),
            ("100000000000000 99999999999999", 2),
        ],
    },
    # 7. MP017
    {
        "id": "MP017",
        "title": "Chiến thuật bốc sỏi Bachet",
        "filename": "LUOTSOI.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "string",
        "largeLimit": True,
        "story": (
            "Cuối tuần dã ngoại gần bãi biển Non Nước ở phường Ngũ Hành Sơn, hai anh em An và Bình bày ra một đống sỏi trắng rất lớn để đấu trí. "
            "Hai bạn quy định An luôn là người đi trước, đến lượt mình mỗi người được phép lấy ra tối thiểu một viên và tối đa K viên sỏi. "
            "Ai nhặt được viên sỏi cuối cùng trong đống sẽ giành phần thắng chung cuộc. "
            "Biết rằng cả An lẫn Bình đều suy nghĩ cực kỳ sắc bén và luôn chọn nước đi có lợi nhất, hãy dự đoán người chiến thắng."
        ),
        "requirement": (
            "Có một đống gồm N viên sỏi. Hai bạn An và Bình luân phiên bốc từ 1 đến K viên sỏi mỗi lượt, An bốc trước. "
            "Người bốc được viên sỏi cuối cùng là người chiến thắng. "
            "Biết cả hai bạn đều chơi theo chiến thuật tối ưu, hãy in ra AN nếu An chắc chắn thắng, ngược lại in ra BINH."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "Một dòng duy nhất ghi AN hoặc BINH là tên người thắng cuộc.",
        "constraints": "1 <= N <= 10^15; 1 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= K <= 10.",
            "Subtest 2 (60%): 1 <= N <= 10^15; 1 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "7 3",
                "explanation": (
                    "Ở lượt mở màn, An bốc ngay 3 viên để lại đúng 4 viên sỏi cho Bình. "
                    "Dù Bình chọn bốc 1, 2 hay 3 viên thì An vẫn lấy hết phần còn lại trong lượt kế tiếp. "
                    "Với chiến thuật này, AN luôn là người nhặt viên cuối cùng."
                ),
            },
            {
                "input": "8 3",
                "explanation": (
                    "Khi An bốc bất kỳ từ 1 đến 3 viên ở lượt đầu, Bình chỉ cần bốc bổ sung sao cho tổng hai lượt bằng 4 viên để đưa đống sỏi về còn 4 viên. "
                    "Sau lượt tiếp theo của An, Bình chắc chắn dọn sạch toàn bộ số sỏi còn lại. "
                    "Vì vậy BINH nắm chắc phần thắng."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "chu_ky = k + 1\n"
            "du = n % chu_ky\n"
            "if du != 0:\n"
            "    print('AN')\n"
            "else:\n"
            "    print('BINH')"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 1", 1),
            ("7 3", 1),
            ("8 3", 1),
            ("12 5", 1),
            ("1000000000000000 999999999", 2),
            ("999999999999998 999999999", 2),
            ("999999999999999 1000000000", 2),
            ("1000000000000000 1", 2),
            ("999999999999999 1", 2),
            ("500000000000000 999999999", 2),
        ],
    },
    # 8. LH011
    {
        "id": "LH011",
        "title": "Phân loại tam giác gỗ",
        "filename": "LOAITAMGIAC.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trong xưởng mộc mini của câu lạc bộ STEM Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, nhóm bạn nhỏ tìm thấy ba thanh gỗ thẳng có độ dài nguyên dương. "
            "Các bạn muốn lắp khít đầu mút của ba thanh gỗ này lại với nhau để làm khung diều hình tam giác mang ra bãi biển thả vào chiều cuối tuần. "
            "Trước khi bắt tay vào buộc dây, cả nhóm cần kiểm tra xem ba thanh gỗ có tạo thành một tam giác thật sự hay không. "
            "Nếu ghép được, các bạn còn muốn phân loại xem đó là tam giác đều, vuông, cân hay thường."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B, C là độ dài ba đoạn thẳng. "
            "Nếu không thể ghép thành một tam giác, in KHONG. "
            "Nếu ghép được, hãy phân loại và in đúng một từ: DEU (ba cạnh bằng nhau), VUONG (tam giác vuông), CAN (có đúng hai cạnh bằng nhau), hoặc THUONG (tam giác thường)."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "Một dòng duy nhất ghi một trong năm xâu: DEU, VUONG, CAN, THUONG hoặc KHONG.",
        "constraints": "1 <= A, B, C <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 100.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 4 5",
                "explanation": (
                    "Tổng hai cạnh ngắn là 3 cộng 4 bằng 7 lớn hơn cạnh dài nhất 5 nên ba thanh gỗ ghép được thành tam giác. "
                    "Kiểm tra bình phương ta có 3 nhân 3 cộng 4 nhân 4 bằng 25, đúng bằng 5 nhân 5. "
                    "Do đó đây là tam giác vuông nên in VUONG."
                ),
            },
            {
                "input": "5 5 8",
                "explanation": (
                    "Ba cạnh 5, 5, 8 thỏa mãn tổng hai cạnh bất kỳ lớn hơn cạnh còn lại nên tạo thành một tam giác hợp lệ. "
                    "Tam giác này không đều và không vuông, nhưng có hai cạnh bằng nhau đều dài 5. "
                    "Vì vậy kết quả phân loại là CAN."
                ),
            },
        ],
        "solution": (
            "a, b, c = map(int, input().split())\n"
            "canh = sorted([a, b, c])\n"
            "x = canh[0]\n"
            "y = canh[1]\n"
            "z = canh[2]\n"
            "if x + y <= z:\n"
            "    print('KHONG')\n"
            "elif x == y and y == z:\n"
            "    print('DEU')\n"
            "elif x * x + y * y == z * z:\n"
            "    print('VUONG')\n"
            "elif x == y or y == z:\n"
            "    print('CAN')\n"
            "else:\n"
            "    print('THUONG')"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4 5", 1),
            ("5 5 8", 1),
            ("6 6 6", 1),
            ("3 4 7", 1),
            ("7 8 9", 2),
            ("5000 3000 4000", 2),
            ("10000 10000 10000", 2),
            ("10000 10000 1", 2),
            ("1 2 10000", 2),
            ("6000 8000 9999", 2),
        ],
    },
    # 9. LH012
    {
        "id": "LH012",
        "title": "Trải thảm phòng tin học",
        "filename": "TRAITHAM.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho năm học mới, Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê cải tạo lại phòng tin học hình chữ nhật để học sinh ngồi học thật êm ái. "
            "Nhà trường chọn mua loại thảm xốp hình vuông có cùng kích thước cạnh để lát kín toàn bộ mặt sàn mà không để hở góc nào. "
            "Các tấm thảm phải đặt thẳng hàng song song với tường và phần dư ở sát mép tường có thể cắt gọn bỏ đi. "
            "Cô hiệu trưởng nhờ tính chính xác số tấm thảm tối thiểu cần đặt mua."
        ),
        "requirement": (
            "Một phòng học hình chữ nhật có chiều dài A mét và chiều rộng B mét cần được trải kín bằng các tấm thảm hình vuông cạnh C mét. "
            "Các tấm thảm được xếp song song với các cạnh phòng, không chồng lên nhau và được phép cắt phần thừa nhô ra ở mép phòng. "
            "Hãy tính số tấm thảm ít nhất cần mua."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là số tấm thảm ít nhất cần mua.",
        "constraints": "1 <= A, B, C <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 100.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 6 4",
                "explanation": (
                    "Theo chiều dài 6 mét, mỗi tấm thảm rộng 4 mét nên cần 2 tấm để phủ kín và cắt bỏ phần dư. "
                    "Tương tự, theo chiều rộng 6 mét cũng cần đúng 2 hàng thảm. "
                    "Tổng số tấm thảm tối thiểu phải mua là 2 nhân 2 bằng 4 tấm."
                ),
            },
            {
                "input": "10 7 3",
                "explanation": (
                    "Chiều dài 10 mét chia cho cạnh 3 mét cần 4 tấm thảm mới che phủ hết chiều dài sàn. "
                    "Chiều rộng 7 mét cần 3 tấm thảm đặt nối tiếp nhau. "
                    "Nhân hai chiều lại, nhà trường cần mua tối thiểu 12 tấm thảm vuông."
                ),
            },
        ],
        "solution": (
            "a, b, c = map(int, input().split())\n"
            "so_doc = (a + c - 1) // c\n"
            "so_ngang = (b + c - 1) // c\n"
            "tong_tam = so_doc * so_ngang\n"
            "print(tong_tam)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 6 4", 1),
            ("10 7 3", 1),
            ("5 5 10", 1),
            ("12 8 4", 1),
            ("100000 100000 1", 2),
            ("100000 100000 100000", 2),
            ("100000 99999 3", 2),
            ("75432 41289 25", 2),
            ("99999 99999 100000", 2),
            ("50001 50001 50000", 2),
        ],
    },
    # 10. LH013
    {
        "id": "LH013",
        "title": "Khung chữ nhật bao các cột cờ",
        "filename": "BAODIEM.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Để trang trí sân vận động chuẩn bị cho ngày hội thể thao học sinh phường Cẩm Lệ, các thầy cô đã cắm sẵn nhiều cột cờ nhỏ tại các vị trí tọa độ nguyên trên mặt sân. "
            "Ban tổ chức muốn căng một dây ruy băng tạo thành khung hình chữ nhật có bốn cạnh song song với hai mép sân vuông góc nhau. "
            "Khung dây này phải bao trọn tất cả các cột cờ ở bên trong hoặc nằm ngay trên đường viền của khung. "
            "Các bạn nhỏ được giao nhiệm vụ tính diện tích nhỏ nhất có thể của khung hình chữ nhật ấy."
        ),
        "requirement": (
            "Cho N điểm trên mặt phẳng có tọa độ nguyên không âm (x_i, y_i). "
            "Hãy tìm diện tích của hình chữ nhật nhỏ nhất có các cạnh song song với hai trục tọa độ sao cho mọi điểm đã cho đều nằm bên trong hoặc trên cạnh của hình chữ nhật đó. "
            "Dữ liệu luôn đảm bảo các điểm không cùng nằm trên một đường thẳng ngang hoặc dọc."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N là số điểm. "
            "N dòng tiếp theo, mỗi dòng chứa hai số tự nhiên x_i và y_i cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là diện tích nhỏ nhất tìm được.",
        "constraints": "2 <= N <= 10^4; 0 <= x_i, y_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 0 <= x_i, y_i <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^4; 0 <= x_i, y_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "3\n1 2\n5 6\n3 4",
                "explanation": (
                    "Trong ba điểm đã cho, hoành độ chạy từ nhỏ nhất là 1 đến lớn nhất là 5 nên chiều rộng khung là 4. "
                    "Tung độ chạy từ 2 đến 6 nên chiều cao khung cũng bằng 4. "
                    "Diện tích khung chữ nhật nhỏ nhất bao trọn ba điểm là 4 nhân 4 bằng 16."
                ),
            },
            {
                "input": "4\n0 3\n2 0\n7 5\n4 2",
                "explanation": (
                    "Hoành độ nhỏ nhất là 0 và lớn nhất là 7, tạo nên cạnh ngang dài 7 đơn vị. "
                    "Tung độ nhỏ nhất là 0 và lớn nhất là 5, tạo nên cạnh đứng dài 5 đơn vị. "
                    "Khung bao nhỏ nhất có diện tích 7 nhân 5 bằng 35."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "x0, y0 = map(int, input().split())\n"
            "min_x = x0\n"
            "max_x = x0\n"
            "min_y = y0\n"
            "max_y = y0\n"
            "for i in range(n - 1):\n"
            "    x, y = map(int, input().split())\n"
            "    if x < min_x:\n"
            "        min_x = x\n"
            "    if x > max_x:\n"
            "        max_x = x\n"
            "    if y < min_y:\n"
            "        min_y = y\n"
            "    if y > max_y:\n"
            "        max_y = y\n"
            "dien_tich = (max_x - min_x) * (max_y - min_y)\n"
            "print(dien_tich)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "for i in range(n):\n"
            "    x, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2\n0 0\n1 1", 1),
            ("3\n1 2\n5 6\n3 4", 1),
            ("4\n0 3\n2 0\n7 5\n4 2", 1),
            ("5\n10 20\n15 25\n12 22\n10 25\n15 20", 1),
            ("2\n0 0\n10000 10000", 2),
            ("4\n100 200\n9500 200\n500 8400\n4000 4000", 2),
            ("6\n1000 5000\n1001 5000\n1000 5001\n1001 5001\n1000 5000\n1001 5001", 2),
            ("5\n9999 0\n0 9999\n5000 5000\n2500 7500\n7500 2500", 2),
            ("7\n345 678\n1234 5678\n987 432\n4567 123\n2345 8765\n789 9012\n3456 2345", 2),
            ("8\n500 500\n500 9000\n8000 500\n8000 9000\n4000 4000\n2000 7000\n6000 3000\n1000 1000", 2),
        ],
    },
    # 11. LH014
    {
        "id": "LH014",
        "title": "Bảng số chữ chi",
        "filename": "BANGCHUCHI.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Giờ sinh hoạt câu lạc bộ Tin học Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, thầy giáo chiếu một bảng ô vuông gồm M hàng và N cột. "
            "Các số tự nhiên từ 1 được điền lần lượt theo hình chữ chi: hàng lẻ từ trái sang phải, còn hàng chẵn đi ngược từ phải sang trái. "
            "Thầy gọi ngẫu nhiên một ô nằm tại hàng R, cột C để kiểm tra khả năng quan sát của học sinh. "
            "Các bạn cần tìm giá trị tại ô đó và tổng tất cả các số trên hàng R."
        ),
        "requirement": (
            "Trên bảng kích thước M hàng và N cột (đánh số từ 1), người ta điền các số từ 1 đến M*N theo hình chữ chi: hàng lẻ từ trái sang phải, hàng chẵn từ phải sang trái. "
            "Cho vị trí ô ở hàng R, cột C. "
            "Hãy in ra hai số: giá trị ghi tại ô (R, C) và tổng tất cả các số nằm trên hàng R."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "Dòng 2 chứa hai số nguyên dương R và C cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên dương cách nhau bởi dấu cách: giá trị tại ô (R, C) và tổng các số trên hàng R."
        ),
        "constraints": "1 <= M, N <= 10^4; 1 <= R <= M; 1 <= C <= N.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 100.",
            "Subtest 2 (60%): 1 <= M, N <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 4\n2 2",
                "explanation": (
                    "Hàng 1 điền 1, 2, 3, 4 từ trái sang phải, nên hàng 2 chứa các số 5, 6, 7, 8 nhưng điền ngược từ phải sang trái thành 8, 7, 6, 5. "
                    "Tại cột 2 của hàng 2 ta đọc được giá trị bằng 7. "
                    "Tổng bốn số 8, 7, 6, 5 trên hàng 2 bằng 26."
                ),
            },
            {
                "input": "4 5\n3 4",
                "explanation": (
                    "Mỗi hàng có 5 số nên hai hàng đầu dùng hết các số từ 1 đến 10, sang hàng 3 là hàng lẻ nên điền xuôi 11, 12, 13, 14, 15. "
                    "Ô thuộc cột 4 trên hàng 3 mang giá trị 14. "
                    "Tổng năm số trên hàng 3 bằng 11 cộng 12 cộng 13 cộng 14 cộng 15 là 65."
                ),
            },
        ],
        "solution": (
            "m, n = map(int, input().split())\n"
            "r, c = map(int, input().split())\n"
            "dau = (r - 1) * n + 1\n"
            "cuoi = r * n\n"
            "if r % 2 == 1:\n"
            "    gia_tri = dau + c - 1\n"
            "else:\n"
            "    gia_tri = cuoi - c + 1\n"
            "tong_hang = (dau + cuoi) * n // 2\n"
            "print(gia_tri, tong_hang)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "r, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 1\n1 1", 1),
            ("3 4\n2 2", 1),
            ("4 5\n3 4", 1),
            ("10 10\n10 1", 1),
            ("10000 10000\n10000 1", 2),
            ("10000 10000\n10000 10000", 2),
            ("9999 10000\n9999 5000", 2),
            ("5000 7000\n2500 3500", 2),
            ("8765 4321\n1234 4321", 2),
            ("10000 1\n9999 1", 2),
        ],
    },
    # 12. LH015
    {
        "id": "LH015",
        "title": "Đếm hình chữ nhật trên lưới ô vuông",
        "filename": "DEMHCN.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi ôn đội tuyển Tin học trẻ tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, cô giáo đưa ra một sân gạch hình vuông chia thành N nhân N ô đơn vị. "
            "Lần này cô thách cả nhóm đếm tất cả các hình chữ nhật khác nhau tạo bởi các đường kẻ lưới, tính cả hình vuông. "
            "Khi kích thước sân lên đến hàng trăm triệu ô mỗi cạnh, số lượng hình chữ nhật trở nên khổng lồ. "
            "Vì vậy các bạn chỉ cần báo cáo phần dư của kết quả khi chia cho 1000000007."
        ),
        "requirement": (
            "Một hình vuông kích thước N x N được chia thành các ô vuông đơn vị kích thước 1 x 1 bởi lưới đường ngang và đường dọc. "
            "Hãy đếm tổng số hình chữ nhật (kể cả hình vuông) khác nhau nằm trong lưới đó. "
            "Vì kết quả có thể rất lớn, hãy in ra phần dư khi chia cho 10^9 + 7 (tức 1000000007)."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "Một số tự nhiên duy nhất là số lượng hình chữ nhật chia lấy dư cho 1000000007.",
        "constraints": "1 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "2",
                "explanation": (
                    "Trên lưới 2 nhân 2 có 4 hình kích thước 1 nhân 1, 2 hình nằm ngang 1 nhân 2, 2 hình đứng 2 nhân 1 và 1 hình lớn 2 nhân 2. "
                    "Cộng tất cả các loại lại ta đếm được đúng 9 hình chữ nhật khác nhau. "
                    "Phần dư của 9 khi chia cho 1000000007 vẫn là 9."
                ),
            },
            {
                "input": "3",
                "explanation": (
                    "Trên lưới 3 nhân 3 có 6 cách chọn cặp đường dọc làm hai cạnh đứng và 6 cách chọn cặp đường ngang làm hai cạnh ngang. "
                    "Mỗi tổ hợp một cặp dọc và một cặp ngang tạo nên đúng một hình chữ nhật riêng biệt. "
                    "Tổng số hình chữ nhật đếm được bằng 6 nhân 6 là 36."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "mod = 1000000007\n"
            "so_doan = (n * (n + 1) // 2) % mod\n"
            "ket_qua = (so_doan * so_doan) % mod\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("3", 1),
            ("10", 1),
            ("1000", 2),
            ("100000", 2),
            ("123456789", 2),
            ("999999999", 2),
            ("1000000000", 2),
            ("500000003", 2),
        ],
    },
    # 13. LH016
    {
        "id": "LH016",
        "title": "Chu vi nhỏ nhất của khu vườn",
        "filename": "CHUVIMIN.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hợp tác xã rau sạch ở xã Hòa Phong xã Hòa Vang dự định quy hoạch một mảnh vườn hình chữ nhật có diện tích chính xác bằng S mét vuông. "
            "Để thuận tiện lắp đặt hệ thống ống tưới nhỏ giọt, cả chiều dài lẫn chiều rộng của khu vườn đều phải là các số nguyên dương tính theo mét. "
            "Nhằm tiết kiệm tối đa chi phí mua lưới thép rào xung quanh, bác chủ nhiệm muốn chọn kích thước hai cạnh sao cho chu vi mảnh vườn là nhỏ nhất có thể. "
            "Hãy giúp các bác nông dân xác định chu vi tối ưu này."
        ),
        "requirement": (
            "Cho số nguyên dương S là diện tích của một hình chữ nhật có hai cạnh nguyên dương A và B (A * B = S). "
            "Hãy tìm chu vi nhỏ nhất có thể của hình chữ nhật đó, tức giá trị nhỏ nhất của 2 * (A + B)."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương S.",
        "outputDesc": "Một số nguyên dương duy nhất là chu vi nhỏ nhất tìm được.",
        "constraints": "1 <= S <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 10^5.",
            "Subtest 2 (60%): 1 <= S <= 10^12.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Với diện tích 12, khu vườn có thể chọn các cặp kích thước nguyên là (1, 12), (2, 6) hoặc (3, 4). "
                    "Chu vi tương ứng của ba phương án lần lượt là 26, 16 và 14 mét. "
                    "Phương án kích thước 3 nhân 4 cho chu vi nhỏ nhất bằng 14."
                ),
            },
            {
                "input": "25",
                "explanation": (
                    "Diện tích 25 có hai cách chọn cạnh nguyên dương là (1, 25) với chu vi 52 và (5, 5) với chu vi 20. "
                    "Chọn khu vườn dạng hình vuông cạnh 5 mét giúp tiết kiệm lưới rào nhất. "
                    "Chu vi nhỏ nhất đạt được là 20."
                ),
            },
        ],
        "solution": (
            "s = int(input())\n"
            "r = int(s ** 0.5)\n"
            "while (r + 1) * (r + 1) <= s:\n"
            "    r = r + 1\n"
            "while r * r > s:\n"
            "    r = r - 1\n"
            "d = r\n"
            "while d >= 1:\n"
            "    if s % d == 0:\n"
            "        print(2 * (d + s // d))\n"
            "        break\n"
            "    d = d - 1"
        ),
        "starterCode": (
            "s = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1", 1),
            ("12", 1),
            ("25", 1),
            ("97", 1),
            ("1000000000000", 2),
            ("999999999989", 2),
            ("999999000000", 2),
            ("123456789000", 2),
            ("999998000001", 2),
            ("500000000000", 2),
        ],
    },
    # 14. TU011
    {
        "id": "TU011",
        "title": "Lắp máy điều hòa cho các phòng học",
        "filename": "DIEUHOA.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Mùa hè nắng gió miền Trung bắt đầu gõ cửa, Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê lên kế hoạch trang bị điều hòa cho dãy N phòng học mới xây. "
            "Do diện tích từng phòng khác nhau nên mỗi phòng đòi hỏi một mức công suất làm mát tối thiểu riêng biệt. "
            "Nhà cung cấp chỉ phân phối một mẫu điều hòa tiết kiệm điện có công suất cố định là C cho mỗi máy và một phòng có thể lắp nhiều máy cùng lúc. "
            "Ban giám hiệu cần tính tổng số máy ít nhất phải mua để phòng nào cũng đủ mát."
        ),
        "requirement": (
            "Có N phòng học, phòng thứ i cần tổng công suất làm mát ít nhất là p_i. "
            "Mỗi máy điều hòa có công suất làm mát là C và không thể dùng chung một máy cho hai phòng khác nhau. "
            "Hãy tính tổng số máy điều hòa ít nhất cần mua để đáp ứng đủ yêu cầu của cả N phòng."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên dương N và C cách nhau bởi dấu cách. "
            "Dòng 2 chứa N số nguyên dương p_1, p_2, ..., p_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là tổng số máy điều hòa ít nhất cần mua.",
        "constraints": "1 <= N <= 10^4; 1 <= C, p_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= C, p_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= C, p_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "3 10\n15 20 7",
                "explanation": (
                    "Phòng đầu cần công suất 15 với mỗi máy công suất 10 nên phải lắp 2 máy mới đủ. "
                    "Phòng thứ hai cần 20 nên vừa tròn 2 máy, còn phòng thứ ba cần 7 chỉ cần 1 máy. "
                    "Tổng số điều hòa tối thiểu cần mua là 2 cộng 2 cộng 1 bằng 5 máy."
                ),
            },
            {
                "input": "4 6\n12 13 5 18",
                "explanation": (
                    "Với mỗi máy công suất 6, bốn phòng lần lượt cần 2 máy cho 12, 3 máy cho 13, 1 máy cho 5 và 3 máy cho 18. "
                    "Cộng dồn nhu cầu của cả bốn phòng ta có 2 cộng 3 cộng 1 cộng 3 bằng 9. "
                    "Nhà trường cần mua ít nhất 9 máy điều hòa."
                ),
            },
        ],
        "solution": (
            "n, c = map(int, input().split())\n"
            "cong_suat = list(map(int, input().split()))\n"
            "tong_may = 0\n"
            "for p in cong_suat:\n"
            "    tong_may = tong_may + (p + c - 1) // c\n"
            "print(tong_may)"
        ),
        "starterCode": (
            "n, c = map(int, input().split())\n"
            "cong_suat = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 5\n5", 1),
            ("3 10\n15 20 7", 1),
            ("4 6\n12 13 5 18", 1),
            ("5 100\n1 2 3 4 5", 1),
            ("5 1\n1000000 1000000 1000000 1000000 1000000", 2),
            ("6 1000000\n1 500000 999999 1000000 100000 1", 2),
            ("8 250\n250 251 499 500 501 1 999 1000", 2),
            ("7 333\n1000000 999999 666 667 333 334 1", 2),
            ("10 77\n77 154 231 78 155 232 10000 20000 30000 40000", 2),
            ("12 1000\n999 1000 1001 1999 2000 2001 500000 500001 999999 1000000 1 500", 2),
        ],
    },
    # 15. TU012
    {
        "id": "TU012",
        "title": "Phiếu giảm giá mua bút",
        "filename": "GIAMGIABUT.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Đầu học kỳ hai, Minh cùng mẹ ghé nhà sách Đà Nẵng trên đường Bạch Đằng để chọn mua N cây bút màu và bút máy cho góc học tập mới. "
            "Mỗi cây bút được dán nhãn giá riêng rõ ràng ở trên vỏ hộp. "
            "Thật may mắn khi Minh đang giữ một tấm phiếu ưu đãi đặc biệt của nhà sách, cho phép giảm một nửa giá tiền lấy phần nguyên cho duy nhất một cây bút tùy chọn. "
            "Minh muốn tính trước tổng hóa đơn lúc chưa áp phiếu và số tiền ít nhất phải trả sau khi dùng phiếu."
        ),
        "requirement": (
            "Cho N cây bút có giá tiền lần lượt là a_1, a_2, ..., a_N. "
            "Em có một phiếu giảm giá giúp giảm số tiền bằng giá chia lấy phần nguyên cho 2 cho đúng một cây bút bất kỳ. "
            "Hãy in hai số: tổng số tiền trước khi giảm và tổng số tiền ít nhất cần trả sau khi dùng phiếu."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N là số cây bút cần mua. "
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng duy nhất gồm hai số nguyên dương cách nhau bởi dấu cách: tổng tiền ban đầu và tổng tiền ít nhất phải trả."
        ),
        "constraints": "1 <= N <= 10^4; 2 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 2 <= a_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 2 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "3\n10 24 16",
                "explanation": (
                    "Tổng giá tiền của ba cây bút trước khi dùng phiếu là 10 cộng 24 cộng 16 bằng 50. "
                    "Áp phiếu giảm giá vào cây bút đắt nhất giá 24 sẽ giảm được 12 đồng. "
                    "Số tiền ít nhất cần thanh toán còn lại 50 trừ 12 bằng 38."
                ),
            },
            {
                "input": "4\n12 15 9 20",
                "explanation": (
                    "Bốn cây bút có tổng giá trị ban đầu bằng 12 cộng 15 cộng 9 cộng 20 là 56. "
                    "Cây bút đắt nhất có giá 20 nên khi dùng phiếu sẽ bớt được đúng 10 đồng. "
                    "Hóa đơn sau ưu đãi giảm xuống còn 46."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "gia = list(map(int, input().split()))\n"
            "tong = 0\n"
            "lon_nhat = 0\n"
            "for x in gia:\n"
            "    tong = tong + x\n"
            "    if x > lon_nhat:\n"
            "        lon_nhat = x\n"
            "giam = lon_nhat // 2\n"
            "print(tong, tong - giam)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "gia = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1\n15", 1),
            ("3\n10 24 16", 1),
            ("4\n12 15 9 20", 1),
            ("5\n100 100 100 100 100", 1),
            ("5\n1000000 999999 500000 250000 100000", 2),
            ("6\n3 5 7 9 11 13", 2),
            ("8\n999999 2 2 2 2 2 2 2", 2),
            ("7\n12345 67890 54321 98765 11111 22222 33333", 2),
            ("10\n50000 60000 70000 80000 90000 100000 110000 120000 130000 140000", 2),
            ("4\n1000000 1000000 1000000 1000000", 2),
        ],
    },
    # 16. TU013
    {
        "id": "TU013",
        "title": "Sắp xếp lịch biểu diễn văn nghệ",
        "filename": "LICHDIEN.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chào mừng ngày Nhà giáo Việt Nam tại Cung Thiếu nhi Đà Nẵng, có rất nhiều đội văn nghệ tiểu học đăng ký biểu diễn trên cùng một sân khấu chính. "
            "Mỗi tiết mục đều đã đăng ký sẵn phút bắt đầu và phút kết thúc cố định để khớp với nhạc nền chuẩn bị trước. "
            "Tại mỗi thời điểm sân khấu chỉ có thể phục vụ một tiết mục, tuy nhiên tiết mục sau được phép lên ngay lúc tiết mục trước vừa dứt. "
            "Ban tổ chức muốn chọn ra số lượng tiết mục nhiều nhất có thể để khán giả thưởng thức thật phong phú."
        ),
        "requirement": (
            "Cho N tiết mục văn nghệ, tiết mục thứ i bắt đầu tại thời điểm s_i và kết thúc tại thời điểm e_i (s_i < e_i). "
            "Hai tiết mục có thể cùng được chọn nếu thời điểm kết thúc của tiết mục trước nhỏ hơn hoặc bằng thời điểm bắt đầu của tiết mục sau. "
            "Hãy tìm số lượng tiết mục nhiều nhất có thể chọn để biểu diễn mà không trùng lịch."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N là số tiết mục đăng ký. "
            "N dòng tiếp theo, mỗi dòng chứa hai số tự nhiên s_i và e_i cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là số tiết mục nhiều nhất chọn được.",
        "constraints": "1 <= N <= 10^4; 0 <= s_i < e_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 0 <= s_i < e_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 0 <= s_i < e_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n1 3\n2 5\n4 7\n6 9",
                "explanation": (
                    "Chọn tiết mục từ phút 1 đến 3 trước, sau đó bỏ qua tiết mục 2 đến 5 vì bị chồng thời gian. "
                    "Tiếp theo chọn tiết mục 4 đến 7 vì bắt đầu sau phút 3, còn tiết mục 6 đến 9 lại vướng lịch. "
                    "Nhiều nhất ban tổ chức xếp được 2 tiết mục lên sân khấu."
                ),
            },
            {
                "input": "5\n0 2\n1 4\n2 5\n5 8\n6 7",
                "explanation": (
                    "Tiết mục 0 đến 2 kết thúc sớm nhất nên được chọn đầu tiên, nối tiếp ngay bằng tiết mục 2 đến 5. "
                    "Trong hai tiết mục còn lại, tiết mục 6 đến 7 kết thúc trước 5 đến 8 nên được chọn thứ ba. "
                    "Tổng cộng có tối đa 3 tiết mục không trùng nhau được biểu diễn."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "lich = []\n"
            "for i in range(n):\n"
            "    s, e = map(int, input().split())\n"
            "    lich.append((e, s))\n"
            "lich.sort()\n"
            "chon = 0\n"
            "cuoi = 0\n"
            "for muc in lich:\n"
            "    e = muc[0]\n"
            "    s = muc[1]\n"
            "    if chon == 0 or s >= cuoi:\n"
            "        chon = chon + 1\n"
            "        cuoi = e\n"
            "print(chon)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "lich = []\n"
            "for i in range(n):\n"
            "    s, e = map(int, input().split())\n"
            "    lich.append((s, e))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1\n5 10", 1),
            ("4\n1 3\n2 5\n4 7\n6 9", 1),
            ("5\n0 2\n1 4\n2 5\n5 8\n6 7", 1),
            ("4\n1 10\n2 3\n4 5\n6 7", 1),
            ("6\n0 100\n10 20\n20 30\n30 40\n40 50\n50 60", 2),
            ("5\n1 1000000\n1 1000000\n2 999999\n3 999998\n4 999997", 2),
            ("8\n100 200\n50 150\n150 250\n200 300\n250 350\n300 400\n0 50\n350 450", 2),
            ("7\n10 12\n11 13\n12 14\n13 15\n14 16\n15 17\n16 18", 2),
            ("10\n500 600\n100 150\n150 200\n120 180\n200 300\n250 280\n280 350\n350 400\n360 390\n400 500", 2),
            ("6\n900000 1000000\n0 100000\n100000 200000\n200000 300000\n300000 400000\n400000 900000", 2),
        ],
    },
    # 17. TU014
    {
        "id": "TU014",
        "title": "Nối dây ruy băng tiết kiệm",
        "filename": "NOIDAY.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Để trang trí cổng trại hè ở phường Liên Chiểu, lớp 5A có N đoạn dây ruy băng đỏ với độ dài khác nhau và muốn nối thành một sợi dây duy nhất. "
            "Mỗi lần khâu nối hai đoạn dây bất kỳ, chi phí công sức bỏ ra tính bằng tổng độ dài của đúng hai đoạn đó. "
            "Đoạn mới tạo thành có độ dài bằng tổng hai đoạn cũ và tiếp tục tham gia các bước nối sau. "
            "Cả lớp muốn tìm thứ tự ghép hợp lý để tổng chi phí nối đạt nhỏ nhất."
        ),
        "requirement": (
            "Cho N đoạn dây có độ dài nguyên dương a_1, a_2, ..., a_N. "
            "Mỗi bước em chọn hai đoạn dây bất kỳ để nối thành một đoạn mới có độ dài bằng tổng hai đoạn đó, với chi phí bằng chính tổng độ dài này. "
            "Hãy tìm tổng chi phí nhỏ nhất để nối toàn bộ N đoạn dây thành đúng một đoạn duy nhất (nếu chỉ có 1 đoạn thì chi phí bằng 0)."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N là số đoạn dây ban đầu. "
            "Dòng 2 chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là tổng chi phí nối nhỏ nhất.",
        "constraints": "1 <= N <= 200; 1 <= a_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20; 1 <= a_i <= 100.",
            "Subtest 2 (60%): 1 <= N <= 200; 1 <= a_i <= 10^4.",
        ],
        "examples": [
            {
                "input": "3\n4 3 2",
                "explanation": (
                    "Bước một nối hai đoạn ngắn nhất dài 2 và 3 thành đoạn dài 5 với chi phí bằng 5. "
                    "Bước hai nối đoạn 4 và đoạn 5 còn lại thành sợi dây dài 9 với chi phí bằng 9. "
                    "Tổng chi phí nhỏ nhất sau hai lần nối là 5 cộng 9 bằng 14."
                ),
            },
            {
                "input": "4\n5 2 8 3",
                "explanation": (
                    "Lần lượt nối 2 với 3 thành 5 tốn chi phí 5, lúc này còn các đoạn 5, 5 và 8. "
                    "Tiếp theo nối hai đoạn 5 với nhau thành 10 tốn chi phí 10, cuối cùng nối 8 với 10 tốn chi phí 18. "
                    "Cộng ba bước lại ta đạt tổng chi phí tối ưu 5 cộng 10 cộng 18 bằng 33."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "day = list(map(int, input().split()))\n"
            "tong_chi_phi = 0\n"
            "while len(day) > 1:\n"
            "    day.sort()\n"
            "    ghep = day[0] + day[1]\n"
            "    tong_chi_phi = tong_chi_phi + ghep\n"
            "    day = day[2:] + [ghep]\n"
            "print(tong_chi_phi)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "day = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1\n50", 1),
            ("3\n4 3 2", 1),
            ("4\n5 2 8 3", 1),
            ("5\n1 1 1 1 1", 1),
            ("6\n10 20 30 40 50 60", 2),
            ("8\n10000 10000 10000 10000 10000 10000 10000 10000", 2),
            ("7\n1 2 4 8 16 32 64", 2),
            ("10\n95 12 48 73 29 61 84 15 37 52", 2),
            ("12\n100 50 25 75 125 150 200 10 5 30 60 90", 2),
            ("15\n9999 8888 7777 6666 5555 4444 3333 2222 1111 1000 2000 3000 4000 5000 6000", 2),
        ],
    },
    # 18. TU015
    {
        "id": "TU015",
        "title": "Tách số đạt tích lớn nhất",
        "filename": "TACHSO.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi giao lưu câu lạc bộ Toán nhí Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, thầy giáo viết lên bảng một số nguyên dương N rất lớn. "
            "Nhiệm vụ của các đội là tách N thành tổng của ít nhất hai số nguyên dương sao cho tích của tất cả các số hạng đó đạt lớn nhất. "
            "Các bạn sớm nhận thấy khi N lớn thì tích thu được tăng lên cực kỳ nhanh chóng. "
            "Để dễ đối chiếu kết quả, thầy yêu cầu tính phần dư của tích lớn nhất khi chia cho 1000000007."
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 2). "
            "Hãy tách N thành tổng của ít nhất hai số nguyên dương sao cho tích các số hạng đó đạt giá trị lớn nhất. "
            "In ra phần dư của tích lớn nhất tìm được khi chia cho 10^9 + 7 (tức 1000000007)."
        ),
        "inputDesc": "Một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "Một số nguyên dương duy nhất là tích lớn nhất chia lấy dư cho 1000000007.",
        "constraints": "2 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50.",
            "Subtest 2 (60%): 2 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "7",
                "explanation": (
                    "Số 7 có thể tách theo nhiều cách như 3 cộng 4 cho tích 12, hoặc 3 cộng 2 cộng 2 cũng cho tích 12. "
                    "Mọi cách tách khác chẳng hạn 5 cộng 2 chỉ được 10 hay 6 cộng 1 chỉ được 6 đều nhỏ hơn. "
                    "Tích lớn nhất đạt được với số 7 là 12."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Tách 10 thành tổng 3 cộng 3 cộng 2 cộng 2 sẽ tạo ra tích 3 nhân 3 nhân 2 nhân 2 bằng 36. "
                    "Nếu tách thành 3 cộng 3 cộng 3 cộng 1 thì tích chỉ bằng 27 nên kém hơn. "
                    "Vậy tích lớn nhất chia lấy dư cho 1000000007 là 36."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "mod = 1000000007\n"
            "if n == 2:\n"
            "    ket_qua = 1\n"
            "elif n == 3:\n"
            "    ket_qua = 2\n"
            "else:\n"
            "    q = n // 3\n"
            "    r = n % 3\n"
            "    if r == 0:\n"
            "        ket_qua = pow(3, q, mod)\n"
            "    elif r == 1:\n"
            "        ket_qua = (pow(3, q - 1, mod) * 4) % mod\n"
            "    else:\n"
            "        ket_qua = (pow(3, q, mod) * 2) % mod\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2", 1),
            ("3", 1),
            ("7", 1),
            ("10", 1),
            ("100", 2),
            ("1000", 2),
            ("999999999", 2),
            ("1000000000", 2),
            ("999999998", 2),
            ("543210987", 2),
        ],
    },
    # 19. TU016
    {
        "id": "TU016",
        "title": "Sắp xếp ba kho gạo từ thiện",
        "filename": "KHOGAO.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Hưởng ứng chương trình sẻ chia yêu thương tại phường Hải Châu, ba kho dự trữ gạo cộng đồng đang chứa A, B và C bao gạo thơm. "
            "Ban điều phối muốn lấy ra ít bao gạo nhất đem tặng các hộ khó khăn, sao cho số bao còn lại ở ba kho tăng dần chặt từ kho đầu đến kho cuối. "
            "Đồng thời sau khi tặng, mỗi kho vẫn phải còn giữ lại tối thiểu một bao gạo dự phòng. "
            "Hãy giúp ban điều phối xác định tổng số bao gạo ít nhất cần lấy ra."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B, C là số bao gạo hiện có ở ba kho thứ nhất, thứ hai và thứ ba (luôn đảm bảo B >= 2 và C >= 3). "
            "Em chỉ được lấy bớt gạo ra khỏi các kho, không được thêm vào hay chuyển giữa các kho. "
            "Hãy tính tổng số bao gạo lấy bớt ít nhất sao cho số bao còn lại A', B', C' thỏa mãn 1 <= A' < B' < C'."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là tổng số bao gạo lấy ra ít nhất.",
        "constraints": "1 <= A <= 10^12; 2 <= B <= 10^12; 3 <= C <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): A, B, C <= 10^4.",
            "Subtest 2 (60%): A, B, C <= 10^12.",
        ],
        "examples": [
            {
                "input": "10 8 6",
                "explanation": (
                    "Giữ nguyên kho thứ ba là 6 bao để hạn chế phải bớt nhiều ở các kho trước. "
                    "Kho thứ hai giảm xuống tối đa còn 5 bao (bớt 3 bao), kéo theo kho thứ nhất giảm còn 4 bao (bớt 6 bao). "
                    "Tổng số bao gạo ít nhất cần lấy ra là 6 cộng 3 bằng 9."
                ),
            },
            {
                "input": "7 4 5",
                "explanation": (
                    "Kho thứ hai đang có 4 bao đã nhỏ hơn hẳn kho thứ ba có 5 bao nên cả hai kho sau đều giữ nguyên. "
                    "Riêng kho thứ nhất có 7 bao cần giảm xuống 3 bao để nhỏ hơn 4, tức phải lấy bớt 4 bao. "
                    "Tổng số bao gạo lấy ra ít nhất là 4."
                ),
            },
        ],
        "solution": (
            "a, b, c = map(int, input().split())\n"
            "b_moi = min(b, c - 1)\n"
            "a_moi = min(a, b_moi - 1)\n"
            "bo_di = (a - a_moi) + (b - b_moi)\n"
            "print(bo_di)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 5 9", 1),
            ("10 8 6", 1),
            ("7 4 5", 1),
            ("5 5 5", 1),
            ("1000000000000 1000000000000 1000000000000", 2),
            ("1000000000000 2 3", 2),
            ("1 1000000000000 3", 2),
            ("500000000000 500000000000 600000000000", 2),
            ("999999999999 888888888888 777777777777", 2),
            ("123456789012 234567890123 345678901234", 2),
        ],
    },
    # 20. TT012
    {
        "id": "TT012",
        "title": "Điểm tổng kết ba môn",
        "filename": "DIEMTONGKET.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối kỳ thi học sinh giỏi phường Sơn Trà tại Trường Tiểu học Huỳnh Ngọc Huệ, cô chủ nhiệm cần tổng hợp điểm ba môn Toán, Tiếng Việt và Tin học. "
            "Theo quy chế của hội đồng thi, môn Toán và Tiếng Việt đều tính hệ số hai, còn môn Tin học tính hệ số một. "
            "Để lưu kết quả dưới dạng số tự nhiên không có dấu phẩy thập phân, trường quy định nhân điểm trung bình có hệ số với mười rồi lấy phần nguyên. "
            "Em hãy viết chương trình giúp cô tính nhanh con số này."
        ),
        "requirement": (
            "Cho ba số tự nhiên A, B, C lần lượt là điểm môn Toán (hệ số 2), Tiếng Việt (hệ số 2) và Tin học (hệ số 1). "
            "Điểm trung bình có hệ số bằng (2*A + 2*B + C) / 5. "
            "Hãy tính và in ra giá trị nguyên của điểm trung bình đó sau khi nhân với 10, tức phần nguyên của (2*A + 2*B + C) * 10 / 5."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số tự nhiên A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là điểm trung bình có hệ số đã nhân 10.",
        "constraints": "0 <= A, B, C <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 0 <= A, B, C <= 10.",
            "Subtest 2 (60%): 0 <= A, B, C <= 1000.",
        ],
        "examples": [
            {
                "input": "9 8 10",
                "explanation": (
                    "Tổng điểm có hệ số là 2 nhân 9 cộng 2 nhân 8 cộng 10 bằng 44. "
                    "Chia cho tổng hệ số 5 rồi nhân 10 ta thu được 44 nhân 10 chia 5 bằng 88. "
                    "Điểm tổng kết sau khi nhân 10 là 88."
                ),
            },
            {
                "input": "10 9 7",
                "explanation": (
                    "Hai môn hệ số hai đóng góp 20 và 18 điểm, cộng thêm 7 điểm Tin học thành tổng 45. "
                    "Lấy 45 chia 5 được điểm trung bình 9, nhân tiếp với 10 cho giá trị 90. "
                    "Số cần tìm là 90."
                ),
            },
        ],
        "solution": (
            "a, b, c = map(int, input().split())\n"
            "tong_he_so = 2 * a + 2 * b + c\n"
            "diem_x10 = (tong_he_so * 10) // 5\n"
            "print(diem_x10)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("0 0 0", 1),
            ("9 8 10", 1),
            ("10 9 7", 1),
            ("10 10 10", 1),
            ("100 95 80", 2),
            ("500 400 300", 2),
            ("1000 1000 1000", 2),
            ("750 825 910", 2),
            ("0 0 1000", 2),
            ("999 998 997", 2),
        ],
    },
    # 21. TT013
    {
        "id": "TT013",
        "title": "Xét danh hiệu học sinh xuất sắc",
        "filename": "KHENTHUONG.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Chuẩn bị lễ bế giảng cuối năm tại Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, ban thi đua rà soát hồ sơ trao giấy khen học sinh xuất sắc. "
            "Mỗi học sinh có điểm ba môn Toán, Tiếng Việt, Tin học cùng số ngày nghỉ trong cả năm. "
            "Tiêu chuẩn của nhà trường yêu cầu cả ba môn đều từ chín điểm trở lên, tổng điểm tối thiểu hai mươi tám và nghỉ không quá hai buổi. "
            "Hãy giúp cô giáo kiểm tra xem một bạn có đủ điều kiện nhận thưởng hay không."
        ),
        "requirement": (
            "Cho bốn số tự nhiên A, B, C, D lần lượt là điểm Toán, Tiếng Việt, Tin học và số ngày nghỉ học. "
            "Học sinh đạt danh hiệu xuất sắc nếu đồng thời thỏa mãn: A >= 9, B >= 9, C >= 9, A + B + C >= 28 và D <= 2. "
            "Hãy in YES nếu học sinh đủ điều kiện, ngược lại in NO."
        ),
        "inputDesc": "Một dòng duy nhất chứa bốn số tự nhiên A, B, C, D cách nhau bởi dấu cách.",
        "outputDesc": "Một dòng duy nhất ghi YES hoặc NO.",
        "constraints": "0 <= A, B, C <= 10; 0 <= D <= 30.",
        "subtests": [
            "Subtest 1 (40%): D = 0.",
            "Subtest 2 (60%): 0 <= D <= 30.",
        ],
        "examples": [
            {
                "input": "10 9 9 1",
                "explanation": (
                    "Cả ba môn đều đạt từ 9 trở lên với tổng điểm bằng 10 cộng 9 cộng 9 là 28, đạt đúng mức tối thiểu. "
                    "Bạn cũng chỉ nghỉ 1 buổi, nằm trong giới hạn cho phép không quá 2 buổi. "
                    "Mọi tiêu chí đều đạt nên kết quả là YES."
                ),
            },
            {
                "input": "9 9 9 0",
                "explanation": (
                    "Dù mỗi môn đều đạt 9 điểm và không nghỉ buổi nào, tổng ba môn chỉ bằng 27 nhỏ hơn mốc 28 theo quy định. "
                    "Chỉ cần thiếu một tiêu chuẩn là chưa đủ điều kiện nhận giấy khen. "
                    "Vì thế chương trình in ra NO."
                ),
            },
        ],
        "solution": (
            "a, b, c, d = map(int, input().split())\n"
            "if a >= 9 and b >= 9 and c >= 9 and (a + b + c >= 28) and d <= 2:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "a, b, c, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 10 10 0", 1),
            ("9 9 9 0", 1),
            ("10 10 8 0", 1),
            ("9 10 9 0", 1),
            ("10 9 9 1", 2),
            ("10 9 9 2", 2),
            ("10 9 9 3", 2),
            ("8 10 10 1", 2),
            ("10 10 9 2", 2),
            ("10 10 10 30", 2),
        ],
    },
    # 22. TT014
    {
        "id": "TT014",
        "title": "Đặt may đồng phục theo bậc giá",
        "filename": "DONGPHUC.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Câu lạc bộ Robotics Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê cần đặt may ít nhất N bộ đồng phục cho thành viên đi thi cấp thành phố. "
            "Xưởng may chiết khấu cả đơn hàng theo ba bậc: dưới hai mươi bộ giá P1, từ hai mươi đến bốn mươi chín bộ giá P2, từ năm mươi bộ trở lên giá P3 mỗi bộ. "
            "Thầy phụ trách thấy đôi khi đặt tròn lên mốc chiết khấu lại rẻ hơn đặt đúng số lượng. "
            "Hãy tính số tiền ít nhất để mua đủ từ N bộ trở lên."
        ),
        "requirement": (
            "Cần mua ít nhất N bộ đồng phục. Đơn giá cho toàn bộ đơn hàng là P1 nếu mua dưới 20 bộ, P2 nếu mua từ 20 đến 49 bộ, và P3 nếu mua từ 50 bộ trở lên (P3 <= P2 <= P1). "
            "Em được phép mua nhiều hơn N bộ nếu tổng số tiền rẻ hơn. "
            "Hãy tính số tiền nhỏ nhất cần chi để mua được ít nhất N bộ đồng phục."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương N là số bộ đồng phục tối thiểu cần có. "
            "Dòng 2 chứa ba số nguyên dương P1, P2, P3 cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là số tiền ít nhất phải trả.",
        "constraints": "1 <= N <= 10^4; 1 <= P3 <= P2 <= P1 <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 60; 1 <= P3 <= P2 <= P1 <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= P3 <= P2 <= P1 <= 10^5.",
        ],
        "examples": [
            {
                "input": "19\n100 90 80",
                "explanation": (
                    "Nếu đặt đúng 19 bộ theo giá 100 đồng mỗi bộ thì hết 1900 đồng. "
                    "Đặt lên tròn 20 bộ hưởng giá 90 đồng chỉ tốn 1800 đồng, còn đặt 50 bộ tốn 4000 đồng. "
                    "Phương án tiết kiệm nhất là mua 20 bộ với tổng chi phí 1800."
                ),
            },
            {
                "input": "48\n120 105 95",
                "explanation": (
                    "Mua đúng 48 bộ thuộc bậc giá 105 đồng sẽ phải trả 5040 đồng. "
                    "Nếu nâng đơn hàng lên 50 bộ để hưởng đơn giá 95 đồng thì tổng tiền chỉ còn 4750 đồng. "
                    "Số tiền ít nhất cần chi là 4750."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "p1, p2, p3 = map(int, input().split())\n"
            "if n < 20:\n"
            "    chi_phi = min(n * p1, 20 * p2, 50 * p3)\n"
            "elif n < 50:\n"
            "    chi_phi = min(n * p2, 50 * p3)\n"
            "else:\n"
            "    chi_phi = n * p3\n"
            "print(chi_phi)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "p1, p2, p3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("19\n100 90 80", 1),
            ("48\n120 105 95", 1),
            ("10\n100 90 15", 1),
            ("55\n200 150 100", 1),
            ("1\n100000 50000 10000", 2),
            ("19\n100000 96000 30000", 2),
            ("20\n100000 90000 35000", 2),
            ("49\n90000 85000 84000", 2),
            ("50\n100000 80000 60000", 2),
            ("10000\n100000 90000 80000", 2),
        ],
    },
    # 23. TT015
    {
        "id": "TT015",
        "title": "Nhật ký kho sách thư viện",
        "filename": "KHOSACH.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Thư viện xanh của Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê lưu sổ theo dõi số lượng truyện thiếu nhi trên kệ trong suốt một đợt đọc sách kéo dài N ngày. "
            "Trước khi đợt đọc sách bắt đầu, trên kệ đã xếp sẵn S cuốn truyện các loại. "
            "Mỗi ngày, cô thủ thư đều ghi lại số cuốn sách mới được bổ sung vào kho cùng số cuốn các bạn nhỏ mượn mang về nhà đọc. "
            "Cuối đợt, cô cần báo cáo số sách còn lại trên kệ sau ngày cuối cùng và mức sách tồn cao nhất từng ghi nhận vào cuối một ngày."
        ),
        "requirement": (
            "Ban đầu kho thư viện có S cuốn sách. Trong N ngày liên tiếp, ngày thứ i nhập thêm a_i cuốn và cho mượn b_i cuốn (luôn đảm bảo số sách tồn cuối mỗi ngày không âm). "
            "Hãy in ra hai dòng: dòng 1 là số sách tồn kho sau khi kết thúc ngày thứ N, dòng 2 là số sách tồn kho cao nhất từng đạt được sau kết thúc một ngày trong N ngày đó."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên N và S cách nhau bởi dấu cách. "
            "N dòng tiếp theo, mỗi dòng chứa hai số tự nhiên a_i và b_i cách nhau bởi dấu cách là số sách nhập và cho mượn của ngày thứ i."
        ),
        "outputDesc": (
            "Gồm 2 dòng: dòng 1 ghi số sách tồn cuối ngày thứ N, dòng 2 ghi số sách tồn cao nhất đạt được sau một ngày trong N ngày."
        ),
        "constraints": "1 <= N <= 10^4; 0 <= S, a_i, b_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 0 <= S, a_i, b_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 0 <= S, a_i, b_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "3 50\n20 10\n15 5\n5 25",
                "explanation": (
                    "Bắt đầu từ 50 cuốn, cuối ngày một kho tăng lên 60 cuốn và cuối ngày hai đạt đỉnh 70 cuốn. "
                    "Sang ngày ba nhập 5 cuốn nhưng cho mượn 25 cuốn nên cuối đợt còn lại 50 cuốn. "
                    "Hai giá trị cần báo cáo trên hai dòng lần lượt là 50 và 70."
                ),
            },
            {
                "input": "4 100\n10 30\n25 5\n0 15\n5 10",
                "explanation": (
                    "Số sách tồn kho vào cuối bốn ngày lần lượt biến động thành 80, 100, 85 và 80 cuốn. "
                    "Như vậy lượng sách còn lại cuối ngày thứ tư là 80 cuốn. "
                    "Mức cao nhất ghi nhận sau một ngày rơi vào ngày thứ hai với 100 cuốn."
                ),
            },
        ],
        "solution": (
            "n, s = map(int, input().split())\n"
            "hien_tai = s\n"
            "cao_nhat = -1\n"
            "for i in range(n):\n"
            "    nhap, muon = map(int, input().split())\n"
            "    hien_tai = hien_tai + nhap - muon\n"
            "    if hien_tai > cao_nhat:\n"
            "        cao_nhat = hien_tai\n"
            "print(hien_tai)\n"
            "print(cao_nhat)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "for i in range(n):\n"
            "    nhap, muon = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 10\n5 15", 1),
            ("3 50\n20 10\n15 5\n5 25", 1),
            ("4 100\n10 30\n25 5\n0 15\n5 10", 1),
            ("2 0\n30 10\n20 5", 1),
            ("5 100000\n50000 0\n50000 0\n0 100000\n0 50000\n0 50000", 2),
            ("6 1000\n200 100\n300 400\n500 100\n100 600\n400 200\n100 100", 2),
            ("5 500\n0 100\n0 100\n0 100\n0 100\n0 100", 2),
            ("7 0\n100000 0\n100000 0\n100000 0\n0 50000\n0 50000\n10000 20000\n5000 10000", 2),
            ("8 25000\n10000 5000\n20000 10000\n5000 30000\n15000 5000\n30000 10000\n0 25000\n5000 5000\n1000 16000", 2),
            ("6 80000\n20000 50000\n60000 10000\n0 90000\n100000 20000\n10000 30000\n5000 15000", 2),
        ],
    },
    # 24. TT016
    {
        "id": "TT016",
        "title": "Tính phí bãi giữ xe thông minh",
        "filename": "GUIXE.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Bãi đỗ xe thông minh gần cầu Rồng ở Đà Nẵng tính cước rõ ràng theo từng chu kỳ hai mươi bốn giờ liên tiếp. "
            "Trong mỗi chu kỳ, giờ đầu tiên thu P1, từ giờ thứ hai đến giờ thứ năm thu P2 mỗi giờ, còn từ giờ thứ sáu trở đi thu P3 mỗi giờ. "
            "Mỗi chu kỳ hai mươi bốn giờ chỉ thu tối đa mức trần M đồng, và phần giờ lẻ cuối cùng cũng áp dụng đúng quy định này. "
            "Hãy lập trình tính tổng tiền gửi xe cho T giờ liên tục."
        ),
        "requirement": (
            "Cho thời gian gửi xe T giờ và bốn mức giá P1, P2, P3, M. "
            "Mỗi ngày trọn vẹn 24 giờ được tính phí theo bậc: giờ thứ 1 giá P1, từ giờ 2 đến giờ 5 giá P2/giờ, từ giờ 6 đến giờ 24 giá P3/giờ, nhưng không vượt quá trần M đồng/ngày. "
            "Phần giờ lẻ còn dư (nếu có, từ 1 đến 23 giờ) cũng tính theo đúng bậc giá đó và không vượt quá trần M đồng. "
            "Hãy tính tổng số tiền gửi xe cho T giờ."
        ),
        "inputDesc": (
            "Dòng 1 chứa số nguyên dương T là tổng số giờ gửi xe. "
            "Dòng 2 chứa bốn số nguyên dương P1, P2, P3, M cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là tổng tiền gửi xe phải trả.",
        "constraints": "1 <= T <= 10^9; 1 <= P1, P2, P3, M <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T <= 1000; 1 <= P1, P2, P3, M <= 1000.",
            "Subtest 2 (60%): 1 <= T <= 10^9; 1 <= P1, P2, P3, M <= 10^6.",
        ],
        "examples": [
            {
                "input": "8\n20 15 10 100",
                "explanation": (
                    "Gửi xe 8 giờ chưa đủ một ngày nên tính giờ đầu 20, bốn giờ kế 60 và ba giờ cuối 30 thành 110 đồng. "
                    "Do tổng này vượt mức trần 100 đồng một chu kỳ nên hệ thống chỉ thu tối đa 100 đồng. "
                    "Tổng tiền khách phải trả là 100."
                ),
            },
            {
                "input": "27\n20 15 10 120",
                "explanation": (
                    "27 giờ gồm 1 ngày tròn 24 giờ và 3 giờ lẻ. "
                    "Một ngày tròn có cước bậc thang 20 cộng 60 cộng 190 là 270 đồng, bị giới hạn ở mức trần 120 đồng; còn 3 giờ lẻ tính 20 cộng 30 bằng 50 đồng. "
                    "Cộng cả hai phần lại, tổng tiền gửi xe bằng 170."
                ),
            },
        ],
        "solution": (
            "t = int(input())\n"
            "p1, p2, p3, m = map(int, input().split())\n"
            "ngay = t // 24\n"
            "du = t % 24\n"
            "phi_ngay = p1 + 4 * p2 + 19 * p3\n"
            "if phi_ngay > m:\n"
            "    phi_ngay = m\n"
            "if du == 0:\n"
            "    phi_du = 0\n"
            "elif du == 1:\n"
            "    phi_du = p1\n"
            "elif du <= 5:\n"
            "    phi_du = p1 + (du - 1) * p2\n"
            "else:\n"
            "    phi_du = p1 + 4 * p2 + (du - 5) * p3\n"
            "if phi_du > m:\n"
            "    phi_du = m\n"
            "print(ngay * phi_ngay + phi_du)"
        ),
        "starterCode": (
            "t = int(input())\n"
            "p1, p2, p3, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1\n20 15 10 100", 1),
            ("8\n20 15 10 100", 1),
            ("27\n20 15 10 120", 1),
            ("24\n10 10 10 500", 1),
            ("1000000000\n50000 30000 20000 200000", 2),
            ("999999999\n100000 80000 50000 1000000", 2),
            ("240000000\n25000 20000 15000 500000", 2),
            ("5\n100000 50000 20000 150000", 2),
            ("1\n500000 400000 300000 100000", 2),
            ("1000000000\n1000000 1000000 1000000 1000000", 2),
        ],
    },
    # 25. TT017
    {
        "id": "TT017",
        "title": "In tài liệu bằng hai máy tốc độ cao",
        "filename": "INNHANH.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trước ngày thi Tin học trẻ thành phố Đà Nẵng, phòng giáo vụ cần in gấp ít nhất N trang đề ôn tập phát cho học sinh tiểu học. "
            "Phòng có hai máy in laser hoạt động độc lập và cùng bắt đầu chạy ngay tại giây đầu tiên. "
            "Máy thứ nhất in trọn vẹn mỗi trang hết đúng X giây, còn máy thứ hai cần đúng Y giây cho mỗi trang giấy. "
            "Cô văn thư muốn biết cần chờ ít nhất bao nhiêu giây để hai máy in xong tối thiểu N trang."
        ),
        "requirement": (
            "Có hai máy in chạy đồng thời từ giây thứ 0. Máy thứ nhất in xong 1 trang sau mỗi X giây, máy thứ hai in xong 1 trang sau mỗi Y giây. "
            "Sau T giây, tổng số trang in hoàn chỉnh của hai máy là phần nguyên của T/X cộng phần nguyên của T/Y. "
            "Hãy tìm thời gian T (giây) nhỏ nhất để in được ít nhất N trang."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số nguyên dương N, X, Y cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là số giây ít nhất cần thiết.",
        "constraints": "1 <= N <= 10^12; 1 <= X, Y <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000; 1 <= X, Y <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= X, Y <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 2 3",
                "explanation": (
                    "Sau 5 giây, máy một in xong 2 trang và máy hai in xong 1 trang, tổng mới được 3 trang chưa đủ 5. "
                    "Đến giây thứ 6, máy một in được 3 trang và máy hai in được 2 trang, đạt vừa tròn 5 trang. "
                    "Thời gian tối thiểu cần chờ là 6 giây."
                ),
            },
            {
                "input": "10 4 6",
                "explanation": (
                    "Tại thời điểm 23 giây, máy một hoàn thành 5 trang và máy hai hoàn thành 3 trang, tổng mới bằng 8 trang. "
                    "Bước sang giây thứ 24, máy một có 6 trang còn máy hai có 4 trang, vừa đủ 10 trang yêu cầu. "
                    "Do đó cần tối thiểu 24 giây."
                ),
            },
        ],
        "solution": (
            "n, x, y = map(int, input().split())\n"
            "lo = 1\n"
            "hi = n * min(x, y)\n"
            "while lo < hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    if mid // x + mid // y >= n:\n"
            "        hi = mid\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "print(lo)"
        ),
        "starterCode": (
            "n, x, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 5 7", 1),
            ("5 2 3", 1),
            ("10 4 6", 1),
            ("100 10 10", 1),
            ("1000000000000 1000000 1000000", 2),
            ("1000000000000 1 1000000", 2),
            ("999999999999 3 7", 2),
            ("500000000000 123456 654321", 2),
            ("1000000000000 999999 1000000", 2),
            ("123456789012 999983 999979", 2),
        ],
    },
]
