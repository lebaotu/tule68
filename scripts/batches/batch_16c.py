# -*- coding: utf-8 -*-
"""
Đợt 16c: 28 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: mo-phong (MP096–MP102), luoi-hinh (LH096–LH102),
toi-uu (TU096–TU102), thuc-te (TT096–TT102).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM MO-PHONG (7 bài: MP096 - MP102)
    # ------------------------------------------------------------------

    # 1. MP096
    {
        "id": "MP096",
        "title": "Thống kê tổng số tầng đi lên và đi xuống của thang máy",
        "filename": "THANGMAYLENXUONG.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiếc thang máy tại trung tâm học tập cộng đồng phường Hải Châu ban đầu đang dừng "
            "tại tầng S. Trong buổi sáng, thang máy nhận liên tiếp N lượt bấm gọi đến các tầng "
            "f_1, f_2, ..., f_N theo đúng thứ tự. Mỗi lần di chuyển thẳng từ tầng hiện tại sang "
            "tầng kế tiếp, bộ đếm kỹ thuật ghi riêng quãng đường đi lên (tính bằng số tầng) và "
            "quãng đường đi xuống để bảo dưỡng dây cáp. Sau hết N lượt, tổng số tầng thang máy "
            "đã đi lên và tổng số tầng đã đi xuống là bao nhiêu?"
        ),
        "requirement": (
            "Cho tầng xuất phát S và dãy N tầng điểm đến f_1..f_N. Tính tổng số tầng di chuyển "
            "chiều đi lên và tổng số tầng di chuyển chiều đi xuống."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và S. Dòng thứ hai chứa N số tầng f_1..f_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là tổng số tầng đi lên và đi xuống.",
        "constraints": "1 <= N <= 10^4; 1 <= S, f_i <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "5 3\n7 2 2 9 4",
                "explanation": (
                    "Từ tầng 3 lên 7 (+4 lên), xuống 2 (+5 xuống), giữ nguyên 2 (0), lên 9 (+7 lên) và xuống 4 (+5 xuống). "
                    "Tổng đi lên là 4 + 7 = 11 tầng và tổng đi xuống là 5 + 5 = 10 tầng, in 11 10."
                ),
            },
            {
                "input": "4 1\n5 10 15 20",
                "explanation": (
                    "Thang máy chỉ đi lên liên tục từ tầng 1 lên 20, tổng đi lên là 19 tầng và không đi xuống tầng nào. "
                    "Kết quả là 19 0."
                ),
            },
        ],
        "steps": [
            "Đọc N, tầng xuất phát S và danh sách các tầng đích F; đặt cur = S, len_t = 0, xuong_t = 0.",
            "Duyệt từng tầng đích x trong F: nếu x > cur thì cộng (x - cur) vào len_t, nếu x < cur thì cộng (cur - x) vào xuong_t, rồi cập nhật cur = x.",
            "Kết thúc vòng lặp, in len_t và xuong_t.",
        ],
        "solution": (
            "# Theo dõi tầng hiện tại và cộng dồn riêng chênh lệch đi lên và đi xuống\n"
            "n, s = map(int, input().split())\n"
            "f = list(map(int, input().split()))\n"
            "cur = s\n"
            "len_t = 0\n"
            "xuong_t = 0\n"
            "for x in f:\n"
            "    if x > cur:\n"
            "        len_t += x - cur\n"
            "    elif x < cur:\n"
            "        xuong_t += cur - x\n"
            "    cur = x\n"
            "print(len_t, xuong_t)"
        ),
        "starterCode": (
            "n, s = map(int, input().split())\n"
            "f = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 3\n7 2 2 9 4", 1),
            ("4 1\n5 10 15 20", 1),
            ("3 10\n10 10 10", 1),
            ("4 20\n15 10 5 1", 1),
            ("500 50\n" + " ".join(str((i * 19) % 100 + 1) for i in range(500)), 2),
            ("2000 1\n" + " ".join(["100", "1"] * 1000), 2),
            ("5000 25\n" + " ".join(str((i * 37) % 100 + 1) for i in range(5000)), 2),
            ("10000 100\n" + " ".join(["1", "100"] * 5000), 2),
            ("8000 10\n" + " ".join(str((i % 50) + 1) for i in range(8000)), 2),
            ("10000 50\n" + " ".join(["50"] * 9999 + ["1"]), 2),
        ],
    },

    # 2. MP097
    {
        "id": "MP097",
        "title": "Mô phỏng quân cờ nhảy trên băng ô có chắn biên",
        "filename": "NHAYOTRUCBIEN.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên bàn trò chơi gồm N ô thẳng hàng đánh số 1..N tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "mỗi ô i ghi điểm thưởng a_i. Quân cờ bắt đầu tại ô 1 (nhận ngay điểm a_1). Người chơi "
            "thực hiện Q lệnh di chuyển d_j: dương thì tiến phải, âm thì lùi trái; nếu tràn biên thì "
            "dừng sát ở ô 1 hoặc ô N. Sau mỗi lệnh, người chơi được cộng điểm của ô đang đứng. Kết "
            "thúc Q lệnh, quân cờ dừng ở ô nào và đạt tổng điểm bao nhiêu?"
        ),
        "requirement": (
            "Cho N ô có điểm a_1..a_N và Q bước nhảy d_j (có thể âm hoặc dương). Xuất phát ở ô 1 "
            "với điểm ban đầu a_1; sau mỗi bước, vị trí mới = min(N, max(1, pos + d_j)) và cộng "
            "a[pos] vào tổng điểm. In vị trí cuối và tổng điểm."
        ),
        "inputDesc": "Dòng 1: N và Q. Dòng 2: N số a_1..a_N. Dòng 3: Q số nguyên d_1..d_Q.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là vị trí ô cuối cùng và tổng điểm đạt được.",
        "constraints": "3 <= N <= 10^4; 1 <= Q <= 10^4; 1 <= a_i <= 1 000; -10^4 <= d_j <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 1 <= Q <= 100.",
            "Subtest 2 (60%): 3 <= N <= 10^4; 1 <= Q <= 10^4.",
        ],
        "examples": [
            {
                "input": "5 4\n10 20 30 40 50\n2 5 -3 -10",
                "explanation": (
                    "Bắt đầu ở ô 1 (+10). Bước +2 tới ô 3 (+30); bước +5 bị chặn biên ở ô 5 (+50); "
                    "bước -3 về ô 2 (+20); bước -10 bị chặn ở ô 1 (+10). Vị trí cuối là 1 và tổng điểm 120, in 1 120."
                ),
            },
            {
                "input": "4 3\n5 8 12 7\n1 1 -1",
                "explanation": (
                    "Lộ trình các ô lần lượt là 1 (+5) -> 2 (+8) -> 3 (+12) -> 2 (+8). "
                    "Vị trí cuối cùng là ô 2 và tổng điểm bằng 33 nên kết quả là 2 33."
                ),
            },
        ],
        "steps": [
            "Đọc N, Q, mảng điểm A (đánh chỉ số 1..N) và mảng bước nhảy D.",
            "Khởi tạo vị trí pos = 1 và tổng điểm tong = A[1].",
            "Với mỗi bước d trong D: cập nhật pos = pos + d, chặn lại trong đoạn [1, N], rồi cộng A[pos] vào tong; cuối cùng in pos và tong.",
        ],
        "solution": (
            "# Mô phỏng bước nhảy có kẹp biên [1, N] và cộng dồn điểm tại mỗi vị trí dừng\n"
            "n, q = map(int, input().split())\n"
            "a = [0] + list(map(int, input().split()))\n"
            "buoc = list(map(int, input().split()))\n"
            "pos = 1\n"
            "tong = a[1]\n"
            "for d in buoc:\n"
            "    pos += d\n"
            "    if pos < 1:\n"
            "        pos = 1\n"
            "    elif pos > n:\n"
            "        pos = n\n"
            "    tong += a[pos]\n"
            "print(pos, tong)"
        ),
        "starterCode": (
            "n, q = map(int, input().split())\n"
            "a = [0] + list(map(int, input().split()))\n"
            "buoc = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 4\n10 20 30 40 50\n2 5 -3 -10", 1),
            ("4 3\n5 8 12 7\n1 1 -1", 1),
            ("3 2\n4 9 6\n0 0", 1),
            ("6 3\n1 2 3 4 5 6\n10 -2 1", 1),
            ("500 500\n" + " ".join(str((i % 50) + 1) for i in range(500)) + "\n" + " ".join(str(20 if i % 2 == 0 else -15) for i in range(500)), 2),
            ("2000 3000\n" + " ".join(["1000"] * 2000) + "\n" + " ".join(["5000", "-5000"] * 1500), 2),
            ("5000 5000\n" + " ".join(str((i * 7) % 1000 + 1) for i in range(5000)) + "\n" + " ".join(str((i % 31) - 15) for i in range(5000)), 2),
            ("10000 10000\n" + " ".join(str((i % 1000) + 1) for i in range(10000)) + "\n" + " ".join(["1"] * 10000), 2),
            ("10000 10000\n" + " ".join(["999"] * 10000) + "\n" + " ".join(["-10000"] * 10000), 2),
            ("8000 9000\n" + " ".join(str((i * 13) % 500 + 1) for i in range(8000)) + "\n" + " ".join(str(100 if i % 3 != 0 else -150) for i in range(9000)), 2),
        ],
    },

    # 3. MP098
    {
        "id": "MP098",
        "title": "Quầy vé trò chơi kiểm tra khả năng thối tiền lẻ",
        "filename": "QUAYVETHOITIEN.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Tại hội chợ tuổi thơ phường An Hải, mỗi vé trò chơi có giá đúng 5 nghìn đồng. Có N "
            "bạn nhỏ xếp thành một hàng dài mua lần lượt từng vé một; mỗi bạn chỉ mang đúng một "
            "tờ tiền mệnh giá 5 nghìn, 10 nghìn hoặc 20 nghìn đồng. Lúc mới mở quầy, ngăn kéo "
            "không có sẵn đồng tiền lẻ nào cả. Cô bán vé phải thối đủ tiền thừa cho từng người "
            "ngay lúc họ mua theo đúng thứ tự hàng chờ. Liệu cô có thể phục vụ trọn vẹn cả N bạn "
            "mà không bị thiếu tiền lẻ hay không?"
        ),
        "requirement": (
            "Cho dãy N tờ tiền khách đưa (chỉ gồm các giá trị 5, 10, 20), giá vé bằng 5 và ban đầu "
            "quầy không có tiền lẻ. Kiểm tra xem có thể thối đúng tiền cho mọi khách theo thứ tự không."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số thuộc tập {5, 10, 20}.",
        "outputDesc": "In ra YES nếu thối tiền thành công cho cả N khách, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^5; a_i thuộc {5, 10, 20}.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n5 5 5 10 20",
                "explanation": (
                    "Ba bạn đầu trả 5 nên quầy có ba tờ 5; bạn thứ 4 trả 10 được thối một tờ 5 (còn hai tờ 5 và một tờ 10). "
                    "Bạn cuối trả 20 được thối một tờ 10 và một tờ 5, phục vụ trọn vẹn nên in YES."
                ),
            },
            {
                "input": "4\n5 10 10 20",
                "explanation": (
                    "Khách 1 đưa 5 (quầy có một tờ 5), khách 2 đưa 10 được thối tờ 5 (quầy còn một tờ 10, hết tờ 5). "
                    "Đến khách 3 đưa 10 cần thối 5 nhưng quầy không còn tờ 5 nào nên in NO."
                ),
            },
        ],
        "steps": [
            "Khởi tạo hai biến đếm so5 = 0 và so10 = 0 lưu số tờ 5 nghìn và 10 nghìn hiện có trong ngăn kéo.",
            "Duyệt từng khách trả x: nếu x == 5 thì tăng so5; nếu x == 10 thì cần 1 tờ 5 (nếu so5 == 0 thì dừng và báo NO, ngược lại giảm so5, tăng so10).",
            "Nếu x == 20 (cần thối 15): ưu tiên dùng 1 tờ 10 + 1 tờ 5 trước (để giữ tờ 5 linh hoạt hơn); nếu không có tờ 10 thì dùng 3 tờ 5; nếu cả hai đều không đủ thì báo NO.",
        ],
        "solution": (
            "# Mô phỏng quầy vé ưu tiên thối tờ 10 + tờ 5 trước khi dùng ba tờ 5 cho khách đưa 20\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "c5 = 0\n"
            "c10 = 0\n"
            "ok = True\n"
            "for x in a:\n"
            "    if x == 5:\n"
            "        c5 += 1\n"
            "    elif x == 10:\n"
            "        if c5 > 0:\n"
            "            c5 -= 1\n"
            "            c10 += 1\n"
            "        else:\n"
            "            ok = False\n"
            "            break\n"
            "    else:\n"
            "        if c10 > 0 and c5 > 0:\n"
            "            c10 -= 1\n"
            "            c5 -= 1\n"
            "        elif c5 >= 3:\n"
            "            c5 -= 3\n"
            "        else:\n"
            "            ok = False\n"
            "            break\n"
            "if ok:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n5 5 5 10 20", 1),
            ("4\n5 10 10 20", 1),
            ("1\n10", 1),
            ("6\n5 5 5 5 20 10", 1),
            ("1000\n" + " ".join(["5", "10"] * 500), 2),
            ("10000\n" + " ".join(["5"] * 6000 + ["20"] * 2000 + ["10"] * 2000), 2),
            ("50000\n" + " ".join(["5", "5", "10", "20"] * 12500), 2),
            ("100000\n" + " ".join(["5"] * 50000 + ["10"] * 25000 + ["20"] * 25000), 2),
            ("100000\n" + " ".join(["5"] * 49999 + ["10"] * 50001), 2),
            ("80000\n" + " ".join(["5", "5", "5", "20"] * 20000), 2),
        ],
    },

    # 4. MP099
    {
        "id": "MP099",
        "title": "Hàng đợi máy in trường học và thời gian chờ lâu nhất",
        "filename": "MAYINCHOXULY.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Phòng văn thư Trường Tiểu học Huỳnh Ngọc Huệ có một chiếc máy in dùng chung phục vụ "
            "N lệnh in gửi tới theo thứ tự thời gian không giảm t_1 <= t_2 <= ... <= t_N (tính bằng "
            "giây). Lệnh in thứ i cần đúng d_i giây để in xong. Máy in chỉ xử lý từng lệnh một theo "
            "đúng thứ tự đến: nếu máy đang rảnh khi lệnh tới thì in ngay tại thời điểm t_i, ngược "
            "lại lệnh phải chờ đến khi lệnh trước in xong. Hãy tính thời điểm in xong toàn bộ N lệnh "
            "và thời gian chờ lớn nhất của một lệnh in."
        ),
        "requirement": (
            "Cho N cặp (t_i, d_i) với t_1 <= t_2 <= ... <= t_N. Mô phỏng hàng đợi máy in đơn theo "
            "thứ tự đến; in thời điểm hoàn thành lệnh cuối và max(bat_dau_i - t_i)."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. N dòng tiếp theo, mỗi dòng chứa hai số nguyên t_i và d_i.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là thời điểm hoàn thành cuối cùng và thời gian chờ lâu nhất.",
        "constraints": "1 <= N <= 10^4; 0 <= t_1 <= ... <= t_N <= 10^5; 1 <= d_i <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "4\n1 5\n2 4\n6 3\n20 2",
                "explanation": (
                    "Lệnh 1 in từ 1..6 (chờ 0); lệnh 2 tới lúc 2 phải chờ đến 6 (chờ 4) rồi xong lúc 10; "
                    "lệnh 3 tới lúc 6 chờ đến 10 (chờ 4) xong lúc 13; lệnh 4 tới lúc 20 in ngay xong lúc 22 (chờ 0), in 22 4."
                ),
            },
            {
                "input": "3\n0 10\n1 5\n2 3",
                "explanation": (
                    "Lệnh 1 chạy 0..10 (chờ 0), lệnh 2 chạy 10..15 (chờ 9) và lệnh 3 chạy 15..18 (chờ 13). "
                    "Thời điểm hoàn thành cuối là 18 và thời gian chờ lâu nhất là 13, kết quả là 18 13."
                ),
            },
        ],
        "steps": [
            "Đọc N, khởi tạo thời điểm máy rảnh ranh = 0 và thời gian chờ lớn nhất max_cho = 0.",
            "Với mỗi lệnh in (t, d): thời điểm bắt đầu in là bd = max(t, ranh), thời gian chờ là cho = bd - t.",
            "Cập nhật max_cho = max(max_cho, cho) và ranh = bd + d; sau N lệnh in ra ranh và max_cho.",
        ],
        "solution": (
            "# Mô phỏng hàng đợi máy in đơn bằng biến thời điểm máy rảnh trong O(N)\n"
            "n = int(input())\n"
            "ranh = 0\n"
            "max_cho = 0\n"
            "for _ in range(n):\n"
            "    t, d = map(int, input().split())\n"
            "    bd = t if t > ranh else ranh\n"
            "    cho = bd - t\n"
            "    if cho > max_cho:\n"
            "        max_cho = cho\n"
            "    ranh = bd + d\n"
            "print(ranh, max_cho)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n1 5\n2 4\n6 3\n20 2", 1),
            ("3\n0 10\n1 5\n2 3", 1),
            ("2\n5 3\n10 4", 1),
            ("1\n0 100", 1),
            ("200\n" + "\n".join(f"{i * 5} {(i % 10) + 1}" for i in range(200)), 2),
            ("1000\n" + "\n".join(f"{i} 10" for i in range(1000)), 2),
            ("5000\n" + "\n".join(f"{i * 20} 15" for i in range(5000)), 2),
            ("10000\n" + "\n".join(f"{i * 10} 1000" for i in range(10000)), 2),
            ("8000\n" + "\n".join(f"{i * 12} {(i % 25) + 1}" for i in range(8000)), 2),
            ("10000\n" + "\n".join(f"0 500" for _ in range(10000)), 2),
        ],
    },

    # 5. MP100
    {
        "id": "MP100",
        "title": "Phát phiếu thưởng tăng dần vòng tròn tìm lượt cuối cùng",
        "filename": "PHATPHIEUTANGDAN.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Tại hội trại phường Sơn Trà có N bạn ngồi vòng tròn (1..N) và hộp đựng K phiếu thưởng "
            "(K tới 10^12). Anh phụ trách phát tăng dần từng lượt: lượt 1 phát 1 phiếu cho bạn 1, "
            "lượt 2 phát 2 phiếu cho bạn 2, cứ thế lượt m phát m phiếu cho bạn ((m - 1) % N + 1). "
            "Nếu số phiếu còn lại nhỏ hơn m thì trao hết phần dư đó cho bạn đang tới lượt rồi dừng "
            "ngay. Bạn nhận lượt cuối là bạn số mấy và nhận bao nhiêu phiếu ở lượt cuối đó?"
        ),
        "requirement": (
            "Cho N bạn và K phiếu thưởng. Phát lần lượt 1, 2, 3, ... phiếu xoay vòng 1..N (nếu còn "
            "dư ít hơn yêu cầu lượt tiếp theo thì trao hết phần dư cho người tiếp theo). Tìm số thứ "
            "tự người nhận cuối cùng và số phiếu người đó nhận ở lượt cuối."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số hiệu bạn nhận cuối cùng và số phiếu ở lượt cuối.",
        "constraints": "2 <= N <= 10^5; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= K <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "4 12",
                "explanation": (
                    "Bốn lượt đầu phát lần lượt 1, 2, 3 và 4 phiếu cho các bạn 1, 2, 3, 4 (tổng 10 phiếu). "
                    "Còn dư 2 phiếu (< 5) nên trao cả 2 phiếu đó cho bạn số 1 ở lượt thứ 5, in 1 2."
                ),
            },
            {
                "input": "3 6",
                "explanation": (
                    "Lượt 1 phát 1 cho bạn 1, lượt 2 phát 2 cho bạn 2 và lượt 3 phát 3 cho bạn 3 là vừa hết đúng 6 phiếu. "
                    "Bạn cuối cùng là bạn 3 và nhận 3 phiếu ở lượt cuối, kết quả là 3 3."
                ),
            },
        ],
        "steps": [
            "Tìm số lượt phát trọn vẹn lớn nhất m thỏa mãn m * (m + 1) // 2 <= K bằng căn nguyên của 2 * K và hiệu chỉnh ±1.",
            "Tính phần phiếu còn dư sau m lượt trọn vẹn: du = K - m * (m + 1) // 2.",
            "Nếu du == 0 thì lượt cuối chính là lượt m (bạn (m - 1) % N + 1 nhận m phiếu); nếu du > 0 thì lượt cuối là lượt m + 1 (bạn m % N + 1 nhận du phiếu).",
        ],
        "solution": (
            "# Tìm số lượt trọn vẹn m thỏa m*(m+1)//2 <= K bằng căn nguyên chính xác O(1)\n"
            "n, k = map(int, input().split())\n"
            "m = int((2 * k) ** 0.5)\n"
            "while (m + 1) * (m + 2) // 2 <= k:\n"
            "    m += 1\n"
            "while m * (m + 1) // 2 > k:\n"
            "    m -= 1\n"
            "du = k - m * (m + 1) // 2\n"
            "if du == 0:\n"
            "    print((m - 1) % n + 1, m)\n"
            "else:\n"
            "    print(m % n + 1, du)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 12", 1),
            ("3 6", 1),
            ("5 1", 1),
            ("3 10", 1),
            ("10 1000", 2),
            ("100 5050", 2),
            ("100000 1000000000000", 2),
            ("99991 999999999999", 2),
            ("7 123456789012", 2),
            ("50000 500000500000", 2),
        ],
    },

    # 6. MP101
    {
        "id": "MP101",
        "title": "Đếm số ngày nuôi hạt giống nhân đôi trừ thu hoạch đạt mục tiêu",
        "filename": "GIEOHATNHANDOI.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong vườn thí nghiệm sinh học mô phỏng của phường Cẩm Lệ, vào ngày thứ 1 trong nhà "
            "kính có đúng A hạt giống. Cứ sang mỗi ngày tiếp theo, toàn bộ số hạt giống hiện có "
            "đều tự nhân đôi số lượng, sau đó trạm trích thu hoạch bớt đúng B hạt (luôn bảo đảm "
            "B < A nên số hạt tăng dần qua từng ngày). Hỏi đến ngày thứ mấy (tính từ ngày 1) thì "
            "số hạt giống đạt ít nhất mục tiêu M (có thể lên tới 10^15)?"
        ),
        "requirement": (
            "Cho A, B, M (0 <= B < A <= M <= 10^15). Ngày 1 có x = A hạt; mỗi ngày kế tiếp cập nhật "
            "x = 2 * x - B. Tìm số thứ tự ngày nhỏ nhất đạt x >= M."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên A, B, M cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là ngày đầu tiên số hạt đạt ít nhất M.",
        "constraints": "1 <= A <= 10^6; 0 <= B < A; A <= M <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): A <= M <= 10^6.",
            "Subtest 2 (60%): A <= M <= 10^15.",
        ],
        "examples": [
            {
                "input": "5 3 20",
                "explanation": (
                    "Ngày 1 có 5 hạt; ngày 2 có 2×5 - 3 = 7 hạt; ngày 3 có 2×7 - 3 = 11 hạt; ngày 4 có 2×11 - 3 = 19 hạt; "
                    "ngày 5 có 2×19 - 3 = 35 >= 20 nên đạt mục tiêu vào ngày thứ 5."
                ),
            },
            {
                "input": "10 4 30",
                "explanation": (
                    "Ngày 1: 10 hạt, ngày 2: 16 hạt, ngày 3: 28 hạt và ngày 4: 52 >= 30 hạt. "
                    "Vì vậy đáp án là 4."
                ),
            },
        ],
        "steps": [
            "Nhận xét đặt hiệu d = x - B > 0: sau mỗi ngày giá trị mới (2*x - B) - B = 2*(x - B) tăng gấp đôi theo hàm mũ.",
            "Do hiệu tăng gấp đôi mỗi ngày, ngay cả khi M = 10^15 và A - B = 1 thì chỉ sau tối đa 51 ngày số hạt chắc chắn vượt M.",
            "Mô phỏng trực tiếp từng ngày: khởi tạo ngay = 1, hat = A; lặp trong khi hat < M thì hat = 2 * hat - B và ngay += 1, rồi in ngay.",
        ],
        "solution": (
            "# Mô phỏng trực tiếp: do (hat - B) nhân đôi mỗi ngày nên tối đa ~52 bước cho M <= 10^15\n"
            "a, b, m = map(int, input().split())\n"
            "ngay = 1\n"
            "hat = a\n"
            "while hat < m:\n"
            "    hat = 2 * hat - b\n"
            "    ngay += 1\n"
            "print(ngay)"
        ),
        "starterCode": (
            "a, b, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 3 20", 1),
            ("10 4 30", 1),
            ("7 0 7", 1),
            ("6 5 100", 1),
            ("100 99 1000000", 2),
            ("2 1 1000000000000000", 2),
            ("1000000 999999 1000000000000000", 2),
            ("500 200 987654321012345", 2),
            ("10 0 10240", 2),
            ("1000 500 500000000000000", 2),
        ],
    },

    # 7. MP102
    {
        "id": "MP102",
        "title": "Đưa số lớn N về 0 bằng phép trừ 1 và chia cho K ít bước nhất",
        "filename": "GIAMNVE0CHIAK.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên máy tính bảng ở phòng STEM phường Hòa Khánh có một trò chơi rút gọn số nguyên "
            "dương lớn N về đúng 0 bằng ít thao tác nhất. Ở mỗi thao tác, người chơi chỉ được chọn "
            "một trong hai phím bấm: phím A giảm số hiện tại đi 1 đơn vị, hoặc phím B chia số hiện "
            "tại cho K (phím B chỉ bấm được khi số hiện tại chia hết cho K). Với N lên tới 10^12, "
            "số thao tác ít nhất để đưa N về 0 là bao nhiêu?"
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K (K >= 2). Mỗi bước giảm N đi 1 hoặc chia N cho K (khi "
            "N % K == 0). Tìm số bước ít nhất để đưa N về đúng 0."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số thao tác ít nhất.",
        "constraints": "1 <= N <= 10^12; 2 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 2 <= K <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 2 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "59 3",
                "explanation": (
                    "Giảm 2 lần về 57, chia 3 thành 19; giảm 1 về 18, chia 3 thành 6, chia 3 thành 2; giảm 2 lần về 0. "
                    "Tổng cộng mất 2 + 1 + 1 + 1 + 1 + 2 = 8 thao tác."
                ),
            },
            {
                "input": "20 5",
                "explanation": (
                    "Chia 5 thành 4 (1 bước), sau đó vì 4 < 5 nên giảm 1 liên tiếp 4 lần về 0. "
                    "Tổng cộng cần đúng 5 thao tác."
                ),
            },
        ],
        "steps": [
            "Nhận xét khi N >= K thì luôn có lợi khi trừ thẳng phần dư r = N % K (tốn r bước) để chạm bội gần nhất của K rồi chia cho K (tốn 1 bước).",
            "Khi N < K không thể chia được nữa nên chỉ còn cách giảm từng đơn vị, tốn đúng N bước.",
            "Lặp cho đến khi N == 0 để tính tổng số bước trong thời gian O(log_K N).",
        ],
        "solution": (
            "# Tham lam nhảy qua phần dư N % K rồi chia cho K trong O(log_K N)\n"
            "n, k = map(int, input().split())\n"
            "buoc = 0\n"
            "while n > 0:\n"
            "    if n < k:\n"
            "        buoc += n\n"
            "        n = 0\n"
            "    else:\n"
            "        du = n % k\n"
            "        buoc += du + 1\n"
            "        n = (n - du) // k\n"
            "print(buoc)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("59 3", 1),
            ("20 5", 1),
            ("1 2", 1),
            ("16 2", 1),
            ("100000 7", 2),
            ("1000000000000 2", 2),
            ("1000000000000 1000000", 2),
            ("999999999999 999983", 2),
            ("123456789012 10", 2),
            ("987654321012 37", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM LUOI-HINH (7 bài: LH096 - LH102)
    # ------------------------------------------------------------------

    # 8. LH096
    {
        "id": "LH096",
        "title": "Đếm ô đỉnh nổi bật cao hơn cả 8 ô lân cận",
        "filename": "DEMOCUCDAI8HUONG.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Bản đồ địa hình bán đảo Sơn Trà được chia thành lưới M hàng × N cột, mỗi ô ghi độ "
            "cao trung bình (mét). Một ô nằm hoàn toàn bên trong lưới (không thuộc đường viền ngoài, "
            "tức hàng từ 2 đến M - 1 và cột từ 2 đến N - 1) được gọi là ngọn đồi nổi bật nếu độ cao "
            "của nó lớn hơn hẳn độ cao của tất cả 8 ô tiếp giáp xung quanh nó (trên, dưới, trái, "
            "phải và 4 ô góc chéo). Hãy đếm xem bản đồ có bao nhiêu ngọn đồi nổi bật."
        ),
        "requirement": (
            "Cho bảng số nguyên dương M × N (M, N >= 3). Đếm số ô bên trong (1 <= i <= M - 2, "
            "1 <= j <= N - 2) lớn hơn hẳn cả 8 ô lân cận xung quanh."
        ),
        "inputDesc": "Dòng đầu chứa M và N. M dòng tiếp theo, mỗi dòng chứa N số nguyên dương.",
        "outputDesc": "In ra một số nguyên duy nhất là số ngọn đồi nổi bật trong lưới.",
        "constraints": "3 <= M, N <= 200; 1 <= a_{i,j} <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 3 <= M, N <= 20.",
            "Subtest 2 (60%): 3 <= M, N <= 200.",
        ],
        "examples": [
            {
                "input": "4 5\n1 2 3 2 1\n2 9 4 5 2\n1 3 2 8 3\n1 1 2 1 2",
                "explanation": (
                    "Ô (2, 2) mang giá trị 9 lớn hơn cả 8 ô quanh nó (1, 2, 3, 2, 4, 1, 3, 2). "
                    "Ô (3, 4) mang giá trị 8 cũng lớn hơn cả 8 ô xung quanh nên tổng cộng có 2 ngọn đồi nổi bật."
                ),
            },
            {
                "input": "3 3\n1 2 3\n4 9 5\n6 7 8",
                "explanation": (
                    "Lưới 3 × 3 chỉ có đúng 1 ô bên trong là ô tâm (2, 2) mang giá trị 9. "
                    "Vì 9 lớn hơn cả tám số xung quanh (1..8) nên tổng cộng có đúng 1 ngọn đồi nổi bật."
                ),
            },
        ],
        "steps": [
            "Đọc M, N và toàn bộ ma trận A kích thước M × N.",
            "Duyệt mọi ô bên trong (i, j) với i từ 1 đến M - 2 và j từ 1 đến N - 2.",
            "So sánh A[i][j] với 8 ô (i + dr, j + dc) với dr, dc in {-1, 0, 1} trừ (0, 0); nếu A[i][j] lớn hơn hẳn cả 8 ô thì tăng biến đếm thêm 1.",
        ],
        "solution": (
            "# Kiểm tra từng ô bên trong lưới xem có lớn hơn hẳn cả 8 ô kề xung quanh không\n"
            "m, n = map(int, input().split())\n"
            "a = []\n"
            "for _ in range(m):\n"
            "    a.append(list(map(int, input().split())))\n"
            "huong = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]\n"
            "dem = 0\n"
            "for i in range(1, m - 1):\n"
            "    for j in range(1, n - 1):\n"
            "        v = a[i][j]\n"
            "        ok = True\n"
            "        for dr, dc in huong:\n"
            "            if a[i + dr][j + dc] >= v:\n"
            "                ok = False\n"
            "                break\n"
            "        if ok:\n"
            "            dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "a = []\n"
            "for _ in range(m):\n"
            "    a.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 5\n1 2 3 2 1\n2 9 4 5 2\n1 3 2 8 3\n1 1 2 1 2", 1),
            ("3 3\n1 2 3\n4 9 5\n6 7 8", 1),
            ("3 4\n2 3 2 1\n4 7 7 2\n1 2 3 1", 1),
            ("5 5\n1 1 1 1 1\n1 5 1 5 1\n1 1 1 1 1\n1 5 1 5 1\n1 1 1 1 1", 1),
            ("20 20\n" + "\n".join(" ".join(str(10 if (i % 2 == 1 and j % 2 == 1) else 1) for j in range(20)) for i in range(20)), 2),
            ("50 50\n" + "\n".join(" ".join(str((i * 13 + j * 17) % 100 + 1) for j in range(50)) for i in range(50)), 2),
            ("100 100\n" + "\n".join(" ".join(["500"] * 100) for _ in range(100)), 2),
            ("150 120\n" + "\n".join(" ".join(str(999 if (i % 3 == 1 and j % 3 == 1) else 10) for j in range(120)) for i in range(150)), 2),
            ("200 200\n" + "\n".join(" ".join(str((i * 7 + j * 11) % 97 + 1) for j in range(200)) for i in range(200)), 2),
            ("180 180\n" + "\n".join(" ".join(str(100000 if (i % 2 == 1 and j % 2 == 1) else 1) for j in range(180)) for i in range(180)), 2),
        ],
    },

    # 9. LH097
    {
        "id": "LH097",
        "title": "Xoay bảng số vuông 90 độ theo chiều kim đồng hồ",
        "filename": "XOAYBANG90DO.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trong phần mềm xử lý ảnh số cơ bản của câu lạc bộ Tin học Trường Tiểu học Huỳnh Ngọc Huệ "
            "Huệ, một biểu tượng vuông được lưu thành bảng N hàng × N cột các số nguyên biểu diễn "
            "mã màu từng điểm ảnh. Khi người dùng nhấn nút 'Xoay phải', toàn bộ bảng số sẽ quay đúng "
            "90 độ theo chiều kim đồng hồ (hàng đầu tiên trở thành cột cuối cùng từ trên xuống dưới). "
            "Em hãy in ra bảng số N × N sau khi xoay phải 90 độ."
        ),
        "requirement": (
            "Cho ma trận vuông N × N các số nguyên dương. Xoay ma trận 90 độ theo chiều kim đồng "
            "hồ và in ra N dòng kết quả."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. N dòng tiếp theo, mỗi dòng chứa N số nguyên dương.",
        "outputDesc": "Gồm N dòng, mỗi dòng chứa N số cách nhau một dấu cách của ma trận sau khi xoay 90 độ thuận chiều kim đồng hồ.",
        "constraints": "2 <= N <= 40; 1 <= a_{i,j} <= 999.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10.",
            "Subtest 2 (60%): 2 <= N <= 40.",
        ],
        "examples": [
            {
                "input": "3\n1 2 3\n4 5 6\n7 8 9",
                "explanation": (
                    "Cột 1 từ dưới lên (7, 4, 1) trở thành hàng 1; cột 2 (8, 5, 2) thành hàng 2; cột 3 (9, 6, 3) thành hàng 3. "
                    "Ma trận kết quả gồm ba dòng: 7 4 1, 8 5 2 và 9 6 3."
                ),
            },
            {
                "input": "2\n10 20\n30 40",
                "explanation": (
                    "Xoay phải 90 độ đưa 30 và 10 lên hàng 1, còn 40 và 20 xuống hàng 2. "
                    "Kết quả là hai dòng 30 10 và 40 20."
                ),
            },
        ],
        "steps": [
            "Đọc N và lưu ma trận gốc A kích thước N × N.",
            "Nhận xét khi xoay 90 độ theo chiều kim đồng hồ, ô ở hàng r cột c của ma trận mới lấy từ ô A[N - 1 - c][r] của ma trận gốc.",
            "Duyệt r từ 0 đến N - 1, ghép các giá trị A[N - 1 - c][r] cho c từ 0 đến N - 1 và in từng hàng.",
        ],
        "solution": (
            "# Xoay ma trận vuông 90 độ thuận chiều kim đồng hồ: B[r][c] = A[N - 1 - c][r]\n"
            "n = int(input())\n"
            "a = []\n"
            "for _ in range(n):\n"
            "    a.append(input().split())\n"
            "for r in range(n):\n"
            "    hang = []\n"
            "    for c in range(n):\n"
            "        hang.append(a[n - 1 - c][r])\n"
            "    print(' '.join(hang))"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = []\n"
            "for _ in range(n):\n"
            "    a.append(input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n1 2 3\n4 5 6\n7 8 9", 1),
            ("2\n10 20\n30 40", 1),
            ("4\n1 2 3 4\n5 6 7 8\n9 10 11 12\n13 14 15 16", 1),
            ("3\n5 5 5\n1 2 3\n9 8 7", 1),
            ("10\n" + "\n".join(" ".join(str(i * 10 + j + 1) for j in range(10)) for i in range(10)), 2),
            ("15\n" + "\n".join(" ".join(str((i + j) % 99 + 1) for j in range(15)) for i in range(15)), 2),
            ("20\n" + "\n".join(" ".join(str((i * 7 + j * 3) % 500 + 1) for j in range(20)) for i in range(20)), 2),
            ("30\n" + "\n".join(" ".join(str((i * 11 + j) % 999 + 1) for j in range(30)) for i in range(30)), 2),
            ("35\n" + "\n".join(" ".join(str(i + 1) for j in range(35)) for i in range(35)), 2),
            ("40\n" + "\n".join(" ".join(str((i * 13 + j * 19) % 999 + 1) for j in range(40)) for i in range(40)), 2),
        ],
    },

    # 10. LH098
    {
        "id": "LH098",
        "title": "Diện tích hình vuông toàn ô trống lớn nhất trên sân",
        "filename": "HVTOAN1MAX.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sân trường rộng hình chữ nhật được mô tả bằng lưới M hàng × N cột chỉ gồm hai ký tự "
            "'1' (ô mặt sân trống bằng phẳng) và '0' (ô có bồn cây hoặc ghế đá). Ban tổ chức ngày "
            "hội muốn dựng một nhà bạt có mặt đáy hình vuông kích thước k × k nằm gọn trong vùng "
            "toàn các ô '1'. Hãy tìm diện tích (tức k^2, tính bằng số ô vuông đơn vị) lớn nhất có "
            "thể của mặt đáy nhà bạt."
        ),
        "requirement": (
            "Cho lưới nhị phân M × N gồm các ký tự '0' và '1'. Tìm diện tích lớn nhất (k * k) của "
            "hình vuông con chỉ gồm toàn ký tự '1'."
        ),
        "inputDesc": "Dòng đầu chứa M và N. M dòng tiếp theo, mỗi dòng là một xâu độ dài N gồm '0' và '1'.",
        "outputDesc": "In ra một số nguyên duy nhất là diện tích hình vuông toàn '1' lớn nhất.",
        "constraints": "2 <= M, N <= 200.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 20.",
            "Subtest 2 (60%): 2 <= M, N <= 200.",
        ],
        "examples": [
            {
                "input": "4 5\n10111\n11111\n01111\n11010",
                "explanation": (
                    "Góc từ hàng 1 cột 3 đến hàng 3 cột 5 tạo thành một hình vuông 3 × 3 gồm toàn ký tự '1'. "
                    "Không có hình vuông 4 × 4 nào toàn '1' nên diện tích lớn nhất là 3 × 3 = 9."
                ),
            },
            {
                "input": "3 4\n1101\n1110\n0111",
                "explanation": (
                    "Hình vuông toàn '1' lớn nhất có cạnh 2 (ở góc trên-trái 2×2 hoặc góc dưới-giữa 2×2). "
                    "Diện tích lớn nhất bằng 2 × 2 = 4."
                ),
            },
        ],
        "steps": [
            "Gọi dp[i][j] là độ dài cạnh hình vuông toàn '1' lớn nhất có góc dưới-phải đặt tại ô (i, j).",
            "Nếu ô (i, j) là '0' thì dp[i][j] = 0; nếu là '1' thì dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) (ở hàng đầu hoặc cột đầu bằng 1).",
            "Lưu cạnh lớn nhất max_k qua toàn bộ bảng (chỉ cần giữ 2 hàng dp để tiết kiệm bộ nhớ) rồi in max_k * max_k.",
        ],
        "solution": (
            "# Quy hoạch động O(M*N) tính cạnh hình vuông toàn '1' lớn nhất tại mỗi góc dưới-phải\n"
            "m, n = map(int, input().split())\n"
            "prev = [0] * n\n"
            "best = 0\n"
            "for i in range(m):\n"
            "    s = input().strip()\n"
            "    cur = [0] * n\n"
            "    for j in range(n):\n"
            "        if s[j] == '1':\n"
            "            if i == 0 or j == 0:\n"
            "                cur[j] = 1\n"
            "            else:\n"
            "                mn = prev[j]\n"
            "                if cur[j - 1] < mn:\n"
            "                    mn = cur[j - 1]\n"
            "                if prev[j - 1] < mn:\n"
            "                    mn = prev[j - 1]\n"
            "                cur[j] = mn + 1\n"
            "            if cur[j] > best:\n"
            "                best = cur[j]\n"
            "    prev = cur\n"
            "print(best * best)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 5\n10111\n11111\n01111\n11010", 1),
            ("3 4\n1101\n1110\n0111", 1),
            ("2 2\n00\n00", 1),
            ("3 3\n111\n111\n111", 1),
            ("25 25\n" + "\n".join("1" * 25 if i != 12 else "1" * 12 + "0" + "1" * 12 for i in range(25)), 2),
            ("50 60\n" + "\n".join(("1" * 20 + "0" + "1" * 39) if i % 15 != 0 else ("0" * 60) for i in range(50)), 2),
            ("100 100\n" + "\n".join("1" * 100 for _ in range(100)), 2),
            ("150 150\n" + "\n".join("".join("0" if (i == 75 and j == 75) else "1" for j in range(150)) for i in range(150)), 2),
            ("200 200\n" + "\n".join("10" * 100 if i % 2 == 0 else "01" * 100 for i in range(200)), 2),
            ("200 200\n" + "\n".join("0" * 40 + "1" * 120 + "0" * 40 if 30 <= i < 150 else "0" * 200 for i in range(200)), 2),
        ],
    },

    # 11. LH099
    {
        "id": "LH099",
        "title": "Đếm số đường đi trên lưới tránh các ô chướng ngại vật",
        "filename": "DUONGDITRANHVAT.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Robot dọn rác thông minh hoạt động trên sân gạch hình chữ nhật kích thước M hàng × N "
            "cột. Các ô đi được ký hiệu bằng dấu chấm '.' còn các ô đặt bồn hoa cản đường ký hiệu "
            "bằng dấu thăng '#' (ô xuất phát góc trên-trái (1, 1) và ô đích góc dưới-phải (M, N) "
            "luôn là dấu chấm '.'). Từ mỗi ô, robot chỉ di chuyển sang phải 1 ô hoặc xuống dưới 1 ô. "
            "Hãy đếm tổng số lộ trình khác nhau từ (1, 1) đến (M, N) chia lấy dư cho 1 000 000 007."
        ),
        "requirement": (
            "Cho lưới M × N gồm '.' (đi được) và '#' (vật cản), ô (1, 1) và (M, N) là '.'. Đếm số "
            "đường đi từ (1, 1) đến (M, N) chỉ đi sang phải hoặc xuống dưới, lấy phần dư theo 10^9 + 7."
        ),
        "inputDesc": "Dòng đầu chứa M và N. M dòng tiếp theo, mỗi dòng là một xâu độ dài N gồm '.' và '#'.",
        "outputDesc": "In ra số đường đi hợp lệ sau khi chia lấy dư cho 10^9 + 7.",
        "constraints": "2 <= M, N <= 200.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 20.",
            "Subtest 2 (60%): 2 <= M, N <= 200.",
        ],
        "examples": [
            {
                "input": "3 4\n....\n.#..\n....",
                "explanation": (
                    "Không có vật cản lưới 3×4 có C(5, 2) = 10 đường đi; vật cản tại (2, 2) chặn đúng 2 × 3 = 6 đường đi qua nó. "
                    "Số đường đi hợp lệ còn lại là 10 - 6 = 4 đường."
                ),
            },
            {
                "input": "3 3\n...\n.#.\n...",
                "explanation": (
                    "Do ô tâm (2, 2) bị chặn nên robot chỉ có thể đi vòng theo cạnh trên-phải hoặc cạnh trái-dưới. "
                    "Tổng cộng có đúng 2 đường đi hợp lệ."
                ),
            },
        ],
        "steps": [
            "Dùng mảng quy hoạch động 1 chiều dp gồm N phần tử lưu số đường đi tới từng ô của hàng hiện tại, khởi tạo dp[0] = 1.",
            "Duyệt từng hàng i từ 0 đến M - 1 và cột j từ 0 đến N - 1: nếu ô là '#' thì đặt dp[j] = 0; ngược lại nếu j > 0 thì cộng dồn dp[j] = (dp[j] + dp[j - 1]) % MOD.",
            "Sau khi duyệt hết M hàng, giá trị dp[N - 1] chính là số đường đi tới ô (M, N) modulo 10^9 + 7.",
        ],
        "solution": (
            "# Quy hoạch động 1 mảng O(M*N) đếm đường đi sang phải/xuống dưới tránh ô '#'\n"
            "m, n = map(int, input().split())\n"
            "mod = 1000000007\n"
            "dp = [0] * n\n"
            "dp[0] = 1\n"
            "for i in range(m):\n"
            "    s = input().strip()\n"
            "    for j in range(n):\n"
            "        if s[j] == '#':\n"
            "            dp[j] = 0\n"
            "        elif j > 0:\n"
            "            dp[j] = (dp[j] + dp[j - 1]) % mod\n"
            "print(dp[n - 1])"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 4\n....\n.#..\n....", 1),
            ("3 3\n...\n.#.\n...", 1),
            ("2 2\n.#\n#.", 1),
            ("4 4\n....\n....\n....\n....", 1),
            ("20 20\n" + "\n".join("." * 20 for _ in range(20)), 2),
            ("50 50\n" + "\n".join("." * 50 if i != 25 else "." * 24 + "##" + "." * 24 for i in range(50)), 2),
            ("100 100\n" + "\n".join("." * 100 for _ in range(100)), 2),
            ("150 150\n" + "\n".join("".join("#" if (i > 0 and j > 0 and (i + j) % 17 == 0 and (i, j) != (149, 149)) else "." for j in range(150)) for i in range(150)), 2),
            ("200 200\n" + "\n".join("." * 200 for _ in range(200)), 2),
            ("200 150\n" + "\n".join("." * 150 if i % 10 != 5 else "." * 50 + "#" * 20 + "." * 80 for i in range(200)), 2),
        ],
    },

    # 12. LH100
    {
        "id": "LH100",
        "title": "Hình vuông con K×K có tổng giá trị lớn nhất trong bảng",
        "filename": "CUASOVUONGKMAX.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên cánh đồng hoa hướng dương xã Hòa Vang được chia thành bảng lưới M hàng × N cột, "
            "mỗi ô ghi số bông hoa nở trong ô đó. Đoàn làm phim muốn đặt một khung ảnh hình vuông "
            "kích thước đúng K × K ô sao cho tổng số bông hoa nằm gọn trong khung đạt lớn nhất có "
            "thể (nếu nhiều vị trí cùng đạt tổng lớn nhất thì chọn góc trên-trái có hàng nhỏ hơn, "
            "rồi đến cột nhỏ hơn). Tổng hoa lớn nhất và tọa độ góc trên-trái (r, c) là bao nhiêu?"
        ),
        "requirement": (
            "Cho bảng số nguyên dương M × N và cạnh K (1 <= K <= min(M, N)). Tìm hình vuông con "
            "K × K có tổng lớn nhất và tọa độ góc trên-trái (r, c) (1-based, ưu tiên r nhỏ rồi c nhỏ)."
        ),
        "inputDesc": "Dòng đầu chứa ba số nguyên dương M, N, K. M dòng tiếp theo, mỗi dòng chứa N số nguyên dương.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách là tổng lớn nhất và tọa độ (r, c) góc trên-trái.",
        "constraints": "2 <= M, N <= 200; 1 <= K <= min(M, N); 1 <= a_{i,j} <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 20.",
            "Subtest 2 (60%): 2 <= M, N <= 200.",
        ],
        "examples": [
            {
                "input": "3 4 2\n1 2 3 4\n5 6 7 8\n2 9 1 3",
                "explanation": (
                    "Xét mọi hình vuông 2×2: góc (1, 3) có tổng 3+4+7+8 = 22; góc (2, 1) có 5+6+2+9 = 22; góc (2, 2) có 6+7+9+1 = 23. "
                    "Tổng lớn nhất bằng 23 nằm tại góc trên-trái (2, 2), in 23 2 2."
                ),
            },
            {
                "input": "3 3 2\n4 4 1\n4 4 1\n1 1 1",
                "explanation": (
                    "Hình vuông 2×2 ở góc trên-trái (1, 1) gồm bốn ô số 4 cho tổng lớn nhất là 16. "
                    "Chương trình in 16 1 1."
                ),
            },
        ],
        "steps": [
            "Xây dựng bảng cộng dồn hai chiều P kích thước (M + 1) × (N + 1) sao cho P[i][j] là tổng hình chữ nhật từ (1, 1) đến (i, j).",
            "Tổng hình vuông K × K có góc trên-trái (r, c) và góc dưới-phải (r2, c2) = (r + K - 1, c + K - 1) tính trong O(1) bằng P[r2][c2] - P[r - 1][c2] - P[r2][c - 1] + P[r - 1][c - 1].",
            "Duyệt r từ 1 đến M - K + 1 và c từ 1 đến N - K + 1 để cập nhật tổng lớn nhất (chỉ cập nhật khi lớn hơn hẳn) rồi in max_s, r, c.",
        ],
        "solution": (
            "# Dùng mảng tổng tiền tố 2 chiều P để tính mọi hình vuông KxK trong O(1)\n"
            "m, n, k = map(int, input().split())\n"
            "p = []\n"
            "for _ in range(m + 1):\n"
            "    p.append([0] * (n + 1))\n"
            "for i in range(1, m + 1):\n"
            "    row = list(map(int, input().split()))\n"
            "    s = 0\n"
            "    for j in range(1, n + 1):\n"
            "        s += row[j - 1]\n"
            "        p[i][j] = p[i - 1][j] + s\n"
            "best = -1\n"
            "br = 1\n"
            "bc = 1\n"
            "for r in range(1, m - k + 2):\n"
            "    r2 = r + k - 1\n"
            "    for c in range(1, n - k + 2):\n"
            "        c2 = c + k - 1\n"
            "        tong = p[r2][c2] - p[r - 1][c2] - p[r2][c - 1] + p[r - 1][c - 1]\n"
            "        if tong > best:\n"
            "            best = tong\n"
            "            br = r\n"
            "            bc = c\n"
            "print(best, br, bc)"
        ),
        "starterCode": (
            "m, n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 4 2\n1 2 3 4\n5 6 7 8\n2 9 1 3", 1),
            ("3 3 2\n4 4 1\n4 4 1\n1 1 1", 1),
            ("2 2 2\n10 20\n30 40", 1),
            ("3 3 1\n1 9 2\n3 4 9\n5 6 7", 1),
            ("20 20 5\n" + "\n".join(" ".join(str((i * 7 + j * 11) % 50 + 1) for j in range(20)) for i in range(20)), 2),
            ("50 60 10\n" + "\n".join(" ".join(str((i + j * 3) % 100 + 1) for j in range(60)) for i in range(50)), 2),
            ("100 100 25\n" + "\n".join(" ".join(["1000"] * 100) for _ in range(100)), 2),
            ("150 150 30\n" + "\n".join(" ".join(str(500 if (i >= 100 and j >= 100) else 10) for j in range(150)) for i in range(150)), 2),
            ("200 200 50\n" + "\n".join(" ".join(str((i * 13 + j * 17) % 1000 + 1) for j in range(200)) for i in range(200)), 2),
            ("200 200 1\n" + "\n".join(" ".join(str(999 if (i == 199 and j == 199) else 1) for j in range(200)) for i in range(200)), 2),
        ],
    },

    # 13. LH101
    {
        "id": "LH101",
        "title": "Số ô vuông đơn vị bị đường chéo hình chữ nhật cắt xuyên qua",
        "filename": "DUONGCHEOCATLUOI.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên một tấm giấy kẻ ô ly kích thước khổng lồ gồm M hàng và N cột (M, N lên tới 10^12), "
            "bạn nhỏ dùng thước kẻ một đường thẳng nối từ đỉnh góc trên-trái đến đỉnh góc dưới-phải "
            "của hình chữ nhật M × N. Một ô vuông đơn vị được tính là bị cắt xuyên qua nếu đường chéo "
            "đi qua phần bên trong của ô đó (chỉ chạm đúng một đỉnh góc của ô không được tính). Hỏi "
            "đường chéo cắt xuyên qua chính xác bao nhiêu ô vuông đơn vị?"
        ),
        "requirement": (
            "Cho kích thước lưới hình chữ nhật M × N (1 <= M, N <= 10^12). Tính số ô vuông đơn vị "
            "có phần bên trong bị đường chéo chính của hình chữ nhật M × N đi qua."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương M và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số ô bị đường chéo cắt xuyên qua.",
        "constraints": "1 <= M, N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 1 000.",
            "Subtest 2 (60%): 1 <= M, N <= 10^12.",
        ],
        "examples": [
            {
                "input": "4 6",
                "explanation": (
                    "Ước chung lớn nhất của 4 và 6 là 2, nên đường chéo đi qua đúng 1 đỉnh lưới nằm bên trong tại điểm giữa (2, 3). "
                    "Áp dụng công thức M + N - gcd(M, N) = 4 + 6 - 2 = 8 ô."
                ),
            },
            {
                "input": "3 5",
                "explanation": (
                    "Vì gcd(3, 5) = 1 nên đường chéo không đi qua bất kỳ đỉnh lưới bên trong nào. "
                    "Số ô bị cắt xuyên qua bằng 3 + 5 - 1 = 7 ô."
                ),
            },
        ],
        "steps": [
            "Khi đi từ góc trên-trái xuống dưới-phải, đường chéo bắt đầu ở 1 ô rồi mỗi lần băng qua đường kẻ ngang (M - 1 đường) hoặc đường kẻ dọc (N - 1 đường) sẽ bước sang một ô mới.",
            "Tuy nhiên mỗi khi đường chéo đi trúng đồng thời cả đường kẻ ngang lẫn đường kẻ dọc (tại một đỉnh lưới bên trong), ta chỉ bước vào 1 ô mới thay vì 2; số đỉnh lưới bên trong đúng bằng gcd(M, N) - 1.",
            "Do đó tổng số ô bị cắt xuyên qua là 1 + (M - 1) + (N - 1) - (gcd(M, N) - 1) = M + N - gcd(M, N) tính trong O(log max(M, N)).",
        ],
        "solution": (
            "# Áp dụng công thức kinh điển số ô bị đường chéo cắt qua = M + N - ƯCLN(M, N)\n"
            "m, n = map(int, input().split())\n"
            "x = m\n"
            "y = n\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "print(m + n - x)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 6", 1),
            ("3 5", 1),
            ("1 10", 1),
            ("7 7", 1),
            ("100 250", 2),
            ("1000000000000 1000000000000", 2),
            ("1000000000000 999999999999", 2),
            ("123456789012 987654321096", 2),
            ("999999999989 999999999971", 2),
            ("600000000000 450000000000", 2),
        ],
    },

    # 14. LH102
    {
        "id": "LH102",
        "title": "Lát gạch vuông trên sân lớn: tổng số viên, viên nguyên và viên cắt",
        "filename": "LATGACHNGUYENCAT.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Một quảng trường hình chữ nhật kích thước M × N mét tại Đà Nẵng được lát kín bằng các "
            "tấm đá hoa cương hình vuông cạnh A × A mét xếp thẳng hàng theo lưới. Ở những dải mép "
            "thiếu chiều rộng hoặc chiều dài, thợ xây dùng mỗi tấm đá mới cắt gọn vừa phần mép của "
            "từng ô lưới (không tận dụng mảnh thừa sang ô khác). Hãy tính ba số liệu: tổng số tấm "
            "đá cần chuẩn bị, số tấm được lát nguyên vẹn không cắt và số tấm phải cắt bớt ở mép."
        ),
        "requirement": (
            "Cho M, N và cạnh gạch A (1 <= M, N, A <= 10^9). Tính tổng số viên gạch cần lát "
            "ceil(M/A)*ceil(N/A), số viên nguyên vẹn (M//A)*(N//A) và số viên phải cắt ở mép."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương M, N, A cách nhau bởi dấu cách.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách là tổng số viên, số viên nguyên vẹn và số viên phải cắt.",
        "constraints": "1 <= M, N, A <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N, A <= 1 000.",
            "Subtest 2 (60%): 1 <= M, N, A <= 10^9.",
        ],
        "examples": [
            {
                "input": "10 7 3",
                "explanation": (
                    "Theo chiều dài 10 cần ceil(10/3) = 4 hàng gạch (3 hàng nguyên); theo chiều rộng 7 cần ceil(7/3) = 3 cột gạch (2 cột nguyên). "
                    "Tổng cần 4 × 3 = 12 viên, trong đó 3 × 2 = 6 viên nguyên vẹn và 12 - 6 = 6 viên phải cắt, in 12 6 6."
                ),
            },
            {
                "input": "12 8 4",
                "explanation": (
                    "Cả 12 và 8 đều chia hết cho 4 nên cần đúng 3 × 2 = 6 viên gạch và toàn bộ 6 viên đều nguyên vẹn. "
                    "Số viên phải cắt bằng 0 nên kết quả là 6 6 0."
                ),
            },
        ],
        "steps": [
            "Tính số viên nguyên theo chiều dài và chiều rộng: rm = M // A, rn = N // A; suy ra số viên nguyên vẹn = rm * rn.",
            "Tính tổng số hàng và cột gạch (làm tròn lên): tm = (M + A - 1) // A, tn = (N + A - 1) // A; suy ra tổng số viên = tm * tn.",
            "Số viên phải cắt bớt ở mép bằng tong - nguyen; in ba số liệu trong O(1).",
        ],
        "solution": (
            "# Tính số hàng/cột nguyên và làm tròn lên để tách tổng, nguyên vẹn và cắt mép\n"
            "m, n, a = map(int, input().split())\n"
            "nguyen = (m // a) * (n // a)\n"
            "tong = ((m + a - 1) // a) * ((n + a - 1) // a)\n"
            "print(tong, nguyen, tong - nguyen)"
        ),
        "starterCode": (
            "m, n, a = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 7 3", 1),
            ("12 8 4", 1),
            ("5 5 10", 1),
            ("1 1 1", 1),
            ("1000 1000 3", 2),
            ("1000000000 1000000000 1", 2),
            ("1000000000 999999999 7", 2),
            ("987654321 123456789 1000", 2),
            ("1000000000 1000000000 1000000000", 2),
            ("500000001 700000001 100000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM TOI-UU (7 bài: TU096 - TU102)
    # ------------------------------------------------------------------

    # 15. TU096
    {
        "id": "TU096",
        "title": "Ưu đãi mua 3 tính tiền 2 tiết kiệm tối đa cho giỏ hàng",
        "filename": "CHONKCHENHMIN.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Nhà sách phường Hải Châu áp dụng chương trình tri ân mùa tựu trường: khách mua N quyển "
            "truyện có giá bán a_1, a_2, ..., a_N nghìn đồng có thể tự do ghép các quyển thành từng "
            "bộ 3 quyển tùy ý khi ra quầy thanh toán; trong mỗi bộ 3 quyển, nhà sách sẽ miễn phí "
            "quyển rẻ nhất của bộ đó (những quyển lẻ chưa đủ bộ 3 vẫn tính nguyên giá). Để được "
            "giảm tiền nhiều nhất, hãy tính tổng số tiền ít nhất phải trả và tổng số tiền tiết kiệm "
            "được tối đa."
        ),
        "requirement": (
            "Cho N mức giá a_1..a_N. Ghép các phần tử thành các bộ 3 tùy ý (mỗi bộ 3 miễn phí phần "
            "tử nhỏ nhất trong bộ); tìm tổng tiền phải trả ít nhất và tổng tiền được miễn phí nhiều nhất."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng tiền phải trả ít nhất và tổng tiền tiết kiệm được.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6\n40 15 30 50 20 25",
                "explanation": (
                    "Sắp xếp giảm dần thành 50, 40, 30, 25, 20, 15 rồi gom thành bộ (50, 40, 30) miễn phí 30 và bộ (25, 20, 15) miễn phí 15. "
                    "Tiết kiệm tối đa 30 + 15 = 45 nghìn đồng và chỉ phải trả 180 - 45 = 135 nghìn đồng, in 135 45."
                ),
            },
            {
                "input": "5\n10 20 30 40 50",
                "explanation": (
                    "Gom bộ (50, 40, 30) để được miễn phí 30 nghìn đồng; hai quyển còn lại (20, 10) trả nguyên giá. "
                    "Tổng phải trả là 120 nghìn và tiết kiệm 30 nghìn nên in 120 30."
                ),
            },
        ],
        "steps": [
            "Nhận xét để số tiền được miễn phí lớn nhất, ta phải ghép các quyển đắt nhất vào cùng bộ 3 để quyển rẻ nhất trong bộ vẫn có giá cao nhất có thể.",
            "Sắp xếp mảng giá A theo thứ tự giảm dần (từ đắt nhất về rẻ nhất).",
            "Các phần tử ở chỉ số 2, 5, 8, ... (tức i % 3 == 2) được miễn phí; cộng tổng phần miễn phí tiet_kiem và lấy sum(A) - tiet_kiem làm số tiền phải trả.",
        ],
        "solution": (
            "# Sắp xếp giá giảm dần: mọi vị trí thứ 3 (i % 3 == 2) đều được miễn phí tối đa\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort(reverse=True)\n"
            "tiet_kiem = 0\n"
            "tong = 0\n"
            "for i in range(n):\n"
            "    tong += a[i]\n"
            "    if i % 3 == 2:\n"
            "        tiet_kiem += a[i]\n"
            "print(tong - tiet_kiem, tiet_kiem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6\n40 15 30 50 20 25", 1),
            ("5\n10 20 30 40 50", 1),
            ("2\n7 12", 1),
            ("3\n50 50 50", 1),
            ("1000\n" + " ".join(str((i * 37) % 5000 + 1) for i in range(1000)), 2),
            ("10000\n" + " ".join(str(i * 5 + 1) for i in range(10000)), 2),
            ("50000\n" + " ".join(str((i * 19) % 100000 + 1) for i in range(50000)), 2),
            ("100000\n" + " ".join(["500000"] * 100000), 2),
            ("80000\n" + " ".join(str((i * 97) % 1000000 + 1) for i in range(80000)), 2),
            ("100000\n" + " ".join(str(i + 1) for i in range(100000)), 2),
        ],
    },

    # 16. TU097
    {
        "id": "TU097",
        "title": "Phân phát quà cho học sinh sao cho nhiều bạn vui nhất",
        "filename": "PHATQUAVUIVE.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi tặng quà Trung thu tại phường Thanh Khê có N em nhỏ, em thứ i mong muốn "
            "nhận được phần quà có kích cỡ ít nhất là g_i. Ban tổ chức chuẩn bị sẵn M hộp quà với "
            "kích cỡ lần lượt là s_1, s_2, ..., s_M. Mỗi hộp quà chỉ được tặng cho tối đa một em "
            "nhỏ và mỗi em chỉ nhận tối đa một hộp quà; em thứ i sẽ vui vẻ nếu hộp quà nhận được "
            "thỏa mãn s_j >= g_i. Hỏi có thể làm vui lòng tối đa bao nhiêu em nhỏ?"
        ),
        "requirement": (
            "Cho N mức mong muốn g_1..g_N và M kích cỡ quà s_1..s_M. Ghép cặp tối đa số em nhỏ i "
            "với hộp quà j riêng biệt sao cho s_j >= g_i."
        ),
        "inputDesc": "Dòng 1: N và M. Dòng 2: N số g_1..g_N. Dòng 3: M số s_1..s_M.",
        "outputDesc": "In ra một số nguyên duy nhất là số em nhỏ tối đa nhận được quà vừa ý.",
        "constraints": "1 <= N, M <= 10^5; 1 <= g_i, s_j <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, M <= 1 000.",
            "Subtest 2 (60%): 1 <= N, M <= 10^5.",
        ],
        "examples": [
            {
                "input": "4 3\n3 5 2 8\n4 2 6",
                "explanation": (
                    "Sắp xếp mong muốn (2, 3, 5, 8) và hộp quà (2, 4, 6). "
                    "Ghép 2 với 2, 3 với 4 và 5 với 6, làm hài lòng tối đa 3 em nhỏ (em cần 8 không còn quà)."
                ),
            },
            {
                "input": "3 4\n6 7 8\n1 2 5 6",
                "explanation": (
                    "Chỉ có hộp quà kích cỡ 6 đáp ứng được em nhỏ có mức mong muốn 6. "
                    "Ba hộp quà 1, 2, 5 đều quá nhỏ nên chỉ tặng được tối đa 1 em."
                ),
            },
        ],
        "steps": [
            "Sắp xếp cả hai mảng mong muốn G và kích cỡ quà S theo thứ tự tăng dần.",
            "Dùng hai con trỏ i = 0 (duyệt em nhỏ) và j = 0 (duyệt hộp quà).",
            "Trong khi i < N và j < M: nếu S[j] >= G[i] thì ghép thành công (tăng i và j); ngược lại hộp quà S[j] quá nhỏ cho mọi em còn lại nên bỏ qua nó (chỉ tăng j); kết quả chính là i.",
        ],
        "solution": (
            "# Sắp xếp tăng dần hai mảng rồi ghép tham lam bằng kỹ thuật hai con trỏ O(N log N)\n"
            "n, m = map(int, input().split())\n"
            "g = list(map(int, input().split()))\n"
            "s = list(map(int, input().split()))\n"
            "g.sort()\n"
            "s.sort()\n"
            "i = 0\n"
            "j = 0\n"
            "while i < n and j < m:\n"
            "    if s[j] >= g[i]:\n"
            "        i += 1\n"
            "    j += 1\n"
            "print(i)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "g = list(map(int, input().split()))\n"
            "s = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 3\n3 5 2 8\n4 2 6", 1),
            ("3 4\n6 7 8\n1 2 5 6", 1),
            ("3 3\n10 20 30\n1 2 3", 1),
            ("2 5\n4 5\n5 5 5 5 5", 1),
            ("1000 1000\n" + " ".join(str((i * 17) % 500 + 1) for i in range(1000)) + "\n" + " ".join(str((i * 23) % 500 + 1) for i in range(1000)), 2),
            ("10000 10000\n" + " ".join(str(i + 1) for i in range(10000)) + "\n" + " ".join(str(i + 1) for i in range(10000)), 2),
            ("50000 40000\n" + " ".join(["100000"] * 50000) + "\n" + " ".join(["100000"] * 40000), 2),
            ("100000 100000\n" + " ".join(str((i % 1000) + 1) for i in range(100000)) + "\n" + " ".join(str((i % 1000) + 500) for i in range(100000)), 2),
            ("80000 80000\n" + " ".join(["1000000"] * 80000) + "\n" + " ".join(["999999"] * 79999 + ["1000000"]), 2),
            ("100000 100000\n" + " ".join(str(100000 - i) for i in range(100000)) + "\n" + " ".join(str(i + 1) for i in range(100000)), 2),
        ],
    },

    # 17. TU098
    {
        "id": "TU098",
        "title": "Sắp ghép hai dãy để đạt tổng tích nhỏ nhất và lớn nhất",
        "filename": "TONGTICHMINMAX.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong xưởng lắp ráp đồ chơi giáo dục phường Liên Chiểu có N khung xe với đơn giá vật "
            "tư a_1, ..., a_N và N đơn hàng với số lượng đặt b_1, ..., b_N. Quản lý có thể gán tự "
            "do mỗi loại khung vào đúng một đơn hàng theo phép ghép 1-1 để tính tổng doanh thu "
            "sum(a_i * b_{p_i}). Hãy tính đồng thời giá trị tổng tích nhỏ nhất có thể và giá trị "
            "tổng tích lớn nhất có thể khi thay đổi thứ tự ghép cặp."
        ),
        "requirement": (
            "Cho hai dãy N số nguyên dương A và B. Tìm giá trị nhỏ nhất và giá trị lớn nhất của "
            "tổng tích sum(a_i * b_i) khi được phép hoán vị tùy ý các phần tử trong A và B."
        ),
        "inputDesc": "Dòng 1: số nguyên dương N. Dòng 2: N số của dãy A. Dòng 3: N số của dãy B.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là tổng tích nhỏ nhất và tổng tích lớn nhất.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i, b_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "3\n1 3 5\n2 4 6",
                "explanation": (
                    "Ghép tăng với giảm cho nhỏ nhất: 1×6 + 3×4 + 5×2 = 6 + 12 + 10 = 28. "
                    "Ghép tăng với tăng cho lớn nhất: 1×2 + 3×4 + 5×6 = 2 + 12 + 30 = 44, in 28 44."
                ),
            },
            {
                "input": "4\n2 5 1 4\n3 1 6 2",
                "explanation": (
                    "Sắp xếp A thành (1, 2, 4, 5) và B thành (1, 2, 3, 6). "
                    "Tổng tích nhỏ nhất bằng 1×6 + 2×3 + 4×2 + 5×1 = 25 và lớn nhất bằng 1×1 + 2×2 + 4×3 + 5×6 = 47, in 25 47."
                ),
            },
        ],
        "steps": [
            "Áp dụng bất đẳng thức hoán vị: sắp xếp cả hai mảng A và B theo thứ tự tăng dần.",
            "Tổng tích lớn nhất thu được khi ghép cùng chiều: sum(A[i] * B[i]) với i từ 0 đến N - 1.",
            "Tổng tích nhỏ nhất thu được khi ghép ngược chiều: sum(A[i] * B[N - 1 - i]) với i từ 0 đến N - 1.",
        ],
        "solution": (
            "# Áp dụng bất đẳng thức hoán vị: ghép ngược chiều đạt min, cùng chiều đạt max\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "a.sort()\n"
            "b.sort()\n"
            "tong_min = 0\n"
            "tong_max = 0\n"
            "for i in range(n):\n"
            "    tong_max += a[i] * b[i]\n"
            "    tong_min += a[i] * b[n - 1 - i]\n"
            "print(tong_min, tong_max)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n1 3 5\n2 4 6", 1),
            ("4\n2 5 1 4\n3 1 6 2", 1),
            ("1\n7\n9", 1),
            ("4\n5 5 5 5\n2 4 6 8", 1),
            ("1000\n" + " ".join(str((i * 17) % 500 + 1) for i in range(1000)) + "\n" + " ".join(str((i * 29) % 500 + 1) for i in range(1000)), 2),
            ("10000\n" + " ".join(str(i + 1) for i in range(10000)) + "\n" + " ".join(str(10000 - i) for i in range(10000)), 2),
            ("50000\n" + " ".join(["10000"] * 50000) + "\n" + " ".join(["10000"] * 50000), 2),
            ("100000\n" + " ".join(str((i % 10000) + 1) for i in range(100000)) + "\n" + " ".join(str((i * 7) % 10000 + 1) for i in range(100000)), 2),
            ("80000\n" + " ".join(["1"] * 40000 + ["10000"] * 40000) + "\n" + " ".join(["1"] * 40000 + ["10000"] * 40000), 2),
            ("100000\n" + " ".join(["9999"] * 100000) + "\n" + " ".join(["1"] * 50000 + ["2"] * 50000), 2),
        ],
    },

    # 18. TU099
    {
        "id": "TU099",
        "title": "Gộp các đoạn tưới nước chồng lấn và tính tổng chiều dài phủ",
        "filename": "DATDENSANGNHA.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Dọc theo luống hoa thẳng tại xã Hòa Tiến lắp đặt N vòi phun nước tự động; vòi thứ i "
            "phun ướt đoạn luống từ tọa độ l_i đến tọa độ r_i (l_i < r_i). Hai đoạn phủ chồng lên "
            "nhau hoặc chạm nhau tại đầu mút (l_j <= r_i) sẽ hợp nhất thành một dải ướt liên tục "
            "duy nhất. Sau khi hợp nhất tối đa mọi đoạn giao hoặc chạm nhau, luống hoa có bao nhiêu "
            "dải ướt rời nhau và tổng chiều dài được tưới nước là bao nhiêu mét?"
        ),
        "requirement": (
            "Cho N đoạn [l_i, r_i] (l_i < r_i). Hợp nhất mọi đoạn giao hoặc chạm nhau; in số đoạn "
            "rời nhau thu được và tổng độ dài phần hợp của cả N đoạn."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. N dòng tiếp theo, mỗi dòng chứa hai số nguyên l_i, r_i.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số dải rời nhau sau khi gộp và tổng độ dài phủ.",
        "constraints": "1 <= N <= 10^5; 0 <= l_i < r_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 0 <= l_i < r_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= l_i < r_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n1 4\n6 9\n3 6\n11 15\n12 14",
                "explanation": (
                    "Ba đoạn [1, 4], [3, 6] và [6, 9] nối liền thành một dải [1, 9] dài 8. "
                    "Hai đoạn [11, 15] và [12, 14] gộp thành dải [11, 15] dài 4; có 2 dải rời nhau với tổng độ dài 12, in 2 12."
                ),
            },
            {
                "input": "3\n2 5\n7 10\n12 15",
                "explanation": (
                    "Cả ba đoạn đều hoàn toàn tách rời nhau nên vẫn giữ nguyên 3 dải. "
                    "Tổng chiều dài được tưới là 3 + 3 + 3 = 9 mét, kết quả là 3 9."
                ),
            },
        ],
        "steps": [
            "Đọc N đoạn (l_i, r_i) và sắp xếp danh sách theo điểm đầu l_i tăng dần.",
            "Khởi tạo đoạn đang mở [cur_l, cur_r] bằng đoạn đầu tiên, số dải so_dai = 1 và tổng độ dài tong = 0.",
            "Duyệt các đoạn tiếp theo (l, r): nếu l <= cur_r thì mở rộng cur_r = max(cur_r, r); ngược lại chốt dải cũ (cộng cur_r - cur_l vào tong), tăng so_dai thêm 1 và mở dải mới [l, r]; cuối vòng lặp cộng nốt dải cuối vào tong.",
        ],
        "solution": (
            "# Sắp xếp các đoạn theo điểm đầu tăng dần rồi gộp các đoạn giao/chạm nhau trong O(N log N)\n"
            "n = int(input())\n"
            "ds = []\n"
            "for _ in range(n):\n"
            "    l, r = map(int, input().split())\n"
            "    ds.append((l, r))\n"
            "ds.sort()\n"
            "cur_l, cur_r = ds[0]\n"
            "so_dai = 1\n"
            "tong = 0\n"
            "for i in range(1, n):\n"
            "    l, r = ds[i]\n"
            "    if l <= cur_r:\n"
            "        if r > cur_r:\n"
            "            cur_r = r\n"
            "    else:\n"
            "        tong += cur_r - cur_l\n"
            "        so_dai += 1\n"
            "        cur_l = l\n"
            "        cur_r = r\n"
            "tong += cur_r - cur_l\n"
            "print(so_dai, tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n1 4\n6 9\n3 6\n11 15\n12 14", 1),
            ("3\n2 5\n7 10\n12 15", 1),
            ("1\n0 100", 1),
            ("4\n0 10\n2 8\n3 5\n1 9", 1),
            ("200\n" + "\n".join(f"{i * 10} {i * 10 + 15}" for i in range(200)), 2),
            ("1000\n" + "\n".join(f"{i * 20} {i * 20 + 10}" for i in range(1000)), 2),
            ("5000\n" + "\n".join(f"{(i * 37) % 100000} {(i * 37) % 100000 + 25}" for i in range(5000)), 2),
            ("20000\n" + "\n".join(f"{i * 5} {i * 5 + 5}" for i in range(20000)), 2),
            ("50000\n" + "\n".join(f"{i * 15} {i * 15 + 10}" for i in range(50000)), 2),
            ("100000\n" + "\n".join(f"{(i * 17) % 900000} {(i * 17) % 900000 + 50}" for i in range(100000)), 2),
        ],
    },

    # 19. TU100
    {
        "id": "TU100",
        "title": "Sắp xếp thứ tự nộp bài để tổng thời gian chờ nhỏ nhất",
        "filename": "TONGTHOIGIANCHOMIN.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối giờ thực hành Tin học tại Trường Tiểu học Huỳnh Ngọc Huệ, có N học sinh mang "
            "bài lên bàn cô giáo kiểm tra lần lượt từng bạn một; bài của bạn thứ i cần đúng t_i "
            "giây để chấm xong. Thời gian chờ đợi của mỗi bạn được tính bằng tổng thời gian chấm "
            "bài của tất cả những bạn đứng trước mình (bạn đầu tiên chờ 0 giây). Cô giáo có thể "
            "chọn thứ tự gọi tên tùy ý để tổng thời gian chờ đợi của cả N bạn là ít nhất. Tổng "
            "thời gian chờ tối thiểu đó bằng bao nhiêu giây?"
        ),
        "requirement": (
            "Cho N thời gian phục vụ t_1..t_N. Sắp xếp thứ tự phục vụ sao cho tổng thời gian chờ "
            "của cả N người là nhỏ nhất và in ra tổng đó."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương t_1..t_N.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng thời gian chờ nhỏ nhất (giây).",
        "constraints": "2 <= N <= 10^5; 1 <= t_i <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4\n6 2 5 3",
                "explanation": (
                    "Sắp xếp tăng dần thành 2, 3, 5, 6 để bạn chấm nhanh làm trước. "
                    "Thời gian chờ lần lượt là 0, 2, 5 và 10 giây, tổng cộng 0 + 2 + 5 + 10 = 17 giây."
                ),
            },
            {
                "input": "3\n10 4 4",
                "explanation": (
                    "Thứ tự tối ưu là 4, 4, 10 với thời gian chờ của từng bạn là 0, 4 và 8 giây. "
                    "Tổng thời gian chờ nhỏ nhất bằng 12 giây."
                ),
            },
        ],
        "steps": [
            "Áp dụng nguyên lý tham lam việc ngắn làm trước (SJF): sắp xếp mảng thời gian chấm T theo thứ tự tăng dần.",
            "Khi bạn thứ i (0-based) đứng trước (N - 1 - i) bạn phía sau, thời gian T[i] của bạn ấy làm cộng thêm vào thời gian chờ của đúng (N - 1 - i) bạn sau.",
            "Cộng dồn T[i] * (N - 1 - i) với i từ 0 đến N - 1 rồi in kết quả.",
        ],
        "solution": (
            "# Sắp xếp thời gian tăng dần: phần tử T[i] đóng góp T[i] * (N - 1 - i) vào tổng chờ\n"
            "n = int(input())\n"
            "t = list(map(int, input().split()))\n"
            "t.sort()\n"
            "tong = 0\n"
            "for i in range(n):\n"
            "    tong += t[i] * (n - 1 - i)\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "t = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n6 2 5 3", 1),
            ("3\n10 4 4", 1),
            ("2\n100 1", 1),
            ("5\n5 4 3 2 1", 1),
            ("1000\n" + " ".join(str((i * 19) % 500 + 1) for i in range(1000)), 2),
            ("10000\n" + " ".join(["100"] * 10000), 2),
            ("50000\n" + " ".join(str((i % 1000) + 1) for i in range(50000)), 2),
            ("100000\n" + " ".join(["10000"] * 100000), 2),
            ("80000\n" + " ".join(str((i * 37) % 10000 + 1) for i in range(80000)), 2),
            ("100000\n" + " ".join(["1"] * 99999 + ["10000"]), 2),
        ],
    },

    # 20. TU101
    {
        "id": "TU101",
        "title": "Cắt N khúc gỗ lấy ít nhất K thanh dài bằng nhau lớn nhất",
        "filename": "CATGOKTHANHMAX.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Xưởng mộc xã Hòa Vang có N khúc gỗ thẳng với độ dài lần lượt là a_1, a_2, ..., a_N "
            "milimét. Bác thợ cần cắt ra ít nhất K thanh gỗ có cùng độ dài nguyên dương L milimét "
            "để làm khung hàng rào (mỗi khúc a_i cắt được a_i // L thanh, không được nối ghép các "
            "mẩu thừa lại với nhau). Hãy tìm độ dài L lớn nhất có thể để cắt đủ ít nhất K thanh "
            "(nếu không thể cắt đủ K thanh độ dài 1 thì in 0)."
        ),
        "requirement": (
            "Cho N khúc gỗ a_1..a_N và số thanh K. Tìm số nguyên dương L lớn nhất sao cho "
            "sum(a_i // L) >= K (hoặc 0 nếu sum(a_i) < K)."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và K. Dòng thứ hai chứa N số nguyên dương a_1..a_N.",
        "outputDesc": "In ra một số nguyên duy nhất là độ dài L lớn nhất có thể (hoặc 0 nếu không cắt đủ).",
        "constraints": "1 <= N <= 10^5; 1 <= K <= 10^9; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 1 <= a_i <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= K, a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "4 7\n15 20 12 8",
                "explanation": (
                    "Với độ dài L = 6: bốn khúc cắt được 2 + 3 + 2 + 1 = 8 >= 7 thanh. "
                    "Với L = 7 chỉ cắt được 2 + 2 + 1 + 1 = 6 < 7 thanh nên độ dài lớn nhất là 6."
                ),
            },
            {
                "input": "3 5\n10 25 18",
                "explanation": (
                    "Với L = 9, ba khúc cắt được 1 + 2 + 2 = 5 thanh vừa đủ; với L = 10 chỉ được 1 + 2 + 1 = 4 < 5 thanh. "
                    "Vì vậy đáp án là 9."
                ),
            },
        ],
        "steps": [
            "Nhận xét nếu cắt đủ K thanh với độ dài L thì mọi độ dài nhỏ hơn L cũng cắt đủ, nên có thể tìm kiếm nhị phân theo L.",
            "Đặt cận dưới lo = 0 và cận trên hi = max(A).",
            "Mỗi bước thử mid = (lo + hi + 1) // 2, tính tổng số thanh cắt được tong = sum(x // mid); nếu tong >= K thì nâng lo = mid, ngược lại hạ hi = mid - 1.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân theo độ dài thanh gỗ L trong [0, max(A)] với kiểm tra O(N)\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "lo = 0\n"
            "hi = max(a)\n"
            "while lo < hi:\n"
            "    mid = (lo + hi + 1) // 2\n"
            "    dem = 0\n"
            "    for x in a:\n"
            "        dem += x // mid\n"
            "    if dem >= k:\n"
            "        lo = mid\n"
            "    else:\n"
            "        hi = mid - 1\n"
            "print(lo)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 7\n15 20 12 8", 1),
            ("3 5\n10 25 18", 1),
            ("3 100\n10 20 30", 1),
            ("4 4\n50 50 50 50", 1),
            ("500 2000\n" + " ".join(str((i * 19) % 1000 + 100) for i in range(500)), 2),
            ("10000 100000\n" + " ".join(["1000000000"] * 10000), 2),
            ("30000 500000\n" + " ".join(str((i * 12345) % 1000000000 + 1) for i in range(30000)), 2),
            ("50000 1000000000\n" + " ".join(["1000000000"] * 50000), 2),
            ("80000 1\n" + " ".join(str(i * 10000 + 1) for i in range(80000)), 2),
            ("100000 1000000\n" + " ".join(str((i % 100) * 10000000 + 1000) for i in range(100000)), 2),
        ],
    },

    # 21. TU102
    {
        "id": "TU102",
        "title": "Đặt K trạm phát sóng sao cho khoảng cách gần nhất lớn nhất",
        "filename": "DATTRAMCACHXANHAT.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dọc đại lộ ven biển phường Ngũ Hành Sơn có N cột kỹ thuật nằm sẵn ở các tọa độ nguyên "
            "x_1, x_2, ..., x_N. Đội viễn thông cần chọn ra đúng K cột trong số đó để gắn bộ phát "
            "sóng không dây. Để các bộ phát sóng không gây nhiễu nhau, họ muốn khoảng cách nhỏ nhất "
            "giữa hai bộ phát sóng bất kỳ được chọn phải lớn nhất có thể. Khoảng cách tối ưu lớn "
            "nhất đó là bao nhiêu?"
        ),
        "requirement": (
            "Cho N tọa độ x_1..x_N và số K (2 <= K <= N). Chọn K tọa độ sao cho khoảng cách nhỏ "
            "nhất giữa hai tọa độ bất kỳ trong K tọa độ đó là lớn nhất có thể."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và K. Dòng thứ hai chứa N tọa độ nguyên không âm x_1..x_N.",
        "outputDesc": "In ra một số nguyên duy nhất là khoảng cách nhỏ nhất lớn nhất có thể giữa hai trạm.",
        "constraints": "2 <= K <= N <= 10^5; 0 <= x_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= K <= N <= 500; 0 <= x_i <= 10^4.",
            "Subtest 2 (60%): 2 <= K <= N <= 10^5; 0 <= x_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 3\n1 2 8 4 9",
                "explanation": (
                    "Sắp xếp tọa độ tăng dần thành 1, 2, 4, 8, 9. "
                    "Chọn ba cột tại 1, 4 và 9 (hoặc 1, 4 và 8) cho khoảng cách gần nhất bằng 3, không thể đạt 4 nên đáp án là 3."
                ),
            },
            {
                "input": "6 4\n0 3 6 10 14 20",
                "explanation": (
                    "Chọn bốn vị trí 0, 6, 14 và 20 cho các khoảng cách 6, 8 và 6, nên khoảng cách nhỏ nhất đạt 6. "
                    "Nếu thử khoảng cách 7 thì chỉ đặt tối đa được 3 trạm (0, 10, 20) nên kết quả là 6."
                ),
            },
        ],
        "steps": [
            "Sắp xếp mảng tọa độ X theo thứ tự tăng dần; đáp án D nằm trong [0, X[N - 1] - X[0]].",
            "Dùng tìm kiếm nhị phân theo D: với giá trị thử mid, kiểm tra tham lam có đặt được >= K trạm cách nhau >= mid hay không (luôn đặt trạm đầu tại X[0], rồi chọn cột kế tiếp đầu tiên có X[i] - last >= mid).",
            "Nếu đặt đủ >= K trạm thì tăng lo = mid, ngược lại giảm hi = mid - 1 cho tới khi lo == hi.",
        ],
        "solution": (
            "# Sắp xếp tọa độ rồi tìm kiếm nhị phân khoảng cách lớn nhất kết hợp đặt tham lam O(N)\n"
            "n, k = map(int, input().split())\n"
            "x = list(map(int, input().split()))\n"
            "x.sort()\n"
            "lo = 0\n"
            "hi = x[n - 1] - x[0]\n"
            "while lo < hi:\n"
            "    mid = (lo + hi + 1) // 2\n"
            "    dat = 1\n"
            "    cuoi = x[0]\n"
            "    for i in range(1, n):\n"
            "        if x[i] - cuoi >= mid:\n"
            "            dat += 1\n"
            "            cuoi = x[i]\n"
            "            if dat >= k:\n"
            "                break\n"
            "    if dat >= k:\n"
            "        lo = mid\n"
            "    else:\n"
            "        hi = mid - 1\n"
            "print(lo)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "x = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 3\n1 2 8 4 9", 1),
            ("6 4\n0 3 6 10 14 20", 1),
            ("2 2\n10 100", 1),
            ("5 5\n1 4 9 16 25", 1),
            ("500 25\n" + " ".join(str(i * 17) for i in range(500)), 2),
            ("10000 100\n" + " ".join(str(i * 100000) for i in range(10000)), 2),
            ("30000 500\n" + " ".join(str((i * 33331) % 1000000000) for i in range(30000)), 2),
            ("50000 2\n" + " ".join(str(i * 20000) for i in range(50000)), 2),
            ("80000 40000\n" + " ".join(str(i * 5) for i in range(80000)), 2),
            ("100000 1000\n" + " ".join(str(i * 10000) for i in range(100000)), 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM THUC-TE (7 bài: TT096 - TT102)
    # ------------------------------------------------------------------

    # 22. TT096
    {
        "id": "TT096",
        "title": "Tính tổng điểm hệ số và xếp loại học lực cuối kỳ",
        "filename": "XEPLOAIHOCLUC.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Để tránh làm tròn số thập phân, hệ thống tổng kết câu lạc bộ học thuật của Trường Tiểu "
            "học Huỳnh Ngọc Huệ chấm ba môn Toán, Tiếng Việt và Tin học theo thang nguyên từ 0 đến "
            "100 điểm. Tổng điểm hệ số S được tính bằng 2 lần điểm Toán cộng 2 lần điểm Tiếng Việt "
            "cộng 1 lần điểm Tin học (tối đa 500 điểm). Xếp loại như sau: từ 450 trở lên là XUAT SAC, "
            "từ 400 đến 449 là GIOI, từ 325 đến 399 là KHA, từ 250 đến 324 là TRUNG BINH, dưới 250 "
            "là CAN CO GANG. Hãy in tổng điểm S và nhãn xếp loại."
        ),
        "requirement": (
            "Cho ba điểm nguyên T, V, I (0..100). Tính S = 2*T + 2*V + I và xếp loại theo các mốc "
            "450 (XUAT SAC), 400 (GIOI), 325 (KHA), 250 (TRUNG BINH), còn lại CAN CO GANG."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên T, V, I cách nhau bởi dấu cách.",
        "outputDesc": "In ra tổng điểm S theo sau bởi một dấu cách và nhãn xếp loại in hoa không dấu.",
        "constraints": "0 <= T, V, I <= 100.",
        "subtests": [
            "Subtest 1 (40%): Các điểm là bội của 10.",
            "Subtest 2 (60%): Mọi điểm nguyên từ 0 đến 100.",
        ],
        "examples": [
            {
                "input": "95 90 85",
                "explanation": (
                    "Tổng điểm hệ số là 2 × 95 + 2 × 90 + 85 = 190 + 180 + 85 = 455 điểm. "
                    "Vì 455 >= 450 nên học sinh đạt mức XUAT SAC, in 455 XUAT SAC."
                ),
            },
            {
                "input": "70 75 80",
                "explanation": (
                    "Tổng điểm hệ số bằng 2 × 70 + 2 × 75 + 80 = 370 điểm. "
                    "Giá trị 370 nằm trong đoạn 325..399 nên xếp loại KHA, kết quả là 370 KHA."
                ),
            },
        ],
        "steps": [
            "Đọc ba điểm nguyên T, V, I và tính tổng điểm hệ số S = 2 * T + 2 * V + I.",
            "Dùng cấu trúc rẽ nhánh if-elif-else từ mốc cao xuống thấp (450, 400, 325, 250) để xác định nhãn xếp loại.",
            "In S và nhãn xếp loại cách nhau một dấu cách.",
        ],
        "solution": (
            "# Tính tổng điểm hệ số S = 2*T + 2*V + I và phân loại theo các ngưỡng điểm\n"
            "t, v, i = map(int, input().split())\n"
            "s = 2 * t + 2 * v + i\n"
            "if s >= 450:\n"
            "    loai = 'XUAT SAC'\n"
            "elif s >= 400:\n"
            "    loai = 'GIOI'\n"
            "elif s >= 325:\n"
            "    loai = 'KHA'\n"
            "elif s >= 250:\n"
            "    loai = 'TRUNG BINH'\n"
            "else:\n"
            "    loai = 'CAN CO GANG'\n"
            "print(s, loai)"
        ),
        "starterCode": (
            "t, v, i = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("90 90 90", 1),
            ("80 80 80", 1),
            ("70 70 70", 1),
            ("50 50 50", 1),
            ("95 90 85", 2),
            ("70 75 80", 2),
            ("100 100 100", 2),
            ("49 50 50", 2),
            ("80 80 79", 2),
            ("0 0 10", 2),
        ],
    },

    # 23. TT097
    {
        "id": "TT097",
        "title": "Pha chế tối đa số bình nước chanh và tính nguyên liệu dư",
        "filename": "PHANUOCHANHMAX.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại gian hàng ẩm thực hội chợ Xuân phường Hải Châu, để pha chuẩn 1 bình nước chanh "
            "mát lạnh cần đúng a quả chanh, b gam đường và c mililít nước lọc. Hiện quầy của lớp "
            "5B có sẵn A quả chanh, B gam đường và C mililít nước lọc. Nhóm trưởng muốn biết có thể "
            "pha được tối đa bao nhiêu bình nước chanh trọn vẹn, và sau khi pha hết số bình tối đa "
            "đó thì còn dư lại bao nhiêu quả chanh, gam đường và mililít nước?"
        ),
        "requirement": (
            "Cho định mức một bình (a, b, c) và nguyên liệu hiện có (A, B, C). Tính số bình tối đa "
            "k = min(A // a, B // b, C // c) cùng lượng dư (A - k*a, B - k*b, C - k*c)."
        ),
        "inputDesc": "Dòng đầu chứa a, b, c. Dòng thứ hai chứa A, B, C.",
        "outputDesc": "In ra bốn số nguyên cách nhau một dấu cách là số bình pha được và lượng dư chanh, đường, nước.",
        "constraints": "1 <= a, b, c <= 1 000; 1 <= A, B, C <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 5 000.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^6.",
        ],
        "examples": [
            {
                "input": "3 50 500\n20 320 4000",
                "explanation": (
                    "Chanh đủ cho 20 // 3 = 6 bình, đường đủ cho 320 // 50 = 6 bình, nước đủ cho 4000 // 500 = 8 bình nên pha được tối đa 6 bình. "
                    "Nguyên liệu dư còn lại là 20 - 18 = 2 quả chanh, 320 - 300 = 20 g đường và 4000 - 3000 = 1000 ml nước, in 6 2 20 1000."
                ),
            },
            {
                "input": "2 40 300\n15 100 1000",
                "explanation": (
                    "Lượng đường giới hạn số bình ở mức 100 // 40 = 2 bình (chanh đủ 7 bình, nước đủ 3 bình). "
                    "Sau khi pha 2 bình còn dư 11 quả chanh, 20 g đường và 400 ml nước, in 2 11 20 400."
                ),
            },
        ],
        "steps": [
            "Đọc định mức (a, b, c) và lượng hiện có (A, B, C).",
            "Tính số bình tối đa có thể pha dựa vào thành phần khan hiếm nhất: k = min(A // a, B // b, C // c).",
            "Tính phần dư từng loại nguyên liệu A - k * a, B - k * b, C - k * c rồi in đủ 4 số.",
        ],
        "solution": (
            "# Xác định số bình tối đa bằng min(A//a, B//b, C//c) rồi trừ nguyên liệu đã dùng\n"
            "a, b, c = map(int, input().split())\n"
            "A, B, C = map(int, input().split())\n"
            "k = min(A // a, B // b, C // c)\n"
            "print(k, A - k * a, B - k * b, C - k * c)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "A, B, C = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 50 500\n20 320 4000", 1),
            ("2 40 300\n15 100 1000", 1),
            ("5 100 500\n4 500 1000", 1),
            ("1 1 1\n10 10 10", 1),
            ("12 75 600\n10000 50000 400000", 2),
            ("1000 1000 1000\n1000000 1000000 1000000", 2),
            ("7 13 19\n999999 888888 777777", 2),
            ("500 250 100\n999999 500000 300000", 2),
            ("1 1000 1\n1000000 999 1000000", 2),
            ("33 44 55\n660000 880000 990000", 2),
        ],
    },

    # 24. TT098
    {
        "id": "TT098",
        "title": "Tính cước taxi điện ba mức kèm khuyến mãi đường dài",
        "filename": "CUOCTAXI3MUC.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Hãng taxi điện xanh ở Đà Nẵng tính cước cho hành trình nguyên dương D kilômét như sau: "
            "kilômét đầu tiên (1 km mở cửa) tính giá P1 đồng; từ kilômét thứ 2 đến kilômét thứ 30 "
            "tính giá P2 đồng/km; từ kilômét thứ 31 trở đi tính giá P3 đồng/km. Đặc biệt, nhằm khuyến "
            "khích đi đường dài, nếu tổng quãng đường D lớn hơn hẳn 100 km thì hóa đơn được giảm trừ "
            "trực tiếp G đồng khuyến mãi (đảm bảo G luôn nhỏ hơn tổng cước). Hãy tính số tiền khách "
            "hàng phải thanh toán."
        ),
        "requirement": (
            "Cho D, P1, P2, P3 và G. Tính tiền cước theo 3 mức (km 1 giá P1, km 2..30 giá P2, km > 30 "
            "giá P3), sau đó nếu D > 100 thì trừ đi G đồng."
        ),
        "inputDesc": "Dòng đầu chứa D và G. Dòng thứ hai chứa ba đơn giá P1, P2, P3.",
        "outputDesc": "In ra một số nguyên duy nhất là số tiền cước khách phải trả (đồng).",
        "constraints": "1 <= D <= 10^5; 1 000 <= P3 <= P2 <= P1 <= 30 000; 0 <= G <= 500 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= D <= 100.",
            "Subtest 2 (60%): 1 <= D <= 10^5.",
        ],
        "examples": [
            {
                "input": "35 50000\n20000 15000 12000",
                "explanation": (
                    "Gồm 1 km mở cửa (20000), 29 km mức 2 (29 × 15000 = 435000) và 5 km mức 3 (5 × 12000 = 60000). "
                    "Vì 35 <= 100 không được giảm giá nên tổng cước là 515000 đồng."
                ),
            },
            {
                "input": "120 100000\n20000 15000 12000",
                "explanation": (
                    "Cước ba mức gồm 20000 + 29 × 15000 + 90 × 12000 = 1535000 đồng. "
                    "Do quãng đường 120 > 100 km nên được trừ 100000 đồng khuyến mãi, còn phải trả 1435000 đồng."
                ),
            },
        ],
        "steps": [
            "Đọc D, G và ba mức giá P1, P2, P3.",
            "Tách D vào 3 khung: m1 = 1 (vì D >= 1), m2 = min(max(D - 1, 0), 29) và m3 = max(D - 30, 0), tính tổng = m1 * P1 + m2 * P2 + m3 * P3.",
            "Nếu D > 100 thì trừ thêm G khỏi tổng rồi in ra.",
        ],
        "solution": (
            "# Tách quãng đường D thành 3 mức giá và áp dụng giảm giá G nếu D > 100\n"
            "d, g = map(int, input().split())\n"
            "p1, p2, p3 = map(int, input().split())\n"
            "m2 = min(max(d - 1, 0), 29)\n"
            "m3 = max(d - 30, 0)\n"
            "tong = p1 + m2 * p2 + m3 * p3\n"
            "if d > 100:\n"
            "    tong -= g\n"
            "print(tong)"
        ),
        "starterCode": (
            "d, g = map(int, input().split())\n"
            "p1, p2, p3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("35 50000\n20000 15000 12000", 1),
            ("1 10000\n20000 15000 12000", 1),
            ("30 20000\n18000 14000 11000", 1),
            ("100 50000\n20000 15000 12000", 1),
            ("101 50000\n20000 15000 12000", 2),
            ("120 100000\n20000 15000 12000", 2),
            ("500 200000\n25000 16000 10000", 2),
            ("10000 500000\n30000 20000 15000", 2),
            ("100000 500000\n30000 25000 20000", 2),
            ("250 0\n15000 12000 10000", 2),
        ],
    },

    # 25. TT099
    {
        "id": "TT099",
        "title": "Điều phối xe 45 chỗ có giới hạn và xe 16 chỗ dùng ít xe nhất",
        "filename": "CHONXE45VA16.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Đoàn học sinh Trường Tiểu học Huỳnh Ngọc Huệ đi tham quan bảo tàng có tất cả N người. "
            "Nhà xe chỉ còn sẵn tối đa K chiếc xe lớn loại 45 chỗ và rất nhiều xe nhỏ loại 16 chỗ. "
            "Ban tổ chức muốn thuê tổng số chiếc xe (x xe lớn + y xe nhỏ) ít nhất có thể mà vẫn chở "
            "đủ N người (45*x + 16*y >= N và 0 <= x <= K). Nếu có nhiều phương án có cùng tổng số xe "
            "ít nhất, ban tổ chức ưu tiên dùng ít xe lớn hơn để dễ đỗ trong bãi. Hãy tìm cặp (x, y)."
        ),
        "requirement": (
            "Cho số người N và giới hạn xe lớn K. Tìm cặp nguyên không âm (x, y) với x <= K và "
            "45*x + 16*y >= N sao cho (x + y) nhỏ nhất (nếu hòa thì chọn x nhỏ nhất)."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số xe lớn x và số xe nhỏ y.",
        "constraints": "1 <= N <= 10^5; 0 <= K <= 5 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; 0 <= K <= 20.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= K <= 5 000.",
        ],
        "examples": [
            {
                "input": "100 5",
                "explanation": (
                    "Dùng 2 xe lớn (90 chỗ) + 1 xe nhỏ (16 chỗ) chở được 106 >= 100 người hết 3 xe; dùng 3 xe lớn cũng hết 3 xe nhưng nhiều xe lớn hơn. "
                    "Do ưu tiên ít xe lớn hơn khi cùng tổng 3 xe, phương án tốt nhất là 2 1."
                ),
            },
            {
                "input": "120 1",
                "explanation": (
                    "Vì chỉ có tối đa K = 1 xe lớn (45 chỗ), phần còn lại 75 người cần ceil(75 / 16) = 5 xe nhỏ. "
                    "Tổng cần 1 xe lớn và 5 xe nhỏ, in 1 5."
                ),
            },
        ],
        "steps": [
            "Duyệt số xe lớn x từ 0 đến min(K, (N + 44) // 45) (chỉ tối đa ~2223 giá trị nên chạy rất nhanh).",
            "Với mỗi x, tính số người còn lại rem = max(0, N - 45 * x) và số xe nhỏ tối thiểu y = (rem + 15) // 16.",
            "Vì duyệt x tăng dần nên chỉ cập nhật kết quả tốt nhất khi tổng xe (x + y) nhỏ hơn hẳn tổng tốt nhất hiện có (tự động ưu tiên x nhỏ hơn khi bằng nhau).",
        ],
        "solution": (
            "# Duyệt x từ 0 đến min(K, ceil(N / 45)) theo thứ tự tăng dần để ưu tiên x nhỏ khi hòa\n"
            "n, k = map(int, input().split())\n"
            "max_x = (n + 44) // 45\n"
            "if k < max_x:\n"
            "    max_x = k\n"
            "best_tong = -1\n"
            "best_x = 0\n"
            "best_y = 0\n"
            "for x in range(max_x + 1):\n"
            "    rem = n - 45 * x\n"
            "    y = (rem + 15) // 16 if rem > 0 else 0\n"
            "    if best_tong == -1 or x + y < best_tong:\n"
            "        best_tong = x + y\n"
            "        best_x = x\n"
            "        best_y = y\n"
            "print(best_x, best_y)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100 5", 1),
            ("120 1", 1),
            ("16 5", 1),
            ("45 0", 1),
            ("500 5", 2),
            ("1000 100", 2),
            ("50000 500", 2),
            ("100000 5000", 2),
            ("99999 1000", 2),
            ("77777 0", 2),
        ],
    },

    # 26. TT100
    {
        "id": "TT100",
        "title": "So sánh chi phí hai gói cước dữ liệu theo dung lượng sử dụng",
        "filename": "SOSANH2GOICUOC.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Gia đình bạn Minh đang cân nhắc giữa hai gói cước Internet di động hàng tháng cho nhu "
            "cầu sử dụng đúng U gigabyte (GB). Gói A thu phí cố định F1 nghìn đồng đã bao gồm miễn "
            "phí M1 GB đầu tiên, phần vượt quá M1 GB tính giá R1 nghìn đồng/GB. Gói B thu phí cố định "
            "F2 nghìn đồng gồm M2 GB đầu tiên, phần vượt quá tính R2 nghìn đồng/GB. Hãy tính xem gói "
            "nào rẻ hơn (in GOI A, GOI B hoặc BANG NHAU) kèm theo số tiền rẻ nhất phải trả."
        ),
        "requirement": (
            "Cho dung lượng U và thông số hai gói (F1, M1, R1) và (F2, M2, R2). Tính chi phí từng gói "
            "F + max(0, U - M) * R, so sánh để in 'GOI A X', 'GOI B X' hoặc 'BANG NHAU X'."
        ),
        "inputDesc": "Dòng 1: U. Dòng 2: F1, M1, R1. Dòng 3: F2, M2, R2.",
        "outputDesc": "In ra tên gói có lợi hơn (GOI A, GOI B hoặc BANG NHAU) cùng chi phí thấp nhất.",
        "constraints": "0 <= U <= 10^5; 1 <= F1, F2, R1, R2 <= 1 000; 0 <= M1, M2 <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 0 <= U <= 100.",
            "Subtest 2 (60%): 0 <= U <= 10^5.",
        ],
        "examples": [
            {
                "input": "25\n120 20 10\n150 30 8",
                "explanation": (
                    "Gói A vượt 5 GB nên hết 120 + 5 × 10 = 170 nghìn đồng. "
                    "Gói B chưa vượt mức 30 GB nên chỉ hết 150 nghìn đồng, rẻ hơn gói A nên in GOI B 150."
                ),
            },
            {
                "input": "18\n120 20 10\n150 30 8",
                "explanation": (
                    "Với 18 GB cả hai gói đều chưa vượt mức miễn phí, gói A hết 120 nghìn còn gói B hết 150 nghìn. "
                    "Gói A rẻ hơn nên in GOI A 120."
                ),
            },
        ],
        "steps": [
            "Đọc dung lượng U và thông số hai gói (F1, M1, R1), (F2, M2, R2).",
            "Tính chi phí gói A: costA = F1 + max(0, U - M1) * R1 và chi phí gói B: costB = F2 + max(0, U - M2) * R2.",
            "So sánh costA và costB để in GOI A costA, GOI B costB hoặc BANG NHAU costA.",
        ],
        "solution": (
            "# Tính chi phí hai gói cước rồi so sánh trực tiếp\n"
            "u = int(input())\n"
            "f1, m1, r1 = map(int, input().split())\n"
            "f2, m2, r2 = map(int, input().split())\n"
            "c1 = f1 + (u - m1) * r1 if u > m1 else f1\n"
            "c2 = f2 + (u - m2) * r2 if u > m2 else f2\n"
            "if c1 < c2:\n"
            "    print('GOI A', c1)\n"
            "elif c2 < c1:\n"
            "    print('GOI B', c2)\n"
            "else:\n"
            "    print('BANG NHAU', c1)"
        ),
        "starterCode": (
            "u = int(input())\n"
            "f1, m1, r1 = map(int, input().split())\n"
            "f2, m2, r2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("25\n120 20 10\n150 30 8", 1),
            ("18\n120 20 10\n150 30 8", 1),
            ("23\n120 20 10\n150 30 8", 1),
            ("0\n100 10 5\n100 5 10", 1),
            ("1000\n500 200 15\n800 500 20", 2),
            ("50000\n1000 1000 10\n1000 2000 10", 2),
            ("100000\n900 0 1000\n1000 100000 1000", 2),
            ("75000\n500 50000 12\n600 60000 20", 2),
            ("100000\n100 100 50\n100 100 50", 2),
            ("99999\n300 10000 5\n400 20000 6", 2),
        ],
    },

    # 27. TT101
    {
        "id": "TT101",
        "title": "Mua tối đa số quyển sách với chính sách giảm giá theo lô",
        "filename": "MUASACHGIAMLO.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Nhà sách giáo dục tại Đà Nẵng niêm yết giá mỗi quyển sách ôn luyện là P đồng. Để hỗ "
            "trợ các trường mua số lượng lớn, nhà sách áp dụng chính sách giảm giá theo lô: cứ mua "
            "trọn mỗi lô A quyển sách sẽ được trừ ngay D đồng vào tiền của lô đó (tức một lô A quyển "
            "chỉ còn giá A × P - D đồng, với 1 <= D < A × P; các quyển lẻ ngoài lô vẫn tính nguyên "
            "giá P đồng/quyển). Với ngân sách S đồng lên tới 10^12, trường có thể mua tối đa bao "
            "nhiêu quyển sách?"
        ),
        "requirement": (
            "Cho ngân sách S, đơn giá P, cỡ lô A và mức giảm D mỗi lô (1 <= D < A * P). Tìm số lượng "
            "sách lớn nhất có thể mua với tổng tiền không vượt quá S."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương S, P, A, D cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số quyển sách tối đa mua được.",
        "constraints": "1 <= S <= 10^12; 1 <= P <= 10^6; 2 <= A <= 1 000; 1 <= D < A * P.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= 10^5; 1 <= P <= 1 000.",
            "Subtest 2 (60%): 1 <= S <= 10^12; 1 <= P <= 10^6.",
        ],
        "examples": [
            {
                "input": "100 10 5 10",
                "explanation": (
                    "Mỗi lô 5 quyển có giá 5×10 - 10 = 40 đồng. Với 100 đồng mua được 2 lô (10 quyển, hết 80 đồng), "
                    "còn dư 20 đồng mua thêm 2 quyển lẻ giá 10 đồng/quyển, tổng cộng 12 quyển."
                ),
            },
            {
                "input": "105 10 5 15",
                "explanation": (
                    "Mỗi lô 5 quyển giá 5×10 - 15 = 35 đồng; với 105 đồng mua vừa khít 3 lô trọn vẹn. "
                    "Tổng số sách mua được là 3 × 5 = 15 quyển."
                ),
            },
        ],
        "steps": [
            "Tính giá thực tế của một lô A quyển là gia_lo = A * P - D.",
            "Tính số lô trọn vẹn tối đa mua được q = S // gia_lo và số tiền thừa r = S % gia_lo.",
            "Với tiền thừa r (< gia_lo), số quyển lẻ mua thêm là min(A - 1, r // P) (không thể vượt A - 1 vì mua đủ A quyển đã thành 1 lô mới); tổng số sách là q * A + them.",
        ],
        "solution": (
            "# Mua tối đa q = S // (A*P - D) lô trọn vẹn, phần tiền thừa mua lẻ tối đa A - 1 quyển\n"
            "s, p, a, d = map(int, input().split())\n"
            "gia_lo = a * p - d\n"
            "q = s // gia_lo\n"
            "r = s % gia_lo\n"
            "le = r // p\n"
            "if le >= a:\n"
            "    le = a - 1\n"
            "print(q * a + le)"
        ),
        "starterCode": (
            "s, p, a, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100 10 5 10", 1),
            ("105 10 5 15", 1),
            ("5 10 5 10", 1),
            ("40 10 5 15", 1),
            ("100000 50 10 100", 2),
            ("1000000000000 1000 10 2000", 2),
            ("999999999999 1000000 1000 999999999", 2),
            ("500000000000 777 100 5000", 2),
            ("123456789012 12345 50 100000", 2),
            ("987654321000 100000 10 50000", 2),
        ],
    },

    # 28. TT102
    {
        "id": "TT102",
        "title": "Quỹ khuyến học tăng đều hằng tháng kèm thưởng cuối quý",
        "filename": "QUYKHUYENHOCQUY.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Quỹ khuyến học của phường Hải Châu hiện có số dư ban đầu P đồng. Đều đặn cuối mỗi "
            "tháng (tháng 1, 2, 3, ...), quỹ nhận thêm A đồng tiền đóng góp; riêng vào cuối mỗi quý "
            "(các tháng chia hết cho 3 như tháng 3, 6, 9, 12, ...), quỹ còn được mạnh thường quân "
            "tài trợ thêm B đồng. Ban quản lý quỹ muốn tính hai số liệu: tổng tiền trong quỹ sau "
            "đúng T tháng và số tháng tối thiểu để số dư quỹ đạt ít nhất mục tiêu G đồng (G > P)."
        ),
        "requirement": (
            "Cho P, A, B, T và mục tiêu G (G > P). Sau mỗi tháng quỹ cộng thêm A, riêng tháng chia "
            "hết cho 3 cộng thêm B. Tính số tiền sau đúng T tháng và số tháng ít nhất để đạt >= G."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên dương P, A, B, T, G cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số tiền sau T tháng và số tháng tối thiểu đạt mục tiêu G.",
        "constraints": "1 <= P < G <= 10^15; 1 <= A, B <= 10^9; 1 <= T <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P < G <= 10^6; 1 <= T <= 1 000.",
            "Subtest 2 (60%): 1 <= P < G <= 10^15; 1 <= T <= 10^9.",
        ],
        "examples": [
            {
                "input": "100 20 50 4 250",
                "explanation": (
                    "Sau 4 tháng có 1 quý trọn (tháng 3): số tiền bằng 100 + 4×20 + 1×50 = 230 đồng. "
                    "Sang tháng 5 cộng thêm 20 đạt đúng 250 >= 250 nên cần ít nhất 5 tháng, in 230 5."
                ),
            },
            {
                "input": "50 10 30 3 100",
                "explanation": (
                    "Sau 3 tháng quỹ có 50 + 3×10 + 30 = 110 đồng (vừa vượt mục tiêu 100 ngay ở tháng 3, vì tháng 2 mới có 70). "
                    "Kết quả là 110 3."
                ),
            },
        ],
        "steps": [
            "Tính số tiền sau đúng T tháng trong O(1): sau_T = P + T * A + (T // 3) * B.",
            "Để tìm số tháng đạt mục tiêu G: cần tăng thêm can = G - P, mỗi quý 3 tháng tăng thêm quy = 3 * A + B.",
            "Nhảy tắt qua so_quy = (can - 1) // quy quý trọn vẹn rồi mô phỏng tối đa 3 tháng còn lại để tìm chính xác tháng đầu tiên tổng tăng >= can.",
        ],
        "solution": (
            "# Tính sau T tháng trong O(1) và nhảy tắt theo chu kỳ quý 3 tháng để đạt mục tiêu G\n"
            "p, a, b, t, g = map(int, input().split())\n"
            "sau_t = p + t * a + (t // 3) * b\n"
            "can = g - p\n"
            "quy = 3 * a + b\n"
            "so_quy = (can - 1) // quy\n"
            "thang = so_quy * 3\n"
            "tang = so_quy * quy\n"
            "for m in range(1, 4):\n"
            "    thang += 1\n"
            "    tang += a\n"
            "    if m == 3:\n"
            "        tang += b\n"
            "    if tang >= can:\n"
            "        break\n"
            "print(sau_t, thang)"
        ),
        "starterCode": (
            "p, a, b, t, g = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100 20 50 4 250", 1),
            ("50 10 30 3 100", 1),
            ("10 5 100 2 15", 1),
            ("200 30 40 6 500", 1),
            ("1000 100 500 1000 1000000", 2),
            ("1 1 1 1000000000 1000000000000000", 2),
            ("1000000000 500000000 1000000000 1000000000 1000000000000000", 2),
            ("500000 100000 300000 999999999 987654321012345", 2),
            ("1000000000000 1 1000000000 300000000 2000000000000", 2),
            ("100 1000000000 1000000000 1 1000000100", 2),
        ],
    },
]
